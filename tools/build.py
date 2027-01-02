"""Build the literature tables: one JSON file per topic, an index and the static pages.

Each reported value is joined with the TysirAI leaderboard of the topic, when the paper names a
model of ours (`tysirai_model`) and the board has this model on the same dataset card.

Usage: python tools/build.py [--out build] [--catalog _catalog]
The tasks and the modalities are read from a checkout of tysirai/catalog (tasks.yaml, modalities.yaml).
The boards are read from the base URLs of tools/boards.json (board.json and results.jsonl).
"""

import argparse
import datetime
import hashlib
import html
import json
import pathlib
import re
import shutil
import statistics
import time
import urllib.error
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIRROR = "https://huggingface.co/{}datasets/tysirai/literature/{}"  # its tags are the versions of the tables (tools/mirror.py)
NOT_TOPICS = {"schema", "tools", "build"}
# shortcut: the tables are also written under the folder names used until 2026-12-23, for the addresses that TysirAI v0.1.5 documents; remove when v0.1.5 is no longer supported
OLD_NAMES = {"facial-age-estimation": "age", "visual-question-answering": "vlm"}
TOLERANCE = 0.05  # mae: relative to the reported value
TOLERANCE_POINTS = 1.0  # cs@N, accuracy and f1: percentage points (5 % of 90 would be 4.5 points)
PERCENT = ("cs@", "accuracy", "f1", "anls", "miou", "acer", "apcer", "bpcer", "hter", "eer", "auroc", "ap", "nme", "failure_rate", "ced_auc", "tar@far", "mota", "idf1", "success_auc", "nds", "map", "wer", "uar")  # the metrics that the paper files store in percent and the boards as a share
# Per topic, the metric card of a metric that is named differently here. In `facial-age-estimation`, papers call the accuracy
# over age groups accuracy, and the metric cards and the boards name the computation. In another topic,
# `accuracy` is the card `accuracy`.
# The metrics recorded here that have no metric card in TysirAI yet: a score that papers report and that
# no scorer of the framework computes. tools/check_metrics.py skips them, and no board value is joined with them.
NO_CARD = {"mme_score", "anls", "judge_score", "cider", "miou", "acer", "apcer", "bpcer", "hter", "nme", "failure_rate", "ced_auc", "tar@far1e-4", "tar@far1e-3", "tar@far1e-2", "mota", "idf1", "success_auc", "nds", "map", "aph", "rmse", "abs_rel", "angular_error", "wer", "uar", "ccc", "median_error", "pcc", "mse"}
CARD_OF = {
    "facial-age-estimation": {"accuracy": "class_accuracy", "accuracy_one_off": "one_off"},
    "brain-tumor-classification": {"f1": "f1_macro"},
    "scene-text-recognition": {"accuracy": "word_accuracy"},
}


def close(metric, ours, reported):
    if metric.startswith(PERCENT):
        return abs(ours - reported) <= TOLERANCE_POINTS
    return abs(ours - reported) <= TOLERANCE * abs(reported)


def in_percent(result):
    """False also for a value that is stored as the ratio the paper prints: its `protocol_stated` has the sentence `Ratio.`"""
    return result["metric"].startswith(PERCENT) and "Ratio." not in result["protocol_stated"]


def to_paper_unit(metric, value):
    """The boards store shares in [0, 1]; the paper files store percent (CONTRIBUTING.md)."""
    return value * 100 if metric.startswith(PERCENT) else value


def read_url(url, tries=3):
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=60) as response:
                return response.read().decode("utf-8")
        except (urllib.error.URLError, TimeoutError) as error:
            if attempt == tries - 1:
                raise SystemExit(f"the board file {url} could not be read after {tries} tries: {error}")
            time.sleep(5 * (attempt + 1))


def last_version():
    """The last version of the tables on the Hub, its date and the SHA-256 of each file in it."""
    tags = [t["name"] for t in json.loads(read_url(MIRROR.format("api/", "refs")))["tags"]]
    version = max((t for t in tags if re.fullmatch(r"v[1-9][0-9]*", t)), key=lambda t: int(t[1:]))
    date = json.loads(read_url(MIRROR.format("api/", f"revision/{version}")))["lastModified"][:10]
    return version, date, json.loads(read_url(MIRROR.format("", f"resolve/{version}/manifest.json")))["files"]


def load_names(catalog):
    """Return {old name: name of the card} of the renamed datasets of the catalog (names.yaml), without the organization."""
    path = catalog / "names.yaml"
    renamed = yaml.safe_load(path.read_text("utf-8")).get("renamed", {}) if path.is_file() else {}
    return {old.split("/")[-1]: new.split("/")[-1] for old, new in renamed.items()}


def load_board(base, topic, names={}):
    """Return {(model, dataset card name, metric): {protocol: mean value}} of one published board. A board made before a
    dataset was renamed has its old name, which `names` gives the current one."""
    # shortcut: the two files are read one after the other, so a board published in between gives a mixed read; pin a revision in boards.json if this happens
    board = json.loads(read_url(f"{base}/board.json"))
    rows = [json.loads(line) for line in read_url(f"{base}/results.jsonl").splitlines() if line.strip()]
    paper_name = {card: metric for metric, card in CARD_OF.get(topic, {}).items()}
    ours = {}
    for row in rows:
        cells = {}
        for entry in board["datasets"]:
            card = entry["card"].split("/")[-1].split("@")[0]
            card = names.get(card, card)
            # a board of several protocols names one per test set; a board of one protocol names it once
            protocol = entry.get("protocol") or board["protocol"]["ref"]
            for metric, value in row["datasets"].get(entry["name"], {}).items():
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    # under the name of the paper files, so that a reported value finds it
                    cells.setdefault((card, paper_name.get(metric, metric), protocol), []).append(value)
        for (card, metric, protocol), values in cells.items():
            # a protocol with several test sets of one card (the 5 splits of UTKFace) gives their mean
            ours.setdefault((row["model"], card, metric), {})[protocol] = to_paper_unit(metric, statistics.fmean(values))
    return ours


def join(result, model, ours):
    """Add our value, the protocol match and the status to one reported result."""
    if model is None:
        return {"ours": None, "protocol_match": None, "status": "not_covered"}
    if ours is None:
        return {"ours": None, "protocol_match": None, "status": "no_board"}
    found = ours.get((model, result["dataset"], result["metric"]))
    if not found:
        return {"ours": None, "protocol_match": None, "status": "not_on_board"}
    if result["protocol_id"] not in found:
        # a value under another protocol is shown, never judged; a null protocol_id states nothing
        protocol = sorted(found)[0]
        match = "unknown" if result["protocol_id"] is None else "different"
        return {"ours": {"value": found[protocol], "protocol": protocol}, "protocol_match": match, "status": "not_comparable"}
    value = found[result["protocol_id"]]
    near = close(result["metric"], value, result["value"])
    return {"ours": {"value": value, "protocol": result["protocol_id"]}, "protocol_match": "same", "status": "reproduced" if near else "differs"}


def build_topic(folder, ours, names={}):
    papers, results = [], []
    for path in sorted(folder.glob("*.yaml")):
        paper = yaml.safe_load(path.read_text("utf-8"))
        # only the values of a method paper are values of its model: a comparative study or a thesis runs other models
        own = paper["paper"]["type"] == "method"
        papers.append({"id": f"{folder.name}/{path.stem}", **paper["paper"], **{k: paper[k] for k in ("method", "taxonomy", "code", "weights", "tysirai_model", "notes")}})
        for result in paper["results"]:
            result["dataset"] = names.get(result["dataset"], result["dataset"])
            # the field of the paper is its model as a whole: a result with its own method (one size of a family) is joined only through its own field
            model = result.get("tysirai_model") or (None if "method" in result else paper["tysirai_model"])
            joined = join(result, model.split("@")[0] if own and model else None, ours)
            results.append({"paper": f"{folder.name}/{path.stem}", "method": result.get("method", paper["method"]), **{k: v for k, v in result.items() if k != "method"}, "percent": in_percent(result), **joined})
    tested = {r["paper"] for r in results if r["ours"]}
    coverage = {
        "papers": len(papers),
        "by_type": {t: sum(p["type"] == t for p in papers) for t in sorted({p["type"] for p in papers})},
        "papers_with_our_model": len({p["id"] for p in papers if p["tysirai_model"]} | {r["paper"] for r in results if r.get("tysirai_model")}),
        "papers_with_our_value": len(tested),
        "values": len(results),
        "datasets": len({r["dataset"] for r in results}),
        "values_checked": sum(r["checked"] for r in results),
    }
    return {"schema": "literature-table/1", "topic": folder.name, "tolerance": TOLERANCE, "tolerance_points": TOLERANCE_POINTS, "coverage": coverage, "papers": papers, "results": results}


def check_names(papers):
    """A paper has the same file name in every topic, and a file name belongs to one paper: the name is the citation key of
    the paper, so it must not depend on the topic. The same paper: the same DOI, arXiv id, or title and first author."""
    plain = lambda text: re.sub(r"\W", "", text.lower())  # noqa: E731
    first, same = {}, {p["id"]: p["id"] for p in papers}  # the first file with an identifier; a file and another one of its paper

    def group(i):
        while same[i] != i:
            i = same[i]
        return i

    for p in papers:
        for i in [("doi", (p["doi"] or "").lower()), ("arxiv", re.sub(r"v\d+$", "", p["arxiv"] or "")), ("title", plain(p["title"]) + plain(p["authors"][0].split()[-1]))]:
            if i[1]:
                same[group(p["id"])] = group(first.setdefault(i, p["id"]))
    by_paper, by_name = {}, {}
    for p in papers:
        by_paper.setdefault(group(p["id"]), []).append(p["id"])
        by_name.setdefault(p["id"].split("/")[1], {})[group(p["id"])] = p["id"]
    errors = [f"the same paper, give its files one name: {', '.join(files)}" for files in by_paper.values() if len({f.split("/")[1] for f in files}) > 1]
    errors += [f"different papers, give them different names: {', '.join(files.values())}" for files in by_name.values() if len(files) > 1]
    if errors:
        raise SystemExit("\n".join(errors))


def in_several_topics(tables):
    """{file name: [(topic, paper, its results), ...]} of the papers that are in more than one topic."""
    entries = {}
    for table in tables:
        results = {}
        for result in table["results"]:
            results.setdefault(result["paper"], []).append(result)
        for paper in table["papers"]:
            entries.setdefault(paper["id"].split("/")[1], []).append((table["topic"], paper, results.get(paper["id"], [])))
    return {name: found for name, found in entries.items() if len(found) > 1}


def differences(name, entries):
    """One line per field that the files of a paper do not agree on, for a person to look at."""
    same = {"title": lambda v: re.sub(r"\W", "", v.lower()), "year": str, "doi": str.lower, "arxiv": lambda v: re.sub(r"v\d+$", "", v),
            "code": lambda v: v.rstrip("/").lower(), "weights": lambda v: v.rstrip("/").lower()}
    return [f"{name}: {field}: " + ", ".join(f"{paper[field] or 'none'} ({topic})" for topic, paper, _ in entries)
            for field, form in same.items() if len({paper[field] and form(paper[field]) for _, paper, _ in entries}) > 1]


def load_lists(catalog):
    """The modalities and the tasks of the catalog (modalities.yaml, tasks.yaml), which checks their form. Each task
    gets a count of papers that build() fills, and `excludes` on both tasks of a pair."""
    if not (catalog / "tasks.yaml").is_file():
        raise SystemExit(f"no tasks.yaml in {catalog}: clone https://github.com/tysirai/catalog there, or name a checkout with --catalog")
    modalities = yaml.safe_load((catalog / "modalities.yaml").read_text("utf-8"))["modalities"]
    tasks = yaml.safe_load((catalog / "tasks.yaml").read_text("utf-8"))["tasks"]
    pairs = {(t["name"], e) for t in tasks for e in t.get("excludes", [])}
    pairs |= {(b, a) for a, b in pairs}  # written on one task, true for both
    return modalities, {t["name"]: {**t, "excludes": sorted(e for a, e in pairs if a == t["name"]), "papers": 0} for t in tasks}


def build(root, out, boards, catalog, last=(None, None, {})):
    out.mkdir(parents=True, exist_ok=True)
    modalities, tasks = load_lists(catalog)
    names = load_names(catalog)
    version, version_date, frozen = last
    topics, tables, unchanged = [], [], []
    for folder in sorted(p for p in root.iterdir() if p.is_dir() and p.name not in NOT_TOPICS and p.name[0] not in "._"):
        ours = load_board(boards[folder.name], folder.name, names) if folder.name in boards else None
        table = build_topic(folder, ours, names)
        for paper in table["papers"]:
            # a topic is a task: the folder has the name of the task, and its files name this task
            if folder.name not in tasks or paper["taxonomy"]["task"] != folder.name:
                raise SystemExit(f"{paper['id']}: the folder and taxonomy.task must be the same name of tasks.yaml (tysirai/catalog)")
            tasks[folder.name]["papers"] += 1
        table["board"] = boards.get(folder.name)
        tables.append(table)
        readme = folder / "README.md"
        for link in re.findall(r"\]\(([^/()]+\.yaml)\)", readme.read_text("utf-8") if readme.is_file() else ""):
            if not (folder / link).is_file():
                raise SystemExit(f"{folder.name}/README.md links {link}, which does not exist")
        text = json.dumps(table, indent=1, ensure_ascii=False) + "\n"
        if frozen.get(f"tables/{folder.name}.json") == hashlib.sha256(text.encode("utf-8")).hexdigest():
            unchanged.append(folder.name)
        (out / f"{folder.name}.json").write_text(text, "utf-8")
        if folder.name in OLD_NAMES:
            shutil.copy(out / f"{folder.name}.json", out / f"{OLD_NAMES[folder.name]}.json")
        # the names let a reader of the index find the topic of a dataset without reading every table
        topics.append({"topic": folder.name, "file": f"{folder.name}.json", **table["coverage"], "dataset_names": sorted({r["dataset"] for r in table["results"]})})
    check_names([p for table in tables for p in table["papers"]])
    several = in_several_topics(tables)
    (out / "index.json").write_text(json.dumps({"schema": "literature-index/1", "topics": topics, "tasks": list(tasks.values()), "modalities": modalities}, indent=1, ensure_ascii=False) + "\n", "utf-8")
    # For the reference of a table: a table that is not the one of the last version is cited with the date. Not in index.json,
    # which the mirror copies and a reader compares: it would change with every build.
    site = {"date": datetime.datetime.now(datetime.timezone.utc).date().isoformat(), "version": version, "version_date": version_date, "unchanged": unchanged,
            "papers": {name: [topic for topic, _, _ in entries] for name, entries in several.items()}}  # the papers that have a page
    (out / "site.json").write_text(json.dumps(site, indent=1) + "\n", "utf-8")
    shutil.copy(ROOT / "tools" / "export.js", out / "export.js")
    # One file is the three kinds of page: the first page, the page of a task and the lists. The JSON files stay beside the
    # first page, where the other tools read them.
    template = (ROOT / "tools" / "page.html").read_text("utf-8")

    def page(path, **values):
        text = template
        values["root"] = "../" * (len(path.relative_to(out).parts) - 1)
        for key, value in values.items():
            text = text.replace(f"__{key.upper()}__", html.escape(value))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, "utf-8")

    about = "with the stated protocol and the source of each value."
    page(out / "index.html", page="home", topic="", title="TysirAI literature tables", h1="Literature tables", description=f"The results that papers report, per task, {about}")
    page(out / "tasks" / "index.html", page="tasks", topic="", title="Tasks and modalities | TysirAI literature tables", h1="Tasks and modalities",
         description="The tasks that a paper file of the TysirAI literature tables can name, each with its definition, and the modalities of their inputs.")
    for topic in topics:
        title = tasks[topic["topic"]]["title"]
        page(out / topic["topic"] / "index.html", page="task", topic=topic["topic"], title=f"{title}: reported results | TysirAI literature tables", h1=title,
             description=f"{title}: {topic['values']} values reported by {topic['papers']} papers on {topic['datasets']} datasets, {about}")
    for name, entries in several.items():
        first = next((p for _, p, _ in entries if p["doi"]), entries[0][1])
        page(out / "papers" / name / "index.html", page="paper", topic="", title=f"{first['title']} | TysirAI literature tables", h1=first["title"],
             description=f"{first['title']}: the reported values in {len(entries)} tasks, {about}")
        data = {"name": name, "entries": [{"topic": topic, "title": tasks[topic]["title"], "paper": paper, "results": results} for topic, paper, results in entries]}
        (out / "papers" / name / "paper.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", "utf-8")
    unequal = [line for name, entries in several.items() for line in differences(name, entries)]
    print(f"{len(several)} papers are in several topics. Their files do not agree in {len(unequal)} fields:", *unequal, sep="\n  ")
    return topics


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default="build", type=pathlib.Path)
    parser.add_argument("--catalog", default=ROOT / "_catalog", type=pathlib.Path, help="a checkout of tysirai/catalog, for the tasks and the modalities")
    args = parser.parse_args()
    for topic in build(ROOT, args.out, json.loads((ROOT / "tools" / "boards.json").read_text("utf-8")), args.catalog, last_version()):
        print(topic)

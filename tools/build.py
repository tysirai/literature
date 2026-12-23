"""Build the literature tables: one JSON file per topic, an index and a static page.

Each reported value is joined with the TysirAI leaderboard of the topic, when the paper names a
model of ours (`tysirai_model`) and the board has this model on the same dataset card.

Usage: python tools/build.py [--out build]
The boards are read from the base URLs of tools/boards.json (board.json and results.jsonl).
"""

import argparse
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
NOT_TOPICS = {"schema", "tools", "build"}
# shortcut: the tables are also written under the folder names used until 2026-12-23, for the addresses that TysirAI v0.1.5 documents; remove when v0.1.5 is no longer supported
OLD_NAMES = {"facial-age-estimation": "age", "visual-question-answering": "vlm"}
TOLERANCE = 0.05  # mae: relative to the reported value
TOLERANCE_POINTS = 1.0  # cs@N, accuracy and f1: percentage points (5 % of 90 would be 4.5 points)
PERCENT = ("cs@", "accuracy", "f1")  # the metrics that the paper files store in percent and the boards as a share
# Per topic, the metric card of a metric that is named differently here. In `facial-age-estimation`, papers call the accuracy
# over age groups accuracy, and the metric cards and the boards name the computation. In another topic,
# `accuracy` is the card `accuracy`.
# The metrics recorded here that have no metric card in TysirAI yet: a score that papers report and that
# no scorer of the framework computes. tools/check_metrics.py skips them, and no board value is joined with them.
NO_CARD = {"mme_score"}
CARD_OF = {"facial-age-estimation": {"accuracy": "class_accuracy", "accuracy_one_off": "one_off"}}


def close(metric, ours, reported):
    if metric.startswith(PERCENT):
        return abs(ours - reported) <= TOLERANCE_POINTS
    return abs(ours - reported) <= TOLERANCE * abs(reported)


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


def load_board(base, topic):
    """Return {(model, dataset card name, metric): {protocol: mean value}} of one published board."""
    # shortcut: the two files are read one after the other, so a board published in between gives a mixed read; pin a revision in boards.json if this happens
    board = json.loads(read_url(f"{base}/board.json"))
    rows = [json.loads(line) for line in read_url(f"{base}/results.jsonl").splitlines() if line.strip()]
    paper_name = {card: metric for metric, card in CARD_OF.get(topic, {}).items()}
    ours = {}
    for row in rows:
        cells = {}
        for entry in board["datasets"]:
            card = entry["card"].split("/")[-1].split("@")[0]
            for metric, value in row["datasets"].get(entry["name"], {}).items():
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    # under the name of the paper files, so that a reported value finds it
                    cells.setdefault((card, paper_name.get(metric, metric), entry["protocol"]), []).append(value)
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


def build_topic(folder, ours):
    papers, results = [], []
    for path in sorted(folder.glob("*.yaml")):
        paper = yaml.safe_load(path.read_text("utf-8"))
        # only the values of a method paper are values of its model: a comparative study or a thesis runs other models
        own = paper["paper"]["type"] == "method" and paper["tysirai_model"]
        model = paper["tysirai_model"].split("@")[0] if own else None
        papers.append({"id": f"{folder.name}/{path.stem}", **paper["paper"], **{k: paper[k] for k in ("method", "taxonomy", "code", "weights", "tysirai_model", "notes")}})
        for result in paper["results"]:
            # tysirai_model is the model of the paper as a whole: a result that names its own model (one size of a family) is not joined through it
            joined = join(result, None if "method" in result else model, ours)
            results.append({"paper": f"{folder.name}/{path.stem}", "method": result.get("method", paper["method"]), **{k: v for k, v in result.items() if k != "method"}, **joined})
    tested = {r["paper"] for r in results if r["ours"]}
    coverage = {
        "papers": len(papers),
        "by_type": {t: sum(p["type"] == t for p in papers) for t in sorted({p["type"] for p in papers})},
        "papers_with_our_model": sum(p["tysirai_model"] is not None for p in papers),
        "papers_with_our_value": len(tested),
        "values": len(results),
        "values_checked": sum(r["checked"] for r in results),
    }
    return {"schema": "literature-table/1", "topic": folder.name, "tolerance": TOLERANCE, "tolerance_points": TOLERANCE_POINTS, "coverage": coverage, "papers": papers, "results": results}


def load_modalities(root):
    """The modalities of modalities.yaml, in the order of the file."""
    modalities = yaml.safe_load((root / "modalities.yaml").read_text("utf-8"))["modalities"]
    ids = [m["name"] for m in modalities]
    bad = sorted({i for i in ids if ids.count(i) > 1 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", i)})
    axes = {m["name"]: m.get("axes") for m in modalities}
    bad += [m["name"] for m in modalities if "parent" in m and (m["parent"] == m["name"] or axes.get(m["parent"]) != m.get("axes"))]
    if bad or not all(m.get("title") and m.get("definition") and isinstance(m.get("axes"), list) for m in modalities):
        raise SystemExit(f"modalities.yaml: every modality needs a title, a definition, a list of axes, its own name in lowercase with hyphens, and the axes of its parent if it has one {bad}")
    return modalities


def load_tasks(root, modalities):
    """The tasks of tasks.yaml by name, each with a count of papers that build() fills and with `excludes` on both tasks of a pair."""
    tasks = yaml.safe_load((root / "tasks.yaml").read_text("utf-8"))["tasks"]
    ids = [t["name"] for t in tasks]
    bad = sorted({i for i in ids if ids.count(i) > 1 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", i)})
    if bad or not all(t.get("title") and t.get("domain") and t.get("definition") for t in tasks):
        raise SystemExit(f"tasks.yaml: every task needs a title, a domain, a definition and its own name in lowercase with hyphens {bad}")
    bad = [t["name"] for t in tasks if not t.get("input_modality") or set(t["input_modality"]) - {m["name"] for m in modalities}]
    bad += [f"{t['name']} excludes {e}" for t in tasks for e in t.get("excludes", []) if e not in ids or e == t["name"]]
    if bad:
        raise SystemExit(f"tasks.yaml: input_modality takes names of modalities.yaml, and excludes takes names of other listed tasks: {bad}")
    pairs = {(t["name"], e) for t in tasks for e in t.get("excludes", [])}
    pairs |= {(b, a) for a, b in pairs}  # written on one task, true for both
    return {t["name"]: {**t, "excludes": sorted(e for a, e in pairs if a == t["name"]), "papers": 0} for t in tasks}


def build(root, out, boards):
    out.mkdir(parents=True, exist_ok=True)
    modalities = load_modalities(root)
    tasks = load_tasks(root, modalities)
    topics = []
    for folder in sorted(p for p in root.iterdir() if p.is_dir() and p.name not in NOT_TOPICS and p.name[0] not in "._"):
        ours = load_board(boards[folder.name], folder.name) if folder.name in boards else None
        table = build_topic(folder, ours)
        for paper in table["papers"]:
            # a topic is a task: the folder has the name of the task, and its files name this task
            if folder.name not in tasks or paper["taxonomy"]["task"] != folder.name:
                raise SystemExit(f"{paper['id']}: the folder and taxonomy.task must be the same name of tasks.yaml")
            tasks[folder.name]["papers"] += 1
        table["board"] = boards.get(folder.name)
        (out / f"{folder.name}.json").write_text(json.dumps(table, indent=1, ensure_ascii=False) + "\n", "utf-8")
        if folder.name in OLD_NAMES:
            shutil.copy(out / f"{folder.name}.json", out / f"{OLD_NAMES[folder.name]}.json")
        topics.append({"topic": folder.name, "file": f"{folder.name}.json", **table["coverage"]})
    (out / "index.json").write_text(json.dumps({"schema": "literature-index/1", "topics": topics, "tasks": list(tasks.values()), "modalities": modalities}, indent=1, ensure_ascii=False) + "\n", "utf-8")
    shutil.copy(ROOT / "tools" / "page.html", out / "index.html")
    return topics


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default="build", type=pathlib.Path)
    args = parser.parse_args()
    for topic in build(ROOT, args.out, json.loads((ROOT / "tools" / "boards.json").read_text("utf-8"))):
        print(topic)

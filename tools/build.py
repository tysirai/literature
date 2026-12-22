"""Build the literature tables: one JSON file per topic, an index and a static page.

Each reported value is joined with the TysirAI leaderboard of the topic, when the paper names a
model of ours (`tysirai_model`) and the board has this model on the same dataset card.

Usage: python tools/build.py [--out build]
The boards are read from the base URLs of tools/boards.json (board.json and results.jsonl).
"""

import argparse
import json
import pathlib
import shutil
import statistics
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOT_TOPICS = {"schema", "tools", "build"}
# shortcut: one relative tolerance for every metric, replace by a tolerance per metric when a second metric is recorded
TOLERANCE = 0.05


def read_url(url):
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read().decode("utf-8")


def load_board(base):
    """Return {(model, dataset card name, metric): (mean value, protocol)} of one published board."""
    board = json.loads(read_url(f"{base}/board.json"))
    rows = [json.loads(line) for line in read_url(f"{base}/results.jsonl").splitlines() if line.strip()]
    ours = {}
    for row in rows:
        cells = {}
        for entry in board["datasets"]:
            card = entry["card"].split("/")[-1].split("@")[0]
            for metric, value in row["datasets"].get(entry["name"], {}).items():
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    cells.setdefault((card, metric, entry["protocol"]), []).append(value)
        for (card, metric, protocol), values in cells.items():
            # a protocol with several test sets of one card (the 5 splits of UTKFace) gives their mean
            ours[(row["model"], card, metric)] = (statistics.fmean(values), protocol)
    return ours


def join(result, model, ours):
    """Add our value, the protocol match and the status to one reported result."""
    found = ours.get((model, result["dataset"], result["metric"])) if model else None
    if model is None:
        return {"ours": None, "protocol_match": None, "status": "not_covered"}
    if found is None:
        return {"ours": None, "protocol_match": None, "status": "not_on_board"}
    value, protocol = found
    if result["protocol_id"] != protocol:
        # a value under another protocol is shown, never judged
        return {"ours": {"value": value, "protocol": protocol}, "protocol_match": "different", "status": "other_protocol"}
    close = abs(value - result["value"]) <= TOLERANCE * abs(result["value"])
    return {"ours": {"value": value, "protocol": protocol}, "protocol_match": "same", "status": "reproduced" if close else "differs"}


def build_topic(folder, ours):
    papers, results = [], []
    for path in sorted(folder.glob("*.yaml")):
        paper = yaml.safe_load(path.read_text("utf-8"))
        model = paper["tysirai_model"].split("@")[0] if paper["tysirai_model"] else None
        papers.append({"id": f"{folder.name}/{path.stem}", **paper["paper"], **{k: paper[k] for k in ("method", "taxonomy", "code", "weights", "tysirai_model", "notes")}})
        for result in paper["results"]:
            results.append({"paper": f"{folder.name}/{path.stem}", "method": result.get("method", paper["method"]), **{k: v for k, v in result.items() if k != "method"}, **join(result, model, ours)})
    tested = {r["paper"] for r in results if r["ours"]}
    coverage = {
        "papers": len(papers),
        "by_type": {t: sum(p["type"] == t for p in papers) for t in sorted({p["type"] for p in papers})},
        "papers_with_our_model": sum(p["tysirai_model"] is not None for p in papers),
        "papers_with_our_value": len(tested),
        "values": len(results),
        "values_checked": sum(r["checked"] for r in results),
    }
    return {"schema": "literature-table/1", "topic": folder.name, "tolerance": TOLERANCE, "coverage": coverage, "papers": papers, "results": results}


def build(root, out, boards):
    out.mkdir(parents=True, exist_ok=True)
    topics = []
    for folder in sorted(p for p in root.iterdir() if p.is_dir() and p.name not in NOT_TOPICS and p.name[0] not in "._"):
        ours = load_board(boards[folder.name]) if folder.name in boards else {}
        table = build_topic(folder, ours)
        table["board"] = boards.get(folder.name)
        (out / f"{folder.name}.json").write_text(json.dumps(table, indent=1, ensure_ascii=False) + "\n", "utf-8")
        topics.append({"topic": folder.name, "file": f"{folder.name}.json", **table["coverage"]})
    (out / "index.json").write_text(json.dumps({"schema": "literature-index/1", "topics": topics}, indent=1) + "\n", "utf-8")
    shutil.copy(ROOT / "tools" / "page.html", out / "index.html")
    return topics


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default="build", type=pathlib.Path)
    args = parser.parse_args()
    for topic in build(ROOT, args.out, json.loads((ROOT / "tools" / "boards.json").read_text("utf-8"))):
        print(topic)

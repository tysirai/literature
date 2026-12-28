"""Self-check of tools/mirror.py without the Hub. Usage: python tools/test_mirror.py"""

import hashlib
import json
import pathlib
import tempfile

import mirror

CARD = """---
license: apache-2.0
tags:
- literature
- old
---
Mirror at commit `abc1234`. Text.

| Path | Content |
|---|---|
| `old/` | One folder per task |
| `datasets.yaml` | Names |

| Topic | Papers | Values | Checked |
|---|---|---|---|
| old | 1 | 2 | 0 |

End.
"""
topics = [{"topic": "a-b", "papers": 3, "values": 4, "values_checked": 1}, {"topic": "c", "papers": 5, "values": 6, "values_checked": 0}]
card = mirror.update_card(CARD, topics, "0123456789")
assert "at commit `0123456`" in card and "- vision-language-models\n- a-b\n- c\n---\n" in card
assert "| `a-b/`, `c/` | One folder per task |\n| `datasets.yaml` | Names |" in card
assert "| a-b | 3 | 4 | 1 |\n| c | 5 | 6 | 0 |\n\nEnd.\n" in card and "`old/`" not in card and "- old" not in card and "| old" not in card
assert mirror.update_card(card, topics, "0123456789") == card

for card, sizes in [("no places", topics), (CARD, [])]:  # a card that changed its form, and an empty index, stop the upload
    try:
        with tempfile.TemporaryDirectory() as tmp:
            (pathlib.Path(tmp) / "index.json").write_text(json.dumps({"topics": sizes}), "utf-8")
            mirror.update_card(card, sizes, "0123456") if sizes else mirror.stage(mirror.ROOT, pathlib.Path(tmp), pathlib.Path(tmp))
    except SystemExit:
        continue
    raise AssertionError("accepted")

with tempfile.TemporaryDirectory() as tmp:
    root, build, out = (pathlib.Path(tmp) / n for n in ["root", "build", "out"])
    for d in [root / "a-b", root / "schema", root / "tools", build, out]:
        d.mkdir(parents=True)
    for f in ["a-b/2020-x.yaml", "schema/s.json", "tools/t.py", "datasets.yaml", "template.yaml", "LICENSE", "README.md"]:
        (root / f).write_text("x", "utf-8")
    (build / "index.json").write_text(json.dumps({"topics": topics[:1]}), "utf-8")
    (build / "a-b.json").write_text("{}", "utf-8")
    (build / "index.html").write_text("x", "utf-8")
    mirror.stage(root, build, out)
    assert sorted(p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()) == [
        "LICENSE", "a-b/2020-x.yaml", "datasets.yaml", "schema/s.json", "tables/a-b.json", "tables/index.json", "template.yaml"]
    mirror.write_manifest(out, "v2")
    record = json.loads((out / "manifest.json").read_text("utf-8"))
    assert record["version"] == "v2" and list(record["files"]) == ["tables/a-b.json", "tables/index.json"]
    assert record["files"]["tables/a-b.json"] == hashlib.sha256(b"{}").hexdigest()

mirror.check_next("v1", ["other"])
mirror.check_next("v11", ["v9", "v10"])
for version in ["v10", "v12", "11", "v011"]:  # published, skipped, and two that are no version
    try:
        mirror.check_next(version, ["v9", "v10"])
    except SystemExit:
        continue
    raise AssertionError(version)
print("ok")

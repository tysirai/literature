"""Self-check of tools/build.py on a small topic and a small board. Usage: python tools/test_build.py"""

import itertools
import json
import pathlib
import re
import tempfile

import yaml

import build


def paper(model, results, kind="method"):
    return {"schema": "literature/1", "paper": {"type": kind, "title": "T", "authors": ["A B"], "year": 2020, "venue": None, "doi": None, "arxiv": None},
            "method": "M" if kind == "method" else None, "taxonomy": {"task": "facial-age-estimation"}, "code": None, "weights": None, "tysirai_model": model, "results": results, "notes": None}


def result(dataset, value, protocol_id=None, **more):
    return {"dataset": dataset, "protocol_stated": "p", "protocol_id": protocol_id, "metric": "mae", "value": value, "source": "Table 1", "checked": False, **more}


assert build.close("mae", 4.0, 4.1) and not build.close("mae", 4.0, 4.3)
assert build.close("cs@5", 89.5, 90.0) and not build.close("cs@5", 87.0, 90.0)  # 3 points is within 5 %
assert build.close("f1", 85.5, 86.0) and not build.close("f1", 83.0, 86.0) and build.to_paper_unit("f1", 0.86) == 86.0
percent = [build.in_percent({"metric": m, "protocol_stated": p}) for m, p in [("miou", "Test set."), ("ap", "Test set. Ratio. ResNet-50."), ("accuracy", "Sampling ratio 0.3."), ("mae", "Test set.")]]
assert percent == [True, False, True, False], percent

def refused(*papers):
    """The message of check_names for papers given as (id, title, doi, arxiv), or an empty string."""
    try:
        build.check_names([{"id": i, "title": t, "authors": ["A B"], "doi": d, "arxiv": a} for i, t, d, a in papers])
    except SystemExit as error:
        return str(error)
    return ""


assert not refused(("x/2020-b-m", "One", "10.1/A", None), ("y/2020-b-m", "One.", None, "2001.00001"), ("y/2020-b-n", "Two", None, None))  # one paper, one name
assert "same paper" in refused(("x/2020-b-m", "One", "10.1/A", None), ("y/2020-b-net", "Uno", "10.1/a", None))
assert "same paper" in refused(("x/2020-b-m", "One", None, "2001.00001"), ("y/2020-b-net", "Uno", None, "2001.00001v2"))
assert "same paper" in refused(("x/2020-b-m", "One", None, None), ("y/2020-b-net", "ONE", None, None))
assert "different papers" in refused(("x/2020-b-m", "One", None, "2001.00001"), ("y/2020-b-m", "Two", None, "2001.00002"))
linked = [("x/2020-b-m", "One", "10.1/A", None), ("y/2020-b-m", "Two", None, "2001.00001"), ("z/2020-b-m", "Three", "10.1/A", "2001.00001")]
assert not any(refused(*order) for order in itertools.permutations(linked))  # the third file joins the other two, in any order

with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    (tmp / "board").mkdir()
    (tmp / "board" / "board.json").write_text(json.dumps({"datasets": [
        {"name": "split0", "card": "tysirai/U-Age@v1", "protocol": "age/u@v1"},
        {"name": "split1", "card": "tysirai/U-Age@v1", "protocol": "age/u@v1"},
        {"name": "C", "card": "tysirai/C-Age@v1", "protocol": "age/c@v1"}]}), "utf-8")
    (tmp / "board" / "results.jsonl").write_text(json.dumps({"model": "tysirai/Ours", "datasets": {
        "split0": {"mae": 3.0, "n": 10}, "split1": {"mae": 5.0}, "C": {"mae": 2.0, "cs@5": 0.75, "class_accuracy": 0.5, "one_off": 0.9, "mae_by_group": {}}}}) + "\n" + json.dumps({"model": "tysirai/Small", "datasets": {"C": {"mae": 6.0}}}) + "\n", "utf-8")
    (tmp / "repo" / "facial-age-estimation").mkdir(parents=True)
    (tmp / "repo" / "_hidden").mkdir()
    files = {
        "2020-a-m": paper("tysirai/Ours@v1", [result("U-Age", 4.1, "age/u@v1"), result("U-Age", 9.0, "age/u@v1"), result("C-Age", 2.0), result("C-Age", 2.0, "age/other@v1"), result("X-Age", 1.0)]),
        "2021-b-m": paper(None, [result("C-Age", 2.0), result("C-Age", 6.0, "age/c@v1", method="M-Small", tysirai_model="tysirai/Small")]),
        "2024-e-family": paper("tysirai/Ours@v1", [result("C-Age", 2.0, "age/c@v1"), result("C-Age", 2.0, "age/c@v1", method="M-Large"), result("C-Age", 6.0, "age/c@v1", method="M-Small", tysirai_model="tysirai/Small@v1")]),
        "2022-c-study": paper("tysirai/Ours", [result("C-Age", 2.5, method="M", method_paper="facial-age-estimation/2020-a-m")], kind="comparative"),
        "2023-d-survey": paper(None, [], kind="review"),
    }
    (tmp / "catalog").mkdir()
    (tmp / "catalog" / "tasks.yaml").write_text(yaml.safe_dump({"tasks": [{"name": "facial-age-estimation", "title": "T", "domain": "d", "definition": "D", "input_modality": ["image"], "excludes": ["u"]}, {"name": "u", "title": "U", "domain": "d", "definition": "D", "input_modality": ["audio"]}]}), "utf-8")
    (tmp / "catalog" / "modalities.yaml").write_text(yaml.safe_dump({"modalities": [{"name": "image", "title": "I", "axes": ["C", "H", "W"], "definition": "D"}, {"name": "audio", "title": "A", "axes": ["T", "C"], "definition": "D"}]}), "utf-8")
    for name, content in files.items():
        content["paper"]["title"] = name  # five papers, not one under five names
        (tmp / "repo" / "facial-age-estimation" / f"{name}.yaml").write_text(yaml.safe_dump(content), "utf-8")
    build.build(tmp / "repo", tmp / "out", {"facial-age-estimation": (tmp / "board").as_uri()}, tmp / "catalog")
    readme = tmp / "repo" / "facial-age-estimation" / "README.md"
    readme.write_text("[a](2020-a-m.yaml) [b](2020-gone.yaml)", "utf-8")
    try:
        build.build(tmp / "repo", tmp / "out2", {}, tmp / "catalog")
        raise AssertionError("a link to a missing file was accepted")
    except SystemExit as error:
        assert "2020-gone.yaml" in str(error)
    readme.unlink()
    table = json.loads((tmp / "out" / "facial-age-estimation.json").read_text("utf-8"))
    got = [(r["paper"].split("/")[1], r["dataset"], r["status"], r["protocol_match"], r["ours"] and r["ours"]["value"]) for r in table["results"]]
    assert got == [
        ("2020-a-m", "U-Age", "reproduced", "same", 4.0),      # mean of the two splits, within 5 % of 4.1
        ("2020-a-m", "U-Age", "differs", "same", 4.0),
        ("2020-a-m", "C-Age", "not_comparable", "unknown", 2.0),  # equal values, but the paper states no protocol of ours
        ("2020-a-m", "C-Age", "not_comparable", "different", 2.0),
        ("2020-a-m", "X-Age", "not_on_board", None, None),
        ("2021-b-m", "C-Age", "not_covered", None, None),
        ("2021-b-m", "C-Age", "reproduced", "same", 6.0),      # only the result names a model
        ("2022-c-study", "C-Age", "not_covered", None, None),   # a second run of a method is not our model
        ("2024-e-family", "C-Age", "reproduced", "same", 2.0),
        ("2024-e-family", "C-Age", "not_covered", None, None),  # another model of the family is not the model of tysirai_model
        ("2024-e-family", "C-Age", "reproduced", "same", 6.0),  # the model of the result, not the one of the paper
    ], got
    assert {r["percent"] for r in table["results"]} == {False}  # mae
    for page in ["index.html", "tasks/index.html", "facial-age-estimation/index.html"]:  # each page finds the script and the tables from its own folder
        text = (tmp / "out" / page).read_text("utf-8")
        script, root = re.search(r'<script src="([^"]+)"', text)[1], re.search(r'const root = "([^"]*)"', text)[1]
        assert ((tmp / "out" / page).parent / script).is_file() and ((tmp / "out" / page).parent / root / "index.json").is_file() and "__" not in script + root, page
    assert table["results"][7]["method"] == "M" and table["results"][0]["method"] == "M"
    assert build.load_board((tmp / "board").as_uri(), "facial-age-estimation")[("tysirai/Ours", "C-Age", "cs@5")] == {"age/c@v1": 75.0}  # share to percent
    board = build.load_board((tmp / "board").as_uri(), "facial-age-estimation")  # the group accuracies of the board, under the names of the paper files
    assert board[("tysirai/Ours", "C-Age", "accuracy")] == {"age/c@v1": 50.0} and board[("tysirai/Ours", "C-Age", "accuracy_one_off")] == {"age/c@v1": 90.0}
    assert ("tysirai/Ours", "C-Age", "class_accuracy") not in board
    assert ("tysirai/Ours", "C-Age", "class_accuracy") in build.load_board((tmp / "board").as_uri(), "visual-question-answering")  # the map of age is not applied to another topic
    (tmp / "one").mkdir()  # a board of one protocol names it once, not per test set
    (tmp / "one" / "board.json").write_text(json.dumps({"protocol": {"ref": "brain/f@v1"}, "datasets": [{"name": "F", "card": "tysirai/F-Cls@v1"}]}), "utf-8")
    (tmp / "one" / "results.jsonl").write_text(json.dumps({"model": "tysirai/P", "datasets": {"F": {"accuracy": 0.93, "f1_macro": 0.92}}}) + "\n", "utf-8")
    one = build.load_board((tmp / "one").as_uri(), "brain-tumor-classification")
    assert one[("tysirai/P", "F-Cls", "accuracy")] == {"brain/f@v1": 93.0} and one[("tysirai/P", "F-Cls", "f1")] == {"brain/f@v1": 92.0}, one
    build.build(tmp / "repo", tmp / "out2", {}, tmp / "catalog")
    statuses = {r["status"] for r in json.loads((tmp / "out2" / "facial-age-estimation.json").read_text("utf-8"))["results"]}
    assert statuses == {"no_board", "not_covered"}, statuses  # no board configured is not the same as not on the board
    assert table["coverage"] == {"papers": 5, "by_type": {"comparative": 1, "method": 3, "review": 1}, "papers_with_our_model": 4,
                                 "papers_with_our_value": 3, "values": 11, "datasets": 3, "values_checked": 0}, table["coverage"]
    assert [(t["topic"], t["datasets"], len(t["dataset_names"])) for t in json.loads((tmp / "out" / "index.json").read_text("utf-8"))["topics"]] == [("facial-age-estimation", 3, 3)]
    assert "C-Age" in json.loads((tmp / "out" / "index.json").read_text("utf-8"))["topics"][0]["dataset_names"]
    pages = {name: (tmp / "out" / name / "index.html").read_text("utf-8") for name in ("", "tasks", "facial-age-estimation")}
    assert ['data-page="home"' in pages[""], 'data-page="tasks"' in pages["tasks"], 'data-page="task" data-topic="facial-age-estimation"' in pages["facial-age-estimation"]] == [True] * 3
    assert "<h1>T</h1>" in pages["facial-age-estimation"] and "11 values reported by 5 papers on 3 datasets" in pages["facial-age-estimation"]  # the title of the task, from tasks.yaml
    assert not any("__" in text.split("<script>")[0] for text in pages.values())  # every field of the template is filled
    assert not (tmp / "out" / "u").exists()  # a task without papers has no page
    assert (tmp / "out" / "age.json").read_bytes() == (tmp / "out" / "facial-age-estimation.json").read_bytes()  # the old address
    assert [(t["name"], t["papers"]) for t in json.loads((tmp / "out" / "index.json").read_text("utf-8"))["tasks"]] == [("facial-age-estimation", 5), ("u", 0)]  # a task is listed before it has papers
    assert json.loads((tmp / "out" / "index.json").read_text("utf-8"))["tasks"][1]["excludes"] == ["facial-age-estimation"]  # the pair is on both tasks
    assert [m["name"] for m in json.loads((tmp / "out" / "index.json").read_text("utf-8"))["modalities"]] == ["image", "audio"]
    # a paper in two topics, with the arXiv id in one file and the DOI too in the other, has one page; a paper in one topic has none
    (tmp / "repo" / "u").mkdir()
    both = tmp / "repo" / "facial-age-estimation" / "2026-g-m.yaml"
    one, two = paper(None, [result("C-Age", 2.0)]), {**paper(None, []), "taxonomy": {"task": "u"}, "code": "https://x.org/a"}
    one["paper"].update(title="G", arxiv="2001.00001")
    two["paper"].update(title="G.", arxiv="2001.00001v2", doi="10.1/g", year=2021)
    both.write_text(yaml.safe_dump(one), "utf-8")
    (tmp / "repo" / "u" / "2026-g-m.yaml").write_text(yaml.safe_dump(two), "utf-8")
    build.build(tmp / "repo", tmp / "pages", {}, tmp / "catalog")
    assert [p.name for p in (tmp / "pages" / "papers").iterdir()] == ["2026-g-m"]
    assert json.loads((tmp / "pages" / "site.json").read_text("utf-8"))["papers"] == {"2026-g-m": ["facial-age-estimation", "u"]}
    page = json.loads((tmp / "pages" / "papers" / "2026-g-m" / "paper.json").read_text("utf-8"))
    assert [(e["topic"], len(e["results"])) for e in page["entries"]] == [("facial-age-estimation", 1), ("u", 0)]
    assert 'src="../../export.js"' in (tmp / "pages" / "papers" / "2026-g-m" / "index.html").read_text("utf-8")
    lines = build.differences("2026-g-m", [(e["topic"], e["paper"], e["results"]) for e in page["entries"]])
    assert [line.split(": ")[1] for line in lines] == ["year", "doi", "code"], lines  # the title and the arXiv id are the same in another form
    both.unlink()
    (tmp / "repo" / "u" / "2026-g-m.yaml").unlink()
    (tmp / "repo" / "u").rmdir()
    # a dataset renamed in the catalog: the papers and the board still have the old name, and are joined under the new one
    (tmp / "catalog" / "names.yaml").write_text(yaml.safe_dump({"renamed": {"tysirai/U-Age": "tysirai/U"}}), "utf-8")
    build.build(tmp / "repo", tmp / "renamed", {"facial-age-estimation": (tmp / "board").as_uri()}, tmp / "catalog")
    before, after = (json.loads((tmp / out / "facial-age-estimation.json").read_text("utf-8"))["results"] for out in ("out", "renamed"))
    assert after == [{**r, "dataset": {"U-Age": "U"}.get(r["dataset"], r["dataset"])} for r in before] and after != before
    (tmp / "repo" / "facial-age-estimation" / "2025-f-m.yaml").write_text(yaml.safe_dump({**paper(None, []), "taxonomy": {"task": "u"}}), "utf-8")
    try:
        build.build(tmp / "repo", tmp / "out3", {}, tmp / "catalog")
        raise AssertionError("a paper file of another task than its folder was accepted")
    except SystemExit as error:
        assert "2025-f-m" in str(error), error
print("build: ok")

"""Self-check of tools/build.py on a small topic and a small board. Usage: python tools/test_build.py"""

import json
import pathlib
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

with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    (tmp / "board").mkdir()
    (tmp / "board" / "board.json").write_text(json.dumps({"datasets": [
        {"name": "split0", "card": "tysirai/U-Age@v1", "protocol": "age/u@v1"},
        {"name": "split1", "card": "tysirai/U-Age@v1", "protocol": "age/u@v1"},
        {"name": "C", "card": "tysirai/C-Age@v1", "protocol": "age/c@v1"}]}), "utf-8")
    (tmp / "board" / "results.jsonl").write_text(json.dumps({"model": "tysirai/Ours", "datasets": {
        "split0": {"mae": 3.0, "n": 10}, "split1": {"mae": 5.0}, "C": {"mae": 2.0, "cs@5": 0.75, "class_accuracy": 0.5, "one_off": 0.9, "mae_by_group": {}}}}) + "\n", "utf-8")
    (tmp / "repo" / "facial-age-estimation").mkdir(parents=True)
    (tmp / "repo" / "_hidden").mkdir()
    files = {
        "2020-a-m": paper("tysirai/Ours@v1", [result("U-Age", 4.1, "age/u@v1"), result("U-Age", 9.0, "age/u@v1"), result("C-Age", 2.0), result("C-Age", 2.0, "age/other@v1"), result("X-Age", 1.0)]),
        "2021-b-m": paper(None, [result("C-Age", 2.0)]),
        "2024-e-family": paper("tysirai/Ours@v1", [result("C-Age", 2.0, "age/c@v1"), result("C-Age", 2.0, "age/c@v1", method="M-Large")]),
        "2022-c-study": paper("tysirai/Ours", [result("C-Age", 2.5, method="M", method_paper="facial-age-estimation/2020-a-m")], kind="comparative"),
        "2023-d-survey": paper(None, [], kind="review"),
    }
    (tmp / "repo" / "tasks.yaml").write_text(yaml.safe_dump({"tasks": [{"name": "facial-age-estimation", "title": "T", "domain": "d", "definition": "D", "input_modality": ["image"], "excludes": ["u"]}, {"name": "u", "title": "U", "domain": "d", "definition": "D", "input_modality": ["audio"]}]}), "utf-8")
    (tmp / "repo" / "modalities.yaml").write_text(yaml.safe_dump({"modalities": [{"name": "image", "title": "I", "axes": ["C", "H", "W"], "definition": "D"}, {"name": "audio", "title": "A", "axes": ["T", "C"], "definition": "D"}]}), "utf-8")
    for name, content in files.items():
        (tmp / "repo" / "facial-age-estimation" / f"{name}.yaml").write_text(yaml.safe_dump(content), "utf-8")
    build.build(tmp / "repo", tmp / "out", {"facial-age-estimation": (tmp / "board").as_uri()})
    table = json.loads((tmp / "out" / "facial-age-estimation.json").read_text("utf-8"))
    got = [(r["paper"].split("/")[1], r["dataset"], r["status"], r["protocol_match"], r["ours"] and r["ours"]["value"]) for r in table["results"]]
    assert got == [
        ("2020-a-m", "U-Age", "reproduced", "same", 4.0),      # mean of the two splits, within 5 % of 4.1
        ("2020-a-m", "U-Age", "differs", "same", 4.0),
        ("2020-a-m", "C-Age", "not_comparable", "unknown", 2.0),  # equal values, but the paper states no protocol of ours
        ("2020-a-m", "C-Age", "not_comparable", "different", 2.0),
        ("2020-a-m", "X-Age", "not_on_board", None, None),
        ("2021-b-m", "C-Age", "not_covered", None, None),
        ("2022-c-study", "C-Age", "not_covered", None, None),   # a second run of a method is not our model
        ("2024-e-family", "C-Age", "reproduced", "same", 2.0),
        ("2024-e-family", "C-Age", "not_covered", None, None),  # another model of the family is not the model of tysirai_model
    ], got
    assert table["results"][6]["method"] == "M" and table["results"][0]["method"] == "M"
    assert build.load_board((tmp / "board").as_uri(), "facial-age-estimation")[("tysirai/Ours", "C-Age", "cs@5")] == {"age/c@v1": 75.0}  # share to percent
    board = build.load_board((tmp / "board").as_uri(), "facial-age-estimation")  # the group accuracies of the board, under the names of the paper files
    assert board[("tysirai/Ours", "C-Age", "accuracy")] == {"age/c@v1": 50.0} and board[("tysirai/Ours", "C-Age", "accuracy_one_off")] == {"age/c@v1": 90.0}
    assert ("tysirai/Ours", "C-Age", "class_accuracy") not in board
    assert ("tysirai/Ours", "C-Age", "class_accuracy") in build.load_board((tmp / "board").as_uri(), "visual-question-answering")  # the map of age is not applied to another topic
    build.build(tmp / "repo", tmp / "out2", {})
    statuses = {r["status"] for r in json.loads((tmp / "out2" / "facial-age-estimation.json").read_text("utf-8"))["results"]}
    assert statuses == {"no_board", "not_covered"}, statuses  # no board configured is not the same as not on the board
    assert table["coverage"] == {"papers": 5, "by_type": {"comparative": 1, "method": 3, "review": 1}, "papers_with_our_model": 3,
                                 "papers_with_our_value": 2, "values": 9, "values_checked": 0}, table["coverage"]
    assert [t["topic"] for t in json.loads((tmp / "out" / "index.json").read_text("utf-8"))["topics"]] == ["facial-age-estimation"]
    assert (tmp / "out" / "index.html").is_file()
    assert (tmp / "out" / "age.json").read_bytes() == (tmp / "out" / "facial-age-estimation.json").read_bytes()  # the old address
    assert [(t["name"], t["papers"]) for t in json.loads((tmp / "out" / "index.json").read_text("utf-8"))["tasks"]] == [("facial-age-estimation", 5), ("u", 0)]  # a task is listed before it has papers
    assert json.loads((tmp / "out" / "index.json").read_text("utf-8"))["tasks"][1]["excludes"] == ["facial-age-estimation"]  # the pair is on both tasks
    assert [m["name"] for m in json.loads((tmp / "out" / "index.json").read_text("utf-8"))["modalities"]] == ["image", "audio"]
    (tmp / "repo" / "facial-age-estimation" / "2025-f-m.yaml").write_text(yaml.safe_dump({**paper(None, []), "taxonomy": {"task": "u"}}), "utf-8")
    try:
        build.build(tmp / "repo", tmp / "out3", {})
        raise AssertionError("a paper file of another task than its folder was accepted")
    except SystemExit as error:
        assert "2025-f-m" in str(error), error
    for wrong in ({"input_modality": ["picture"]}, {"excludes": ["unlisted"]}, {"excludes": ["x"]}):
        (tmp / "repo" / "tasks.yaml").write_text(yaml.safe_dump({"tasks": [{"name": "x", "title": "X", "domain": "d", "definition": "D", "input_modality": ["image"], **wrong}]}), "utf-8")
        try:
            build.load_tasks(tmp / "repo", build.load_modalities(tmp / "repo"))
            raise AssertionError(f"accepted: {wrong}")
        except SystemExit as error:
            assert "tasks.yaml" in str(error), error
    (tmp / "repo" / "modalities.yaml").write_text(yaml.safe_dump({"modalities": [{"name": "image", "title": "I", "definition": "D"}]}), "utf-8")
    try:
        build.load_modalities(tmp / "repo")
        raise AssertionError("a modality without axes was accepted")
    except SystemExit as error:
        assert "modalities.yaml" in str(error), error
    image = {"name": "image", "title": "I", "axes": ["C", "H", "W"], "definition": "D"}
    face = {"name": "face", "title": "F", "axes": ["C", "H", "W"], "definition": "D", "parent": "image"}
    (tmp / "repo" / "modalities.yaml").write_text(yaml.safe_dump({"modalities": [image, face]}), "utf-8")
    assert build.load_modalities(tmp / "repo")[1]["parent"] == "image"
    for wrong in ([face], [image, {**face, "axes": ["H", "W"]}]):  # a parent that is not listed, other axes than the parent
        (tmp / "repo" / "modalities.yaml").write_text(yaml.safe_dump({"modalities": wrong}), "utf-8")
        try:
            build.load_modalities(tmp / "repo")
            raise AssertionError(f"accepted: {wrong}")
        except SystemExit as error:
            assert "modalities.yaml" in str(error), error
print("build: ok")

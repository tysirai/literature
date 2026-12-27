"""Copy the repository and the built tables to the Hub mirror (dataset tysirai/literature).

Usage: HF_TOKEN=... python tools/mirror.py <folder of tools/build.py> <commit> [--dry-run]
"""

import json
import pathlib
import re
import shutil
import sys
import tempfile

REPO = "tysirai/literature"
ROOT = pathlib.Path(__file__).resolve().parent.parent
FIXED_TAGS = ["literature", "leaderboard", "age-estimation", "vision-language-models"]


def update_card(card, topics, commit):
    """The card of the mirror with the commit, the tags, the folder list and the counts of the index; its other text is kept."""
    names = [t["topic"] for t in topics]
    folders = ", ".join(f"`{n}/`" for n in names)
    counts = "".join(f"| {t['topic']} | {t['papers']} | {t['values']} | {t['values_checked']} |\n" for t in topics)
    for part, pattern, new in [
        ("commit", r"at commit `[0-9a-f]+`", f"at commit `{commit[:7]}`"),
        ("tags", r"(?m)^tags:\n(?:- .*\n)+", "tags:\n" + "".join(f"- {n}\n" for n in FIXED_TAGS + names)),
        ("folder list", r"(?m)^\| `[a-z0-9-]+/`(?:, `[a-z0-9-]+/`)* \| One folder per task", f"| {folders} | One folder per task"),
        ("counts", r"(?m)^(\| Topic \| Papers \| Values \| Checked \|\n\|[-|]+\|\n)(?:\| .*\n)+", lambda m: m.group(1) + counts),
    ]:
        card, n = re.subn(pattern, new, card)
        if n != 1:
            sys.exit(f"The card of {REPO} has {n} places for the {part}, expected 1")
    return card


def stage(root, build, out):
    """Copy the topics, the shared files and the tables to `out`, and return the topics of the index."""
    topics = json.loads((build / "index.json").read_text("utf-8"))["topics"]
    if not topics:
        sys.exit("The index has no topic: nothing is uploaded, since an upload would empty the mirror")
    for folder in [t["topic"] for t in topics] + ["schema"]:
        shutil.copytree(root / folder, out / folder)
    for name in ["datasets.yaml", "template.yaml", "LICENSE"]:
        shutil.copy(root / name, out / name)
    (out / "tables").mkdir()
    for name in ["index"] + [t["topic"] for t in topics]:
        shutil.copy(build / f"{name}.json", out / "tables")
    return topics


def main(build, commit, dry_run):
    from huggingface_hub import HfApi, hf_hub_download

    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp)
        topics = stage(ROOT, pathlib.Path(build), out)
        card = pathlib.Path(hf_hub_download(REPO, "README.md", repo_type="dataset")).read_text("utf-8")
        (out / "README.md").write_text(update_card(card, topics, commit), "utf-8", newline="\n")
        print(len(topics), "topics,", sum(p.is_file() for p in out.rglob("*")), "files")
        if not dry_run:
            # delete_patterns="*": a file that is not in the repository any more leaves the mirror too
            done = HfApi().upload_folder(repo_id=REPO, repo_type="dataset", folder_path=out, delete_patterns="*",
                                         commit_message=f"Mirror of {REPO} at {commit[:7]}")
            print(done.oid)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], "--dry-run" in sys.argv)

"""Copy the repository and the built tables to the Hub mirror (dataset tysirai/literature).

Usage: HF_TOKEN=... python tools/mirror.py <folder of tools/build.py> <commit> [--version vN] [--dry-run]

With --version the commit on the Hub also gets `manifest.json`, the SHA-256 of every table, and the
tag vN: the frozen version that a release of TysirAI reads. The next version is the only one accepted.
"""

import argparse
import hashlib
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


def write_manifest(out, version):
    """The SHA-256 of the tables, in the form that the hosts of TysirAI read (`manifest.json`)."""
    files = {f"tables/{p.name}": hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((out / "tables").iterdir())}
    text = json.dumps({"version": version, "files": files}, indent=2) + "\n"
    (out / "manifest.json").write_text(text, "utf-8", newline="\n")


def check_next(version, tags):
    """Refuse a version that is not the next one: a published version never changes."""
    known = [int(t[1:]) for t in tags if re.fullmatch(r"v[1-9][0-9]*", t)]
    if version != (expected := f"v{max(known, default=0) + 1}"):
        sys.exit(f"The next version of {REPO} is {expected}, not {version}")


def main(build, commit, version, dry_run):
    from huggingface_hub import HfApi, hf_hub_download

    if version:
        check_next(version, [t.name for t in HfApi().list_repo_refs(REPO, repo_type="dataset").tags])
    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp)
        topics = stage(ROOT, pathlib.Path(build), out)
        card = pathlib.Path(hf_hub_download(REPO, "README.md", repo_type="dataset")).read_text("utf-8")
        (out / "README.md").write_text(update_card(card, topics, commit), "utf-8", newline="\n")
        if version:
            write_manifest(out, version)
        print(len(topics), "topics,", sum(p.is_file() for p in out.rglob("*")), "files")
        if not dry_run:
            # delete_patterns="*": a file that is not in the repository any more leaves the mirror too
            done = HfApi().upload_folder(repo_id=REPO, repo_type="dataset", folder_path=out, delete_patterns="*",
                                         commit_message=f"Mirror of {REPO} at {commit[:7]}" + (f", {version}" if version else ""))
            print(done.oid)
            if version:
                HfApi().create_tag(REPO, repo_type="dataset", tag=version, revision=done.oid)
                print("tagged", version)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("build")
    parser.add_argument("commit")
    parser.add_argument("--version")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    main(args.build, args.commit, args.version, args.dry_run)

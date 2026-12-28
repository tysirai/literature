"""Check the names that a paper file takes from the catalog.

1. Every `dataset` is a dataset card of the catalog, an old name of one (names.yaml) or a name of datasets.yaml.
2. Every `protocol_id` that is not null is a protocol of the catalog, written `<name>@<version>`.
3. Every `method_paper` is a method paper of this repository, written `<task>/<file name without .yaml>`.
   That it is the paper of the named method is checked by the reviewer, since papers name a method differently.

Usage: python tools/check_catalog.py <path to a checkout of tysirai/catalog>
"""

import pathlib
import sys

import yaml

root = pathlib.Path(__file__).resolve().parent.parent
catalog = pathlib.Path(sys.argv[1]).resolve()


def load(path):
    return yaml.safe_load(path.read_text("utf-8"))


cards = {p.parent.name for p in catalog.glob("datasets/*/card.yaml")}
renamed = load(catalog / "names.yaml").get("renamed", {}) if (catalog / "names.yaml").is_file() else {}
cards |= {old.split("/")[-1] for old in renamed}  # an old name still finds its card
protocols = {f"{p['name']}@{p['version']}" for p in map(load, catalog.glob("protocols/*/*.yaml"))}
assert cards and protocols, f"no dataset card or no protocol found in {catalog}"
extra = {d["name"] for d in load(root / "datasets.yaml")["datasets"]}
errors = [f"datasets.yaml: {name} has a card in the catalog, remove it" for name in sorted(cards & extra)]

# Every YAML file is a paper file, except datasets.yaml, hidden folders and the catalog checkout.
papers = [
    p
    for p in sorted(root.rglob("*.yaml"))
    if p != root / "datasets.yaml"
    and not (root in catalog.parents and catalog in p.parents)  # a checkout inside this repository
    and not any(part.startswith((".", "_")) for part in p.relative_to(root).parts)
]
for path in papers:
    for result in load(path)["results"]:
        if result["dataset"] not in cards | extra:
            errors.append(f"{path.relative_to(root)}: unknown dataset {result['dataset']}")
        ref = result.get("method_paper")
        if ref is not None and not (root / f"{ref}.yaml").is_file():
            errors.append(f"{path.relative_to(root)}: method_paper {ref} is not a paper file")
        elif ref is not None and load(root / f"{ref}.yaml")["paper"]["type"] != "method":
            errors.append(f"{path.relative_to(root)}: method_paper {ref} is not a method paper")
        if result["protocol_id"] is not None and result["protocol_id"] not in protocols:
            errors.append(f"{path.relative_to(root)}: unknown protocol {result['protocol_id']}")
print("\n".join(errors) or f"ok: {len(papers)} files, {len(cards)} cards, {len(protocols)} protocols")
sys.exit(bool(errors))

"""Check that every dataset named in a paper file is a card of the catalog or a name of datasets.yaml.

Usage: python tools/check_datasets.py <path to the datasets folder of tysirai/catalog>
"""

import pathlib
import sys

import yaml

root = pathlib.Path(__file__).resolve().parent.parent
cards = {p.parent.name for p in pathlib.Path(sys.argv[1]).glob("*/card.yaml")}
assert cards, f"no dataset card found in {sys.argv[1]}"
extra = {d["name"] for d in yaml.safe_load((root / "datasets.yaml").read_text("utf-8"))["datasets"]}
both = sorted(cards & extra)
errors = [f"datasets.yaml: {name} has a card in the catalog, remove it" for name in both]
for path in [root / "template.yaml", *sorted(root.glob("[a-z0-9]*/*.yaml"))]:
    for result in yaml.safe_load(path.read_text("utf-8"))["results"]:
        if result["dataset"] not in cards | extra:
            errors.append(f"{path.relative_to(root)}: unknown dataset {result['dataset']}")
print("\n".join(errors) or f"datasets: ok ({len(cards)} cards, {len(extra)} other names)")
sys.exit(bool(errors))

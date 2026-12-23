"""Check the metric names of the paper files against the metric cards of TysirAI.

1. Every `metric` is a metric card of the framework: the name of a card, or a name that the
   `pattern` of a card accepts (`cs@5` for the card `cs`). CARD_OF of tools/build.py gives, per topic, the card
   of a metric that is named differently here.
2. A metric is recorded in percent here exactly when its card has the unit `share`
   (`to_paper_unit` of tools/build.py).
3. A metric in NO_CARD of tools/build.py is recorded without a card. The check fails when a card with its name
   appears, so that the name leaves the list.

Usage: python tools/check_metrics.py <path to a checkout of tysirai/tysirai>
"""

import pathlib
import re
import sys

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build import CARD_OF, NO_CARD, to_paper_unit  # noqa: E402

root = pathlib.Path(__file__).resolve().parent.parent
framework = pathlib.Path(sys.argv[1]).resolve()


def load(path):
    return yaml.safe_load(path.read_text("utf-8"))


# The cards of the core and of the packs (src/tysirai/eval/metrics/cards, src/tysirai/packs/*/metrics).
cards = [c for c in map(load, sorted((framework / "src" / "tysirai").rglob("metrics/**/*.yaml"))) if c.get("metric") == "metric/1"]
assert cards, f"no metric card found in {framework}"


def card_of(topic, metric):
    name = CARD_OF.get(topic, {}).get(metric, metric)
    found = [c for c in cards if c["name"] == name or (c.get("pattern") and re.fullmatch(c["pattern"], name))]
    return found[0] if len(found) == 1 else None


papers = [
    p
    for p in sorted(root.rglob("*.yaml"))
    if p not in (root / "datasets.yaml", root / "tasks.yaml", root / "modalities.yaml")
    and not (root in framework.parents and framework in p.parents)  # a checkout inside this repository
    and not any(part.startswith((".", "_")) for part in p.relative_to(root).parts)
]
used = {}
for path in papers:
    for result in load(path)["results"]:
        used.setdefault((path.relative_to(root).parts[0], result["metric"]), path)
assert used, "no metric found in the paper files"
errors = []
for (topic, metric), path in sorted(used.items()):
    card = card_of(topic, metric)
    if metric in NO_CARD:
        if card is not None:
            errors.append(f"{metric}: the card {card['name']} exists now, remove the metric from NO_CARD of tools/build.py")
    elif card is None:
        errors.append(f"{path.relative_to(root)}: the metric {metric} has no metric card (or more than one)")
    elif (to_paper_unit(metric, 1) == 100) != (card["unit"] == "share"):
        errors.append(f"{metric}: the card {card['name']} has the unit {card['unit']}, and tools/build.py converts it otherwise")
print("\n".join(errors) or f"ok: {len(used)} metric names (per topic), {len(cards)} cards")
sys.exit(bool(errors))

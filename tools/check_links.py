"""Check the links to code and weights of the paper files, and write the text of the issue that lists the ones that fail.

Usage: python tools/check_links.py [--before old.md] [--out links.md] [--delay 1.5]

An address is dead after two checks with "not found" (404 or 410): the first one is remembered in the issue, whose text
--before gives to the next check. Another failure (forbidden, too many requests, no answer) is unknown, since many sites block
programs. No link is removed: a person decides. The sites are read at the same time, and the addresses of one site one by one.
"""

import argparse
import collections
import concurrent.futures
import datetime
import http.client
import pathlib
import re
import time
import urllib.error
import urllib.parse
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOT_TOPICS = {"schema", "tools", "build"}
DEAD, ONCE, UNKNOWN = "Not found in two checks", "Not found once", "Unknown"
SHOWN = 100  # unknown addresses in the issue, whose text GitHub limits to 65,536 characters
LIMIT = 65000


def links(root):
    """{address: [paper file and field, ...]} of every link to code or weights."""
    found = collections.defaultdict(list)
    for folder in sorted(p for p in root.iterdir() if p.is_dir() and p.name not in NOT_TOPICS and p.name[0] not in "._"):
        for path in sorted(folder.glob("*.yaml")):
            paper = yaml.load(path.read_text("utf-8"), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
            for field in ("code", "weights"):
                if paper[field]:
                    found[paper[field]].append(f"{folder.name}/{path.name} ({field})")
    return found


def status(url, tries=2, wait=60):
    """`ok`, `not found`, or the reason why it is not known."""
    for attempt in range(tries):
        for method in ("HEAD", "GET"):  # some sites refuse HEAD
            request = urllib.request.Request(urllib.parse.quote(url, safe=":/?#[]@!$&'()*+,;=%~"), method=method, headers={"User-Agent": "literature-tables link check"})
            try:
                with urllib.request.urlopen(request, timeout=30):
                    return "ok"
            except urllib.error.HTTPError as error:
                reason = "not found" if error.code in (404, 410) else f"HTTP {error.code}"
                if error.code == 429:
                    break  # a second request would be refused too
            except (OSError, ValueError, http.client.HTTPException) as error:
                reason = type(getattr(error, "reason", None) or error).__name__
        if reason == "not found" or attempt == tries - 1:
            return reason
        time.sleep(wait)


def check(urls, delay, status=status):
    """{address: status}. One thread per site, with a pause between two requests to it."""
    sites = collections.defaultdict(list)
    for url in urls:
        sites[urllib.parse.urlsplit(url).netloc.lower().removeprefix("www.")].append(url)

    def site(addresses):
        result = {}
        for url in addresses:
            result[url] = status(url)
            time.sleep(delay)
        return result

    with concurrent.futures.ThreadPoolExecutor(16) as pool:
        return {url: s for part in pool.map(site, sites.values()) for url, s in part.items()}


def missing_before(text):
    """The addresses that the issue lists as not found, once or in two checks."""
    found = set()
    for part in re.split(r"(?m)^## ", text)[1:]:
        if part.startswith((DEAD, ONCE)):
            found |= set(re.findall(r"(?m)^- <([^>]+)>", part))
    return found


def report(found, state, before, today):
    missing = [u for u in found if state[u] == "not found"]
    parts = {DEAD: [u for u in missing if u in before], ONCE: [u for u in missing if u not in before], UNKNOWN: [u for u in found if state[u] not in ("ok", "not found")]}
    text = (f"Check of {today}: {len(found)} links to code and weights, {sum(s == 'ok' for s in state.values())} work.\n\n"
            "A program writes this text once a month, and reads it in the next check: write remarks in a comment. A link that is not found in two checks "
            "is dead: a person looks at it, and corrects or empties the field of the paper file in a pull request. An unknown link gave another answer, "
            "often because the site blocks programs.\n")
    for title, urls in parts.items():
        text += f"\n## {title} ({len(urls)})\n\n"
        shown = urls[:SHOWN] if title == UNKNOWN else urls
        for url in shown:
            line = f"- <{url}>: " + (f"{state[url]}, " if title == UNKNOWN else "") + ", ".join(found[url]) + "\n"
            if len(text) + len(line) > LIMIT:
                if title != UNKNOWN:  # an address that is cut here would be new in the next check
                    raise SystemExit("the list of the links that are not found is too long for an issue")
                break
            text += line
        if len(shown) < len(urls):
            text += f"- and {len(urls) - len(shown)} more\n"
    return text


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--before", type=pathlib.Path, help="the text of the issue of the last check")
    parser.add_argument("--out", type=pathlib.Path, default="links.md")
    parser.add_argument("--delay", type=float, default=1.5, help="seconds between two requests to one site")
    args = parser.parse_args()
    found = links(ROOT)
    state = check(found, args.delay)
    before = missing_before(args.before.read_text("utf-8")) if args.before else set()
    args.out.write_text(report(found, state, before, datetime.datetime.now(datetime.timezone.utc).date()), "utf-8", newline="\n")
    print(collections.Counter(state.values()))

"""List the arXiv papers of the last days that the tables do not have yet.

    python tools/find_new.py [--days 15] [--root .] [--listed FILE]

For each topic of tools/searches.json: the arXiv search `query`, kept when the title or the
abstract contains one of `words`, and dropped when a paper file has the same arXiv id or title,
or when its arXiv id is in the text of FILE (the earlier issues of the search).
Prints a Markdown list (nothing when no paper is found). A person decides what is added.
"""

import argparse
import datetime
import json
import pathlib
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

import yaml

API = "https://export.arxiv.org/api/query"
ATOM = "{http://www.w3.org/2005/Atom}"


def plain(title):
    return re.sub(r"[^a-z0-9]", "", title.lower())


def parse(feed):
    """The entries of an arXiv Atom feed: id without version, title, abstract, date, authors."""
    entries = []
    for entry in ET.fromstring(feed).iter(ATOM + "entry"):
        text = lambda tag: " ".join((entry.findtext(ATOM + tag) or "").split())  # noqa: E731
        entries.append({
            "arxiv": re.sub(r"v\d+$", "", text("id").rsplit("/abs/", 1)[-1]),
            "title": text("title"),
            "abstract": text("summary"),
            "date": datetime.date.fromisoformat(text("published")[:10]),
            "authors": [" ".join((a.findtext(ATOM + "name") or "").split()) for a in entry.iter(ATOM + "author")],
        })
    return entries


def known(folder):
    """The arXiv ids and the titles of the paper files of a topic."""
    ids, titles = set(), set()
    for path in folder.glob("*.yaml"):
        paper = yaml.safe_load(path.read_text("utf-8"))["paper"]
        ids.add(re.sub(r"v\d+$", "", str(paper.get("arxiv") or "")))
        titles.add(plain(paper["title"]))
    return ids, titles


def new_papers(entries, words, ids, titles, since, listed=""):
    return [e for e in entries
            if e["date"] >= since and e["arxiv"] not in ids and plain(e["title"]) not in titles
            and f"arxiv.org/abs/{e['arxiv']})" not in listed
            and any(w in (e["title"] + " " + e["abstract"]).lower() for w in words)]


def fetch(query):
    # shortcut: the 100 most recent results of one request, page through them if a week ever brings more
    url = API + "?" + urllib.parse.urlencode({"search_query": query, "sortBy": "submittedDate", "sortOrder": "descending", "max_results": 100})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "literature-tables"}), timeout=60) as response:
                return response.read()
        except OSError:
            if attempt == 2:
                raise
            time.sleep(10 * (attempt + 1))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--days", type=int, default=15)  # two weeks: a missed weekly run loses nothing
    parser.add_argument("--listed", type=pathlib.Path, help="text of the earlier issues; their papers are not listed again")
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    since = datetime.date.today() - datetime.timedelta(days=args.days)
    listed = args.listed.read_text("utf-8") if args.listed else ""
    searches = json.loads((args.root / "tools" / "searches.json").read_text("utf-8"))
    for topic, search in searches.items():
        found = new_papers(parse(fetch(search["query"])), search["words"], *known(args.root / topic), since, listed)
        if found:
            print(f"## {topic}\n")
            for e in found:
                authors = ", ".join(e["authors"][:3]) + (" et al." if len(e["authors"]) > 3 else "")
                title = e["title"].replace("[", "(").replace("]", ")")  # a bracket would end the link text
                print(f"- [ ] [{title}](https://arxiv.org/abs/{e['arxiv']}) ({authors}, {e['date']})")
            print()


if __name__ == "__main__":
    main()

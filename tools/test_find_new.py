"""Self-check of tools/find_new.py: python tools/test_find_new.py"""

import datetime

import find_new

FEED = """<feed xmlns="http://www.w3.org/2005/Atom">
<entry><id>http://arxiv.org/abs/2601.00001v2</id><title>Facial Age
 Estimation with X</title><summary>We estimate age.</summary><published>2026-01-10T00:00:00Z</published><author><name>A B</name></author></entry>
<entry><id>http://arxiv.org/abs/2601.00002v1</id><title>Bone age estimation</title><summary>Hand radiographs.</summary><published>2026-01-10T00:00:00Z</published></entry>
<entry><id>http://arxiv.org/abs/2601.00003v1</id><title>Known Paper</title><summary>From a face.</summary><published>2026-01-10T00:00:00Z</published></entry>
<entry><id>http://arxiv.org/abs/2601.00004v1</id><title>Same  title: here!</title><summary>facial</summary><published>2026-01-10T00:00:00Z</published></entry>
<entry><id>http://arxiv.org/abs/2501.00005v1</id><title>Old facial age paper</title><summary>x</summary><published>2025-01-01T00:00:00Z</published></entry>
</feed>"""

entries = find_new.parse(FEED)
assert entries[0] == {"arxiv": "2601.00001", "title": "Facial Age Estimation with X", "abstract": "We estimate age.",
                      "date": datetime.date(2026, 1, 10), "authors": ["A B"]}
found = find_new.new_papers(entries, ["face", "facial"], {"2601.00003"}, {find_new.plain("Same title here")}, datetime.date(2026, 1, 5))
assert [e["arxiv"] for e in found] == ["2601.00001"], found  # not: another topic, known id, known title, too old
again = find_new.new_papers(entries, ["face", "facial"], set(), set(), datetime.date(2026, 1, 5), "- [ ] [T](https://arxiv.org/abs/2601.00001) (A B)")
assert [e["arxiv"] for e in again] == ["2601.00003", "2601.00004"], again  # a paper of an earlier issue is not listed again
print("find_new: ok")

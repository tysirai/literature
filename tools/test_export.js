// Self-check of tools/export.js. Usage: node tools/test_export.js [folder of tools/build.py, folder for one .bib and .tex per topic]
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const X = require("./export.js");

const paper = (more) => ({ id: "t/2020-doe-m", type: "method", title: "A Net", authors: ["Jane Doe"], year: 2020, venue: null, doi: null, arxiv: null, ...more });
assert.equal(X.tex("José Łuk & 5% of a_b {x}"), "Jos{\\'{e}} {\\L}uk \\& 5\\% of a\\_b \\textbraceleft{}x\\textbraceright{}");
assert.equal(X.tex("S^3FD, VQA^v2 and $A^2$ → α"), "S\\textsuperscript{3}FD, VQA\\textsuperscript{v2} and $A^2$ $\\rightarrow$ $\\alpha$");
assert.equal(X.tex("costs $5"), "costs \\$5");
assert.equal(X.tex("í"), "{\\'{\\i}}");
for (const [text, want] of [["U-Net and Faster R-CNN", "{U-Net} and Faster {R-CNN}"], ["Multi-Task Net", "Multi-Task Net"], ["3D-aware A-B", "{3D-aware} {A-B}"]]) {
  assert(X.bibEntry(paper({ title: text })).includes(`title = {${want}}`), text);
}
assert(X.needsUnicode(X.tex("ư")) && !X.needsUnicode(X.tex("ệ")));

// what a file does not have is left out, and the type follows the venue as it is recorded
assert.equal(X.bibEntry(paper({})), "@misc{2020-doe-m,\n  title = {A Net},\n  author = {Jane Doe},\n  year = {2020}\n}\n");
const arxiv = X.bibEntry(paper({ arxiv: "2001.00001", venue: "arXiv preprint", title: "RetinaFace: a 3D Net", authors: ["Jane Doe", "Ann Roe et al."] }));
for (const part of ["@misc{", "{RetinaFace}: a {3D} Net", "{Jane Doe and Ann Roe and others}", "eprint = {2001.00001}", "https://arxiv.org/abs/2001.00001"]) assert(arxiv.includes(part), part);
const kind = (venue, type = "method") => X.venue({ venue, type }).flatMap((v) => (typeof v === "string" ? v : Object.keys(v))).join(" ");
assert.equal(kind("IEEE Conference on Computer Vision and Pattern Recognition (CVPR)"), "inproceedings booktitle");
assert.equal(kind("Advances in Neural Information Processing Systems 36"), "inproceedings booktitle");
assert.equal(kind("Lecture Notes in Computer Science"), "inproceedings series");
assert.equal(kind("Journal of Physics: Conference Series"), "article journal");
assert.equal(kind("Proceedings of the IEEE"), "article journal");
assert.equal(kind("Sensors"), "article journal");
assert.equal(kind("Some University", "thesis"), "misc howpublished");

// a table that changed after the version is cited with its date
const state = { version: "v3", version_date: "2026-12-29", date: "2027-01-02", unchanged: ["same"] };
assert(X.tableEntry("same", "Same", state).includes("note = {Version v3}") && X.tableEntry("same", "Same", state).includes("year = {2026}"));
assert(X.tableEntry("new", "New", state).includes("note = {State of 2027-01-02, after version v3}"));

const row = (more) => ({ paper: "t/2020-doe-m", method: "M_1", dataset: "D", metric: "mae", value: 3.1, source: "Table 1", protocol_stated: "80% & 20%", ...more });
const papers = { "t/2020-doe-m": paper({}) };
const table = X.latex([row({}), row({ metric: "cs@5" })], papers, { topic: "t", name: "T" });
assert(table.includes("M\\_1~\\cite{2020-doe-m} & 2020 & cs@5 & 3.10 & 80\\% \\& 20\\% \\\\") && table.includes("not comparable") && !table.includes("Dataset &"));
const long = X.latex(Array(41).fill(row({})), papers, { topic: "t", name: "T" });
assert(table.includes("\\begin{tabular}") && long.includes("\\begin{longtable}") && !long.includes("\\begin{table}"));
assert(X.latex(Array(5).fill(row({ protocol_stated: "x".repeat(300) })), papers, { topic: "t", name: "T" }).includes("\\begin{longtable}"));  // few rows, long text
assert.equal(X.bibtex([row({}), row({})], papers, "").match(/@/g).length, 1);  // one entry per paper

const link = new URL(X.valueForm(row({}), papers["t/2020-doe-m"]));
assert.deepEqual(["template", "file", "dataset", "metric", "value", "source"].map((k) => link.searchParams.get(k)), ["value.yml", "t/2020-doe-m.yaml", "D", "mae", "3.10", "Table 1"]);
const sent = (more) => new URL(X.valueForm(row(more), papers["t/2020-doe-m"])).searchParams.get("value");
assert.deepEqual([sent({ value: 0.879542 }), sent({ value: 95, percent: true }), sent({ value: 1e-7 })], ["0.879542", "95.0 %", "1e-7"]);  // not rounded
// a field of a link that the form does not have would be dropped without an error
const forms = path.join(__dirname, "..", ".github", "ISSUE_TEMPLATE");
for (const url of [link, new URL(X.paperForm("t"))]) {
  const form = fs.readFileSync(path.join(forms, url.searchParams.get("template")), "utf8");
  for (const name of url.searchParams.keys()) assert(["template", "title"].includes(name) || form.includes(`id: ${name}\n`) || form.includes(`id: ${name}\r\n`), name);
}

const [build, out] = process.argv.slice(2);
if (build) {
  fs.mkdirSync(out, { recursive: true });
  const read = (name) => JSON.parse(fs.readFileSync(path.join(build, name), "utf8"));
  const site = read("site.json");
  const index = read("index.json");
  for (const { topic, file } of index.topics) {
    const t = read(file);
    const name = index.tasks.find((x) => x.name === topic).title;
    const all = Object.fromEntries(t.papers.map((p) => [p.id, p]));
    const rows = t.results.length ? t.results : t.papers.map((p) => row({ paper: p.id }));
    // every paper, also those without a value, which the page does not export
    fs.writeFileSync(path.join(out, `${topic}.bib`), X.bibtex([...rows, ...t.papers.map((p) => ({ paper: p.id }))], all, X.tableEntry(topic, name, site)));
    fs.writeFileSync(path.join(out, `${topic}.tex`), X.latex(rows, all, { topic, name }));
    const longest = Math.max(...rows.map((r) => X.valueForm(r, all[r.paper]).length));
    assert(longest < 8000, `${topic}: a link of ${longest} characters`);  // GitHub refuses an address over about 8 KB
  }
}
console.log("export: ok");

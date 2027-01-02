"use strict";
/* BibTeX, LaTeX and the links to the issue forms, from the rows of a table. No page elements in here, so that
   tools/test_export.js runs the same code without a browser. build.py copies this file beside the pages. */
const LitExport = (() => {
  const REPO = "https://github.com/tysirai/literature";
  const SITE = "https://tysirai.com/literature/";
  const NOT_COMPARABLE = "The values are copied from the papers. Values under different protocols are not comparable.";

  const MARK = {  // combining mark: the LaTeX accent
    "\u0300": "`", "\u0301": "'", "\u0302": "^", "\u0303": "~", "\u0304": "=", "\u0306": "u", "\u0307": ".", "\u0308": '"',
    "\u030a": "r", "\u030b": "H", "\u030c": "v", "\u0323": "d", "\u0327": "c",
  };
  const MATH = {
    "α": "\\alpha", "β": "\\beta", "γ": "\\gamma", "ε": "\\epsilon", "λ": "\\lambda", "ρ": "\\rho", "σ": "\\sigma", "→": "\\rightarrow", "↑": "\\uparrow",
    "×": "\\times", "±": "\\pm", "−": "-", "°": "^{\\circ}", "⁻": "^{-}", "⋆": "\\star", "<": "<", ">": ">",
  };
  const TEXT = {
    "\\": "\\textbackslash{}", "{": "\\textbraceleft{}", "}": "\\textbraceright{}", $: "\\$", "%": "\\%", "&": "\\&", "#": "\\#", _: "\\_",
    "^": "\\textasciicircum{}", "~": "\\textasciitilde{}", "|": "\\textbar{}", "–": "--", "—": "---", "‐": "-", "‑": "-", "‘": "`", "’": "'", "“": "``", "”": "''", "\u00a0": "~",
    "†": "\\dag{}", "‡": "\\ddag{}", "§": "\\S{}", "®": "\\textregistered{}", "ß": "{\\ss}", "ı": "{\\i}", "ø": "{\\o}", "Ø": "{\\O}", "ł": "{\\l}", "Ł": "{\\L}", "æ": "{\\ae}", "Æ": "{\\AE}",
    "⚡": "",  // a decoration in one title, without a letter or a command for it
  };

  // One character with its marks, as text. A mark without a plain LaTeX accent (ư, ả) stays as it is: see needsUnicode.
  function char(c) {
    if (c in TEXT) return TEXT[c];
    if (c in MATH) return `$${MATH[c]}$`;
    const [base, ...marks] = [...c];
    if (!marks.length || !marks.every((m) => m in MARK)) return c.normalize("NFC");
    return marks.reduce((inner, m) => `{\\${MARK[m]}{${inner}}}`, base === "i" ? "\\i" : base);
  }
  const chars = (text) => (text.normalize("NFD").match(/\P{M}\p{M}*|\p{M}/gu) || []).map(char).join("");

  // `$...$` is the formula that the title prints, and stays one. A bare `S^3FD` or `VQA^v2` is a raised text.
  function tex(text) {
    return String(text).split(/(\$[^$]+\$|\^\{[^{}]*\}|\^(?:-?\d+|[A-Za-z]\w*))/).map((part) => {
      if (/^\$.+\$$/s.test(part)) return part.replace(/[^\x00-\x7f]/g, (c) => (MATH[c] ? `${MATH[c]} ` : c));
      if (/^\^./.test(part)) return `\\textsuperscript{${chars(part.slice(1).replace(/^\{(.*)\}$/s, "$1"))}}`;
      return chars(part);
    }).join("");
  }

  // A BibTeX style may write a title in lowercase: a word with a capital inside (RetinaFace, 3D, CNN), or with one capital
  // letter before or after a hyphen (U-Net, R-CNN), is kept in braces. Multi-Task is an ordinary word.
  const isName = (word) => word.split("-").some((part) => /.\p{Lu}/u.test(part)) || /(^|-)\p{Lu}-|-\p{Lu}$/u.test(word);
  const title = (text) => text.split(/(\s+|[–:/])/).map((w) => (isName(w) ? `{${tex(w)}}` : tex(w))).join("");

  const key = (paper) => paper.id.split("/")[1];  // one name per paper over all topics, which build.py checks

  const SERIES = /^(Lecture Notes|Communications in Computer and|Advances in Intelligent Systems and|IFIP Advances)/;
  const JOURNAL = /Journal|Transactions|Letters|^Proceedings of the (IEEE|ACM on)/i;
  const MEETING = /Conference|Workshop|Symposium|Proceedings|Congress|Meeting|Neural Information Processing Systems|\((VCIP|IMSA)\)|^SPIE|\b(CVPR|ICCV|ECCV|WACV|BMVC|ACCV|AAAI|IJCAI|NeurIPS|ICML|ICLR|ACL|EMNLP|NAACL|COLM|ICASSP|Interspeech|MICCAI|AIST|ASEC)\b/i;
  function venue(paper) {  // the entry type, and the field that holds the venue as it is recorded
    const v = paper.venue;
    if (paper.type === "thesis") return ["misc", { howpublished: v ? `Thesis, ${v}` : "Thesis" }];  // the files do not say which degree
    if (!v || /^arXiv/i.test(v)) return ["misc", {}];
    if (SERIES.test(v)) return ["inproceedings", { series: v }];
    return MEETING.test(v) && !JOURNAL.test(v) ? ["inproceedings", { booktitle: v }] : ["article", { journal: v }];
  }

  const entry = (type, name, fields) =>
    `@${type}{${name},\n${Object.entries(fields).filter(([, v]) => v).map(([k, v]) => `  ${k} = {${v}}`).join(",\n")}\n}\n`;

  // A field that the paper file does not have is left out.
  function bibEntry(paper) {
    const [type, where] = venue(paper);
    const authors = paper.authors.map((a) => tex(a.replace(/ et al\.?$/, "")) + (/ et al\.?$/.test(a) ? " and others" : ""));
    return entry(type, key(paper), {
      title: title(paper.title), author: authors.join(" and "), year: paper.year, ...Object.fromEntries(Object.entries(where).map(([k, v]) => [k, tex(v)])),
      doi: paper.doi, eprint: paper.arxiv, archiveprefix: paper.arxiv && "arXiv", url: paper.url || (!paper.doi && paper.arxiv && `https://arxiv.org/abs/${paper.arxiv}`),
    });
  }

  // The recorded value with all its decimals: the page rounds to four.
  function exact(r) {
    const text = String(r.value);
    const decimals = Math.max(r.percent ? 1 : 2, (text.split(".")[1] || "").length);
    return (text.includes("e") ? text : r.value.toFixed(decimals)) + (r.percent ? " %" : "");
  }

  const papersOf = (rows, papers) => [...new Set(rows.map((r) => r.paper))].map((id) => papers[id]);
  const needsUnicode = (text) => /[^\x00-\x7f]/.test(text);
  const UNICODE = "% Some letters have no plain LaTeX accent: use XeLaTeX or LuaLaTeX, or \\usepackage[T5,T1]{fontenc}.\n";
  const withNote = (text) => (needsUnicode(text) ? UNICODE : "") + text;

  /* The reference of one table. `state` is site.json: the last version on the Hub with the topics that are still the same
     in it, and the date of the build. A table that changed since then is cited with the date. */
  function tableEntry(topic, name, state) {
    const same = state.version && state.unchanged.includes(topic);
    return entry("misc", `tysirai-literature-${topic}`, {
      title: `{TysirAI} literature tables: ${title(name)}`, author: "Bekhouche, Salah Eddine", year: (same ? state.version_date : state.date).slice(0, 4),
      note: same ? `Version ${state.version}` : `State of ${state.date}${state.version ? `, after version ${state.version}` : ""}`, url: `${SITE}${topic}/`,
    });
  }

  const bibtex = (rows, papers, table) => withNote([...papersOf(rows, papers).map(bibEntry), table].join("\n"));

  const ONE_PAGE = 40;  // lines; the column of the protocol has about 25 characters in a line

  /* The dataset and the metric are columns only when the rows have several. */
  function latex(rows, papers, { topic, name }) {
    const one = (k) => new Set(rows.map((r) => r[k])).size === 1;
    const columns = [
      ["Method", "p{0.22\\linewidth}", (r) => `${tex(r.method)}~\\cite{${key(papers[r.paper])}}`],
      ["Year", "l", (r) => papers[r.paper].year],
      ...(one("dataset") ? [] : [["Dataset", "l", (r) => tex(r.dataset)]]),
      ...(one("metric") ? [] : [["Metric", "l", (r) => tex(r.metric.replaceAll("_", " "))]]),
      ["Reported", "r", (r) => tex(exact(r))],
      ["Protocol as stated", "p{0.34\\linewidth}", (r) => tex(r.protocol_stated)],
    ];
    const what = [name, one("dataset") && rows[0].dataset, one("metric") && rows[0].metric.replaceAll("_", " ")].filter(Boolean).map(tex).join(", ");
    const head = [`${columns.map((c) => c[0]).join(" & ")} \\\\`, "\\midrule"];
    const body = rows.map((r) => `${columns.map((c) => c[2](r)).join(" & ")} \\\\`);
    const layout = columns.map((c) => c[1]).join("");
    const caption = `\\caption{${what}: reported results~\\cite{tysirai-literature-${topic}}. ${NOT_COMPARABLE}}`;
    const label = `\\label{tab:${topic}}`;
    // a table and its tabular stay on one page, a longtable goes over several
    const long = rows.reduce((n, r) => n + Math.max(1, Math.ceil(r.protocol_stated.length / 25)), 0) > ONE_PAGE;
    const text = [
      `% Needs \\usepackage{booktabs}${long ? " and \\usepackage{longtable}, in a document of one column" : ""}. The keys are those of the BibTeX export of the same page.`,
      ...(long
        ? ["{\\small", `\\begin{longtable}{${layout}}`, `${caption}${label} \\\\`, "\\toprule", ...head, "\\endfirsthead", "\\toprule", ...head, "\\endhead", "\\bottomrule", "\\endfoot", ...body, "\\end{longtable}", "}"]
        : ["\\begin{table}", "\\centering", "\\small", caption, label, `\\begin{tabular}{${layout}}`, "\\toprule", ...head, ...body, "\\bottomrule", "\\end{tabular}", "\\end{table}"]),
      "",
    ].join("\n");
    return withNote(text);
  }

  const form = (template, fields) => `${REPO}/issues/new?${new URLSearchParams({ template, ...fields })}`;
  const valueForm = (r, paper) => form("value.yml", {
    title: `Value: ${r.method}, ${r.dataset}, ${r.metric}`, file: `${r.paper}.yaml`, paper: paper.title, dataset: r.dataset, metric: r.metric,
    value: exact(r), source: r.source, protocol: r.protocol_stated,
  });
  const paperForm = (topic) => form("paper.yml", { title: "Paper: ", topic });

  return { tex, key, bibEntry, bibtex, latex, tableEntry, valueForm, paperForm, needsUnicode, venue };
})();
if (typeof module !== "undefined") module.exports = LitExport;

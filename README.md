<img alt="TysirAI logo" src="https://raw.githubusercontent.com/tysirai/.github/main/profile/logo.svg" width="72">

# TysirAI literature

The papers of each topic and the results they report, for [TysirAI](https://github.com/tysirai/tysirai). One YAML file describes one paper: its method, its links to code and weights, and each reported value with the dataset, the protocol stated in the paper and the table it comes from.

A literature table is not a leaderboard. The [TysirAI leaderboards](https://huggingface.co/tysirai) contain only models that are run by the framework under one protocol. The values here are copied from papers, which use different splits and setups. The two are joined, never merged: when TysirAI has tested the model of a paper, the table shows our value next to the reported one.

| Path | Content |
|---|---|
| `<topic>/` | One file per paper, `<year>-<first-author>-<method>.yaml`. Every other YAML file below the root is also read as a paper file. |
| [`template.yaml`](template.yaml) | A paper file to copy |
| [`schema/paper.schema.json`](schema/paper.schema.json) | The schema of a paper file (`literature/1`) |
| [`datasets.yaml`](datasets.yaml) | Names of datasets that have no card in [tysirai/catalog](https://github.com/tysirai/catalog) |
| [`tools/check_catalog.py`](tools/check_catalog.py) | The check of the dataset and protocol names against the catalog |

## Topics

| Topic | Papers |
|---|---|
| [`age/`](age/) | Age estimation from face images: 22 papers (18 method papers, 1 comparative study, 3 reviews), 166 values, none checked by a person yet. |

Other topics are added one at a time, when a pack or a paper of TysirAI needs them.

## Types of papers

A value does not mean the same thing in every paper, so each paper file states its type (`paper.type`), and the tables keep the types apart.

| Type | The paper | Its results |
|---|---|---|
| `method` | proposes a method | the values of its own method, as the authors report them |
| `comparative` | runs several existing methods under one protocol | one value per evaluated method, each with `method` and, when the original paper is listed, `method_paper` |
| `review` | surveys the literature | none: a review copies its values from other papers, and each value belongs to the file of the paper that reports it |
| `dataset` | introduces a dataset | the baselines that it reports, if any |

A method can therefore have several values on one dataset: the value of its own paper, and the values of the comparative studies that ran it again.

## How a paper is linked to what TysirAI tested

1. `tysirai_model` names the model of the TysirAI catalog that corresponds to the paper, or is `null`.
2. `dataset` is a dataset card of the catalog when one exists.
3. `protocol_id` is a protocol of the catalog only when the paper uses the same protocol; `protocol_stated` always keeps the words of the paper.

From these three fields, the build adds to each reported value our value on the same dataset, the protocol match (`same`, `different`, `unknown`) and a status (`reproduced`, `differs`, `not_covered`, `cannot_run`).

## Rules

1. Every value has its source (a table or a page) and a `checked` flag. `checked: true` means that a person compared the value with the paper. A value extracted by an LLM or an agent stays `checked: false` until then.
2. The protocol is written as the paper states it. Values under different protocols are not comparable, and the tables group them by protocol.
3. Only facts are stored: numbers, links and our own notes. No abstracts, figures or tables are copied.
4. CI validates every paper file against the schema and checks every dataset and protocol name against the catalog, at each pull request and every week.

## Status

The repository contains the schema, the template and the checks. The build of the tables (one JSON file per topic and a static page), the `literature` tool of the TysirAI MCP server and the scheduled search for new papers do not exist yet. The work is tracked in [tysirai/tysirai#462](https://github.com/tysirai/tysirai/issues/462).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The content is released under the Apache License 2.0.

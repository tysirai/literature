# Age estimation

Papers on age estimation from face images and the results they report: 36 works (27 method papers, 4 comparative studies, 3 reviews, 2 theses) and 356 values. The metrics are the mean absolute error (`mae`, in years), the cumulative score (`cs@N` for an error of at most N years, mostly `cs@5`, in percent) and the accuracy of age groups (`accuracy`, `accuracy_one_off`, in percent). The built table is at [tysirai.com/literature](https://tysirai.com/literature/). The work is tracked in [tysirai/tysirai#462](https://github.com/tysirai/tysirai/issues/462).

| File | Type | Authors | Year | Method | Values | Datasets |
|---|---|---|---|---|---|---|
| [`2014-bekhouche-bsif-lbp`](2014-bekhouche-bsif-lbp.yaml) | method | Bekhouche et al. | 2014 | BSIF+LBP | 12 | FG-NET, PAL |
| [`2015-bekhouche-ml-lbp`](2015-bekhouche-ml-lbp.yaml) | method | Bekhouche et al. | 2015 | ML-LBP | 2 | Images-of-Groups |
| [`2015-bekhouche-ml-lpq`](2015-bekhouche-ml-lpq.yaml) | method | Bekhouche et al. | 2015 | ML-LPQ | 2 | Images-of-Groups |
| [`2016-niu-or-cnn`](2016-niu-or-cnn.yaml) | method | Niu et al. | 2016 | OR-CNN | 2 | AFAD, MORPH-II |
| [`2017-bekhouche-pml`](2017-bekhouche-pml.yaml) | method | Bekhouche et al. | 2017 | PML (BSIF+LPQ) | 4 | Images-of-Groups, MORPH-II, PAL |
| [`2017-bekhouche-thesis`](2017-bekhouche-thesis.yaml) | thesis | Bekhouche | 2017 |  | 0 | none |
| [`2017-chen-ranking-cnn`](2017-chen-ranking-cnn.yaml) | method | Chen et al. | 2017 | Ranking-CNN | 3 | MORPH-II |
| [`2017-gao-dldl`](2017-gao-dldl.yaml) | method | Gao et al. | 2017 | DLDL | 4 | MORPH-II |
| [`2017-zighem-color-ml-lbp`](2017-zighem-color-ml-lbp.yaml) | method | Zighem et al. | 2017 | ML-LBP on the RGB bands | 1 | PAL |
| [`2018-angulu-survey`](2018-angulu-survey.yaml) | review | Angulu et al. | 2018 |  | 0 | none |
| [`2018-gao-dldl-v2`](2018-gao-dldl-v2.yaml) | method | Gao et al. | 2018 | DLDL-v2 | 2 | MORPH-II |
| [`2018-pan-mean-variance-loss`](2018-pan-mean-variance-loss.yaml) | method | Pan et al. | 2018 | Mean-Variance Loss | 8 | FG-NET, MORPH-II |
| [`2018-rothe-dex`](2018-rothe-dex.yaml) | method | Rothe et al. | 2018 | DEX | 8 | Adience, FG-NET, MORPH-II |
| [`2018-shen-drf`](2018-shen-drf.yaml) | method | Shen et al. | 2018 | DRFs | 9 | CACD, FG-NET, MORPH-II |
| [`2018-yang-ssr-net`](2018-yang-ssr-net.yaml) | method | Yang et al. | 2018 | SSR-Net | 1 | MORPH-II |
| [`2019-li-bridgenet`](2019-li-bridgenet.yaml) | method | Li et al. | 2019 | BridgeNet | 3 | FG-NET, MORPH-II |
| [`2019-zhang-c3ae`](2019-zhang-c3ae.yaml) | method | Zhang et al. | 2019 | C3AE | 4 | FG-NET, MORPH-II |
| [`2020-bekhouche-handcrafted-vs-deep`](2020-bekhouche-handcrafted-vs-deep.yaml) | comparative | Bekhouche et al. | 2020 |  | 24 | FACES, FG-NET, PAL |
| [`2020-cao-coral`](2020-cao-coral.yaml) | method | Cao et al. | 2020 | CORAL | 3 | AFAD, CACD, MORPH-II |
| [`2020-carletti-survey`](2020-carletti-survey.yaml) | review | Carletti et al. | 2020 |  | 0 | none |
| [`2020-dornaika-robust-regression`](2020-dornaika-robust-regression.yaml) | comparative | Dornaika et al. | 2020 |  | 36 | FACES, FG-NET, MORPH-II, PAL |
| [`2020-wen-avdl`](2020-wen-avdl.yaml) | method | Wen et al. | 2020 | AVDL | 4 | FG-NET, MORPH-II |
| [`2021-agbo-ajala-survey`](2021-agbo-ajala-survey.yaml) | review | Agbo-Ajala and Viriri | 2021 |  | 0 | none |
| [`2021-bekhouche-handcrafted-vs-deep-chapter`](2021-bekhouche-handcrafted-vs-deep-chapter.yaml) | comparative | Bekhouche et al. | 2021 |  | 18 | FACES, FG-NET, PAL |
| [`2022-lee-gol`](2022-lee-gol.yaml) | method | Lee et al. | 2022 | GOL | 12 | Adience, CACD, MORPH-II, UTKFace |
| [`2022-li-ordinalclip`](2022-li-ordinalclip.yaml) | method | Li et al. | 2022 | OrdinalCLIP | 2 | Adience, MORPH-II |
| [`2022-shin-mwr`](2022-shin-mwr.yaml) | method | Shin et al. | 2022 | MWR | 14 | Adience, CACD, FG-NET, MORPH-II, UTKFace |
| [`2023-chen-daa`](2023-chen-daa.yaml) | method | Chen et al. | 2023 | DAA | 5 | FG-NET, IMDB-Clean, MORPH-II |
| [`2023-kuprashevich-mivolo`](2023-kuprashevich-mivolo.yaml) | method | Kuprashevich and Tolstykh | 2023 | MiVOLO | 10 | Adience, AgeDB, IMDB-Clean, UTKFace |
| [`2024-bekhouche-msdnn`](2024-bekhouche-msdnn.yaml) | method | Bekhouche et al. | 2024 | MSDNN | 8 | AFAD, CACD, MORPH-II |
| [`2024-kuprashevich-mivolo-v2`](2024-kuprashevich-mivolo-v2.yaml) | method | Kuprashevich et al. | 2024 | MiVOLO384 | 5 | Adience, CACD, IMDB-Clean |
| [`2024-paplham-benchmark`](2024-paplham-benchmark.yaml) | comparative | Paplham and Franc | 2024 |  | 125 | AFAD, AgeDB, CACD, MORPH-II, UTKFace |
| [`2025-bekhouche-thesis`](2025-bekhouche-thesis.yaml) | thesis | Bekhouche | 2025 |  | 0 | none |
| [`2025-maroun-convnext-transformer`](2025-maroun-convnext-transformer.yaml) | method | Maroun et al. | 2025 | ConvNeXt-Transformer | 7 | AFAD, CACD, IMDB-Clean, MORPH-II |
| [`2026-maroun-convnext-transformer-hybrid`](2026-maroun-convnext-transformer-hybrid.yaml) | method | Maroun et al. | 2026 | ConvNeXt-Transformer | 7 | AFAD, CACD, MORPH-II, UTKFace |
| [`2026-maroun-gc-vit`](2026-maroun-gc-vit.yaml) | method | Maroun et al. | 2026 | GC-ViT | 11 | AFAD, IMDB-Clean, MORPH-II, UTKFace |

## State of the values

1. Every value has `checked: false`: the values were extracted by an AI agent from the full text of each paper, and no person has compared them with the papers yet.
2. For the papers with a LaTeX source on arXiv, a script found every value in the table row of the source. This is a check of the extraction, not the check by a person that `checked: true` means.
3. The protocols differ between papers (random or subject-exclusive splits, subsets of MORPH II, pretraining data), so the values of different papers are not comparable as they are. `protocol_stated` gives the protocol of each value.
4. A cumulative score is recorded only when the paper gives it as a number with its threshold, not when it is only a curve. Not recorded yet: the epsilon-error of ChaLearn, the MAE over age groups of Adience, and datasets other than MORPH II, PAL, AFAD, Adience, Images of Groups and the datasets that have a card in the catalog. A paper that reports none of these is listed without values.
5. Two reviews (Carletti et al.; Agbo-Ajala and Viriri) are described from their abstracts only.
6. The two theses are listed with their scope; their values are not recorded yet.

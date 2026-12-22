# Age estimation

Papers on age estimation from face images and the results they report: 22 papers (18 method papers, 1 comparative study, 3 reviews) and 166 values. The metric is the mean absolute error (MAE) in years. The work is tracked in [tysirai/tysirai#462](https://github.com/tysirai/tysirai/issues/462).

| File | Type | Authors | Year | Method | Values | Datasets |
|---|---|---|---|---|---|---|
| [`2016-niu-or-cnn`](2016-niu-or-cnn.yaml) | method | Niu et al. | 2016 | OR-CNN | 1 | MORPH-II |
| [`2017-chen-ranking-cnn`](2017-chen-ranking-cnn.yaml) | method | Chen et al. | 2017 | Ranking-CNN | 1 | MORPH-II |
| [`2017-gao-dldl`](2017-gao-dldl.yaml) | method | Gao et al. | 2017 | DLDL | 4 | MORPH-II |
| [`2018-angulu-survey`](2018-angulu-survey.yaml) | review | Angulu et al. | 2018 |  | 0 | none |
| [`2018-gao-dldl-v2`](2018-gao-dldl-v2.yaml) | method | Gao et al. | 2018 | DLDL-v2 | 2 | MORPH-II |
| [`2018-pan-mean-variance-loss`](2018-pan-mean-variance-loss.yaml) | method | Pan et al. | 2018 | Mean-Variance Loss | 6 | FG-NET, MORPH-II |
| [`2018-rothe-dex`](2018-rothe-dex.yaml) | method | Rothe et al. | 2018 | DEX | 4 | FG-NET, MORPH-II |
| [`2018-shen-drf`](2018-shen-drf.yaml) | method | Shen et al. | 2018 | DRFs | 6 | CACD, FG-NET, MORPH-II |
| [`2018-yang-ssr-net`](2018-yang-ssr-net.yaml) | method | Yang et al. | 2018 | SSR-Net | 1 | MORPH-II |
| [`2019-li-bridgenet`](2019-li-bridgenet.yaml) | method | Li et al. | 2019 | BridgeNet | 3 | FG-NET, MORPH-II |
| [`2019-zhang-c3ae`](2019-zhang-c3ae.yaml) | method | Zhang et al. | 2019 | C3AE | 4 | FG-NET, MORPH-II |
| [`2020-cao-coral`](2020-cao-coral.yaml) | method | Cao et al. | 2020 | CORAL | 2 | CACD, MORPH-II |
| [`2020-carletti-survey`](2020-carletti-survey.yaml) | review | Carletti et al. | 2020 |  | 0 | none |
| [`2020-wen-avdl`](2020-wen-avdl.yaml) | method | Wen et al. | 2020 | AVDL | 4 | FG-NET, MORPH-II |
| [`2021-agbo-ajala-survey`](2021-agbo-ajala-survey.yaml) | review | Agbo-Ajala and Viriri | 2021 |  | 0 | none |
| [`2022-lee-gol`](2022-lee-gol.yaml) | method | Lee et al. | 2022 | GOL | 7 | CACD, MORPH-II, UTKFace |
| [`2022-li-ordinalclip`](2022-li-ordinalclip.yaml) | method | Li et al. | 2022 | OrdinalCLIP | 1 | MORPH-II |
| [`2022-shin-mwr`](2022-shin-mwr.yaml) | method | Shin et al. | 2022 | MWR | 8 | CACD, FG-NET, MORPH-II, UTKFace |
| [`2023-chen-daa`](2023-chen-daa.yaml) | method | Chen et al. | 2023 | DAA | 5 | FG-NET, IMDB-Clean, MORPH-II |
| [`2023-kuprashevich-mivolo`](2023-kuprashevich-mivolo.yaml) | method | Kuprashevich and Tolstykh | 2023 | MiVOLO | 5 | AgeDB, IMDB-Clean, UTKFace |
| [`2024-kuprashevich-mivolo-v2`](2024-kuprashevich-mivolo-v2.yaml) | method | Kuprashevich et al. | 2024 | MiVOLO384 | 2 | CACD, IMDB-Clean |
| [`2024-paplham-benchmark`](2024-paplham-benchmark.yaml) | comparative | Paplham and Franc | 2024 |  | 100 | AgeDB, CACD, MORPH-II, UTKFace |

## State of the values

1. Every value has `checked: false`: the values were extracted by an AI agent from the full text of each paper, and no person has compared them with the papers yet.
2. For the papers with a LaTeX source on arXiv, a script found every value in the table row of the source. This is a check of the extraction, not the check by a person that `checked: true` means.
3. The protocols differ between papers (random or subject-exclusive splits, subsets of MORPH II, pretraining data), so the values of different papers are not comparable as they are. `protocol_stated` gives the protocol of each value.
4. Not recorded yet: metrics other than MAE (cumulative score, the epsilon-error of ChaLearn) and datasets other than MORPH II and the datasets that have a card in the catalog.
5. Two reviews (Carletti et al.; Agbo-Ajala and Viriri) are described from their abstracts only.

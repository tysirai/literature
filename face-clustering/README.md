# Face clustering

Papers on face clustering, where a method groups face images by identity without identity labels at test time, and the results they report: 34 works (34 method papers) and 139 values (114 on MS1M-Clustering, 25 on IJB-B-Clustering). 14 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Two benchmarks and one metric are recorded: the F-score of the clusters (`f1`).

1. `MS1M-Clustering`: the test parts of MS-Celeb-1M with 584K, 1.74M, 2.89M, 4.05M and 5.21M images. `protocol_stated` starts with the part (`584K images.`) and the kind of F-score (`Pairwise F-score.` or `BCubed F-score.`).
2. `IJB-B-Clustering`: the subsets of IJB-B with 512, 1024 and 1845 identities. `protocol_stated` starts with the subset (`512 identities.`) and `BCubed F-score.`.

The next sentence is the scale of the value as the paper prints it: `Percent.` or `Ratio.`. The words of the paper follow: the features, supervised or unsupervised clustering, the training part. Two values are comparable only when the part, the kind of F-score and the features agree.

Not recorded: NMI, precision and recall, other datasets (DeepFashion, YouTube Faces, video face clustering in films), the accuracy of face recognition after training with pseudo labels. A value is recorded only when the paper names the part and the kind of F-score. A method paper has the values of its final models only, at most two per dataset; each result names its model in `method` when there are several.

The works are the most cited candidates of two searches on arXiv (2026-12-25, citation counts of Semantic Scholar), and a list of known papers matched by their title on arXiv, so papers without an arXiv copy are missing. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | MS1M-Clustering | IJB-B-Clustering |
|---|---|---|---|---|---|---|---|
| [`2015-schroff-facenet`](2015-schroff-facenet.yaml) | method | Schroff et al. | 2015 | FaceNet | 0 |  |  |
| [`2016-otto-approximate-rank-order`](2016-otto-approximate-rank-order.yaml) | method | Otto et al. | 2016 | Approximate Rank-Order clustering | 0 |  |  |
| [`2016-sankaranarayanan-tpe`](2016-sankaranarayanan-tpe.yaml) | method | Sankaranarayanan et al. | 2016 | Triplet Probability Embedding (TPE) | 0 |  |  |
| [`2017-he-imitation-learning`](2017-he-imitation-learning.yaml) | method | He et al. | 2017 | Face grouping by imitation learning | 0 |  |  |
| [`2017-jin-erdos-renyi`](2017-jin-erdos-renyi.yaml) | method | Jin et al. | 2017 | Erdős-Rényi clustering with rank-1 counts verification | 0 |  |  |
| [`2017-lin-pahc`](2017-lin-pahc.yaml) | method | Lin et al. | 2017 | Proximity-Aware Hierarchical Clustering (PAHC) | 0 |  |  |
| [`2018-shi-conpac`](2018-shi-conpac.yaml) | method | Shi et al. | 2018 | ConPaC | 3 |  | 3 |
| [`2018-zhan-cdp`](2018-zhan-cdp.yaml) | method | Zhan et al. | 2018 | Consensus-Driven Propagation (CDP) | 0 |  |  |
| [`2019-sarfraz-finch`](2019-sarfraz-finch.yaml) | method | Sarfraz et al. | 2019 | FINCH | 0 |  |  |
| [`2019-sharma-tsiam-ssiam`](2019-sharma-tsiam-ssiam.yaml) | method | Sharma et al. | 2019 | TSiam and SSiam | 0 |  |  |
| [`2019-tapaswi-bcl`](2019-tapaswi-bcl.yaml) | method | Tapaswi et al. | 2019 | Ball Cluster Learning | 0 |  |  |
| [`2019-wang-linkage-gcn`](2019-wang-linkage-gcn.yaml) | method | Wang et al. | 2019 | Linkage-based GCN | 9 |  | 9 |
| [`2019-yang-gcn-d-gcn-s`](2019-yang-gcn-d-gcn-s.yaml) | method | Yang et al. | 2019 | GCN-D + GCN-S | 2 | 2 |  |
| [`2020-roychowdhury-clustering-uncertainty`](2020-roychowdhury-clustering-uncertainty.yaml) | method | RoyChowdhury et al. | 2020 | Identity separation and clustering uncertainty modulation | 0 |  |  |
| [`2020-sharma-ccl`](2020-sharma-ccl.yaml) | method | Sharma et al. | 2020 | CCL | 0 |  |  |
| [`2020-wang-cda`](2020-wang-cda.yaml) | method | Wang and Deng | 2020 | CDA | 0 |  |  |
| [`2020-yang-gcn-v-gcn-e`](2020-yang-gcn-v-gcn-e.yaml) | method | Yang et al. | 2020 | GCN-V + GCN-E | 20 | 20 |  |
| [`2021-brown-muhpc`](2021-brown-muhpc.yaml) | method | Brown et al. | 2021 | MuHPC | 0 |  |  |
| [`2021-liu-pairwise-clustering`](2021-liu-pairwise-clustering.yaml) | method | Liu et al. | 2021 | Pairwise-based Clustering | 10 | 10 |  |
| [`2021-shen-star-fc`](2021-shen-star-fc.yaml) | method | Shen et al. | 2021 | STAR-FC | 9 | 9 |  |
| [`2021-xing-hi-lander`](2021-xing-hi-lander.yaml) | method | Xing et al. | 2021 | Hi-LANDER | 0 |  |  |
| [`2021-ye-facet`](2021-ye-facet.yaml) | method | Ye et al. | 2021 | FaceT | 13 | 10 | 3 |
| [`2022-chen-ndde-tpdi`](2022-chen-ndde-tpdi.yaml) | method | Chen et al. | 2022 | NDDe and TPDi | 20 | 20 |  |
| [`2022-montero-ogmc`](2022-montero-ogmc.yaml) | method | Montero et al. | 2022 | OGMC | 6 | 5 | 1 |
| [`2022-sharma-active-speaker-faces`](2022-sharma-active-speaker-faces.yaml) | method | Sharma and Narayanan | 2022 | Active speaker face clustering for speaker diarization | 0 |  |  |
| [`2022-wang-ada-nets`](2022-wang-ada-nets.yaml) | method | Wang et al. | 2022 | Ada-NETS | 10 | 10 |  |
| [`2022-yu-facemap`](2022-yu-facemap.yaml) | method | Yu et al. | 2022 | FaceMap | 10 | 10 |  |
| [`2022-zhu-lafr`](2022-zhu-lafr.yaml) | method | Zhu et al. | 2022 | LaFR | 0 |  |  |
| [`2023-cao-nasa`](2023-cao-nasa.yaml) | method | Cao et al. | 2023 | NASA | 11 | 8 | 3 |
| [`2023-wang-vc-trsf`](2023-wang-vc-trsf.yaml) | method | Wang et al. | 2023 | Video-centralised transformer | 0 |  |  |
| [`2023-zhang-joint-label-contrastive-clustering`](2023-zhang-joint-label-contrastive-clustering.yaml) | method | Zhang | 2023 | Joint label classification and supervised contrastive clustering | 6 |  | 6 |
| [`2024-walawalkar-videoclusternet`](2024-walawalkar-videoclusternet.yaml) | method | Walawalkar and Garrido | 2024 | VideoClusterNet | 0 |  |  |
| [`2025-zhang-diff-cluster`](2025-zhang-diff-cluster.yaml) | method | Zhang et al. | 2025 | Diff-Cluster | 10 | 10 |  |
| [`2026-liao-vista`](2026-liao-vista.yaml) | method | Liao et al. | 2026 | VISTA | 0 |  |  |

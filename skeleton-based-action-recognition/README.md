# Skeleton-based action recognition

Papers that give the action class of a sequence of body joints, and the results they report on NTU RGB+D (60 classes) and NTU RGB+D 120: 172 works (168 method papers, 2 comparative studies, 2 dataset papers) and 1,148 values (516 on NTU-RGB-D-120, 632 on NTU-RGB-D-60). 164 works have values; the other 8 are on the task and report only on other datasets, other measures or other settings, as their notes say. No value is checked by a person yet.

Two datasets and one metric are recorded:

1. `NTU-RGB-D-60`: 60 classes, with the cross-subject and the cross-view protocol.
2. `NTU-RGB-D-120`: 120 classes, with the cross-subject and the cross-setup protocol.
3. `accuracy`: the top-1 accuracy over the action classes, in percent.

One model gives up to four values here, one for each protocol of each dataset.

`protocol_stated` starts with three sentences:

1. The protocol: `Cross-subject.` or `Cross-view.` on NTU-RGB-D-60, `Cross-subject.` or `Cross-setup.` on NTU-RGB-D-120. The test people, cameras or setups are not in the training set. Some papers call the second protocol of NTU-RGB-D-120 cross-view and never name cross-setup; the second pass left these values out.
2. The streams whose scores are fused: `Streams: joint.`, `Streams: joint and bone.`, `Streams: joint, bone, joint motion and bone motion.`, `Streams: <as the paper names them>.` or `Streams not stated.` When one network takes several of these inputs at once, the free words say `fused inside one network`.
3. The skeletons: `Kinect 3D skeletons.` (the skeletons of the dataset, also when the paper only says that it uses them), `Estimated 2D poses.` (from a pose estimator on the RGB frames, which the free words name), `Estimated 3D poses.` (computed from the RGB frames of several cameras) or `Skeleton source not stated.`

After these sentences come words of the paper on the number of input frames, the number of fused models, text or language supervision in the training, and a self-supervised pretraining.

Two values are comparable only when the dataset, the protocol, the streams and the source of the skeletons agree. The number of fused models changes the values too, so it must be compared as well. A setting that is not stated can be another one, so it does not show that two values are comparable.

Not recorded: top-5 accuracy; Kinetics-Skeleton, NW-UCLA, SBU, PKU-MMD, UAV-Human, FineGYM, SHREC and every other dataset; results that also read RGB, depth or infrared frames at test time; linear evaluation, k-NN and fine-tuning on a part of the labels after a self-supervised pretraining; one-shot, few-shot and zero-shot results; early action prediction. A self-supervised model that is fine-tuned with all the labels is recorded, and the free words say it. A method paper has the values of its final models only, as they stand in the comparison with other methods: the fused result, and the result of one stream when that table has it. Rows of single streams from an ablation table are left out. There are at most four models or settings for each dataset and protocol.

The papers were found in two passes:

1. The first pass (2026-12-27) searched arXiv, Semantic Scholar, OpenAlex and Crossref: 1,982 titles after the removal of duplicates. Its files are the best known methods of the task, then the most cited candidates, then recent ones.
2. The second pass (2026-12-28) searched arXiv and OpenAlex for papers of 2024 to 2026, also for open copies outside arXiv. Of 146 titles that fit the topic, 104 were read. 92 of them have a file here. The other 12 have no result of a training with all the labels: they are self-supervised methods with linear evaluation, or methods for few labels.

For each paper the arXiv copy was read, or the open copy of the publisher or a preprint server when there is no arXiv copy. It can differ from the published version; the notes name the version. What is missing: 42 titles of the second pass that were not read (the download of 24 was refused, the text of 13 hardly names the two datasets, and 5 have no text or no record), and older papers without an arXiv copy. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched. Well known methods that are missing for these reasons are Shift-GCN, DGNN, InfoGCN, DC-GCN+ADG, STST and Skeleton MixFormer.

| File | Type | Authors | Year | Method | Values | NTU-RGB-D-60 | NTU-RGB-D-120 |
|---|---|---|---|---|---|---|---|
| [`2016-liu-st-lstm`](2016-liu-st-lstm.yaml) | method | Liu et al. | 2016 | ST-LSTM | 2 | 2 |  |
| [`2016-shahroudy-ntu-rgb-d`](2016-shahroudy-ntu-rgb-d.yaml) | dataset | Shahroudy et al. | 2016 |  | 20 | 20 |  |
| [`2017-huang-lienet`](2017-huang-lienet.yaml) | method | Huang et al. | 2017 | LieNet | 2 | 2 |  |
| [`2017-ke-clips-cnn-mtln`](2017-ke-clips-cnn-mtln.yaml) | method | Ke et al. | 2017 | Clips + CNN + MTLN | 2 | 2 |  |
| [`2017-kim-res-tcn`](2017-kim-res-tcn.yaml) | method | Kim and Reiter | 2017 | Res-TCN | 2 | 2 |  |
| [`2017-li-lstm-cnn`](2017-li-lstm-cnn.yaml) | method | Li et al. | 2017 | LSTM+CNN score fusion | 2 | 2 |  |
| [`2017-li-translation-scale-invariant-mapping`](2017-li-translation-scale-invariant-mapping.yaml) | method | Li et al. | 2017 | Translation-Scale Invariant Image Mapping and Multi-Scale Deep CNN | 2 | 2 |  |
| [`2017-li-two-stream-cnn`](2017-li-two-stream-cnn.yaml) | method | Li et al. | 2017 | Two-stream CNN | 2 | 2 |  |
| [`2017-liu-two-stream-3d-cnn`](2017-liu-two-stream-3d-cnn.yaml) | method | Liu et al. | 2017 | Two-stream 3D CNN | 2 | 2 |  |
| [`2017-song-sta-lstm`](2017-song-sta-lstm.yaml) | method | Song et al. | 2017 | STA-LSTM | 2 | 2 |  |
| [`2017-wang-two-stream-rnn`](2017-wang-two-stream-rnn.yaml) | method | Wang and Wang | 2017 | Two-stream RNN | 2 | 2 |  |
| [`2017-zhang-va-lstm`](2017-zhang-va-lstm.yaml) | method | Zhang et al. | 2017 | VA-LSTM | 2 | 2 |  |
| [`2018-li-hcn`](2018-li-hcn.yaml) | method | Li et al. | 2018 | HCN | 2 | 2 |  |
| [`2018-li-indrnn`](2018-li-indrnn.yaml) | method | Li et al. | 2018 | IndRNN | 4 | 4 |  |
| [`2018-li-stgc`](2018-li-stgc.yaml) | method | Li et al. | 2018 | STGC | 4 | 4 |  |
| [`2018-liu-gca-lstm`](2018-liu-gca-lstm.yaml) | method | Liu et al. | 2018 | GCA-LSTM | 4 | 4 |  |
| [`2018-pham-proposed-resnet`](2018-pham-proposed-resnet.yaml) | method | Pham et al. | 2018 | Proposed-ResNet | 2 | 2 |  |
| [`2018-si-sr-tsl`](2018-si-sr-tsl.yaml) | method | Si et al. | 2018 | SR-TSL | 2 | 2 |  |
| [`2018-thakkar-pb-gcn`](2018-thakkar-pb-gcn.yaml) | method | Thakkar and Narayanan | 2018 | PB-GCN | 2 | 2 |  |
| [`2018-xie-mans`](2018-xie-mans.yaml) | method | Xie et al. | 2018 | MANs | 8 | 8 |  |
| [`2018-yan-st-gcn`](2018-yan-st-gcn.yaml) | method | Yan et al. | 2018 | ST-GCN | 2 | 2 |  |
| [`2019-caetano-skelemotion`](2019-caetano-skelemotion.yaml) | method | Caetano et al. | 2019 | SkeleMotion | 16 | 8 | 8 |
| [`2019-caetano-tsrji`](2019-caetano-tsrji.yaml) | method | Caetano et al. | 2019 | TSRJI | 8 | 4 | 4 |
| [`2019-gao-gr-gcn`](2019-gao-gr-gcn.yaml) | method | Gao et al. | 2019 | GR-GCN | 2 | 2 |  |
| [`2019-li-as-gcn`](2019-li-as-gcn.yaml) | method | Li et al. | 2019 | AS-GCN | 2 | 2 |  |
| [`2019-shi-2s-agcn`](2019-shi-2s-agcn.yaml) | method | Shi et al. | 2019 | 2s-AGCN | 2 | 2 |  |
| [`2019-si-agc-lstm`](2019-si-agc-lstm.yaml) | method | Si et al. | 2019 | AGC-LSTM | 6 | 6 |  |
| [`2019-yang-tssi-glan-ssan`](2019-yang-tssi-glan-ssan.yaml) | method | Yang et al. | 2019 | TSSI + GLAN + SSAN | 2 | 2 |  |
| [`2019-zhang-va-fusion`](2019-zhang-va-fusion.yaml) | method | Zhang et al. | 2019 | VA-fusion | 6 | 6 |  |
| [`2019-zheng-arrn-lstm`](2019-zheng-arrn-lstm.yaml) | method | Zheng et al. | 2019 | ARRN-LSTM | 2 | 2 |  |
| [`2020-cho-ts-san`](2020-cho-ts-san.yaml) | method | Cho et al. | 2020 | TS-SAN | 2 | 2 |  |
| [`2020-liu-ms-g3d`](2020-liu-ms-g3d.yaml) | method | Liu et al. | 2020 | MS-G3D | 8 | 6 | 2 |
| [`2020-liu-ntu-rgb-d-120`](2020-liu-ntu-rgb-d-120.yaml) | dataset | Liu et al. | 2020 |  | 20 |  | 20 |
| [`2020-peng-nas-gcn`](2020-peng-nas-gcn.yaml) | method | Peng et al. | 2020 | NAS-based GCN | 2 | 2 |  |
| [`2020-shi-dsta-net`](2020-shi-dsta-net.yaml) | method | Shi et al. | 2020 | DSTA-Net | 4 | 2 | 2 |
| [`2020-shi-ms-aagcn`](2020-shi-ms-aagcn.yaml) | method | Shi et al. | 2020 | MS-AAGCN | 2 | 2 |  |
| [`2020-song-pa-resgcn`](2020-song-pa-resgcn.yaml) | method | Song et al. | 2020 | PA-ResGCN | 16 | 8 | 8 |
| [`2020-ye-dynamic-gcn`](2020-ye-dynamic-gcn.yaml) | method | Ye et al. | 2020 | Dynamic GCN | 4 | 2 | 2 |
| [`2020-zhang-gecnn`](2020-zhang-gecnn.yaml) | method | Zhang et al. | 2020 | GECNN | 6 | 6 |  |
| [`2020-zhang-sgn`](2020-zhang-sgn.yaml) | method | Zhang et al. | 2020 | SGN | 4 | 2 | 2 |
| [`2021-chen-ctr-gcn`](2021-chen-ctr-gcn.yaml) | method | Chen et al. | 2021 | CTR-GCN | 8 | 2 | 6 |
| [`2021-chen-dualhead-net`](2021-chen-dualhead-net.yaml) | method | Chen et al. | 2021 | DualHead-Net | 16 | 8 | 8 |
| [`2021-chen-mst-gcn`](2021-chen-mst-gcn.yaml) | method | Chen et al. | 2021 | MST-GCN | 16 | 8 | 8 |
| [`2021-plizzari-st-tr`](2021-plizzari-st-tr.yaml) | method | Plizzari et al. | 2021 | ST-TR | 16 | 8 | 8 |
| [`2021-song-ra-gcn`](2021-song-ra-gcn.yaml) | method | Song et al. | 2021 | RA-GCN | 8 | 4 | 4 |
| [`2022-duan-dg-stgcn`](2022-duan-dg-stgcn.yaml) | method | Duan et al. | 2022 | DG-STGCN | 16 | 8 | 8 |
| [`2022-duan-poseconv3d`](2022-duan-poseconv3d.yaml) | method | Duan et al. | 2022 | PoseConv3D | 8 | 4 | 4 |
| [`2022-duan-pyskl`](2022-duan-pyskl.yaml) | comparative | Duan et al. | 2022 |  | 24 | 12 | 12 |
| [`2022-li-sym-gnn`](2022-li-sym-gnn.yaml) | method | Li et al. | 2022 | Sym-GNN | 4 | 4 |  |
| [`2022-qiu-sttformer`](2022-qiu-sttformer.yaml) | method | Qiu et al. | 2022 | STTFormer | 4 | 2 | 2 |
| [`2022-wang-tca-gcn`](2022-wang-tca-gcn.yaml) | method | Wang et al. | 2022 | TCA-GCN | 8 | 4 | 4 |
| [`2022-xu-ta-cnn`](2022-xu-ta-cnn.yaml) | method | Xu et al. | 2022 | Ta-CNN | 8 | 4 | 4 |
| [`2022-yang-fgcn`](2022-yang-fgcn.yaml) | method | Yang et al. | 2022 | FGCN | 4 | 2 | 2 |
| [`2022-zhou-hyperformer`](2022-zhou-hyperformer.yaml) | method | Zhou et al. | 2022 | Hyperformer | 8 | 4 | 4 |
| [`2023-huang-skeletongcl`](2023-huang-skeletongcl.yaml) | method | Huang et al. | 2023 | SkeletonGCL | 16 | 8 | 8 |
| [`2023-lee-hd-gcn`](2023-lee-hd-gcn.yaml) | method | Lee et al. | 2023 | HD-GCN | 12 | 6 | 6 |
| [`2023-lee-stc-net`](2023-lee-stc-net.yaml) | method | Lee et al. | 2023 | STC-Net | 12 | 6 | 6 |
| [`2023-mao-mamp`](2023-mao-mamp.yaml) | method | Mao et al. | 2023 | MAMP | 4 | 2 | 2 |
| [`2023-song-efficientgcn`](2023-song-efficientgcn.yaml) | method | Song et al. | 2023 | EfficientGCN | 12 | 6 | 6 |
| [`2023-wang-3mformer`](2023-wang-3mformer.yaml) | method | Wang and Koniusz | 2023 | 3Mformer | 4 | 2 | 2 |
| [`2023-wu-stf-net`](2023-wu-stf-net.yaml) | method | Wu et al. | 2023 | STF-Net | 10 | 8 | 2 |
| [`2023-xiang-gap`](2023-xiang-gap.yaml) | method | Xiang et al. | 2023 | GAP | 16 | 8 | 8 |
| [`2023-yan-skeletonmae`](2023-yan-skeletonmae.yaml) | method | Yan et al. | 2023 | SkeletonMAE | 4 | 2 | 2 |
| [`2023-yang-stream-gcn`](2023-yang-stream-gcn.yaml) | method | Yang et al. | 2023 | Stream-GCN | 10 | 2 | 8 |
| [`2023-zhou-blockgcn`](2023-zhou-blockgcn.yaml) | method | Zhou et al. | 2023 | BlockGCN | 4 | 2 | 2 |
| [`2023-zhou-fr-head`](2023-zhou-fr-head.yaml) | method | Zhou et al. | 2023 | FR Head | 4 | 2 | 2 |
| [`2023-zhu-motionbert`](2023-zhu-motionbert.yaml) | method | Zhu et al. | 2023 | MotionBERT | 2 | 2 |  |
| [`2024-alsarhan-ph-gcn`](2024-alsarhan-ph-gcn.yaml) | method | Alsarhan et al. | 2024 | PH-GCN | 13 | 7 | 6 |
| [`2024-chang-wavelet-decoupling-contrastive`](2024-chang-wavelet-decoupling-contrastive.yaml) | method | Chang et al. | 2024 | WDCE-Net | 2 | 2 |  |
| [`2024-chaudhuri-simba`](2024-chaudhuri-simba.yaml) | method | Chaudhuri and Bhattacharya | 2024 | Simba | 8 | 6 | 2 |
| [`2024-chen-language-meets-progressively`](2024-chen-language-meets-progressively.yaml) | method | Chen et al. | 2024 | C2VL | 8 | 4 | 4 |
| [`2024-cho-auxiliary-task-practical`](2024-cho-auxiliary-task-practical.yaml) | method | Cho et al. | 2024 | AT-GCN | 16 | 8 | 8 |
| [`2024-do-skateformer`](2024-do-skateformer.yaml) | method | Do and Kim | 2024 | SkateFormer | 12 | 6 | 6 |
| [`2024-gunasekara-joint-temporal-pooling`](2024-gunasekara-joint-temporal-pooling.yaml) | method | Gunasekara et al. | 2024 | JMAP | 8 |  | 8 |
| [`2024-han-adaptive-channel-enhanced`](2024-han-adaptive-channel-enhanced.yaml) | method | Han et al. | 2024 | ACE-GCN | 4 | 2 | 2 |
| [`2024-hu-scale-adaptive`](2024-hu-scale-adaptive.yaml) | method | Hu et al. | 2024 | MATR-GCN | 4 | 2 | 2 |
| [`2024-huang-synchronized-fine-grained`](2024-huang-synchronized-fine-grained.yaml) | method | Huang et al. | 2024 | SF-Head | 12 | 4 | 8 |
| [`2024-jiang-gcn-devlstm`](2024-jiang-gcn-devlstm.yaml) | method | Jiang et al. | 2024 | GCN-DevLSTM | 12 | 8 | 4 |
| [`2024-li-motion-guided`](2024-li-motion-guided.yaml) | method | Li et al. | 2024 | M-GCN | 12 | 6 | 6 |
| [`2024-li-self-attention-module`](2024-li-self-attention-module.yaml) | method | Li et al. | 2024 | SA-GCN | 4 | 2 | 2 |
| [`2024-liang-temporal-channel-attention`](2024-liang-temporal-channel-attention.yaml) | method | Liang et al. | 2024 | TCA-MTCF | 4 | 2 | 2 |
| [`2024-liang-topological-symmetry-enhanced`](2024-liang-topological-symmetry-enhanced.yaml) | method | Liang et al. | 2024 | TSE-GCN | 8 | 4 | 4 |
| [`2024-liu-enhancing-low-quality`](2024-liu-enhancing-low-quality.yaml) | method | Liu et al. | 2024 | Part-level knowledge distillation | 8 | 8 |  |
| [`2024-liu-explore-parsing-modality`](2024-liu-explore-parsing-modality.yaml) | method | Liu et al. | 2024 | EPP-Net | 0 |  |  |
| [`2024-liu-mmcl`](2024-liu-mmcl.yaml) | method | Liu et al. | 2024 | MMCL | 4 | 2 | 2 |
| [`2024-mahdavian-ls-har`](2024-mahdavian-ls-har.yaml) | method | Mahdavian et al. | 2024 | LS-HAR | 0 |  |  |
| [`2024-mansouri-design-hardware-implementation`](2024-mansouri-design-hardware-implementation.yaml) | method | Mansouri et al. | 2024 | ResGCN-T | 8 | 8 |  |
| [`2024-martinel-skelmamba`](2024-martinel-skelmamba.yaml) | method | Martinel et al. | 2024 | SkelMamba | 12 | 6 | 6 |
| [`2024-mehmood-extended-stream-temporal`](2024-mehmood-extended-stream-temporal.yaml) | method | Mehmood et al. | 2024 | EMS-TAGCN | 2 | 2 |  |
| [`2024-mehmood-har-spatial-temporal`](2024-mehmood-har-spatial-temporal.yaml) | method | Mehmood et al. | 2024 | ST-RTR | 8 | 4 | 4 |
| [`2024-mehraban-stars`](2024-mehraban-stars.yaml) | method | Mehraban et al. | 2024 | STARS | 8 | 4 | 4 |
| [`2024-moutik-knowledge-integration`](2024-moutik-knowledge-integration.yaml) | method | Moutik et al. | 2024 | SAt-Object Integration | 0 |  |  |
| [`2024-myung-degcn`](2024-myung-degcn.yaml) | method | Myung et al. | 2024 | DeGCN | 4 | 2 | 2 |
| [`2024-oraki-lortsar`](2024-oraki-lortsar.yaml) | method | Oraki et al. | 2024 | LORTSAR | 8 | 4 | 4 |
| [`2024-qin-age`](2024-qin-age.yaml) | method | Qin et al. | 2024 | AGE | 16 | 8 | 8 |
| [`2024-qu-llm-ar`](2024-qu-llm-ar.yaml) | method | Qu et al. | 2024 | LLM-AR | 4 | 2 | 2 |
| [`2024-tempel-autogcn-generic-activity`](2024-tempel-autogcn-generic-activity.yaml) | method | Tempel et al. | 2024 | AutoGCN | 4 | 2 | 2 |
| [`2024-wang-arn-lstm`](2024-wang-arn-lstm.yaml) | method | Wang et al. | 2024 | ARN-LSTM | 0 |  |  |
| [`2024-wang-exploring-high-order`](2024-wang-exploring-high-order.yaml) | method | Wang et al. | 2024 | AMC-STHGNN | 2 | 2 |  |
| [`2024-wang-spst-gcn`](2024-wang-spst-gcn.yaml) | method | Wang et al. | 2024 | SpSt-GCN | 4 | 2 | 2 |
| [`2024-wang-taylor`](2024-wang-taylor.yaml) | method | Wang et al. | 2024 | Taylor videos | 16 | 8 | 8 |
| [`2024-wen-chase`](2024-wen-chase.yaml) | method | Wen et al. | 2024 | CHASE | 2 |  | 2 |
| [`2024-wu-freqmixformer`](2024-wu-freqmixformer.yaml) | method | Wu et al. | 2024 | FreqMixFormer | 12 | 6 | 6 |
| [`2024-wu-freqmixformerv2`](2024-wu-freqmixformerv2.yaml) | method | Wu et al. | 2024 | FreqMixFormerV2 | 8 | 4 | 4 |
| [`2024-wu-improved-pooling`](2024-wu-improved-pooling.yaml) | method | Wu et al. | 2024 | IGPN | 8 | 4 | 4 |
| [`2024-xie-dynamic-spatial`](2024-xie-dynamic-spatial.yaml) | method | Xie et al. | 2024 | DS-GCN | 4 | 2 | 2 |
| [`2024-xu-skeleton2vec`](2024-xu-skeleton2vec.yaml) | method | Xu et al. | 2024 | Skeleton2vec | 4 | 2 | 2 |
| [`2024-yang-expressive-transformation`](2024-yang-expressive-transformation.yaml) | method | Yang et al. | 2024 | SkeleT-GCN | 12 | 6 | 6 |
| [`2024-yin-spatial-hierarchy-temporal`](2024-yin-spatial-hierarchy-temporal.yaml) | method | Yin and Cao | 2024 | HA-CM | 4 | 2 | 2 |
| [`2024-zhang-3d-feature-selection`](2024-zhang-3d-feature-selection.yaml) | method | Zhang et al. | 2024 | 3D-GSD | 3 | 1 | 2 |
| [`2025-al-hakimi-enhanced-spatial-temporal`](2025-al-hakimi-enhanced-spatial-temporal.yaml) | method | Al-Hakimi et al. | 2025 | EMS-AGCN | 3 | 3 |  |
| [`2025-bian-spatialtemporal-heatmap-masked`](2025-bian-spatialtemporal-heatmap-masked.yaml) | method | Bian et al. | 2025 | STH-MAE | 4 | 2 | 2 |
| [`2025-chen-dual-branch-differential`](2025-chen-dual-branch-differential.yaml) | method | Chen et al. | 2025 | DBC-HCN | 4 | 2 | 2 |
| [`2025-chen-latent-space-improved`](2025-chen-latent-space-improved.yaml) | method | Chen et al. | 2025 | SkeletonMVAE and SkeletonMVQVAE | 8 | 4 | 4 |
| [`2025-cho-body-hand-modality`](2025-cho-body-hand-modality.yaml) | method | Cho and Kim | 2025 | BHaRNet | 12 | 6 | 6 |
| [`2025-ding-lstc-mda`](2025-ding-lstc-mda.yaml) | method | Ding et al. | 2025 | LSTC-MDA | 12 | 6 | 6 |
| [`2025-dong-hfgcn`](2025-dong-hfgcn.yaml) | method | Dong et al. | 2025 | HFGCN | 13 | 6 | 7 |
| [`2025-fang-three-stream-fusion`](2025-fang-three-stream-fusion.yaml) | method | Fang et al. | 2025 | 3sFN | 4 | 2 | 2 |
| [`2025-gao-correction-channel-topology`](2025-gao-correction-channel-topology.yaml) | method | Gao et al. | 2025 | PCCTR-GCN | 6 | 6 |  |
| [`2025-gunasekara-spatio-temporal-joint`](2025-gunasekara-spatio-temporal-joint.yaml) | method | Gunasekara et al. | 2025 | STJD | 12 | 6 | 6 |
| [`2025-lasri-dpca-gcn`](2025-lasri-dpca-gcn.yaml) | method | Lasri et al. | 2025 | DPCA-GCN | 4 | 2 | 2 |
| [`2025-li-dynamic-attention`](2025-li-dynamic-attention.yaml) | method | Li et al. | 2025 | DGAN | 4 | 2 | 2 |
| [`2025-li-hyliformer`](2025-li-hyliformer.yaml) | method | Li et al. | 2025 | HyLiFormer | 4 | 2 | 2 |
| [`2025-liang-patch-as-node`](2025-liang-patch-as-node.yaml) | method | Liang et al. | 2025 | PAN | 0 |  |  |
| [`2025-lin-mv-gmn`](2025-lin-mv-gmn.yaml) | method | Lin et al. | 2025 | MV-GMN | 0 |  |  |
| [`2025-liu-protogcn`](2025-liu-protogcn.yaml) | method | Liu et al. | 2025 | ProtoGCN | 12 | 6 | 6 |
| [`2025-liu-skeletonagent`](2025-liu-skeletonagent.yaml) | method | Liu et al. | 2025 | SkeletonAgent | 12 | 6 | 6 |
| [`2025-qiu-evolving-skeletons`](2025-qiu-evolving-skeletons.yaml) | comparative | Qiu and Wang | 2025 |  | 8 | 4 | 4 |
| [`2025-ray-autoregad-hgformer`](2025-ray-autoregad-hgformer.yaml) | method | Ray et al. | 2025 | AutoregAd-HGformer | 4 | 2 | 2 |
| [`2025-ren-g3cn`](2025-ren-g3cn.yaml) | method | Ren et al. | 2025 | G3CN | 16 | 8 | 8 |
| [`2025-shen-parts-mamba`](2025-shen-parts-mamba.yaml) | method | Shen et al. | 2025 | PartsMamba | 4 | 2 | 2 |
| [`2025-wang-view-topology-lightweight`](2025-wang-view-topology-lightweight.yaml) | method | Wang et al. | 2025 | MTR-GCN | 8 | 4 | 4 |
| [`2025-wei-masksem`](2025-wei-masksem.yaml) | method | Wei et al. | 2025 | MaskSem | 4 | 2 | 2 |
| [`2025-wen-enhancing-feature-maps`](2025-wen-enhancing-feature-maps.yaml) | method | WEN et al. | 2025 | PFMESR | 0 |  |  |
| [`2025-wen-improving-interactive-informat`](2025-wen-improving-interactive-informat.yaml) | method | Wen et al. | 2025 | ST-VGCN | 4 | 2 | 2 |
| [`2025-wen-jmm-tgt`](2025-wen-jmm-tgt.yaml) | method | Wen et al. | 2025 | JMM-TGT | 4 | 2 | 2 |
| [`2025-wu-unistformer`](2025-wu-unistformer.yaml) | method | Wu et al. | 2025 | UniSTFormer | 4 | 2 | 2 |
| [`2025-xie-li-agcn`](2025-xie-li-agcn.yaml) | method | Xie and Deng | 2025 | LI-AGCN | 4 | 2 | 2 |
| [`2025-xie-spatial-temporal-over`](2025-xie-spatial-temporal-over.yaml) | method | Xie et al. | 2025 | Sparse ST-GCN | 16 | 8 | 8 |
| [`2025-xin-modeling-internal-contextual`](2025-xin-modeling-internal-contextual.yaml) | method | Xin et al. | 2025 | MICA | 8 | 4 | 4 |
| [`2025-xu-la-gcn`](2025-xu-la-gcn.yaml) | method | Xu et al. | 2025 | LA-GCN | 10 | 2 | 8 |
| [`2025-yang-nonlinear-dependency-hsic`](2025-yang-nonlinear-dependency-hsic.yaml) | method | Yang | 2025 | Non-linear Dependency Modeling with HSIC | 10 | 2 | 8 |
| [`2025-zheng-signal-sgn-2`](2025-zheng-signal-sgn-2.yaml) | method | Zheng et al. | 2025 | Signal-SGN++ | 12 | 6 | 6 |
| [`2025-zheng-signal-sgn`](2025-zheng-signal-sgn.yaml) | method | Zheng et al. | 2025 | Signal-SGN | 12 | 6 | 6 |
| [`2025-zhou-hyper-gcn`](2025-zhou-hyper-gcn.yaml) | method | Zhou et al. | 2025 | Hyper-GCN | 8 | 4 | 4 |
| [`2026-anand-asma`](2026-anand-asma.yaml) | method | Anand et al. | 2026 | ASMa | 8 | 4 | 4 |
| [`2026-bermuth-skarimva`](2026-bermuth-skarimva.yaml) | method | Bermuth et al. | 2026 | Skarimva | 8 | 4 | 4 |
| [`2026-chen-kgs-gcn`](2026-chen-kgs-gcn.yaml) | method | Chen et al. | 2026 | KGS-GCN | 4 | 2 | 2 |
| [`2026-cho-bharnet`](2026-cho-bharnet.yaml) | method | Cho and Kim | 2026 | BHaRNet | 12 | 6 | 6 |
| [`2026-dai-partial-visibility-constrained`](2026-dai-partial-visibility-constrained.yaml) | method | Dai et al. | 2026 | PartialVisGraph | 4 | 2 | 2 |
| [`2026-ilyas-neurosymbolic-framework-concep`](2026-ilyas-neurosymbolic-framework-concep.yaml) | method | Ilyas et al. | 2026 | REASON | 12 | 6 | 6 |
| [`2026-jin-occluded-data`](2026-jin-occluded-data.yaml) | method | Jin et al. | 2026 | ROC-GCN | 4 | 2 | 2 |
| [`2026-lasri-lst-agcn`](2026-lasri-lst-agcn.yaml) | method | Lasri et al. | 2026 | LST-AGCN | 4 | 2 | 2 |
| [`2026-lin-bcote-net`](2026-lin-bcote-net.yaml) | method | Lin et al. | 2026 | BCOTE-Net | 4 | 2 | 2 |
| [`2026-liu-affinity-contrastive-activity`](2026-liu-affinity-contrastive-activity.yaml) | method | Liu et al. | 2026 | ACLNet | 4 | 2 | 2 |
| [`2026-liu-tskel-mamba`](2026-liu-tskel-mamba.yaml) | method | Liu et al. | 2026 | TSkel-Mamba | 16 | 8 | 8 |
| [`2026-ma-progressive-pattern`](2026-ma-progressive-pattern.yaml) | method | Ma and Yu | 2026 | Progressive pattern reconstruction and stage-wise collaborative contrastive learning on DeGCN | 4 | 2 | 2 |
| [`2026-nguyen-variational-contrastive`](2026-nguyen-variational-contrastive.yaml) | method | Nguyen et al. | 2026 | Variational contrastive learning | 4 | 2 | 2 |
| [`2026-nhat-geometry-constrained-dynamic`](2026-nhat-geometry-constrained-dynamic.yaml) | method | Nhat et al. | 2026 | DyGCN | 4 | 2 | 2 |
| [`2026-nugroho-dha-egcn`](2026-nugroho-dha-egcn.yaml) | method | Nugroho and Lie | 2026 | DHA-eGCN | 4 | 2 | 2 |
| [`2026-olaoluwa-e2e-gnet`](2026-olaoluwa-e2e-gnet.yaml) | method | Olaoluwa and Drira | 2026 | E2E-GNet | 4 | 2 | 2 |
| [`2026-pacha-unified-graphskeleton-transfor`](2026-pacha-unified-graphskeleton-transfor.yaml) | method | Pacha et al. | 2026 | UGST-GCN | 4 | 2 | 2 |
| [`2026-shao-finetec`](2026-shao-finetec.yaml) | method | Shao et al. | 2026 | FineTec | 0 |  |  |
| [`2026-wang-llm-enhanced-hierarchical`](2026-wang-llm-enhanced-hierarchical.yaml) | method | Wang et al. | 2026 | HocSLM | 4 | 2 | 2 |
| [`2026-wang-mads-gcn`](2026-wang-mads-gcn.yaml) | method | Wang et al. | 2026 | MADS-GCN | 2 | 2 |  |
| [`2026-wang-subspace-kernel-tensor`](2026-wang-subspace-kernel-tensor.yaml) | method | Wang et al. | 2026 | UKTL | 4 | 2 | 2 |
| [`2026-yang-camera-marginalization-diagnos`](2026-yang-camera-marginalization-diagnos.yaml) | method | Yang et al. | 2026 | CIM | 3 | 3 |  |
| [`2026-yang-skeleton-to-image-encoding`](2026-yang-skeleton-to-image-encoding.yaml) | method | Yang et al. | 2026 | S2I | 8 | 4 | 4 |
| [`2026-ye-sugar`](2026-ye-sugar.yaml) | method | Ye et al. | 2026 | SUGAR | 3 | 2 | 1 |
| [`2026-zheng-s3t-former`](2026-zheng-s3t-former.yaml) | method | Zheng et al. | 2026 | S3T-Former | 16 | 8 | 8 |
| [`2027-peng-cascadeformer`](2027-peng-cascadeformer.yaml) | method | Peng and Yilmaz | 2027 | CascadeFormer | 6 | 6 |  |
| [`2027-zhou-neuropath`](2027-zhou-neuropath.yaml) | method | Zhou et al. | 2027 | NeuroPath | 12 | 6 | 6 |

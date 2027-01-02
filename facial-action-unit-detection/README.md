# Facial action unit detection

Papers on facial action unit detection, where a model decides for each action unit of the Facial Action Coding System whether it is active in a face image or a video frame, and the results they report: 74 works (71 method papers, 3 comparative studies) and 104 values (56 on BP4D, 48 on DISFA). 46 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Two datasets and one metric are recorded: the average F1 score over the action units (`f1`, in percent) on `BP4D` and on `DISFA`. The F1 of single action units is not recorded.

`protocol_stated` starts with two fixed sentences:

1. The number of action units of the average: `12 AUs.` (the usual set on BP4D), `8 AUs.` (the usual set on DISFA), another number, or `Number of AUs not stated.`.
2. The split: `Three-fold cross-validation.` (subject-exclusive, the usual protocol), `Other split.` (named in the words that follow) or `Split not stated.`.

The words of the paper on the backbone, the pretraining and the extra data follow, and on DISFA whether the model was fine-tuned from the BP4D model. Two values are comparable only when the action units and the split agree; the folds themselves differ between papers and are not public for all of them.

Not recorded: the accuracy and the AUC, action unit intensity estimation, other datasets (BP4D+, GFT, Aff-Wild2, EmotioNet), cross-dataset tests, and results with a part of the labels. A method paper has the values of its final models only, at most four per dataset; each result names its model in `method` when there are several.

The works are the most cited candidates of an abstract search on arXiv (2026-12-25, citation counts of Semantic Scholar), so papers without an arXiv copy are missing. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | BP4D | DISFA |
|---|---|---|---|---|---|---|---|
| [`2014-khademi-relative-au`](2014-khademi-relative-au.yaml) | method | Khademi and Morency | 2014 | relative facial AU detection | 0 |  |  |
| [`2015-walecki-vsl-crf`](2015-walecki-vsl-crf.yaml) | method | Walecki et al. | 2015 | VSL-CRF | 1 |  | 1 |
| [`2016-chu-hybrid-network`](2016-chu-hybrid-network.yaml) | method | Chu et al. | 2016 | hybrid network (CNN and LSTM fusion) | 2 | 2 |  |
| [`2016-wu-cjcrf`](2016-wu-cjcrf.yaml) | method | Wu and Ji | 2016 | CJCRF | 0 |  |  |
| [`2017-han-ib-cnn`](2017-han-ib-cnn.yaml) | method | Han et al. | 2017 | IB-CNN | 2 | 1 | 1 |
| [`2017-han-ofs-cnn`](2017-han-ofs-cnn.yaml) | method | Han et al. | 2017 | OFS-CNN | 2 | 1 | 1 |
| [`2017-hussain-3d-distances`](2017-hussain-3d-distances.yaml) | method | Hussain et al. | 2017 | SVM and neural network on 3D facial point distances | 0 |  |  |
| [`2017-li-eac-net`](2017-li-eac-net.yaml) | method | Li et al. | 2017 | EAC-Net | 2 | 1 | 1 |
| [`2017-li-roi-nets`](2017-li-roi-nets.yaml) | method | Li et al. | 2017 | ROI Nets | 5 | 3 | 2 |
| [`2017-romero-aunets`](2017-romero-aunets.yaml) | method | Romero et al. | 2017 | AUNets | 1 | 1 |  |
| [`2018-corneanu-dsin`](2018-corneanu-dsin.yaml) | method | Corneanu et al. | 2018 | DSIN | 4 | 2 | 2 |
| [`2018-dapogny-lep`](2018-dapogny-lep.yaml) | method | Dapogny et al. | 2018 | Local Expression Predictions (LEP) | 0 |  |  |
| [`2018-lim-transfer-ensemble`](2018-lim-transfer-ensemble.yaml) | method | Lim et al. | 2018 | Ensemble of transfer-learned CNNs with segmented faces | 1 |  | 1 |
| [`2018-shao-jaa-net`](2018-shao-jaa-net.yaml) | method | Shao et al. | 2018 | JAA-Net | 2 | 1 | 1 |
| [`2019-jyoti-residen`](2019-jyoti-residen.yaml) | method | Jyoti et al. | 2019 | ResiDen | 0 |  |  |
| [`2019-kollias-facebehaviornet`](2019-kollias-facebehaviornet.yaml) | method | Kollias et al. | 2019 | FaceBehaviorNet | 0 |  |  |
| [`2019-li-srerl`](2019-li-srerl.yaml) | method | Li et al. | 2019 | SRERL | 2 | 1 | 1 |
| [`2019-ma-au-r-cnn`](2019-ma-au-r-cnn.yaml) | method | Ma et al. | 2019 | AU R-CNN | 6 | 3 | 3 |
| [`2019-niu-multi-label-co-regularization`](2019-niu-multi-label-co-regularization.yaml) | method | Niu et al. | 2019 | multi-label co-regularization | 1 | 1 |  |
| [`2020-ji-static-dynamic-au-query`](2020-ji-static-dynamic-au-query.yaml) | method | Ji et al. | 2020 | static and dynamic feature fusion with a query-based AU classification network | 0 |  |  |
| [`2020-liu-au-gcn`](2020-liu-au-gcn.yaml) | method | Liu et al. | 2020 | AU-GCN | 2 | 1 | 1 |
| [`2020-pahl-multi-label-class-balancing`](2020-pahl-multi-label-class-balancing.yaml) | method | Pahl et al. | 2020 | multi-label class balancing algorithm | 0 |  |  |
| [`2021-kollias-affect-analysis-unified`](2021-kollias-affect-analysis-unified.yaml) | method | Kollias and Zafeiriou | 2021 | FaceBehaviorNet | 0 |  |  |
| [`2021-li-sma-net`](2021-li-sma-net.yaml) | method | Li et al. | 2021 | SMA-Net | 2 | 1 | 1 |
| [`2021-saito-improved-pairwise-architecture`](2021-saito-improved-pairwise-architecture.yaml) | method | Saito et al. | 2021 | Improved pairwise deep architecture | 0 |  |  |
| [`2021-shao-jaa-net`](2021-shao-jaa-net.yaml) | method | Shao et al. | 2021 | JÂA-Net | 2 | 1 | 1 |
| [`2021-yan-rtatl`](2021-yan-rtatl.yaml) | method | Yan et al. | 2021 | RTATL | 2 | 1 | 1 |
| [`2021-zhang-mft`](2021-zhang-mft.yaml) | method | Zhang and Yin | 2021 | MFT | 3 | 3 |  |
| [`2022-chen-cisnet`](2022-chen-cisnet.yaml) | method | Chen et al. | 2022 | CISNet | 2 | 1 | 1 |
| [`2022-chen-geocnn`](2022-chen-geocnn.yaml) | method | Chen et al. | 2022 | GeoCNN | 2 | 1 | 1 |
| [`2022-hernandez-deepfn`](2022-hernandez-deepfn.yaml) | method | Hernandez et al. | 2022 | DeepFN | 0 |  |  |
| [`2022-hoai-attention-method`](2022-hoai-attention-method.yaml) | method | Hoai et al. | 2022 | Attention-based method with a lightweight CNN feature extractor | 0 |  |  |
| [`2022-luo-me-graphau`](2022-luo-me-graphau.yaml) | method | Luo et al. | 2022 | ME-GraphAU | 4 | 2 | 2 |
| [`2022-savchenko-frame-level-efficientnet`](2022-savchenko-frame-level-efficientnet.yaml) | method | Savchenko | 2022 | Frame-level emotion recognition with an EfficientNet model pretrained on AffectNet | 0 |  |  |
| [`2022-shao-adld`](2022-shao-adld.yaml) | method | Shao et al. | 2022 | ADLD | 0 |  |  |
| [`2022-shao-arl`](2022-shao-arl.yaml) | method | Shao et al. | 2022 | ARL | 2 | 1 | 1 |
| [`2022-tallec-multi-label-transformer`](2022-tallec-multi-label-transformer.yaml) | method | Tallec et al. | 2022 | Multi-Label Transformer | 0 |  |  |
| [`2022-wang-aural-visual-transformer`](2022-wang-aural-visual-transformer.yaml) | method | Wang et al. | 2022 | Transformer-based aural-visual model with an AU correlation module | 0 |  |  |
| [`2022-wang-transfer-learning`](2022-wang-transfer-learning.yaml) | method | Wang et al. | 2022 | Transfer learning from facial expression recognition | 0 |  |  |
| [`2023-churamani-domain-incremental-bias-mitigation`](2023-churamani-domain-incremental-bias-mitigation.yaml) | comparative | Churamani et al. | 2023 |  | 0 |  |  |
| [`2023-li-clp`](2023-li-clp.yaml) | method | Li and Shan | 2023 | CLP | 2 | 1 | 1 |
| [`2023-li-mal`](2023-li-mal.yaml) | method | Li and Shan | 2023 | MAL | 2 | 1 | 1 |
| [`2023-nguyen-au-relation-cross-attention`](2023-nguyen-au-relation-cross-attention.yaml) | method | Nguyen et al. | 2023 | multi-task cross attention model with AU relation graph | 0 |  |  |
| [`2023-shao-aar`](2023-shao-aar.yaml) | method | Shao et al. | 2023 | AAR | 2 | 1 | 1 |
| [`2023-tallec-monet`](2023-tallec-monet.yaml) | method | Tallec et al. | 2023 | MONET | 2 | 1 | 1 |
| [`2023-vu-vivit-regnet`](2023-vu-vivit-regnet.yaml) | method | Vu et al. | 2023 | Video Vision Transformer with RegNet backbone | 0 |  |  |
| [`2023-wang-spatio-temporal-au-graph`](2023-wang-spatio-temporal-au-graph.yaml) | method | Wang et al. | 2023 | Spatio-Temporal AU Relational Graph Representation Learning | 0 |  |  |
| [`2023-yan-wsrtl`](2023-yan-wsrtl.yaml) | method | Yan et al. | 2023 | WSRTL | 2 | 1 | 1 |
| [`2023-yang-fan-trans`](2023-yang-fan-trans.yaml) | method | Yang et al. | 2023 | FAN-Trans | 2 | 1 | 1 |
| [`2023-yin-multi-modal`](2023-yin-multi-modal.yaml) | method | Yin et al. | 2023 | Multi-modal AU detection with large pre-trained model features | 0 |  |  |
| [`2023-yu-local-region-relationship`](2023-yu-local-region-relationship.yaml) | method | Yu et al. | 2023 | AU detection framework with local region perception and AU relationship learning | 0 |  |  |
| [`2023-zhang-clef`](2023-zhang-clef.yaml) | method | Zhang et al. | 2023 | CLEF | 2 | 1 | 1 |
| [`2024-chang-libreface`](2024-chang-libreface.yaml) | method | Chang et al. | 2024 | LibreFace | 1 | 1 |  |
| [`2024-ge-mgrr-net`](2024-ge-mgrr-net.yaml) | method | Ge et al. | 2024 | MGRR-Net | 2 | 1 | 1 |
| [`2024-ge-vl-fau`](2024-ge-vl-fau.yaml) | method | Ge et al. | 2024 | VL-FAU | 2 | 1 | 1 |
| [`2024-hu-au-llava`](2024-hu-au-llava.yaml) | method | Hu et al. | 2024 | AU-LLaVA | 2 | 1 | 1 |
| [`2024-jin-au-vmae`](2024-jin-au-vmae.yaml) | method | Jin et al. | 2024 | AU-vMAE | 2 | 1 | 1 |
| [`2024-ning-fmae-iat`](2024-ning-fmae-iat.yaml) | method | Ning et al. | 2024 | FMAE-IAT | 4 | 2 | 2 |
| [`2024-shang-aunce`](2024-shang-aunce.yaml) | method | Shang et al. | 2024 | AUNCE | 2 | 1 | 1 |
| [`2024-shang-multi-task-learning`](2024-shang-multi-task-learning.yaml) | method | Shang and Liu | 2024 | multi-task learning strategy | 2 | 1 | 1 |
| [`2024-wang-mdhr`](2024-wang-mdhr.yaml) | method | Wang et al. | 2024 | MDHR | 4 | 2 | 2 |
| [`2024-yin-fg-net`](2024-yin-fg-net.yaml) | method | Yin et al. | 2024 | FG-Net | 2 | 1 | 1 |
| [`2024-yu-aud-tgn`](2024-yu-aud-tgn.yaml) | method | Yu et al. | 2024 | AUD-TGN | 0 |  |  |
| [`2024-yuan-auformer`](2024-yuan-auformer.yaml) | method | Yuan et al. | 2024 | AUFormer | 2 | 1 | 1 |
| [`2024-zhang-mcm`](2024-zhang-mcm.yaml) | method | Zhang et al. | 2024 | MCM | 4 | 3 | 1 |
| [`2025-hu-feallm`](2025-hu-feallm.yaml) | method | Hu et al. | 2025 | FEALLM | 0 |  |  |
| [`2025-li-d2ca`](2025-li-d2ca.yaml) | method | Li et al. | 2025 | D2CA | 0 |  |  |
| [`2025-liu-sacl`](2025-liu-sacl.yaml) | method | Liu et al. | 2025 | SACL | 2 | 1 | 1 |
| [`2025-shao-ac2d`](2025-shao-ac2d.yaml) | method | Shao et al. | 2025 | AC2D | 2 | 1 | 1 |
| [`2025-xing-au-ttt`](2025-xing-au-ttt.yaml) | method | Xing et al. | 2025 | AU-TTT | 2 | 1 | 1 |
| [`2026-feng-csn-ir50`](2026-feng-csn-ir50.yaml) | method | Feng and Sa | 2026 | CSN-IR50 | 1 |  | 1 |
| [`2026-hinduja-leave-one-dataset-out`](2026-hinduja-leave-one-dataset-out.yaml) | comparative | Hinduja et al. | 2026 |  | 0 |  |  |
| [`2026-li-hiva`](2026-li-hiva.yaml) | method | Li et al. | 2026 | HiVA | 2 | 1 | 1 |
| [`2026-savchenko-hsemotion-abaw10`](2026-savchenko-hsemotion-abaw10.yaml) | comparative | Savchenko and Tsypliakova | 2026 |  | 0 |  |  |

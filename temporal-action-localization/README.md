# Temporal action localization

Papers that give the start, the end and the class of each action in an untrimmed video, trained with full labels, and the results they report on THUMOS14 and ActivityNet 1.3: 114 works (112 method papers, 1 comparative study, 1 dataset paper) and 408 values (180 on ActivityNet-1.3, 228 on THUMOS14). 91 works have values; the other 23 are on the task and report only on other datasets, other measures or other settings, or do not name the evaluated set, as their notes say. No value is checked by a person yet.

Two datasets and one metric are recorded:

1. `THUMOS14`: 20 classes, results on the test set.
2. `ActivityNet-1.3`: 200 classes, results on the validation set.
3. `map`: the mean average precision over the action classes, in percent. A detection counts when its temporal intersection over union (tIoU) with a labelled action reaches the threshold.

One model gives up to two values on each dataset: the value at the tIoU 0.5, and the mean over several thresholds as the paper prints it. A mean that the paper does not print is missing here, also when the single values are known.

`protocol_stated` starts with three sentences:

1. The split: `Test set.` for THUMOS14, `Validation set.` for ActivityNet-1.3.
2. The thresholds: `tIoU 0.5.`, `Mean over tIoU 0.3 to 0.7.` (THUMOS14, steps of 0.1) or `Mean over tIoU 0.5 to 0.95.` (ActivityNet-1.3, steps of 0.05).
3. The features: `Features: <name>.` for features of a frozen video network, `End-to-end training: <backbone>.` when the video network is trained together with the detector, or `Features not stated.`

After these sentences come words of the paper on the input (RGB only, or RGB and optical flow), the external video classifier that gives the class scores, the proposals of another method, and the fusion of several models.

Two values are comparable only when the dataset, the split, the thresholds and the features agree. The input and the external video classifier change the values too, so they must be compared as well. A setting that is not stated can be another one, so it does not show that two values are comparable.

Some papers print values but do not name the evaluated set, or do not write which thresholds their mean covers. Such values are missing here, and the notes of the file say so. For THUMOS14 it is enough that the paper gives the 212 or 213 labelled test videos next to the 200 validation videos. For ActivityNet-1.3 the paper must name the validation set for the evaluation, or give only training and validation videos.

Not recorded: the mAP at the other single thresholds, and means over other thresholds, for example 0.1 to 0.5 or 0.1 to 0.7 on THUMOS14; the average recall of proposals; ActivityNet 1.2, HACS, EPIC-Kitchens, Ego4D, MultiTHUMOS, Charades, FineAction and every other dataset; results of the test server of ActivityNet; weakly supervised, point-supervised, semi-supervised, few-shot, zero-shot and open-vocabulary settings; online detection. A method paper has the values of its final models only, at most four models or settings for each dataset.

The papers were found in two passes:

1. The first pass (2026-12-27) searched arXiv, Semantic Scholar, OpenAlex and Crossref: 1,441 titles after the removal of duplicates. Its files are the best known methods of the task, then the most cited candidates, then recent ones.
2. The second pass (2026-12-28) searched arXiv and OpenAlex for papers of 2024 to 2026, also for open copies outside arXiv. Of 49 titles that fit the topic, 37 were read. 34 of them have a file here. The other 3 are an open-set method, a study of existing detectors without results of its own, and a paper that calls a part of its own results fictional.

For each paper the arXiv copy was read, or the open copy of the publisher when there is no arXiv copy. It can differ from the published version; the notes name the version. What is missing: 12 titles of the second pass that were not read (the download of 4 was refused, and 8 have no link to an open file), and older papers without an arXiv copy. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched. Well known methods that are missing for these reasons are SST, SS-TAD, PBRNet and the Pyramid of Score Distribution Features.

| File | Type | Authors | Year | Method | Values | THUMOS14 | ActivityNet-1.3 |
|---|---|---|---|---|---|---|---|
| [`2016-shou-s-cnn`](2016-shou-s-cnn.yaml) | method | Shou et al. | 2016 | S-CNN | 1 | 1 |  |
| [`2016-yeung-frame-glimpses`](2016-yeung-frame-glimpses.yaml) | method | Yeung et al. | 2016 | Frame Glimpses | 1 | 1 |  |
| [`2017-gao-cbr`](2017-gao-cbr.yaml) | method | Gao et al. | 2017 | CBR | 2 | 2 |  |
| [`2017-gao-turn-tap`](2017-gao-turn-tap.yaml) | method | Gao et al. | 2017 | TURN | 4 | 4 |  |
| [`2017-lin-ssad`](2017-lin-ssad.yaml) | method | Lin et al. | 2017 | SSAD | 1 | 1 |  |
| [`2017-shou-cdc`](2017-shou-cdc.yaml) | method | Shou et al. | 2017 | CDC | 2 | 1 | 1 |
| [`2017-xiong-tag`](2017-xiong-tag.yaml) | method | Xiong et al. | 2017 | TAG | 5 | 1 | 4 |
| [`2017-xu-r-c3d`](2017-xu-r-c3d.yaml) | method | Xu et al. | 2017 | R-C3D | 4 | 2 | 2 |
| [`2017-yuan-sms`](2017-yuan-sms.yaml) | method | Yuan et al. | 2017 | SMS | 1 | 1 |  |
| [`2017-zhao-ssn`](2017-zhao-ssn.yaml) | method | Zhao et al. | 2017 | SSN | 2 | 2 |  |
| [`2018-alwassel-action-search`](2018-alwassel-action-search.yaml) | method | Alwassel et al. | 2018 | Action Search | 1 | 1 |  |
| [`2018-chao-tal-net`](2018-chao-tal-net.yaml) | method | Chao et al. | 2018 | TAL-Net | 2 | 1 | 1 |
| [`2018-gao-ctap`](2018-gao-ctap.yaml) | method | Gao et al. | 2018 | CTAP | 2 | 2 |  |
| [`2018-lin-bsn`](2018-lin-bsn.yaml) | method | Lin et al. | 2018 | BSN | 4 | 2 | 2 |
| [`2018-qiu-etp`](2018-qiu-etp.yaml) | method | Qiu et al. | 2018 | ETP | 1 | 1 |  |
| [`2018-yang-tpc`](2018-yang-tpc.yaml) | method | Yang et al. | 2018 | TPC network | 2 | 2 |  |
| [`2019-huang-decouple-ssad`](2019-huang-decouple-ssad.yaml) | method | Huang et al. | 2019 | Decouple-SSAD | 2 | 2 |  |
| [`2019-lin-bmn`](2019-lin-bmn.yaml) | method | Lin et al. | 2019 | BMN | 4 | 2 | 2 |
| [`2019-liu-mgg`](2019-liu-mgg.yaml) | method | Liu et al. | 2019 | MGG | 2 | 2 |  |
| [`2019-long-gtan`](2019-long-gtan.yaml) | method | Long et al. | 2019 | GTAN | 4 | 2 | 2 |
| [`2019-xu-two-stream-r-c3d`](2019-xu-two-stream-r-c3d.yaml) | method | Xu et al. | 2019 | Two-stream R-C3D | 8 | 4 | 4 |
| [`2019-zeng-p-gcn`](2019-zeng-p-gcn.yaml) | method | Zeng et al. | 2019 | P-GCN | 5 | 1 | 4 |
| [`2020-bai-bc-gnn`](2020-bai-bc-gnn.yaml) | method | Bai et al. | 2020 | BC-GNN | 4 | 2 | 2 |
| [`2020-gong-tsa-net`](2020-gong-tsa-net.yaml) | method | Gong et al. | 2020 | TSA-Net | 6 | 4 | 2 |
| [`2020-li-c-tcn`](2020-li-c-tcn.yaml) | method | Li et al. | 2020 | C-TCN | 3 | 1 | 2 |
| [`2020-lin-dbg`](2020-lin-dbg.yaml) | method | Lin et al. | 2020 | DBG | 2 | 2 |  |
| [`2020-xu-g-tad`](2020-xu-g-tad.yaml) | method | Xu et al. | 2020 | G-TAD | 4 | 2 | 2 |
| [`2020-yang-a2net`](2020-yang-a2net.yaml) | method | Yang et al. | 2020 | A2Net | 4 | 2 | 2 |
| [`2020-zhao-intrac-interc`](2020-zhao-intrac-interc.yaml) | method | Zhao et al. | 2020 | IntraC&InterC | 4 | 2 | 2 |
| [`2021-alwassel-tsp`](2021-alwassel-tsp.yaml) | method | Alwassel et al. | 2021 | TSP | 6 | 2 | 4 |
| [`2021-lin-afsd`](2021-lin-afsd.yaml) | method | Lin et al. | 2021 | AFSD | 2 | 2 |  |
| [`2021-liu-muses`](2021-liu-muses.yaml) | dataset | Liu et al. | 2021 |  | 1 |  | 1 |
| [`2021-nawhal-agt`](2021-nawhal-agt.yaml) | method | Nawhal and Mori | 2021 | AGT | 1 | 1 |  |
| [`2021-qing-tcanet`](2021-qing-tcanet.yaml) | method | Qing et al. | 2021 | TCANet | 1 | 1 |  |
| [`2021-sridhar-csa`](2021-sridhar-csa.yaml) | method | Sridhar et al. | 2021 | CSA | 8 | 4 | 4 |
| [`2021-su-bsn-plus-plus`](2021-su-bsn-plus-plus.yaml) | method | Su et al. | 2021 | BSN++ | 3 | 1 | 2 |
| [`2021-tan-rtd-net`](2021-tan-rtd-net.yaml) | method | Tan et al. | 2021 | RTD-Net | 4 | 2 | 2 |
| [`2021-wang-daotad`](2021-wang-daotad.yaml) | method | Wang et al. | 2021 | DaoTAD | 1 | 1 |  |
| [`2021-wang-sstap`](2021-wang-sstap.yaml) | method | Wang et al. | 2021 | SSTAP | 4 | 2 | 2 |
| [`2021-xu-bsp`](2021-xu-bsp.yaml) | method | Xu et al. | 2021 | BSP | 3 | 1 | 2 |
| [`2021-xu-lofi`](2021-xu-lofi.yaml) | method | Xu et al. | 2021 | LoFi | 2 |  | 2 |
| [`2021-zhao-vsgn`](2021-zhao-vsgn.yaml) | method | Zhao et al. | 2021 | VSGN | 9 | 1 | 8 |
| [`2021-zhu-contextloc`](2021-zhu-contextloc.yaml) | method | Zhu et al. | 2021 | ContextLoc | 5 | 1 | 4 |
| [`2022-chang-atag`](2022-chang-atag.yaml) | method | Chang et al. | 2022 | ATAG | 3 | 1 | 2 |
| [`2022-chen-dcan`](2022-chen-dcan.yaml) | method | Chen et al. | 2022 | DCAN | 3 | 1 | 2 |
| [`2022-chen-faster-tad`](2022-chen-faster-tad.yaml) | method | Chen et al. | 2022 | Faster-TAD | 4 |  | 4 |
| [`2022-cheng-tallformer`](2022-cheng-tallformer.yaml) | method | Cheng and Bertasius | 2022 | TallFormer | 12 | 6 | 6 |
| [`2022-liu-e2e-tad`](2022-liu-e2e-tad.yaml) | method | Liu et al. | 2022 | E2E-TAD | 4 | 2 | 2 |
| [`2022-liu-tadtr`](2022-liu-tadtr.yaml) | method | Liu et al. | 2022 | TadTR | 16 | 8 | 8 |
| [`2022-nag-tags`](2022-nag-tags.yaml) | method | Nag et al. | 2022 | TAGS | 4 | 4 |  |
| [`2022-shi-react`](2022-shi-react.yaml) | method | Shi et al. | 2022 | ReAct | 0 |  |  |
| [`2022-wang-rcl`](2022-wang-rcl.yaml) | method | Wang et al. | 2022 | RCL | 7 | 1 | 6 |
| [`2022-weng-stpt`](2022-weng-stpt.yaml) | method | Weng et al. | 2022 | STPT | 4 | 2 | 2 |
| [`2022-xia-refactornet`](2022-xia-refactornet.yaml) | method | Xia et al. | 2022 | RefactorNet | 4 | 2 | 2 |
| [`2022-zhang-actionformer`](2022-zhang-actionformer.yaml) | method | Zhang et al. | 2022 | ActionFormer | 8 | 4 | 4 |
| [`2023-kim-self-detr`](2023-kim-self-detr.yaml) | method | Kim et al. | 2023 | Self-DETR | 2 | 2 |  |
| [`2023-liu-etad`](2023-liu-etad.yaml) | method | Liu et al. | 2023 | ETAD | 6 | 2 | 4 |
| [`2023-nag-difftad`](2023-nag-difftad.yaml) | method | Nag et al. | 2023 | DiffTAD | 6 | 6 |  |
| [`2023-shao-asl`](2023-shao-asl.yaml) | method | Shao et al. | 2023 | ASL | 2 | 2 |  |
| [`2023-shi-tridet`](2023-shi-tridet.yaml) | method | Shi et al. | 2023 | TriDet | 4 | 2 | 2 |
| [`2023-tang-temporalmaxer`](2023-tang-temporalmaxer.yaml) | method | Tang et al. | 2023 | TemporalMaxer | 2 | 2 |  |
| [`2023-wang-videomae-v2`](2023-wang-videomae-v2.yaml) | method | Wang et al. | 2023 | VideoMAE V2 | 0 |  |  |
| [`2023-yan-unloc`](2023-yan-unloc.yaml) | method | Yan et al. | 2023 | UnLoc | 3 |  | 3 |
| [`2023-yang-basictad`](2023-yang-basictad.yaml) | method | Yang et al. | 2023 | BasicTAD | 12 | 8 | 4 |
| [`2023-zhao-re2tal`](2023-zhao-re2tal.yaml) | method | Zhao et al. | 2023 | Re2TAL | 2 | 2 |  |
| [`2024-chen-technical-report-activitynet`](2024-chen-technical-report-activitynet.yaml) | method | Chen et al. | 2024 | Faster-TAD ensemble | 0 |  |  |
| [`2024-foo-diffusion-process`](2024-foo-diffusion-process.yaml) | method | Foo et al. | 2024 | ADI-Diff | 3 | 2 | 1 |
| [`2024-gu-advancing-boundary-awareness`](2024-gu-advancing-boundary-awareness.yaml) | method | Gu et al. | 2024 | BAN | 2 | 2 |  |
| [`2024-kim-boundary-recovering`](2024-kim-boundary-recovering.yaml) | method | Kim et al. | 2024 | BRN | 0 |  |  |
| [`2024-kim-long-term-pre`](2024-kim-long-term-pre.yaml) | method | Kim et al. | 2024 | LTP | 0 |  |  |
| [`2024-kim-te-tad`](2024-kim-te-tad.yaml) | method | Kim et al. | 2024 | TE-TAD | 8 | 4 | 4 |
| [`2024-lee-enhancing-advanced-s6`](2024-lee-enhancing-advanced-s6.yaml) | method | Lee et al. | 2024 | S6 temporal action localization model with a dual Bi-S6 structure and a recurrent mechanism | 0 |  |  |
| [`2024-liu-adatad`](2024-liu-adatad.yaml) | method | Liu et al. | 2024 | AdaTAD | 0 |  |  |
| [`2024-liu-causaltad`](2024-liu-causaltad.yaml) | method | Liu et al. | 2024 | CausalTAD | 0 |  |  |
| [`2024-reka-introducing-gating-context`](2024-reka-introducing-gating-context.yaml) | method | Reka et al. | 2024 | TAG layer | 2 | 2 |  |
| [`2024-wang-contextdet`](2024-wang-contextdet.yaml) | method | Wang et al. | 2024 | ContextDet | 0 |  |  |
| [`2024-wang-internvideo2`](2024-wang-internvideo2.yaml) | method | Wang et al. | 2024 | InternVideo2 | 0 |  |  |
| [`2024-yang-dyfadet`](2024-yang-dyfadet.yaml) | method | Yang et al. | 2024 | DyFADet | 4 | 4 |  |
| [`2024-yang-temporal2seq`](2024-yang-temporal2seq.yaml) | method | Yang et al. | 2024 | Temporal2Seq | 0 |  |  |
| [`2024-yang-vit-tad`](2024-yang-vit-tad.yaml) | method | Yang et al. | 2024 | ViT-TAD | 8 | 4 | 4 |
| [`2024-zeng-benchmarking-robustness-models`](2024-zeng-benchmarking-robustness-models.yaml) | method | Zeng et al. | 2024 | FrameDrop augmentation and Temporal-Robust Consistency loss | 8 | 4 | 4 |
| [`2024-zeng-unimd`](2024-zeng-unimd.yaml) | method | Zeng et al. | 2024 | UniMD | 2 |  | 2 |
| [`2024-zhai-no-time-to-waste`](2024-zhai-no-time-to-waste.yaml) | method | Zhai et al. | 2024 | SqueezeTime | 2 | 2 |  |
| [`2024-zhu-dual-detrs-label`](2024-zhu-dual-detrs-label.yaml) | method | Zhu et al. | 2024 | DualDETR | 0 |  |  |
| [`2025-ahmadian-del`](2025-ahmadian-del.yaml) | method | Ahmadian et al. | 2025 | DEL | 4 | 2 | 2 |
| [`2025-chen-model-compression-progressive`](2025-chen-model-compression-progressive.yaml) | method | Chen et al. | 2025 | Progressive Block Drop | 4 | 4 |  |
| [`2025-geng-uniav`](2025-geng-uniav.yaml) | method | Geng et al. | 2025 | UniAV | 4 |  | 4 |
| [`2025-gupta-losa`](2025-gupta-losa.yaml) | method | Gupta et al. | 2025 | LoSA | 8 | 6 | 2 |
| [`2025-kim-digit`](2025-kim-digit.yaml) | method | Kim et al. | 2025 | DiGIT | 16 | 8 | 8 |
| [`2025-kim-prediction-feedback-detr`](2025-kim-prediction-feedback-detr.yaml) | method | Kim et al. | 2025 | Pred-DETR | 4 | 4 |  |
| [`2025-li-cltdr-gmg`](2025-li-cltdr-gmg.yaml) | method | Li et al. | 2025 | CLTDR-GMG | 0 |  |  |
| [`2025-liu-enhanced-separated-bidirection`](2025-liu-enhanced-separated-bidirection.yaml) | method | Liu and Peng | 2025 | SBM with BCS | 6 | 6 |  |
| [`2025-liu-opentad`](2025-liu-opentad.yaml) | comparative | Liu et al. | 2025 |  | 0 |  |  |
| [`2025-rathnayaka-tbt-former`](2025-rathnayaka-tbt-former.yaml) | method | Rathnayaka and Thayasivam | 2025 | TBT-Former | 4 | 2 | 2 |
| [`2025-shihab-temporal-zoom-networks`](2025-shihab-temporal-zoom-networks.yaml) | method | Shihab et al. | 2025 | ATR | 0 |  |  |
| [`2025-ullah-hierarchical-stage-transformer`](2025-ullah-hierarchical-stage-transformer.yaml) | method | Ullah et al. | 2025 | PCL-Former | 4 | 2 | 2 |
| [`2025-xu-adaptive`](2025-xu-adaptive.yaml) | method | Xu et al. | 2025 | Adaptive template-guided self-attention network | 2 | 1 | 1 |
| [`2025-zhang-timeloc`](2025-zhang-timeloc.yaml) | method | Zhang et al. | 2025 | TimeLoc | 0 |  |  |
| [`2025-zhu-fddet`](2025-zhu-fddet.yaml) | method | Zhu et al. | 2025 | FDDet | 8 | 4 | 4 |
| [`2026-chen-actionmamba`](2026-chen-actionmamba.yaml) | method | Chen et al. | 2026 | ActionMamba | 0 |  |  |
| [`2026-chen-hyrcap`](2026-chen-hyrcap.yaml) | method | Chen et al. | 2026 | HyrCap | 8 | 4 | 4 |
| [`2026-chen-rista`](2026-chen-rista.yaml) | method | Chen and Tian | 2026 | RISTA | 2 |  | 2 |
| [`2026-copur-alp-net`](2026-copur-alp-net.yaml) | method | Çopur and Atila | 2026 | ALP-Net | 14 | 6 | 8 |
| [`2026-li-freqact`](2026-li-freqact.yaml) | method | Li et al. | 2026 | FreqAct | 6 | 4 | 2 |
| [`2026-li-mitigating-modality-bias`](2026-li-mitigating-modality-bias.yaml) | method | Li et al. | 2026 | ActionVLM | 0 |  |  |
| [`2026-lu-mambatad`](2026-lu-mambatad.yaml) | method | Lu et al. | 2026 | MambaTAD | 8 | 8 |  |
| [`2026-pizarro-sv-tad`](2026-pizarro-sv-tad.yaml) | method | Pizarro et al. | 2026 | SV-TAD | 9 | 6 | 3 |
| [`2026-qiu-scale-latent-compression`](2026-qiu-scale-latent-compression.yaml) | method | Qiu and Yanai | 2026 | MLTC+VTCA | 0 |  |  |
| [`2026-qiu-spatial-focal-adapter`](2026-qiu-spatial-focal-adapter.yaml) | method | Qiu and Yanai | 2026 | ESTF-SSM | 0 |  |  |
| [`2026-sun-liquidtad`](2026-sun-liquidtad.yaml) | method | Sun et al. | 2026 | LiquidTAD | 0 |  |  |
| [`2026-wang-masked-diffusion-language`](2026-wang-masked-diffusion-language.yaml) | method | Wang et al. | 2026 | MDVLM-TAL | 0 |  |  |
| [`2026-wei-tal-cgbr`](2026-wei-tal-cgbr.yaml) | method | Wei et al. | 2026 | TAL-CGBR | 4 | 2 | 2 |
| [`2026-wu-dylora-tad`](2026-wu-dylora-tad.yaml) | method | Wu et al. | 2026 | DyLoRA-TAD | 0 |  |  |
| [`2026-yang-spiketad`](2026-yang-spiketad.yaml) | method | Yang et al. | 2026 | SpikeTAD | 9 | 6 | 3 |

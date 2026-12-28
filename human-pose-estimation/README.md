# Human pose estimation

Papers on the 2D positions of the joints of each person in an image, and the results they report on COCO keypoints and CrowdPose: 146 works (145 method papers, 1 dataset paper) and 515 values (452 on COCO, 63 on CrowdPose). 103 works have values; the other 43 are on the task and report only on other datasets, other measures, with ground-truth or unnamed person boxes or without the name of the split, as their notes say. No value is checked by a person yet.

Two datasets and one metric are recorded:

1. `COCO`: MS COCO with 17 keypoints for each person, on val2017 (5,000 images) or on test-dev.
2. `CrowdPose`: images with crowds, 14 keypoints for each person, on its test set.
3. `ap`: the average precision of the poses, averaged over the object keypoint similarity (OKS) thresholds from 0.50 to 0.95, in percent.

`protocol_stated` starts with three sentences:

1. The split: `COCO val2017.`, `COCO test-dev.` or `CrowdPose test set.` Papers also write val, minival or val-5k for the 5,000 images of val2017. The validation set of 2014 with about 40,000 images is another set, and its values are not recorded. A paper that writes only "COCO validation set" is read as val2017, except when it counts about 2,350 images, which are only the images with annotated people: these values are not recorded. "COCO test set" is read as test-dev only when the paper gives its 20,000 images. OpenPose and Lightweight OpenPose are the exceptions, because the first OpenPose paper uses 1,160 images of the validation set.
2. The approach, in the words of the paper: `Top-down.` (a person detector, then one pose for each box), `Bottom-up.` (all joints, then grouping), `Single-stage.` (poses directly, also end-to-end transformers) or `Approach not stated.`
3. The extra pose data: `Extra data: AI Challenger.`, `Extra data: <name>.` or `No extra data stated.` For CrowdPose, a training that also uses COCO is `Extra data: COCO.` The pretraining of the backbone for classification or detection and the training data of the person detector are not extra pose data and stand in the free words.

After these sentences come words of the paper on the backbone, the input size, the person detector and its AP, the flip test, the multi-scale test and the pretraining.

Two values are comparable only when the dataset, the split and the extra data agree. For top-down methods the person detector and the input size change the value a lot, so they must be compared too: papers use detectors with different AP. Bottom-up and single-stage methods do not take person boxes, and they are often tested with one scale and with several scales.

Not recorded: AP50, AP75, AP by person size, average recall and AP by crowding level; values with ground-truth person boxes, and values of a top-down method when the paper does not say which boxes it used in the test (a sentence on the cropping of detected boxes is not enough); values of a method that is applied without training to a released model; PCKh on MPII, OCHuman, AI Challenger, PoseTrack, Human-Art and every other dataset; whole-body, hand, face and animal keypoints; 3D pose; linear probing and few-shot settings. A method paper has the values of its final models only, at most four for each dataset and split. When there are more, these are the best models; when values with and without extra data, or with one test scale and several, are both printed, both kinds are kept.

The papers were found in two passes:

1. The first pass (2026-12-27) searched arXiv, Semantic Scholar, OpenAlex and Crossref: 1,412 titles after the removal of duplicates. Its files are the best known methods of the task, then the most cited candidates, then recent ones.
2. The second pass (2026-12-28) searched arXiv and OpenAlex for papers of 2024 to 2026 and for papers with an open copy outside arXiv. Of 95 titles that fit the topic, 69 were read. 66 of them have a file here, and the other 3 are not on the task.

For each paper the arXiv copy was read, or the open copy of the publisher when there is no arXiv copy. It can differ from the published version; the notes name the version. What is missing: 26 titles of the second pass that were not read (21 of them because the download was refused), and older papers without an arXiv copy. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched; PETR and CID (both CVPR 2022) have their open copy only there and are missing for this reason.

| File | Type | Authors | Year | Method | Values | COCO | CrowdPose |
|---|---|---|---|---|---|---|---|
| [`2017-cao-part-affinity-fields`](2017-cao-part-affinity-fields.yaml) | method | Cao et al. | 2017 | Part Affinity Fields | 1 | 1 |  |
| [`2017-fang-rmpe`](2017-fang-rmpe.yaml) | method | Fang et al. | 2017 | RMPE | 2 | 2 |  |
| [`2017-he-mask-r-cnn`](2017-he-mask-r-cnn.yaml) | method | He et al. | 2017 | Mask R-CNN | 6 | 6 |  |
| [`2017-newell-associative-embedding`](2017-newell-associative-embedding.yaml) | method | Newell et al. | 2017 | Associative Embedding | 1 | 1 |  |
| [`2017-papandreou-g-rmi`](2017-papandreou-g-rmi.yaml) | method | Papandreou et al. | 2017 | G-RMI | 2 | 2 |  |
| [`2018-chen-cpn`](2018-chen-cpn.yaml) | method | Chen et al. | 2018 | CPN | 4 | 4 |  |
| [`2018-kocabas-multiposenet`](2018-kocabas-multiposenet.yaml) | method | Kocabas et al. | 2018 | MultiPoseNet | 4 | 4 |  |
| [`2018-papandreou-personlab`](2018-papandreou-personlab.yaml) | method | Papandreou et al. | 2018 | PersonLab | 5 | 5 |  |
| [`2018-sun-integral-pose-regression`](2018-sun-integral-pose-regression.yaml) | method | Sun et al. | 2018 | Integral Human Pose Regression | 1 | 1 |  |
| [`2018-xiao-simple-baselines`](2018-xiao-simple-baselines.yaml) | method | Xiao et al. | 2018 | Simple Baselines | 3 | 3 |  |
| [`2019-kreiss-pifpaf`](2019-kreiss-pifpaf.yaml) | method | Kreiss et al. | 2019 | PifPaf | 4 | 4 |  |
| [`2019-li-crowdpose`](2019-li-crowdpose.yaml) | dataset | Li et al. | 2019 |  | 5 | 1 | 4 |
| [`2019-li-mspn`](2019-li-mspn.yaml) | method | Li et al. | 2019 | MSPN | 4 | 4 |  |
| [`2019-moon-posefix`](2019-moon-posefix.yaml) | method | Moon et al. | 2019 | PoseFix | 4 | 4 |  |
| [`2019-nie-spm`](2019-nie-spm.yaml) | method | Nie et al. | 2019 | SPM | 1 | 1 |  |
| [`2019-osokin-lightweight-openpose`](2019-osokin-lightweight-openpose.yaml) | method | Osokin | 2019 | Lightweight OpenPose | 0 |  |  |
| [`2019-su-csm-scarb`](2019-su-csm-scarb.yaml) | method | Su et al. | 2019 | CSM + SCARB | 6 | 6 |  |
| [`2019-sun-hrnet`](2019-sun-hrnet.yaml) | method | Sun et al. | 2019 | HRNet | 7 | 7 |  |
| [`2019-tian-directpose`](2019-tian-directpose.yaml) | method | Tian et al. | 2019 | DirectPose | 5 | 5 |  |
| [`2019-zhang-lpn`](2019-zhang-lpn.yaml) | method | Zhang et al. | 2019 | LPN | 6 | 6 |  |
| [`2019-zhou-centernet`](2019-zhou-centernet.yaml) | method | Zhou et al. | 2019 | CenterNet | 4 | 4 |  |
| [`2020-cai-rsn`](2020-cai-rsn.yaml) | method | Cai et al. | 2020 | RSN | 8 | 8 |  |
| [`2020-cheng-higherhrnet`](2020-cheng-higherhrnet.yaml) | method | Cheng et al. | 2020 | HigherHRNet | 7 | 5 | 2 |
| [`2020-huang-udp`](2020-huang-udp.yaml) | method | Huang et al. | 2020 | UDP | 12 | 8 | 4 |
| [`2020-jin-hgg`](2020-jin-hgg.yaml) | method | Jin et al. | 2020 | HGG | 3 | 3 |  |
| [`2020-li-simple-pose`](2020-li-simple-pose.yaml) | method | Li et al. | 2020 | Simple Pose | 8 | 8 |  |
| [`2020-neff-efficienthrnet`](2020-neff-efficienthrnet.yaml) | method | Neff et al. | 2020 | EfficientHRNet | 8 | 8 |  |
| [`2020-qiu-opec-net`](2020-qiu-opec-net.yaml) | method | Qiu et al. | 2020 | OPEC-Net | 2 | 1 | 1 |
| [`2020-wang-graph-pcnn`](2020-wang-graph-pcnn.yaml) | method | Wang et al. | 2020 | Graph-PCNN | 7 | 7 |  |
| [`2020-wei-pointsetnet`](2020-wei-pointsetnet.yaml) | method | Wei et al. | 2020 | PointSetNet | 2 | 2 |  |
| [`2020-zhang-dark`](2020-zhang-dark.yaml) | method | Zhang et al. | 2020 | DARK | 3 | 3 |  |
| [`2021-braso-centergroup`](2021-braso-centergroup.yaml) | method | Brasó et al. | 2021 | CenterGroup | 7 | 5 | 2 |
| [`2021-cao-openpose`](2021-cao-openpose.yaml) | method | Cao et al. | 2021 | OpenPose | 1 | 1 |  |
| [`2021-geng-dekr`](2021-geng-dekr.yaml) | method | Geng et al. | 2021 | DEKR | 12 | 8 | 4 |
| [`2021-khirodkar-mipnet`](2021-khirodkar-mipnet.yaml) | method | Khirodkar et al. | 2021 | MIPNet | 6 | 4 | 2 |
| [`2021-li-okdhp`](2021-li-okdhp.yaml) | method | Li et al. | 2021 | OKDHP | 3 | 3 |  |
| [`2021-li-prtr`](2021-li-prtr.yaml) | method | Li et al. | 2021 | PRTR | 8 | 8 |  |
| [`2021-li-rle`](2021-li-rle.yaml) | method | Li et al. | 2021 | RLE | 7 | 7 |  |
| [`2021-li-tokenpose`](2021-li-tokenpose.yaml) | method | Li et al. | 2021 | TokenPose | 8 | 8 |  |
| [`2021-liu-polarized-self-attention`](2021-liu-polarized-self-attention.yaml) | method | Liu et al. | 2021 | PSA | 7 | 7 |  |
| [`2021-luo-swahr`](2021-luo-swahr.yaml) | method | Luo et al. | 2021 | SWAHR | 6 | 4 | 2 |
| [`2021-mao-fcpose`](2021-mao-fcpose.yaml) | method | Mao et al. | 2021 | FCPose | 5 | 5 |  |
| [`2021-mao-tfpose`](2021-mao-tfpose.yaml) | method | Mao et al. | 2021 | TFPose | 6 | 6 |  |
| [`2021-shi-inspose`](2021-shi-inspose.yaml) | method | Shi et al. | 2021 | InsPose | 5 | 5 |  |
| [`2021-stoffl-poet`](2021-stoffl-poet.yaml) | method | Stoffl et al. | 2021 | POET | 1 | 1 |  |
| [`2021-yang-transpose`](2021-yang-transpose.yaml) | method | Yang et al. | 2021 | TransPose | 7 | 7 |  |
| [`2021-yu-lite-hrnet`](2021-yu-lite-hrnet.yaml) | method | Yu et al. | 2021 | Lite-HRNet | 6 | 6 |  |
| [`2021-yuan-hrformer`](2021-yuan-hrformer.yaml) | method | Yuan et al. | 2021 | HRFormer | 0 |  |  |
| [`2021-zhang-ccm`](2021-zhang-ccm.yaml) | method | Zhang et al. | 2021 | CCM | 8 | 8 |  |
| [`2022-kreiss-openpifpaf`](2022-kreiss-openpifpaf.yaml) | method | Kreiss et al. | 2022 | OpenPifPaf | 5 | 4 | 1 |
| [`2022-li-dite-hrnet`](2022-li-dite-hrnet.yaml) | method | Li et al. | 2022 | Dite-HRNet | 6 | 6 |  |
| [`2022-li-simcc`](2022-li-simcc.yaml) | method | Li et al. | 2022 | SimCC | 9 | 7 | 2 |
| [`2022-maji-yolo-pose`](2022-maji-yolo-pose.yaml) | method | Maji et al. | 2022 | YOLO-Pose | 6 | 6 |  |
| [`2022-mao-poseur`](2022-mao-poseur.yaml) | method | Mao et al. | 2022 | Poseur | 6 | 6 |  |
| [`2022-mcnally-kapao`](2022-mcnally-kapao.yaml) | method | McNally et al. | 2022 | KAPAO | 10 | 7 | 3 |
| [`2022-wang-litepose`](2022-wang-litepose.yaml) | method | Wang et al. | 2022 | LitePose | 6 | 4 | 2 |
| [`2022-xiao-adaptivepose`](2022-xiao-adaptivepose.yaml) | method | Xiao et al. | 2022 | AdaptivePose | 4 | 4 |  |
| [`2022-xiao-querypose`](2022-xiao-querypose.yaml) | method | Xiao et al. | 2022 | QueryPose | 8 | 6 | 2 |
| [`2022-xu-vitpose`](2022-xu-vitpose.yaml) | method | Xu et al. | 2022 | ViTPose | 6 | 6 |  |
| [`2022-xue-logo-cap`](2022-xue-logo-cap.yaml) | method | Xue et al. | 2022 | LOGO-CAP | 4 | 4 |  |
| [`2023-fang-alphapose`](2023-fang-alphapose.yaml) | method | Fang et al. | 2023 | AlphaPose | 4 | 4 |  |
| [`2023-geng-pct`](2023-geng-pct.yaml) | method | Geng et al. | 2023 | PCT | 6 | 6 |  |
| [`2023-jeong-boir`](2023-jeong-boir.yaml) | method | Jeong et al. | 2023 | BoIR | 8 | 4 | 4 |
| [`2023-jiang-rtmpose`](2023-jiang-rtmpose.yaml) | method | Jiang et al. | 2023 | RTMPose | 4 | 4 |  |
| [`2023-liu-group-pose`](2023-liu-group-pose.yaml) | method | Liu et al. | 2023 | Group Pose | 7 | 6 | 1 |
| [`2023-qiu-diffusionpose`](2023-qiu-diffusionpose.yaml) | method | Qiu et al. | 2023 | DiffusionPose | 4 | 4 |  |
| [`2023-yang-ed-pose`](2023-yang-ed-pose.yaml) | method | Yang et al. | 2023 | ED-Pose | 8 | 5 | 3 |
| [`2023-ye-distilpose`](2023-ye-distilpose.yaml) | method | Ye et al. | 2023 | DistilPose | 4 | 4 |  |
| [`2023-zhou-buctd`](2023-zhou-buctd.yaml) | method | Zhou et al. | 2023 | BUCTD | 7 | 3 | 4 |
| [`2024-an-sharpose`](2024-an-sharpose.yaml) | method | An et al. | 2024 | SHaRPose | 5 | 5 |  |
| [`2024-dang-dhrnet`](2024-dang-dhrnet.yaml) | method | Dang et al. | 2024 | DHRNet | 2 | 1 | 1 |
| [`2024-dang-mamkpd`](2024-dang-mamkpd.yaml) | method | Dang et al. | 2024 | MamKPD | 3 | 3 |  |
| [`2024-fan-lightweight-multiperson-stagge`](2024-fan-lightweight-multiperson-stagge.yaml) | method | Fan et al. | 2024 | SASD | 9 | 8 | 1 |
| [`2024-feng-gateattentionpose`](2024-feng-gateattentionpose.yaml) | method | Feng et al. | 2024 | GateAttentionPose | 0 |  |  |
| [`2024-feng-gatedunipose`](2024-feng-gatedunipose.yaml) | method | Feng et al. | 2024 | GatedUniPose | 0 |  |  |
| [`2024-gu-cross-domain-knowledge`](2024-gu-cross-domain-knowledge.yaml) | method | Gu et al. | 2024 | CDKD | 3 | 3 |  |
| [`2024-gu-focus-low-resolution`](2024-gu-focus-low-resolution.yaml) | method | Gu et al. | 2024 | MGIL | 4 | 4 |  |
| [`2024-han-occluded-based-limb`](2024-han-occluded-based-limb.yaml) | method | Han et al. | 2024 | LJOF | 0 |  |  |
| [`2024-jiang-yolo-rlepose`](2024-jiang-yolo-rlepose.yaml) | method | Jiang et al. | 2024 | YOLO-Rlepose | 2 | 2 |  |
| [`2024-kappan-attention-enhanced-lightweight`](2024-kappan-attention-enhanced-lightweight.yaml) | method | Kappan et al. | 2024 | LAP | 0 |  |  |
| [`2024-khan-estimating-poses-across`](2024-khan-estimating-poses-across.yaml) | method | Khan et al. | 2024 | Unified RTMPose | 0 |  |  |
| [`2024-kuok-gde-pose`](2024-kuok-gde-pose.yaml) | method | Kuok et al. | 2024 | GDE-Pose | 0 |  |  |
| [`2024-lan-dir-bhrnet`](2024-lan-dir-bhrnet.yaml) | method | Lan et al. | 2024 | DIR-BHRNet | 4 | 4 |  |
| [`2024-li-daunet`](2024-li-daunet.yaml) | method | Li et al. | 2024 | DAUNet | 0 |  |  |
| [`2024-lin-sampling-two-stage`](2024-lin-sampling-two-stage.yaml) | method | Lin and Hou | 2024 | Spatiotemporal sampling framework | 0 |  |  |
| [`2024-liu-lightweight-high-resolution`](2024-liu-lightweight-high-resolution.yaml) | method | Liu et al. | 2024 | LE-HRNet | 0 |  |  |
| [`2024-lu-rtmo`](2024-lu-rtmo.yaml) | method | Lu et al. | 2024 | RTMO | 7 | 7 |  |
| [`2024-ma-lightweight-context-aware`](2024-ma-lightweight-context-aware.yaml) | method | Ma et al. | 2024 | CaFTNet | 0 |  |  |
| [`2024-mo-adaptive-target-region`](2024-mo-adaptive-target-region.yaml) | method | Mo et al. | 2024 | Adaptive Target Region Attention Network | 0 |  |  |
| [`2024-ranjan-waterfall-transformer`](2024-ranjan-waterfall-transformer.yaml) | method | Ranjan et al. | 2024 | WTPose | 0 |  |  |
| [`2024-sarode-classroom-inspired-mentor`](2024-sarode-classroom-inspired-mentor.yaml) | method | Sarode et al. | 2024 | ClassroomKD | 0 |  |  |
| [`2024-wang-gtpt`](2024-wang-gtpt.yaml) | method | Wang et al. | 2024 | GTPT | 3 | 3 |  |
| [`2024-wu-drsi-net`](2024-wu-drsi-net.yaml) | method | Wu and Wang | 2024 | DRSI-Net | 6 | 6 |  |
| [`2024-xu-vitpose-plus-plus`](2024-xu-vitpose-plus-plus.yaml) | method | Xu et al. | 2024 | ViTPose++ | 8 | 8 |  |
| [`2024-zhang-mambapose`](2024-zhang-mambapose.yaml) | method | Zhang et al. | 2024 | MambaPose | 0 |  |  |
| [`2025-ahmad-as-dynamic-centroids`](2025-ahmad-as-dynamic-centroids.yaml) | method | Ahmad et al. | 2025 | KDC | 0 |  |  |
| [`2025-ahmad-visualcent`](2025-ahmad-visualcent.yaml) | method | Ahmad et al. | 2025 | VISUALCENT | 2 | 2 |  |
| [`2025-fincato-dualpose`](2025-fincato-dualpose.yaml) | method | Fincato and Vezzani | 2025 | DualPose | 7 | 6 | 1 |
| [`2025-guia-unified-deep-pedestrian`](2025-guia-unified-deep-pedestrian.yaml) | method | Guia and Deveraj | 2025 | Unified Multi-Task Framework | 0 |  |  |
| [`2025-guo-lgm-pose`](2025-guo-lgm-pose.yaml) | method | Guo et al. | 2025 | LGM-Pose | 3 | 3 |  |
| [`2025-han-greit-hrnet`](2025-han-greit-hrnet.yaml) | method | Han and Wang | 2025 | Greit-HRNet | 6 | 6 |  |
| [`2025-jeong-posebh`](2025-jeong-posebh.yaml) | method | Jeong et al. | 2025 | PoseBH | 2 | 2 |  |
| [`2025-ji-coarse-fine-method`](2025-ji-coarse-fine-method.yaml) | method | Ji et al. | 2025 | Two-stage distillation with IGP-GCN | 3 | 2 | 1 |
| [`2025-keles-rspose`](2025-keles-rspose.yaml) | method | Keles et al. | 2025 | RSPose | 0 |  |  |
| [`2025-liang-maqt`](2025-liang-maqt.yaml) | method | Liang et al. | 2025 | MAQT | 3 | 2 | 1 |
| [`2025-liang-sdpose`](2025-liang-sdpose.yaml) | method | Liang et al. | 2025 | SDPose | 1 | 1 |  |
| [`2025-lin-high-resolution-unified`](2025-lin-high-resolution-unified.yaml) | method | Lin et al. | 2025 | MMPose + HRNet-W32 | 1 | 1 |  |
| [`2025-liu-de-hrnet`](2025-liu-de-hrnet.yaml) | method | Liu et al. | 2025 | DE-HRNet | 4 | 4 |  |
| [`2025-lv-posenet`](2025-lv-posenet.yaml) | method | Lv and Ma | 2025 | PoseNet++ | 0 |  |  |
| [`2025-ma-drp-net`](2025-ma-drp-net.yaml) | method | Ma et al. | 2025 | DRP-Net | 0 |  |  |
| [`2025-ma-research-based-parameter`](2025-ma-research-based-parameter.yaml) | method | Ma and Zhang | 2025 | Efficient-RTMO | 0 |  |  |
| [`2025-purkrabek-bbox-mask-pose`](2025-purkrabek-bbox-mask-pose.yaml) | method | Purkrabek and Matas | 2025 | BBox-Mask-Pose | 3 | 3 |  |
| [`2025-purkrabek-probpose`](2025-purkrabek-probpose.yaml) | method | Purkrabek and Matas | 2025 | ProbPose | 0 |  |  |
| [`2025-quetin-beyond-the-encoder`](2025-quetin-beyond-the-encoder.yaml) | method | Quetin et al. | 2025 | DeCon | 3 | 3 |  |
| [`2025-shi-fine-tuning-method`](2025-shi-fine-tuning-method.yaml) | method | Shi et al. | 2025 | Ladder side-tuning | 0 |  |  |
| [`2025-song-token-masked-transformers`](2025-song-token-masked-transformers.yaml) | method | Song et al. | 2025 | TMPose | 0 |  |  |
| [`2025-tan-axial-compression-transformer`](2025-tan-axial-compression-transformer.yaml) | method | Tan et al. | 2025 | ACPose | 0 |  |  |
| [`2025-tang-kan-fpn-stem`](2025-tang-kan-fpn-stem.yaml) | method | Tang | 2025 | KAN-FPN-Stem | 0 |  |  |
| [`2025-tu-hp-yolo`](2025-tu-hp-yolo.yaml) | method | Tu et al. | 2025 | HP-YOLO | 0 |  |  |
| [`2025-wu-pedestrian-based-yolo`](2025-wu-pedestrian-based-yolo.yaml) | method | Wu and Chen | 2025 | YOLO-SwinTransformer | 0 |  |  |
| [`2025-xu-enhanced-yolov8-integrated`](2025-xu-enhanced-yolov8-integrated.yaml) | method | Xu et al. | 2025 | Enhanced YOLOv8 with SimDLKA and DCIOU | 0 |  |  |
| [`2025-zhang-afj-posenet`](2025-zhang-afj-posenet.yaml) | method | Zhang et al. | 2025 | AFJ-PoseNet | 0 |  |  |
| [`2025-zhang-posellm`](2025-zhang-posellm.yaml) | method | Zhang et al. | 2025 | PoseLLM | 0 |  |  |
| [`2025-zhao-lapx`](2025-zhao-lapx.yaml) | method | Zhao et al. | 2025 | LAPX | 4 | 4 |  |
| [`2026-chen-pplcnet-yolov11`](2026-chen-pplcnet-yolov11.yaml) | method | Chen et al. | 2026 | PPLCNet-YOLOv11 | 0 |  |  |
| [`2026-chen-sage`](2026-chen-sage.yaml) | method | Chen et al. | 2026 | SAGE | 0 |  |  |
| [`2026-dong-feature-selection-sharpening`](2026-dong-feature-selection-sharpening.yaml) | method | Dong et al. | 2026 | FSEM-Pose | 2 | 1 | 1 |
| [`2026-feng-gtr`](2026-feng-gtr.yaml) | method | Feng et al. | 2026 | GTR | 4 | 4 |  |
| [`2026-gao-lightweight-algorithm-based`](2026-gao-lightweight-algorithm-based.yaml) | method | Gao et al. | 2026 | Improved YOLO11-Pose | 0 |  |  |
| [`2026-hao-macs-pose`](2026-hao-macs-pose.yaml) | method | Hao et al. | 2026 | MACS-Pose | 1 | 1 |  |
| [`2026-iqbal-graph-based-pattern`](2026-iqbal-graph-based-pattern.yaml) | method | Iqbal et al. | 2026 | Proposed (Ours) | 0 |  |  |
| [`2026-janampa-detrpose`](2026-janampa-detrpose.yaml) | method | Janampa and Pattichis | 2026 | DETRPose | 12 | 8 | 4 |
| [`2026-jocher-yolo26`](2026-jocher-yolo26.yaml) | method | Jocher et al. | 2026 | YOLO26 | 4 | 4 |  |
| [`2026-li-cigpose`](2026-li-cigpose.yaml) | method | Li et al. | 2026 | CIGPose | 7 | 3 | 4 |
| [`2026-li-cspa-net`](2026-li-cspa-net.yaml) | method | Li et al. | 2026 | CSPA-Net | 0 |  |  |
| [`2026-li-er-pose`](2026-li-er-pose.yaml) | method | Li et al. | 2026 | ER-Pose | 10 | 7 | 3 |
| [`2026-lin-fdc-pose`](2026-lin-fdc-pose.yaml) | method | Lin et al. | 2026 | FDC-pose | 0 |  |  |
| [`2026-liu-edgecrafter`](2026-liu-edgecrafter.yaml) | method | Liu et al. | 2026 | EdgeCrafter | 4 | 4 |  |
| [`2026-mahdi-ahmad`](2026-mahdi-ahmad.yaml) | method | Mahdi et al. | 2026 | AHMAD | 0 |  |  |
| [`2026-palma-group-regularized-adaptive`](2026-palma-group-regularized-adaptive.yaml) | method | Palma et al. | 2026 | GASP | 0 |  |  |
| [`2026-purkrabek-bboxmaskpose-v2`](2026-purkrabek-bboxmaskpose-v2.yaml) | method | Purkrabek et al. | 2026 | BBoxMaskPose v2 | 3 | 3 |  |
| [`2026-ren-bims-pose`](2026-ren-bims-pose.yaml) | method | Ren et al. | 2026 | BiMS-Pose | 0 |  |  |
| [`2026-robinson-rf-keypoint`](2026-robinson-rf-keypoint.yaml) | method | Robinson et al. | 2026 | RF-Keypoint | 4 | 4 |  |
| [`2026-wang-context-aware-hierarchical`](2026-wang-context-aware-hierarchical.yaml) | method | Wang et al. | 2026 | CARPose | 0 |  |  |
| [`2026-xu-ihpp`](2026-xu-ihpp.yaml) | method | Xu et al. | 2026 | IHPP | 6 | 3 | 3 |
| [`2026-zhang-research-passenger-posture`](2026-zhang-research-passenger-posture.yaml) | method | Zhang et al. | 2026 | Improved YOLOv8-Pose | 0 |  |  |

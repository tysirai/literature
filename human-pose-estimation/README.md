# Human pose estimation

Papers on the 2D positions of the joints of each person in an image, and the results they report on COCO keypoints and CrowdPose: 80 works (79 method papers, 1 dataset paper) and 406 values (359 on COCO, 47 on CrowdPose). 76 works have values; the other 4 are on the task and report only on other datasets, other measures, with ground-truth person boxes or without the name of the split, as their notes say. No value is checked by a person yet.

Two datasets and one metric are recorded:

1. `COCO`: MS COCO with 17 keypoints for each person, on val2017 (5,000 images) or on test-dev.
2. `CrowdPose`: images with crowds, 14 keypoints for each person, on its test set.
3. `ap`: the average precision of the poses, averaged over the object keypoint similarity (OKS) thresholds from 0.50 to 0.95, in percent.

`protocol_stated` starts with three sentences:

1. The split: `COCO val2017.`, `COCO test-dev.` or `CrowdPose test set.` Papers also write val, minival or val-5k for the 5,000 images of val2017. The validation set of 2014 with about 40,000 images is another set, and its values are not recorded. A paper that writes only "COCO validation set" is read as val2017. OpenPose and Lightweight OpenPose are the exceptions, because the first OpenPose paper uses 1,160 images of the validation set.
2. The approach, in the words of the paper: `Top-down.` (a person detector, then one pose for each box), `Bottom-up.` (all joints, then grouping), `Single-stage.` (poses directly, also end-to-end transformers) or `Approach not stated.`
3. The extra pose data: `Extra data: AI Challenger.`, `Extra data: <name>.` or `No extra data stated.` For CrowdPose, a training that also uses COCO is `Extra data: COCO.` The pretraining of the backbone for classification or detection and the training data of the person detector are not extra pose data and stand in the free words.

After these sentences come words of the paper on the backbone, the input size, the person detector and its AP, the flip test, the multi-scale test and the pretraining.

Two values are comparable only when the dataset, the split and the extra data agree. For top-down methods the person detector and the input size change the value a lot, so they must be compared too: papers use detectors with different AP. Bottom-up and single-stage methods do not take person boxes, and they are often tested with one scale and with several scales.

Not recorded: AP50, AP75, AP by person size, average recall and AP by crowding level; values with ground-truth person boxes, and values of a top-down method when the paper does not say which boxes it used; PCKh on MPII, OCHuman, AI Challenger, PoseTrack, Human-Art and every other dataset; whole-body, hand, face and animal keypoints; 3D pose; linear probing and few-shot settings. A method paper has the values of its final models only, at most four for each dataset and split. When there are more, these are the best models; when values with and without extra data, or with one test scale and several, are both printed, both kinds are kept.

The candidates come from arXiv, Semantic Scholar, OpenAlex and Crossref (2026-12-27): 1,412 titles after the removal of duplicates. The files are the best known methods of the task, then the most cited candidates, then recent ones of 2024 to 2026. For each paper the arXiv copy was read, which can differ from the published version; the notes name the version. What is missing: papers without an arXiv copy (they were not looked up elsewhere), most backbone papers with a part on keypoints, and most papers of the last two years. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched.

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
| [`2024-lu-rtmo`](2024-lu-rtmo.yaml) | method | Lu et al. | 2024 | RTMO | 7 | 7 |  |
| [`2024-xu-vitpose-plus-plus`](2024-xu-vitpose-plus-plus.yaml) | method | Xu et al. | 2024 | ViTPose++ | 8 | 8 |  |
| [`2025-jeong-posebh`](2025-jeong-posebh.yaml) | method | Jeong et al. | 2025 | PoseBH | 2 | 2 |  |
| [`2025-keles-rspose`](2025-keles-rspose.yaml) | method | Keles et al. | 2025 | RSPose | 0 |  |  |
| [`2025-liang-sdpose`](2025-liang-sdpose.yaml) | method | Liang et al. | 2025 | SDPose | 1 | 1 |  |
| [`2025-purkrabek-bbox-mask-pose`](2025-purkrabek-bbox-mask-pose.yaml) | method | Purkrabek and Matas | 2025 | BBox-Mask-Pose | 3 | 3 |  |
| [`2025-purkrabek-probpose`](2025-purkrabek-probpose.yaml) | method | Purkrabek and Matas | 2025 | ProbPose | 0 |  |  |
| [`2026-janampa-detrpose`](2026-janampa-detrpose.yaml) | method | Janampa and Pattichis | 2026 | DETRPose | 12 | 8 | 4 |
| [`2026-jocher-yolo26`](2026-jocher-yolo26.yaml) | method | Jocher et al. | 2026 | YOLO26 | 4 | 4 |  |
| [`2026-liu-edgecrafter`](2026-liu-edgecrafter.yaml) | method | Liu et al. | 2026 | EdgeCrafter | 4 | 4 |  |

# Head pose estimation

Papers on head pose estimation, where a model gives the yaw, pitch and roll of the head from a face image, and the results they report: 103 works (97 method papers, 2 comparative studies, 4 dataset papers) and 126 values (57 on AFLW2000, 69 on BIWI). 50 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Two test sets are recorded, both with `mae`: the mean absolute error of the angle in degrees, averaged over yaw, pitch and roll, as the paper prints it.

1. `AFLW2000`: AFLW2000-3D. Most papers remove the images with an angle outside -99 to 99 degrees and test on 1,969 images; `protocol_stated` gives the number when the paper states it.
2. `BIWI`: the Biwi Kinect Head Pose Database (24 sequences, about 15,000 frames), from the RGB frames only.

The first words of `protocol_stated` give the training set: `Trained on <training set>.` or `Training set not stated.`. Two protocols are usual and are not comparable: training on 300W-LP with tests on AFLW2000 and on BIWI, and training on a part of the BIWI sequences with test on the rest. The notes of a result give the errors of yaw, pitch and roll as printed.

Not recorded: the errors of the single angles as results, a mean that the paper does not print, the mean absolute error of vectors, the geodesic error and other measures, results from the depth image of BIWI, values on a subset of the test set or on a split of the frames that puts a subject in both parts, values on test images changed by the authors, AFLW, Pointing'04, CMU Panoptic, DD-Pose and other datasets, and ablation rows. A method paper has the values of its final models only; when it has several, each result names its model in `method`. Gaze estimation and body pose estimation are other tasks; a work on face alignment, face detection or 3D face reconstruction that also reports the head pose has `coverage: partial`.

Open points.

1. BIWI results trained on 300W-LP are computed on all frames in some papers and on the frames with a detected face (13,219 in several papers) in others; `protocol_stated` gives the number where the paper states it.
2. The rotation convention of the angles differs between papers and is rarely stated.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-25) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | AFLW2000 | BIWI |
|---|---|---|---|---|---|---|---|
| [`2009-ba-vfoa-head-pose`](2009-ba-vfoa-head-pose.yaml) | method | Ba and Odobez | 2009 | GMM/HMM recognition of the visual focus of attention from head pose | 0 |  |  |
| [`2014-geng-mld`](2014-geng-mld.yaml) | method | Geng and Xia | 2014 | MLD-wJ | 0 |  |  |
| [`2015-drouard-gllim`](2015-drouard-gllim.yaml) | method | Drouard et al. | 2015 | GLLiM | 0 |  |  |
| [`2015-mukherjee-deep-head-pose`](2015-mukherjee-deep-head-pose.yaml) | method | Mukherjee and Robertson | 2015 | Deep Head Pose | 0 |  |  |
| [`2015-papazov-tsp`](2015-papazov-tsp.yaml) | method | Papazov et al. | 2015 | Triangular surface patch (TSP) features | 0 |  |  |
| [`2015-yang-pose-rcpr`](2015-yang-pose-rcpr.yaml) | method | Yang et al. | 2015 | Pose-RCPR | 0 |  |  |
| [`2016-choi-pe-asm`](2016-choi-pe-asm.yaml) | method | Choi et al. | 2016 | PE-ASM | 0 |  |  |
| [`2016-zhu-3ddfa`](2016-zhu-3ddfa.yaml) | method | Zhu et al. | 2016 | 3DDFA | 0 |  |  |
| [`2017-drouard-hgllim`](2017-drouard-hgllim.yaml) | method | Drouard et al. | 2017 | hGLLiM | 0 |  |  |
| [`2017-lathuiliere-vgg-ir-ft`](2017-lathuiliere-vgg-ir-ft.yaml) | method | Lathuiliere et al. | 2017 | VGG-IR-FT | 0 |  |  |
| [`2018-cao-cpm-features`](2018-cao-cpm-features.yaml) | method | Cao et al. | 2018 | CPM-based head pose estimation | 0 |  |  |
| [`2018-ruiz-hopenet`](2018-ruiz-hopenet.yaml) | method | Ruiz et al. | 2018 | Multi-Loss ResNet50 | 5 | 2 | 3 |
| [`2018-venturelli-depth-cnn`](2018-venturelli-depth-cnn.yaml) | method | Venturelli et al. | 2018 | CNN head pose regression from depth | 0 |  |  |
| [`2019-abate-qt-pyr`](2019-abate-qt-pyr.yaml) | method | Abate et al. | 2019 | QT_PYR | 2 |  | 2 |
| [`2019-derkach-tensor-decomposition`](2019-derkach-tensor-decomposition.yaml) | method | Derkach et al. | 2019 | Tensor decomposition with trigonometric constraints | 0 |  |  |
| [`2019-gupta-keypoint-heatmaps`](2019-gupta-keypoint-heatmaps.yaml) | method | Gupta et al. | 2019 | Head pose estimation from facial keypoints | 1 |  | 1 |
| [`2019-hong-m2dl`](2019-hong-m2dl.yaml) | method | Hong et al. | 2019 | M2DL | 0 |  |  |
| [`2019-khan-hag-msf-crfs`](2019-khan-hag-msf-crfs.yaml) | method | Khan et al. | 2019 | HAG-MSF-CRFs | 0 |  |  |
| [`2019-liu-gaussian-label-distribution`](2019-liu-gaussian-label-distribution.yaml) | method | Liu et al. | 2019 | Gaussian label distribution learning | 3 | 1 | 2 |
| [`2019-rieger-resnet18-64`](2019-rieger-resnet18-64.yaml) | method | Rieger et al. | 2019 | ResNet18-64 | 0 |  |  |
| [`2019-roth-dd-pose`](2019-roth-dd-pose.yaml) | dataset | Roth and Gavrila | 2019 |  | 0 |  |  |
| [`2019-shao-combined-loss`](2019-shao-combined-loss.yaml) | method | Shao et al. | 2019 | Combined loss with bounding box margin adjustment | 2 | 1 | 1 |
| [`2019-wang-hybrid-coarse-fine`](2019-wang-hybrid-coarse-fine.yaml) | method | Wang et al. | 2019 | Hybrid coarse-fine classification | 1 | 1 |  |
| [`2019-xia-landmark-heatmap`](2019-xia-landmark-heatmap.yaml) | method | Xia et al. | 2019 | CNN with task simplifier and landmark heatmap generator | 2 | 1 | 1 |
| [`2019-yang-fsa-net`](2019-yang-fsa-net.yaml) | method | Yang et al. | 2019 | FSA-Net | 3 | 1 | 2 |
| [`2020-borghi-poseidon-plus`](2020-borghi-poseidon-plus.yaml) | method | Borghi et al. | 2020 | POSEidon+ | 0 |  |  |
| [`2020-dai-rankpose`](2020-dai-rankpose.yaml) | method | Dai et al. | 2020 | RankPose | 2 | 1 | 1 |
| [`2020-li-task-simplified-anchor-guided`](2020-li-task-simplified-anchor-guided.yaml) | method | Li et al. | 2020 | TSIR and AGPE framework | 2 | 1 | 1 |
| [`2020-vo-sae-xgb`](2020-vo-sae-xgb.yaml) | method | Vo et al. | 2020 | SAE-XGB | 0 |  |  |
| [`2020-wang-ralbf`](2020-wang-ralbf.yaml) | method | Wang et al. | 2020 | RALBF | 3 | 3 |  |
| [`2020-yang-coarse-to-fine`](2020-yang-coarse-to-fine.yaml) | method | Yang et al. | 2020 | coarse-to-fine iterative optimization | 0 |  |  |
| [`2020-yuan-spherical-morphing`](2020-yuan-spherical-morphing.yaml) | method | Yuan et al. | 2020 | 3D morphing with spherical parametrization | 0 |  |  |
| [`2020-zhou-whenet`](2020-zhou-whenet.yaml) | method | Zhou and Gregson | 2020 | WHENet | 4 | 2 | 2 |
| [`2021-albiero-img2pose`](2021-albiero-img2pose.yaml) | method | Albiero et al. | 2021 | img2pose | 2 | 1 | 1 |
| [`2021-basak-synthetic-fsa-net`](2021-basak-synthetic-fsa-net.yaml) | method | Basak et al. | 2021 | FSA-Net trained on synthetic data | 1 |  | 1 |
| [`2021-berral-soler-realheponet`](2021-berral-soler-realheponet.yaml) | method | Berral-Soler et al. | 2021 | RealHePoNet | 0 |  |  |
| [`2021-bisogni-hp2ifs`](2021-bisogni-hp2ifs.yaml) | method | Bisogni et al. | 2021 | HP2IFS | 1 |  | 1 |
| [`2021-cao-trinet`](2021-cao-trinet.yaml) | method | Cao et al. | 2021 | TriNet | 3 | 1 | 2 |
| [`2021-dhingra-headposr`](2021-dhingra-headposr.yaml) | method | Dhingra | 2021 | HeadPosr | 5 | 2 | 3 |
| [`2021-hu-bernoulli-heatmap`](2021-hu-bernoulli-heatmap.yaml) | method | Hu et al. | 2021 | Bernoulli heatmap | 2 |  | 2 |
| [`2021-indi-head-pose-gaze`](2021-indi-head-pose-gaze.yaml) | method | Indi et al. | 2021 | Head pose and gaze estimation for e-exam malpractice detection | 0 |  |  |
| [`2021-liu-keypoints-matching`](2021-liu-keypoints-matching.yaml) | method | Liu et al. | 2021 | 3D face reconstruction and 3D-2D keypoints matching | 0 |  |  |
| [`2021-liu-mos`](2021-liu-mos.yaml) | method | Liu et al. | 2021 | MOS | 3 | 3 |  |
| [`2021-valle-mnn`](2021-valle-mnn.yaml) | method | Valle et al. | 2021 | MNN | 2 | 1 | 1 |
| [`2021-viet-multitask-net`](2021-viet-multitask-net.yaml) | method | Viet et al. | 2021 | Multitask-Net | 1 |  | 1 |
| [`2021-viet-uet-headpose`](2021-viet-uet-headpose.yaml) | dataset | Viet et al. | 2021 |  | 0 |  |  |
| [`2021-wu-synergynet`](2021-wu-synergynet.yaml) | method | Wu et al. | 2021 | SynergyNet | 1 | 1 |  |
| [`2021-ye-rcan-epnp`](2021-ye-rcan-epnp.yaml) | method | Ye et al. | 2021 | RCAN and EPnP driver fatigue detection | 0 |  |  |
| [`2022-abate-orc-xgb`](2022-abate-orc-xgb.yaml) | method | Abate et al. | 2022 | ORC_XGB | 2 |  | 2 |
| [`2022-barba-guaman-attention-detection`](2022-barba-guaman-attention-detection.yaml) | method | Barba-Guaman and Valdiviezo-Diaz | 2022 | Attention level detection from head pose | 0 |  |  |
| [`2022-cantarini-hhp-net`](2022-cantarini-hhp-net.yaml) | method | Cantarini et al. | 2022 | HHP-Net | 4 | 2 | 2 |
| [`2022-cao-asg-ldl`](2022-cao-asg-ldl.yaml) | method | Cao et al. | 2022 | ASG-LDL | 3 | 1 | 2 |
| [`2022-dhingra-lwposr`](2022-dhingra-lwposr.yaml) | method | Dhingra | 2022 | LwPosr | 5 | 2 | 3 |
| [`2022-hammadi-clinical-evaluation`](2022-hammadi-clinical-evaluation.yaml) | comparative | Hammadi et al. | 2022 |  | 0 |  |  |
| [`2022-hempel-6drepnet`](2022-hempel-6drepnet.yaml) | method | Hempel et al. | 2022 | 6DRepNet | 3 | 1 | 2 |
| [`2022-hu-temporal-point-cloud`](2022-hu-temporal-point-cloud.yaml) | method | Hu et al. | 2022 | Temporal point cloud model with BLSTM layers | 0 |  |  |
| [`2022-lindamulage-pruning-study`](2022-lindamulage-pruning-study.yaml) | comparative | Lindamulage et al. | 2022 |  | 0 |  |  |
| [`2022-liu-pcl`](2022-liu-pcl.yaml) | method | Liu et al. | 2022 | PCL | 1 | 1 |  |
| [`2022-martyniuk-dad-3dheads`](2022-martyniuk-dad-3dheads.yaml) | dataset | Martyniuk et al. | 2022 |  | 2 | 1 | 1 |
| [`2022-thai-ehpnet`](2022-thai-ehpnet.yaml) | method | Thai et al. | 2022 | EHPNet | 2 | 1 | 1 |
| [`2022-vankayalapati-zernike-moments`](2022-vankayalapati-zernike-moments.yaml) | method | Vankayalapati et al. | 2022 | Hybrid Zernike moment-based framework | 0 |  |  |
| [`2022-wang-fsen`](2022-wang-fsen.yaml) | method | Wang et al. | 2022 | FSEN | 3 | 1 | 2 |
| [`2022-wang-multi-zone-templates`](2022-wang-multi-zone-templates.yaml) | method | Wang et al. | 2022 | Multi-zone templates registration and multi-frame point cloud fusion | 0 |  |  |
| [`2022-xia-atpn`](2022-xia-atpn.yaml) | method | Xia et al. | 2022 | ATPN | 0 |  |  |
| [`2022-zhang-drf-multiloss-cnn`](2022-zhang-drf-multiloss-cnn.yaml) | method | Zhang and Bao | 2022 | Deep regression forests with multiloss CNN head pose estimation | 0 |  |  |
| [`2022-zhou-2d-cube`](2022-zhou-2d-cube.yaml) | method | Zhou et al. | 2022 | 2D cube | 2 | 1 | 1 |
| [`2022-zhu-thesl-net`](2022-zhu-thesl-net.yaml) | method | Zhu et al. | 2022 | THESL-Net | 3 | 1 | 2 |
| [`2023-celestino-lsr`](2023-celestino-lsr.yaml) | method | Celestino et al. | 2023 | LSR | 2 | 1 | 1 |
| [`2023-chen-point-cloud-fusion`](2023-chen-point-cloud-fusion.yaml) | method | Chen et al. | 2023 | PointNet and ResNet feature fusion | 0 |  |  |
| [`2023-chou-portrait-head-pose`](2023-chou-portrait-head-pose.yaml) | method | Chou and Stork | 2023 | FSA-Net on portrait paintings | 0 |  |  |
| [`2023-kao-perspnet`](2023-kao-perspnet.yaml) | method | Kao et al. | 2023 | PerspNet | 1 |  | 1 |
| [`2023-liu-tokenhpe`](2023-liu-tokenhpe.yaml) | method | Liu et al. | 2023 | TokenHPE | 4 | 2 | 2 |
| [`2023-malakshan-msgan`](2023-malakshan-msgan.yaml) | method | Malakshan et al. | 2023 | MSGAN | 0 |  |  |
| [`2023-premachandra-depth-gyro-pointnet`](2023-premachandra-depth-gyro-pointnet.yaml) | method | Premachandra and Funahashi | 2023 | Depth-gyro PointNet | 0 |  |  |
| [`2023-roth-intrapose`](2023-roth-intrapose.yaml) | method | Roth and Gavrila | 2023 | intrApose | 0 |  |  |
| [`2023-wang-siamese-pointnet`](2023-wang-siamese-pointnet.yaml) | method | Wang et al. | 2023 | Siamese PointNet | 0 |  |  |
| [`2023-wu-yolomt`](2023-wu-yolomt.yaml) | method | Wu et al. | 2023 | YOLOMT | 0 |  |  |
| [`2023-zhang-tokenhpe`](2023-zhang-tokenhpe.yaml) | method | Zhang et al. | 2023 | TokenHPE | 4 | 2 | 2 |
| [`2023-zhou-directmhp`](2023-zhou-directmhp.yaml) | method | Zhou et al. | 2023 | DirectMHP | 4 | 2 | 2 |
| [`2024-celestino-lec-hpe`](2024-celestino-lec-hpe.yaml) | method | Celestino et al. | 2024 | LEC-HPE | 2 | 1 | 1 |
| [`2024-cobo-opal`](2024-cobo-opal.yaml) | method | Cobo et al. | 2024 | Opal | 4 | 2 | 2 |
| [`2024-hempel-6drepnet360`](2024-hempel-6drepnet360.yaml) | method | Hempel et al. | 2024 | 6DRepNet | 5 | 2 | 3 |
| [`2024-hu-6d-repnet-plus`](2024-hu-6d-repnet-plus.yaml) | method | Hu et al. | 2024 | 6D-RepNet+ | 0 |  |  |
| [`2024-hu-rotation-system-corrections`](2024-hu-rotation-system-corrections.yaml) | method | Hu et al. | 2024 | Rotation system inference and corrections for full-range head pose | 0 |  |  |
| [`2024-li-db-net`](2024-li-db-net.yaml) | method | Li and Liu | 2024 | DB-Net | 2 | 1 | 1 |
| [`2024-rusia-vgg16-transfer-learning`](2024-rusia-vgg16-transfer-learning.yaml) | method | Rusia et al. | 2024 | VGG16 deep transfer learning | 0 |  |  |
| [`2024-so-pfa`](2024-so-pfa.yaml) | method | So and Han | 2024 | PFA-L-H | 2 | 1 | 1 |
| [`2024-tang-head-digital-twin`](2024-tang-head-digital-twin.yaml) | method | Tang et al. | 2024 | 3D Slicer head digital twin | 0 |  |  |
| [`2024-tomenotti-head-pose-anticipation`](2024-tomenotti-head-pose-anticipation.yaml) | method | Tomenotti and Noceti | 2024 | Anticipation through head pose estimation | 0 |  |  |
| [`2024-wei-clerf`](2024-wei-clerf.yaml) | method | Wei et al. | 2024 | CLERF | 2 | 1 | 1 |
| [`2024-welter-opnet`](2024-welter-opnet.yaml) | method | Welter | 2024 | OpNet | 4 | 2 | 2 |
| [`2025-ghafourian-nlml-hpe`](2025-ghafourian-nlml-hpe.yaml) | method | Ghafourian and Sukno | 2025 | NLML-HPE | 2 | 1 | 1 |
| [`2025-li-location-guided-fisheye`](2025-li-location-guided-fisheye.yaml) | method | Li et al. | 2025 | Location-guided head pose estimation network | 0 |  |  |
| [`2025-tourani-unsupervised-landmarks-head-pose`](2025-tourani-unsupervised-landmarks-head-pose.yaml) | method | Tourani et al. | 2025 | Unsupervised landmark-guided 3D head pose estimation with Stable Diffusion | 2 | 1 | 1 |
| [`2025-velayuthan-gads`](2025-velayuthan-gads.yaml) | method | Velayuthan et al. | 2025 | GADS | 0 |  |  |
| [`2026-chun-trgv2`](2026-chun-trgv2.yaml) | method | Chun et al. | 2026 | TRGv2 | 1 |  | 1 |
| [`2026-jamalifard-geodesic-conformal`](2026-jamalifard-geodesic-conformal.yaml) | method | Jamalifard et al. | 2026 | coordinate-free geodesic scoring | 0 |  |  |
| [`2026-khan-bengal-hp-ru`](2026-khan-bengal-hp-ru.yaml) | dataset | Khan et al. | 2026 |  | 0 |  |  |
| [`2026-lindamulage-stag-net`](2026-lindamulage-stag-net.yaml) | method | Lindamulage et al. | 2026 | STAG-Net | 0 |  |  |
| [`2026-tian-hpe-cogvlm`](2026-tian-hpe-cogvlm.yaml) | method | Tian et al. | 2026 | HPE-CogVLM | 0 |  |  |
| [`2026-vasileiou-reva-hpe`](2026-vasileiou-reva-hpe.yaml) | method | Vasileiou et al. | 2026 | ReVA-HPE | 1 |  | 1 |
| [`2026-vasileiou-vggt-hpe`](2026-vasileiou-vggt-hpe.yaml) | method | Vasileiou et al. | 2026 | VGGT-HPE | 0 |  |  |
| [`2026-zhou-semiuhpe`](2026-zhou-semiuhpe.yaml) | method | Zhou et al. | 2026 | SemiUHPE | 3 | 3 |  |

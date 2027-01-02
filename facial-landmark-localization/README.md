# Facial landmark localization

Papers on facial landmark localization (face alignment), where a model returns the positions of a fixed set of points of a face (eye corners, nose tip, mouth, contour), and the results they report: 122 works (114 method papers, 3 comparative studies, 1 dataset paper, 4 reviews) and 715 values (396 on 300W, 141 on WFLW, 107 on COFW, 71 on AFLW). 71 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Four datasets and three metrics are recorded. The first words of `protocol_stated` say which part of the dataset a value is on, the next ones how the error is normalized.

1. `300W` (68 points): `Full set.`, `Common subset.` and `Challenging subset.` of the split of 3,148 training and 689 test images, with `nme` only, and `Test set.`, the 600 images of the 300W challenge.
2. `WFLW` (98 points): `Full test set.`.
3. `COFW` (29 points): `Test set.`.
4. `AFLW` (19 points): `Full.` and `Frontal.`.

The metrics are `nme`, the mean point error divided by a reference length, `failure_rate`, the share of test images with an error above a threshold, and `ced_auc`, the area under the cumulative error curve up to a threshold; all three are in percent. The reference length is `Inter-ocular normalization.` (outer eye corners), `Inter-pupil normalization.`, `Box normalization.`, `Diagonal normalization.` or `Normalization not stated.`. For `failure_rate` and `ced_auc`, `Threshold N%.` or `Threshold not stated.` follows. Two values are comparable only when the part, the normalization and the threshold agree.

Not recorded: the subsets of WFLW (pose, expression, illumination, make-up, occlusion, blur), COFW-68, 300VW, AFLW2000-3D and other datasets, cross-dataset tests, settings with a part of the training labels, and curves without a number. A method paper has the values of its final models only; when it has several (backbones, sizes), each result names its model in `method`.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-24) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | 300W | WFLW | COFW | AFLW |
|---|---|---|---|---|---|---|---|---|---|
| [`2013-sun-deep-cnn-cascade`](2013-sun-deep-cnn-cascade.yaml) | method | Sun et al. | 2013 | Deep convolutional network cascade | 0 |  |  |  |  |
| [`2013-xiong-sdm`](2013-xiong-sdm.yaml) | method | Xiong and Torre | 2013 | SDM | 0 |  |  |  |  |
| [`2014-asthana-ipar-clr`](2014-asthana-ipar-clr.yaml) | method | Asthana et al. | 2014 | iPar-CLR | 0 |  |  |  |  |
| [`2014-kazemi-ert`](2014-kazemi-ert.yaml) | method | Kazemi and Sullivan | 2014 | ERT | 0 |  |  |  |  |
| [`2014-ren-lbf`](2014-ren-lbf.yaml) | method | Ren et al. | 2014 | LBF | 6 | 6 |  |  |  |
| [`2014-tzimiropoulos-gn-dpm`](2014-tzimiropoulos-gn-dpm.yaml) | method | Tzimiropoulos and Pantic | 2014 | GN-DPM | 0 |  |  |  |  |
| [`2014-zhu-tcr`](2014-zhu-tcr.yaml) | method | Zhu et al. | 2014 | Transductive Cascaded Regression | 0 |  |  |  |  |
| [`2015-huang-megvii-face`](2015-huang-megvii-face.yaml) | method | Huang et al. | 2015 | Megvii-Face++ | 3 | 3 |  |  |  |
| [`2015-jourabloo-pifa`](2015-jourabloo-pifa.yaml) | method | Jourabloo and Liu | 2015 | PIFA | 0 |  |  |  |  |
| [`2015-lee-cgprt`](2015-lee-cgprt.yaml) | method | Lee et al. | 2015 | cGPRT | 2 | 2 |  |  |  |
| [`2015-tzimiropoulos-po-cr`](2015-tzimiropoulos-po-cr.yaml) | method | Tzimiropoulos | 2015 | PO-CR | 0 |  |  |  |  |
| [`2015-wu-robust-cascade-regression`](2015-wu-robust-cascade-regression.yaml) | method | Wu and Ji | 2015 | Robust cascade regression | 1 |  |  | 1 |  |
| [`2015-yang-empirical-study`](2015-yang-empirical-study.yaml) | comparative | Yang et al. | 2015 |  | 0 |  |  |  |  |
| [`2015-yang-pose-rcpr`](2015-yang-pose-rcpr.yaml) | method | Yang et al. | 2015 | Pose-RCPR | 0 |  |  |  |  |
| [`2015-zhu-cfss`](2015-zhu-cfss.yaml) | method | Zhu et al. | 2015 | CFSS | 6 | 6 |  |  |  |
| [`2016-jourabloo-cnn-dense-3d-model-fitting`](2016-jourabloo-cnn-dense-3d-model-fitting.yaml) | method | Jourabloo and Liu | 2016 | CNN-based dense 3D model fitting | 0 |  |  |  |  |
| [`2016-kowalski-krfws`](2016-kowalski-krfws.yaml) | method | Kowalski and Naruniec | 2016 | CAPR + KRFWS LBF | 6 | 6 |  |  |  |
| [`2016-peng-recurrent-encoder-decoder`](2016-peng-recurrent-encoder-decoder.yaml) | method | Peng et al. | 2016 | Recurrent encoder-decoder network | 0 |  |  |  |  |
| [`2016-shao-cft`](2016-shao-cft.yaml) | method | Shao et al. | 2016 | CFT | 4 | 3 |  | 1 |  |
| [`2016-trigeorgis-mdm`](2016-trigeorgis-mdm.yaml) | method | Trigeorgis et al. | 2016 | Mnemonic Descent Method (MDM) | 2 | 2 |  |  |  |
| [`2016-zhang-drda`](2016-zhang-drda.yaml) | method | Zhang et al. | 2016 | Deep Regression networks coupled with De-corrupt AutoEncoders (DRDA) | 0 |  |  |  |  |
| [`2016-zhang-tcdcn`](2016-zhang-tcdcn.yaml) | method | Zhang et al. | 2016 | TCDCN | 3 | 3 |  |  |  |
| [`2016-zhu-3ddfa`](2016-zhu-3ddfa.yaml) | method | Zhu et al. | 2016 | 3DDFA | 6 | 6 |  |  |  |
| [`2016-zhu-ccl`](2016-zhu-ccl.yaml) | method | Zhu et al. | 2016 | Cascaded Compositional Learning (CCL) | 2 |  |  |  | 2 |
| [`2017-bulat-binarized-localizers`](2017-bulat-binarized-localizers.yaml) | method | Bulat and Tzimiropoulos | 2017 | binarized hierarchical, parallel and multi-scale residual block | 0 |  |  |  |  |
| [`2017-bulat-ls3d-w`](2017-bulat-ls3d-w.yaml) | dataset | Bulat and Tzimiropoulos | 2017 |  | 4 | 4 |  |  |  |
| [`2017-chang-faceposenet`](2017-chang-faceposenet.yaml) | method | Chang et al. | 2017 | FacePoseNet | 0 |  |  |  |  |
| [`2017-deng-sdn`](2017-deng-sdn.yaml) | method | Deng et al. | 2017 | SDN | 4 | 3 |  | 1 |  |
| [`2017-feng-face-detector-aggregation`](2017-feng-face-detector-aggregation.yaml) | method | Feng et al. | 2017 | Coarse-to-fine framework with bounding box aggregation and pose estimation | 0 |  |  |  |  |
| [`2017-jin-wild-survey`](2017-jin-wild-survey.yaml) | review | Jin and Tan | 2017 |  | 0 |  |  |  |  |
| [`2017-jourabloo-visualization-layer`](2017-jourabloo-visualization-layer.yaml) | method | Jourabloo et al. | 2017 | CNN with visualization layers | 3 | 3 |  |  |  |
| [`2017-kowalski-dan`](2017-kowalski-dan.yaml) | method | Kowalski et al. | 2017 | DAN | 24 | 24 |  |  |  |
| [`2017-liu-defa`](2017-liu-defa.yaml) | method | Liu et al. | 2017 | DeFA | 3 | 3 |  |  |  |
| [`2017-lv-two-stage-reinitialization`](2017-lv-two-stage-reinitialization.yaml) | method | Lv et al. | 2017 | two-stage re-initialization deep regression | 4 | 3 |  |  | 1 |
| [`2017-steger-landmark-failure-detection`](2017-steger-landmark-failure-detection.yaml) | method | Steger and Timofte | 2017 | Failure detection for facial landmark detectors | 0 |  |  |  |  |
| [`2017-zadeh-ce-clm`](2017-zadeh-ce-clm.yaml) | method | Zadeh et al. | 2017 | CE-CLM | 0 |  |  |  |  |
| [`2018-bulat-super-fan`](2018-bulat-super-fan.yaml) | method | Bulat and Tzimiropoulos | 2018 | Super-FAN | 0 |  |  |  |  |
| [`2018-dong-san`](2018-dong-san.yaml) | method | Dong et al. | 2018 | SAN | 9 | 6 |  |  | 3 |
| [`2018-dong-sbr`](2018-dong-sbr.yaml) | method | Dong et al. | 2018 | SBR | 6 | 6 |  |  |  |
| [`2018-feng-wing-loss`](2018-feng-wing-loss.yaml) | method | Feng et al. | 2018 | Wing loss | 8 | 6 |  |  | 2 |
| [`2018-kumar-pcd-cnn`](2018-kumar-pcd-cnn.yaml) | method | Kumar and Chellappa | 2018 | PCD-CNN | 7 | 3 |  | 4 |  |
| [`2018-merget-local-global-context`](2018-merget-local-global-context.yaml) | method | Merget et al. | 2018 | Fully-convolutional local-global context network | 0 |  |  |  |  |
| [`2018-miao-dsrn`](2018-miao-dsrn.yaml) | method | Miao et al. | 2018 | DSRN | 4 | 3 |  |  | 1 |
| [`2018-shao-jaa-net`](2018-shao-jaa-net.yaml) | method | Shao et al. | 2018 | JAA-Net | 0 |  |  |  |  |
| [`2018-wang-survey`](2018-wang-survey.yaml) | review | Wang et al. | 2018 |  | 0 |  |  |  |  |
| [`2018-wu-lab`](2018-wu-lab.yaml) | method | Wu et al. | 2018 | LAB | 15 | 8 | 3 | 2 | 2 |
| [`2018-wu-tcnn`](2018-wu-tcnn.yaml) | method | Wu et al. | 2018 | TCNN | 0 |  |  |  |  |
| [`2018-zhang-ect`](2018-zhang-ect.yaml) | method | Zhang et al. | 2018 | ECT | 7 | 5 |  | 2 |  |
| [`2019-asgarian-older-adults-dementia`](2019-asgarian-older-adults-dementia.yaml) | comparative | Asgarian et al. | 2019 |  | 0 |  |  |  |  |
| [`2019-dapogny-decafa`](2019-dapogny-decafa.yaml) | method | Dapogny et al. | 2019 | DeCaFA | 6 | 3 | 3 |  |  |
| [`2019-deng-mhm`](2019-deng-mhm.yaml) | method | Deng et al. | 2019 | Multi-view Hourglass Model | 2 | 2 |  |  |  |
| [`2019-dong-ts3`](2019-dong-ts3.yaml) | method | Dong and Yang | 2019 | TS3 | 6 | 6 |  |  |  |
| [`2019-guo-pfld`](2019-guo-pfld.yaml) | method | Guo et al. | 2019 | PFLD | 20 | 18 |  |  | 2 |
| [`2019-jiang-damdnet`](2019-jiang-damdnet.yaml) | method | Jiang et al. | 2019 | DAMDNet | 0 |  |  |  |  |
| [`2019-liu-106-point-challenge`](2019-liu-106-point-challenge.yaml) | comparative | Liu et al. | 2019 |  | 0 |  |  |  |  |
| [`2019-liu-bb-fcn`](2019-liu-bb-fcn.yaml) | method | Liu et al. | 2019 | BB-FCN | 3 | 3 |  |  |  |
| [`2019-liu-semantic-alignment`](2019-liu-semantic-alignment.yaml) | method | Liu et al. | 2019 | Semantic Alignment | 4 | 3 |  |  | 1 |
| [`2019-paulsen-multi-view-consensus-cnn`](2019-paulsen-multi-view-consensus-cnn.yaml) | method | Paulsen et al. | 2019 | Multi-view Consensus CNN | 0 |  |  |  |  |
| [`2019-qian-style-translation`](2019-qian-style-translation.yaml) | method | Qian et al. | 2019 | Semi-Supervised Style Translation | 18 | 9 | 9 |  |  |
| [`2019-sadiq-adn`](2019-sadiq-adn.yaml) | method | Sadiq et al. | 2019 | ADN | 0 |  |  |  |  |
| [`2019-sun-fab`](2019-sun-fab.yaml) | method | Sun et al. | 2019 | FAB | 0 |  |  |  |  |
| [`2019-tai-fhr`](2019-tai-fhr.yaml) | method | Tai et al. | 2019 | Fractional Heatmap Regression | 3 | 3 |  |  |  |
| [`2019-valle-3dde`](2019-valle-3dde.yaml) | method | Valle et al. | 2019 | 3DDE | 18 | 9 | 6 | 3 |  |
| [`2019-wang-awing`](2019-wang-awing.yaml) | method | Wang et al. | 2019 | AWing | 24 | 11 | 6 | 5 | 2 |
| [`2019-wei-graph-convolution-network`](2019-wei-graph-convolution-network.yaml) | method | Wei et al. | 2019 | Graph convolution network for 3D dense face alignment | 0 |  |  |  |  |
| [`2019-wu-survey`](2019-wu-survey.yaml) | review | Wu and Ji | 2019 |  | 0 |  |  |  |  |
| [`2019-zhu-odn`](2019-zhu-odn.yaml) | method | Zhu et al. | 2019 | ODN | 5 | 3 |  |  | 2 |
| [`2020-browatzki-3fabrec`](2020-browatzki-3fabrec.yaml) | method | Browatzki and Wallraven | 2020 | 3FabRec | 11 | 5 | 3 |  | 3 |
| [`2020-guo-3ddfa-v2`](2020-guo-3ddfa-v2.yaml) | method | Guo et al. | 2020 | 3DDFA-V2 | 0 |  |  |  |  |
| [`2020-hsu-hybrid-disc`](2020-hsu-hybrid-disc.yaml) | method | Hsu et al. | 2020 | hybrid+disc | 0 |  |  |  |  |
| [`2020-huang-ace-net`](2020-huang-ace-net.yaml) | method | Huang and Tamrakar | 2020 | ACE-Net | 0 |  |  |  |  |
| [`2020-iranmanesh-gean`](2020-iranmanesh-gean.yaml) | method | Iranmanesh et al. | 2020 | GEAN | 5 | 3 |  |  | 2 |
| [`2020-kim-augmented-emtcnn`](2020-kim-augmented-emtcnn.yaml) | method | Kim et al. | 2020 | Augmented EMTCNN | 0 |  |  |  |  |
| [`2020-koizumi-dense-face-alignment`](2020-koizumi-dense-face-alignment.yaml) | method | Koizumi and Smith | 2020 | Unsupervised model-based dense face alignment | 0 |  |  |  |  |
| [`2020-kumar-luvli`](2020-kumar-luvli.yaml) | method | Kumar et al. | 2020 | LUVLi | 15 | 8 | 3 |  | 4 |
| [`2020-liu-joint-alignment-reconstruction`](2020-liu-joint-alignment-reconstruction.yaml) | method | Liu et al. | 2020 | Joint face alignment and 3D face reconstruction | 0 |  |  |  |  |
| [`2020-yin-attentive-1d-heatmap`](2020-yin-attentive-1d-heatmap.yaml) | method | Yin et al. | 2020 | Attentive 1D heatmap regression | 8 | 6 |  |  | 2 |
| [`2020-zhao-mobilefan`](2020-zhao-mobilefan.yaml) | method | Zhao et al. | 2020 | MobileFAN | 32 | 12 | 12 | 8 |  |
| [`2021-bulat-subpixel-heatmap-regression`](2021-bulat-subpixel-heatmap-regression.yaml) | method | Bulat et al. | 2021 | Subpixel heatmap regression | 14 | 5 | 3 | 2 | 4 |
| [`2021-fard-asmnet`](2021-fard-asmnet.yaml) | method | Fard et al. | 2021 | ASMNet | 6 | 3 | 3 |  |  |
| [`2021-huang-adnet`](2021-huang-adnet.yaml) | method | Huang et al. | 2021 | ADNet | 15 | 6 | 6 | 3 |  |
| [`2021-jin-pipnet`](2021-jin-pipnet.yaml) | method | Jin et al. | 2021 | PIPNet | 32 | 17 | 5 | 5 | 5 |
| [`2021-lan-hih`](2021-lan-hih.yaml) | method | Lan et al. | 2021 | HIH | 30 | 9 | 9 | 12 |  |
| [`2021-ruan-sadrnet`](2021-ruan-sadrnet.yaml) | method | Ruan et al. | 2021 | SADRNet | 0 |  |  |  |  |
| [`2021-shao-jaa-net`](2021-shao-jaa-net.yaml) | method | Shao et al. | 2021 | JÂA-Net | 0 |  |  |  |  |
| [`2021-wan-mhhn`](2021-wan-mhhn.yaml) | method | Wan et al. | 2021 | MHHN | 6 | 3 | 1 |  | 2 |
| [`2021-xiong-gaussian-vector`](2021-xiong-gaussian-vector.yaml) | method | Xiong et al. | 2021 | Gaussian Vector | 26 | 12 | 6 | 8 |  |
| [`2021-xu-anchorface`](2021-xu-anchorface.yaml) | method | Xu et al. | 2021 | AnchorFace | 11 | 3 | 6 |  | 2 |
| [`2022-fard-kd-loss`](2022-fard-kd-loss.yaml) | method | Fard and Mahoor | 2022 | KD-Loss | 11 | 6 | 3 | 2 |  |
| [`2022-khabarlak-survey`](2022-khabarlak-survey.yaml) | review | Khabarlak and Koriashkina | 2022 |  | 0 |  |  |  |  |
| [`2022-li-dtld`](2022-li-dtld.yaml) | method | Li et al. | 2022 | DTLD | 29 | 13 | 8 | 4 | 4 |
| [`2022-prados-torreblanca-spiga`](2022-prados-torreblanca-spiga.yaml) | method | Prados-Torreblanca et al. | 2022 | SPIGA | 14 | 11 | 3 |  |  |
| [`2022-wan-mmdn`](2022-wan-mmdn.yaml) | method | Wan et al. | 2022 | MMDN | 8 | 3 | 1 | 2 | 2 |
| [`2022-watchareeruetai-lotr`](2022-watchareeruetai-lotr.yaml) | method | Watchareeruetai et al. | 2022 | LOTR | 3 |  | 3 |  |  |
| [`2022-xia-atpn`](2022-xia-atpn.yaml) | method | Xia et al. | 2022 | ATPN | 3 |  | 3 |  |  |
| [`2022-xia-slpt`](2022-xia-slpt.yaml) | method | Xia et al. | 2022 | SLPT | 20 | 6 | 6 | 8 |  |
| [`2022-zhu-glomface`](2022-zhu-glomface.yaml) | method | Zhu et al. | 2022 | GlomFace | 11 | 6 | 2 | 3 |  |
| [`2023-grooby-neonatal-yolov7face`](2023-grooby-neonatal-yolov7face.yaml) | method | Grooby et al. | 2023 | YOLOv7Face re-trained on neonatal data | 0 |  |  |  |  |
| [`2023-huang-freeenricher`](2023-huang-freeenricher.yaml) | method | Huang et al. | 2023 | FreeEnricher | 1 |  | 1 |  |  |
| [`2023-kato-lite-hrnet-plus`](2023-kato-lite-hrnet-plus.yaml) | method | Kato et al. | 2023 | Lite-HRNet Plus | 10 | 8 | 2 |  |  |
| [`2023-li-dsfnet`](2023-li-dsfnet.yaml) | method | Li et al. | 2023 | DSFNet | 0 |  |  |  |  |
| [`2023-sindel-artfacepoints`](2023-sindel-artfacepoints.yaml) | method | Sindel et al. | 2023 | ArtFacePoints | 0 |  |  |  |  |
| [`2023-wan-rht`](2023-wan-rht.yaml) | method | Wan et al. | 2023 | RHT | 28 | 12 | 2 | 6 | 8 |
| [`2023-wan-scpan`](2023-wan-scpan.yaml) | method | Wan et al. | 2023 | SCPAN | 23 | 13 | 2 |  | 8 |
| [`2023-wu-yolomt`](2023-wu-yolomt.yaml) | method | Wu et al. | 2023 | YOLOMT | 0 |  |  |  |  |
| [`2023-zeng-3d-aware-multi-view`](2023-zeng-3d-aware-multi-view.yaml) | method | Zeng et al. | 2023 | 3D-aware multi-view consistency training | 0 |  |  |  |  |
| [`2023-zhou-star`](2023-zhou-star.yaml) | method | Zhou et al. | 2023 | STAR loss | 13 | 6 | 3 | 4 |  |
| [`2024-chandran-infinite-3d-landmarks`](2024-chandran-infinite-3d-landmarks.yaml) | method | Chandran et al. | 2024 | Infinite 3D Landmarks | 0 |  |  |  |  |
| [`2024-kar-fifa`](2024-kar-fifa.yaml) | method | Kar et al. | 2024 | FiFA | 11 | 3 | 2 | 2 | 4 |
| [`2024-li-diffusion-synthetic`](2024-li-diffusion-synthetic.yaml) | method | Li et al. | 2024 | two-stage diffusion synthetic data | 0 |  |  |  |  |
| [`2024-liang-conditional-face-warping`](2024-liang-conditional-face-warping.yaml) | method | Liang et al. | 2024 | conditional face warping | 6 | 6 |  |  |  |
| [`2024-so-pfa`](2024-so-pfa.yaml) | method | So and Han | 2024 | Pose-fused face alignment (PFA) | 0 |  |  |  |  |
| [`2024-wan-dsat`](2024-wan-dsat.yaml) | method | Wan et al. | 2024 | DSAT | 12 | 6 | 1 | 3 | 2 |
| [`2025-chiang-orformer`](2025-chiang-orformer.yaml) | method | Chiang et al. | 2025 | ORFormer | 7 | 3 | 3 | 1 |  |
| [`2025-dang-d-vit`](2025-dang-d-vit.yaml) | method | Dang et al. | 2025 | D-ViT | 7 | 3 | 3 | 1 |  |
| [`2025-flotho-t-fake`](2025-flotho-t-fake.yaml) | method | Flotho et al. | 2025 | T-FAKE | 0 |  |  |  |  |
| [`2025-kang-cmfa-ssmer`](2025-kang-cmfa-ssmer.yaml) | method | Kang et al. | 2025 | Cross-modal fusion attention (CMFA) with self-supervised multi-event representation learning (SSMER) | 0 |  |  |  |  |
| [`2025-xiang-popos`](2025-xiang-popos.yaml) | method | Xiang et al. | 2025 | POPoS | 4 |  | 2 | 2 |  |
| [`2025-yang-heatmap-without-soft-argmax`](2025-yang-heatmap-without-soft-argmax.yaml) | method | Yang and Yeh | 2025 | Structured prediction heatmap regression with image-aware label smoothing | 14 | 6 | 3 | 5 |  |
| [`2026-hu-proto-former`](2026-hu-proto-former.yaml) | method | Hu et al. | 2026 | Proto-Former | 7 | 3 | 1 | 2 | 1 |
| [`2026-kumar-rcformer`](2026-kumar-rcformer.yaml) | method | Kumar et al. | 2026 | RCFormer | 7 | 3 | 3 | 1 |  |
| [`2026-ying-vlmark`](2026-ying-vlmark.yaml) | method | Ying et al. | 2026 | VLMark | 7 | 3 |  | 4 |  |

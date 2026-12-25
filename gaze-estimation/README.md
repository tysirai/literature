# Gaze estimation

Papers on gaze estimation from images of the eyes or the face taken with an ordinary camera (appearance-based gaze estimation), and the results they report: 169 works (149 method papers, 5 comparative studies, 8 dataset papers, 6 reviews, 1 thesis) and 380 values (29 on MPIIGaze, 157 on MPIIFaceGaze, 149 on Gaze360, 45 on ETH-XGaze). 78 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Four test sets are recorded, all with `angular_error`: the mean angle between the predicted and the reference gaze direction, in degrees, as the paper prints it.

1. `MPIIGaze`: the eye images of MPIIGaze; the usual protocol is leave-one-person-out over 15 participants with 3,000 eye images each.
2. `MPIIFaceGaze`: the full-face images of the same recordings (45,000 images, 15 participants), also when the paper calls them MPIIGaze; the usual protocol is leave-one-person-out.
3. `Gaze360`: the test set of Gaze360. Papers report on all of it, on the front 180 degrees, on the front-facing part or on the images with a detected face; `protocol_stated` names the part or says that it is not stated.
4. `ETH-XGaze`: the test set of ETH-XGaze (15 participants, scored by the benchmark server), or, as the target of a cross-dataset test, the part that `protocol_stated` names.

The first words of `protocol_stated` give the training set: `Trained on <training set>.` or `Training set not stated.`. Many values are cross-dataset (for example trained on ETH-XGaze or Gaze360 and tested on MPIIFaceGaze) and are not comparable with the within-dataset values.

Not recorded: values after calibration or fine-tuning on samples of the test person, values after adaptation with images of the test domain, labelled or not (for a method with such a step, the row without it is recorded when the paper prints it), person-specific models, values with a part of the training labels, values on a split of the ETH-XGaze training participants made by the authors, values on a part of the participants or on images selected by a detector, values on images or annotations changed by the authors, the point-of-gaze error in centimetres or millimetres, the accuracy of gaze zones, errors printed only in a figure, EYEDIAP, RT-GENE, GazeCapture, Columbia Gaze, UT Multiview and other datasets, the rows where a method is added to another published method, and ablation rows. A method paper has the values of its final models only; when it has several, each result names its model in `method`. Eye tracking with infrared light and glints or with head-mounted cameras, gaze following (the point in the scene a person looks at) and saliency prediction are other tasks.

Open points.

1. The parts of the Gaze360 test set are not separated in the dataset name; a comparison across papers has to read `protocol_stated`.
2. The eye and the face version of MPIIGaze are told apart by the input the paper describes, since many papers write MPIIGaze for both.
3. Many papers do not say whether their ETH-XGaze value comes from the benchmark server; `protocol_stated` then says that the test split is not stated.
4. The two papers of Zhao et al. (2026) print 1.44 on ETH-XGaze and 2.49 on MPIIFaceGaze, far below the other works; the values of the one that states the benchmark protocol are recorded as printed.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-25) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | MPIIGaze | MPIIFaceGaze | Gaze360 | ETH-XGaze |
|---|---|---|---|---|---|---|---|---|---|
| [`2013-chennamma-survey`](2013-chennamma-survey.yaml) | review | Chennamma and Yuan | 2013 |  | 0 |  |  |  |  |
| [`2014-mora-eyediap`](2014-mora-eyediap.yaml) | dataset | Mora et al. | 2014 |  | 0 |  |  |  |  |
| [`2015-mukherjee-deep-head-pose`](2015-mukherjee-deep-head-pose.yaml) | method | Mukherjee and Robertson | 2015 | Deep Head Pose | 0 |  |  |  |  |
| [`2015-wood-syntheseyes`](2015-wood-syntheseyes.yaml) | method | Wood et al. | 2015 | SynthesEyes | 1 | 1 |  |  |  |
| [`2015-zhang-mpiigaze`](2015-zhang-mpiigaze.yaml) | dataset | Zhang et al. | 2015 |  | 2 | 2 |  |  |  |
| [`2016-george-iris-centre-localization`](2016-george-iris-centre-localization.yaml) | method | George and Routray | 2016 | two-stage iris centre localization | 0 |  |  |  |  |
| [`2016-krafka-gazecapture`](2016-krafka-gazecapture.yaml) | dataset | Krafka et al. | 2016 |  | 0 |  |  |  |  |
| [`2017-huang-tabletgaze`](2017-huang-tabletgaze.yaml) | dataset | Huang et al. | 2017 |  | 0 |  |  |  |  |
| [`2017-kar-review-consumer-platforms`](2017-kar-review-consumer-platforms.yaml) | review | Kar and Corcoran | 2017 |  | 0 |  |  |  |  |
| [`2017-zhang-mpiifacegaze`](2017-zhang-mpiifacegaze.yaml) | method | Zhang et al. | 2017 | Spatial weights CNN | 1 |  | 1 |  |  |
| [`2018-palmero-recurrent-cnn`](2018-palmero-recurrent-cnn.yaml) | method | Palmero et al. | 2018 | Recurrent CNN | 0 |  |  |  |  |
| [`2018-park-deep-pictorial-gaze`](2018-park-deep-pictorial-gaze.yaml) | method | Park et al. | 2018 | Deep Pictorial Gaze Estimation | 1 | 1 |  |  |  |
| [`2018-park-eye-region-landmarks`](2018-park-eye-region-landmarks.yaml) | method | Park et al. | 2018 | Eye region landmark localization | 2 | 2 |  |  |  |
| [`2018-ranjan-branched-gaze-network`](2018-ranjan-branched-gaze-network.yaml) | method | Ranjan et al. | 2018 | Branched gaze network | 3 | 3 |  |  |  |
| [`2019-chen-dilated-net`](2019-chen-dilated-net.yaml) | method | Chen and Shi | 2019 | Dilated-Net | 3 | 2 | 1 |  |  |
| [`2019-guo-tat`](2019-guo-tat.yaml) | method | Guo et al. | 2019 | Tolerant and Talented (TAT) training scheme | 0 |  |  |  |  |
| [`2019-jigang-gazeestimator`](2019-jigang-gazeestimator.yaml) | method | Jigang et al. | 2019 | GazeEstimator | 0 |  |  |  |  |
| [`2019-kellnhofer-gaze360`](2019-kellnhofer-gaze360.yaml) | dataset | Kellnhofer et al. | 2019 |  | 24 |  | 3 | 21 |  |
| [`2019-lemley-dual-eye-channel-cnn`](2019-lemley-dual-eye-channel-cnn.yaml) | method | Lemley et al. | 2019 | hardware optimized dual eye channel CNN | 0 |  |  |  |  |
| [`2019-linden-spaze`](2019-linden-spaze.yaml) | method | Linden et al. | 2019 | SPAZE | 0 |  |  |  |  |
| [`2019-park-faze`](2019-park-faze.yaml) | method | Park et al. | 2019 | FAZE | 0 |  |  |  |  |
| [`2019-xiong-menets`](2019-xiong-menets.yaml) | method | Xiong et al. | 2019 | MeNet | 2 | 2 |  |  |  |
| [`2019-zhang-mpiigaze`](2019-zhang-mpiigaze.yaml) | dataset | Zhang et al. | 2019 |  | 6 | 6 |  |  |  |
| [`2020-ali-multi-stream-cnn`](2020-ali-multi-stream-cnn.yaml) | method | Ali and Kim | 2020 | Multi-stream CNN with dual spatial weights | 0 |  |  |  |  |
| [`2020-chen-gaze-decomposition`](2020-chen-gaze-decomposition.yaml) | method | Chen and Shi | 2020 | gaze decomposition | 1 |  | 1 |  |  |
| [`2020-cheng-ca-net`](2020-cheng-ca-net.yaml) | method | Cheng et al. | 2020 | CA-Net | 1 |  | 1 |  |  |
| [`2020-dias-keypoint-gaze`](2020-dias-keypoint-gaze.yaml) | method | Dias et al. | 2020 | gaze regression network with Confidence Gated Units | 0 |  |  |  |  |
| [`2020-fu-attention-guided-style-transfer`](2020-fu-attention-guided-style-transfer.yaml) | method | Fu et al. | 2020 | Attention-guided style transfer network | 0 |  |  |  |  |
| [`2020-gudi-webcam-gaze-tracking`](2020-gudi-webcam-gaze-tracking.yaml) | method | Gudi et al. | 2020 | VGG16 gaze-vector network with screen calibration | 0 |  |  |  |  |
| [`2020-mahanama-gaze-net`](2020-mahanama-gaze-net.yaml) | method | Mahanama et al. | 2020 | Gaze-Net | 0 |  |  |  |  |
| [`2020-wang-hgd`](2020-wang-hgd.yaml) | method | Wang et al. | 2020 | HGD | 0 |  |  |  |  |
| [`2020-yu-unsupervised-gaze-representation`](2020-yu-unsupervised-gaze-representation.yaml) | method | Yu and Odobez | 2020 | U-LinFT | 0 |  |  |  |  |
| [`2020-zhang-eth-xgaze`](2020-zhang-eth-xgaze.yaml) | dataset | Zhang et al. | 2020 |  | 17 |  | 6 | 5 | 6 |
| [`2021-ansari-web-camera-cnn`](2021-ansari-web-camera-cnn.yaml) | method | Ansari et al. | 2021 | CNN on web camera images (ARCH-LE, ARCH-RE, ARCH-F, ARCH-LRE) | 0 |  |  |  |  |
| [`2021-ashesh-multi-zoom-scales`](2021-ashesh-multi-zoom-scales.yaml) | method | Ashesh et al. | 2021 | MSA | 6 |  |  | 4 | 2 |
| [`2021-bao-aff-net`](2021-bao-aff-net.yaml) | method | Bao et al. | 2021 | AFF-Net | 1 |  | 1 |  |  |
| [`2021-cai-ensemble-four-architectures`](2021-cai-ensemble-four-architectures.yaml) | method | Cai et al. | 2021 | ensemble of four architectures | 1 |  |  |  | 1 |
| [`2021-guo-dagen`](2021-guo-dagen.yaml) | method | Guo et al. | 2021 | DAGEN | 0 |  |  |  |  |
| [`2021-huang-lnsmm`](2021-huang-lnsmm.yaml) | method | Huang et al. | 2021 | LNSMM | 0 |  |  |  |  |
| [`2021-kim-self-supervised-gaze`](2021-kim-self-supervised-gaze.yaml) | method | Kim and Lee | 2021 | self-supervised gaze estimation | 0 |  |  |  |  |
| [`2021-kothari-laeo-weakly-supervised`](2021-kothari-laeo-weakly-supervised.yaml) | method | Kothari et al. | 2021 | LAEO weakly-supervised gaze estimation | 12 |  |  | 12 |  |
| [`2021-liu-diff-nn`](2021-liu-diff-nn.yaml) | method | Liu et al. | 2021 | Diff-NN | 0 |  |  |  |  |
| [`2021-liu-pnp-ga`](2021-liu-pnp-ga.yaml) | method | Liu et al. | 2021 | PnP-GA | 0 |  |  |  |  |
| [`2021-mahmud-ssl-multistream`](2021-mahmud-ssl-multistream.yaml) | method | Mahmud et al. | 2021 | SSL + Multistream Network | 0 |  |  |  |  |
| [`2021-shehu-review`](2021-shehu-review.yaml) | review | Shehu et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-sinha-flame`](2021-sinha-flame.yaml) | method | Sinha et al. | 2021 | FLAME | 0 |  |  |  |  |
| [`2022-akinyelu-face-landmark-cnn`](2022-akinyelu-face-landmark-cnn.yaml) | method | Akinyelu and Blignaut | 2022 | CNN with full-face and 39-point facial landmark images | 0 |  |  |  |  |
| [`2022-athavale-single-encoder-ensembles`](2022-athavale-single-encoder-ensembles.yaml) | method | Athavale et al. | 2022 | Lightweight ensembles with single encoders | 0 |  |  |  |  |
| [`2022-bao-individual-difference-aware`](2022-bao-individual-difference-aware.yaml) | method | Bao et al. | 2022 | Individual-difference-aware model | 0 |  |  |  |  |
| [`2022-bao-ruda`](2022-bao-ruda.yaml) | method | Bao et al. | 2022 | RUDA | 4 |  | 4 |  |  |
| [`2022-cheng-gazetr`](2022-cheng-gazetr.yaml) | method | Cheng and Lu | 2022 | GazeTR | 5 |  | 3 | 2 |  |
| [`2022-cheng-puregaze`](2022-cheng-puregaze.yaml) | method | Cheng et al. | 2022 | PureGaze | 2 |  | 2 |  |  |
| [`2022-du-freegaze`](2022-du-freegaze.yaml) | method | Du and Lan | 2022 | FreeGaze | 0 |  |  |  |  |
| [`2022-elfares-adaptive-federated-learning`](2022-elfares-adaptive-federated-learning.yaml) | method | Elfares et al. | 2022 | Adaptive federated learning | 1 | 1 |  |  |  |
| [`2022-farkhondeh-swat`](2022-farkhondeh-swat.yaml) | method | Farkhondeh et al. | 2022 | SwAT | 18 |  | 8 | 5 | 5 |
| [`2022-ghosh-mtgls`](2022-ghosh-mtgls.yaml) | method | Ghosh et al. | 2022 | MTGLS | 4 | 2 |  | 2 |  |
| [`2022-huang-drnet`](2022-huang-drnet.yaml) | method | Huang et al. | 2022 | DRNet | 0 |  |  |  |  |
| [`2022-hwang-ccln`](2022-hwang-ccln.yaml) | method | Hwang et al. | 2022 | CCLN | 0 |  |  |  |  |
| [`2022-jindal-gazeclr`](2022-jindal-gazeclr.yaml) | method | Jindal and Manduchi | 2022 | GazeCLR | 0 |  |  |  |  |
| [`2022-kottwani-model-analysis`](2022-kottwani-model-analysis.yaml) | comparative | Kottwani and Kumar | 2022 |  | 0 |  |  |  |  |
| [`2022-liu-jitter-does-matter`](2022-liu-jitter-does-matter.yaml) | method | Liu et al. | 2022 | gaze adaptation framework | 0 |  |  |  |  |
| [`2022-ma-camera-position`](2022-ma-camera-position.yaml) | method | Ma et al. | 2022 | camera position setup with FAZE gaze estimation on edge devices | 0 |  |  |  |  |
| [`2022-nonaka-gaze-from-afar`](2022-nonaka-gaze-from-afar.yaml) | method | Nonaka et al. | 2022 | Bayesian gaze estimation from eye-head-body coordination | 0 |  |  |  |  |
| [`2022-oh-hrnet-cbam`](2022-oh-hrnet-cbam.yaml) | method | Oh et al. | 2022 | HRNet with CBAM feature-based gaze estimation | 1 | 1 |  |  |  |
| [`2022-rangesh-gpcyclegan`](2022-rangesh-gpcyclegan.yaml) | method | Rangesh et al. | 2022 | GPCycleGAN | 0 |  |  |  |  |
| [`2022-shah-yolov4-inceptionresnet`](2022-shah-yolov4-inceptionresnet.yaml) | method | Shah et al. | 2022 | YOLO-V4 face detector with InceptionResNet-v2 gaze models | 0 |  |  |  |  |
| [`2022-vankayalapati-zernike-hpge`](2022-vankayalapati-zernike-hpge.yaml) | method | Vankayalapati et al. | 2022 | Zernike moment-based head pose and gaze estimation | 0 |  |  |  |  |
| [`2022-wang-crga`](2022-wang-crga.yaml) | method | Wang et al. | 2022 | CRGA | 4 |  | 2 | 1 | 1 |
| [`2022-wang-non-linear-gaze-point-refinement`](2022-wang-non-linear-gaze-point-refinement.yaml) | method | Wang et al. | 2022 | Non-linear gaze point refinement | 0 |  |  |  |  |
| [`2022-zhang-gazeonce`](2022-zhang-gazeonce.yaml) | method | Zhang et al. | 2022 | GazeOnce | 0 |  |  |  |  |
| [`2023-abdelrahman-l2cs-net`](2023-abdelrahman-l2cs-net.yaml) | method | Abdelrahman et al. | 2023 | L2CS-Net | 6 |  | 2 | 4 |  |
| [`2023-ansari-person-specific-cnn`](2023-ansari-person-specific-cnn.yaml) | method | Ansari et al. | 2023 | person-specific CNN | 0 |  |  |  |  |
| [`2023-balim-efe`](2023-balim-efe.yaml) | method | Balim et al. | 2023 | EFE | 1 |  | 1 |  |  |
| [`2023-bao-pcfgaze`](2023-bao-pcfgaze.yaml) | method | Bao and Lu | 2023 | PCFGaze | 6 |  | 6 |  |  |
| [`2023-bonazzi-tinytracker`](2023-bonazzi-tinytracker.yaml) | method | Bonazzi et al. | 2023 | TinyTracker | 0 |  |  |  |  |
| [`2023-cai-unrega`](2023-cai-unrega.yaml) | method | Cai et al. | 2023 | UnReGA | 2 |  | 2 |  |  |
| [`2023-chen-geddnet`](2023-chen-geddnet.yaml) | method | Chen and Shi | 2023 | GEDDNet | 2 |  | 2 |  |  |
| [`2023-cheng-dvgaze`](2023-cheng-dvgaze.yaml) | method | Cheng and Lu | 2023 | DV-Gaze | 0 |  |  |  |  |
| [`2023-ghosh-labelling-the-gaps`](2023-ghosh-labelling-the-gaps.yaml) | method | Ghosh et al. | 2023 | Labelling the Gaps | 0 |  |  |  |  |
| [`2023-guo-litegaze`](2023-guo-litegaze.yaml) | method | Guo et al. | 2023 | LiteGaze | 8 |  |  |  | 8 |
| [`2023-herashchenko-metahuman-eye-cnn`](2023-herashchenko-metahuman-eye-cnn.yaml) | method | Herashchenko and Farkaš | 2023 | eye-crop CNN with MetaHuman synthetic data | 0 |  |  |  |  |
| [`2023-leblond-menard-semi-synthetic-augmentation`](2023-leblond-menard-semi-synthetic-augmentation.yaml) | method | Leblond-Menard et al. | 2023 | semi-synthetic dataset augmentation | 0 |  |  |  |  |
| [`2023-lee-latentgaze`](2023-lee-latentgaze.yaml) | method | Lee et al. | 2023 | LatentGaze | 0 |  |  |  |  |
| [`2023-li-res-swin-ge`](2023-li-res-swin-ge.yaml) | method | Li et al. | 2023 | Res-Swin-GE | 1 |  | 1 |  |  |
| [`2023-li-sttdn`](2023-li-sttdn.yaml) | method | Li et al. | 2023 | STTDN | 1 |  | 1 |  |  |
| [`2023-murthy-parks-gaze`](2023-murthy-parks-gaze.yaml) | dataset | D. et al. | 2023 |  | 10 |  | 5 |  | 5 |
| [`2023-o-shea-swinir-sr`](2023-o-shea-swinir-sr.yaml) | method | O'Shea and Komeili | 2023 | SwinIR super-resolution preprocessing | 2 |  | 2 |  |  |
| [`2023-ren-fe-net`](2023-ren-fe-net.yaml) | method | Ren et al. | 2023 | FE-Net | 1 |  | 1 |  |  |
| [`2023-ruegg-tinytrackers`](2023-ruegg-tinytrackers.yaml) | method | Ruegg et al. | 2023 | TinyTrackerS | 0 |  |  |  |  |
| [`2023-sun-active-gaze-3dmm`](2023-sun-active-gaze-3dmm.yaml) | method | Sun and Pears | 2023 | active-gaze 3DMM | 0 |  |  |  |  |
| [`2023-tian-freegaze`](2023-tian-freegaze.yaml) | method | Tian et al. | 2023 | FreeGaze | 1 |  | 1 |  |  |
| [`2023-wang-architectures-receptive-fields`](2023-wang-architectures-receptive-fields.yaml) | comparative | Wang et al. | 2023 |  | 28 |  | 8 | 8 | 12 |
| [`2023-wang-bot2l-net`](2023-wang-bot2l-net.yaml) | method | Wang et al. | 2023 | BoT2L-Net | 3 |  | 1 | 2 |  |
| [`2023-xu-fr-net`](2023-xu-fr-net.yaml) | method | Xu et al. | 2023 | FR-Net | 1 |  | 1 |  |  |
| [`2023-yan-spmcca-net`](2023-yan-spmcca-net.yaml) | method | Yan et al. | 2023 | SPMCCA-Net | 2 |  |  | 2 |  |
| [`2023-yun-haze-net`](2023-yun-haze-net.yaml) | method | Yun et al. | 2023 | HAZE-Net | 0 |  |  |  |  |
| [`2023-zheng-confidence-aware`](2023-zheng-confidence-aware.yaml) | method | Zheng and Zhang | 2023 | confidence-aware gaze estimation model | 0 |  |  |  |  |
| [`2024-bao-agg`](2024-bao-agg.yaml) | method | Bao and Lu | 2024 | Analytical Gaze Generalization framework (AGG) | 6 |  | 4 | 2 |  |
| [`2024-catruna-crossgaze`](2024-catruna-crossgaze.yaml) | method | Catruna et al. | 2024 | CrossGaze | 4 |  |  | 4 |  |
| [`2024-cheng-fgi-net`](2024-cheng-fgi-net.yaml) | method | Cheng and Wang | 2024 | FGI-Net | 2 |  | 1 | 1 |  |
| [`2024-cheng-gazedptr`](2024-cheng-gazedptr.yaml) | method | Cheng et al. | 2024 | GazeDPTR | 0 |  |  |  |  |
| [`2024-cheng-multitask-gaze`](2024-cheng-multitask-gaze.yaml) | method | Cheng and Wang | 2024 | Multitask-Gaze | 2 |  | 1 | 1 |  |
| [`2024-cheng-review-benchmark`](2024-cheng-review-benchmark.yaml) | comparative | Cheng et al. | 2024 |  | 11 | 4 | 5 | 2 |  |
| [`2024-elfares-privateyes`](2024-elfares-privateyes.yaml) | method | Elfares et al. | 2024 | PrivatEyes | 2 | 1 | 1 |  |  |
| [`2024-hisadome-rotation-constrained-fusion`](2024-hisadome-rotation-constrained-fusion.yaml) | method | Hisadome et al. | 2024 | Rotation-constrained cross-view feature fusion | 0 |  |  |  |  |
| [`2024-jindal-stage`](2024-jindal-stage.yaml) | method | Jindal et al. | 2024 | STAGE | 10 |  |  | 10 |  |
| [`2024-karmi-cogaz-net`](2024-karmi-cogaz-net.yaml) | method | Karmi et al. | 2024 | CoGaz-Net | 0 |  |  |  |  |
| [`2024-kim-saze`](2024-kim-saze.yaml) | method | Kim et al. | 2024 | SAZE | 4 |  | 4 |  |  |
| [`2024-lei-review-mobile`](2024-lei-review-mobile.yaml) | review | Lei et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-liu-personal-calibration-review`](2024-liu-personal-calibration-review.yaml) | review | Liu et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-liu-tpgaze`](2024-liu-tpgaze.yaml) | method | Liu et al. | 2024 | TPGaze | 0 |  |  |  |  |
| [`2024-liu-uvagaze`](2024-liu-uvagaze.yaml) | method | Liu and Lu | 2024 | UVAGaze | 0 |  |  |  |  |
| [`2024-mahmud-msgazenet`](2024-mahmud-msgazenet.yaml) | method | Mahmud et al. | 2024 | MSGazeNet | 1 | 1 |  |  |  |
| [`2024-sharma-review-driver`](2024-sharma-review-driver.yaml) | review | Sharma and Chakraborty | 2024 |  | 0 |  |  |  |  |
| [`2024-sikic-survey-gaze-regression`](2024-sikic-survey-gaze-regression.yaml) | comparative | Šikić et al. | 2024 |  | 30 |  |  | 30 |  |
| [`2024-wang-eif`](2024-wang-eif.yaml) | method | Wang et al. | 2024 | Evidential Inter-intra Fusion (EIF) | 2 |  | 1 | 1 |  |
| [`2024-wang-suge`](2024-wang-suge.yaml) | method | Wang and Huang | 2024 | SUGE | 4 |  | 2 | 2 |  |
| [`2024-wu-elf-ua`](2024-wu-elf-ua.yaml) | method | Wu et al. | 2024 | ELF-UA | 2 |  | 2 |  |  |
| [`2024-xu-gfal`](2024-xu-gfal.yaml) | method | Xu and Lu | 2024 | GFAL | 8 |  | 8 |  |  |
| [`2024-yin-clip-gaze`](2024-yin-clip-gaze.yaml) | method | Yin et al. | 2024 | CLIP-Gaze | 2 |  | 2 |  |  |
| [`2024-zhao-gaze-swin`](2024-zhao-gaze-swin.yaml) | method | Zhao et al. | 2024 | Gaze-Swin | 1 |  |  | 1 |  |
| [`2025-adebayo-slyklatent`](2025-adebayo-slyklatent.yaml) | method | Adebayo et al. | 2025 | SLYKLatent | 4 |  | 1 | 3 |  |
| [`2025-bauer-rgbdtr`](2025-bauer-rgbdtr.yaml) | thesis | Bauer | 2025 |  | 0 |  |  |  |  |
| [`2025-cheng-3d-prior`](2025-cheng-3d-prior.yaml) | method | Cheng et al. | 2025 | 3D prior cross-task few-shot 2D gaze estimation | 0 |  |  |  |  |
| [`2025-cheng-em-net`](2025-cheng-em-net.yaml) | method | CHENG et al. | 2025 | EM-Net | 2 |  | 1 | 1 |  |
| [`2025-hu-fifa`](2025-hu-fifa.yaml) | method | Hu et al. | 2025 | FIFA | 0 |  |  |  |  |
| [`2025-huang-mage`](2025-huang-mage.yaml) | method | Huang et al. | 2025 | MAGE | 1 |  | 1 |  |  |
| [`2025-kawana-ga3ce`](2025-kawana-ga3ce.yaml) | method | Kawana et al. | 2025 | GA3CE | 0 |  |  |  |  |
| [`2025-kim-cauge`](2025-kim-cauge.yaml) | method | Kim et al. | 2025 | CauGE | 2 |  | 2 |  |  |
| [`2025-lei-mac-gaze`](2025-lei-mac-gaze.yaml) | method | Lei et al. | 2025 | MAC-Gaze | 0 |  |  |  |  |
| [`2025-li-msmi-net`](2025-li-msmi-net.yaml) | method | Li et al. | 2025 | MSMI-Net | 2 |  | 1 | 1 |  |
| [`2025-panchalingam-ditgaze`](2025-panchalingam-ditgaze.yaml) | method | Panchalingam et al. | 2025 | DiTGaze | 0 |  |  |  |  |
| [`2025-qu-omnigaze`](2025-qu-omnigaze.yaml) | method | Qu et al. | 2025 | OMNIGAZE | 10 |  | 7 | 3 |  |
| [`2025-ramesh-mediapipe-iris-kalman`](2025-ramesh-mediapipe-iris-kalman.yaml) | method | Ramesh et al. | 2025 | MediaPipe Iris with Kalman Filters | 0 |  |  |  |  |
| [`2025-ververas-3dgazenet`](2025-ververas-3dgazenet.yaml) | method | Ververas et al. | 2025 | 3DGazeNet | 11 |  | 5 | 5 | 1 |
| [`2025-wu-ttgf-gam`](2025-wu-ttgf-gam.yaml) | method | Wu and Shi | 2025 | TTGF+GAM | 1 |  | 1 |  |  |
| [`2025-yang-glsge`](2025-yang-glsge.yaml) | method | Yang et al. | 2025 | GLSGE | 0 |  |  |  |  |
| [`2025-yin-lg-gaze`](2025-yin-lg-gaze.yaml) | method | Yin et al. | 2025 | LG-Gaze | 2 |  | 2 |  |  |
| [`2025-yue-gamified-data-collection`](2025-yue-gamified-data-collection.yaml) | method | Yue et al. | 2025 | gamified data collection | 0 |  |  |  |  |
| [`2025-zeng-gla`](2025-zeng-gla.yaml) | method | Zeng et al. | 2025 | GLA | 7 |  | 7 |  |  |
| [`2025-zhang-dcgaze`](2025-zhang-dcgaze.yaml) | method | Zhang et al. | 2025 | DCGaze | 4 |  | 2 | 2 |  |
| [`2025-zhao-dynamic-calibration`](2025-zhao-dynamic-calibration.yaml) | method | Zhao et al. | 2025 | dynamic calibration strategy | 0 |  |  |  |  |
| [`2025-zhao-gaze-bar`](2025-zhao-gaze-bar.yaml) | method | Zhao et al. | 2025 | Gaze-BAR | 2 |  | 2 |  |  |
| [`2026-agostinelli-landmarkgaze`](2026-agostinelli-landmarkgaze.yaml) | method | Agostinelli et al. | 2026 | Landmark-based gaze estimation | 0 |  |  |  |  |
| [`2026-akgul-gaze-fairness`](2026-akgul-gaze-fairness.yaml) | comparative | Akgül et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-alonso-capstare`](2026-alonso-capstare.yaml) | method | Alonso et al. | 2026 | CapStARE | 3 |  | 1 | 1 | 1 |
| [`2026-cai-gazeonce360`](2026-cai-gazeonce360.yaml) | method | Cai et al. | 2026 | GazeOnce360 | 0 |  |  |  |  |
| [`2026-catalini-gazed`](2026-catalini-gazed.yaml) | method | Catalini et al. | 2026 | GazeD | 0 |  |  |  |  |
| [`2026-chen-dmagaze`](2026-chen-dmagaze.yaml) | method | Chen et al. | 2026 | DMAGaze | 1 |  | 1 |  |  |
| [`2026-hsieh-alfa`](2026-hsieh-alfa.yaml) | method | Hsieh et al. | 2026 | Alfa | 0 |  |  |  |  |
| [`2026-hurtubise-martin-vbmlr`](2026-hurtubise-martin-vbmlr.yaml) | method | Hurtubise-Martin et al. | 2026 | VBMLR | 0 |  |  |  |  |
| [`2026-jamalifard-fiud`](2026-jamalifard-fiud.yaml) | method | Jamalifard et al. | 2026 | Factor-Informed Uncertainty Distillation (FIUD) | 0 |  |  |  |  |
| [`2026-lee-eyetag`](2026-lee-eyetag.yaml) | method | Lee et al. | 2026 | EyeTAG | 3 |  |  | 3 |  |
| [`2026-li-flexgaze`](2026-li-flexgaze.yaml) | method | Li and Soleymani | 2026 | FlexGaze | 0 |  |  |  |  |
| [`2026-li-multi-task-gaze`](2026-li-multi-task-gaze.yaml) | method | Li et al. | 2026 | multi-task AGE framework | 4 |  | 4 |  |  |
| [`2026-ma-lisa`](2026-ma-lisa.yaml) | method | Ma et al. | 2026 | LISA | 0 |  |  |  |  |
| [`2026-peng-seetn`](2026-peng-seetn.yaml) | method | Peng et al. | 2026 | SeeTN | 8 |  | 4 | 2 | 2 |
| [`2026-personnic-st-gaze`](2026-personnic-st-gaze.yaml) | method | Personnic and Bâce | 2026 | ST-Gaze | 0 |  |  |  |  |
| [`2026-prescott-differential-gaze`](2026-prescott-differential-gaze.yaml) | method | Prescott et al. | 2026 | differential gaze estimator | 0 |  |  |  |  |
| [`2026-qin-unigaze`](2026-qin-unigaze.yaml) | method | Qin et al. | 2026 | UniGaze | 16 |  | 12 | 4 |  |
| [`2026-sharma-sgap-gaze`](2026-sharma-sgap-gaze.yaml) | method | Sharma and Chakraborty | 2026 | SGAP-Gaze | 0 |  |  |  |  |
| [`2026-sikic-dheca-supergaze`](2026-sikic-dheca-supergaze.yaml) | method | Šikić et al. | 2026 | DHECA-SuperGaze | 0 |  |  |  |  |
| [`2026-tan-dscl`](2026-tan-dscl.yaml) | method | Tan et al. | 2026 | DSCL | 0 |  |  |  |  |
| [`2026-tan-harl`](2026-tan-harl.yaml) | method | Tan et al. | 2026 | HARL | 3 |  | 2 | 1 |  |
| [`2026-wang-gazeclip`](2026-wang-gazeclip.yaml) | method | Wang et al. | 2026 | GazeCLIP | 2 |  | 2 |  |  |
| [`2026-zhang-emc-gaze`](2026-zhang-emc-gaze.yaml) | method | Zhang | 2026 | EMC-Gaze | 0 |  |  |  |  |
| [`2026-zhao-gazeformer-moe`](2026-zhao-gazeformer-moe.yaml) | method | Zhao et al. | 2026 | GazeFormer-MoE | 0 |  |  |  |  |
| [`2026-zhao-gmgaze`](2026-zhao-gmgaze.yaml) | method | Zhao et al. | 2026 | GMGaze | 3 |  | 1 | 1 | 1 |
| [`2026-zheng-post-hoc-calibration`](2026-zheng-post-hoc-calibration.yaml) | method | Zheng et al. | 2026 | post-hoc uncertainty calibration | 0 |  |  |  |  |

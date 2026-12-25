# Face tracking

Papers on face tracking, where a model follows the faces of a video over time so that each face keeps one identity (multi-face tracking) or follows one given face (single-face tracking), and the results they report: 90 works (83 method papers, 1 comparative study, 3 dataset papers, 3 reviews) and 72 values (19 on Music-Video-Dataset, 7 on Big-Bang-Theory, 2 on ChokePoint, 44 on MobiFace). 6 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Few papers of this task report on a shared benchmark, so most files have no value: they report on the videos of the authors, on general tracking benchmarks or with the speed only, and their notes say which. Four datasets and three metrics are recorded. The first words of `protocol_stated` say which part of the dataset a value is on.

1. `Music-Video-Dataset`, the 8 music videos of Zhang et al.: `All videos.` or `Video <name>.` (T-ara, Pussycat Dolls, Bruno Mars, Hello Bubble, Darling, Apink, Westlife, Girls Aloud). Metrics `mota` and `idf1`, in percent.
2. `Big-Bang-Theory`, episodes of the series: `All episodes.` or `Episode <name>.`. Metrics `mota` and `idf1`.
3. `ChokePoint`: `All sequences.` or `Sequence <name>.`. Metrics `mota` and `idf1`.
4. `MobiFace`, single-face tracking on mobile videos: `Test set.`, `All sequences.` or `Split not stated.`. Metric `success_auc`, the area under the success plot in percent. Most of these values are printed only in the legend of a success plot of the dataset paper.

After these words, `protocol_stated` names the detections, the features and the training data when the paper gives them. These datasets have no training set of their own, so two values are comparable only when the detections agree.

Not recorded: recall, precision, F1, MOTP, identity switches, fragments, the clustering purity of the face tracks, the precision plot, speed, and the datasets Buffy, Hannah, 300VW (landmark tracking), YouTube Faces, the face videos of general tracking benchmarks and the videos of the authors. A method paper has the values of its final models only; when it has several, each result names its model in `method`.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-24) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | Music-Video-Dataset | Big-Bang-Theory | ChokePoint | MobiFace |
|---|---|---|---|---|---|---|---|---|---|
| [`2008-bayhan-ffts`](2008-bayhan-ffts.yaml) | method | Bayhan and Gokmen | 2008 | FFTS (Face Finder and Tracker System) | 0 |  |  |  |  |
| [`2008-silva-attention-aware-face-tracking`](2008-silva-attention-aware-face-tracking.yaml) | method | Silva et al. | 2008 | face tracking and head pose estimation system | 0 |  |  |  |  |
| [`2008-wang-collaborative-tracking`](2008-wang-collaborative-tracking.yaml) | method | Wang and Ji | 2008 | collaborative tracking | 0 |  |  |  |  |
| [`2009-bulbul-color-based-face-tracking`](2009-bulbul-color-based-face-tracking.yaml) | method | Bulbul et al. | 2009 | color-based face tracking algorithm | 0 |  |  |  |  |
| [`2009-corvee-hog-face-tracking`](2009-corvee-hog-face-tracking.yaml) | method | Corvee and Bremond | 2009 | HOG face detection and tracking | 0 |  |  |  |  |
| [`2009-jimenez-stereo-face-pose-tracking`](2009-jimenez-stereo-face-pose-tracking.yaml) | method | Jiménez et al. | 2009 | stereo face tracking and pose estimation with automatic 3D model construction | 0 |  |  |  |  |
| [`2009-ju-nonlinear-manifold`](2009-ju-nonlinear-manifold.yaml) | method | Ju and Kang | 2009 | nonlinear manifold framework | 0 |  |  |  |  |
| [`2010-bulbul-color-based-face-tracking`](2010-bulbul-color-based-face-tracking.yaml) | method | Bulbul et al. | 2010 | color-based face tracking algorithm | 0 |  |  |  |  |
| [`2010-dmitruk-camshift-face-tracking`](2010-dmitruk-camshift-face-tracking.yaml) | method | Dmitruk and Wójcik | 2010 | CAMSHIFT face tracking | 0 |  |  |  |  |
| [`2010-eom-aam-sift`](2010-eom-aam-sift.yaml) | method | Eom and Jang | 2010 | AAM-based face tracking with SIFT features | 0 |  |  |  |  |
| [`2010-jang-aam-sift-genetic-eye-detection`](2010-jang-aam-sift-genetic-eye-detection.yaml) | method | Jang and Lee | 2010 | AAM-based face tracking with SIFT and genetic eye detection | 0 |  |  |  |  |
| [`2010-stasiak-particle-filtered-local-features`](2010-stasiak-particle-filtered-local-features.yaml) | method | Stasiak and Pacut | 2010 | particle-filtered local features | 0 |  |  |  |  |
| [`2011-leonard-nonlinear-fringe-adjusted-jtc`](2011-leonard-nonlinear-fringe-adjusted-jtc.yaml) | method | Leonard et al. | 2011 | Nonlinear fringe-adjusted JTC | 0 |  |  |  |  |
| [`2011-nuevo-r-smat`](2011-nuevo-r-smat.yaml) | method | Nuevo et al. | 2011 | Robust Simultaneous Modeling and Tracking (R-SMAT) | 0 |  |  |  |  |
| [`2012-bae-depth-template-matching`](2012-bae-depth-template-matching.yaml) | method | Bae et al. | 2012 | Face detection and tracking with depth information | 0 |  |  |  |  |
| [`2012-kim-depth-color`](2012-kim-depth-color.yaml) | method | Kim et al. | 2012 | Face detection and tracking method using depth and color information | 0 |  |  |  |  |
| [`2012-sun-skin-color-motion-prediction`](2012-sun-skin-color-motion-prediction.yaml) | method | Sun | 2012 | Face tracking based on skin-color information and motion prediction | 0 |  |  |  |  |
| [`2013-adhitama-scale-invariant-particle-filter`](2013-adhitama-scale-invariant-particle-filter.yaml) | method | Adhitama et al. | 2013 | Particle filter with skin color scaling | 0 |  |  |  |  |
| [`2013-bouachir-coarse-to-fine`](2013-bouachir-coarse-to-fine.yaml) | method | Bouachir and Bilodeau | 2013 | Coarse-to-fine face tracking with color distribution and keypoints | 0 |  |  |  |  |
| [`2013-chen-adaptive-particle-filter`](2013-chen-adaptive-particle-filter.yaml) | method | Chen et al. | 2013 | Adaptive particle filter with SURF | 0 |  |  |  |  |
| [`2013-choi-bilateral-filtering-mean-shift`](2013-choi-bilateral-filtering-mean-shift.yaml) | method | Choi et al. | 2013 | Bilateral Filtering-based Mean-Shift | 0 |  |  |  |  |
| [`2013-ghazali-improved-camshift`](2013-ghazali-improved-camshift.yaml) | method | Ghazali et al. | 2013 | Improved CAMShift | 0 |  |  |  |  |
| [`2013-kim-gpgpu-depth-face-tracking`](2013-kim-gpgpu-depth-face-tracking.yaml) | method | Kim et al. | 2013 | GPU-based face detection and tracking with depth information | 0 |  |  |  |  |
| [`2013-lee-face-features-color`](2013-lee-face-features-color.yaml) | method | Lee | 2013 | Face tracking using face features and color information | 0 |  |  |  |  |
| [`2013-ozerov-hannah`](2013-ozerov-hannah.yaml) | dataset | Ozerov et al. | 2013 |  | 0 |  |  |  |  |
| [`2014-do-face-video-dataset`](2014-do-face-video-dataset.yaml) | dataset | Do et al. | 2014 |  | 0 |  |  |  |  |
| [`2014-kim-depth-template-matching`](2014-kim-depth-template-matching.yaml) | method | Kim et al. | 2014 | Face tracking by template matching with depth information | 0 |  |  |  |  |
| [`2014-na-amcmc-pf`](2014-na-amcmc-pf.yaml) | method | Na et al. | 2014 | AMCMC-PF | 0 |  |  |  |  |
| [`2014-oikawa-color-histogram-ga`](2014-oikawa-color-histogram-ga.yaml) | method | Oikawa et al. | 2014 | Face tracking with color histogram and genetic algorithm in shuffled images | 0 |  |  |  |  |
| [`2015-anggriyono-template-matching-face-tracking`](2015-anggriyono-template-matching-face-tracking.yaml) | method | Anggriyono et al. | 2015 | Template matching face tracking with a camera rotator | 0 |  |  |  |  |
| [`2015-kim-pf-acm`](2015-kim-pf-acm.yaml) | method | Kim and Jeong | 2015 | PF+ACM | 0 |  |  |  |  |
| [`2015-takahashi-driver-posture-face-tracking`](2015-takahashi-driver-posture-face-tracking.yaml) | method | TAKAHASHI et al. | 2015 | Driver posture discrimination using face tracking (Cam-Shift or Mean-Shift) | 0 |  |  |  |  |
| [`2015-yoshidome-optical-zoom-face-tracking-control`](2015-yoshidome-optical-zoom-face-tracking-control.yaml) | method | YOSHIDOME et al. | 2015 | Face tracking control with an optical zoom camera | 0 |  |  |  |  |
| [`2016-aghaei-ebot`](2016-aghaei-ebot.yaml) | method | Aghaei et al. | 2016 | eBoT (extended bag-of-tracklets) | 0 |  |  |  |  |
| [`2016-lee-improved-camshift`](2016-lee-improved-camshift.yaml) | method | Lee and Yoo | 2016 | improved CamShift | 0 |  |  |  |  |
| [`2016-martinez-diaz-vsof-tracker`](2016-martinez-diaz-vsof-tracker.yaml) | method | Martínez-Díaz et al. | 2016 | VSOF-tracker | 0 |  |  |  |  |
| [`2016-zhou-soamst-mblbp`](2016-zhou-soamst-mblbp.yaml) | method | Zhou and Feng | 2016 | SOAMST with combined color space and texture features | 0 |  |  |  |  |
| [`2017-abdullah-ftmsc`](2017-abdullah-ftmsc.yaml) | method | Abdullah | 2017 | FTMSC | 0 |  |  |  |  |
| [`2017-pernici-muftir`](2017-pernici-muftir.yaml) | method | Pernici et al. | 2017 | MuFTiR | 22 | 16 | 6 |  |  |
| [`2017-pernici-reverse-nearest-neighbour-memory`](2017-pernici-reverse-nearest-neighbour-memory.yaml) | method | Pernici and Bimbo | 2017 | unsupervised incremental learning with Reverse Nearest Neighbour matching | 0 |  |  |  |  |
| [`2017-ranftl-optical-flow-face-tracker`](2017-ranftl-optical-flow-face-tracker.yaml) | method | Ranftl et al. | 2017 | Optical Flow Face Tracker | 0 |  |  |  |  |
| [`2017-saeijs-dense-hog-3d-face-tracking`](2017-saeijs-dense-hog-3d-face-tracking.yaml) | method | Saeijs et al. | 2017 | dense-HOG-based 3D face tracking | 0 |  |  |  |  |
| [`2017-tathe-haar-gabor-kalman`](2017-tathe-haar-gabor-kalman.yaml) | method | Tathe et al. | 2017 | Haar detection, Gabor recognition and Kalman filter tracking | 0 |  |  |  |  |
| [`2017-zhang-symtriplet`](2017-zhang-symtriplet.yaml) | method | Zhang et al. | 2017 | SymTriplet-Contx | 2 | 1 | 1 |  |  |
| [`2018-chrysos-deformable-face-tracking-evaluation`](2018-chrysos-deformable-face-tracking-evaluation.yaml) | comparative | Chrysos et al. | 2018 |  | 0 |  |  |  |  |
| [`2018-lin-prior-less-multi-face-tracking`](2018-lin-prior-less-multi-face-tracking.yaml) | method | Lin and Hung | 2018 | prior-less multi-face tracking | 1 | 1 |  |  |  |
| [`2018-s-lbph-face-tracking`](2018-s-lbph-face-tracking.yaml) | method | S and Gowramma | 2018 | Image Training and LBPH based face tracking | 0 |  |  |  |  |
| [`2018-sanchez-lozano-iccr`](2018-sanchez-lozano-iccr.yaml) | method | Sanchez-Lozano et al. | 2018 | iCCR | 0 |  |  |  |  |
| [`2018-zhang-dvt`](2018-zhang-dvt.yaml) | method | Zhang et al. | 2018 | DVT | 0 |  |  |  |  |
| [`2019-alver-aftn`](2019-alver-aftn.yaml) | method | Alver and Halici | 2019 | AFTN | 0 |  |  |  |  |
| [`2019-aspandi-crct`](2019-aspandi-crct.yaml) | method | Aspandi et al. | 2019 | CRCT | 0 |  |  |  |  |
| [`2019-govindaraj-decolor-gabor-viola-jones`](2019-govindaraj-decolor-gabor-viola-jones.yaml) | method | Govindaraj and Logashanmugam | 2019 | face tracking and recognition with DECOLOR, Gabor features and Viola-Jones | 0 |  |  |  |  |
| [`2019-harahap-camshift-face-tracking`](2019-harahap-camshift-face-tracking.yaml) | method | Harahap et al. | 2019 | CamShift algorithm for face tracking | 0 |  |  |  |  |
| [`2019-lin-mobiface`](2019-lin-mobiface.yaml) | dataset | Lin et al. | 2019 |  | 43 |  |  |  | 43 |
| [`2019-oric-viola-jones-face-tracking`](2019-oric-viola-jones-face-tracking.yaml) | method | Đorić et al. | 2019 | Real-time face tracking application using the Viola-Jones algorithm | 0 |  |  |  |  |
| [`2019-su-fftd`](2019-su-fftd.yaml) | method | Su et al. | 2019 | FFTD | 0 |  |  |  |  |
| [`2019-wang-multi-feature-particle-filter`](2019-wang-multi-feature-particle-filter.yaml) | method | Wang et al. | 2019 | particle filter with multi-feature fusion and adaptive template update | 0 |  |  |  |  |
| [`2020-alqahtani-survey`](2020-alqahtani-survey.yaml) | review | Alqahtani et al. | 2020 |  | 0 |  |  |  |  |
| [`2020-barquero-long-term-face-tracking`](2020-barquero-long-term-face-tracking.yaml) | method | Barquero et al. | 2020 | long-term multi-face tracking architecture | 0 |  |  |  |  |
| [`2020-chakravorty-facetrack`](2020-chakravorty-facetrack.yaml) | method | Chakravorty et al. | 2020 | FaceTrack | 0 |  |  |  |  |
| [`2020-hu-pft-wpt-bp`](2020-hu-pft-wpt-bp.yaml) | method | Hu et al. | 2020 | PFT_WPT_BP | 0 |  |  |  |  |
| [`2020-khurshid-aftrm`](2020-khurshid-aftrm.yaml) | method | Khurshid and Scharcanski | 2020 | AFTRM | 0 |  |  |  |  |
| [`2020-lei-multi-feature-particle-filter`](2020-lei-multi-feature-particle-filter.yaml) | method | Lei et al. | 2020 | particle filter tracking algorithm based on adaptive fusion of CS-LBP and skin color features | 0 |  |  |  |  |
| [`2020-ly-semi-online-tracklet-association`](2020-ly-semi-online-tracklet-association.yaml) | method | Ly et al. | 2020 | Semi-online detection-tracking and tracklet-tracklet association framework | 1 |  |  |  | 1 |
| [`2021-aziz-face-tracking-slider`](2021-aziz-face-tracking-slider.yaml) | method | Aziz et al. | 2021 | face tracking camera slider | 0 |  |  |  |  |
| [`2021-barquero-rank-based-verification`](2021-barquero-rank-based-verification.yaml) | method | Barquero et al. | 2021 | Long-term multi-face tracking architecture with rank-based face verification | 0 |  |  |  |  |
| [`2021-haryadi-mtcnn-vggface2-d3s`](2021-haryadi-mtcnn-vggface2-d3s.yaml) | method | Haryadi et al. | 2021 | MTCNN, VGGFace2 and D3S surveillance system | 0 |  |  |  |  |
| [`2021-ren-double-triplet-networks`](2021-ren-double-triplet-networks.yaml) | method | Ren et al. | 2021 | Double Triplet Networks (Siam16) | 0 |  |  |  |  |
| [`2021-setyawan-improved-mean-shift`](2021-setyawan-improved-mean-shift.yaml) | method | Setyawan et al. | 2021 | Improved mean shift algorithm with CBWH | 0 |  |  |  |  |
| [`2021-zhou-fpvls`](2021-zhou-fpvls.yaml) | method | Zhou and Pun | 2021 | FPVLS (Face Pixelation in Video Live Streaming) | 0 |  |  |  |  |
| [`2022-dharma-camshift`](2022-dharma-camshift.yaml) | method | Dharma et al. | 2022 | CamShift | 0 |  |  |  |  |
| [`2022-liu-multi-feature-fusion-particle-filter`](2022-liu-multi-feature-fusion-particle-filter.yaml) | method | Liu et al. | 2022 | multi-feature fusion particle filter with integral histogram | 0 |  |  |  |  |
| [`2022-xia-atpn`](2022-xia-atpn.yaml) | method | Xia et al. | 2022 | ATPN | 0 |  |  |  |  |
| [`2022-yuan-dst`](2022-yuan-dst.yaml) | method | Yuan et al. | 2022 | DST | 0 |  |  |  |  |
| [`2023-abbas-masked-face-tracking-review`](2023-abbas-masked-face-tracking-review.yaml) | review | Abbas et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-gurrala-klt-viola-jones`](2023-gurrala-klt-viola-jones.yaml) | method | Gurrala et al. | 2023 | KLT and Viola-Jones face tracking in dehazed video | 0 |  |  |  |  |
| [`2023-li-improved-adaboost-camshift`](2023-li-improved-adaboost-camshift.yaml) | method | Li and Wang | 2023 | Improved Adaboost-Camshift | 0 |  |  |  |  |
| [`2023-younis-frdvj`](2023-younis-frdvj.yaml) | method | Younis and Ramo | 2023 | FRDVJ | 0 |  |  |  |  |
| [`2024-ozdemir-deepsort-arcface`](2024-ozdemir-deepsort-arcface.yaml) | method | Ozdemir and Hanbay | 2024 | DeepSORT with ArcFace face recognition | 0 |  |  |  |  |
| [`2024-see-enhanced-camshift`](2024-see-enhanced-camshift.yaml) | method | See and Xing | 2024 | Enhanced CAMSHIFT | 0 |  |  |  |  |
| [`2025-alhadramy-yolo-linear-regression`](2025-alhadramy-yolo-linear-regression.yaml) | method | Alhadramy et al. | 2025 | YOLO face detection with linear regression tracking | 0 |  |  |  |  |
| [`2025-doloiu-pan-tilt-yolo-pid`](2025-doloiu-pan-tilt-yolo-pid.yaml) | method | Doloiu et al. | 2025 | Pan-tilt face tracking with YOLOv5 and PID control | 0 |  |  |  |  |
| [`2025-gurav-autonomous-surveillance-face-tracking`](2025-gurav-autonomous-surveillance-face-tracking.yaml) | method | Gurav et al. | 2025 | Autonomous security and surveillance system with deep learning and face tracking | 0 |  |  |  |  |
| [`2025-jochl-faceqsort`](2025-jochl-faceqsort.yaml) | method | Jöchl and Uhl | 2025 | FaceQSORT | 3 | 1 |  | 2 |  |
| [`2025-xu-smart-classroom-face-tracking-survey`](2025-xu-smart-classroom-face-tracking-survey.yaml) | review | Xu | 2025 |  | 0 |  |  |  |  |
| [`2025-zhang-face-tracking-fan`](2025-zhang-face-tracking-fan.yaml) | method | Zhang et al. | 2025 | Face-Tracking Fan | 0 |  |  |  |  |
| [`2026-abushana-fuzzy-genetic-deep-coupled`](2026-abushana-fuzzy-genetic-deep-coupled.yaml) | method | Abushana and Mudhafar | 2026 | Fuzzy genetic deep-coupled framework | 0 |  |  |  |  |
| [`2026-baobaid-edge-gpu-face-tracking`](2026-baobaid-edge-gpu-face-tracking.yaml) | method | Baobaid and Meribout | 2026 | Edge-GPU face detection, tracking and recognition pipeline | 0 |  |  |  |  |
| [`2026-islam-face-tracking-ir-turret`](2026-islam-face-tracking-ir-turret.yaml) | method | Islam et al. | 2026 | Face Tracking IR Turret | 0 |  |  |  |  |
| [`2026-nusantara-aots`](2026-nusantara-aots.yaml) | method | Nusantara et al. | 2026 | AOTS | 0 |  |  |  |  |

# Face recognition

Papers on face recognition, where a model decides whether two face images show the same person (verification) or finds a person in a gallery (identification), and the results they report: 271 works (210 method papers, 23 comparative studies, 15 dataset papers, 23 reviews) and 1980 values (431 on LFW, 274 on CFP-FP, 303 on AgeDB-30, 253 on CALFW, 255 on CPLFW, 177 on IJB-B, 287 on IJB-C). 129 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Seven test sets are recorded.

1. `LFW`, `CFP-FP`, `AgeDB-30`, `CALFW` and `CPLFW` with `accuracy`, the verification accuracy on the pairs of the set, in percent. Many papers write AgeDB for AgeDB-30; `protocol_stated` says so.
2. `IJB-B` and `IJB-C` with `tar@far1e-4`, the true accept rate of 1:1 verification at a false accept rate of 1e-4, in percent.

The first words of `protocol_stated` name the training set, as the paper names it: `Trained on <training set>.`, or `Training set not stated.`. Two values are comparable only when the training sets are.

Not recorded: MegaFace, YTF, IJB-A, RFW, TinyFace and other test sets, masked or changed versions of the seven sets, other false accept rates, identification rates, equal error rates, and values on a subset of the pairs. A method paper has the values of its final models only; when it has several (backbones, training sets), each result names its model in `method` and its training set in `protocol_stated`. Heterogeneous face recognition (near-infrared, thermal, sketch) and kinship verification are other tasks.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-24) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | LFW | CFP-FP | AgeDB-30 | CALFW | CPLFW | IJB-B | IJB-C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [`2010-tan-ltp`](2010-tan-ltp.yaml) | method | Tan and Triggs | 2010 | Local Ternary Patterns (LTP) | 0 |  |  |  |  |  |  |  |
| [`2010-zhang-ldp`](2010-zhang-ldp.yaml) | method | Zhang et al. | 2010 | Local derivative pattern (LDP) | 0 |  |  |  |  |  |  |  |
| [`2014-hu-ddml`](2014-hu-ddml.yaml) | method | Hu et al. | 2014 | Discriminative deep metric learning (DDML) | 2 | 2 |  |  |  |  |  |  |
| [`2014-kan-spae`](2014-kan-spae.yaml) | method | Kan et al. | 2014 | SPAE | 0 |  |  |  |  |  |  |  |
| [`2014-ma-gbicov`](2014-ma-gbicov.yaml) | method | Ma et al. | 2014 | gBiCov | 2 | 2 |  |  |  |  |  |  |
| [`2014-sun-deepid`](2014-sun-deepid.yaml) | method | Sun et al. | 2014 | DeepID | 3 | 3 |  |  |  |  |  |  |
| [`2014-sun-deepid2`](2014-sun-deepid2.yaml) | method | Sun et al. | 2014 | DeepID2 | 1 | 1 |  |  |  |  |  |  |
| [`2014-taigman-deepface`](2014-taigman-deepface.yaml) | method | Taigman et al. | 2014 | DeepFace | 4 | 4 |  |  |  |  |  |  |
| [`2014-yi-casia-webface`](2014-yi-casia-webface.yaml) | dataset | Yi et al. | 2014 |  | 5 | 5 |  |  |  |  |  |  |
| [`2015-ding-mm-dfr`](2015-ding-mm-dfr.yaml) | method | Ding and Tao | 2015 | MM-DFR | 2 | 2 |  |  |  |  |  |  |
| [`2015-hu-cnn-frs`](2015-hu-cnn-frs.yaml) | method | Hu et al. | 2015 | Network fusion + JB | 1 | 1 |  |  |  |  |  |  |
| [`2015-huang-projection-metric-learning`](2015-huang-projection-metric-learning.yaml) | method | Huang et al. | 2015 | Projection Metric Learning (PML) | 0 |  |  |  |  |  |  |  |
| [`2015-liu-idl`](2015-liu-idl.yaml) | method | Liu et al. | 2015 | IDL | 2 | 2 |  |  |  |  |  |  |
| [`2015-lu-gaussianface`](2015-lu-gaussianface.yaml) | method | Lu and Tang | 2015 | GaussianFace | 1 | 1 |  |  |  |  |  |  |
| [`2015-parkhi-deep-face-recognition`](2015-parkhi-deep-face-recognition.yaml) | method | Parkhi et al. | 2015 | Very deep CNN with triplet-loss embedding | 1 | 1 |  |  |  |  |  |  |
| [`2015-schroff-facenet`](2015-schroff-facenet.yaml) | method | Schroff et al. | 2015 | FaceNet | 2 | 2 |  |  |  |  |  |  |
| [`2015-sun-deepid3`](2015-sun-deepid3.yaml) | method | Sun et al. | 2015 | DeepID3 | 1 | 1 |  |  |  |  |  |  |
| [`2015-taigman-semantic-bootstrapping`](2015-taigman-semantic-bootstrapping.yaml) | method | Taigman et al. | 2015 | Semantic bootstrapping | 2 | 2 |  |  |  |  |  |  |
| [`2016-chen-deep-cnn-features`](2016-chen-deep-cnn-features.yaml) | method | Chen et al. | 2016 | DCNN | 2 | 2 |  |  |  |  |  |  |
| [`2016-ding-mdml-dcps`](2016-ding-mdml-dcps.yaml) | method | Ding et al. | 2016 | Multi-Directional Multi-Level Dual-Cross Patterns (MDML-DCPs) | 6 | 6 |  |  |  |  |  |  |
| [`2016-ding-pose-invariant-survey`](2016-ding-pose-invariant-survey.yaml) | review | Ding and Tao | 2016 |  | 0 |  |  |  |  |  |  |  |
| [`2016-guo-ms-celeb-1m`](2016-guo-ms-celeb-1m.yaml) | dataset | Guo et al. | 2016 |  | 0 |  |  |  |  |  |  |  |
| [`2016-kemelmacher-shlizerman-megaface`](2016-kemelmacher-shlizerman-megaface.yaml) | dataset | Kemelmacher-Shlizerman et al. | 2016 |  | 0 |  |  |  |  |  |  |  |
| [`2016-masi-face-specific-augmentation`](2016-masi-face-specific-augmentation.yaml) | method | Masi et al. | 2016 | Face specific data augmentation (pose, shape and expression synthesis) | 1 | 1 |  |  |  |  |  |  |
| [`2016-masi-pose-aware-models`](2016-masi-pose-aware-models.yaml) | method | Masi et al. | 2016 | Pose-Aware Models (PAMs) | 0 |  |  |  |  |  |  |  |
| [`2017-gao-s3rc`](2017-gao-s3rc.yaml) | method | Gao et al. | 2017 | Semi-Supervised Sparse Representation based Classification (S3RC) | 0 |  |  |  |  |  |  |  |
| [`2017-liu-sphereface`](2017-liu-sphereface.yaml) | method | Liu et al. | 2017 | SphereFace | 1 | 1 |  |  |  |  |  |  |
| [`2017-ranjan-l2-softmax`](2017-ranjan-l2-softmax.yaml) | method | Ranjan et al. | 2017 | L2-constrained softmax loss | 3 | 3 |  |  |  |  |  |  |
| [`2017-tran-dr-gan`](2017-tran-dr-gan.yaml) | method | Tran et al. | 2017 | DR-GAN | 1 |  | 1 |  |  |  |  |  |
| [`2017-wang-normface`](2017-wang-normface.yaml) | method | Wang et al. | 2017 | NormFace | 9 | 9 |  |  |  |  |  |  |
| [`2017-yang-neural-aggregation-network`](2017-yang-neural-aggregation-network.yaml) | method | Yang et al. | 2017 | Neural Aggregation Network (NAN) | 0 |  |  |  |  |  |  |  |
| [`2017-yang-nuclear-norm-matrix-regression`](2017-yang-nuclear-norm-matrix-regression.yaml) | method | Yang et al. | 2017 | Nuclear Norm based Matrix Regression (NMR) | 0 |  |  |  |  |  |  |  |
| [`2017-zhang-range-loss`](2017-zhang-range-loss.yaml) | method | Zhang et al. | 2017 | Range loss | 1 | 1 |  |  |  |  |  |  |
| [`2017-zheng-calfw`](2017-zheng-calfw.yaml) | dataset | Zheng et al. | 2017 |  | 14 | 7 |  |  | 7 |  |  |  |
| [`2018-cao-vggface2`](2018-cao-vggface2.yaml) | dataset | Cao et al. | 2018 |  | 10 |  |  |  |  |  | 6 | 4 |
| [`2018-chen-mobilefacenets`](2018-chen-mobilefacenets.yaml) | method | Chen et al. | 2018 | MobileFaceNets | 14 | 8 |  | 6 |  |  |  |  |
| [`2018-deng-uv-gan`](2018-deng-uv-gan.yaml) | method | Deng et al. | 2018 | UV-GAN | 3 | 1 | 2 |  |  |  |  |  |
| [`2018-ding-tbe-cnn`](2018-ding-tbe-cnn.yaml) | method | Ding and Tao | 2018 | TBE-CNN | 1 | 1 |  |  |  |  |  |  |
| [`2018-grm-covariate-study`](2018-grm-covariate-study.yaml) | comparative | Grm et al. | 2018 |  | 0 |  |  |  |  |  |  |  |
| [`2018-wang-am-softmax`](2018-wang-am-softmax.yaml) | method | Wang et al. | 2018 | AM-Softmax | 1 | 1 |  |  |  |  |  |  |
| [`2018-wang-cosface`](2018-wang-cosface.yaml) | method | Wang et al. | 2018 | CosFace | 2 | 2 |  |  |  |  |  |  |
| [`2018-wang-imdb-face`](2018-wang-imdb-face.yaml) | dataset | Wang et al. | 2018 |  | 0 |  |  |  |  |  |  |  |
| [`2018-wu-light-cnn`](2018-wu-light-cnn.yaml) | method | Wu et al. | 2018 | Light CNN | 6 | 3 |  |  |  |  | 3 |  |
| [`2018-yin-multi-task-cnn`](2018-yin-multi-task-cnn.yaml) | method | Yin and Liu | 2018 | Multi-task CNN (m-CNN, p-CNN) | 4 | 2 | 2 |  |  |  |  |  |
| [`2018-zhao-pim`](2018-zhao-pim.yaml) | method | Zhao et al. | 2018 | PIM | 1 |  | 1 |  |  |  |  |  |
| [`2018-zheng-ring-loss`](2018-zheng-ring-loss.yaml) | method | Zheng et al. | 2018 | Ring loss | 7 | 7 |  |  |  |  |  |  |
| [`2019-almabdy-pretrained-cnn-svm`](2019-almabdy-pretrained-cnn-svm.yaml) | method | Almabdy and Elrefaei | 2019 | Pre-trained CNN (AlexNet, ResNet-50) with SVM and transfer learning | 0 |  |  |  |  |  |  |  |
| [`2019-cheng-csri`](2019-cheng-csri.yaml) | method | Cheng et al. | 2019 | CSRI | 0 |  |  |  |  |  |  |  |
| [`2019-deeba-lbph`](2019-deeba-lbph.yaml) | method | Deeba et al. | 2019 | LBPH-based face recognition | 0 |  |  |  |  |  |  |  |
| [`2019-dong-evolutionary-attack`](2019-dong-evolutionary-attack.yaml) | method | Dong et al. | 2019 | Evolutionary attack | 0 |  |  |  |  |  |  |  |
| [`2019-duan-uniformface`](2019-duan-uniformface.yaml) | method | Duan et al. | 2019 | UniformFace | 1 | 1 |  |  |  |  |  |  |
| [`2019-hernandez-ortega-faceqnet`](2019-hernandez-ortega-faceqnet.yaml) | method | Hernandez-Ortega et al. | 2019 | FaceQnet | 0 |  |  |  |  |  |  |  |
| [`2019-khan-deep-unified-model`](2019-khan-deep-unified-model.yaml) | method | Khan et al. | 2019 | Deep unified model | 0 |  |  |  |  |  |  |  |
| [`2019-krishnapriya-accuracy-variability-by-race`](2019-krishnapriya-accuracy-variability-by-race.yaml) | comparative | S et al. | 2019 |  | 0 |  |  |  |  |  |  |  |
| [`2019-li-center-regularization`](2019-li-center-regularization.yaml) | method | Li et al. | 2019 | Center regularization and DCGAN pre-training for low-resolution face recognition | 0 |  |  |  |  |  |  |  |
| [`2019-liu-adaptiveface`](2019-liu-adaptiveface.yaml) | method | Liu et al. | 2019 | AdaptiveFace | 1 | 1 |  |  |  |  |  |  |
| [`2019-nagpal-race-and-age-bias`](2019-nagpal-race-and-age-bias.yaml) | comparative | Nagpal et al. | 2019 |  | 0 |  |  |  |  |  |  |  |
| [`2019-shi-pfe`](2019-shi-pfe.yaml) | method | Shi and Jain | 2019 | PFE | 4 | 1 | 1 |  |  |  |  | 2 |
| [`2019-song-pdsn`](2019-song-pdsn.yaml) | method | Song et al. | 2019 | PDSN | 1 | 1 |  |  |  |  |  |  |
| [`2019-wang-decorrelated-adversarial-learning`](2019-wang-decorrelated-adversarial-learning.yaml) | method | Wang et al. | 2019 | Decorrelated Adversarial Learning (DAL) | 1 | 1 |  |  |  |  |  |  |
| [`2019-wang-iman`](2019-wang-iman.yaml) | method | Wang et al. | 2019 | IMAN | 0 |  |  |  |  |  |  |  |
| [`2019-yan-vargfacenet`](2019-yan-vargfacenet.yaml) | method | Yan et al. | 2019 | VarGFaceNet | 3 | 1 | 1 | 1 |  |  |  |  |
| [`2019-yin-ftl`](2019-yin-ftl.yaml) | method | Yin et al. | 2019 | FTL | 1 | 1 |  |  |  |  |  |  |
| [`2019-yin-interpretable-face-recognition`](2019-yin-interpretable-face-recognition.yaml) | method | Yin et al. | 2019 | Interpretable face recognition with Spatial and Feature Activation Diversity losses | 0 |  |  |  |  |  |  |  |
| [`2019-zhao-aim`](2019-zhao-aim.yaml) | method | Zhao et al. | 2019 | Age-Invariant Model (AIM) | 1 |  |  |  |  |  |  | 1 |
| [`2019-zhao-regularface`](2019-zhao-regularface.yaml) | method | Zhao et al. | 2019 | RegularFace | 6 | 6 |  |  |  |  |  |  |
| [`2019-zhong-ghostvlad`](2019-zhong-ghostvlad.yaml) | method | Zhong et al. | 2019 | GhostVLAD | 2 |  |  |  |  |  | 2 |  |
| [`2019-zhong-unequal-training`](2019-zhong-unequal-training.yaml) | method | Zhong et al. | 2019 | Unequal-training | 20 | 11 |  |  |  | 9 |  |  |
| [`2020-adjabi-survey`](2020-adjabi-survey.yaml) | review | Adjabi et al. | 2020 |  | 0 |  |  |  |  |  |  |  |
| [`2020-albiero-gender-accuracy-analysis`](2020-albiero-gender-accuracy-analysis.yaml) | comparative | Albiero et al. | 2020 |  | 0 |  |  |  |  |  |  |  |
| [`2020-anwar-masktheface`](2020-anwar-masktheface.yaml) | method | Anwar and Raychowdhury | 2020 | MaskTheFace | 0 |  |  |  |  |  |  |  |
| [`2020-cao-domain-balancing`](2020-cao-domain-balancing.yaml) | method | Cao et al. | 2020 | Domain Balancing | 4 | 1 |  | 1 | 1 | 1 |  |  |
| [`2020-chamikara-peep`](2020-chamikara-peep.yaml) | method | Chamikara et al. | 2020 | PEEP | 0 |  |  |  |  |  |  |  |
| [`2020-chang-dul`](2020-chang-dul.yaml) | method | Chang et al. | 2020 | DUL | 6 | 2 | 2 |  |  |  |  | 2 |
| [`2020-damer-masked-face-study`](2020-damer-masked-face-study.yaml) | comparative | Damer et al. | 2020 |  | 0 |  |  |  |  |  |  |  |
| [`2020-gong-debface`](2020-gong-debface.yaml) | method | Gong et al. | 2020 | DebFace | 4 | 2 |  |  |  |  |  | 2 |
| [`2020-guo-mfr`](2020-guo-mfr.yaml) | method | Guo et al. | 2020 | Meta Face Recognition (MFR) | 0 |  |  |  |  |  |  |  |
| [`2020-huang-clmle`](2020-huang-clmle.yaml) | method | Huang et al. | 2020 | CLMLE | 1 | 1 |  |  |  |  |  |  |
| [`2020-huang-curricularface`](2020-huang-curricularface.yaml) | method | Huang et al. | 2020 | CurricularFace | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2020-kim-groupface`](2020-kim-groupface.yaml) | method | Kim et al. | 2020 | GroupFace | 11 | 1 | 1 | 1 | 1 | 1 | 3 | 3 |
| [`2020-li-survey`](2020-li-survey.yaml) | review | Li et al. | 2020 |  | 0 |  |  |  |  |  |  |  |
| [`2020-nguyen-adversarial-light-projection`](2020-nguyen-adversarial-light-projection.yaml) | method | Nguyen et al. | 2020 | adversarial light projection attack | 0 |  |  |  |  |  |  |  |
| [`2020-robinson-bfw`](2020-robinson-bfw.yaml) | dataset | Robinson et al. | 2020 |  | 0 |  |  |  |  |  |  |  |
| [`2020-shi-universal-representation-learning`](2020-shi-universal-representation-learning.yaml) | method | Shi et al. | 2020 | Universal representation learning | 3 | 1 | 1 |  |  |  |  | 1 |
| [`2020-wang-hpda`](2020-wang-hpda.yaml) | method | Wang et al. | 2020 | HPDA | 3 | 1 |  |  | 1 | 1 |  |  |
| [`2020-wang-mv-softmax`](2020-wang-mv-softmax.yaml) | method | Wang et al. | 2020 | MV-Softmax | 16 | 4 |  | 4 | 4 | 4 |  |  |
| [`2020-wang-rl-rbn`](2020-wang-rl-rbn.yaml) | method | Wang and Deng | 2020 | RL-RBN | 0 |  |  |  |  |  |  |  |
| [`2020-williford-xfr`](2020-williford-xfr.yaml) | method | Williford et al. | 2020 | Subtree EBP and DISE | 0 |  |  |  |  |  |  |  |
| [`2020-yucer-adversarial-race-augmentation`](2020-yucer-adversarial-race-augmentation.yaml) | method | Yucer et al. | 2020 | per-subject adversarially-enabled data augmentation | 4 | 4 |  |  |  |  |  |  |
| [`2020-zangeneh-two-branch-dcnn`](2020-zangeneh-two-branch-dcnn.yaml) | method | Zangeneh et al. | 2020 | Two-branch deep convolutional neural network | 0 |  |  |  |  |  |  |  |
| [`2021-alzubi-survey`](2021-alzubi-survey.yaml) | review | Alzu’bi et al. | 2021 |  | 0 |  |  |  |  |  |  |  |
| [`2021-cavazos-race-bias-measurement`](2021-cavazos-race-bias-measurement.yaml) | comparative | Cavazos et al. | 2021 |  | 0 |  |  |  |  |  |  |  |
| [`2021-deng-mfr-insightface`](2021-deng-mfr-insightface.yaml) | comparative | Deng et al. | 2021 |  | 32 | 8 | 8 | 8 |  |  |  | 8 |
| [`2021-deng-vpl`](2021-deng-vpl.yaml) | method | Deng et al. | 2021 | Variational Prototype Learning (VPL) | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2021-fuad-survey`](2021-fuad-survey.yaml) | review | Fuad et al. | 2021 |  | 0 |  |  |  |  |  |  |  |
| [`2021-gong-gac`](2021-gong-gac.yaml) | method | Gong et al. | 2021 | GAC | 2 | 1 |  |  |  |  |  | 1 |
| [`2021-huang-mtlface`](2021-huang-mtlface.yaml) | method | Huang et al. | 2021 | MTLFace | 3 | 1 |  | 1 | 1 |  |  |  |
| [`2021-li-scf`](2021-li-scf.yaml) | method | Li et al. | 2021 | Sphere Confidence Face (SCF) | 28 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2021-mandal-resnet50-masked`](2021-mandal-resnet50-masked.yaml) | method | Mandal et al. | 2021 | ResNet-50 transfer learning for masked face recognition | 0 |  |  |  |  |  |  |  |
| [`2021-meng-magface`](2021-meng-magface.yaml) | method | Meng et al. | 2021 | MagFace | 9 | 1 | 1 | 1 | 1 | 1 | 2 | 2 |
| [`2021-qiu-synface`](2021-qiu-synface.yaml) | method | Qiu et al. | 2021 | SynFace | 5 | 5 |  |  |  |  |  |  |
| [`2021-salvador-faircal`](2021-salvador-faircal.yaml) | method | Salvador et al. | 2021 | FairCal | 0 |  |  |  |  |  |  |  |
| [`2021-teoh-haar-cascade-cnn`](2021-teoh-haar-cascade-cnn.yaml) | method | Teoh et al. | 2021 | Haar cascade face detection + CNN classifier | 0 |  |  |  |  |  |  |  |
| [`2021-vakhshiteh-survey`](2021-vakhshiteh-survey.yaml) | review | Vakhshiteh et al. | 2021 |  | 0 |  |  |  |  |  |  |  |
| [`2021-wang-facex-zoo`](2021-wang-facex-zoo.yaml) | comparative | Wang et al. | 2021 |  | 84 | 21 |  | 21 | 21 | 21 |  |  |
| [`2021-wang-mbn`](2021-wang-mbn.yaml) | method | Wang et al. | 2021 | Meta Balanced Network (MBN) | 0 |  |  |  |  |  |  |  |
| [`2021-wang-survey`](2021-wang-survey.yaml) | review | Wang and Deng | 2021 |  | 0 |  |  |  |  |  |  |  |
| [`2021-wen-sphereface2`](2021-wen-sphereface2.yaml) | method | Wen et al. | 2021 | SphereFace2 | 6 | 1 |  | 1 | 1 | 1 | 1 | 1 |
| [`2021-xiao-genap`](2021-xiao-genap.yaml) | method | Xiao et al. | 2021 | GenAP | 0 |  |  |  |  |  |  |  |
| [`2021-yang-a3gn`](2021-yang-a3gn.yaml) | method | Yang et al. | 2021 | A3GN | 0 |  |  |  |  |  |  |  |
| [`2021-yin-adv-makeup`](2021-yin-adv-makeup.yaml) | method | Yin et al. | 2021 | Adv-Makeup | 0 |  |  |  |  |  |  |  |
| [`2021-zeng-occlusion-survey`](2021-zeng-occlusion-survey.yaml) | review | Zeng et al. | 2021 |  | 0 |  |  |  |  |  |  |  |
| [`2021-zhong-dfanet`](2021-zhong-dfanet.yaml) | method | Zhong and Deng | 2021 | DFANet | 0 |  |  |  |  |  |  |  |
| [`2021-zhong-sface`](2021-zhong-sface.yaml) | method | Zhong et al. | 2021 | SFace | 29 | 5 | 4 | 4 | 5 | 5 |  | 6 |
| [`2021-zhu-webface260m`](2021-zhu-webface260m.yaml) | dataset | Zhu et al. | 2021 |  | 30 |  |  |  |  |  |  | 30 |
| [`2022-abdulhussain-hybrid-orthogonal-polynomials-svm`](2022-abdulhussain-hybrid-orthogonal-polynomials-svm.yaml) | method | Abdulhussain et al. | 2022 | Hybrid orthogonal polynomial features with SVM | 0 |  |  |  |  |  |  |  |
| [`2022-an-partial-fc`](2022-an-partial-fc.yaml) | method | An et al. | 2022 | Partial FC | 45 | 9 | 9 | 9 |  |  | 9 | 9 |
| [`2022-boutros-elasticface`](2022-boutros-elasticface.yaml) | method | Boutros et al. | 2022 | ElasticFace | 28 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2022-boutros-pocketnet`](2022-boutros-pocketnet.yaml) | method | Boutros et al. | 2022 | PocketNet | 28 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2022-boutros-quantface`](2022-boutros-quantface.yaml) | method | Boutros et al. | 2022 | QuantFace | 56 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| [`2022-boutros-self-restrained-triplet-loss`](2022-boutros-self-restrained-triplet-loss.yaml) | method | Boutros et al. | 2022 | Embedding Unmasking Model (EUM) with Self-restrained Triplet (SRT) loss | 0 |  |  |  |  |  |  |  |
| [`2022-boutros-sface`](2022-boutros-sface.yaml) | method | Boutros et al. | 2022 | SFace | 15 | 3 | 3 | 3 | 3 | 3 |  |  |
| [`2022-damer-masked-human-versus-machine`](2022-damer-masked-human-versus-machine.yaml) | comparative | Damer et al. | 2022 |  | 0 |  |  |  |  |  |  |  |
| [`2022-deng-arcface`](2022-deng-arcface.yaml) | method | Deng et al. | 2022 | ArcFace | 16 | 2 | 2 | 2 | 2 | 2 | 3 | 3 |
| [`2022-du-survey`](2022-du-survey.yaml) | review | Du et al. | 2022 |  | 0 |  |  |  |  |  |  |  |
| [`2022-hahn-polyprotect`](2022-hahn-polyprotect.yaml) | method | Hahn and Marcel | 2022 | PolyProtect | 0 |  |  |  |  |  |  |  |
| [`2022-he-3d-berl`](2022-he-3d-berl.yaml) | method | He et al. | 2022 | 3D-BERL | 2 |  |  |  |  |  | 1 | 1 |
| [`2022-huang-ekd`](2022-huang-ekd.yaml) | method | Huang et al. | 2022 | EKD | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2022-ji-learnable-privacy-budgets`](2022-ji-learnable-privacy-budgets.yaml) | method | Ji et al. | 2022 | Privacy-preserving face recognition with learnable privacy budgets in frequency domain | 14 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2022-jia-adv-attribute`](2022-jia-adv-attribute.yaml) | method | Jia et al. | 2022 | Adv-Attribute | 0 |  |  |  |  |  |  |  |
| [`2022-khalifa-face-recognition-tracking-framework`](2022-khalifa-face-recognition-tracking-framework.yaml) | method | Khalifa et al. | 2022 | Face recognition and tracking framework (RetinaFace, ArcFace, SORT) | 0 |  |  |  |  |  |  |  |
| [`2022-kim-adaface`](2022-kim-adaface.yaml) | method | Kim et al. | 2022 | AdaFace | 21 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2022-kim-caface`](2022-kim-caface.yaml) | method | Kim et al. | 2022 | CAFace | 4 |  |  |  |  |  | 2 | 2 |
| [`2022-li-deep-rpcl`](2022-li-deep-rpcl.yaml) | method | Li et al. | 2022 | Deep RPCL | 0 |  |  |  |  |  |  |  |
| [`2022-liu-cfsm`](2022-liu-cfsm.yaml) | method | Liu et al. | 2022 | CFSM | 2 |  |  |  |  |  | 1 | 1 |
| [`2022-liu-coupleface`](2022-liu-coupleface.yaml) | method | Liu et al. | 2022 | CoupleFace | 4 |  |  |  |  |  | 2 | 2 |
| [`2022-liu-fedfr`](2022-liu-fedfr.yaml) | method | Liu et al. | 2022 | FedFR | 1 |  |  |  |  |  |  | 1 |
| [`2022-liu-mvcom`](2022-liu-mvcom.yaml) | method | Liu et al. | 2022 | MvCoM | 6 | 2 | 2 |  |  | 2 |  |  |
| [`2022-lopez-lopez-osde-svm`](2022-lopez-lopez-osde-svm.yaml) | method | Lopez-Lopez et al. | 2022 | OSDe-SVM | 0 |  |  |  |  |  |  |  |
| [`2022-meng-privacyface`](2022-meng-privacyface.yaml) | method | Meng et al. | 2022 | PrivacyFace | 4 |  |  |  |  |  | 2 | 2 |
| [`2022-mi-duetface`](2022-mi-duetface.yaml) | method | Mi et al. | 2022 | DuetFace | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2022-montero-mtarcface`](2022-montero-mtarcface.yaml) | method | Montero et al. | 2022 | MTArcFace | 3 | 1 | 1 | 1 |  |  |  |  |
| [`2022-nguyen-master-face-lve`](2022-nguyen-master-face-lve.yaml) | method | Nguyen et al. | 2022 | Master face generation by latent variable evolution | 0 |  |  |  |  |  |  |  |
| [`2022-niu-fedgc`](2022-niu-fedgc.yaml) | method | Niu and Deng | 2022 | FedGC | 15 | 3 | 3 | 3 | 3 | 3 |  |  |
| [`2022-nurpeisova-cnn-haar`](2022-nurpeisova-cnn-haar.yaml) | method | Nurpeisova et al. | 2022 | CNN + Haar | 0 |  |  |  |  |  |  |  |
| [`2022-oroceo-edge-cloud-face-recognition`](2022-oroceo-edge-cloud-face-recognition.yaml) | method | Oroceo et al. | 2022 | Edge-cloud face recognition system (MTCNN and face_recognition library) | 0 |  |  |  |  |  |  |  |
| [`2022-papadopoulos-face-gcn`](2022-papadopoulos-face-gcn.yaml) | method | Papadopoulos et al. | 2022 | Face-GCN | 0 |  |  |  |  |  |  |  |
| [`2022-phan-deepface-emd`](2022-phan-deepface-emd.yaml) | method | Phan and Nguyen | 2022 | DeepFace-EMD | 0 |  |  |  |  |  |  |  |
| [`2022-shin-a-skd`](2022-shin-a-skd.yaml) | method | Shin et al. | 2022 | A-SKD | 0 |  |  |  |  |  |  |  |
| [`2022-song-sn-lf`](2022-song-sn-lf.yaml) | method | Song and Ji | 2022 | SN-LF | 0 |  |  |  |  |  |  |  |
| [`2022-sugeng-dlib-knn`](2022-sugeng-dlib-knn.yaml) | method | Sugeng and Mulyana | 2022 | Dlib face recognition + K-NN attendance system | 0 |  |  |  |  |  |  |  |
| [`2022-sun-part-fvit`](2022-sun-part-fvit.yaml) | method | Sun and Tzimiropoulos | 2022 | part fViT | 18 | 4 | 2 | 4 |  |  | 4 | 4 |
| [`2022-terhorst-attribute-bias`](2022-terhorst-attribute-bias.yaml) | comparative | Terhorst et al. | 2022 |  | 0 |  |  |  |  |  |  |  |
| [`2022-wang-f2c`](2022-wang-f2c.yaml) | method | Wang et al. | 2022 | F2C | 23 | 4 |  | 4 | 5 | 5 |  | 5 |
| [`2022-wang-mlfw`](2022-wang-mlfw.yaml) | dataset | Wang et al. | 2022 |  | 18 | 6 |  |  | 6 | 6 |  |  |
| [`2022-wang-survey`](2022-wang-survey.yaml) | review | Wang et al. | 2022 |  | 0 |  |  |  |  |  |  |  |
| [`2022-yucer-phenotype-bias`](2022-yucer-phenotype-bias.yaml) | method | Yucer et al. | 2022 | Phenotype-based racial bias evaluation | 0 |  |  |  |  |  |  |  |
| [`2022-zhao-speckle-based-optical-cryptosystem`](2022-zhao-speckle-based-optical-cryptosystem.yaml) | method | Zhao et al. | 2022 | speckle-based optical cryptosystem | 0 |  |  |  |  |  |  |  |
| [`2023-abusham-lda-image-encryption`](2023-abusham-lda-image-encryption.yaml) | method | Abusham et al. | 2023 | LDA face recognition with image encryption and random forest | 0 |  |  |  |  |  |  |  |
| [`2023-alansari-ghostfacenets`](2023-alansari-ghostfacenets.yaml) | method | Alansari et al. | 2023 | GhostFaceNets | 62 | 9 | 8 | 8 | 8 | 13 | 8 | 8 |
| [`2023-bae-digiface-1m`](2023-bae-digiface-1m.yaml) | dataset | Bae et al. | 2023 |  | 30 | 6 | 6 | 6 | 6 | 6 |  |  |
| [`2023-benradi-hybrid-cnn`](2023-benradi-hybrid-cnn.yaml) | method | Benradi et al. | 2023 | CNN combined with HOG, LBP, SIFT, Gabor or Canny features | 0 |  |  |  |  |  |  |  |
| [`2023-bhatta-gender-gap`](2023-bhatta-gender-gap.yaml) | comparative | Bhatta et al. | 2023 |  | 0 |  |  |  |  |  |  |  |
| [`2023-boutros-idiff-face`](2023-boutros-idiff-face.yaml) | method | Boutros et al. | 2023 | IDiff-Face | 30 | 6 | 6 | 6 | 6 | 6 |  |  |
| [`2023-boutros-survey`](2023-boutros-survey.yaml) | review | Boutros et al. | 2023 |  | 0 |  |  |  |  |  |  |  |
| [`2023-boutros-usynthface`](2023-boutros-usynthface.yaml) | method | Boutros et al. | 2023 | USynthFace | 15 | 3 | 3 | 3 | 3 | 3 |  |  |
| [`2023-chai-recognizability-index`](2023-chai-recognizability-index.yaml) | method | Chai et al. | 2023 | Recognizability index with index diversion loss and perceptibility attention | 0 |  |  |  |  |  |  |  |
| [`2023-cherepanova-dataset-imbalance`](2023-cherepanova-dataset-imbalance.yaml) | comparative | Cherepanova et al. | 2023 |  | 0 |  |  |  |  |  |  |  |
| [`2023-dooley-nas-bias-mitigation`](2023-dooley-nas-bias-mitigation.yaml) | method | Dooley et al. | 2023 | NAS and hyperparameter optimization for fairness | 0 |  |  |  |  |  |  |  |
| [`2023-eman-mask-segmentation-rpca-knn`](2023-eman-mask-segmentation-rpca-knn.yaml) | method | Eman et al. | 2023 | Mask detection and segmentation + robust PCA + KNN | 0 |  |  |  |  |  |  |  |
| [`2023-hahn-survey`](2023-hahn-survey.yaml) | review | Hahn and Marcel | 2023 |  | 0 |  |  |  |  |  |  |  |
| [`2023-he-cformerfacenet`](2023-he-cformerfacenet.yaml) | method | He et al. | 2023 | CFormerFaceNet | 7 | 2 | 1 | 1 | 2 | 1 |  |  |
| [`2023-howard-garbe`](2023-howard-garbe.yaml) | method | Howard et al. | 2023 | Gini Aggregation Rate for Biometric Equitability (GARBE) | 0 |  |  |  |  |  |  |  |
| [`2023-huang-mtlface`](2023-huang-mtlface.yaml) | method | Huang et al. | 2023 | MTLFace | 3 | 1 |  | 1 | 1 |  |  |  |
| [`2023-hwang-adversarial-patch`](2023-hwang-adversarial-patch.yaml) | method | Hwang et al. | 2023 | GAN-based adversarial patch attack | 0 |  |  |  |  |  |  |  |
| [`2023-jing-survey`](2023-jing-survey.yaml) | review | Jing et al. | 2023 |  | 0 |  |  |  |  |  |  |  |
| [`2023-kansy-id3pm`](2023-kansy-id3pm.yaml) | method | Kansy et al. | 2023 | ID3PM | 0 |  |  |  |  |  |  |  |
| [`2023-ke-qnqmf`](2023-ke-qnqmf.yaml) | method | Ke et al. | 2023 | Quasi non-negative quaternion matrix factorization (QNQMF) | 0 |  |  |  |  |  |  |  |
| [`2023-knoche-explainable-face-verification`](2023-knoche-explainable-face-verification.yaml) | method | Knoche et al. | 2023 | eXplainable Face Verification | 0 |  |  |  |  |  |  |  |
| [`2023-kolf-efar`](2023-kolf-efar.yaml) | comparative | Kolf et al. | 2023 |  | 102 | 17 | 17 | 17 | 17 | 17 |  | 17 |
| [`2023-kolf-idnet`](2023-kolf-idnet.yaml) | method | Kolf et al. | 2023 | IDnet | 30 | 6 | 6 | 6 | 6 | 6 |  |  |
| [`2023-li-gmaa`](2023-li-gmaa.yaml) | method | Li et al. | 2023 | GMAA | 0 |  |  |  |  |  |  |  |
| [`2023-li-optical-adversarial-attack`](2023-li-optical-adversarial-attack.yaml) | method | Li et al. | 2023 | Physical-world optical adversarial attack on structured-light 3D face recognition | 0 |  |  |  |  |  |  |  |
| [`2023-li-refo`](2023-li-refo.yaml) | method | Li et al. | 2023 | ReFO | 24 | 6 | 6 | 6 |  |  |  | 6 |
| [`2023-li-sibling-attack`](2023-li-sibling-attack.yaml) | method | Li et al. | 2023 | Sibling-Attack | 0 |  |  |  |  |  |  |  |
| [`2023-liu-single-sample-survey`](2023-liu-single-sample-survey.yaml) | review | Liu et al. | 2023 |  | 0 |  |  |  |  |  |  |  |
| [`2023-liu-sphereface-r`](2023-liu-sphereface-r.yaml) | method | Liu et al. | 2023 | SphereFace-R | 24 |  |  |  |  |  | 12 | 12 |
| [`2023-melzi-gandiffface`](2023-melzi-gandiffface.yaml) | dataset | Melzi et al. | 2023 |  | 0 |  |  |  |  |  |  |  |
| [`2023-melzi-multi-ive`](2023-melzi-multi-ive.yaml) | method | Melzi et al. | 2023 | Multi-IVE | 0 |  |  |  |  |  |  |  |
| [`2023-melzi-synthetic-data-bias-mitigation`](2023-melzi-synthetic-data-bias-mitigation.yaml) | method | Melzi et al. | 2023 | Fine-tuning with GANDiffFace synthetic data | 0 |  |  |  |  |  |  |  |
| [`2023-mi-partialface`](2023-mi-partialface.yaml) | method | Mi et al. | 2023 | PartialFace | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2023-oinar-kappaface`](2023-oinar-kappaface.yaml) | method | Oinar et al. | 2023 | KappaFace | 14 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2023-rahim-lr-hgbc-cnn`](2023-rahim-lr-hgbc-cnn.yaml) | method | Rahim et al. | 2023 | LR-HGBC-CNN | 0 |  |  |  |  |  |  |  |
| [`2023-robinson-debiasing`](2023-robinson-debiasing.yaml) | method | Robinson et al. | 2023 | Debiasing and privacy-preserving domain adaptation of face features | 0 |  |  |  |  |  |  |  |
| [`2023-saadabadi-qaface`](2023-saadabadi-qaface.yaml) | method | Saadabadi et al. | 2023 | QAFace | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2023-salari-quantum-ghost-imaging`](2023-salari-quantum-ghost-imaging.yaml) | method | Salari et al. | 2023 | Quantum face recognition protocol with ghost imaging | 0 |  |  |  |  |  |  |  |
| [`2023-shahreza-gafar`](2023-shahreza-gafar.yaml) | method | Shahreza and Marcel | 2023 | GaFaR | 0 |  |  |  |  |  |  |  |
| [`2023-shukla-mobilenetv2`](2023-shukla-mobilenetv2.yaml) | method | Shukla and Tiwari | 2023 | MobileNet V2 with transfer learning | 0 |  |  |  |  |  |  |  |
| [`2023-terhorst-pixel-level-quality`](2023-terhorst-pixel-level-quality.yaml) | method | Terhörst et al. | 2023 | Pixel-level face image quality | 0 |  |  |  |  |  |  |  |
| [`2023-terhorst-qmagface`](2023-terhorst-qmagface.yaml) | method | Terhorst et al. | 2023 | QMagFace | 9 | 3 | 3 | 3 |  |  |  |  |
| [`2023-wang-rmfrd`](2023-wang-rmfrd.yaml) | dataset | Wang et al. | 2023 |  | 0 |  |  |  |  |  |  |  |
| [`2023-wu-face-skin-brightness`](2023-wu-face-skin-brightness.yaml) | method | Wu et al. | 2023 | Face Skin Brightness (FSB) metric | 0 |  |  |  |  |  |  |  |
| [`2023-yang-at3d`](2023-yang-at3d.yaml) | method | Yang et al. | 2023 | AT3D | 0 |  |  |  |  |  |  |  |
| [`2023-zheng-padvface`](2023-zheng-padvface.yaml) | method | Zheng et al. | 2023 | PadvFace | 0 |  |  |  |  |  |  |  |
| [`2023-zhu-webface260m`](2023-zhu-webface260m.yaml) | dataset | Zhu et al. | 2023 |  | 165 | 27 | 27 | 27 | 27 | 27 |  | 30 |
| [`2023-zolfi-adversarial-mask`](2023-zolfi-adversarial-mask.yaml) | method | Zolfi et al. | 2023 | Adversarial Mask | 0 |  |  |  |  |  |  |  |
| [`2024-dan-topofr`](2024-dan-topofr.yaml) | method | Dan et al. | 2024 | TopoFR | 54 | 9 | 9 | 9 | 4 | 4 | 9 | 10 |
| [`2024-deandres-tame-frcsyn-second-edition`](2024-deandres-tame-frcsyn-second-edition.yaml) | comparative | DeAndres-Tame et al. | 2024 |  | 0 |  |  |  |  |  |  |  |
| [`2024-doh-semantic-similarity-maps`](2024-doh-semantic-similarity-maps.yaml) | method | Doh et al. | 2024 | semantic similarity maps for explainable face verification | 0 |  |  |  |  |  |  |  |
| [`2024-falkenberg-hda-synchildfaces`](2024-falkenberg-hda-synchildfaces.yaml) | dataset | Falkenberg et al. | 2024 |  | 0 |  |  |  |  |  |  |  |
| [`2024-george-edgeface`](2024-george-edgeface.yaml) | method | George et al. | 2024 | EdgeFace | 14 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2024-hassanpour-chatgpt-biometrics`](2024-hassanpour-chatgpt-biometrics.yaml) | comparative | Hassanpour et al. | 2024 |  | 3 | 1 | 1 | 1 |  |  |  |  |
| [`2024-hidayat-border-control-review`](2024-hidayat-border-control-review.yaml) | review | Hidayat et al. | 2024 |  | 0 |  |  |  |  |  |  |  |
| [`2024-huber-synthetic-bias`](2024-huber-synthetic-bias.yaml) | comparative | Huber et al. | 2024 |  | 12 | 4 | 4 |  | 4 |  |  |  |
| [`2024-huber-xssab`](2024-huber-xssab.yaml) | method | Huber et al. | 2024 | xSSAB | 0 |  |  |  |  |  |  |  |
| [`2024-jung-mixface`](2024-jung-mixface.yaml) | method | Jung et al. | 2024 | MixFace | 6 | 2 | 2 | 2 |  |  |  |  |
| [`2024-kim-kp-rpe`](2024-kim-kp-rpe.yaml) | method | Kim et al. | 2024 | KeyPoint Relative Position Encoding (KP-RPE) | 9 |  | 3 | 3 |  |  |  | 3 |
| [`2024-le-roux-backdoor-survey`](2024-le-roux-backdoor-survey.yaml) | review | Roux et al. | 2024 |  | 0 |  |  |  |  |  |  |  |
| [`2024-lu-corrrise`](2024-lu-corrrise.yaml) | method | Lu et al. | 2024 | CorrRISE | 0 |  |  |  |  |  |  |  |
| [`2024-lu-fggb`](2024-lu-fggb.yaml) | method | Lu et al. | 2024 | FGGB | 0 |  |  |  |  |  |  |  |
| [`2024-melzi-frcsyn-challenge`](2024-melzi-frcsyn-challenge.yaml) | comparative | Melzi et al. | 2024 |  | 0 |  |  |  |  |  |  |  |
| [`2024-mi-minusface`](2024-mi-minusface.yaml) | method | Mi et al. | 2024 | MinusFace | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2024-mohammad-iot-mfacenet`](2024-mohammad-iot-mfacenet.yaml) | method | Mohammad et al. | 2024 | IoT-MFaceNet | 0 |  |  |  |  |  |  |  |
| [`2024-opanasenko-ensemble`](2024-opanasenko-ensemble.yaml) | method | Opanasenko et al. | 2024 | ensemble of recognition operators | 0 |  |  |  |  |  |  |  |
| [`2024-phan-h2l`](2024-phan-h2l.yaml) | method | Phan et al. | 2024 | Model H2L | 0 |  |  |  |  |  |  |  |
| [`2024-robbins-daliid`](2024-robbins-daliid.yaml) | method | Robbins et al. | 2024 | DaliID | 4 | 1 | 1 | 1 |  |  |  | 1 |
| [`2024-rozner-hypernetwork-verification`](2024-rozner-hypernetwork-verification.yaml) | method | Rozner et al. | 2024 | Hypernetwork-generated verification network | 10 | 2 | 2 | 2 | 2 | 2 |  |  |
| [`2024-sardar-htps`](2024-sardar-htps.yaml) | method | Sardar et al. | 2024 | Hybrid Template Protection Scheme (HTPS) | 0 |  |  |  |  |  |  |  |
| [`2024-shahreza-sdfr`](2024-shahreza-sdfr.yaml) | comparative | Shahreza et al. | 2024 |  | 126 | 18 | 18 | 18 | 18 | 18 | 18 | 18 |
| [`2024-song-coreface`](2024-song-coreface.yaml) | method | Song and Wang | 2024 | CoReFace | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2024-sun-lafs`](2024-sun-lafs.yaml) | method | Sun et al. | 2024 | LAFS | 20 | 4 | 4 | 4 |  |  | 4 | 4 |
| [`2024-wang-cacon`](2024-wang-cacon.yaml) | method | Wang et al. | 2024 | CACon | 0 |  |  |  |  |  |  |  |
| [`2024-wibowo-attendance-app`](2024-wibowo-attendance-app.yaml) | method | Wibowo and Setiawan | 2024 | Mobile attendance system with face recognition and geolocation | 0 |  |  |  |  |  |  |  |
| [`2024-xu-x2-softmax`](2024-xu-x2-softmax.yaml) | method | Xu et al. | 2024 | X2-Softmax | 7 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2024-zangana-hybrid-denoising-review`](2024-zangana-hybrid-denoising-review.yaml) | review | Zangana and Mustafa | 2024 |  | 0 |  |  |  |  |  |  |  |
| [`2024-zhang-adversarial-relighting`](2024-zhang-adversarial-relighting.yaml) | method | Zhang et al. | 2024 | Adversarial Relighting Attack (ARA) | 0 |  |  |  |  |  |  |  |
| [`2024-zhou-adv-pruning`](2024-zhou-adv-pruning.yaml) | method | Zhou et al. | 2024 | Adv-Pruning | 0 |  |  |  |  |  |  |  |
| [`2025-ao-cryptoface`](2025-ao-cryptoface.yaml) | method | Ao and Boddeti | 2025 | CryptoFace | 15 | 3 | 3 | 3 | 3 | 3 |  |  |
| [`2025-boutros-adadistill`](2025-boutros-adadistill.yaml) | method | Boutros et al. | 2025 | AdaDistill | 14 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2025-cava-3d-reconstruction-fusion`](2025-cava-3d-reconstruction-fusion.yaml) | method | Cava et al. | 2025 | Score-level fusion of 3D face reconstruction based verification systems | 0 |  |  |  |  |  |  |  |
| [`2025-chettaoui-froundation`](2025-chettaoui-froundation.yaml) | method | Chettaoui et al. | 2025 | FRoundation | 84 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| [`2025-deandres-tame-second-frcsyn`](2025-deandres-tame-second-frcsyn.yaml) | comparative | DeAndres-Tame et al. | 2025 |  | 0 |  |  |  |  |  |  |  |
| [`2025-doh-semantic-explanations`](2025-doh-semantic-explanations.yaml) | method | Doh et al. | 2025 | Semantic concept-based explanations for face verification | 0 |  |  |  |  |  |  |  |
| [`2025-elnozahy-door-lock`](2025-elnozahy-door-lock.yaml) | method | Elnozahy et al. | 2025 | Raspberry Pi-based face recognition door lock system | 0 |  |  |  |  |  |  |  |
| [`2025-fournier-montgieux-controlled-generation`](2025-fournier-montgieux-controlled-generation.yaml) | method | Fournier-Montgieux et al. | 2025 | Controlled generation with DCFace | 10 | 2 | 2 | 2 | 2 | 2 |  |  |
| [`2025-kilany-survey`](2025-kilany-survey.yaml) | review | Kilany and Mahfouz | 2025 |  | 0 |  |  |  |  |  |  |  |
| [`2025-liu-radap`](2025-liu-radap.yaml) | method | Liu et al. | 2025 | RADAP | 0 |  |  |  |  |  |  |  |
| [`2025-mi-morphface`](2025-mi-morphface.yaml) | method | Mi et al. | 2025 | MorphFace | 10 | 2 | 2 | 2 | 2 | 2 |  |  |
| [`2025-narayan-petalface`](2025-narayan-petalface.yaml) | method | Narayan et al. | 2025 | PETALface | 21 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2025-saadabadi-aroface`](2025-saadabadi-aroface.yaml) | method | Saadabadi et al. | 2025 | ARoFace | 10 |  |  |  |  |  | 5 | 5 |
| [`2025-sakhipov-proctoring`](2025-sakhipov-proctoring.yaml) | method | Sakhipov et al. | 2025 | intelligent proctoring system | 0 |  |  |  |  |  |  |  |
| [`2025-sarridis-demographic-bias`](2025-sarridis-demographic-bias.yaml) | comparative | Sarridis et al. | 2025 |  | 0 |  |  |  |  |  |  |  |
| [`2025-setyawan-facelivt`](2025-setyawan-facelivt.yaml) | method | Setyawan et al. | 2025 | FaceLiVT | 30 | 6 | 6 | 6 |  |  | 6 | 6 |
| [`2025-shahreza-face-adapter`](2025-shahreza-face-adapter.yaml) | method | Shahreza et al. | 2025 | Adapter to a face foundation model | 0 |  |  |  |  |  |  |  |
| [`2025-wang-lgaf`](2025-wang-lgaf.yaml) | method | Wang and Wei | 2025 | LGAF | 8 |  | 2 | 2 | 2 | 2 |  |  |
| [`2025-you-lvface`](2025-you-lvface.yaml) | method | You et al. | 2025 | LVFace | 8 |  |  |  |  |  | 4 | 4 |
| [`2025-yucer-survey`](2025-yucer-survey.yaml) | review | Yucer et al. | 2025 |  | 0 |  |  |  |  |  |  |  |
| [`2025-zhalgas-benchmark`](2025-zhalgas-benchmark.yaml) | comparative | Zhalgas et al. | 2025 |  | 16 | 4 |  | 4 | 4 | 4 |  |  |
| [`2025-zhou-dpa`](2025-zhou-dpa.yaml) | method | Zhou et al. | 2025 | Diverse Parameters Augmentation (DPA) | 0 |  |  |  |  |  |  |  |
| [`2025-zhuang-local-sliced-wasserstein`](2025-zhuang-local-sliced-wasserstein.yaml) | method | Zhuang et al. | 2025 | Local sliced-Wasserstein feature sets + nearest subspace | 0 |  |  |  |  |  |  |  |
| [`2026-abidi-survey`](2026-abidi-survey.yaml) | review | Abidi et al. | 2026 |  | 0 |  |  |  |  |  |  |  |
| [`2026-cai-lenslessface`](2026-cai-lenslessface.yaml) | method | Cai et al. | 2026 | LenslessFace | 0 |  |  |  |  |  |  |  |
| [`2026-dan-transface-plus-plus`](2026-dan-transface-plus-plus.yaml) | method | Dan et al. | 2026 | TransFace++ | 55 | 11 | 11 | 11 |  |  | 11 | 11 |
| [`2026-doan-ngo-qcface`](2026-doan-ngo-qcface.yaml) | method | Doan-Ngo et al. | 2026 | QCFace | 28 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2026-hannan-verlm`](2026-hannan-verlm.yaml) | method | Hannan et al. | 2026 | VerLM | 0 |  |  |  |  |  |  |  |
| [`2026-kim-survey`](2026-kim-survey.yaml) | review | Kim et al. | 2026 |  | 0 |  |  |  |  |  |  |  |
| [`2026-kotwal-fairness-review`](2026-kotwal-fairness-review.yaml) | review | Kotwal and Marcel | 2026 |  | 0 |  |  |  |  |  |  |  |
| [`2026-ozturk-mllm-fairness`](2026-ozturk-mllm-fairness.yaml) | comparative | Öztürk et al. | 2026 |  | 0 |  |  |  |  |  |  |  |
| [`2026-rubab-embedding-compatibility`](2026-rubab-embedding-compatibility.yaml) | comparative | Rubab et al. | 2026 |  | 0 |  |  |  |  |  |  |  |
| [`2026-wang-physical-attacks-survey`](2026-wang-physical-attacks-survey.yaml) | review | Wang et al. | 2026 |  | 0 |  |  |  |  |  |  |  |
| [`2026-wu-goldilocks`](2026-wu-goldilocks.yaml) | dataset | Wu et al. | 2026 |  | 75 | 15 | 15 | 15 | 15 | 15 |  |  |

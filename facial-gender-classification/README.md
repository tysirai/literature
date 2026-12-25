# Facial gender classification

Papers on gender classification from a face image, where a model predicts the gender label of the dataset (male or female), and the results they report: 52 works (43 method papers, 5 comparative studies, 3 dataset papers, 1 review) and 56 values (47 on Adience-Gender, 9 on FairFace-Gender). 18 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Two benchmarks and one metric are recorded: the accuracy of the gender classification on Adience (`Adience-Gender`) and on FairFace (`FairFace-Gender`), with `accuracy` in percent. The age groups of Adience are in the topic `facial-age-estimation`.

`protocol_stated` starts with two fixed sentences, here for Adience:

1. The split: `Five-fold cross-validation.` (the five subject-exclusive folds of the benchmark), `Other split.` or `Split not stated.`.
2. The training data: `Trained on Adience.` or `Not trained on Adience.`.

For FairFace the split is `Validation set.` (the validation set released with the dataset), `Other split.` or `Split not stated.`, and the training data is `Trained on FairFace.` or `Not trained on FairFace.`. Only the accuracy over the whole evaluation set is recorded.

The words of the paper follow: the pretraining data, the network, the version of the images. Two values are comparable only when the split and the training data agree.

Not recorded: other datasets (LFW, MORPH, UTKFace, IMDB-WIKI, CelebA), accuracies and error rates per group and fairness measures. A method paper has the values of its final models only, at most three; each result names its model in `method` when there are several.

The works are the most cited candidates of two abstract searches on arXiv (2026-12-25, citation counts of Semantic Scholar), and a list of known papers matched by their title on arXiv, so papers without an arXiv copy are missing. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | Adience-Gender | FairFace-Gender |
|---|---|---|---|---|---|---|---|
| [`2012-ng-survey`](2012-ng-survey.yaml) | review | Ng et al. | 2012 |  | 0 |  |  |
| [`2013-islam-gradient-direction-pattern`](2013-islam-gradient-direction-pattern.yaml) | method | Islam | 2013 | Gradient Direction Pattern (GDP) | 0 |  |  |
| [`2014-hassner-frontalization`](2014-hassner-frontalization.yaml) | method | Hassner et al. | 2014 | Face frontalization | 3 | 3 |  |
| [`2016-ozbulak-cnn-transferability`](2016-ozbulak-cnn-transferability.yaml) | comparative | Özbulak et al. | 2016 |  | 6 | 6 |  |
| [`2016-ranjan-hyperface`](2016-ranjan-hyperface.yaml) | method | Ranjan et al. | 2016 | HyperFace | 0 |  |  |
| [`2016-zhong-off-the-shelf-cnn`](2016-zhong-off-the-shelf-cnn.yaml) | method | Zhong et al. | 2016 | Off-the-shelf CNN features | 0 |  |  |
| [`2017-afifi-afif4`](2017-afifi-afif4.yaml) | method | Afifi and Abdelhamed | 2017 | AFIF4 | 1 | 1 |  |
| [`2017-arriaga-mini-xception`](2017-arriaga-mini-xception.yaml) | method | Arriaga et al. | 2017 | mini-Xception | 0 |  |  |
| [`2017-lapuschkin-age-gender-network-comparison`](2017-lapuschkin-age-gender-network-comparison.yaml) | comparative | Lapuschkin et al. | 2017 |  | 19 | 19 |  |
| [`2017-liao-ldnn-nine-patch`](2017-liao-ldnn-nine-patch.yaml) | method | Liao et al. | 2017 | LDNN nine-patch method | 1 | 1 |  |
| [`2017-ranjan-all-in-one`](2017-ranjan-all-in-one.yaml) | method | Ranjan et al. | 2017 | All-In-One Convolutional Neural Network | 0 |  |  |
| [`2017-ryu-inclusivefacenet`](2017-ryu-inclusivefacenet.yaml) | method | Ryu et al. | 2017 | InclusiveFaceNet | 0 |  |  |
| [`2017-steger-landmark-failure-detection`](2017-steger-landmark-failure-detection.yaml) | method | Steger et al. | 2017 | Failure detection for facial landmark detectors | 0 |  |  |
| [`2017-zhang-ror`](2017-zhang-ror.yaml) | method | Zhang et al. | 2017 | RoR | 3 | 3 |  |
| [`2018-ghojogh-fusion-gender`](2018-ghojogh-fusion-gender.yaml) | method | Ghojogh et al. | 2018 | Fusion-based gender recognition method | 0 |  |  |
| [`2018-hosseini-gf-cnn`](2018-hosseini-gf-cnn.yaml) | method | Hosseini et al. | 2018 | GF_CNN | 2 | 2 |  |
| [`2018-jha-hcnn`](2018-jha-hcnn.yaml) | method | Jha et al. | 2018 | HCNN | 0 |  |  |
| [`2018-kho-mga`](2018-kho-mga.yaml) | method | Kho | 2018 | Multi-expert Gender Classification on Age Group (MGA) | 2 | 2 |  |
| [`2018-lee-lmtcnn`](2018-lee-lmtcnn.yaml) | method | Lee et al. | 2018 | LMTCNN | 2 | 2 |  |
| [`2018-muthukumar-unequal-gender`](2018-muthukumar-unequal-gender.yaml) | comparative | Muthukumar et al. | 2018 |  | 0 |  |  |
| [`2018-rodriguez-warn`](2018-rodriguez-warn.yaml) | method | Rodríguez et al. | 2018 | WARN | 1 | 1 |  |
| [`2018-taherkhani-joint-attribute-identification`](2018-taherkhani-joint-attribute-identification.yaml) | method | Taherkhani et al. | 2018 | Deep joint facial attributes prediction and face identification model | 0 |  |  |
| [`2018-tian-nosspaces`](2018-tian-nosspaces.yaml) | method | Tian and Chen | 2018 | Joint learning in nearly orthogonal semantic spaces (NOSSpaces) | 0 |  |  |
| [`2019-adeli-br-net`](2019-adeli-br-net.yaml) | method | Adeli et al. | 2019 | BR-Net | 0 |  |  |
| [`2019-bhattacharyya-compass-lbp-ga`](2019-bhattacharyya-compass-lbp-ga.yaml) | method | Bhattacharyya et al. | 2019 | Compass LBP of facial regions with genetic algorithm fusion | 1 | 1 |  |
| [`2019-gurnani-saf-bage`](2019-gurnani-saf-bage.yaml) | method | Gurnani et al. | 2019 | SAF-BAGE | 1 | 1 |  |
| [`2019-karkkainen-fairface`](2019-karkkainen-fairface.yaml) | dataset | Kärkkäinen and Joo | 2019 |  | 0 |  |  |
| [`2019-kaushal-data-subset-selection`](2019-kaushal-data-subset-selection.yaml) | method | Kaushal et al. | 2019 | Data subset selection and active learning framework | 0 |  |  |
| [`2019-savchenko-multi-output-mobilenet`](2019-savchenko-multi-output-mobilenet.yaml) | method | Savchenko | 2019 | Multi-output MobileNet | 0 |  |  |
| [`2019-yaman-ear-profile-multimodal`](2019-yaman-ear-profile-multimodal.yaml) | method | Yaman et al. | 2019 | Multimodal multitask network on ear and profile face images | 0 |  |  |
| [`2020-fekri-ershad-mlbp-tanimoto-knn`](2020-fekri-ershad-mlbp-tanimoto-knn.yaml) | method | Fekri-Ershad | 2020 | Modified local binary patterns with Tani-Moto based nearest neighbor | 0 |  |  |
| [`2020-ijjina-wide-resnet-xception`](2020-ijjina-wide-resnet-xception.yaml) | method | Ijjina et al. | 2020 | WRN-16-8 and mini Xception framework | 0 |  |  |
| [`2020-rouhsedaghat-facehop`](2020-rouhsedaghat-facehop.yaml) | method | Rouhsedaghat et al. | 2020 | FaceHop | 0 |  |  |
| [`2021-hassanat-veiled-face-vgg19`](2021-hassanat-veiled-face-vgg19.yaml) | method | Hassanat et al. | 2021 | VGG19 deep features of veiled faces | 0 |  |  |
| [`2021-lahariya-ensemble-cnn`](2021-lahariya-ensemble-cnn.yaml) | method | Lahariya et al. | 2021 | Ensemble CNN | 0 |  |  |
| [`2021-pena-emotion-blinded`](2021-pena-emotion-blinded.yaml) | method | Pena et al. | 2021 | Emotion-blinded face representations | 0 |  |  |
| [`2021-sheoran-cnn-transfer-learning`](2021-sheoran-cnn-transfer-learning.yaml) | method | Sheoran et al. | 2021 | Custom CNN and transfer learning models | 0 |  |  |
| [`2022-georgescu-teacher-student-triplet`](2022-georgescu-teacher-student-triplet.yaml) | method | Georgescu et al. | 2022 | Teacher-student training with triplet loss | 0 |  |  |
| [`2022-modak-masked-face-reconstruction`](2022-modak-masked-face-reconstruction.yaml) | method | Modak et al. | 2022 | Deep learning framework to reconstruct a face under a mask, with a gender classification module | 0 |  |  |
| [`2023-kuprashevich-mivolo`](2023-kuprashevich-mivolo.yaml) | method | Kuprashevich and Tolstykh | 2023 | MiVOLO | 2 | 1 | 1 |
| [`2023-pourmirzaei-hmtl`](2023-pourmirzaei-hmtl.yaml) | method | Pourmirzaei et al. | 2023 | Hybrid Multi-Task Learning (HMTL) | 3 |  | 3 |
| [`2024-jaiswal-farface`](2024-jaiswal-farface.yaml) | dataset | Jaiswal et al. | 2024 |  | 3 |  | 3 |
| [`2024-kuprashevich-beyond-specialization`](2024-kuprashevich-beyond-specialization.yaml) | comparative | Kuprashevich et al. | 2024 |  | 4 | 3 | 1 |
| [`2024-narayan-facexformer`](2024-narayan-facexformer.yaml) | method | Narayan et al. | 2024 | FaceXFormer | 1 |  | 1 |
| [`2024-qin-faceptor`](2024-qin-faceptor.yaml) | method | Qin et al. | 2024 | Faceptor | 0 |  |  |
| [`2024-qin-swinface`](2024-qin-swinface.yaml) | method | Qin et al. | 2024 | SwinFace | 0 |  |  |
| [`2024-rabea-identiface`](2024-rabea-identiface.yaml) | method | Rabea et al. | 2024 | IdentiFace | 0 |  |  |
| [`2024-singh-vit-hseq`](2024-singh-vit-hseq.yaml) | method | Singh and Singh | 2024 | ViT-hSeq | 1 | 1 |  |
| [`2025-haffar-mtf`](2025-haffar-mtf.yaml) | dataset | Haffar et al. | 2025 |  | 0 |  |  |
| [`2025-jaiswal-disparity-accuracy`](2025-jaiswal-disparity-accuracy.yaml) | comparative | Jaiswal et al. | 2025 |  | 0 |  |  |
| [`2025-zaman-age-gender-cnn`](2025-zaman-age-gender-cnn.yaml) | method | Zaman and Ahmed | 2025 | custom CNN for age and gender | 0 |  |  |
| [`2026-serna-multi-level-bias-analysis`](2026-serna-multi-level-bias-analysis.yaml) | method | Serna et al. | 2026 | SpaceBias, ActivationBias and WeightBias | 0 |  |  |

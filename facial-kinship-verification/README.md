# Kinship verification from faces

Papers on kinship verification from faces, where a model decides from the face images or videos of two people (or of a child and two parents) whether they are biologically related, and the results they report: 53 works (43 method papers, 4 comparative studies, 2 dataset papers, 3 reviews, 1 thesis) and 594 values (219 on KinFaceW-I, 218 on KinFaceW-II, 65 on TSKinFace, 17 on Cornell-KinFace, 19 on UB-KinFace, 56 on FIW). 43 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Six datasets and one metric are recorded: `accuracy`, the verification accuracy in percent. The first words of `protocol_stated` say which relation or part a value is on.

1. `KinFaceW-I` and `KinFaceW-II`: `F-S.` (father and son), `F-D.` (father and daughter), `M-S.` (mother and son), `M-D.` (mother and daughter) and `Mean.`. The next words are the setting: `Image-restricted.`, `Image-unrestricted.`, `Unsupervised.` or `Setting not stated.`.
2. `TSKinFace`: the same four relations, `FM-S.` and `FM-D.` (the two parents with a son or a daughter) and `Mean.`.
3. `Cornell-KinFace`: `All pairs.`.
4. `UB-KinFace`: `Set 1.` (child and young parent), `Set 2.` (child and old parent) and `Mean.`, the mean that the paper prints over the two sets or over the relations it splits the dataset into (the words after it say which).
5. `FIW` (Families in the Wild, the data of the RFIW challenges): `Average.`, the average verification accuracy over the relation types, then the edition or split as the paper names it.

A `Mean.` or an `Average.` is recorded only when the paper prints it; no mean is computed here. Two values are comparable only when the relation, the setting and the folds or the edition agree.

Not recorded: the accuracy per relation type on FIW, the tri-subject, retrieval and family classification tracks of the challenges, cross-dataset tests, other datasets, AUC, EER and curves, human performance, kinship face synthesis and kinship from other signals than the face. A method paper has the values of its final models only; when it has several, each result names its model in `method`.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-25) that have an open full text; many works of the field, among them several of the most cited, have none and are not in the table yet. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | KinFaceW-I | KinFaceW-II | TSKinFace | Cornell-KinFace | UB-KinFace | FIW |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [`2013-dibeklioglu-expression-dynamics`](2013-dibeklioglu-expression-dynamics.yaml) | method | Dibeklioglu et al. | 2013 | Facial expression dynamics and spatio-temporal appearance features | 0 |  |  |  |  |  |  |
| [`2015-lu-fg2015-evaluation`](2015-lu-fg2015-evaluation.yaml) | comparative | Lu et al. | 2015 |  | 130 | 65 | 65 |  |  |  |  |
| [`2015-qin-rsbm`](2015-qin-rsbm.yaml) | method | Qin et al. | 2015 | RSBM | 17 | 5 | 5 | 7 |  |  |  |
| [`2016-robinson-fiw`](2016-robinson-fiw.yaml) | dataset | Robinson et al. | 2016 |  | 4 |  |  |  |  |  | 4 |
| [`2017-boutellaa-deep-shallow`](2017-boutellaa-deep-shallow.yaml) | method | Boutellaa et al. | 2017 | Deep+Shallow | 0 |  |  |  |  |  |  |
| [`2017-dibeklioglu-visual-transformation`](2017-dibeklioglu-visual-transformation.yaml) | method | Dibeklioglu | 2017 | Visual transformation aided contrastive learning | 2 | 1 | 1 |  |  |  |  |
| [`2017-kohli-kvrl-fcdbn`](2017-kohli-kvrl-fcdbn.yaml) | method | Kohli et al. | 2017 | KVRL-fcDBN | 11 | 4 | 4 |  | 1 | 2 |  |
| [`2018-dahan-selfkin`](2018-dahan-selfkin.yaml) | method | Dahan and Keller | 2018 | SelfKin | 2 |  |  |  |  |  | 2 |
| [`2018-georgopoulos-aging-kinship-survey`](2018-georgopoulos-aging-kinship-survey.yaml) | review | Georgopoulos et al. | 2018 |  | 0 |  |  |  |  |  |  |
| [`2019-chergui-resnet-fusion`](2019-chergui-resnet-fusion.yaml) | method | Chergui et al. | 2019 | ResNet-(18+50+101) pair features with Ttest selection and SVM | 12 | 5 | 5 |  | 1 | 1 |  |
| [`2019-dawson-from-same-photo`](2019-dawson-from-same-photo.yaml) | comparative | Dawson et al. | 2019 |  | 11 | 4 | 4 | 2 | 1 |  |  |
| [`2019-kohli-smnae`](2019-kohli-smnae.yaml) | method | Kohli et al. | 2019 | SMNAE | 1 |  |  |  | 1 |  |  |
| [`2019-wei-asml`](2019-wei-asml.yaml) | method | Wei et al. | 2019 | ASML | 20 | 10 | 10 |  |  |  |  |
| [`2019-zhang-appearance-shape`](2019-zhang-appearance-shape.yaml) | method | Zhang et al. | 2019 | Appearance and shape based deep learning pipeline | 5 | 5 |  |  |  |  |  |
| [`2020-chergui-vgg-face-fisher-score`](2020-chergui-vgg-face-fisher-score.yaml) | method | Chergui et al. | 2020 | VGG-Face features with Fisher score selection and SVM | 12 | 5 | 5 |  | 1 | 1 |  |
| [`2020-dahan-unified-multi-task`](2020-dahan-unified-multi-task.yaml) | method | Dahan and Keller | 2020 | Unified multi-task kin verification | 4 |  |  |  |  |  | 4 |
| [`2020-hormann-multi-task-comparator`](2020-hormann-multi-task-comparator.yaml) | method | Hormann et al. | 2020 | Multi-task kinship comparator | 1 |  |  |  |  |  | 1 |
| [`2020-laiadi-msida-wccn`](2020-laiadi-msida-wccn.yaml) | method | Laiadi et al. | 2020 | MSIDA+WCCN | 10 | 5 | 5 |  |  |  |  |
| [`2020-li-gkr`](2020-li-gkr.yaml) | method | Li et al. | 2020 | GKR | 10 | 5 | 5 |  |  |  |  |
| [`2020-luo-symmetric-network`](2020-luo-symmetric-network.yaml) | method | Luo et al. | 2020 | Binary classification with a symmetric network | 1 |  |  |  |  |  | 1 |
| [`2020-nguyen-facenet-vgg-face`](2020-nguyen-facenet-vgg-face.yaml) | method | Nguyen et al. | 2020 | FaceNet+VGG-Face | 1 |  |  |  |  |  | 1 |
| [`2020-ricanek-spotlight`](2020-ricanek-spotlight.yaml) | review | Ricanek | 2020 |  | 0 |  |  |  |  |  |  |
| [`2020-robinson-rfiw-4th-edition`](2020-robinson-rfiw-4th-edition.yaml) | comparative | Robinson et al. | 2020 |  | 5 |  |  |  |  |  | 5 |
| [`2020-shadrikov-arcface-finetune`](2020-shadrikov-arcface-finetune.yaml) | method | Shadrikov | 2020 | Fine-tuned ArcFace with RetinaFace registration | 1 |  |  |  |  |  | 1 |
| [`2020-wang-jlnet`](2020-wang-jlnet.yaml) | method | Wang et al. | 2020 | JLNet | 0 |  |  |  |  |  |  |
| [`2020-yu-deep-fusion-siamese`](2020-yu-deep-fusion-siamese.yaml) | method | Yu et al. | 2020 | Deep siamese network with jury system | 2 |  |  |  |  |  | 2 |
| [`2020-yu-siamese-retrieval`](2020-yu-siamese-retrieval.yaml) | method | Yu et al. | 2020 | Siamese neural network with ranking | 0 |  |  |  |  |  |  |
| [`2021-dong-cfil`](2021-dong-cfil.yaml) | method | Dong et al. | 2021 | CFIL | 24 | 10 | 10 |  |  | 2 | 2 |
| [`2021-dong-dcml`](2021-dong-dcml.yaml) | method | Dong et al. | 2021 | DCML | 17 | 5 | 5 | 5 |  | 1 | 1 |
| [`2021-li-dsmm`](2021-li-dsmm.yaml) | method | Li et al. | 2021 | DSMM | 16 | 5 | 5 | 5 | 1 |  |  |
| [`2021-li-h-rgn`](2021-li-h-rgn.yaml) | method | Li et al. | 2021 | H-RGN | 80 | 20 | 20 | 36 | 4 |  |  |
| [`2021-robinson-automatic-face-understanding`](2021-robinson-automatic-face-understanding.yaml) | thesis | Robinson | 2021 |  | 12 |  |  |  |  |  | 12 |
| [`2021-robinson-rfiw2021`](2021-robinson-rfiw2021.yaml) | comparative | Robinson et al. | 2021 |  | 9 |  |  |  |  |  | 9 |
| [`2021-robinson-survey`](2021-robinson-survey.yaml) | review | Robinson et al. | 2021 |  | 0 |  |  |  |  |  |  |
| [`2022-li-aclmha-fml`](2022-li-aclmha-fml.yaml) | method | Li et al. | 2022 | ACLMHA and FML | 1 |  |  |  |  |  | 1 |
| [`2022-robinson-fiw-mm`](2022-robinson-fiw-mm.yaml) | dataset | Robinson et al. | 2022 |  | 0 |  |  |  |  |  |  |
| [`2022-teng-pvt-cnn-ensemble`](2022-teng-pvt-cnn-ensemble.yaml) | method | Teng et al. | 2022 | PVT and CNN ensemble | 0 |  |  |  |  |  |  |
| [`2023-aliradi-color-ms-bsif`](2023-aliradi-color-ms-bsif.yaml) | method | Aliradi et al. | 2023 | Color MS-BSIF Learning | 1 |  |  |  | 1 |  |  |
| [`2023-belabbaci-msr-lpq-vgg16`](2023-belabbaci-msr-lpq-vgg16.yaml) | method | Belabbaci et al. | 2023 | MSR with LPQ and VGG16 score fusion | 9 |  |  | 5 | 1 | 3 |  |
| [`2023-bendib-supervised-contrastive-learning`](2023-bendib-supervised-contrastive-learning.yaml) | method | Bendib | 2023 | Supervised contrastive learning with feature fusion | 2 |  |  |  |  |  | 2 |
| [`2023-chouchane-hist-gabor-txqda`](2023-chouchane-hist-gabor-txqda.yaml) | method | chouchane et al. | 2023 | Retinex filter and elliptical mask preprocessing with Hist-Gabor wavelets and TXQDA | 1 |  |  |  | 1 |  |  |
| [`2023-maggu-knowfuse-sadl`](2023-maggu-knowfuse-sadl.yaml) | method | Maggu | 2023 | knowfuse-SADL | 3 |  |  |  | 3 |  |  |
| [`2023-ouanas-bsif-vgg16-fusion`](2023-ouanas-bsif-vgg16-fusion.yaml) | method | Ouanas et al. | 2023 | LR fusion of BSIF and VGG16 features with TXQDA and WCCN | 9 |  |  | 5 | 1 | 3 |  |
| [`2023-peng-kfc`](2023-peng-kfc.yaml) | method | Peng et al. | 2023 | KFC | 6 |  |  |  |  | 6 |  |
| [`2023-rachmadi-dual-cnn-pan`](2023-rachmadi-dual-cnn-pan.yaml) | method | Rachmadi et al. | 2023 | Dual CNN classifier with pyramid attention network | 4 |  |  |  |  |  | 4 |
| [`2023-su-facornet`](2023-su-facornet.yaml) | method | Su et al. | 2023 | FaCoRNet | 12 | 5 | 5 |  |  |  | 2 |
| [`2023-wu-1dcnn-attention`](2023-wu-1dcnn-attention.yaml) | method | Wu et al. | 2023 | 1DCNN-Attention | 0 |  |  |  |  |  |  |
| [`2024-xu-asc`](2024-xu-asc.yaml) | method | Xu et al. | 2024 | Angular Scaling Calibration (ASC) | 30 | 15 | 15 |  |  |  |  |
| [`2025-dabas-dsunet`](2025-dabas-dsunet.yaml) | method | Dabas et al. | 2025 | DSUNet | 20 | 10 | 10 |  |  |  |  |
| [`2025-dahan-extended-contrastive-learning`](2025-dahan-extended-contrastive-learning.yaml) | method | Dahan and Keller | 2025 | Extended contrastive projection and pair sampling | 2 |  |  |  |  |  | 2 |
| [`2025-nazari-fnn`](2025-nazari-fnn.yaml) | method | Nazari et al. | 2025 | Forest Neural Network (FNN) | 14 | 5 | 9 |  |  |  |  |
| [`2025-qin-ccmtl`](2025-qin-ccmtl.yaml) | method | Qin et al. | 2025 | CCMTL | 20 | 10 | 10 |  |  |  |  |
| [`2026-nazari-ra-gan`](2026-nazari-ra-gan.yaml) | method | Nazari et al. | 2026 | RA-GAN | 40 | 20 | 20 |  |  |  |  |

# Pain estimation from faces

Papers on the estimation of pain from the face (an image or a video), and the results they report: 61 works (49 method papers, 4 comparative studies, 1 dataset paper, 6 reviews, 1 thesis) and 13 values (9 on UNBC-McMaster, 4 on BioVid-A). 9 works have values; the others are on the task and report only on other datasets, on other measures or on a reduced pain scale, which their notes name. No value is checked by a person yet.

Two test sets are recorded: `UNBC-McMaster` (the UNBC-McMaster Shoulder Pain Expression Archive, with a pain score per frame, PSPI, from 0 to 15) and `BioVid-A` (Part A of the BioVid Heat Pain Database, with a baseline and four levels of heat pain).

1. On `UNBC-McMaster` only the estimation of the PSPI score of each frame on its full scale is recorded: `mae`, `mse` and `rmse` are the mean absolute, mean squared and root mean squared error in points of the scale (lower is better), `pcc` is the Pearson correlation coefficient (higher is better). A value is recorded under the name the paper prints; no root or square is taken.
2. On `BioVid-A` only the `accuracy` in percent of the two classes baseline and highest pain level, from the face video alone, is recorded.
3. The first words of `protocol_stated` are `Leave one subject out. `, `Folds. ` (cross validation with several subjects per fold), `Other split. ` or `Split not stated. `. The rest gives the subjects, the frames and the pretraining, as far as the paper states them.

Values with different first words are not comparable.

Not recorded: on UNBC-McMaster the detection of pain against no pain (accuracy, F1, area under the curve), every value on a PSPI scale reduced to fewer levels or normalized, the intraclass correlation and the scores of a whole sequence (VAS, OPI); on BioVid the other pairs of levels, the five classes, the errors of a regression, the biosignals and their fusion with the video, and the other parts; MIntPAIN, EmoPain, X-ITE, the AI4Pain challenge data, the neonatal sets, clinical data of the authors and other datasets; ablation rows and rows of other methods that a paper takes from their papers.

Open points.

1. Few works have a value. Most papers on UNBC-McMaster report the detection of pain against no pain or reduce the PSPI scale to four to six levels, and these values are not comparable with the full scale. A later round can add the binary detection as a second setting.
2. The two dataset papers and most works before 2016 have no open copy and are missing. The title search ran on Crossref and arXiv (the usual index was not reachable on that day), the open copies were found through Semantic Scholar, and 49 copies of publishers could not be downloaded. A second search pass can add works.
3. Two recorded models on BioVid take a thermal or depth video generated from the colour video beside the colour video; their notes say so.
4. One paper on BioVid does not name the part; its numbers of subjects and samples are the ones of Part A, and its note says so.
5. The papers of this topic were read by a smaller model than the ones of the first topics; the values were compared with the text of the papers by a script, and the doubtful tables were read again.

The works are the candidates of a title search (Crossref and arXiv, 2026-12-26) with an open copy, which was read and can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | UNBC-McMaster | BioVid-A |
|---|---|---|---|---|---|---|---|
| [`2016-ruiz-mi-dorf`](2016-ruiz-mi-dorf.yaml) | method | Ruiz et al. | 2016 | MI-DORF | 0 |  |  |
| [`2016-zhou-rcnn-regression`](2016-zhou-rcnn-regression.yaml) | method | Zhou et al. | 2016 | RCNN regression | 2 | 2 |  |
| [`2017-chen-clustered-mcil`](2017-chen-clustered-mcil.yaml) | method | Chen et al. | 2017 | Clustered-MCIL | 0 |  |  |
| [`2017-egede-fused-features`](2017-egede-fused-features.yaml) | method | Egede et al. | 2017 | Fused deep learned and hand-crafted features | 2 | 2 |  |
| [`2017-liu-deepfacelift`](2017-liu-deepfacelift.yaml) | method | Liu et al. | 2017 | DeepFaceLIFT | 0 |  |  |
| [`2017-lopez-martinez-mt-nn`](2017-lopez-martinez-mt-nn.yaml) | method | Lopez-Martinez et al. | 2017 | MT-NN | 0 |  |  |
| [`2017-martinez-prnn-hcrf`](2017-martinez-prnn-hcrf.yaml) | method | Martinez et al. | 2017 | pRNN-HCRF | 0 |  |  |
| [`2017-wang-regularized-deep-regressor`](2017-wang-regularized-deep-regressor.yaml) | method | Wang et al. | 2017 | Regularized deep regressor | 0 |  |  |
| [`2018-chen-automated-pain-review`](2018-chen-automated-pain-review.yaml) | review | Chen et al. | 2018 |  | 0 |  |  |
| [`2018-dawes-review`](2018-dawes-review.yaml) | review | Dawes et al. | 2018 |  | 0 |  |  |
| [`2018-ramkumar-aam-anfis`](2018-ramkumar-aam-anfis.yaml) | method | G and E | 2018 | AAM features with ANFIS classifier | 0 |  |  |
| [`2018-tavakolian-deep-spatiotemporal-representation`](2018-tavakolian-deep-spatiotemporal-representation.yaml) | method | Tavakolian and Hadid | 2018 | Deep spatiotemporal representation with parallel 3D convolutions | 2 | 2 |  |
| [`2018-wang-c3d-dfgs-hog-two-level-svrs`](2018-wang-c3d-dfgs-hog-two-level-svrs.yaml) | method | WANG and SUN | 2018 | C3D+DFGS+HOG two-level SVRs | 2 | 2 |  |
| [`2018-zamzmi-vgg-face-transfer-learning`](2018-zamzmi-vgg-face-transfer-learning.yaml) | method | Zamzmi et al. | 2018 | VGG-Face transfer learning pipeline | 0 |  |  |
| [`2018-zhi-dynamic-facial-fusion`](2018-zhi-dynamic-facial-fusion.yaml) | method | Zhi et al. | 2018 | Dynamic pain facial expression representation and fusion | 0 |  |  |
| [`2019-praveen-deep-wsda`](2019-praveen-deep-wsda.yaml) | method | Praveen et al. | 2019 | Deep WSDA | 0 |  |  |
| [`2020-bargshady-edlm`](2020-bargshady-edlm.yaml) | method | Bargshady et al. | 2020 | EDLM | 0 |  |  |
| [`2020-egede-emopain-challenge`](2020-egede-emopain-challenge.yaml) | comparative | Egede et al. | 2020 |  | 0 |  |  |
| [`2020-lee-deepfacelift-mil`](2020-lee-deepfacelift-mil.yaml) | method | Lee et al. | 2020 | DeepFaceLIFT with multiple instance learning | 0 |  |  |
| [`2020-praveen-wsda-or`](2020-praveen-wsda-or.yaml) | method | Praveen et al. | 2020 | WSDA-OR | 0 |  |  |
| [`2020-szczapa-gram-matrix-trajectories`](2020-szczapa-gram-matrix-trajectories.yaml) | method | Szczapa et al. | 2020 | Gram matrix trajectory SVR | 0 |  |  |
| [`2020-xin-spatial-transformation-attention-cnn`](2020-xin-spatial-transformation-attention-cnn.yaml) | method | Xin et al. | 2020 | spatial transformation and attention CNN | 0 |  |  |
| [`2021-karamitsos-modified-cnn`](2021-karamitsos-modified-cnn.yaml) | method | Karamitsos et al. | 2021 | Modified CNN | 0 |  |  |
| [`2021-morabit-cnn-comparison`](2021-morabit-cnn-comparison.yaml) | comparative | Morabit et al. | 2021 |  | 0 |  |  |
| [`2021-othman-rfc-mnv2-two-cnns`](2021-othman-rfc-mnv2-two-cnns.yaml) | method | Othman et al. | 2021 | RFc, MNV2 and Two-CNNs | 0 |  |  |
| [`2021-rudovic-pfdl`](2021-rudovic-pfdl.yaml) | method | Rudovic et al. | 2021 | PFDL | 0 |  |  |
| [`2021-salekin-multimodal-spatio-temporal`](2021-salekin-multimodal-spatio-temporal.yaml) | method | Salekin et al. | 2021 | Multimodal spatio-temporal approach | 0 |  |  |
| [`2021-yang-rstan`](2021-yang-rstan.yaml) | method | Yang et al. | 2021 | rSTAN | 1 |  | 1 |
| [`2022-alghamdi-feapas`](2022-alghamdi-feapas.yaml) | method | Alghamdi and Alaghband | 2022 | FEAPAS | 0 |  |  |
| [`2022-fiorentini-vit-vivit`](2022-fiorentini-vit-vivit.yaml) | method | Fiorentini et al. | 2022 | ViT and ViViT | 0 |  |  |
| [`2022-morabit-deit-pnp`](2022-morabit-deit-pnp.yaml) | method | Morabit and Rivenq | 2022 | Deit-PNP | 0 |  |  |
| [`2022-rodriguez-deep-pain`](2022-rodriguez-deep-pain.yaml) | method | Rodriguez et al. | 2022 | Deep Pain | 0 |  |  |
| [`2022-szczapa-trajectory-analysis-psd-manifold`](2022-szczapa-trajectory-analysis-psd-manifold.yaml) | method | Szczapa et al. | 2022 | Trajectory analysis in the manifold of fixed rank positive semi-definite matrices | 0 |  |  |
| [`2022-ye-parallel-cnns-regional-attention`](2022-ye-parallel-cnns-regional-attention.yaml) | method | Ye et al. | 2022 | Parallel CNNs with regional attention | 0 |  |  |
| [`2022-zarghami-resnext-sedation`](2022-zarghami-resnext-sedation.yaml) | method | Zarghami et al. | 2022 | ResNeXt fine-tuned on the sedation dataset | 0 |  |  |
| [`2023-alghamdi-safepa`](2023-alghamdi-safepa.yaml) | method | Alghamdi and Alaghband | 2023 | SAFEPA | 0 |  |  |
| [`2023-gkikas-full-transformer-based-framework`](2023-gkikas-full-transformer-based-framework.yaml) | method | Gkikas and Tsiknakis | 2023 | Full transformer-based framework | 1 |  | 1 |
| [`2023-othman-eda-facial-expression`](2023-othman-eda-facial-expression.yaml) | method | Othman et al. | 2023 | Automated electrodermal activity and facial expression analysis | 0 |  |  |
| [`2023-sario-ai-pain-review`](2023-sario-ai-pain-review.yaml) | review | Sario et al. | 2023 |  | 0 |  |  |
| [`2024-aoun-review-automatic`](2024-aoun-review-automatic.yaml) | review | Aoun | 2024 |  | 0 |  |  |
| [`2024-cao-pain-recognition`](2024-cao-pain-recognition.yaml) | review | Cao et al. | 2024 |  | 0 |  |  |
| [`2024-gkikas-twins-painvit`](2024-gkikas-twins-painvit.yaml) | method | Gkikas and Tsiknakis | 2024 | Twins-PainViT | 0 |  |  |
| [`2024-gkikas-vision-mlp`](2024-gkikas-vision-mlp.yaml) | method | Gkikas and Tsiknakis | 2024 | Vision-MLP | 1 |  | 1 |
| [`2024-nasimzada-synthetic-head-videos`](2024-nasimzada-synthetic-head-videos.yaml) | dataset | Nasimzada et al. | 2024 |  | 0 |  |  |
| [`2024-nguyen-transformer-leveraged-mae`](2024-nguyen-transformer-leveraged-mae.yaml) | method | Nguyen et al. | 2024 | Transformer with Leveraged Masked Autoencoder | 0 |  |  |
| [`2024-prajod-heat-features-transfer`](2024-prajod-heat-features-transfer.yaml) | method | Prajod et al. | 2024 | BioVid heat pain CNN feature extractor with LSTM | 0 |  |  |
| [`2024-prajod-heat-pain-features`](2024-prajod-heat-pain-features.yaml) | method | Prajod et al. | 2024 | heat pain CNN features with ANN and LSTM | 0 |  |  |
| [`2024-sabater-garriz-cerebral-palsy-networks`](2024-sabater-garriz-cerebral-palsy-networks.yaml) | comparative | Sabater-Gárriz et al. | 2024 |  | 0 |  |  |
| [`2025-bishay-painnet`](2025-bishay-painnet.yaml) | method | Bishay et al. | 2025 | PainNet | 0 |  |  |
| [`2025-cascella-facial-expression-review`](2025-cascella-facial-expression-review.yaml) | review | Cascella et al. | 2025 |  | 0 |  |  |
| [`2025-chaisiriprasert-weighted-pain-level-estimation`](2025-chaisiriprasert-weighted-pain-level-estimation.yaml) | method | Chaisiriprasert and Patchsuwan | 2025 | Weighted pain level estimation (PLEw) | 0 |  |  |
| [`2025-gkikas-pain-assessment`](2025-gkikas-pain-assessment.yaml) | thesis | Gkikas | 2025 |  | 0 |  |  |
| [`2025-gkikas-painformer`](2025-gkikas-painformer.yaml) | method | Gkikas et al. | 2025 | PainFormer | 1 |  | 1 |
| [`2025-green-gender-fairness`](2025-green-gender-fairness.yaml) | comparative | Green et al. | 2025 |  | 0 |  |  |
| [`2025-lin-vitpain`](2025-lin-vitpain.yaml) | method | Lin et al. | 2025 | ViTPain | 1 | 1 |  |
| [`2025-ridouan-convnext-lstm-stgcn-lstm`](2025-ridouan-convnext-lstm-stgcn-lstm.yaml) | method | Ridouan et al. | 2025 | ConvNeXt-LSTM and STGCN-LSTM | 0 |  |  |
| [`2025-wang-graphau-pain`](2025-wang-graphau-pain.yaml) | method | Wang et al. | 2025 | GraphAU-Pain | 0 |  |  |
| [`2026-bi-remix-mae`](2026-bi-remix-mae.yaml) | method | Bi et al. | 2026 | ReMiX-MAE | 0 |  |  |
| [`2026-dhamaniya-rppg-based-neonatal-pain-detection`](2026-dhamaniya-rppg-based-neonatal-pain-detection.yaml) | method | Dhamaniya et al. | 2026 | rPPG-based neonatal pain detection | 0 |  |  |
| [`2026-gkikas-reface`](2026-gkikas-reface.yaml) | method | Gkikas et al. | 2026 | ReFace | 0 |  |  |
| [`2026-gkikas-unified-tokenization`](2026-gkikas-unified-tokenization.yaml) | method | Gkikas et al. | 2026 | Unified tokenization framework | 0 |  |  |

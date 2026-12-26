# Facial beauty prediction

Papers on the prediction of the beauty score of a face from its image, and the results they report: 27 works (23 method papers, 1 comparative study, 2 dataset papers, 1 review) and 133 values (92 on SCUT-FBP5500, 41 on SCUT-FBP). 18 works have values; the others are on the task and report only on other datasets or on other measures, which their notes name. No value is checked by a person yet.

Two test sets are recorded: `SCUT-FBP5500` (5,500 faces) and the older `SCUT-FBP` (500 faces). Both have a mean score per face on a scale of 1 to 5.

1. `pcc` is the Pearson correlation coefficient between the predicted and the rated scores, between -1 and 1; higher is better.
2. `mae` and `rmse` are the mean absolute error and the root mean squared error of the score, in points of the scale of 1 to 5; lower is better.
3. The first words of `protocol_stated` are `Five folds. ` (the paper says five-fold cross validation), `Split 60/40. ` (60% of the images for training, 40% for testing), `Ten folds. `, `Other split. ` (any other stated split, such as 80/20 or one fold of the five) or `Split not stated. `. The rest gives the numbers of images and the pretraining, as far as the paper states them.

Values with different first words are not comparable.

Not recorded: values on a part of a dataset (one gender or one ethnic group), the values of single folds, classification accuracy, the Spearman correlation, the mean squared error and errors on a rescaled score, the personal preference benchmarks (PFBP), HotOrNot, MEBeauty, LSAFBD, the Chicago Face Database, private data and other datasets, ablation rows and rows of other methods that a paper takes from their papers. A method paper has the values of its final models only; when it has several, each result names its model.

Open points.

1. The topic is small: the title search ran on Crossref and arXiv (the usual index was not reachable on that day), the open copies were found through Semantic Scholar, and 59 copies of publishers could not be downloaded. A second search pass can add works.
2. Many recent papers report one fold of the five-fold split or do not say whether the value is the mean of the folds; these have `Other split. ` or `Split not stated. `.
3. The two dataset papers have the values of their baseline models; Table VI of the SCUT-FBP5500 paper prints a Pearson correlation of 0.8065 for one support vector regression, above the other values of that table, and it is recorded as printed.
4. One article is listed as retracted by its journal; it has a file and no values.
5. The papers of this topic were read by a smaller model than the ones of the first topics; the values were compared with the text of the papers by a script, and the doubtful tables were read again.

The works are the candidates of a title search (Crossref and arXiv, 2026-12-26) with an open copy, which was read and can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | SCUT-FBP5500 | SCUT-FBP |
|---|---|---|---|---|---|---|---|
| [`2006-gunes-assessing-facial`](2006-gunes-assessing-facial.yaml) | method | Gunes and Piccardi | 2006 | C4.5 tree-based classifier | 0 |  |  |
| [`2015-xie-scut-fbp`](2015-xie-scut-fbp.yaml) | dataset | Xie et al. | 2015 |  | 31 |  | 31 |
| [`2018-fan-resnet-50-with-ldl`](2018-fan-resnet-50-with-ldl.yaml) | method | Fan et al. | 2018 | ResNet-50 with LDL | 1 |  | 1 |
| [`2018-liang-scut-fbp5500`](2018-liang-scut-fbp5500.yaml) | dataset | Liang et al. | 2018 |  | 39 | 39 |  |
| [`2018-xu-transcnn`](2018-xu-transcnn.yaml) | method | Xu et al. | 2018 | TransCNN | 3 |  | 3 |
| [`2021-danner-aestheticnet`](2021-danner-aestheticnet.yaml) | method | Danner et al. | 2021 | AestheticNet | 0 |  |  |
| [`2022-dornaika-msmfme`](2022-dornaika-msmfme.yaml) | method | Dornaika and Moujahid | 2022 | Multi Similarity Metric Fusion Manifold Embedding (MSMFME) | 3 | 3 |  |
| [`2023-boukhari-en-cnn`](2023-boukhari-en-cnn.yaml) | method | Boukhari et al. | 2023 | EN-CNN | 3 | 3 |  |
| [`2023-gan-adashare-aff`](2023-gan-adashare-aff.yaml) | method | Gan et al. | 2023 | Multi-task learning with adaptive sharing policy and attentional feature fusion | 0 |  |  |
| [`2023-gan-er-bls`](2023-gan-er-bls.yaml) | method | Gan et al. | 2023 | ER-BLS | 0 |  |  |
| [`2023-lin-metafbp`](2023-lin-metafbp.yaml) | method | Lin et al. | 2023 | MetaFBP | 0 |  |  |
| [`2023-saeed-ensemble-dcnns-based-regression-model`](2023-saeed-ensemble-dcnns-based-regression-model.yaml) | method | Saeed et al. | 2023 | Ensemble DCNNs-based regression model | 6 | 3 | 3 |
| [`2023-yang-attention-mechanism-transfer-learning`](2023-yang-attention-mechanism-transfer-learning.yaml) | method | Yang et al. | 2023 | Attention mechanism model with transfer learning | 0 |  |  |
| [`2024-bae-anchor-net`](2024-bae-anchor-net.yaml) | method | Bae et al. | 2024 | Anchor-Net | 15 | 15 |  |
| [`2024-liang-uol`](2024-liang-uol.yaml) | method | Liang et al. | 2024 | UOL | 3 | 3 |  |
| [`2024-lu-colour-framework`](2024-lu-colour-framework.yaml) | method | Lu et al. | 2024 | Analytic framework for modelling facial attractiveness from colour characteristics | 0 |  |  |
| [`2025-boukhari-diff-fbp`](2025-boukhari-diff-fbp.yaml) | method | Boukhari and chemsa | 2025 | Diff-FBP | 2 | 2 |  |
| [`2025-boukhari-fairvit-gan`](2025-boukhari-fairvit-gan.yaml) | method | Boukhari | 2025 | FairViT-GAN | 3 | 3 |  |
| [`2025-boukhari-mamba-cnn`](2025-boukhari-mamba-cnn.yaml) | method | Boukhari | 2025 | Mamba-CNN | 3 | 3 |  |
| [`2025-boukhari-md-net`](2025-boukhari-md-net.yaml) | method | Boukhari | 2025 | MD-Net | 3 | 3 |  |
| [`2025-boukhari-sit`](2025-boukhari-sit.yaml) | method | Boukhari | 2025 | Scale-Interaction Transformer (SIT) | 3 | 3 |  |
| [`2025-boukhari-vm-beautynet`](2025-boukhari-vm-beautynet.yaml) | method | Boukhari | 2025 | VM-BeautyNet | 3 | 3 |  |
| [`2025-hamel-analysis-bias`](2025-hamel-analysis-bias.yaml) | comparative | Hamel and Busch | 2025 |  | 0 |  |  |
| [`2025-ibrahem-comprehensive-review`](2025-ibrahem-comprehensive-review.yaml) | review | Ibrahem and Abdulazeez | 2025 |  | 0 |  |  |
| [`2025-liu-dual-label-distribution`](2025-liu-dual-label-distribution.yaml) | method | Liu et al. | 2025 | Dual label distribution (MobileNetV2) | 6 | 3 | 3 |
| [`2025-nguyen-regression-guided`](2025-nguyen-regression-guided.yaml) | method | Nguyen and Htin | 2025 | Regression Guided Strategy | 3 | 3 |  |
| [`2026-rao-disface3dnet`](2026-rao-disface3dnet.yaml) | method | Rao et al. | 2026 | DisFace3DNet | 3 | 3 |  |

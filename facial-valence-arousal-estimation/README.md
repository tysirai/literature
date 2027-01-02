# Valence and arousal estimation from the face

Papers on the estimation of the continuous values of valence and arousal of a person from a face image or the frames of a face video, and the results they report: 81 works (56 method papers, 20 comparative studies, 5 dataset papers) and 219 values (62 on AffectNet, 18 on Aff-Wild, 131 on Aff-Wild2, 8 on AFEW-VA). 30 works have values; the others are on the task and report only on other datasets, on other measures, or with audio or other inputs next to the face, which their notes name. No value is checked by a person yet.

Four test sets are recorded, with `ccc` (the concordance correlation coefficient, a ratio from -1 to 1 as printed) and `rmse` (the root mean squared error, on the scale of the labels that `protocol_stated` names).

1. `AffectNet`: the valence and arousal labels of AffectNet, on its validation set (the test set is not released); `ccc` and `rmse`.
2. `Aff-Wild`: the first Aff-Wild database, on its test set; `ccc`.
3. `Aff-Wild2`: the valence and arousal part of Aff-Wild2 used in the ABAW competitions; `protocol_stated` names the set (validation or test) and the edition; `ccc`.
4. `AFEW-VA`: 600 clips with valence and arousal per frame; a cross-validation over subjects or a cross-dataset test, as `protocol_stated` says; `ccc` and `rmse`.

The first words of `protocol_stated` are `Valence. `, `Arousal. ` or `Mean of valence and arousal. ` (the last only when the paper prints this mean, for example the score of the ABAW competitions). Only values from the face alone are recorded: for an audio-visual model, the visual-only row when the paper prints one.

Not recorded: values of audio-visual models and of models with text, body, scene or physiological inputs, values on s-Aff-Wild2 (the static-image subset of the multi-task challenge of the ABAW competitions), values on a set that the paper does not name, single folds of a cross-validation over the merged training and validation set, the Pearson correlation, the sign agreement, the mean squared error, SEWA, RECOLA, AVEC, OMG-Emotion, MuSe and other datasets, feature variants and ablation rows. A method paper has the values of its final models only; when it has several, each result names its model.

Open points.

1. s-Aff-Wild2 has its own images and labels and several recent papers report only on it; it could become a dataset of its own in a later round.
2. Several papers do not state the scale of the labels of an RMSE; `protocol_stated` says so, and such values are not comparable without it.
3. The validation set of Aff-Wild2 changed between the editions of the competition; a comparison across papers has to read the edition in `protocol_stated`.
4. Reports of single teams of the ABAW competitions are filed as comparative studies with the name of each model in the result.
5. The papers of this topic were read by a smaller model than the ones of the other topics; the values were compared with the text of the papers by a script, and the doubtful tables were read again.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-25) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | AffectNet | Aff-Wild | Aff-Wild2 | AFEW-VA |
|---|---|---|---|---|---|---|---|---|---|
| [`2015-chen-3d-model`](2015-chen-3d-model.yaml) | method | Chen et al. | 2015 | 3D model-based continuous emotion recognition | 0 |  |  |  |  |
| [`2016-chen-multi-modal`](2016-chen-multi-modal.yaml) | method | Chen and Jin | 2016 | Multi-modal Conditional Attention Fusion | 0 |  |  |  |  |
| [`2017-han-strength-modelling`](2017-han-strength-modelling.yaml) | method | Han et al. | 2017 | Strength Modelling | 0 |  |  |  |  |
| [`2017-zafeiriou-aff-wild`](2017-zafeiriou-aff-wild.yaml) | comparative | Zafeiriou et al. | 2017 |  | 6 |  | 6 |  |  |
| [`2018-kollias-aff-wild2`](2018-kollias-aff-wild2.yaml) | dataset | Kollias and Zafeiriou | 2018 |  | 24 |  |  | 24 |  |
| [`2018-kollias-multi-component`](2018-kollias-multi-component.yaml) | method | Kollias and Zafeiriou | 2018 | Multi-component CNN-RNN | 0 |  |  |  |  |
| [`2019-kollias-aff-wild`](2019-kollias-aff-wild.yaml) | dataset | Kollias et al. | 2019 |  | 14 |  | 12 |  | 2 |
| [`2019-kollias-aff-wild2`](2019-kollias-aff-wild2.yaml) | dataset | Kollias and Zafeiriou | 2019 |  | 16 | 12 |  |  | 4 |
| [`2019-mollahosseini-affectnet`](2019-mollahosseini-affectnet.yaml) | dataset | Mollahosseini et al. | 2019 |  | 8 | 8 |  |  |  |
| [`2019-o-dwyer-eye-based`](2019-o-dwyer-eye-based.yaml) | method | O'Dwyer et al. | 2019 | eye-based feature sets with BLSTM-RNN | 0 |  |  |  |  |
| [`2019-zhang-ddat`](2019-zhang-ddat.yaml) | method | Zhang et al. | 2019 | DDAT (Dynamic Difficulty Awareness Training) | 0 |  |  |  |  |
| [`2020-allognon-convolutional-autoencoder-svr`](2020-allognon-convolutional-autoencoder-svr.yaml) | method | Allognon et al. | 2020 | deep convolutional autoencoder and SVR | 0 |  |  |  |  |
| [`2020-choi-semi-supervised-metric-learning`](2020-choi-semi-supervised-metric-learning.yaml) | method | Choi and Song | 2020 | semi-supervised learning based on metric learning | 0 |  |  |  |  |
| [`2020-kollias-abaw1`](2020-kollias-abaw1.yaml) | comparative | Kollias et al. | 2020 |  | 3 |  |  | 3 |  |
| [`2020-kossaifi-cp-hoconv`](2020-kossaifi-cp-hoconv.yaml) | method | Kossaifi et al. | 2020 | CP-HOConv | 4 | 4 |  |  |  |
| [`2020-zhang-m3t`](2020-zhang-m3t.yaml) | method | Zhang et al. | 2020 | M3T | 6 |  |  | 6 |  |
| [`2020-zhou-dimensional-emotion-model`](2020-zhou-dimensional-emotion-model.yaml) | method | Zhou et al. | 2020 | dimensional emotion model | 0 |  |  |  |  |
| [`2021-antoniadis-audiovisual-contextual`](2021-antoniadis-audiovisual-contextual.yaml) | method | Antoniadis et al. | 2021 | Audiovisual and contextual approach | 3 |  |  | 3 |  |
| [`2021-foteinopoulou-uncertainty-aware`](2021-foteinopoulou-uncertainty-aware.yaml) | method | Foteinopoulou et al. | 2021 | uncertainty-aware regressor | 6 | 6 |  |  |  |
| [`2021-hamieh-multi-modal-fusion`](2021-hamieh-multi-modal-fusion.yaml) | method | Hamieh et al. | 2021 | late fusion of unimodal BiGRU predictions with auto-encoder difficulty indicators | 0 |  |  |  |  |
| [`2021-kollias-abaw2`](2021-kollias-abaw2.yaml) | comparative | Kollias and Zafeiriou | 2021 |  | 3 |  |  | 3 |  |
| [`2021-kollias-affect-analysis-unified`](2021-kollias-affect-analysis-unified.yaml) | method | Kollias and Zafeiriou | 2021 | FaceBehaviorNet | 4 | 4 |  |  |  |
| [`2021-kollias-facebehaviornet`](2021-kollias-facebehaviornet.yaml) | method | Kollias et al. | 2021 | FaceBehaviorNet | 6 | 4 |  |  | 2 |
| [`2021-kollias-model-level-fusion-rnn`](2021-kollias-model-level-fusion-rnn.yaml) | method | Kollias and Zafeiriou | 2021 | Model-level Fusion + RNN | 0 |  |  |  |  |
| [`2021-li-valence-arousal-report`](2021-li-valence-arousal-report.yaml) | comparative | Li | 2021 |  | 0 |  |  |  |  |
| [`2021-ma-hybrid-multimodal-fusion`](2021-ma-hybrid-multimodal-fusion.yaml) | method | Ma et al. | 2021 | Hybrid Mutimodal Fusion | 0 |  |  |  |  |
| [`2021-praveen-cross-attentional-fusion`](2021-praveen-cross-attentional-fusion.yaml) | method | Praveen et al. | 2021 | Cross Attentional Audio-Visual Fusion | 0 |  |  |  |  |
| [`2021-teixeira-spatiotemporal-cnn`](2021-teixeira-spatiotemporal-cnn.yaml) | method | Teixeira et al. | 2021 | 2D-CNN-LSTM and i3D-CNN | 0 |  |  |  |  |
| [`2021-vonikakis-fea-system`](2021-vonikakis-fea-system.yaml) | method | Vonikakis and Winkler | 2021 | FEA system | 0 |  |  |  |  |
| [`2021-vonikakis-morphset`](2021-vonikakis-morphset.yaml) | dataset | Vonikakis et al. | 2021 |  | 4 | 4 |  |  |  |
| [`2021-wang-multi-task-mean-teacher`](2021-wang-multi-task-mean-teacher.yaml) | method | Wang et al. | 2021 | Multi-task mean teacher | 0 |  |  |  |  |
| [`2021-xie-two-stream-lds`](2021-xie-two-stream-lds.yaml) | comparative | Xie et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-zhang-leader-follower-attentive-fusion`](2021-zhang-leader-follower-attentive-fusion.yaml) | method | Zhang et al. | 2021 | Leader-follower attentive fusion | 9 |  |  | 9 |  |
| [`2022-hinduja-random-forest`](2022-hinduja-random-forest.yaml) | method | Hinduja et al. | 2022 | Random forest regression on OpenFace features | 3 |  |  | 3 |  |
| [`2022-hwooi-culturenet`](2022-hwooi-culturenet.yaml) | method | Hwooi et al. | 2022 | CultureNet | 0 |  |  |  |  |
| [`2022-kansizoglou-cert`](2022-kansizoglou-cert.yaml) | method | Kansizoglou et al. | 2022 | CERT | 0 |  |  |  |  |
| [`2022-kollias-abaw3`](2022-kollias-abaw3.yaml) | comparative | Kollias | 2022 |  | 3 |  |  | 3 |  |
| [`2022-kollias-abaw4`](2022-kollias-abaw4.yaml) | comparative | Kollias | 2022 |  | 0 |  |  |  |  |
| [`2022-nguyen-2d1dconv-ae-lstm`](2022-nguyen-2d1dconv-ae-lstm.yaml) | method | Nguyen et al. | 2022 | 2D1DConv-AE-LSTM | 0 |  |  |  |  |
| [`2022-praveen-joint-cross-attention`](2022-praveen-joint-cross-attention.yaml) | method | Praveen et al. | 2022 | Joint Cross-Attention | 0 |  |  |  |  |
| [`2022-savchenko-frame-level-efficientnet`](2022-savchenko-frame-level-efficientnet.yaml) | method | Savchenko | 2022 | frame-level EfficientNet features | 18 |  |  | 18 |  |
| [`2022-savchenko-mt-emotieffnet`](2022-savchenko-mt-emotieffnet.yaml) | method | Savchenko | 2022 | MT-EmotiEffNet | 4 | 4 |  |  |  |
| [`2023-kollias-abaw5`](2023-kollias-abaw5.yaml) | comparative | Kollias et al. | 2023 |  | 2 |  |  | 2 |  |
| [`2023-nguyen-abaw5`](2023-nguyen-abaw5.yaml) | comparative | Nguyen et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-nguyen-au-relation-cross-attention`](2023-nguyen-au-relation-cross-attention.yaml) | method | Nguyen et al. | 2023 | AU relation graph and multi-task cross attention | 0 |  |  |  |  |
| [`2023-savchenko-abaw5`](2023-savchenko-abaw5.yaml) | comparative | Savchenko | 2023 |  | 12 |  |  | 12 |  |
| [`2023-wang-resnet50-regnet-efficientnet`](2023-wang-resnet50-regnet-efficientnet.yaml) | method | Wang et al. | 2023 | ResNet50, RegNet and EfficientNet fusion | 2 |  |  | 2 |  |
| [`2023-zhang-lfan-can`](2023-zhang-lfan-can.yaml) | method | Zhang et al. | 2023 | LFAN and CAN | 0 |  |  |  |  |
| [`2023-zou-transformer-encoder`](2023-zou-transformer-encoder.yaml) | method | Zou et al. | 2023 | Transformer Encoder with Multi-Head Attention | 0 |  |  |  |  |
| [`2024-berlincioni-neuromorphic-valence`](2024-berlincioni-neuromorphic-valence.yaml) | method | Berlincioni et al. | 2024 | Neuromorphic valence and arousal estimation models | 0 |  |  |  |  |
| [`2024-cruz-data-augmentation`](2024-cruz-data-augmentation.yaml) | method | Cruz et al. | 2024 | 3DMM-based arousal-valence prediction with data augmentation | 0 |  |  |  |  |
| [`2024-dresvyanskiy-sun-team`](2024-dresvyanskiy-sun-team.yaml) | comparative | Dresvyanskiy et al. | 2024 |  | 3 |  |  | 3 |  |
| [`2024-kollias-abaw6`](2024-kollias-abaw6.yaml) | comparative | Kollias et al. | 2024 |  | 3 |  |  | 3 |  |
| [`2024-kollias-abaw7`](2024-kollias-abaw7.yaml) | comparative | Kollias et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-liu-progressive-learning`](2024-liu-progressive-learning.yaml) | method | Liu et al. | 2024 | progressive multi-task learning framework | 0 |  |  |  |  |
| [`2024-praveen-cross-attention`](2024-praveen-cross-attention.yaml) | method | Praveen and Alam | 2024 | Dynamic Cross-Attention (DCA) | 0 |  |  |  |  |
| [`2024-praveen-iaca`](2024-praveen-iaca.yaml) | method | Praveen and Alam | 2024 | IACA | 0 |  |  |  |  |
| [`2024-praveen-rjcma`](2024-praveen-rjcma.yaml) | method | Praveen and Alam | 2024 | RJCMA | 0 |  |  |  |  |
| [`2024-savchenko-abaw6`](2024-savchenko-abaw6.yaml) | comparative | Savchenko | 2024 |  | 34 | 16 |  | 18 |  |
| [`2024-tellamekala-3d-face-shapes`](2024-tellamekala-3d-face-shapes.yaml) | comparative | Tellamekala et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-wen-multimodal-fusion`](2024-wen-multimodal-fusion.yaml) | method | Wen et al. | 2024 | multimodal fusion with pre-trained model features | 4 |  |  | 4 |  |
| [`2024-yu-multimodal-fusion`](2024-yu-multimodal-fusion.yaml) | method | Yu et al. | 2024 | Multimodal fusion with spatiotemporal sequences and relationship learning | 0 |  |  |  |  |
| [`2024-zhou-boosting-continuous`](2024-zhou-boosting-continuous.yaml) | method | Zhou et al. | 2024 | MAE pre-trained TCN and Transformer model | 0 |  |  |  |  |
| [`2025-ahire-maven`](2025-ahire-maven.yaml) | method | Ahire et al. | 2025 | MAVEN | 0 |  |  |  |  |
| [`2025-cabacas-maso-ddamfn-clip`](2025-cabacas-maso-ddamfn-clip.yaml) | comparative | Cabacas-Maso et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-li-dwa`](2025-li-dwa.yaml) | method | Li et al. | 2025 | Distance Weighting Augmentation (DWA) | 0 |  |  |  |  |
| [`2025-liang-mamba-va`](2025-liang-mamba-va.yaml) | method | Liang et al. | 2025 | Mamba-VA | 3 |  |  | 3 |  |
| [`2025-nomiya-gru`](2025-nomiya-gru.yaml) | method | Nomiya et al. | 2025 | GRU-based valence and arousal estimation model | 0 |  |  |  |  |
| [`2025-praveen-grjca`](2025-praveen-grjca.yaml) | method | Praveen et al. | 2025 | GRJCA | 0 |  |  |  |  |
| [`2025-tellamekala-xtrace`](2025-tellamekala-xtrace.yaml) | method | Tellamekala et al. | 2025 | xTrace | 0 |  |  |  |  |
| [`2026-bakin-hsemotion-team`](2026-bakin-hsemotion-team.yaml) | comparative | Bakin and Savchenko | 2026 |  | 0 |  |  |  |  |
| [`2026-jung-distance-aware`](2026-jung-distance-aware.yaml) | method | Jung et al. | 2026 | Distance-aware Soft Prompt Guidance | 0 |  |  |  |  |
| [`2026-kim-qaaf`](2026-kim-qaaf.yaml) | method | Kim and Riggan | 2026 | Quality-Aware Adaptive Fusion (QAAF) | 0 |  |  |  |  |
| [`2026-kollias-from-affect`](2026-kollias-from-affect.yaml) | comparative | Kollias et al. | 2026 |  | 2 |  |  | 2 |  |
| [`2026-lee-sage`](2026-lee-sage.yaml) | method | Lee et al. | 2026 | SAGE | 0 |  |  |  |  |
| [`2026-pinitas-beta-based`](2026-pinitas-beta-based.yaml) | method | Pinitas and Maglogiannis | 2026 | Beta-based distribution-aware framework | 0 |  |  |  |  |
| [`2026-rasajski-causal-supervision`](2026-rasajski-causal-supervision.yaml) | method | Rašajski et al. | 2026 | Causal supervision of attention with covariance regularization | 0 |  |  |  |  |
| [`2026-ryumina-abaw10-ras`](2026-ryumina-abaw10-ras.yaml) | comparative | Ryumina et al. | 2026 |  | 4 |  |  | 4 |  |
| [`2026-saha-affectfuse`](2026-saha-affectfuse.yaml) | method | Saha et al. | 2026 | AffectFuse | 0 |  |  |  |  |
| [`2026-savchenko-hsemotion-abaw10`](2026-savchenko-hsemotion-abaw10.yaml) | comparative | Savchenko and Tsypliakova | 2026 |  | 6 |  |  | 6 |  |
| [`2026-sun-task-specific-fusion`](2026-sun-task-specific-fusion.yaml) | method | Sun and Gao | 2026 | Task-Specific Feature Fusion | 0 |  |  |  |  |

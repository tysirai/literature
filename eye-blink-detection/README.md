# Eye blink detection

Papers on the detection of eye blinks in a camera video of the face, and the results they report: 31 works (27 method papers, 1 comparative study, 2 dataset papers, 1 review) and 44 values (21 on HUST-LBEW-Blink, 10 on Eyeblink8, 0 on ZJU-Eyeblink, 13 on TalkingFace). 7 works have values; the others are on the task and report only on other datasets or on other measures, which their notes name. No value is checked by a person yet.

Four test sets are recorded: `HUST-LBEW-Blink` (HUST-LEBW, eyeblink in the wild; the name is the one of its dataset card in the catalog), `Eyeblink8`, `ZJU-Eyeblink` and `TalkingFace`.

1. `f1` is the F1 score of the blink class in percent. A value printed as a fraction is written in percent, and the notes of the result give the printed number. Only a printed F1 is recorded; none is computed from a precision and a recall.
2. The first words of `protocol_stated` are `Blink level. ` (detected blinks are matched to the annotated blinks of a video), `Frame level. ` (each frame is scored), `Sample level. ` (each clip is classified as blink or no blink, as in the protocol of HUST-LEBW) or `Level not stated. `.
3. On `HUST-LBEW-Blink` the next words give the eye (`Left eye. `, `Right eye. `, or both eyes when the paper gives only one value). The rest gives the training data: many models are tested on a set without training on it, and the protocol says so.

Values with different first words are not comparable, and neither are values of a model trained on the dataset and of a model trained elsewhere.

Not recorded: precision, recall, accuracy, the area under the curve, average precision and counts of detections; RT-BENE, mEBAL, mEBAL2, Researcher's Night, MPEblink, the eye state image sets (CEW, MRL, the image set cut from ZJU), the driver drowsiness sets and data of the authors; ablation rows and rows of other methods that a paper takes from their papers or runs again.

Open points.

1. The topic is small and no value is on `ZJU-Eyeblink` yet: the older papers on ZJU and Eyeblink8 report precision and recall, or have no open copy. The title search ran on Crossref and arXiv (the usual index was not reachable on that day), the open copies were found through Semantic Scholar, and 20 copies of publishers could not be downloaded. A second search pass can add works.
2. The values on `HUST-LBEW-Blink` have no `protocol_id` yet, although the catalog has a card and protocols for this dataset; the join with the board is left for a later step.
3. One paper gives the mean over its folds and the best fold chosen on the test set; both are recorded and the protocol of each says which it is.
4. One paper reports many pairs of training and test sets; all its rows on the recorded sets are kept, each with its training data in the protocol.
5. The papers of this topic were read by a smaller model than the ones of the first topics; the values were compared with the text of the papers by a script, and the doubtful tables were read again.

The works are the candidates of a title search (Crossref and arXiv, 2026-12-26) with an open copy, which was read and can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | HUST-LBEW-Blink | Eyeblink8 | ZJU-Eyeblink | TalkingFace |
|---|---|---|---|---|---|---|---|---|---|
| [`2010-danisman-horizontal-symmetry`](2010-danisman-horizontal-symmetry.yaml) | method | Danisman et al. | 2010 | Horizontal symmetry feature of the eyes | 0 |  |  |  |  |
| [`2018-al-gawwam-eyelid-landmark-sg`](2018-al-gawwam-eyelid-landmark-sg.yaml) | method | Al-gawwam and Benaissa | 2018 | Eyelid landmark distance with Savitzky-Golay filtering | 0 |  |  |  |  |
| [`2018-dkhil-viola-jones-head-pose`](2018-dkhil-viola-jones-head-pose.yaml) | method | Dkhil et al. | 2018 | Viola-Jones eye and head pose | 0 |  |  |  |  |
| [`2018-noman-haar-template-matching`](2018-noman-haar-template-matching.yaml) | method | Noman and Ahad | 2018 | Haar eye tree with template matching | 0 |  |  |  |  |
| [`2019-chen-three-state-deformable`](2019-chen-three-state-deformable.yaml) | method | Chen and Epps | 2019 | Three-state deformable shape model | 0 |  |  |  |  |
| [`2019-sannidhan-comprehensive-review`](2019-sannidhan-comprehensive-review.yaml) | review | MS et al. | 2019 |  | 0 |  |  |  |  |
| [`2020-bakker-hog-ert`](2020-bakker-hog-ert.yaml) | method | Bakker et al. | 2020 | HOG face detection and ERT landmark detection | 0 |  |  |  |  |
| [`2020-daza-mebal`](2020-daza-mebal.yaml) | dataset | Daza et al. | 2020 |  | 2 | 2 |  |  |  |
| [`2020-dreissig-knn`](2020-dreissig-knn.yaml) | method | Dreissig et al. | 2020 | k-NN | 0 |  |  |  |  |
| [`2020-hu-ms-lstm`](2020-hu-ms-lstm.yaml) | method | Hu et al. | 2020 | MS-LSTM | 4 | 4 |  |  |  |
| [`2020-ramli-bwcnn`](2020-ramli-bwcnn.yaml) | method | Ramli et al. | 2020 | BWCNN | 0 |  |  |  |  |
| [`2020-ryan-gr-yolo`](2020-ryan-gr-yolo.yaml) | method | Ryan et al. | 2020 | GR-YOLO | 0 |  |  |  |  |
| [`2021-alzahrani-multiple-thresholds`](2021-alzahrani-multiple-thresholds.yaml) | method | Alzahrani et al. | 2021 | Multiple thresholds approach | 0 |  |  |  |  |
| [`2021-daza-alebk`](2021-daza-alebk.yaml) | method | Daza et al. | 2021 | ALEBk | 1 | 1 |  |  |  |
| [`2021-vishesh-mobilenetv2-retrained`](2021-vishesh-mobilenetv2-retrained.yaml) | method | Vishesh et al. | 2021 | MobileNetV2 retrained | 0 |  |  |  |  |
| [`2021-yusri-blinking-speed`](2021-yusri-blinking-speed.yaml) | method | Yusri et al. | 2021 | Eye blinking speed | 0 |  |  |  |  |
| [`2022-gawande-cnn-soee`](2022-gawande-cnn-soee.yaml) | method | Gawande and Badotra | 2022 | CNN+SOEE | 0 |  |  |  |  |
| [`2022-yin-blink-features`](2022-yin-blink-features.yaml) | method | Yin et al. | 2022 | Automatic blink feature detection | 0 |  |  |  |  |
| [`2023-florez-cnn-based`](2023-florez-cnn-based.yaml) | comparative | Florez et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-fodor-blinklinmult`](2023-fodor-blinklinmult.yaml) | method | Fodor et al. | 2023 | BlinkLinMulT | 20 |  | 10 |  | 10 |
| [`2023-nguy-dws-3d-pbbn`](2023-nguy-dws-3d-pbbn.yaml) | method | Nguy et al. | 2023 | DWS-3D-PBBN | 4 | 4 |  |  |  |
| [`2023-safarov-joint-yawning-blinking`](2023-safarov-joint-yawning-blinking.yaml) | method | Safarov et al. | 2023 | Joint yawning and eye-blinking drowsiness detection | 0 |  |  |  |  |
| [`2023-youwei-ear-landmarks`](2023-youwei-ear-landmarks.yaml) | method | Youwei | 2023 | EAR-based blink detection with facial landmarks | 0 |  |  |  |  |
| [`2023-zeng-instblink`](2023-zeng-instblink.yaml) | method | Zeng et al. | 2023 | InstBlink | 0 |  |  |  |  |
| [`2024-akin-driver-adaptive-eye-blink-fatigue-detection`](2024-akin-driver-adaptive-eye-blink-fatigue-detection.yaml) | method | Akin and Kalkan | 2024 | Driver adaptive eye blink-based fatigue detection | 0 |  |  |  |  |
| [`2024-daza-mebal2-database`](2024-daza-mebal2-database.yaml) | dataset | Daza et al. | 2024 |  | 10 | 10 |  |  |  |
| [`2024-makhmudov-cnn-fatigue`](2024-makhmudov-cnn-fatigue.yaml) | method | Makhmudov et al. | 2024 | CNN-based fatigue detection system | 0 |  |  |  |  |
| [`2025-bhatt-blink-to-code`](2025-bhatt-blink-to-code.yaml) | method | Bhatt | 2025 | Blink-to-code | 0 |  |  |  |  |
| [`2025-nousias-frame-prediction-accumulator`](2025-nousias-frame-prediction-accumulator.yaml) | method | Nousias et al. | 2025 | Frame prediction accumulator | 3 |  |  |  | 3 |
| [`2025-wolter-eyelid-angle`](2025-wolter-eyelid-angle.yaml) | method | Wolter et al. | 2025 | Eyelid Angle (ELA) | 0 |  |  |  |  |
| [`2026-nagashree-eye-blink-pin-entry`](2026-nagashree-eye-blink-pin-entry.yaml) | method | S et al. | 2026 | Eye blink PIN entry with face and OTP authentication | 0 |  |  |  |  |

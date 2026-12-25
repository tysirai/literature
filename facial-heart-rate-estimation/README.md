# Heart rate estimation from the face

Papers on the estimation of the heart rate of a person from a face video of an ordinary camera (remote photoplethysmography), and the results they report: 185 works (150 method papers, 22 comparative studies, 6 dataset papers, 7 reviews) and 955 values (406 on UBFC-rPPG, 350 on PURE, 84 on VIPL-HR, 65 on COHFACE, 50 on MMSE-HR). 109 works have values; the others are on the task and report only on other datasets, on other measures, on parts of a dataset, or after an adaptation on the test videos, which their notes name. No value is checked by a person yet.

Five test sets are recorded, with `mae` (the mean absolute error of the heart rate) and `rmse` (the root mean squared error), both in beats per minute.

1. `UBFC-rPPG`: 42 videos of the second part of the dataset; some papers count 43, 46 or 50 videos, which `protocol_stated` says.
2. `PURE`: 60 videos of 10 subjects in six set-ups.
3. `VIPL-HR`: the visible-light videos of 107 subjects, mostly with a five-fold cross-validation over subjects.
4. `COHFACE`: 160 videos of 40 subjects.
5. `MMSE-HR`: 102 videos of 40 subjects, mostly a cross-dataset test.

The first words of `protocol_stated` name the training set: `Trained on <set>. `, `Training set not stated. ` or `No training. ` (for a method without learning, such as CHROM or POS). A value with training on the dataset itself and a value with training on another dataset are not comparable, and the same holds for different splits and window lengths, which the rest of `protocol_stated` gives as far as the paper states them.

Not recorded: values on a part of a dataset chosen by the authors, values after an adaptation on the test videos, values of models trained with a share of the labels, values from near-infrared, thermal, depth or radar inputs, the standard deviation of the error, the mean error, the mean absolute percentage error, the Pearson correlation and the signal-to-noise ratio, heart rate variability and respiration, MAHNOB-HCI, MMPD, OBF, BUAA-MIHR, V4V, UCLA-rPPG, SCAMPS and other datasets, ablation rows and rows of other methods that a method paper takes from their papers. A method paper has the values of its final models only; when it has several, each result names its model.

Open points.

1. Many papers do not state the split or the window length; `protocol_stated` says so, and such values are not comparable without it.
2. Several values with training on the dataset itself are below 0.5 beats per minute; the papers do not always state that the subjects of training and test are separate.
3. Some papers print two values for the same setting in two tables; both are recorded and the notes of the results say so.
4. MMPD is the test set of many recent papers and could become a dataset of this topic in a later round.
5. The papers of this topic were read by a smaller model than the ones of the first topics; the values were compared with the text of the papers by a script, and the doubtful tables were read again.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-25) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | UBFC-rPPG | PURE | VIPL-HR | COHFACE | MMSE-HR |
|---|---|---|---|---|---|---|---|---|---|---|
| [`2016-bobbia-implicit-roi`](2016-bobbia-implicit-roi.yaml) | method | Bobbia et al. | 2016 | implicit ROI selection | 0 |  |  |  |  |  |
| [`2016-frey-remote-ppg`](2016-frey-remote-ppg.yaml) | method | Frey | 2016 | remote PPG with webcams | 0 |  |  |  |  |  |
| [`2017-heusch-reproducible-study`](2017-heusch-reproducible-study.yaml) | comparative | Heusch et al. | 2017 |  | 0 |  |  |  |  |  |
| [`2018-bobbia-temporal-ibis`](2018-bobbia-temporal-ibis.yaml) | method | Bobbia et al. | 2018 | temporal IBIS | 0 |  |  |  |  |  |
| [`2018-chen-deepphys`](2018-chen-deepphys.yaml) | method | Chen and McDuff | 2018 | DeepPhys | 0 |  |  |  |  |  |
| [`2018-ibrahim-viola-jones-ica`](2018-ibrahim-viola-jones-ica.yaml) | method | Ibrahim et al. | 2018 | Viola-Jones and ICA | 0 |  |  |  |  |  |
| [`2018-li-roi-segmentation`](2018-li-roi-segmentation.yaml) | comparative | Li et al. | 2018 |  | 14 | 14 |  |  |  |  |
| [`2018-macwan-pvm`](2018-macwan-pvm.yaml) | method | Macwan et al. | 2018 | PVM | 2 | 1 |  |  |  | 1 |
| [`2018-seepers-attacks-heartbeat`](2018-seepers-attacks-heartbeat.yaml) | comparative | Seepers et al. | 2018 |  | 0 |  |  |  |  |  |
| [`2018-unakafov-pulse-rate`](2018-unakafov-pulse-rate.yaml) | comparative | Unakafov | 2018 |  | 0 |  |  |  |  |  |
| [`2018-wang-comparative-survey`](2018-wang-comparative-survey.yaml) | review | Wang et al. | 2018 |  | 0 |  |  |  |  |  |
| [`2018-wang-face-alignment-adaptive-patch-selection`](2018-wang-face-alignment-adaptive-patch-selection.yaml) | method | Wang et al. | 2018 | face alignment and adaptive patch selection | 0 |  |  |  |  |  |
| [`2019-benedetto-remote-heart`](2019-benedetto-remote-heart.yaml) | comparative | Benedetto et al. | 2019 |  | 0 |  |  |  |  |  |
| [`2019-benezeth-bic-quality`](2019-benezeth-bic-quality.yaml) | method | Benezeth et al. | 2019 | Probabilistic signal quality metric (BIC) | 2 | 2 |  |  |  |  |
| [`2019-djeldjli-imaging-photoplethysmography`](2019-djeldjli-imaging-photoplethysmography.yaml) | method | Djeldjli et al. | 2019 | iPPG waveform analysis | 0 |  |  |  |  |  |
| [`2019-fouad-optimizing-remote`](2019-fouad-optimizing-remote.yaml) | method | Fouad et al. | 2019 | Adaptive skin segmentation rPPG | 0 |  |  |  |  |  |
| [`2019-kopeliovich-architectural-tricks`](2019-kopeliovich-architectural-tricks.yaml) | method | Kopeliovich et al. | 2019 | CL+F | 0 |  |  |  |  |  |
| [`2019-macwan-maica`](2019-macwan-maica.yaml) | method | Macwan et al. | 2019 | MAICA | 1 |  |  |  |  | 1 |
| [`2019-martinez-non-contact`](2019-martinez-non-contact.yaml) | method | Martinez et al. | 2019 | Non-contact PPG from infrared face video | 0 |  |  |  |  |  |
| [`2019-niu-spatial-temporal-attention-cnn`](2019-niu-spatial-temporal-attention-cnn.yaml) | method | Niu et al. | 2019 | spatial-temporal attention CNN | 3 |  |  | 2 |  | 1 |
| [`2019-niu-vipl-hr`](2019-niu-vipl-hr.yaml) | dataset | Niu et al. | 2019 |  | 9 |  |  | 8 |  | 1 |
| [`2019-qiu-evm-cnn`](2019-qiu-evm-cnn.yaml) | method | Qiu et al. | 2019 | EVM-CNN | 1 |  |  |  |  | 1 |
| [`2019-rapczynski-effects-video`](2019-rapczynski-effects-video.yaml) | comparative | Rapczynski et al. | 2019 |  | 0 |  |  |  |  |  |
| [`2019-subramaniam-spectral-reflectance`](2019-subramaniam-spectral-reflectance.yaml) | method | Subramaniam and Rajitha | 2019 | Spectral reflectance based heart rate measurement | 0 |  |  |  |  |  |
| [`2019-yu-rppgnet`](2019-yu-rppgnet.yaml) | method | Yu et al. | 2019 | rPPGNet | 0 |  |  |  |  |  |
| [`2020-botina-monsalve-lstm-df`](2020-botina-monsalve-lstm-df.yaml) | method | Botina-Monsalve et al. | 2020 | LSTM-DF | 1 |  |  |  |  | 1 |
| [`2020-chari-diverse-r`](2020-chari-diverse-r.yaml) | method | Chari et al. | 2020 | Diverse R-PPG | 0 |  |  |  |  |  |
| [`2020-hernandez-ortega-edbb`](2020-hernandez-ortega-edbb.yaml) | dataset | Hernandez-Ortega et al. | 2020 |  | 0 |  |  |  |  |  |
| [`2020-kong-azippg`](2020-kong-azippg.yaml) | method | Kong et al. | 2020 | AZIPPG | 0 |  |  |  |  |  |
| [`2020-laurie-dedicated-exposure`](2020-laurie-dedicated-exposure.yaml) | method | Laurie et al. | 2020 | dedicated exposure control | 0 |  |  |  |  |  |
| [`2020-lee-meta-rppg`](2020-lee-meta-rppg.yaml) | method | Lee et al. | 2020 | Meta-rPPG | 2 | 2 |  |  |  |  |
| [`2020-liu-mtts-can`](2020-liu-mtts-can.yaml) | method | Liu et al. | 2020 | MTTS-CAN | 6 |  |  |  |  | 6 |
| [`2020-mironenko-rppg-factors`](2020-mironenko-rppg-factors.yaml) | comparative | Mironenko et al. | 2020 |  | 0 |  |  |  |  |  |
| [`2020-niu-cvd`](2020-niu-cvd.yaml) | method | Niu et al. | 2020 | CVD | 3 |  |  | 2 |  | 1 |
| [`2020-niu-rhythmnet`](2020-niu-rhythmnet.yaml) | method | Niu et al. | 2020 | RhythmNet | 4 |  |  | 2 |  | 2 |
| [`2020-xi-improved-lime`](2020-xi-improved-lime.yaml) | method | Xi et al. | 2020 | Improved LIME | 0 |  |  |  |  |  |
| [`2020-yu-autohr`](2020-yu-autohr.yaml) | method | Yu et al. | 2020 | AutoHR | 3 |  |  | 2 |  | 1 |
| [`2020-zheng-symmetry-substitution`](2020-zheng-symmetry-substitution.yaml) | method | Zheng et al. | 2020 | symmetry substitution method | 0 |  |  |  |  |  |
| [`2021-cheng-survey`](2021-cheng-survey.yaml) | review | Cheng et al. | 2021 |  | 0 |  |  |  |  |  |
| [`2021-das-bvpnet`](2021-das-bvpnet.yaml) | method | Das et al. | 2021 | BVPNet | 3 |  |  | 2 |  | 1 |
| [`2021-gideon-contrastive`](2021-gideon-contrastive.yaml) | method | Gideon and Stent | 2021 | Contrastive self-supervised rPPG | 24 | 8 | 8 |  | 8 |  |
| [`2021-lee-fusion`](2021-lee-fusion.yaml) | method | Lee et al. | 2021 | RPPG and RBCG fusion by blind source separation (EA, PCA, ICA) | 0 |  |  |  |  |  |
| [`2021-ni-comparison`](2021-ni-comparison.yaml) | comparative | Ni et al. | 2021 |  | 4 | 4 |  |  |  |  |
| [`2021-perpetuini-support-vector-regression`](2021-perpetuini-support-vector-regression.yaml) | method | Perpetuini et al. | 2021 | Support Vector Regression (SVR) | 0 |  |  |  |  |  |
| [`2021-sabokrou-deep-hr`](2021-sabokrou-deep-hr.yaml) | method | Sabokrou et al. | 2021 | Deep-HR | 0 |  |  |  |  |  |
| [`2021-sahin-color-intensity`](2021-sahin-color-intensity.yaml) | method | Sahin et al. | 2021 | Color intensity (FFT, FastICA, PCA) | 0 |  |  |  |  |  |
| [`2021-song-pulsegan`](2021-song-pulsegan.yaml) | method | Song et al. | 2021 | PulseGAN | 4 | 4 |  |  |  |  |
| [`2021-tohma-rppg-conditions`](2021-tohma-rppg-conditions.yaml) | comparative | Tohma et al. | 2021 |  | 0 |  |  |  |  |  |
| [`2022-comas-tdm-talos`](2022-comas-tdm-talos.yaml) | method | Comas et al. | 2022 | TDM with TALOS loss | 4 | 2 | 2 |  |  |  |
| [`2022-desquins-survey`](2022-desquins-survey.yaml) | review | Desquins et al. | 2022 |  | 0 |  |  |  |  |  |
| [`2022-dong-drnet`](2022-dong-drnet.yaml) | method | Dong et al. | 2022 | DRNet | 8 | 4 | 2 | 2 |  |  |
| [`2022-han-ssr2rps`](2022-han-ssr2rps.yaml) | method | Han et al. | 2022 | SSR2RPS | 2 | 2 |  |  |  |  |
| [`2022-hasan-rhythmedge`](2022-hasan-rhythmedge.yaml) | method | Hasan et al. | 2022 | RhythmEdge | 0 |  |  |  |  |  |
| [`2022-kim-apnet`](2022-kim-apnet.yaml) | method | Kim et al. | 2022 | APNET | 2 | 2 |  |  |  |  |
| [`2022-liu-fedweight`](2022-liu-fedweight.yaml) | method | Liu et al. | 2022 | FedWeight | 2 | 1 |  |  |  | 1 |
| [`2022-pagano-evm-cnn-meta-rppg`](2022-pagano-evm-cnn-meta-rppg.yaml) | method | Pagano et al. | 2022 | Adapted EVM-CNN and Meta-rPPG for head-mounted display regions | 0 |  |  |  |  |  |
| [`2022-premkumar-survey`](2022-premkumar-survey.yaml) | review | Premkumar and Hemanth | 2022 |  | 0 |  |  |  |  |  |
| [`2022-ramakrishnan-efficient-convnets`](2022-ramakrishnan-efficient-convnets.yaml) | method | Ramakrishnan and Deng | 2022 | Efficient ConvNets | 0 |  |  |  |  |  |
| [`2022-sabour-1d-cnn-b-gru`](2022-sabour-1d-cnn-b-gru.yaml) | method | Sabour and Benezeth | 2022 | 1D-CNN+B-GRU | 0 |  |  |  |  |  |
| [`2022-sun-byhe`](2022-sun-byhe.yaml) | method | Sun et al. | 2022 | BYHE | 2 |  |  | 2 |  |  |
| [`2022-sun-contrast-phys`](2022-sun-contrast-phys.yaml) | method | Sun and Li | 2022 | Contrast-Phys | 6 | 2 | 2 |  |  | 2 |
| [`2022-wang-la-ssa`](2022-wang-la-ssa.yaml) | method | Wang et al. | 2022 | LA-SSA | 4 | 2 | 2 |  |  |  |
| [`2022-wang-slf-rpm`](2022-wang-slf-rpm.yaml) | method | Wang et al. | 2022 | SLF-RPM | 4 | 4 |  |  |  |  |
| [`2022-xi-weighted-combination`](2022-xi-weighted-combination.yaml) | method | Xi et al. | 2022 | Weighted combination and singular spectrum analysis based rPPG pulse extraction | 0 |  |  |  |  |  |
| [`2022-yang-illumination-assessment`](2022-yang-illumination-assessment.yaml) | comparative | Yang et al. | 2022 |  | 14 | 14 |  |  |  |  |
| [`2022-yu-physformer`](2022-yu-physformer.yaml) | method | Yu et al. | 2022 | PhysFormer | 4 |  |  | 2 |  | 2 |
| [`2022-zhuang-fastbvp-net`](2022-zhuang-fastbvp-net.yaml) | method | Zhuang et al. | 2022 | FastBVP-Net | 8 | 4 |  |  |  | 4 |
| [`2023-boussaki-green-spectrum`](2023-boussaki-green-spectrum.yaml) | method | Boussaki et al. | 2023 | green spectrum method | 0 |  |  |  |  |  |
| [`2023-firmansyah-pos-1dcnn`](2023-firmansyah-pos-1dcnn.yaml) | method | Firmansyah et al. | 2023 | POS+1DCNN | 0 |  |  |  |  |  |
| [`2023-gupta-perturbation`](2023-gupta-perturbation.yaml) | method | Gupta and Etemad | 2023 | Privacy-preserving data perturbation | 4 | 2 | 2 |  |  |  |
| [`2023-haugg-grgb`](2023-haugg-grgb.yaml) | method | Haugg et al. | 2023 | GRGB rPPG | 0 |  |  |  |  |  |
| [`2023-lee-dse-nn`](2023-lee-dse-nn.yaml) | method | Lee et al. | 2023 | DSE-NN | 4 | 2 | 2 |  |  |  |
| [`2023-lee-skin-segnet`](2023-lee-skin-segnet.yaml) | method | Lee et al. | 2023 | Skin-SegNet | 0 |  |  |  |  |  |
| [`2023-li-tfa-pfe`](2023-li-tfa-pfe.yaml) | method | Li et al. | 2023 | TFA-PFE | 6 | 2 | 2 |  | 2 |  |
| [`2023-liang-bounding-landmark`](2023-liang-bounding-landmark.yaml) | comparative | Liang | 2023 |  | 0 |  |  |  |  |  |
| [`2023-lie-dmhre`](2023-lie-dmhre.yaml) | method | Lie et al. | 2023 | DMHRE | 8 |  | 8 |  |  |  |
| [`2023-liu-rppg-toolbox`](2023-liu-rppg-toolbox.yaml) | comparative | Liu et al. | 2023 |  | 71 | 37 | 34 |  |  |  |
| [`2023-lu-nest`](2023-lu-nest.yaml) | method | Lu et al. | 2023 | NEST | 14 | 4 | 6 | 4 |  |  |
| [`2023-manni-low-cost-camera-pipeline`](2023-manni-low-cost-camera-pipeline.yaml) | method | Manni et al. | 2023 | low-cost camera pipeline | 0 |  |  |  |  |  |
| [`2023-nguyen-deteriorated-videos`](2023-nguyen-deteriorated-videos.yaml) | comparative | Nguyen et al. | 2023 |  | 18 | 18 |  |  |  |  |
| [`2023-niu-mspm`](2023-niu-mspm.yaml) | dataset | Niu et al. | 2023 |  | 0 |  |  |  |  |  |
| [`2023-ontiveros-rgb-channels`](2023-ontiveros-rgb-channels.yaml) | comparative | Ontiveros et al. | 2023 |  | 3 |  | 3 |  |  |  |
| [`2023-paruchuri-motion-augmented`](2023-paruchuri-motion-augmented.yaml) | method | Paruchuri et al. | 2023 | Motion Augmented | 6 | 2 | 4 |  |  |  |
| [`2023-pirzada-review`](2023-pirzada-review.yaml) | review | Pirzada et al. | 2023 |  | 0 |  |  |  |  |  |
| [`2023-speth-anomaly-aware-rpnet`](2023-speth-anomaly-aware-rpnet.yaml) | method | Speth et al. | 2023 | Anomaly-Aware RPNet | 12 | 6 | 6 |  |  |  |
| [`2023-speth-sinc`](2023-speth-sinc.yaml) | method | Speth et al. | 2023 | SiNC | 10 | 5 | 5 |  |  |  |
| [`2023-sun-doha`](2023-sun-doha.yaml) | method | Sun et al. | 2023 | DOHA | 10 | 2 | 4 | 4 |  |  |
| [`2023-vance-rpnet`](2023-vance-rpnet.yaml) | method | Vance et al. | 2023 | RPNet | 20 | 10 | 10 |  |  |  |
| [`2023-yu-physformer-plus-plus`](2023-yu-physformer-plus-plus.yaml) | method | Yu et al. | 2023 | PhysFormer++ | 8 |  |  | 4 |  | 4 |
| [`2023-yu-unet-rppg`](2023-yu-unet-rppg.yaml) | method | Yu et al. | 2023 | U-Net (rPPG) | 4 | 4 |  |  |  |  |
| [`2023-yue-frequency-inspired`](2023-yue-frequency-inspired.yaml) | method | Yue et al. | 2023 | Frequency-inspired self-supervised framework | 8 | 4 | 4 |  |  |  |
| [`2024-cantrill-orientation-conditioned-facial-texture-mapping`](2024-cantrill-orientation-conditioned-facial-texture-mapping.yaml) | method | Cantrill et al. | 2024 | Orientation-conditioned facial texture mapping | 4 |  | 4 |  |  |  |
| [`2024-chen-diffphys`](2024-chen-diffphys.yaml) | method | Chen et al. | 2024 | DiffPhys | 8 | 4 | 4 |  |  |  |
| [`2024-choi-fusion-vital`](2024-choi-fusion-vital.yaml) | method | Choi et al. | 2024 | Fusion-Vital | 0 |  |  |  |  |  |
| [`2024-comas-deep-adaptative-spectral-zoom`](2024-comas-deep-adaptative-spectral-zoom.yaml) | method | Comas et al. | 2024 | Deep adaptative spectral zoom | 4 | 2 | 2 |  |  |  |
| [`2024-comas-physflow`](2024-comas-physflow.yaml) | method | Comas et al. | 2024 | PhysFlow | 0 |  |  |  |  |  |
| [`2024-gupta-self-supervised-pre-training`](2024-gupta-self-supervised-pre-training.yaml) | method | Gupta and Etemad | 2024 | Self-supervised pre-training | 4 |  | 2 |  | 2 |  |
| [`2024-joshi-factorizephys`](2024-joshi-factorizephys.yaml) | method | Joshi et al. | 2024 | FactorizePhys | 16 | 8 | 8 |  |  |  |
| [`2024-kang-transppg-two`](2024-kang-transppg-two.yaml) | method | Kang et al. | 2024 | TransPPG | 2 |  |  | 2 |  |  |
| [`2024-kong-remote-photoplethysmography`](2024-kong-remote-photoplethysmography.yaml) | method | Kong et al. | 2024 | RPPMT-CNN-BiLSTM | 0 |  |  |  |  |  |
| [`2024-liu-rppg-mae`](2024-liu-rppg-mae.yaml) | method | Liu et al. | 2024 | rPPG-MAE | 10 | 4 | 4 | 2 |  |  |
| [`2024-liu-rppg-thermal-fusion`](2024-liu-rppg-thermal-fusion.yaml) | method | Liu et al. | 2024 | r-PPG and thermal imaging early fusion | 0 |  |  |  |  |  |
| [`2024-nagar-r2i-rppg`](2024-nagar-r2i-rppg.yaml) | method | Nagar et al. | 2024 | R2I-rPPG | 0 |  |  |  |  |  |
| [`2024-othman-transformer-multi-skip`](2024-othman-transformer-multi-skip.yaml) | method | Othman et al. | 2024 | Transformer with multi-skip connection decoder | 0 |  |  |  |  |  |
| [`2024-qian-dual-path`](2024-qian-dual-path.yaml) | method | Qian et al. | 2024 | Dual-TL | 14 | 2 | 6 | 2 |  | 4 |
| [`2024-sporrer-examining-effects`](2024-sporrer-examining-effects.yaml) | comparative | Sporrer et al. | 2024 |  | 0 |  |  |  |  |  |
| [`2024-sun-contrast-phys-plus`](2024-sun-contrast-phys-plus.yaml) | method | Sun and Li | 2024 | Contrast-Phys+ | 26 | 14 | 4 |  |  | 8 |
| [`2024-vance-domain-shift`](2024-vance-domain-shift.yaml) | comparative | Vance and Flynn | 2024 |  | 2 | 1 | 1 |  |  |  |
| [`2024-vance-refining-remote`](2024-vance-refining-remote.yaml) | comparative | Vance and Flynn | 2024 |  | 0 |  |  |  |  |  |
| [`2024-vedernikov-rppg-behavioral-features`](2024-vedernikov-rppg-behavioral-features.yaml) | method | Vedernikov et al. | 2024 | Unsupervised rPPG with behavioral features | 0 |  |  |  |  |  |
| [`2024-wang-hr-rst`](2024-wang-hr-rst.yaml) | method | Wang et al. | 2024 | HR-RST | 0 |  |  |  |  |  |
| [`2024-wang-temporal-normalization`](2024-wang-temporal-normalization.yaml) | method | Wang et al. | 2024 | Temporal Normalization (TN) | 60 | 20 | 20 |  | 20 |  |
| [`2024-zhang-sspd`](2024-zhang-sspd.yaml) | method | Zhang et al. | 2024 | SSPD | 10 | 4 | 4 | 2 |  |  |
| [`2024-zhao-mar-rppg`](2024-zhao-mar-rppg.yaml) | method | Zhao et al. | 2024 | MAR-rPPG | 8 | 4 | 4 |  |  |  |
| [`2024-zhu-rfacenet`](2024-zhu-rfacenet.yaml) | method | Zhu et al. | 2024 | rFaceNet | 4 | 2 | 2 |  |  |  |
| [`2025-acharya-low-illumination`](2025-acharya-low-illumination.yaml) | comparative | Acharya et al. | 2025 |  | 16 |  | 8 |  | 8 |  |
| [`2025-casado-face2ppg-rt`](2025-casado-face2ppg-rt.yaml) | method | Casado et al. | 2025 | Face2PPG-RT | 6 | 6 |  |  |  |  |
| [`2025-cen-physfsunet`](2025-cen-physfsunet.yaml) | method | Cen et al. | 2025 | physFSUNet | 8 | 6 | 2 |  |  |  |
| [`2025-chen-low-complexity-timing-correction`](2025-chen-low-complexity-timing-correction.yaml) | method | Chen et al. | 2025 | Low-complexity timing correction | 0 |  |  |  |  |  |
| [`2025-chen-tyrppg`](2025-chen-tyrppg.yaml) | method | Chen and Cheung | 2025 | TYrPPG | 6 |  | 6 |  |  |  |
| [`2025-chu-codephys`](2025-chu-codephys.yaml) | method | Chu et al. | 2025 | CodePhys | 16 | 4 | 6 | 2 | 4 |  |
| [`2025-chu-physrap`](2025-chu-physrap.yaml) | method | Chu et al. | 2025 | PhysRAP | 0 |  |  |  |  |  |
| [`2025-comas-beatformer`](2025-comas-beatformer.yaml) | method | Comas and Sukno | 2025 | BeatFormer | 0 |  |  |  |  |  |
| [`2025-li-bi-tta`](2025-li-bi-tta.yaml) | method | Li et al. | 2025 | Bi-TTA | 0 |  |  |  |  |  |
| [`2025-li-dlcn`](2025-li-dlcn.yaml) | dataset | Li et al. | 2025 |  | 12 | 6 | 6 |  |  |  |
| [`2025-li-vidformer`](2025-li-vidformer.yaml) | method | Li et al. | 2025 | VidFormer | 18 | 6 | 6 |  | 6 |  |
| [`2025-liang-addp`](2025-liang-addp.yaml) | method | Liang et al. | 2025 | ADDP | 0 |  |  |  |  |  |
| [`2025-liu-spiking-physformer`](2025-liu-spiking-physformer.yaml) | method | Liu et al. | 2025 | Spiking-PhysFormer | 2 | 1 | 1 |  |  |  |
| [`2025-luo-physmamba`](2025-luo-physmamba.yaml) | method | Luo et al. | 2025 | PhysMamba | 8 | 4 | 4 |  |  |  |
| [`2025-maleki-skinmap`](2025-maleki-skinmap.yaml) | method | Maleki et al. | 2025 | SkinMap | 0 |  |  |  |  |  |
| [`2025-morales-prism`](2025-morales-prism.yaml) | method | Morales et al. | 2025 | PRISM | 4 | 2 | 2 |  |  |  |
| [`2025-neskovic-evm-rppg`](2025-neskovic-evm-rppg.yaml) | method | Nešković et al. | 2025 | rPPG framework with Eulerian video magnification | 0 |  |  |  |  |  |
| [`2025-protopopov-cielab-a-channel`](2025-protopopov-cielab-a-channel.yaml) | method | Protopopov | 2025 | CIELAB a* channel spectrogram with polyline tracking | 0 |  |  |  |  |  |
| [`2025-qian-physdiff`](2025-qian-physdiff.yaml) | method | Qian et al. | 2025 | PhysDiff | 12 | 4 | 4 | 2 |  | 2 |
| [`2025-sahoo-kdphys`](2025-sahoo-kdphys.yaml) | method | Sahoo et al. | 2025 | KDPhys | 18 | 6 | 6 |  | 6 |  |
| [`2025-saikevicius-advancements-remote`](2025-saikevicius-advancements-remote.yaml) | review | Saikevičius et al. | 2025 |  | 0 |  |  |  |  |  |
| [`2025-shao-interference-disentanglement`](2025-shao-interference-disentanglement.yaml) | method | Shao et al. | 2025 | time-varying interference disentanglement network | 2 |  |  | 2 |  |  |
| [`2025-shenoy-turnip`](2025-shenoy-turnip.yaml) | method | Shenoy et al. | 2025 | TURNIP | 10 |  | 4 |  |  | 6 |
| [`2025-sturekova-comparison-convolutional`](2025-sturekova-comparison-convolutional.yaml) | comparative | Sturekova et al. | 2025 |  | 0 |  |  |  |  |  |
| [`2025-wang-me-rppg`](2025-wang-me-rppg.yaml) | method | Wang et al. | 2025 | ME-rPPG | 10 | 6 | 4 |  |  |  |
| [`2025-wang-physmle`](2025-wang-physmle.yaml) | method | Wang et al. | 2025 | PhysMLE | 16 | 4 | 4 | 8 |  |  |
| [`2025-wu-cardiacmamba`](2025-wu-cardiacmamba.yaml) | method | Wu et al. | 2025 | CardiacMamba | 0 |  |  |  |  |  |
| [`2025-wu-semi-rppg`](2025-wu-semi-rppg.yaml) | method | Wu et al. | 2025 | Semi-rPPG | 2 |  | 2 |  |  |  |
| [`2025-xie-physllm`](2025-xie-physllm.yaml) | method | Xie et al. | 2025 | PhysLLM | 4 | 2 | 2 |  |  |  |
| [`2025-xie-sfda-rppg`](2025-xie-sfda-rppg.yaml) | method | Xie et al. | 2025 | SFDA-rPPG | 0 |  |  |  |  |  |
| [`2025-yang-cici`](2025-yang-cici.yaml) | method | Yang et al. | 2025 | CiCi | 0 |  |  |  |  |  |
| [`2025-yang-fedhug`](2025-yang-fedhug.yaml) | method | Yang et al. | 2025 | FedHUG | 4 |  | 2 | 2 |  |  |
| [`2025-yu-mhad`](2025-yu-mhad.yaml) | dataset | Yu et al. | 2025 |  | 0 |  |  |  |  |  |
| [`2025-yue-vl-phys`](2025-yue-vl-phys.yaml) | method | Yue et al. | 2025 | VL-phys | 12 | 6 | 4 | 2 |  |  |
| [`2025-zhang-greip`](2025-zhang-greip.yaml) | method | Zhang et al. | 2025 | Greip | 14 | 4 | 6 | 4 |  |  |
| [`2025-zhao-phase-net`](2025-zhao-phase-net.yaml) | method | Zhao et al. | 2025 | PHASE-Net | 8 | 4 | 4 |  |  |  |
| [`2025-zou-rhythmmamba`](2025-zou-rhythmmamba.yaml) | method | Zou et al. | 2025 | RhythmMamba | 10 | 4 | 4 | 2 |  |  |
| [`2026-brown-review`](2026-brown-review.yaml) | review | Brown et al. | 2026 |  | 0 |  |  |  |  |  |
| [`2026-cantrill-meshphys`](2026-cantrill-meshphys.yaml) | method | Cantrill et al. | 2026 | MeshPhys | 10 | 4 | 4 | 2 |  |  |
| [`2026-cao-physnext`](2026-cao-physnext.yaml) | method | Cao et al. | 2026 | PhysNeXt | 8 | 4 | 4 |  |  |  |
| [`2026-chen-explaining-rhythmformer`](2026-chen-explaining-rhythmformer.yaml) | comparative | Chen and Nordling | 2026 |  | 2 | 2 |  |  |  |  |
| [`2026-chen-rhythmformer`](2026-chen-rhythmformer.yaml) | comparative | Chen and Nordling | 2026 |  | 0 |  |  |  |  |  |
| [`2026-comas-psmn`](2026-comas-psmn.yaml) | method | Comas et al. | 2026 | PSMN | 4 |  |  |  | 4 |  |
| [`2026-frants-totmnet`](2026-frants-totmnet.yaml) | method | Frants et al. | 2026 | ToTMNet | 4 | 4 |  |  |  |  |
| [`2026-he-mvrd-bench`](2026-he-mvrd-bench.yaml) | dataset | He et al. | 2026 |  | 24 | 12 | 12 |  |  |  |
| [`2026-le-skia-net`](2026-le-skia-net.yaml) | method | Le et al. | 2026 | SKIA-Net | 1 | 1 |  |  |  |  |
| [`2026-lee-lq-rppg`](2026-lee-lq-rppg.yaml) | method | Lee et al. | 2026 | LQ-rPPG | 10 | 4 | 4 |  | 2 |  |
| [`2026-li-fcus-rppg`](2026-li-fcus-rppg.yaml) | method | Li et al. | 2026 | FCUS-rPPG | 10 | 4 | 6 |  |  |  |
| [`2026-li-physflow`](2026-li-physflow.yaml) | method | Li et al. | 2026 | PhysFlow | 4 |  |  | 4 |  |  |
| [`2026-li-physvr`](2026-li-physvr.yaml) | method | Li et al. | 2026 | PhysVR | 4 |  |  | 4 |  |  |
| [`2026-mishra-sama`](2026-mishra-sama.yaml) | method | Mishra | 2026 | SAMA | 8 | 4 | 4 |  |  |  |
| [`2026-nguyen-bts-rppg`](2026-nguyen-bts-rppg.yaml) | method | Nguyen et al. | 2026 | BTS-rPPG | 8 | 4 | 4 |  |  |  |
| [`2026-nguyen-reperio-rppg`](2026-nguyen-reperio-rppg.yaml) | method | Nguyen et al. | 2026 | Reperio-rPPG | 12 | 6 | 6 |  |  |  |
| [`2026-nguyen-rhythmjepa`](2026-nguyen-rhythmjepa.yaml) | method | Nguyen et al. | 2026 | RhythmJEPA | 8 | 4 | 4 |  |  |  |
| [`2026-niu-interv-rppg`](2026-niu-interv-rppg.yaml) | method | Niu et al. | 2026 | Interv-rPPG | 8 | 4 | 4 |  |  |  |
| [`2026-pei-agroi-gsd`](2026-pei-agroi-gsd.yaml) | method | Pei et al. | 2026 | AGROI and GSD modules | 6 |  | 3 |  | 3 |  |
| [`2026-qian-freqphys`](2026-qian-freqphys.yaml) | method | Qian et al. | 2026 | FreqPhys | 14 | 6 | 6 | 2 |  |  |
| [`2026-twombly-combined-f3`](2026-twombly-combined-f3.yaml) | method | Twombly | 2026 | Combined F3 | 0 |  |  |  |  |  |
| [`2026-wang-gap`](2026-wang-gap.yaml) | method | Wang et al. | 2026 | GAP | 6 | 2 | 2 | 2 |  |  |
| [`2026-wang-gvt2rpm`](2026-wang-gvt2rpm.yaml) | method | Wang et al. | 2026 | GVT2RPM | 6 | 6 |  |  |  |  |
| [`2026-wang-rpm-distill`](2026-wang-rpm-distill.yaml) | method | Wang et al. | 2026 | RPM-Distill | 2 |  | 2 |  |  |  |
| [`2026-wei-canonicalphys`](2026-wei-canonicalphys.yaml) | method | Wei et al. | 2026 | CanonicalPhys | 10 | 5 | 5 |  |  |  |
| [`2026-xu-spatial-temporal-transformer-rtsm`](2026-xu-spatial-temporal-transformer-rtsm.yaml) | method | Xu and Nordling | 2026 | spatial-temporal transformer with RTSM | 0 |  |  |  |  |  |
| [`2026-yan-physmamba`](2026-yan-physmamba.yaml) | method | Yan et al. | 2026 | PhysMamba | 6 | 2 | 4 |  |  |  |
| [`2026-yang-physagent`](2026-yang-physagent.yaml) | method | Yang et al. | 2026 | PhysAgent | 8 | 4 | 4 |  |  |  |
| [`2026-yang-vital`](2026-yang-vital.yaml) | method | Yang et al. | 2026 | VITAL | 18 | 8 | 8 | 2 |  |  |
| [`2026-zadeh-rhythmflow`](2026-zadeh-rhythmflow.yaml) | method | Zadeh et al. | 2026 | RhythmFlow | 8 | 4 | 4 |  |  |  |
| [`2026-zhao-cardiacmamba`](2026-zhao-cardiacmamba.yaml) | method | Zhao et al. | 2026 | CardiacMamba | 0 |  |  |  |  |  |
| [`2026-zhao-flow`](2026-zhao-flow.yaml) | method | Zhao et al. | 2026 | FLOW | 4 | 2 | 2 |  |  |  |
| [`2026-zhu-svc-2026`](2026-zhu-svc-2026.yaml) | comparative | Zhu et al. | 2026 |  | 0 |  |  |  |  |  |

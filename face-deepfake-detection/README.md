# Face deepfake detection

Papers on face deepfake detection, where a model decides whether a face image or video is real or manipulated (face swapping, reenactment, synthesis), and the results they report: 345 works (260 method papers, 25 comparative studies, 30 dataset papers, 30 reviews) and 1208 values (356 on FaceForensics++, 465 on Celeb-DF-v2, 237 on DFDC, 150 on DFDC-Preview). 150 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Four test sets are recorded, all with `auroc`, the area under the ROC curve of the real or fake decision, in percent.

1. `FaceForensics++`: the test videos with all manipulation methods together. `protocol_stated` gives the compression (raw, c23 or HQ, c40 or LQ) when the paper states it.
2. `Celeb-DF-v2`: the test set of Celeb-DF (v2), 518 videos.
3. `DFDC`: the test set of the full DeepFake Detection Challenge dataset.
4. `DFDC-Preview`: the test set of the preview release of the challenge dataset.

The first words of `protocol_stated` give the training set: `Trained on <training set>.` or `Training set not stated.`. In-dataset values (trained on the training part of the same dataset) and cross-dataset values (most often trained on FaceForensics++) are both recorded and are not comparable. `protocol_stated` also says whether the area is computed over frames or over videos, when the paper states it; the two are not comparable either.

Not recorded: values per manipulation method of FaceForensics++ and their means, cross-manipulation values, Celeb-DF (v1), DeepfakeDetection (DFD), DeeperForensics-1.0, WildDeepfake, FaceShifter, ForgeryNet, DF40 and other datasets, accuracy, equal error rate, average precision and log loss, values on perturbed or recompressed test videos, values on a subset or on a split made by the authors, values after adaptation to the test data, and ablation rows. A method paper has the values of its final models only; when it has several (backbones, training sets), each result names its model in `method`. Audio deepfake detection, detection of generated images that are not faces and the generation of deepfakes are other tasks; a work that covers them besides face deepfake detection has `coverage: partial`.

Open points.

1. Several papers write "DFDC" and give the video counts of the preview release, or cite its paper. Such a value is recorded under the name the paper uses, and `protocol_stated` says "full or preview version not stated" where the readers saw the doubt.
2. Some papers test on the part of the DFDC test videos with one detected face. Such values were left out for some papers and recorded with a remark for others.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-25) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | FaceForensics++ | Celeb-DF-v2 | DFDC | DFDC-Preview |
|---|---|---|---|---|---|---|---|---|---|
| [`2018-afchar-mesonet`](2018-afchar-mesonet.yaml) | method | Afchar et al. | 2018 | MesoNet | 0 |  |  |  |  |
| [`2018-li-face-warping-artifacts`](2018-li-face-warping-artifacts.yaml) | method | Li and Lyu | 2018 | face warping artifacts CNN | 0 |  |  |  |  |
| [`2018-rossler-faceforensics`](2018-rossler-faceforensics.yaml) | dataset | Rössler et al. | 2018 |  | 0 |  |  |  |  |
| [`2019-dolhansky-dfdc-preview`](2019-dolhansky-dfdc-preview.yaml) | dataset | Dolhansky et al. | 2019 |  | 0 |  |  |  |  |
| [`2019-durall-1d-power-spectrum`](2019-durall-1d-power-spectrum.yaml) | method | Durall et al. | 2019 | 1D Power Spectrum | 0 |  |  |  |  |
| [`2019-nguyen-multi-task`](2019-nguyen-multi-task.yaml) | method | Nguyen et al. | 2019 | multi-task learning CNN with Y-shaped decoder | 0 |  |  |  |  |
| [`2019-rossler-faceforensics`](2019-rossler-faceforensics.yaml) | dataset | Rossler et al. | 2019 |  | 0 |  |  |  |  |
| [`2019-sabir-recurrent-convolutional`](2019-sabir-recurrent-convolutional.yaml) | method | Sabir et al. | 2019 | recurrent convolutional model | 0 |  |  |  |  |
| [`2020-carlini-evading-detectors`](2020-carlini-evading-detectors.yaml) | method | Carlini and Farid | 2020 | White-box and black-box attacks on forensic classifiers | 0 |  |  |  |  |
| [`2020-dolhansky-dfdc`](2020-dolhansky-dfdc.yaml) | dataset | Dolhansky et al. | 2020 |  | 0 |  |  |  |  |
| [`2020-du-locality-aware-autoencoder`](2020-du-locality-aware-autoencoder.yaml) | method | Du et al. | 2020 | Locality-Aware AutoEncoder (LAE) | 0 |  |  |  |  |
| [`2020-gandhi-adversarial-perturbations`](2020-gandhi-adversarial-perturbations.yaml) | method | Gandhi and Jain | 2020 | Lipschitz regularization and Deep Image Prior defenses | 0 |  |  |  |  |
| [`2020-guarnera-convolutional-traces-images`](2020-guarnera-convolutional-traces-images.yaml) | method | Guarnera et al. | 2020 | Convolutional Traces | 0 |  |  |  |  |
| [`2020-guarnera-convolutional-traces`](2020-guarnera-convolutional-traces.yaml) | method | Guarnera et al. | 2020 | EM convolutional traces | 0 |  |  |  |  |
| [`2020-jiang-deeperforensics`](2020-jiang-deeperforensics.yaml) | dataset | Jiang et al. | 2020 |  | 0 |  |  |  |  |
| [`2020-jung-deepvision`](2020-jung-deepvision.yaml) | method | Jung et al. | 2020 | DeepVision | 0 |  |  |  |  |
| [`2020-li-celeb-df`](2020-li-celeb-df.yaml) | dataset | Li et al. | 2020 |  | 26 |  | 13 |  | 13 |
| [`2020-li-face-x-ray`](2020-li-face-x-ray.yaml) | method | Li et al. | 2020 | Face X-ray | 4 | 2 |  |  | 2 |
| [`2020-li-s-mil`](2020-li-s-mil.yaml) | method | Li et al. | 2020 | S-MIL | 0 |  |  |  |  |
| [`2020-lima-spatiotemporal-benchmark`](2020-lima-spatiotemporal-benchmark.yaml) | comparative | Lima et al. | 2020 |  | 6 |  | 6 |  |  |
| [`2020-lyu-challenges`](2020-lyu-challenges.yaml) | review | Lyu | 2020 |  | 0 |  |  |  |  |
| [`2020-masi-two-branch`](2020-masi-two-branch.yaml) | method | Masi et al. | 2020 | Two-branch Recurrent Network | 6 | 4 | 2 |  |  |
| [`2020-montserrat-automatic-face-weighting`](2020-montserrat-automatic-face-weighting.yaml) | method | Montserrat et al. | 2020 | Automatic Face Weighting | 0 |  |  |  |  |
| [`2020-neves-ganprintr`](2020-neves-ganprintr.yaml) | method | Neves et al. | 2020 | GANprintR | 0 |  |  |  |  |
| [`2020-qi-deeprhythm`](2020-qi-deeprhythm.yaml) | method | Qi et al. | 2020 | DeepRhythm | 0 |  |  |  |  |
| [`2020-qian-f3-net`](2020-qian-f3-net.yaml) | method | Qian et al. | 2020 | F3-Net | 6 | 6 |  |  |  |
| [`2020-tariq-clrnet`](2020-tariq-clrnet.yaml) | method | Tariq et al. | 2020 | CLRNet | 0 |  |  |  |  |
| [`2020-tolosana-survey`](2020-tolosana-survey.yaml) | review | Tolosana et al. | 2020 |  | 0 |  |  |  |  |
| [`2020-verdoliva-survey`](2020-verdoliva-survey.yaml) | review | Verdoliva | 2020 |  | 0 |  |  |  |  |
| [`2020-zi-wilddeepfake`](2020-zi-wilddeepfake.yaml) | dataset | Zi et al. | 2020 |  | 0 |  |  |  |  |
| [`2021-almars-survey`](2021-almars-survey.yaml) | review | Almars | 2021 |  | 0 |  |  |  |  |
| [`2021-bonettini-ensemble-cnn`](2021-bonettini-ensemble-cnn.yaml) | method | Bonettini et al. | 2021 | Ensemble of CNNs | 10 | 5 |  | 5 |  |
| [`2021-chen-defakehop`](2021-chen-defakehop.yaml) | method | Chen et al. | 2021 | DefakeHop | 2 |  | 2 |  |  |
| [`2021-chen-local-relation`](2021-chen-local-relation.yaml) | method | Chen et al. | 2021 | Local Relation Learning | 5 | 3 | 1 | 1 |  |
| [`2021-cozzolino-id-reveal`](2021-cozzolino-id-reveal.yaml) | method | Cozzolino et al. | 2021 | ID-Reveal | 0 |  |  |  |  |
| [`2021-das-face-cutout`](2021-das-face-cutout.yaml) | method | Das et al. | 2021 | Face-Cutout | 0 |  |  |  |  |
| [`2021-giudice-ctf`](2021-giudice-ctf.yaml) | method | Giudice et al. | 2021 | CTF | 0 |  |  |  |  |
| [`2021-gu-stil`](2021-gu-stil.yaml) | method | Gu et al. | 2021 | STIL | 1 |  | 1 |  |  |
| [`2021-haliassos-lipforensics`](2021-haliassos-lipforensics.yaml) | method | Haliassos et al. | 2021 | LipForensics | 4 | 3 | 1 |  |  |
| [`2021-hussain-adversarial-deepfakes`](2021-hussain-adversarial-deepfakes.yaml) | method | Hussain et al. | 2021 | Adversarial Deepfakes | 0 |  |  |  |  |
| [`2021-ismail-yix`](2021-ismail-yix.yaml) | method | Ismail et al. | 2021 | YOLO-InceptionResNetV2-XGBoost (YIX) | 1 |  | 1 |  |  |
| [`2021-kim-fretal`](2021-kim-fretal.yaml) | method | Kim et al. | 2021 | FReTAL | 0 |  |  |  |  |
| [`2021-kwon-kodf`](2021-kwon-kodf.yaml) | dataset | Kwon et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-le-openforensics`](2021-le-openforensics.yaml) | dataset | Le et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-li-fdfl`](2021-li-fdfl.yaml) | method | Li et al. | 2021 | FDFL | 3 | 3 |  |  |  |
| [`2021-liu-spsl`](2021-liu-spsl.yaml) | method | Liu et al. | 2021 | SPSL | 4 | 2 | 2 |  |  |
| [`2021-luo-high-frequency-features`](2021-luo-high-frequency-features.yaml) | method | Luo et al. | 2021 | Two-stream high-frequency feature model | 1 |  |  |  | 1 |
| [`2021-sun-lrnet`](2021-sun-lrnet.yaml) | method | Sun et al. | 2021 | LRNet | 4 | 3 | 1 |  |  |
| [`2021-wodajo-cvit`](2021-wodajo-cvit.yaml) | method | Wodajo and Atnafu | 2021 | Convolutional Vision Transformer | 0 |  |  |  |  |
| [`2021-yu-artificial-fingerprinting`](2021-yu-artificial-fingerprinting.yaml) | method | Yu et al. | 2021 | Artificial Fingerprinting | 0 |  |  |  |  |
| [`2021-zhao-multi-attentional`](2021-zhao-multi-attentional.yaml) | method | Zhao et al. | 2021 | Multi-attentional | 6 | 5 | 1 |  |  |
| [`2021-zhao-pcl-i2g`](2021-zhao-pcl-i2g.yaml) | method | Zhao et al. | 2021 | PCL + I2G | 8 | 2 | 3 | 1 | 2 |
| [`2021-zheng-ftcn`](2021-zheng-ftcn.yaml) | method | Zheng et al. | 2021 | FTCN | 2 |  | 1 |  | 1 |
| [`2021-zhu-fd2net`](2021-zhu-fd2net.yaml) | method | Zhu et al. | 2021 | FD2Net | 2 | 1 |  | 1 |  |
| [`2022-awotunde-five-layer-cnn`](2022-awotunde-five-layer-cnn.yaml) | method | Awotunde et al. | 2022 | five-layered CNN with ReLU | 0 |  |  |  |  |
| [`2022-binh-add`](2022-binh-add.yaml) | method | Binh and Woo | 2022 | ADD | 0 |  |  |  |  |
| [`2022-cao-recce`](2022-cao-recce.yaml) | method | Cao et al. | 2022 | RECCE | 6 | 2 | 2 | 2 |  |
| [`2022-chen-adversarial-self-supervised`](2022-chen-adversarial-self-supervised.yaml) | method | Chen et al. | 2022 | adversarial self-supervised framework | 5 | 1 |  | 4 |  |
| [`2022-chen-ost`](2022-chen-ost.yaml) | method | Chen et al. | 2022 | OST | 0 |  |  |  |  |
| [`2022-coccomini-convolutional-cross-vit`](2022-coccomini-convolutional-cross-vit.yaml) | method | Coccomini et al. | 2022 | Convolutional Cross ViT | 3 |  |  | 3 |  |
| [`2022-coccomini-cross-forgery-analysis`](2022-coccomini-cross-forgery-analysis.yaml) | comparative | Coccomini et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-dong-fst-matching`](2022-dong-fst-matching.yaml) | method | Dong et al. | 2022 | FST-Matching Deepfake Detection Model | 16 | 12 | 4 |  |  |
| [`2022-dong-identity-consistency-transformer`](2022-dong-identity-consistency-transformer.yaml) | method | Dong et al. | 2022 | Identity Consistency Transformer (ICT) | 4 | 2 | 2 |  |  |
| [`2022-fei-sola`](2022-fei-sola.yaml) | method | Fei et al. | 2022 | SOLA | 2 |  | 2 |  |  |
| [`2022-gu-pel`](2022-gu-pel.yaml) | method | Gu et al. | 2022 | PEL | 7 | 3 | 2 | 2 |  |
| [`2022-guan-lttd`](2022-guan-lttd.yaml) | method | Guan et al. | 2022 | LTTD | 4 | 2 | 1 | 1 |  |
| [`2022-guarnera-deepfake-challenge`](2022-guarnera-deepfake-challenge.yaml) | comparative | Guarnera et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-jeong-bihpf`](2022-jeong-bihpf.yaml) | method | Jeong et al. | 2022 | BiHPF | 0 |  |  |  |  |
| [`2022-jeong-frepgan`](2022-jeong-frepgan.yaml) | method | Jeong et al. | 2022 | FrePGAN | 0 |  |  |  |  |
| [`2022-jia-frequency-attack`](2022-jia-frequency-attack.yaml) | method | Jia et al. | 2022 | hybrid adversarial attack | 0 |  |  |  |  |
| [`2022-juefei-xu-survey`](2022-juefei-xu-survey.yaml) | review | Juefei-Xu et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-khalifa-dslrfn`](2022-khalifa-dslrfn.yaml) | method | Khalifa et al. | 2022 | DSLRFN | 2 |  | 1 |  | 1 |
| [`2022-khan-hybrid-transformer`](2022-khan-hybrid-transformer.yaml) | method | Khan and Dang-Nguyen | 2022 | hybrid transformer network | 0 |  |  |  |  |
| [`2022-khormali-dfdt`](2022-khormali-dfdt.yaml) | method | Khormali and Yuan | 2022 | DFDT | 2 |  | 1 | 1 |  |
| [`2022-korshunov-data-farming`](2022-korshunov-data-farming.yaml) | method | Korshunov and Marcel | 2022 | data farming and few-shot tuning | 0 |  |  |  |  |
| [`2022-liang-content-disentanglement`](2022-liang-content-disentanglement.yaml) | method | Liang et al. | 2022 | Content information disentanglement framework | 5 |  | 5 |  |  |
| [`2022-malik-survey`](2022-malik-survey.yaml) | review | Malik et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-nadimpalli-rl-augmentation`](2022-nadimpalli-rl-augmentation.yaml) | method | Nadimpalli and Rattani | 2022 | RL-based test-time augmentation selection | 16 | 8 | 8 |  |  |
| [`2022-ni-core`](2022-ni-core.yaml) | method | Ni et al. | 2022 | CORE | 7 | 3 | 2 |  | 2 |
| [`2022-nirkin-face-context-discrepancy`](2022-nirkin-face-context-discrepancy.yaml) | method | Nirkin et al. | 2022 | face and context discrepancy detector | 1 |  | 1 |  |  |
| [`2022-rana-systematic-review`](2022-rana-systematic-review.yaml) | review | Rana et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-raza-deepfake-predictor`](2022-raza-deepfake-predictor.yaml) | method | Raza et al. | 2022 | DFP | 0 |  |  |  |  |
| [`2022-saikia-cnn-lstm-optical-flow`](2022-saikia-cnn-lstm-optical-flow.yaml) | method | Saikia et al. | 2022 | CNN-LSTM with optical flow | 2 | 1 |  |  | 1 |
| [`2022-shahzad-survey`](2022-shahzad-survey.yaml) | review | Shahzad et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-shao-seqfakeformer`](2022-shao-seqfakeformer.yaml) | method | Shao et al. | 2022 | SeqFakeFormer | 0 |  |  |  |  |
| [`2022-sharma-cnn-ensemble-voting`](2022-sharma-cnn-ensemble-voting.yaml) | method | Sharma et al. | 2022 | ensemble voting of CNN, ResNet50 and VGG16 | 0 |  |  |  |  |
| [`2022-shiohara-self-blended-images`](2022-shiohara-self-blended-images.yaml) | method | Shiohara and Yamasaki | 2022 | Self-blended images (SBIs) | 4 | 1 | 1 | 1 | 1 |
| [`2022-sun-dual-contrastive-learning`](2022-sun-dual-contrastive-learning.yaml) | method | Sun et al. | 2022 | Dual Contrastive Learning (DCL) | 4 | 1 | 2 | 1 |  |
| [`2022-taeb-comparison`](2022-taeb-comparison.yaml) | comparative | Taeb and Chi | 2022 |  | 0 |  |  |  |  |
| [`2022-tariq-face-api-impersonation`](2022-tariq-face-api-impersonation.yaml) | comparative | Tariq et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-wang-adversarial-blurring`](2022-wang-adversarial-blurring.yaml) | method | Wang et al. | 2022 | blurring adversarial training (Two-Gen-BAT and Combined AT) | 20 | 8 | 12 |  |  |
| [`2022-wang-deepfake-disrupter`](2022-wang-deepfake-disrupter.yaml) | method | Wang et al. | 2022 | DeepFake Disrupter | 0 |  |  |  |  |
| [`2022-wang-m2tr`](2022-wang-m2tr.yaml) | method | Wang et al. | 2022 | M2TR | 17 | 14 | 3 |  |  |
| [`2022-wolter-wavelet-packets`](2022-wolter-wavelet-packets.yaml) | method | Wolter et al. | 2022 | Wavelet-packet classifiers | 0 |  |  |  |  |
| [`2022-xia-mesonet-preprocessing`](2022-xia-mesonet-preprocessing.yaml) | method | Xia et al. | 2022 | MesoNet with preprocessing module | 0 |  |  |  |  |
| [`2022-yang-dna-det`](2022-yang-dna-det.yaml) | method | Yang et al. | 2022 | DNA-Det | 0 |  |  |  |  |
| [`2022-zhang-stdt`](2022-zhang-stdt.yaml) | method | Zhang et al. | 2022 | Spatiotemporal Dropout Transformer (STDT) | 6 |  | 3 | 3 |  |
| [`2022-zhao-self-supervised-transformer`](2022-zhao-self-supervised-transformer.yaml) | method | Zhao et al. | 2022 | self-supervised transformer with audio-visual contrastive pre-training | 4 | 3 | 1 |  |  |
| [`2022-zhuang-uia-vit`](2022-zhuang-uia-vit.yaml) | method | Zhuang et al. | 2022 | UIA-ViT | 3 | 1 | 1 |  | 1 |
| [`2023-abir-inceptionresnetv2-lime`](2023-abir-inceptionresnetv2-lime.yaml) | method | Abir et al. | 2023 | InceptionResNetV2 with LIME | 0 |  |  |  |  |
| [`2023-akhtar-survey`](2023-akhtar-survey.yaml) | review | Akhtar | 2023 |  | 0 |  |  |  |  |
| [`2023-bai-aunet`](2023-bai-aunet.yaml) | method | Bai et al. | 2023 | AUNet | 5 | 2 | 1 | 1 | 1 |
| [`2023-coccomini-generalization-study`](2023-coccomini-generalization-study.yaml) | comparative | Coccomini et al. | 2023 |  | 6 |  |  |  | 6 |
| [`2023-dong-id-unaware`](2023-dong-id-unaware.yaml) | method | Dong et al. | 2023 | ID-unaware Deepfake Detection Model | 13 | 5 | 3 | 5 |  |
| [`2023-guo-gocnet`](2023-guo-gocnet.yaml) | method | Guo et al. | 2023 | GocNet | 4 | 2 | 2 |  |  |
| [`2023-guo-grnet`](2023-guo-grnet.yaml) | method | Guo et al. | 2023 | GRnet | 0 |  |  |  |  |
| [`2023-gupta-survey`](2023-gupta-survey.yaml) | review | Gupta et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-hou-statattack`](2023-hou-statattack.yaml) | method | Hou et al. | 2023 | StatAttack | 0 |  |  |  |  |
| [`2023-huang-iid`](2023-huang-iid.yaml) | method | Huang et al. | 2023 | IID | 4 | 1 | 2 | 1 |  |
| [`2023-lai-dadf`](2023-lai-dadf.yaml) | method | Lai et al. | 2023 | DADF | 0 |  |  |  |  |
| [`2023-larue-seeable`](2023-larue-seeable.yaml) | method | Larue et al. | 2023 | SeeABLE | 3 |  | 1 | 1 | 1 |
| [`2023-le-qad`](2023-le-qad.yaml) | method | Le and Woo | 2023 | QAD | 2 |  |  | 2 |  |
| [`2023-li-cddb`](2023-li-cddb.yaml) | dataset | Li et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-liu-fedforgery`](2023-liu-fedforgery.yaml) | method | Liu et al. | 2023 | FedForgery | 0 |  |  |  |  |
| [`2023-liu-trace-removal-attack`](2023-liu-trace-removal-attack.yaml) | method | Liu et al. | 2023 | Trace removal attack (TR-Net) | 0 |  |  |  |  |
| [`2023-masood-survey`](2023-masood-survey.yaml) | review | Masood et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-mukta-deepfake-tools-review`](2023-mukta-deepfake-tools-review.yaml) | review | Mukta et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-nadimpalli-gbdf`](2023-nadimpalli-gbdf.yaml) | dataset | Nadimpalli and Rattani | 2023 |  | 20 | 10 | 10 |  |  |
| [`2023-naitali-survey`](2023-naitali-survey.yaml) | review | Naitali et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-narayan-df-platter`](2023-narayan-df-platter.yaml) | dataset | Narayan et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-pan-dfil`](2023-pan-dfil.yaml) | method | Pan et al. | 2023 | DFIL | 0 |  |  |  |  |
| [`2023-patel-survey`](2023-patel-survey.yaml) | review | Patel et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-salvi-audio-visual-early-fusion`](2023-salvi-audio-visual-early-fusion.yaml) | method | Salvi et al. | 2023 | audio-visual Early Fusion detector | 0 |  |  |  |  |
| [`2023-shuai-locate-and-verify`](2023-shuai-locate-and-verify.yaml) | method | Shuai et al. | 2023 | Locate and Verify | 9 | 2 | 4 |  | 3 |
| [`2023-song-deepfakeface`](2023-song-deepfakeface.yaml) | dataset | Song et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-sun-cpl`](2023-sun-cpl.yaml) | method | Sun et al. | 2023 | CPL | 0 |  |  |  |  |
| [`2023-thing-cnn-versus-transformers`](2023-thing-cnn-versus-transformers.yaml) | comparative | Thing | 2023 |  | 0 |  |  |  |  |
| [`2023-tran-mdd`](2023-tran-mdd.yaml) | method | Tran et al. | 2023 | Meta Deepfake Detection (MDD) | 1 | 1 |  |  |  |
| [`2023-wang-altfreezing`](2023-wang-altfreezing.yaml) | method | Wang et al. | 2023 | AltFreezing | 1 |  | 1 |  |  |
| [`2023-wang-deep-convolutional-pooling-transformer`](2023-wang-deep-convolutional-pooling-transformer.yaml) | method | Wang et al. | 2023 | Deep Convolutional Pooling Transformer | 2 | 1 | 1 |  |  |
| [`2023-wang-noisedf`](2023-wang-noisedf.yaml) | method | Wang and Chow | 2023 | NoiseDF | 3 | 1 | 1 | 1 |  |
| [`2023-wang-sfdg`](2023-wang-sfdg.yaml) | method | Wang et al. | 2023 | SFDG | 8 | 4 | 3 | 1 |  |
| [`2023-waseem-survey`](2023-waseem-survey.yaml) | review | Waseem et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-wu-sepmark`](2023-wu-sepmark.yaml) | method | Wu et al. | 2023 | SepMark | 0 |  |  |  |  |
| [`2023-xu-mcx-api`](2023-xu-mcx-api.yaml) | method | Xu et al. | 2023 | MCX-API | 0 |  |  |  |  |
| [`2023-xu-tall`](2023-xu-tall.yaml) | method | Xu et al. | 2023 | TALL-Swin | 4 | 2 | 1 | 1 |  |
| [`2023-yan-deepfakebench`](2023-yan-deepfakebench.yaml) | comparative | Yan et al. | 2023 |  | 75 | 30 | 15 | 15 | 15 |
| [`2023-yan-ucf`](2023-yan-ucf.yaml) | method | Yan et al. | 2023 | UCF | 12 | 2 | 5 | 5 |  |
| [`2023-zhao-identity-watermarking`](2023-zhao-identity-watermarking.yaml) | method | Zhao et al. | 2023 | identity watermarking for proactive deepfake detection | 0 |  |  |  |  |
| [`2024-al-adwan-cnn-rnn-pso`](2024-al-adwan-cnn-rnn-pso.yaml) | method | Al-Adwan et al. | 2024 | Hybrid (CNN, RNN) with PSO | 0 |  |  |  |  |
| [`2024-al-dulaimi-hybrid-cnn-lstm`](2024-al-dulaimi-hybrid-cnn-lstm.yaml) | method | Al-Dulaimi and Kurnaz | 2024 | hybrid CNN-LSTM | 0 |  |  |  |  |
| [`2024-alhaji-aco-pso`](2024-alhaji-aco-pso.yaml) | method | Alhaji et al. | 2024 | ACO-PSO | 0 |  |  |  |  |
| [`2024-altuncu-survey`](2024-altuncu-survey.yaml) | review | Altuncu et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-arshed-patch-wise-vit`](2024-arshed-patch-wise-vit.yaml) | method | Arshed et al. | 2024 | fine-tuned ViT | 0 |  |  |  |  |
| [`2024-ashani-comparative-analysis`](2024-ashani-comparative-analysis.yaml) | comparative | Ashani | 2024 |  | 0 |  |  |  |  |
| [`2024-ba-information-bottleneck`](2024-ba-information-bottleneck.yaml) | method | Ba et al. | 2024 | Information bottleneck framework with Local and Global Information Loss | 9 | 1 | 3 | 3 | 2 |
| [`2024-bhattacharyya-diffusion-deepfake`](2024-bhattacharyya-diffusion-deepfake.yaml) | dataset | Bhattacharyya et al. | 2024 |  | 17 | 17 |  |  |  |
| [`2024-cai-1m-deepfakes-detection-challenge`](2024-cai-1m-deepfakes-detection-challenge.yaml) | comparative | Cai et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-cavia-ladeda`](2024-cavia-ladeda.yaml) | method | Cavia et al. | 2024 | LaDeDa | 0 |  |  |  |  |
| [`2024-chen-3d-spatiotemporal-trajectories`](2024-chen-3d-spatiotemporal-trajectories.yaml) | method | Chen et al. | 2024 | 3D spatiotemporal trajectories | 0 |  |  |  |  |
| [`2024-chen-mcdm`](2024-chen-mcdm.yaml) | method | Chen et al. | 2024 | MCDM | 2 | 1 | 1 |  |  |
| [`2024-cheng-progressive-transition`](2024-cheng-progressive-transition.yaml) | method | Cheng et al. | 2024 | Hybrid training with latent-space progressive transition | 6 | 1 | 2 | 2 | 1 |
| [`2024-choi-style-latent-flows`](2024-choi-style-latent-flows.yaml) | method | Choi et al. | 2024 | StyleGRU with style attention module | 4 | 3 | 1 |  |  |
| [`2024-ciamarra-surfake`](2024-ciamarra-surfake.yaml) | method | Ciamarra et al. | 2024 | SurFake | 0 |  |  |  |  |
| [`2024-coccomini-mintime`](2024-coccomini-mintime.yaml) | method | Coccomini et al. | 2024 | MINTIME | 2 |  |  |  | 2 |
| [`2024-dasgupta-se-block-cnn`](2024-dasgupta-se-block-cnn.yaml) | method | Dasgupta et al. | 2024 | CNN+SE | 0 |  |  |  |  |
| [`2024-datta-lipinc`](2024-datta-lipinc.yaml) | method | Datta et al. | 2024 | LIPINC | 0 |  |  |  |  |
| [`2024-demir-motion-magnification`](2024-demir-motion-magnification.yaml) | method | Demir and Çiftçi | 2024 | Motion magnification based deepfake source detector | 0 |  |  |  |  |
| [`2024-deng-deepfake-benchmark`](2024-deng-deepfake-benchmark.yaml) | comparative | Deng et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-foteinopoulou-vllm-forgery-benchmark`](2024-foteinopoulou-vllm-forgery-benchmark.yaml) | comparative | Foteinopoulou et al. | 2024 |  | 48 | 16 | 16 |  | 16 |
| [`2024-galdi-2d-malafide`](2024-galdi-2d-malafide.yaml) | method | Galdi et al. | 2024 | 2D-Malafide | 0 |  |  |  |  |
| [`2024-gandhi-multimodal-framework`](2024-gandhi-multimodal-framework.yaml) | method | Gandhi et al. | 2024 | Multimodal Framework | 0 |  |  |  |  |
| [`2024-gong-survey`](2024-gong-survey.yaml) | review | Gong and Li | 2024 |  | 0 |  |  |  |  |
| [`2024-gronquist-motion-vectors`](2024-gronquist-motion-vectors.yaml) | method | Grönquist et al. | 2024 | MobileNetV3 with H.264 motion vectors | 0 |  |  |  |  |
| [`2024-guarnera-hierarchical-resnet`](2024-guarnera-hierarchical-resnet.yaml) | method | Guarnera et al. | 2024 | hierarchical multi-level ResNET-34 | 0 |  |  |  |  |
| [`2024-guo-sficonv`](2024-guo-sficonv.yaml) | method | Guo et al. | 2024 | SFIConv | 12 | 12 |  |  |  |
| [`2024-hasanaath-fsbi`](2024-hasanaath-fsbi.yaml) | method | Hasanaath et al. | 2024 | FSBI | 2 |  | 2 |  |  |
| [`2024-he-gazeforensics`](2024-he-gazeforensics.yaml) | method | He et al. | 2024 | GazeForensics | 0 |  |  |  |  |
| [`2024-hooda-d4`](2024-hooda-d4.yaml) | method | Hooda et al. | 2024 | D4 | 0 |  |  |  |  |
| [`2024-hu-delocate`](2024-hu-delocate.yaml) | method | Hu et al. | 2024 | Delocate | 10 |  | 5 | 5 |  |
| [`2024-huang-deepnotch`](2024-huang-deepnotch.yaml) | method | Huang et al. | 2024 | DeepNotch | 0 |  |  |  |  |
| [`2024-huang-ffaa`](2024-huang-ffaa.yaml) | method | Huang et al. | 2024 | FFAA | 0 |  |  |  |  |
| [`2024-ishrak-capsulenet-lstm`](2024-ishrak-capsulenet-lstm.yaml) | method | Ishrak et al. | 2024 | CapsuleNet with LSTM | 0 |  |  |  |  |
| [`2024-javed-mesonet4-resnet101`](2024-javed-mesonet4-resnet101.yaml) | method | Javed et al. | 2024 | Hybrid MesoNet4 + ResNet-101 | 0 |  |  |  |  |
| [`2024-jia-multimodal-llm`](2024-jia-multimodal-llm.yaml) | comparative | Jia et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-ju-dag-fdd-daw-fdd`](2024-ju-dag-fdd-daw-fdd.yaml) | method | Ju et al. | 2024 | DAG-FDD and DAW-FDD | 0 |  |  |  |  |
| [`2024-ju-deepfake-o-meter`](2024-ju-deepfake-o-meter.yaml) | method | Ju et al. | 2024 | DeepFake-o-meter v2.0 | 0 |  |  |  |  |
| [`2024-khan-afsl`](2024-khan-afsl.yaml) | method | Khan et al. | 2024 | AFSL | 0 |  |  |  |  |
| [`2024-khan-clip-prompt-tuning`](2024-khan-clip-prompt-tuning.yaml) | method | Khan and Dang-Nguyen | 2024 | CLIP adapted with Prompt Tuning | 0 |  |  |  |  |
| [`2024-khormali-self-supervised-graph-transformer`](2024-khormali-self-supervised-graph-transformer.yaml) | method | Khormali and Yuan | 2024 | Self-supervised graph Transformer | 8 | 5 | 2 |  | 1 |
| [`2024-lai-sdif`](2024-lai-sdif.yaml) | method | Lai et al. | 2024 | SDIF | 4 | 2 | 1 | 1 |  |
| [`2024-lan-faceprotect`](2024-lan-faceprotect.yaml) | method | Lan et al. | 2024 | FaceProtect | 0 |  |  |  |  |
| [`2024-lanzino-binary-neural-network`](2024-lanzino-binary-neural-network.yaml) | method | Lanzino et al. | 2024 | Binary neural network (BNext) deepfake detector with FFT and LBP channels | 0 |  |  |  |  |
| [`2024-lee-tug-of-war`](2024-lee-tug-of-war.yaml) | review | Lee et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-li-freqblender`](2024-li-freqblender.yaml) | method | Li et al. | 2024 | FreqBlender | 4 | 1 | 1 | 1 | 1 |
| [`2024-liang-poisoned-forgery-face`](2024-liang-poisoned-forgery-face.yaml) | method | Liang et al. | 2024 | Poisoned Forgery Face | 0 |  |  |  |  |
| [`2024-lim-distildire`](2024-lim-distildire.yaml) | method | Lim et al. | 2024 | DistilDIRE | 0 |  |  |  |  |
| [`2024-lin-fairness-generalization`](2024-lin-fairness-generalization.yaml) | method | Lin et al. | 2024 | Fairness generalization framework | 12 | 4 | 4 | 4 |  |
| [`2024-lin-filter`](2024-lin-filter.yaml) | method | Lin et al. | 2024 | FILTER | 0 |  |  |  |  |
| [`2024-liu-fedpr`](2024-liu-fedpr.yaml) | method | Liu et al. | 2024 | FedPR | 1 |  | 1 |  |  |
| [`2024-liu-survey`](2024-liu-survey.yaml) | review | Liu et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-lu-long-distance-attention`](2024-lu-long-distance-attention.yaml) | method | Lu et al. | 2024 | spatial-temporal model with long distance attention | 5 | 3 | 2 |  |  |
| [`2024-lu-sdaug`](2024-lu-sdaug.yaml) | method | Lu and Ebrahimi | 2024 | SDAug | 5 | 3 | 2 |  |  |
| [`2024-luo-critical-forgery-mining`](2024-luo-critical-forgery-mining.yaml) | method | Luo et al. | 2024 | Critical Forgery Mining (CFM) | 8 | 4 | 2 |  | 2 |
| [`2024-lv-domainforensics`](2024-lv-domainforensics.yaml) | method | Lv et al. | 2024 | DomainForensics | 0 |  |  |  |  |
| [`2024-meng-ava`](2024-meng-ava.yaml) | method | Meng et al. | 2024 | AVA | 0 |  |  |  |  |
| [`2024-mittal-gotcha`](2024-mittal-gotcha.yaml) | method | Mittal et al. | 2024 | GOTCHA | 0 |  |  |  |  |
| [`2024-nguyen-fakeformer`](2024-nguyen-fakeformer.yaml) | method | Nguyen et al. | 2024 | FakeFormer | 13 | 4 | 5 | 2 | 2 |
| [`2024-nguyen-laa-net`](2024-nguyen-laa-net.yaml) | method | NGUYEN et al. | 2024 | LAA-Net | 7 | 3 | 2 |  | 2 |
| [`2024-nguyen-self-supervised-vit`](2024-nguyen-self-supervised-vit.yaml) | comparative | Nguyen et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-passos-survey`](2024-passos-survey.yaml) | review | Passos et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-pellicer-pudd`](2024-pellicer-pudd.yaml) | method | Pellicer et al. | 2024 | PUDD | 0 |  |  |  |  |
| [`2024-pinhasov-xai-based-adversarial-detector`](2024-pinhasov-xai-based-adversarial-detector.yaml) | method | Pinhasov et al. | 2024 | XAI-based adversarial detector | 0 |  |  |  |  |
| [`2024-ramadhani-landmark-vivit`](2024-ramadhani-landmark-vivit.yaml) | method | Ramadhani et al. | 2024 | ViViT with facial landmark areas, DSC and CBAM | 0 |  |  |  |  |
| [`2024-ricker-diffusion-deepfake-detection`](2024-ricker-diffusion-deepfake-detection.yaml) | comparative | Ricker et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-song-dffc`](2024-song-dffc.yaml) | method | Song et al. | 2024 | DFFC | 12 |  | 6 |  | 6 |
| [`2024-sun-diffusionfake`](2024-sun-diffusionfake.yaml) | method | Sun et al. | 2024 | DiffusionFake | 4 |  | 2 |  | 2 |
| [`2024-sun-rbi-mfrn`](2024-sun-rbi-mfrn.yaml) | method | Sun et al. | 2024 | RBIs + MFRN | 13 | 4 | 3 | 3 | 3 |
| [`2024-tan-data-independent-operator`](2024-tan-data-independent-operator.yaml) | method | Tan et al. | 2024 | Data-Independent Operator (DIO) | 0 |  |  |  |  |
| [`2024-tan-freqnet`](2024-tan-freqnet.yaml) | method | Tan et al. | 2024 | FreqNet | 0 |  |  |  |  |
| [`2024-tan-npr`](2024-tan-npr.yaml) | method | Tan et al. | 2024 | NPR | 0 |  |  |  |  |
| [`2024-tantaru-weakly-supervised-localization`](2024-tantaru-weakly-supervised-localization.yaml) | comparative | Ţânţaru et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-tassone-continual-learning`](2024-tassone-continual-learning.yaml) | comparative | Tassone et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-tian-focus`](2024-tian-focus.yaml) | method | Tian et al. | 2024 | FoCus | 3 | 1 | 1 |  | 1 |
| [`2024-tsigos-xai-evaluation`](2024-tsigos-xai-evaluation.yaml) | method | Tsigos et al. | 2024 | Evaluation framework for explanation methods | 0 |  |  |  |  |
| [`2024-wang-lampmark`](2024-wang-lampmark.yaml) | method | Wang et al. | 2024 | LampMark | 0 |  |  |  |  |
| [`2024-wang-vit-survey`](2024-wang-vit-survey.yaml) | review | Wang et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-wu-advmark`](2024-wu-advmark.yaml) | method | Wu et al. | 2024 | AdvMark | 0 |  |  |  |  |
| [`2024-xia-mmnet`](2024-xia-mmnet.yaml) | method | Xia et al. | 2024 | MMNet | 0 |  |  |  |  |
| [`2024-xu-deepfake-bias-annotations`](2024-xu-deepfake-bias-annotations.yaml) | dataset | Xu et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-xu-tall`](2024-xu-tall.yaml) | method | Xu et al. | 2024 | TALL | 12 | 4 | 4 | 4 |  |
| [`2024-yan-df40`](2024-yan-df40.yaml) | dataset | Yan et al. | 2024 |  | 11 |  | 11 |  |  |
| [`2024-yan-lsda`](2024-yan-lsda.yaml) | method | Yan et al. | 2024 | LSDA | 5 |  | 2 | 2 | 1 |
| [`2024-ye-decoupling-forgery-semantics`](2024-ye-decoupling-forgery-semantics.yaml) | method | Ye et al. | 2024 | Decoupling forgery semantics | 3 | 1 | 1 | 1 |  |
| [`2024-yu-diff-id`](2024-yu-diff-id.yaml) | method | Yu et al. | 2024 | Diff-ID | 0 |  |  |  |  |
| [`2024-yu-explicit-correlation-learning`](2024-yu-explicit-correlation-learning.yaml) | method | Yu et al. | 2024 | explicit correlation learning | 0 |  |  |  |  |
| [`2024-zhang-comics`](2024-zhang-comics.yaml) | method | Zhang et al. | 2024 | COMICS | 0 |  |  |  |  |
| [`2024-zhang-genface`](2024-zhang-genface.yaml) | dataset | Zhang et al. | 2024 |  | 30 | 10 | 10 | 10 |  |
| [`2024-zhang-inclusion-challenge`](2024-zhang-inclusion-challenge.yaml) | comparative | Zhang et al. | 2024 |  | 6 |  |  | 6 |  |
| [`2025-abbasi-cnn-comparison`](2025-abbasi-cnn-comparison.yaml) | comparative | Abbasi et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-ahmed-survey`](2025-ahmed-survey.yaml) | review | Ahmed et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-alam-specxnet`](2025-alam-specxnet.yaml) | method | Alam et al. | 2025 | SpecXNet | 0 |  |  |  |  |
| [`2025-amerini-deepfake-media-forensics-survey`](2025-amerini-deepfake-media-forensics-survey.yaml) | review | Amerini et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-amerini-deepfake-media-forensics`](2025-amerini-deepfake-media-forensics.yaml) | review | Amerini et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-babaei-systematic-review`](2025-babaei-systematic-review.yaml) | review | Babaei et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-baru-wavelet-clip`](2025-baru-wavelet-clip.yaml) | method | Baru et al. | 2025 | Wavelet-CLIP | 1 |  | 1 |  |  |
| [`2025-cai-deepshield`](2025-cai-deepshield.yaml) | method | Cai et al. | 2025 | DeepShield | 4 | 1 | 1 | 1 | 1 |
| [`2025-chandra-deepfake-eval-2024`](2025-chandra-deepfake-eval-2024.yaml) | dataset | Chandra et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-chen-diffusionface`](2025-chen-diffusionface.yaml) | dataset | Chen et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-chen-x2-dfd`](2025-chen-x2-dfd.yaml) | method | Chen et al. | 2025 | X2-DFD | 12 |  | 4 | 4 | 4 |
| [`2025-cheng-ed4`](2025-cheng-ed4.yaml) | method | Cheng et al. | 2025 | ED4 | 3 | 1 | 1 | 1 |  |
| [`2025-cheng-sur-lid`](2025-cheng-sur-lid.yaml) | method | Cheng et al. | 2025 | SUR-LID | 4 | 2 | 1 |  | 1 |
| [`2025-cui-forensics-adapter`](2025-cui-forensics-adapter.yaml) | method | Cui et al. | 2025 | Forensics Adapter | 6 |  | 2 | 2 | 2 |
| [`2025-datta-pia`](2025-datta-pia.yaml) | method | Datta et al. | 2025 | PIA | 0 |  |  |  |  |
| [`2025-deressa-genconvit`](2025-deressa-genconvit.yaml) | method | Deressa et al. | 2025 | GenConViT | 0 |  |  |  |  |
| [`2025-du-cad`](2025-du-cad.yaml) | method | Du et al. | 2025 | CAD | 1 |  | 1 |  |  |
| [`2025-ezeakunne-data-driven-fairness`](2025-ezeakunne-data-driven-fairness.yaml) | method | Ezeakunne et al. | 2025 | data-driven fairness generalization framework | 0 |  |  |  |  |
| [`2025-farooq-landmark-heart-rate`](2025-farooq-landmark-heart-rate.yaml) | method | Farooq et al. | 2025 | XGBoost on fused facial landmark and heart rate features | 0 |  |  |  |  |
| [`2025-fu-udd`](2025-fu-udd.yaml) | method | Fu et al. | 2025 | UDD | 8 | 1 | 3 | 2 | 2 |
| [`2025-goyal-survey`](2025-goyal-survey.yaml) | review | Goyal et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-guo-m2f2-det`](2025-guo-m2f2-det.yaml) | method | Guo et al. | 2025 | M2F2-Det | 6 | 2 | 3 | 1 |  |
| [`2025-han-facial-component-guidance`](2025-han-facial-component-guidance.yaml) | method | Han et al. | 2025 | Facial Component Guidance side-network decoder | 3 | 1 | 2 |  |  |
| [`2025-hou-polyglotfake`](2025-hou-polyglotfake.yaml) | dataset | Hou et al. | 2025 |  | 12 |  |  | 12 |  |
| [`2025-huang-samplets-fswt`](2025-huang-samplets-fswt.yaml) | method | Huang et al. | 2025 | anisotropic multiresolution features (samplets and fully separable wavelet transform) with shallow CNN | 0 |  |  |  |  |
| [`2025-jin-dfd-nas`](2025-jin-dfd-nas.yaml) | method | Jin et al. | 2025 | DFD-NAS | 0 |  |  |  |  |
| [`2025-kashiani-freqdebias`](2025-kashiani-freqdebias.yaml) | method | Kashiani et al. | 2025 | FreqDebias | 4 | 1 | 1 | 1 | 1 |
| [`2025-ke-gan-payment-fraud`](2025-ke-gan-payment-fraud.yaml) | method | Ke et al. | 2025 | GAN-based model | 0 |  |  |  |  |
| [`2025-kim-pixel-wise-temporal-frequency`](2025-kim-pixel-wise-temporal-frequency.yaml) | method | Kim et al. | 2025 | Pixel-wise Temporal Frequency | 2 |  | 1 | 1 |  |
| [`2025-kroiss-resnet-50`](2025-kroiss-resnet-50.yaml) | method | Kroiß and Reschke | 2025 | ResNet-50 fine-tuned | 0 |  |  |  |  |
| [`2025-lai-gm-df`](2025-lai-gm-df.yaml) | method | Lai et al. | 2025 | GM-DF | 5 | 1 | 2 | 2 |  |
| [`2025-laiti-prompt2guard`](2025-laiti-prompt2guard.yaml) | method | Laiti et al. | 2025 | Prompt2Guard | 0 |  |  |  |  |
| [`2025-le-sok`](2025-le-sok.yaml) | comparative | Le et al. | 2025 |  | 4 |  | 2 | 2 |  |
| [`2025-li-celeb-df-plus-plus`](2025-li-celeb-df-plus-plus.yaml) | dataset | Li et al. | 2025 |  | 53 |  | 53 |  |  |
| [`2025-li-learnable-hidden-face`](2025-li-learnable-hidden-face.yaml) | method | Li et al. | 2025 | proactive detection with a learnable hidden face template | 0 |  |  |  |  |
| [`2025-li-plada`](2025-li-plada.yaml) | method | Li et al. | 2025 | PLADA | 0 |  |  |  |  |
| [`2025-li-raidx`](2025-li-raidx.yaml) | method | Li et al. | 2025 | RAIDX | 0 |  |  |  |  |
| [`2025-lin-cdfa`](2025-lin-cdfa.yaml) | method | Lin et al. | 2025 | CDFA | 12 |  | 4 | 4 | 4 |
| [`2025-lin-repdfd`](2025-lin-repdfd.yaml) | method | Lin et al. | 2025 | RepDFD | 12 |  | 4 | 4 | 4 |
| [`2025-liu-acmf`](2025-liu-acmf.yaml) | method | Liu et al. | 2025 | ACMF | 0 |  |  |  |  |
| [`2025-livernoche-openfake`](2025-livernoche-openfake.yaml) | dataset | Livernoche et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-lou-deepfacegen`](2025-lou-deepfacegen.yaml) | dataset | Lou et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-luo-fa-vit`](2025-luo-fa-vit.yaml) | method | Luo et al. | 2025 | FA-ViT | 5 | 2 | 1 | 1 | 1 |
| [`2025-ma-fia-usa`](2025-ma-fia-usa.yaml) | method | Ma et al. | 2025 | FIA-USA | 5 |  | 2 | 1 | 2 |
| [`2025-mansoor-network-dissection`](2025-mansoor-network-dissection.yaml) | method | Mansoor and Iliev | 2025 | CNN deepfake detectors with network dissection | 0 |  |  |  |  |
| [`2025-mehta-hfmf`](2025-mehta-hfmf.yaml) | method | Mehta et al. | 2025 | HFMF | 0 |  |  |  |  |
| [`2025-miao-mffi`](2025-miao-mffi.yaml) | dataset | Miao et al. | 2025 |  | 8 |  | 4 | 4 |  |
| [`2025-miao-monfap`](2025-miao-monfap.yaml) | method | Miao et al. | 2025 | MoNFAP | 0 |  |  |  |  |
| [`2025-nguyen-fakestormer`](2025-nguyen-fakestormer.yaml) | method | Nguyen et al. | 2025 | FakeSTormer | 11 |  | 4 | 3 | 4 |
| [`2025-nie-dip`](2025-nie-dip.yaml) | method | Nie et al. | 2025 | DIP | 5 | 2 | 1 | 1 | 1 |
| [`2025-peng-vlf-ffd`](2025-peng-vlf-ffd.yaml) | method | Peng et al. | 2025 | VLF-FFD | 4 | 1 | 1 | 1 | 1 |
| [`2025-peng-wmamba`](2025-peng-wmamba.yaml) | method | Peng et al. | 2025 | WMamba | 3 |  | 1 | 1 | 1 |
| [`2025-prashnani-phaseforensics`](2025-prashnani-phaseforensics.yaml) | method | Prashnani et al. | 2025 | PhaseForensics | 3 | 1 | 1 | 1 |  |
| [`2025-qiao-spcl-hcmf`](2025-qiao-spcl-hcmf.yaml) | method | Qiao et al. | 2025 | SPCL-HCMF | 4 | 2 | 1 | 1 |  |
| [`2025-qiu-d2fusion`](2025-qiu-d2fusion.yaml) | method | Qiu et al. | 2025 | D2Fusion | 6 | 3 | 1 | 2 |  |
| [`2025-ren-multimodal-llms`](2025-ren-multimodal-llms.yaml) | comparative | Ren et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-sar-survey`](2025-sar-survey.yaml) | review | Sar et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-shahzad-av-lip-sync-plus`](2025-shahzad-av-lip-sync-plus.yaml) | method | Shahzad et al. | 2025 | AV-Lip-Sync+ | 0 |  |  |  |  |
| [`2025-shao-deepfake-adapter`](2025-shao-deepfake-adapter.yaml) | method | Shao et al. | 2025 | DeepFake-Adapter | 6 |  | 3 | 3 |  |
| [`2025-shao-seqfakeformer`](2025-shao-seqfakeformer.yaml) | method | Shao et al. | 2025 | SeqFakeFormer | 0 |  |  |  |  |
| [`2025-shi-rffr`](2025-shi-rffr.yaml) | method | Shi et al. | 2025 | RFFR | 4 |  | 2 | 2 |  |
| [`2025-smeu-declip`](2025-smeu-declip.yaml) | method | Smeu et al. | 2025 | DeCLIP | 0 |  |  |  |  |
| [`2025-stamnas-difffake`](2025-stamnas-difffake.yaml) | method | Stamnas and Sanchez | 2025 | DiffFake | 1 |  | 1 |  |  |
| [`2025-sun-edvd-llama`](2025-sun-edvd-llama.yaml) | method | Sun et al. | 2025 | EDVD-LLaMA | 0 |  |  |  |  |
| [`2025-sun-fftg`](2025-sun-fftg.yaml) | method | Sun et al. | 2025 | FFTG | 3 | 1 | 1 |  | 1 |
| [`2025-sun-hdp`](2025-sun-hdp.yaml) | method | Sun et al. | 2025 | HDP (Historical Distribution Preserving) | 6 | 2 | 2 | 2 |  |
| [`2025-sun-vlffd`](2025-sun-vlffd.yaml) | method | Sun et al. | 2025 | VLFFD | 3 | 1 | 1 |  | 1 |
| [`2025-tan-c2p-clip`](2025-tan-c2p-clip.yaml) | method | Tan et al. | 2025 | C2P-CLIP | 0 |  |  |  |  |
| [`2025-tan-veritas`](2025-tan-veritas.yaml) | method | Tan et al. | 2025 | Veritas | 0 |  |  |  |  |
| [`2025-tao-oddn`](2025-tao-oddn.yaml) | method | Tao et al. | 2025 | ODDN | 0 |  |  |  |  |
| [`2025-tariq-df-p2e`](2025-tariq-df-p2e.yaml) | method | Tariq et al. | 2025 | DF-P2E | 0 |  |  |  |  |
| [`2025-tariq-vlm-zero-shot`](2025-tariq-vlm-zero-shot.yaml) | comparative | Tariq et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-wahab-ensemble`](2025-wahab-ensemble.yaml) | comparative | Wahab et al. | 2025 |  | 8 |  | 8 |  |  |
| [`2025-wang-fractalforensics`](2025-wang-fractalforensics.yaml) | method | Wang et al. | 2025 | FractalForensics | 0 |  |  |  |  |
| [`2025-wang-media-forensics-survey`](2025-wang-media-forensics-survey.yaml) | review | Wang et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-wang-reliability-survey`](2025-wang-reliability-survey.yaml) | comparative | Wang et al. | 2025 |  | 14 | 7 | 7 |  |  |
| [`2025-wang-scaledf`](2025-wang-scaledf.yaml) | dataset | Wang et al. | 2025 |  | 12 |  | 12 |  |  |
| [`2025-yan-sta-vb`](2025-yan-sta-vb.yaml) | method | Yan et al. | 2025 | StA + VB | 3 |  | 1 | 1 | 1 |
| [`2025-yang-did`](2025-yang-did.yaml) | method | Yang et al. | 2025 | DID (Deep Information Decomposition) | 4 | 1 | 3 |  |  |
| [`2025-yasir-hog-lbp-kaze-fusion`](2025-yasir-hog-lbp-kaze-fusion.yaml) | method | Yasir and Kim | 2025 | HOG, LBP and KAZE feature fusion | 0 |  |  |  |  |
| [`2025-yermakov-clip-ln-tuning`](2025-yermakov-clip-ln-tuning.yaml) | method | Yermakov et al. | 2025 | CLIP ViT-L/14 with LN-tuning | 2 |  | 1 | 1 |  |
| [`2025-yu-kfd`](2025-yu-kfd.yaml) | method | Yu et al. | 2025 | LVLM-based framework with Knowledge-guided Forgery Detector | 7 | 2 | 2 | 1 | 2 |
| [`2025-zhang-dd-vqa`](2025-zhang-dd-vqa.yaml) | method | Zhang et al. | 2025 | DD-VQA enhanced deepfake detection (BLIP-TI) | 8 | 4 | 4 |  |  |
| [`2025-zhang-dtn`](2025-zhang-dtn.yaml) | method | Zhang et al. | 2025 | DTN | 3 | 1 | 1 | 1 |  |
| [`2025-zhang-mfclip`](2025-zhang-mfclip.yaml) | method | Zhang et al. | 2025 | MFCLIP | 3 | 1 | 1 | 1 |  |
| [`2025-zhang-naco`](2025-zhang-naco.yaml) | method | Zhang et al. | 2025 | NACO | 3 | 1 | 1 | 1 |  |
| [`2025-zou-ffsc`](2025-zou-ffsc.yaml) | dataset | Zou et al. | 2025 |  | 96 | 30 | 36 | 30 |  |
| [`2025-zou-sjedd`](2025-zou-sjedd.yaml) | method | Zou et al. | 2025 | SJEDD | 6 | 2 | 2 | 2 |  |
| [`2026-bhattacharjee-cae-net`](2026-bhattacharjee-cae-net.yaml) | method | Bhattacharjee et al. | 2026 | CAE-Net | 0 |  |  |  |  |
| [`2026-cheng-prle`](2026-cheng-prle.yaml) | method | Cheng et al. | 2026 | PRLE | 10 |  | 5 | 5 |  |
| [`2026-chou-crda`](2026-chou-crda.yaml) | method | Chou et al. | 2026 | CRDA | 6 | 1 | 2 | 2 | 1 |
| [`2026-coccomini-synthetic-frequency-patterns`](2026-coccomini-synthetic-frequency-patterns.yaml) | method | Coccomini et al. | 2026 | synthetic frequency patterns injection | 0 |  |  |  |  |
| [`2026-croitoru-survey`](2026-croitoru-survey.yaml) | review | Croitoru et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-cui-forensics-adapter`](2026-cui-forensics-adapter.yaml) | method | Cui et al. | 2026 | Forensics Adapter | 12 |  | 4 | 4 | 4 |
| [`2026-fang-uniforensics`](2026-fang-uniforensics.yaml) | method | Fang et al. | 2026 | UniForensics | 3 | 1 | 1 | 1 |  |
| [`2026-guo-competitive-facebeit`](2026-guo-competitive-facebeit.yaml) | method | Guo et al. | 2026 | Competitive FaceBEiT (CFB) | 16 | 4 | 4 | 4 | 4 |
| [`2026-he-waveguard`](2026-he-waveguard.yaml) | method | He et al. | 2026 | WaveGuard | 0 |  |  |  |  |
| [`2026-hondru-exddv`](2026-hondru-exddv.yaml) | dataset | Hondru et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-hopf-ntire-robust-deepfake`](2026-hopf-ntire-robust-deepfake.yaml) | comparative | Hopf et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-kong-moe-ffd`](2026-kong-moe-ffd.yaml) | method | Kong et al. | 2026 | MoE-FFD | 4 |  | 2 |  | 2 |
| [`2026-kong-osdfd`](2026-kong-osdfd.yaml) | method | Kong et al. | 2026 | OSDFD | 12 |  | 4 | 4 | 4 |
| [`2026-kumar-deitfake`](2026-kumar-deitfake.yaml) | method | Kumar et al. | 2026 | DeiTFake | 0 |  |  |  |  |
| [`2026-lai-agent4faceforgery`](2026-lai-agent4faceforgery.yaml) | method | Lai et al. | 2026 | Agent4FaceForgery | 5 | 1 | 2 | 1 | 1 |
| [`2026-li-mkfanet`](2026-li-mkfanet.yaml) | method | Li et al. | 2026 | MkfaNet | 15 | 6 | 3 | 3 | 3 |
| [`2026-lian-mmtt`](2026-lian-mmtt.yaml) | dataset | Lian et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-liu-digifakeav`](2026-liu-digifakeav.yaml) | dataset | Liu et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-lv-sfmfnet`](2026-lv-sfmfnet.yaml) | method | Lv et al. | 2026 | SFMFNet | 4 | 1 | 1 | 1 | 1 |
| [`2026-ma-stegaffd`](2026-ma-stegaffd.yaml) | method | Ma et al. | 2026 | StegaFFD | 3 |  | 1 | 1 | 1 |
| [`2026-pei-survey`](2026-pei-survey.yaml) | review | Pei et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-peng-deepfidelity`](2026-peng-deepfidelity.yaml) | method | Peng et al. | 2026 | DeepFidelity | 5 | 2 | 3 |  |  |
| [`2026-thakre-cast`](2026-thakre-cast.yaml) | method | Thakre et al. | 2026 | CAST | 6 | 2 | 2 | 2 |  |
| [`2026-wu-lidmark`](2026-wu-lidmark.yaml) | method | Wu et al. | 2026 | LIDMark | 0 |  |  |  |  |
| [`2026-xiong-talkingheadbench`](2026-xiong-talkingheadbench.yaml) | dataset | Xiong et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-xu-identity-aware`](2026-xu-identity-aware.yaml) | method | Xu et al. | 2026 | identity-aware personalized vision-language model | 0 |  |  |  |  |
| [`2026-yermakov-gend`](2026-yermakov-gend.yaml) | method | Yermakov et al. | 2026 | GenD | 12 |  | 6 | 6 |  |
| [`2027-song-quality-centric`](2027-song-quality-centric.yaml) | method | Song et al. | 2027 | quality-centric framework | 6 |  | 2 | 2 | 2 |

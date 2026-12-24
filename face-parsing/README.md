# Face parsing

Papers on face parsing (face segmentation into parts), where a model gives every pixel of a face image the label of a facial part (skin, brows, eyes, nose, lips, hair and others), and the results they report: 50 works (42 method papers, 2 comparative studies, 5 dataset papers, 1 review) and 76 values (23 on Helen, 22 on LaPa, 31 on CelebAMask-HQ). 22 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Three datasets and two metrics are recorded. The first words of `protocol_stated` say what the value is.

1. `Overall F1.` on `Helen`: the F1 score over the merged inner facial components (brows, eyes, nose, mouth), which the papers of this dataset write Overall. Metric `f1`, in percent.
2. `Mean F1.` on `Helen`, `LaPa` and `CelebAMask-HQ`: the mean of the F1 scores of the classes. Metric `f1`, in percent.
3. `Mean IoU.` on the three datasets: the mean of the intersection over union of the classes. Metric `miou`, in percent.

After these words, `protocol_stated` says which classes the mean covers (for example without the background) or `Classes of the mean not stated.`, then the set, the input size and the backbone when the paper gives them. Two values are comparable only when the classes of the mean agree.

Not recorded: the values per class, the pixel accuracy, other datasets (LFW Part Labels, iBugMask, FASSEG, the datasets of the authors), cross-dataset tests, values on a validation set, on fewer classes or on another split than the one of the dataset, and binary face or hair masks. A method paper has the values of its final models only; when it has several (backbones, input sizes), each result names its model in `method` or in `protocol_stated`.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-24) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | Helen | LaPa | CelebAMask-HQ |
|---|---|---|---|---|---|---|---|---|
| [`2013-smith-exemplar-based`](2013-smith-exemplar-based.yaml) | method | Smith et al. | 2013 | Exemplar-based face parsing | 1 | 1 |  |  |
| [`2015-liu-multi-objective`](2015-liu-multi-objective.yaml) | method | Liu et al. | 2015 | Multi-objective convolutional learning | 2 | 2 |  |  |
| [`2015-zhou-icnn`](2015-zhou-icnn.yaml) | method | Zhou et al. | 2015 | iCNN | 1 | 1 |  |  |
| [`2016-saito-two-stream-deconvolution`](2016-saito-two-stream-deconvolution.yaml) | method | Saito et al. | 2016 | Two-stream deconvolution network | 0 |  |  |  |
| [`2017-guclu-cnnrnngan`](2017-guclu-cnnrnngan.yaml) | method | Güçlü et al. | 2017 | CnnRnnGan | 2 | 2 |  |  |
| [`2017-li-ifan`](2017-li-ifan.yaml) | method | Li et al. | 2017 | iFAN | 1 | 1 |  |  |
| [`2017-liu-rnn-g`](2017-liu-rnn-g.yaml) | method | Liu et al. | 2017 | RNN-G | 1 | 1 |  |  |
| [`2017-zhou-fc-cnn`](2017-zhou-fc-cnn.yaml) | method | Zhou et al. | 2017 | FC-CNN | 1 | 1 |  |  |
| [`2018-nirkin-fcn-face-segmentation`](2018-nirkin-fcn-face-segmentation.yaml) | method | Nirkin et al. | 2018 | FCN face segmentation | 0 |  |  |  |
| [`2019-chu-caricature-domain-adaptation`](2019-chu-caricature-domain-adaptation.yaml) | method | Chu et al. | 2019 | domain adaptation for caricature face parsing | 0 |  |  |  |
| [`2019-khan-msf-crfs`](2019-khan-msf-crfs.yaml) | method | Khan et al. | 2019 | MSF-CRFs | 0 |  |  |  |
| [`2019-khan-msfs-crfs`](2019-khan-msfs-crfs.yaml) | method | Khan et al. | 2019 | MSFS-CRFs | 0 |  |  |  |
| [`2019-lin-roi-tanh-warping`](2019-lin-roi-tanh-warping.yaml) | method | Lin et al. | 2019 | RoI Tanh-warping | 2 | 2 |  |  |
| [`2019-liu-lapa`](2019-liu-lapa.yaml) | dataset | Liu et al. | 2019 |  | 3 | 2 | 1 |  |
| [`2019-ma-tof-hairnet`](2019-ma-tof-hairnet.yaml) | method | Ma et al. | 2019 | ToF-HairNet | 0 |  |  |  |
| [`2019-tkachenka-real-time-hair-segmentation`](2019-tkachenka-real-time-hair-segmentation.yaml) | method | Tkachenka et al. | 2019 | real-time hair segmentation network | 0 |  |  |  |
| [`2020-khan-mcfp-dcnns`](2020-khan-mcfp-dcnns.yaml) | method | Khan et al. | 2020 | MCFP-DCNNs | 0 |  |  |  |
| [`2020-khan-survey`](2020-khan-survey.yaml) | review | Khan et al. | 2020 |  | 0 |  |  |  |
| [`2020-luo-ehanet`](2020-luo-ehanet.yaml) | method | Luo et al. | 2020 | EHANet | 3 | 1 |  | 2 |
| [`2020-masi-structure-via-consensus`](2020-masi-structure-via-consensus.yaml) | method | Masi et al. | 2020 | Structure via Consensus | 0 |  |  |  |
| [`2020-redondo-elfw`](2020-redondo-elfw.yaml) | dataset | Redondo and Gibert | 2020 |  | 0 |  |  |  |
| [`2020-te-eagr`](2020-te-eagr.yaml) | method | Te et al. | 2020 | EAGR | 3 | 1 | 1 | 1 |
| [`2021-lin-rtnet`](2021-lin-rtnet.yaml) | method | Lin et al. | 2021 | RTNet | 3 | 2 | 1 |  |
| [`2021-liu-eanet`](2021-liu-eanet.yaml) | method | Liu et al. | 2021 | EANet | 0 |  |  |  |
| [`2021-te-agrnet`](2021-te-agrnet.yaml) | method | Te et al. | 2021 | AGRNet | 4 | 1 | 2 | 1 |
| [`2021-wei-fsma`](2021-wei-fsma.yaml) | method | Wei et al. | 2021 | FSMA | 0 |  |  |  |
| [`2021-wu-ftn`](2021-wu-ftn.yaml) | method | Wu et al. | 2021 | FTN | 1 |  |  | 1 |
| [`2021-yang-qanet`](2021-yang-qanet.yaml) | method | Yang et al. | 2021 | QANet | 0 |  |  |  |
| [`2021-yin-segmentation-reconstruction-guided`](2021-yin-segmentation-reconstruction-guided.yaml) | method | Yin et al. | 2021 | Segmentation-reconstruction-guided face de-occlusion | 0 |  |  |  |
| [`2021-yin-stn-icnn`](2021-yin-stn-icnn.yaml) | method | Yin et al. | 2021 | STN-iCNN | 1 | 1 |  |  |
| [`2021-yoon-mobile-unet`](2021-yoon-mobile-unet.yaml) | method | Yoon et al. | 2021 | Mobile-Unet | 0 |  |  |  |
| [`2021-zhang-shuffle-transformer`](2021-zhang-shuffle-transformer.yaml) | method | Zhang et al. | 2021 | Shuffle Transformer with Feature Alignment Aggregation | 0 |  |  |  |
| [`2022-tomar-latents2segments`](2022-tomar-latents2segments.yaml) | method | Tomar and Rajagopalan | 2022 | Latents2Segments | 0 |  |  |  |
| [`2022-voo-natocc-randocc`](2022-voo-natocc-randocc.yaml) | dataset | Voo et al. | 2022 |  | 0 |  |  |  |
| [`2022-yin-faceocc`](2022-yin-faceocc.yaml) | dataset | Yin and Chen | 2022 |  | 0 |  |  |  |
| [`2022-yu-hp-capsule`](2022-yu-hp-capsule.yaml) | method | Yu et al. | 2022 | HP-Capsule | 0 |  |  |  |
| [`2022-zheng-dml-csr`](2022-zheng-dml-csr.yaml) | method | Zheng et al. | 2022 | DML-CSR | 6 | 2 | 2 | 2 |
| [`2023-friedman-synthetic-real-gap`](2023-friedman-synthetic-real-gap.yaml) | comparative | Friedman et al. | 2023 |  | 4 |  |  | 4 |
| [`2023-li-mask-fpan`](2023-li-mask-fpan.yaml) | method | Li et al. | 2023 | Mask-FPAN | 0 |  |  |  |
| [`2023-masur-lip-segmentation`](2023-masur-lip-segmentation.yaml) | comparative | Masur et al. | 2023 |  | 0 |  |  |  |
| [`2023-sarkar-fp-liif`](2023-sarkar-fp-liif.yaml) | method | Sarkar et al. | 2023 | FP-LIIF | 7 | 1 | 3 | 3 |
| [`2023-wang-fishfsrnet`](2023-wang-fishfsrnet.yaml) | method | Wang et al. | 2023 | FishFSRNet | 0 |  |  |  |
| [`2023-wang-mcf`](2023-wang-mcf.yaml) | method | Wang et al. | 2023 | Mask Contrastive Face (MCF) | 8 |  | 4 | 4 |
| [`2024-qiu-ftnet`](2024-qiu-ftnet.yaml) | method | Qiu et al. | 2024 | FTNet | 0 |  |  |  |
| [`2025-abraham-multi-objective-homotopy`](2025-abraham-multi-objective-homotopy.yaml) | method | Abraham et al. | 2025 | Homotopy-based multi-objective face parsing | 4 |  |  | 4 |
| [`2025-gahlawat-3dgs-label-refinement`](2025-gahlawat-3dgs-label-refinement.yaml) | method | Gahlawat et al. | 2025 | 3D Gaussian Splatting label refinement | 0 |  |  |  |
| [`2025-kvanchiani-easyportrait`](2025-kvanchiani-easyportrait.yaml) | dataset | Kvanchiani et al. | 2025 |  | 0 |  |  |  |
| [`2025-narayan-segface`](2025-narayan-segface.yaml) | method | Narayan et al. | 2025 | SegFace | 17 | 1 | 8 | 8 |
| [`2025-wang-disfacerep`](2025-wang-disfacerep.yaml) | method | Wang et al. | 2025 | DisFaceRep | 1 |  |  | 1 |
| [`2026-wang-s3pot`](2026-wang-s3pot.yaml) | method | Wang et al. | 2026 | S3POT | 0 |  |  |  |

# Heterogeneous face recognition

Papers on the matching of faces across sensing modalities (near-infrared against visible, thermal against visible, sketch against photo), and the results they report: 78 works (69 method papers, 2 comparative studies, 4 dataset papers, 3 reviews) and 264 values (103 on CASIA-NIR-VIS-2.0, 50 on Oulu-CASIA-NIR-VIS, 49 on BUAA-VisNir, 53 on LAMP-HQ, 9 on CUFSF). 30 works have values; the others are on the task and report only on other datasets or on other measures, which their notes name. No value is checked by a person yet.

Five test sets are recorded: four with near-infrared probes and visible gallery images (`CASIA-NIR-VIS-2.0`, `Oulu-CASIA-NIR-VIS`, `BUAA-VisNir`, `LAMP-HQ`) and one with sketches and photos (`CUFSF`).

1. `accuracy` is the rank-1 identification accuracy in percent.
2. `tar@far1e-2`, `tar@far1e-3` and `tar@far1e-4` are the verification rate in percent at a false accept rate of 1%, 0.1% and 0.01%.
3. On `CASIA-NIR-VIS-2.0` the first words of `protocol_stated` are `Ten folds. ` (the paper says the value is the mean over the ten folds of the protocol of the dataset), `One fold. ` or `Folds not stated. `. On the other sets they are `Split stated. ` or `Split not stated. `, and the rest gives the split, the gallery and the probe set, and whether the model is trained on the training part of the dataset, as far as the paper states them.

Values with different first words are not comparable, and neither are values with and without training on the dataset.

Not recorded: the standard deviation over the folds, other false accept rates, the equal error rate, the area under the curve, rank-5 and rank-10, values on a split of the authors, values on View 1 of CASIA NIR-VIS 2.0, cross-dataset tables, the matching of a sketch or of a photo against synthesized images of the same kind (the recognition test of the papers on face sketch synthesis), CASIA HFB, CUFS, IIIT-D, e-PRIP, Tufts, ARL-VTF, the polarimetric thermal sets, MCXFace, SCface and other datasets, ablation rows and rows of other methods that a paper takes from their papers. A method paper has the values of its final models only; when it has several, each result names its model.

Open points.

1. No thermal test set is recorded, so the papers on thermal against visible matching have no values; Tufts, ARL-VTF and MCXFace are the candidates for a later round.
2. The title search of this topic ran on Crossref and arXiv, and only the papers with a copy on arXiv were read. The publisher open-access copies and most works before 2016 are missing; a second search pass can add them.
3. Many papers do not say whether the value on CASIA NIR-VIS 2.0 is the mean over the ten folds; these have `Folds not stated. `.
4. Whether the recognition test of the sketch synthesis papers (a real sketch against sketches synthesized from the photos) should count as matching across modalities is left open; it is not recorded.
5. The papers of this topic were read by a smaller model than the ones of the first topics; the values were compared with the text of the papers by a script, and the doubtful tables were read again.

The works are the candidates of a title search (Crossref and arXiv, 2026-12-26) that have a copy on arXiv, which was read and can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | CASIA-NIR-VIS-2.0 | Oulu-CASIA-NIR-VIS | BUAA-VisNir | LAMP-HQ | CUFSF |
|---|---|---|---|---|---|---|---|---|---|---|
| [`2014-ghiass-survey`](2014-ghiass-survey.yaml) | review | Ghiass et al. | 2014 |  | 0 |  |  |  |  |  |
| [`2016-ouyang-survey`](2016-ouyang-survey.yaml) | review | Ouyang et al. | 2016 |  | 0 |  |  |  |  |  |
| [`2016-wang-training-free`](2016-wang-training-free.yaml) | method | Wang et al. | 2016 | Training-free synthesized face sketch recognition based on IQA metrics | 0 |  |  |  |  |  |
| [`2017-lezama-hallucination-low-rank`](2017-lezama-hallucination-low-rank.yaml) | method | Lezama et al. | 2017 | Cross-spectral hallucination and low-rank embedding | 3 | 3 |  |  |  |  |
| [`2017-nagpal-deeptransformer`](2017-nagpal-deeptransformer.yaml) | method | Nagpal et al. | 2017 | DeepTransformer | 0 |  |  |  |  |  |
| [`2017-peng-ghfr`](2017-peng-ghfr.yaml) | method | Peng et al. | 2017 | G-HFR | 2 | 1 |  |  |  | 1 |
| [`2017-sarfraz-dpm`](2017-sarfraz-dpm.yaml) | method | Sarfraz and Stiefelhagen | 2017 | Deep Perceptual Mapping (DPM) | 0 |  |  |  |  |  |
| [`2017-zhang-gan-vsf`](2017-zhang-gan-vsf.yaml) | method | Zhang et al. | 2017 | GAN-VSF | 0 |  |  |  |  |  |
| [`2018-chen-pyramid-column`](2018-chen-pyramid-column.yaml) | method | Chen et al. | 2018 | Style transfer with pyramid column feature | 0 |  |  |  |  |  |
| [`2018-di-ap-gan`](2018-di-ap-gan.yaml) | method | Di et al. | 2018 | AP-GAN | 0 |  |  |  |  |  |
| [`2018-iranmanesh-attribute-assisted`](2018-iranmanesh-attribute-assisted.yaml) | method | Iranmanesh et al. | 2018 | Deep coupled network with facial attributes | 0 |  |  |  |  |  |
| [`2018-iranmanesh-cpdcnn`](2018-iranmanesh-cpdcnn.yaml) | method | Iranmanesh et al. | 2018 | CpDCNN | 0 |  |  |  |  |  |
| [`2018-kazemi-attribute-centered`](2018-kazemi-attribute-centered.yaml) | method | Kazemi et al. | 2018 | Attribute-centered loss | 0 |  |  |  |  |  |
| [`2018-kazemi-facial-geometry`](2018-kazemi-facial-geometry.yaml) | method | Kazemi et al. | 2018 | Unsupervised facial geometry learning | 0 |  |  |  |  |  |
| [`2018-riggan-multi-region`](2018-riggan-multi-region.yaml) | method | Riggan et al. | 2018 | Multi-Region Synthesis | 0 |  |  |  |  |  |
| [`2018-song-adfl`](2018-song-adfl.yaml) | method | Song et al. | 2018 | ADFL | 10 | 4 | 3 | 3 |  |  |
| [`2018-wang-ps2-man`](2018-wang-ps2-man.yaml) | method | Wang et al. | 2018 | PS2-MAN | 0 |  |  |  |  |  |
| [`2018-wang-rslcr`](2018-wang-rslcr.yaml) | method | Wang et al. | 2018 | RSLCR | 0 |  |  |  |  |  |
| [`2018-wu-cdl`](2018-wu-cdl.yaml) | method | Wu et al. | 2018 | CDL | 3 | 3 |  |  |  |  |
| [`2018-zhang-multi-stream-feature-level-fusion-gan`](2018-zhang-multi-stream-feature-level-fusion-gan.yaml) | method | Zhang et al. | 2018 | multi-stream feature-level fusion GAN | 0 |  |  |  |  |  |
| [`2018-zhang-tv-gan`](2018-zhang-tv-gan.yaml) | method | Zhang et al. | 2018 | TV-GAN | 0 |  |  |  |  |  |
| [`2019-cao-mmdl`](2019-cao-mmdl.yaml) | method | Cao et al. | 2019 | MMDL | 4 | 2 | 2 |  |  |  |
| [`2019-chen-semi-supervised-sketch-synthesis`](2019-chen-semi-supervised-sketch-synthesis.yaml) | method | Chen et al. | 2019 | semi-supervised sketch synthesis | 0 |  |  |  |  |  |
| [`2019-chen-sg-gan`](2019-chen-sg-gan.yaml) | method | Chen and Ross | 2019 | SG-GAN | 0 |  |  |  |  |  |
| [`2019-cho-relation-module`](2019-cho-relation-module.yaml) | method | Cho et al. | 2019 | Relation Module | 8 | 8 |  |  |  |  |
| [`2019-di-self-attention-guided-gan`](2019-di-self-attention-guided-gan.yaml) | method | Di et al. | 2019 | self-attention guided GAN | 0 |  |  |  |  |  |
| [`2019-fu-dvg`](2019-fu-dvg.yaml) | method | Fu et al. | 2019 | DVG | 16 | 4 | 6 | 6 |  |  |
| [`2019-he-cfc`](2019-he-cfc.yaml) | method | He et al. | 2019 | CFC | 15 | 9 | 3 | 3 |  |  |
| [`2019-he-wcnn`](2019-he-wcnn.yaml) | method | He et al. | 2019 | WCNN | 18 | 6 | 6 | 6 |  |  |
| [`2019-iranmanesh-agc-gan`](2019-iranmanesh-agc-gan.yaml) | method | Iranmanesh and Nasrabadi | 2019 | AGC-GAN | 0 |  |  |  |  |  |
| [`2019-lai-multi-metric`](2019-lai-multi-metric.yaml) | comparative | Lai and Yanushkevich | 2019 |  | 0 |  |  |  |  |  |
| [`2019-peng-sgr-da`](2019-peng-sgr-da.yaml) | method | Peng et al. | 2019 | SGR-DA | 1 |  |  |  |  | 1 |
| [`2019-wu-dvr`](2019-wu-dvr.yaml) | method | Wu et al. | 2019 | DVR | 16 | 4 | 6 | 6 |  |  |
| [`2020-duan-pach`](2020-duan-pach.yaml) | method | Duan et al. | 2020 | PACH | 12 | 6 | 3 | 3 |  |  |
| [`2020-fang-iacyclegan`](2020-fang-iacyclegan.yaml) | method | Fang et al. | 2020 | IACycleGAN | 0 |  |  |  |  |  |
| [`2020-fondje-domain-adaptation`](2020-fondje-domain-adaptation.yaml) | method | Fondje et al. | 2020 | domain adaptation framework | 0 |  |  |  |  |  |
| [`2020-kantarc-deep-autoencoder`](2020-kantarc-deep-autoencoder.yaml) | method | Kantarcı and Ekenel | 2020 | deep autoencoder | 0 |  |  |  |  |  |
| [`2020-le-dblface`](2020-le-dblface.yaml) | method | Le and Kakadiaris | 2020 | DBLFace | 0 |  |  |  |  |  |
| [`2020-wang-ffe-cyclegan`](2020-wang-ffe-cyclegan.yaml) | method | Wang et al. | 2020 | FFE-CycleGAN | 3 |  | 3 |  |  |  |
| [`2020-xu-fan`](2020-xu-fan.yaml) | method | Xu et al. | 2020 | FAN | 8 | 2 | 3 | 3 |  |  |
| [`2021-cheema-unit-class-loss-cmd-block`](2021-cheema-unit-class-loss-cmd-block.yaml) | method | Cheema et al. | 2021 | Unit-Class loss with CMD block | 9 | 9 |  |  |  |  |
| [`2021-cho-rgm`](2021-cho-rgm.yaml) | method | Cho et al. | 2021 | RGM | 4 | 2 |  | 2 |  |  |
| [`2021-di-attribute-guided-synthesis`](2021-di-attribute-guided-synthesis.yaml) | method | Di et al. | 2021 | Attribute Guided Synthesis | 0 |  |  |  |  |  |
| [`2021-di-dal-gan`](2021-di-dal-gan.yaml) | method | Di et al. | 2021 | DAL-GAN | 0 |  |  |  |  |  |
| [`2021-du-hsst`](2021-du-hsst.yaml) | method | Du et al. | 2021 | HSST | 0 |  |  |  |  |  |
| [`2021-faraki-cdt`](2021-faraki-cdt.yaml) | method | Faraki et al. | 2021 | Cross-Domain Triplet (CDT) loss | 3 | 3 |  |  |  |  |
| [`2021-immidisetti-axial-gan`](2021-immidisetti-axial-gan.yaml) | method | Immidisetti et al. | 2021 | Axial-GAN | 0 |  |  |  |  |  |
| [`2021-peri-synthesis-based-approach`](2021-peri-synthesis-based-approach.yaml) | method | Peri et al. | 2021 | synthesis-based approach | 0 |  |  |  |  |  |
| [`2021-poster-large-scale`](2021-poster-large-scale.yaml) | dataset | Poster et al. | 2021 |  | 0 |  |  |  |  |  |
| [`2021-xu-pram`](2021-xu-pram.yaml) | method | Xu et al. | 2021 | PRAM | 5 | 3 |  | 2 |  |  |
| [`2021-yu-lamp-hq`](2021-yu-lamp-hq.yaml) | dataset | Yu et al. | 2021 |  | 42 |  | 3 | 3 | 36 |  |
| [`2021-yu-sca-gan`](2021-yu-sca-gan.yaml) | method | Yu et al. | 2021 | SCA-GAN | 0 |  |  |  |  |  |
| [`2022-bae-bidirectional-collaborative-synthesis`](2022-bae-bidirectional-collaborative-synthesis.yaml) | method | Bae et al. | 2022 | Bidirectional collaborative synthesis network | 0 |  |  |  |  |  |
| [`2022-cao-bcsc-gan`](2022-cao-bcsc-gan.yaml) | method | Cao et al. | 2022 | BCSC-GAN | 0 |  |  |  |  |  |
| [`2022-fu-dvg-face`](2022-fu-dvg-face.yaml) | method | Fu et al. | 2022 | DVG-Face | 9 | 3 | 3 | 3 |  |  |
| [`2022-mei-vpgan`](2022-mei-vpgan.yaml) | method | Mei et al. | 2022 | VPGAN | 0 |  |  |  |  |  |
| [`2022-miao-physically-based-face-rendering`](2022-miao-physically-based-face-rendering.yaml) | method | Miao et al. | 2022 | Physically-based face rendering | 20 | 6 | 4 | 4 | 6 |  |
| [`2022-yang-fsiad`](2022-yang-fsiad.yaml) | method | Yang et al. | 2022 | FSIAD | 17 | 3 | 3 | 3 | 8 |  |
| [`2023-chen-semi-cycle-gan`](2023-chen-semi-cycle-gan.yaml) | method | Chen et al. | 2023 | Semi-Cycle-GAN | 0 |  |  |  |  |  |
| [`2023-dai-slfir`](2023-dai-slfir.yaml) | method | Dai et al. | 2023 | SLFIR | 0 |  |  |  |  |  |
| [`2023-fondje-dpif`](2023-fondje-dpif.yaml) | method | Fondje et al. | 2023 | DPIF | 2 | 2 |  |  |  |  |
| [`2023-george-caim`](2023-george-caim.yaml) | method | George and Marcel | 2023 | CAIM | 1 |  |  |  |  | 1 |
| [`2023-george-pdt`](2023-george-pdt.yaml) | method | George et al. | 2023 | PDT | 4 | 3 |  |  |  | 1 |
| [`2023-nair-t2v-ddpm`](2023-nair-t2v-ddpm.yaml) | method | Nair and Patel | 2023 | T2V-DDPM | 0 |  |  |  |  |  |
| [`2024-george-caim`](2024-george-caim.yaml) | method | George and Marcel | 2024 | CAIM | 4 | 3 |  |  |  | 1 |
| [`2024-george-diu`](2024-george-diu.yaml) | method | George and Marcel | 2024 | DIU | 0 |  |  |  |  |  |
| [`2024-george-ssmb`](2024-george-ssmb.yaml) | method | George and Marcel | 2024 | SSMB | 2 |  |  |  |  | 2 |
| [`2024-tarasiou-lc29`](2024-tarasiou-lc29.yaml) | method | Tarasiou et al. | 2024 | LC-29 (ours) | 10 | 3 | 2 | 2 | 3 |  |
| [`2025-anghelone-survey`](2025-anghelone-survey.yaml) | review | Anghelone et al. | 2025 |  | 0 |  |  |  |  |  |
| [`2025-cai-multi-attribute`](2025-cai-multi-attribute.yaml) | method | Cai et al. | 2025 | multi-attribute guided latent diffusion model | 0 |  |  |  |  |  |
| [`2025-george-xedgeface`](2025-george-xedgeface.yaml) | method | George and Marcel | 2025 | xEdgeFace | 8 | 6 |  |  |  | 2 |
| [`2025-qi-semantic-driven-gan`](2025-qi-semantic-driven-gan.yaml) | method | Qi et al. | 2025 | Semantic-Driven Generative Adversarial Network with Graph Representation Learning | 0 |  |  |  |  |  |
| [`2026-abaare-vtf900`](2026-abaare-vtf900.yaml) | dataset | Abaare et al. | 2026 |  | 0 |  |  |  |  |  |
| [`2026-george-driveface`](2026-george-driveface.yaml) | dataset | George et al. | 2026 |  | 0 |  |  |  |  |  |
| [`2026-george-synthermface`](2026-george-synthermface.yaml) | method | George et al. | 2026 | SynThermFace | 0 |  |  |  |  |  |
| [`2026-li-freqid-control`](2026-li-freqid-control.yaml) | method | Li et al. | 2026 | FreqID-Control | 0 |  |  |  |  |  |
| [`2026-shahreza-mllm`](2026-shahreza-mllm.yaml) | comparative | Shahreza et al. | 2026 |  | 5 | 5 |  |  |  |  |
| [`2026-xia-mtvdiff`](2026-xia-mtvdiff.yaml) | method | Xia et al. | 2026 | MTVDiff | 0 |  |  |  |  |  |

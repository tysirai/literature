# 3D face reconstruction

Papers on the reconstruction of the 3D shape of a face from one image or a few images, and the results they report: 127 works (114 method papers, 4 comparative studies, 4 dataset papers, 5 reviews) and 111 values (57 on NoW, 43 on MICC-Florence, 11 on AFLW2000-3D-Recon). 39 works have values; the others are on the task and report only on other datasets or on other measures, which their notes name. No value is checked by a person yet.

Three test sets are recorded.

1. `NoW`: the NoW benchmark, 2,054 images of 100 subjects with a reference scan each (20 subjects for validation, 80 for the test). `median_error` is the median and `mae` the mean of the distances between the scan and the reconstructed face, in millimetres. The first words of `protocol_stated` are `Test set. `, `Validation set. ` or `Set not stated. `, and the rest says whether the evaluation is the non-metrical one (alignment with scale) or the metrical one.
2. `MICC-Florence`: 53 subjects with a 3D scan and videos in three conditions. `rmse` is the root mean squared distance and `mae` the mean distance to the scan, in millimetres, with the first words `Cooperative. `, `Indoor. `, `Outdoor. `, `All conditions. ` or `Condition not stated. `. `nme` is the normalized mean error in percent, in most papers on images rendered from the scans (first words `Rendered scans. `), a protocol that several papers on dense face alignment use.
3. `AFLW2000-3D-Recon`: the 2,000 images of AFLW2000-3D, here for the dense 3D reconstruction. `nme` is the normalized mean error over the points of the face in percent (first words `Dense 3D. `); `protocol_stated` gives the reference length and the number of points as far as the paper states them.

Values with different first words are not comparable, and on NoW the validation set and the test set are not comparable either. A mean distance is recorded as `mae` only when the paper names it a mean, and a value printed in the legend of a figure is recorded with the legend as source.

Not recorded: the standard deviation of the error, values on a part of a dataset chosen by the authors, the error of the 68 landmarks and the dense face alignment error on AFLW2000-3D (they belong to face alignment), the REALY benchmark, FaceScape, Stirling, BU-3DFE, Bosphorus, FaceWarehouse, CoMA and other datasets, image measures of the rendered face, ablation rows and rows of other methods that a method paper takes from their papers. A method paper has the values of its final models only; when it has several, each result names its model.

Open points.

1. Many papers on NoW do not say whether the values are from the validation set or the test set; these have `Set not stated. `.
2. REALY is reported by several recent papers and could become a dataset of this topic in a later round.
3. Less than half of the works have values: the older papers report on synthetic data or on scans of their own, and the papers on texture and reflectance report image measures.
4. On AFLW2000-3D the reference shapes are fitted models and the papers differ in the reference length, the number of points and the alignment.
5. The papers of this topic were read by a smaller model than the ones of the first topics; the values were compared with the text of the papers by a script, and the doubtful tables and the legends of figures were read again on the page.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-26) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | NoW | MICC-Florence | AFLW2000-3D-Recon |
|---|---|---|---|---|---|---|---|---|
| [`2013-aldrian-inverse-rendering`](2013-aldrian-inverse-rendering.yaml) | method | Aldrian and Smith | 2013 | inverse rendering with a 3D Morphable Model | 0 |  |  |  |
| [`2015-huber-3dmm-local-features`](2015-huber-3dmm-local-features.yaml) | method | Huber et al. | 2015 | 3DMM fitting with local features | 0 |  |  |  |
| [`2016-richardson-cnn-synthetic-data`](2016-richardson-cnn-synthetic-data.yaml) | method | Richardson et al. | 2016 | CNN trained on synthetic data | 0 |  |  |  |
| [`2016-zhu-3ddfa`](2016-zhu-3ddfa.yaml) | method | Zhu et al. | 2016 | 3DDFA | 0 |  |  |  |
| [`2017-anbarjafari-region-best-fit-blending`](2017-anbarjafari-region-best-fit-blending.yaml) | method | Anbarjafari et al. | 2017 | Region Based Best Fit Blending | 0 |  |  |  |
| [`2017-bas-3dmm-stn`](2017-bas-3dmm-stn.yaml) | method | Bas et al. | 2017 | 3DMM-STN | 0 |  |  |  |
| [`2017-bas-icef`](2017-bas-icef.yaml) | method | Bas et al. | 2017 | Iterated Closest Edge Fitting (ICEF) | 0 |  |  |  |
| [`2017-dou-uh-e2far`](2017-dou-uh-e2far.yaml) | method | Dou et al. | 2017 | UH-E2FAR | 0 |  |  |  |
| [`2017-hu-eso`](2017-hu-eso.yaml) | method | Hu et al. | 2017 | Efficient Stepwise Optimisation (ESO) | 0 |  |  |  |
| [`2017-jackson-vrn`](2017-jackson-vrn.yaml) | method | Jackson et al. | 2017 | VRN | 6 |  | 3 | 3 |
| [`2017-laine-cnn-performance-capture`](2017-laine-cnn-performance-capture.yaml) | method | Laine et al. | 2017 | Deep CNN facial performance capture | 0 |  |  |  |
| [`2017-liu-cascaded-shape-regression`](2017-liu-cascaded-shape-regression.yaml) | method | Liu et al. | 2017 | cascaded regression in shape space | 0 |  |  |  |
| [`2017-liu-defa`](2017-liu-defa.yaml) | method | Liu et al. | 2017 | DeFA | 0 |  |  |  |
| [`2017-richardson-coarse-fine`](2017-richardson-coarse-fine.yaml) | method | Richardson et al. | 2017 | CoarseNet and FineNet | 0 |  |  |  |
| [`2017-tewari-mofa`](2017-tewari-mofa.yaml) | method | Tewari et al. | 2017 | MoFA | 0 |  |  |  |
| [`2017-tran-cnn3dmm`](2017-tran-cnn3dmm.yaml) | method | Tran et al. | 2017 | CNN3DMM | 2 |  | 2 |  |
| [`2018-feng-facelfnet`](2018-feng-facelfnet.yaml) | method | Feng et al. | 2018 | FaceLFnet | 0 |  |  |  |
| [`2018-feng-prn`](2018-feng-prn.yaml) | method | Feng et al. | 2018 | PRN | 2 |  | 1 | 1 |
| [`2018-genova-unsupervised-3dmm-regression`](2018-genova-unsupervised-3dmm-regression.yaml) | method | Genova et al. | 2018 | unsupervised 3DMM regression | 3 |  | 3 |  |
| [`2018-jiang-coarse-medium-fine`](2018-jiang-coarse-medium-fine.yaml) | method | Jiang et al. | 2018 | coarse, medium and fine face construction | 1 |  | 1 |  |
| [`2018-tewari-multi-level-face-model`](2018-tewari-multi-level-face-model.yaml) | method | Tewari et al. | 2018 | Multi-level face model | 0 |  |  |  |
| [`2018-tran-deep-bump-maps`](2018-tran-deep-bump-maps.yaml) | method | Tran et al. | 2018 | deep bump map estimation | 0 |  |  |  |
| [`2019-bao-blendshape-muscle-model`](2019-bao-blendshape-muscle-model.yaml) | method | Bao et al. | 2019 | Blendshape-driven muscle model | 0 |  |  |  |
| [`2019-bas-snls`](2019-bas-snls.yaml) | method | Bas and Smith | 2019 | SNLS | 0 |  |  |  |
| [`2019-chinaev-mobileface`](2019-chinaev-mobileface.yaml) | method | Chinaev et al. | 2019 | MobileFace | 0 |  |  |  |
| [`2019-deng-r-net`](2019-deng-r-net.yaml) | method | Deng et al. | 2019 | R-Net | 7 |  | 7 |  |
| [`2019-liu-nonlinear-3d-face-model`](2019-liu-nonlinear-3d-face-model.yaml) | method | Liu et al. | 2019 | Nonlinear 3D face model from raw scans | 0 |  |  |  |
| [`2019-ploumpis-cfhm`](2019-ploumpis-cfhm.yaml) | method | Ploumpis et al. | 2019 | CFHM | 0 |  |  |  |
| [`2019-sahasrabudhe-lifting-autoencoders`](2019-sahasrabudhe-lifting-autoencoders.yaml) | method | Sahasrabudhe et al. | 2019 | Lifting AutoEncoders | 0 |  |  |  |
| [`2019-sanyal-ringnet`](2019-sanyal-ringnet.yaml) | method | Sanyal et al. | 2019 | RingNet | 2 | 2 |  |  |
| [`2019-wei-graph-convolution-network`](2019-wei-graph-convolution-network.yaml) | method | Wei et al. | 2019 | Graph convolution network | 0 |  |  |  |
| [`2019-wu-cascaded-regression-landmark-displacement`](2019-wu-cascaded-regression-landmark-displacement.yaml) | method | Wu et al. | 2019 | Cascaded regression using landmark displacement | 0 |  |  |  |
| [`2019-xing-self-supervised-bootstrap`](2019-xing-self-supervised-bootstrap.yaml) | method | Xing et al. | 2019 | Self-supervised bootstrap | 1 |  | 1 |  |
| [`2020-afzal-distinctive-features`](2020-afzal-distinctive-features.yaml) | method | Afzal et al. | 2020 | Distinctive features on the Basel face model | 0 |  |  |  |
| [`2020-chen-3dmm-uv-displacement-map`](2020-chen-3dmm-uv-displacement-map.yaml) | method | Chen et al. | 2020 | 3DMM-based coarse model and a displacement map in UV-space | 0 |  |  |  |
| [`2020-egger-survey`](2020-egger-survey.yaml) | review | Egger et al. | 2020 |  | 0 |  |  |  |
| [`2020-guo-3ddfa-v2`](2020-guo-3ddfa-v2.yaml) | method | Guo et al. | 2020 | 3DDFA-V2 | 4 |  | 2 | 2 |
| [`2020-koizumi-dense-face-alignment`](2020-koizumi-dense-face-alignment.yaml) | method | Koizumi and Smith | 2020 | Unsupervised, model-based dense face alignment | 2 | 2 |  |  |
| [`2020-shang-mgcnet`](2020-shang-mgcnet.yaml) | method | Shang et al. | 2020 | MGCNet | 3 |  | 3 |  |
| [`2020-vesdapunt-jnr`](2020-vesdapunt-jnr.yaml) | method | Vesdapunt et al. | 2020 | JNR | 0 |  |  |  |
| [`2021-bai-in-network-optimization`](2021-bai-in-network-optimization.yaml) | method | Bai et al. | 2021 | in-network optimization | 1 | 1 |  |  |
| [`2021-dib-ray-tracing`](2021-dib-ray-tracing.yaml) | method | Dib et al. | 2021 | self-supervised differentiable ray tracing | 2 | 2 |  |  |
| [`2021-feng-deca`](2021-feng-deca.yaml) | method | Feng et al. | 2021 | DECA | 2 | 2 |  |  |
| [`2021-fu-survey`](2021-fu-survey.yaml) | review | Fu et al. | 2021 |  | 0 |  |  |  |
| [`2021-guo-diverse-sources`](2021-guo-diverse-sources.yaml) | method | Guo et al. | 2021 | learning face shape from diverse sources | 1 |  | 1 |  |
| [`2021-jung-b-spline-ffd`](2021-jung-b-spline-ffd.yaml) | method | Jung et al. | 2021 | B-spline FFD | 0 |  |  |  |
| [`2021-liu-pgn`](2021-liu-pgn.yaml) | method | Liu et al. | 2021 | PGN | 3 |  | 2 | 1 |
| [`2021-lium-2-input-method`](2021-lium-2-input-method.yaml) | method | Lium et al. | 2021 | 2-input method | 0 |  |  |  |
| [`2021-morales-survey-3d`](2021-morales-survey-3d.yaml) | review | Morales et al. | 2021 |  | 0 |  |  |  |
| [`2021-ploumpis-uhm`](2021-ploumpis-uhm.yaml) | method | Ploumpis et al. | 2021 | Universal Head Model (UHM) | 0 |  |  |  |
| [`2021-r-complete-3dmm`](2021-r-complete-3dmm.yaml) | method | R et al. | 2021 | complete 3D morphable face models | 0 |  |  |  |
| [`2021-ruan-sadrnet`](2021-ruan-sadrnet.yaml) | method | Ruan et al. | 2021 | SADRNet | 2 |  | 1 | 1 |
| [`2021-sutherland-single-scan-3dmm`](2021-sutherland-single-scan-3dmm.yaml) | method | Sutherland et al. | 2021 | single-scan 3DMM | 0 |  |  |  |
| [`2021-tiwari-rogue`](2021-tiwari-rogue.yaml) | method | Tiwari et al. | 2021 | ROGUE | 2 | 2 |  |  |
| [`2021-tu-2dasl`](2021-tu-2dasl.yaml) | method | Tu et al. | 2021 | 2DASL | 1 |  |  | 1 |
| [`2021-wen-cest`](2021-wen-cest.yaml) | method | Wen et al. | 2021 | CEST | 2 |  | 1 | 1 |
| [`2021-yenamandra-i3dmm`](2021-yenamandra-i3dmm.yaml) | method | Yenamandra et al. | 2021 | i3DMM | 0 |  |  |  |
| [`2021-zhang-brief-review`](2021-zhang-brief-review.yaml) | review | Zhang et al. | 2021 |  | 0 |  |  |  |
| [`2021-zhang-lap`](2021-zhang-lap.yaml) | method | Zhang et al. | 2021 | LAP | 0 |  |  |  |
| [`2021-zhao-generative-parsing`](2021-zhao-generative-parsing.yaml) | method | Zhao and Qi | 2021 | Generative face parsing map guided 3D face reconstruction | 0 |  |  |  |
| [`2022-chai-realy`](2022-chai-realy.yaml) | dataset | Chai et al. | 2022 |  | 0 |  |  |  |
| [`2022-danecek-emoca`](2022-danecek-emoca.yaml) | method | Danecek et al. | 2022 | EMOCA | 0 |  |  |  |
| [`2022-guo-jmlr`](2022-guo-jmlr.yaml) | method | Guo et al. | 2022 | JMLR | 0 |  |  |  |
| [`2022-lin-affine-convolutional`](2022-lin-affine-convolutional.yaml) | method | Lin et al. | 2022 | Affine Convolutional Networks | 0 |  |  |  |
| [`2022-meng-aggregation-cnn-gcn`](2022-meng-aggregation-cnn-gcn.yaml) | method | Meng et al. | 2022 | Aggregation CNN-GCN | 1 |  | 1 |  |
| [`2022-morales-babynet`](2022-morales-babynet.yaml) | method | Morales et al. | 2022 | BabyNet | 0 |  |  |  |
| [`2022-wood-dense-landmarks`](2022-wood-dense-landmarks.yaml) | method | Wood et al. | 2022 | 3D Face Reconstruction with Dense Landmarks | 10 | 4 | 6 |  |
| [`2022-zhao-bump-map`](2022-zhao-bump-map.yaml) | method | Zhao and Qi | 2022 | Bump-map 3D face reconstruction | 0 |  |  |  |
| [`2022-zhao-contour-guided`](2022-zhao-contour-guided.yaml) | method | Zhao et al. | 2022 | Contour-guided 3D face reconstruction | 0 |  |  |  |
| [`2022-zhao-df-mvr`](2022-zhao-df-mvr.yaml) | method | Zhao et al. | 2022 | DF-MVR | 0 |  |  |  |
| [`2022-zhao-generative-landmarks`](2022-zhao-generative-landmarks.yaml) | method | Zhao and Qi | 2022 | Generative landmarks guided eyeglasses removal | 0 |  |  |  |
| [`2022-zielonka-mica`](2022-zielonka-mica.yaml) | method | Zielonka et al. | 2022 | MICA | 4 | 4 |  |  |
| [`2023-bai-ffhq-uv`](2023-bai-ffhq-uv.yaml) | dataset | Bai et al. | 2023 |  | 0 |  |  |  |
| [`2023-chai-hiface`](2023-chai-hiface.yaml) | method | Chai et al. | 2023 | HiFace | 0 |  |  |  |
| [`2023-dib-s2f2`](2023-dib-s2f2.yaml) | method | Dib et al. | 2023 | S2F2 | 2 | 2 |  |  |
| [`2023-guo-rafare`](2023-guo-rafare.yaml) | method | Guo et al. | 2023 | RAFaRe | 0 |  |  |  |
| [`2023-han-3d-morphable-face-reflectance-model`](2023-han-3d-morphable-face-reflectance-model.yaml) | method | Han et al. | 2023 | 3D morphable face reflectance model | 2 | 2 |  |  |
| [`2023-jiang-sphere-face-model`](2023-jiang-sphere-face-model.yaml) | method | Jiang et al. | 2023 | Sphere Face Model | 0 |  |  |  |
| [`2023-kao-perspnet`](2023-kao-perspnet.yaml) | method | Kao et al. | 2023 | PerspNet | 0 |  |  |  |
| [`2023-kumar-disjoint-pose`](2023-kumar-disjoint-pose.yaml) | method | Kumar et al. | 2023 | Disjoint pose and shape | 0 |  |  |  |
| [`2023-lattas-fitme`](2023-lattas-fitme.yaml) | method | Lattas et al. | 2023 | FitMe | 0 |  |  |  |
| [`2023-lei-hrn`](2023-lei-hrn.yaml) | method | Lei et al. | 2023 | HRN | 0 |  |  |  |
| [`2023-li-dsfnet`](2023-li-dsfnet.yaml) | method | Li et al. | 2023 | DSFNet | 1 |  |  | 1 |
| [`2023-lu-wcpa-challenge`](2023-lu-wcpa-challenge.yaml) | comparative | Lu and Wei | 2023 |  | 0 |  |  |  |
| [`2023-otto-perceptual-shape-loss`](2023-otto-perceptual-shape-loss.yaml) | method | Otto et al. | 2023 | Perceptual shape loss (PSL) | 8 | 8 |  |  |
| [`2023-rowan-controlface`](2023-rowan-controlface.yaml) | method | Rowan et al. | 2023 | ControlFace | 2 | 2 |  |  |
| [`2023-yang-asm`](2023-yang-asm.yaml) | method | Yang et al. | 2023 | ASM | 2 |  | 2 |  |
| [`2023-you-mobile-facernet`](2023-you-mobile-facernet.yaml) | method | You et al. | 2023 | Mobile-FaceRNet | 0 |  |  |  |
| [`2023-youwang-neuface`](2023-youwang-neuface.yaml) | dataset | Youwang et al. | 2023 |  | 4 | 4 |  |  |
| [`2023-yu-ue3dst`](2023-yu-ue3dst.yaml) | method | Yu et al. | 2023 | UE3DST framework | 0 |  |  |  |
| [`2023-zhu-facescape-3d`](2023-zhu-facescape-3d.yaml) | dataset | Zhu et al. | 2023 |  | 0 |  |  |  |
| [`2023-zhu-fgnet`](2023-zhu-fgnet.yaml) | method | Zhu et al. | 2023 | FGNet | 0 |  |  |  |
| [`2024-baert-spark`](2024-baert-spark.yaml) | method | Baert et al. | 2024 | SPARK | 0 |  |  |  |
| [`2024-das-3d-gantex`](2024-das-3d-gantex.yaml) | method | Das et al. | 2024 | 3D-GANTex | 0 |  |  |  |
| [`2024-diao-review`](2024-diao-review.yaml) | review | Diao et al. | 2024 |  | 0 |  |  |  |
| [`2024-luo-splatface`](2024-luo-splatface.yaml) | method | Luo et al. | 2024 | SplatFace | 0 |  |  |  |
| [`2024-rai-controllable-generative-face`](2024-rai-controllable-generative-face.yaml) | method | Rai et al. | 2024 | 3D controllable generative face model | 4 | 4 |  |  |
| [`2024-retsinas-smirk`](2024-retsinas-smirk.yaml) | method | Retsinas et al. | 2024 | SMIRK | 0 |  |  |  |
| [`2024-selvaraju-ofer`](2024-selvaraju-ofer.yaml) | method | Selvaraju et al. | 2024 | OFER | 4 | 4 |  |  |
| [`2024-wang-elam-ldl`](2024-wang-elam-ldl.yaml) | method | Wang and Liu | 2024 | Eye Landmark Adjustment Module (ELAM) and Local Dynamic Loss (LDL) | 2 | 2 |  |  |
| [`2024-wang-facegpt`](2024-wang-facegpt.yaml) | method | Wang et al. | 2024 | FaceGPT | 0 |  |  |  |
| [`2024-wang-prdl`](2024-wang-prdl.yaml) | method | Wang et al. | 2024 | PRDL (Part Re-projection Distance Loss) | 0 |  |  |  |
| [`2024-wu-vgg-tex`](2024-wu-vgg-tex.yaml) | method | Wu et al. | 2024 | VGG-Tex | 2 | 2 |  |  |
| [`2024-xu-spectral-based-graph-convolution-encoder`](2024-xu-spectral-based-graph-convolution-encoder.yaml) | method | Xu et al. | 2024 | Spectral-Based Graph Convolution Encoder | 4 | 4 |  |  |
| [`2024-zheng-mfnet`](2024-zheng-mfnet.yaml) | method | Zheng et al. | 2024 | MFNet | 0 |  |  |  |
| [`2025-cao-mlanet`](2025-cao-mlanet.yaml) | method | Cao | 2025 | MLANet | 3 |  | 3 |  |
| [`2025-cao-msma`](2025-cao-msma.yaml) | method | Cao | 2025 | MSMA | 3 |  | 3 |  |
| [`2025-giebenhain-pixel3dmm`](2025-giebenhain-pixel3dmm.yaml) | method | Giebenhain et al. | 2025 | Pixel3DMM | 2 | 2 |  |  |
| [`2025-heredia-lidon-evaluation-methodology`](2025-heredia-lidon-evaluation-methodology.yaml) | comparative | Heredia-Lidón et al. | 2025 |  | 0 |  |  |  |
| [`2025-ling-fields`](2025-ling-fields.yaml) | method | Ling et al. | 2025 | FIELDS | 0 |  |  |  |
| [`2025-sariyanidi-3d-reconstruction`](2025-sariyanidi-3d-reconstruction.yaml) | comparative | Sariyanidi et al. | 2025 |  | 0 |  |  |  |
| [`2025-wang-srm-hair`](2025-wang-srm-hair.yaml) | method | Wang et al. | 2025 | SRM-Hair | 0 |  |  |  |
| [`2025-zhao-contour-guided`](2025-zhao-contour-guided.yaml) | method | Zhao | 2025 | Contour-guided 3D face reconstruction | 0 |  |  |  |
| [`2025-zhao-geometry-aware`](2025-zhao-geometry-aware.yaml) | method | Zhao | 2025 | Geometry-aware face reconstruction under occluded scenes | 0 |  |  |  |
| [`2026-chandran-cube`](2026-chandran-cube.yaml) | method | Chandran et al. | 2026 | CUBE | 0 |  |  |  |
| [`2026-chong-learnable-perspective`](2026-chong-learnable-perspective.yaml) | method | Chong and Nakajima | 2026 | Learnable perspective projection | 0 |  |  |  |
| [`2026-dai-uvapm`](2026-dai-uvapm.yaml) | method | Dai et al. | 2026 | UVAPM coarse-to-fine albedo generation | 0 |  |  |  |
| [`2026-huang-nervface`](2026-huang-nervface.yaml) | method | Huang et al. | 2026 | NERVFace | 0 |  |  |  |
| [`2026-hussain-facesnap`](2026-hussain-facesnap.yaml) | method | Hussain et al. | 2026 | FaceSnap | 0 |  |  |  |
| [`2026-kanaya-profile3dmm`](2026-kanaya-profile3dmm.yaml) | method | Kanaya and Saito | 2026 | Profile3DMM | 0 |  |  |  |
| [`2026-kocasar-face-anything`](2026-kocasar-face-anything.yaml) | method | Kocasarı et al. | 2026 | Face Anything | 0 |  |  |  |
| [`2026-kumar-visibility-guided`](2026-kumar-visibility-guided.yaml) | method | Kumar and Zuo | 2026 | Visibility-guided temporal transformer | 0 |  |  |  |
| [`2026-li-realdenseface`](2026-li-realdenseface.yaml) | method | Li et al. | 2026 | RealDenseFace | 2 | 2 |  |  |
| [`2026-ming-uvfacefusion`](2026-ming-uvfacefusion.yaml) | method | Ming et al. | 2026 | UVFaceFusion | 0 |  |  |  |
| [`2026-shilova-curvature-aware`](2026-shilova-curvature-aware.yaml) | comparative | Shilova et al. | 2026 |  | 0 |  |  |  |
| [`2026-sribabu-flinch`](2026-sribabu-flinch.yaml) | method | Sribabu et al. | 2026 | FLINCH | 0 |  |  |  |
| [`2026-zhu-kaolrm`](2026-zhu-kaolrm.yaml) | method | Zhu et al. | 2026 | KaoLRM | 0 |  |  |  |

# Monocular depth estimation

Papers on monocular depth estimation, where a model returns a depth map from a single colour image, and the results they report: 130 works (126 method papers, 2 comparative studies, 2 reviews) and 626 values (426 on KITTI-Eigen, 200 on NYU-Depth-v2). 109 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Two datasets and two metrics are recorded: the mean absolute relative error (`abs_rel`) and the root mean squared error of the depth (`rmse`). The values are as the paper prints them, not in percent, and `protocol_stated` names the unit.

1. `KITTI-Eigen`: the test images of the Eigen split of KITTI. `protocol_stated` starts with `Eigen split.` and the maximum depth of the evaluation (`Cap 80 m.`, `Cap 50 m.` or `Cap not stated.`).
2. `NYU-Depth-v2`: the official test set of 654 images. `protocol_stated` starts with `Test set.`.

The next sentences are the training (`Supervised.`, `Self-supervised.`, `Zero-shot.` or `Training not stated.`) and the unit: `Unit m.` or `Unit not stated.` for `rmse`, and `Ratio.` or `Percent.` for `abs_rel`. The words of the paper follow: the backbone, the kind of self-supervision, extra data, the ground truth and the crop on KITTI, the alignment at test time. Two values are comparable only when the split, the cap, the training and the unit agree; the ground truth of KITTI (raw lidar or the improved one) and the alignment of zero-shot models differ between papers too.

Not recorded: the threshold accuracies, the squared relative error and the logarithmic errors, the online KITTI depth prediction benchmark, other splits and other datasets (Make3D, Cityscapes, DDAD, ScanNet), depth from several images at test time, KITTI values against a ground truth filled by colorization. A KITTI table counts as the Eigen split when the paper names the split, cites Eigen et al. for it, or tests on its 697 images (652 with the improved ground truth); a value on NYU Depth v2 is recorded only when the paper names the official test set. A method paper has the values of its final models only, at most three per dataset and kind of training; each result names its model in `method` when there are several.

The works are the most cited candidates of an abstract search on arXiv (2026-12-25, citation counts of Semantic Scholar), and a list of known papers matched by their title on arXiv, so papers without an arXiv copy are missing. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | KITTI-Eigen | NYU-Depth-v2 |
|---|---|---|---|---|---|---|---|
| [`2014-eigen-common-multi-scale`](2014-eigen-common-multi-scale.yaml) | method | Eigen and Fergus | 2014 | Multi-scale convolutional network | 4 |  | 4 |
| [`2014-eigen-multi-scale`](2014-eigen-multi-scale.yaml) | method | Eigen et al. | 2014 | Multi-Scale Deep Network | 2 |  | 2 |
| [`2016-chakrabarti-overcomplete`](2016-chakrabarti-overcomplete.yaml) | method | Chakrabarti et al. | 2016 | Harmonizing Overcomplete Local Network Predictions | 2 |  | 2 |
| [`2016-garg-unsupervised-cnn`](2016-garg-unsupervised-cnn.yaml) | method | Garg et al. | 2016 | Unsupervised CNN for single view depth estimation | 2 | 2 |  |
| [`2016-laina-resnet-upproj`](2016-laina-resnet-upproj.yaml) | method | Laina et al. | 2016 | ResNet-UpProj | 2 |  | 2 |
| [`2016-liu-dcnf-fcsp`](2016-liu-dcnf-fcsp.yaml) | method | Liu et al. | 2016 | DCNF-FCSP | 4 | 2 | 2 |
| [`2016-uhrig-pixel-level-encoding`](2016-uhrig-pixel-level-encoding.yaml) | method | Uhrig et al. | 2016 | Pixel-level Encoding and Depth Layering | 0 |  |  |
| [`2017-godard-monodepth`](2017-godard-monodepth.yaml) | method | Godard et al. | 2017 | monodepth | 6 | 6 |  |
| [`2017-kuznietsov-semi-supervised`](2017-kuznietsov-semi-supervised.yaml) | method | Kuznietsov et al. | 2017 | Semi-supervised deep learning | 2 | 2 |  |
| [`2017-li-dilated-residual`](2017-li-dilated-residual.yaml) | method | Li et al. | 2017 | Dilated deep residual CNN with soft-weight-sum inference | 2 |  | 2 |
| [`2017-li-hierarchical-fusion`](2017-li-hierarchical-fusion.yaml) | method | Li et al. | 2017 | Hierarchical fusion of dilated CNNs with soft-weighted-sum inference | 2 |  | 2 |
| [`2017-ma-sparse-to-dense`](2017-ma-sparse-to-dense.yaml) | method | Ma and Karaman | 2017 | Sparse-to-Dense | 2 |  | 2 |
| [`2017-yang-depth-normal`](2017-yang-depth-normal.yaml) | method | Yang et al. | 2017 | Edge-aware Depth-Normal Consistency | 2 | 2 |  |
| [`2017-zhou-sfmlearner`](2017-zhou-sfmlearner.yaml) | method | Zhou et al. | 2017 | SfMLearner | 6 | 6 |  |
| [`2018-fu-dorn`](2018-fu-dorn.yaml) | method | Fu et al. | 2018 | DORN | 6 | 4 | 2 |
| [`2018-hu-feature-fusion`](2018-hu-feature-fusion.yaml) | method | Hu et al. | 2018 | Multi-scale feature fusion and refinement network | 6 |  | 6 |
| [`2018-mahjourian-3d-geometric-constraints`](2018-mahjourian-3d-geometric-constraints.yaml) | method | Mahjourian et al. | 2018 | 3D geometric constraints | 4 | 4 |  |
| [`2018-poggi-3net`](2018-poggi-3net.yaml) | method | Poggi et al. | 2018 | 3Net | 6 | 6 |  |
| [`2018-poggi-pyd-net`](2018-poggi-pyd-net.yaml) | method | Poggi et al. | 2018 | PyD-Net | 6 | 6 |  |
| [`2018-ramirez-semantic-mono-depth`](2018-ramirez-semantic-mono-depth.yaml) | method | Ramirez et al. | 2018 | Semantics-aided semi-supervised monocular depth estimation | 0 |  |  |
| [`2018-xu-multi-scale-crf`](2018-xu-multi-scale-crf.yaml) | method | Xu et al. | 2018 | Multi-scale continuous CRF (MSCRF) | 10 | 4 | 6 |
| [`2018-xu-structured-attention`](2018-xu-structured-attention.yaml) | method | Xu et al. | 2018 | Structured attention guided convolutional neural fields | 4 | 2 | 2 |
| [`2018-yin-geonet`](2018-yin-geonet.yaml) | method | Yin and Shi | 2018 | GeoNet | 6 | 6 |  |
| [`2019-bian-scale-consistent-depth`](2019-bian-scale-consistent-depth.yaml) | method | Bian et al. | 2019 | Geometry consistency loss with self-discovered mask | 4 | 4 |  |
| [`2019-chen-glnet`](2019-chen-glnet.yaml) | method | Chen et al. | 2019 | GLNet | 2 | 2 |  |
| [`2019-chen-sarpn`](2019-chen-sarpn.yaml) | method | Chen et al. | 2019 | SARPN | 2 |  | 2 |
| [`2019-dijk-depth-cues`](2019-dijk-depth-cues.yaml) | comparative | Dijk and Croon | 2019 |  | 0 |  |  |
| [`2019-gordon-videos-in-the-wild`](2019-gordon-videos-in-the-wild.yaml) | method | Gordon et al. | 2019 | Depth from videos in the wild | 4 | 4 |  |
| [`2019-lee-local-planar-guidance`](2019-lee-local-planar-guidance.yaml) | method | Lee et al. | 2019 | Local planar guidance | 13 | 6 | 7 |
| [`2019-pillai-superdepth`](2019-pillai-superdepth.yaml) | method | Pillai et al. | 2019 | SuperDepth | 2 | 2 |  |
| [`2019-pilzer-refine-and-distill`](2019-pilzer-refine-and-distill.yaml) | method | Pilzer et al. | 2019 | Refine and Distill | 4 | 4 |  |
| [`2019-ramamonjisoa-sharpnet`](2019-ramamonjisoa-sharpnet.yaml) | method | Ramamonjisoa and Lepetit | 2019 | SharpNet | 0 |  |  |
| [`2019-watson-depth-hints`](2019-watson-depth-hints.yaml) | method | Watson et al. | 2019 | Depth Hints | 6 | 6 |  |
| [`2019-wofk-fastdepth`](2019-wofk-fastdepth.yaml) | method | Wofk et al. | 2019 | FastDepth | 1 |  | 1 |
| [`2019-wong-bilateral-cyclic-constraint`](2019-wong-bilateral-cyclic-constraint.yaml) | method | Wong and Soatto | 2019 | Bilateral cyclic constraint and adaptive regularization | 6 | 6 |  |
| [`2019-yin-virtual-normal`](2019-yin-virtual-normal.yaml) | method | Yin et al. | 2019 | Virtual normal loss (VNL) | 6 | 2 | 4 |
| [`2020-gonzalez-fal-net`](2020-gonzalez-fal-net.yaml) | method | Gonzalez and Kim | 2020 | FAL-net | 12 | 12 |  |
| [`2020-guizilini-packnet-sfm`](2020-guizilini-packnet-sfm.yaml) | method | Guizilini et al. | 2020 | PackNet-SfM | 10 | 10 |  |
| [`2020-huynh-dav`](2020-huynh-dav.yaml) | method | Huynh et al. | 2020 | DAV | 2 |  | 2 |
| [`2020-johnston-self-attention-ddv`](2020-johnston-self-attention-ddv.yaml) | method | Johnston and Carneiro | 2020 | Self-attention and discrete disparity volume | 4 | 4 |  |
| [`2020-klingner-sgdepth`](2020-klingner-sgdepth.yaml) | method | Klingner et al. | 2020 | SGDepth | 4 | 4 |  |
| [`2020-lyu-hr-depth`](2020-lyu-hr-depth.yaml) | method | Lyu et al. | 2020 | HR-Depth | 6 | 6 |  |
| [`2020-poggi-self-teaching`](2020-poggi-self-teaching.yaml) | method | Poggi et al. | 2020 | Self-Teaching (Monodepth2-Self) | 13 | 13 |  |
| [`2020-shu-feature-metric`](2020-shu-feature-metric.yaml) | method | Shu et al. | 2020 | Feature-metric loss | 4 | 4 |  |
| [`2021-aich-banet`](2021-aich-banet.yaml) | method | Aich et al. | 2021 | BANet | 0 |  |  |
| [`2021-bian-sc-depth`](2021-bian-sc-depth.yaml) | method | Bian et al. | 2021 | SC-Depth | 12 | 6 | 6 |
| [`2021-chen-acan`](2021-chen-acan.yaml) | method | Chen et al. | 2021 | ACAN | 8 | 4 | 4 |
| [`2021-ji-monoindoor`](2021-ji-monoindoor.yaml) | method | Ji et al. | 2021 | MonoIndoor | 2 |  | 2 |
| [`2021-jung-fsre-depth`](2021-jung-fsre-depth.yaml) | method | Jung et al. | 2021 | FSRE-Depth | 4 | 4 |  |
| [`2021-lee-insta-dm`](2021-lee-insta-dm.yaml) | method | Lee et al. | 2021 | Insta-DM | 6 | 6 |  |
| [`2021-ranftl-dpt`](2021-ranftl-dpt.yaml) | method | Ranftl et al. | 2021 | DPT | 2 | 2 |  |
| [`2021-watson-manydepth`](2021-watson-manydepth.yaml) | method | Watson et al. | 2021 | ManyDepth | 0 |  |  |
| [`2021-xu-pfanet`](2021-xu-pfanet.yaml) | method | Xu et al. | 2021 | PFANet | 2 | 2 |  |
| [`2021-yan-cadepth-net`](2021-yan-cadepth-net.yaml) | method | Yan et al. | 2021 | CADepth-Net | 8 | 8 |  |
| [`2021-yang-transdepth`](2021-yang-transdepth.yaml) | method | Yang et al. | 2021 | TransDepth | 4 | 2 | 2 |
| [`2021-zhou-diffnet`](2021-zhou-diffnet.yaml) | method | Zhou et al. | 2021 | DIFFNet | 4 | 4 |  |
| [`2022-agarwal-depthformer`](2022-agarwal-depthformer.yaml) | method | Agarwal and Arora | 2022 | Depthformer | 4 | 2 | 2 |
| [`2022-bhat-localbins`](2022-bhat-localbins.yaml) | method | Bhat et al. | 2022 | LocalBins | 2 |  | 2 |
| [`2022-feng-dynamicdepth`](2022-feng-dynamicdepth.yaml) | method | Feng et al. | 2022 | DynamicDepth | 0 |  |  |
| [`2022-guizilini-depthformer`](2022-guizilini-depthformer.yaml) | method | Guizilini et al. | 2022 | DepthFormer | 0 |  |  |
| [`2022-he-ra-depth`](2022-he-ra-depth.yaml) | method | He et al. | 2022 | RA-Depth | 2 | 2 |  |
| [`2022-hornauer-gradient-uncertainty`](2022-hornauer-gradient-uncertainty.yaml) | method | Hornauer and Belagiannis | 2022 | Gradient-based uncertainty estimation | 0 |  |  |
| [`2022-hui-rm-depth`](2022-hui-rm-depth.yaml) | method | Hui | 2022 | RM-Depth | 4 | 4 |  |
| [`2022-kim-global-local-path-networks`](2022-kim-global-local-path-networks.yaml) | method | Kim et al. | 2022 | Global-Local Path Networks | 4 | 2 | 2 |
| [`2022-patil-p3depth`](2022-patil-p3depth.yaml) | method | Patil et al. | 2022 | P3Depth | 4 | 2 | 2 |
| [`2022-rudolph-guidedepth`](2022-rudolph-guidedepth.yaml) | method | Rudolph et al. | 2022 | GuideDepth | 8 |  | 8 |
| [`2022-varma-mt-sfmlearner`](2022-varma-mt-sfmlearner.yaml) | method | Varma et al. | 2022 | MT-SfMLearner | 6 | 6 |  |
| [`2022-xie-mim-analysis`](2022-xie-mim-analysis.yaml) | comparative | Xie et al. | 2022 |  | 10 | 5 | 5 |
| [`2022-yin-virtual-normal`](2022-yin-virtual-normal.yaml) | method | Yin et al. | 2022 | Virtual Normal (VNL) | 6 | 2 | 4 |
| [`2022-yuan-newcrfs`](2022-yuan-newcrfs.yaml) | method | Yuan et al. | 2022 | NeW CRFs | 4 | 2 | 2 |
| [`2022-zhang-dynadepth`](2022-zhang-dynadepth.yaml) | method | Zhang et al. | 2022 | DynaDepth | 6 | 6 |  |
| [`2022-zhang-lite-mono`](2022-zhang-lite-mono.yaml) | method | Zhang et al. | 2022 | Lite-Mono | 6 | 6 |  |
| [`2022-zhao-monovit`](2022-zhao-monovit.yaml) | method | Zhao et al. | 2022 | MonoViT | 8 | 8 |  |
| [`2022-zhou-devnet`](2022-zhou-devnet.yaml) | method | Zhou et al. | 2022 | DevNet | 6 | 4 | 2 |
| [`2022-zhou-sdfa-net`](2022-zhou-sdfa-net.yaml) | method | Zhou and Dong | 2022 | SDFA-Net | 12 | 12 |  |
| [`2023-agarwal-pixelformer`](2023-agarwal-pixelformer.yaml) | method | Agarwal and Arora | 2023 | PixelFormer | 4 | 2 | 2 |
| [`2023-bae-monoformer`](2023-bae-monoformer.yaml) | method | Bae et al. | 2023 | MonoFormer | 2 | 2 |  |
| [`2023-bhat-zoedepth`](2023-bhat-zoedepth.yaml) | method | Bhat et al. | 2023 | ZoeDepth | 9 | 3 | 6 |
| [`2023-cao-ssc`](2023-cao-ssc.yaml) | method | Cao et al. | 2023 | SSC | 4 | 4 |  |
| [`2023-duan-diffusiondepth`](2023-duan-diffusiondepth.yaml) | method | Duan et al. | 2023 | DiffusionDepth | 4 | 2 | 2 |
| [`2023-guizilini-zerodepth`](2023-guizilini-zerodepth.yaml) | method | Guizilini et al. | 2023 | ZeroDepth | 18 | 8 | 10 |
| [`2023-ji-ddp`](2023-ji-ddp.yaml) | method | Ji et al. | 2023 | DDP | 6 | 6 |  |
| [`2023-ke-marigold`](2023-ke-marigold.yaml) | method | Ke et al. | 2023 | Marigold | 4 | 2 | 2 |
| [`2023-lavreniuk-evp`](2023-lavreniuk-evp.yaml) | method | Lavreniuk et al. | 2023 | EVP | 4 | 2 | 2 |
| [`2023-li-depthformer`](2023-li-depthformer.yaml) | method | Li et al. | 2023 | DepthFormer | 4 | 2 | 2 |
| [`2023-liu-self-reference-distillation`](2023-liu-self-reference-distillation.yaml) | method | Liu et al. | 2023 | Self-reference distillation and disparity offset refinement | 6 | 6 |  |
| [`2023-liu-va-depthnet`](2023-liu-va-depthnet.yaml) | method | Liu et al. | 2023 | VA-DepthNet | 7 | 3 | 4 |
| [`2023-ning-ait`](2023-ning-ait.yaml) | method | Ning et al. | 2023 | AiT | 6 |  | 6 |
| [`2023-papa-meter`](2023-papa-meter.yaml) | method | Papa et al. | 2023 | METER | 12 | 6 | 6 |
| [`2023-piccinelli-idisc`](2023-piccinelli-idisc.yaml) | method | Piccinelli et al. | 2023 | iDisc | 12 | 6 | 6 |
| [`2023-saunders-robust-depth`](2023-saunders-robust-depth.yaml) | method | Saunders et al. | 2023 | Robust-Depth | 8 | 8 |  |
| [`2023-saxena-ddvm`](2023-saxena-ddvm.yaml) | method | Saxena et al. | 2023 | DDVM | 12 | 6 | 6 |
| [`2023-saxena-depthgen`](2023-saxena-depthgen.yaml) | method | Saxena et al. | 2023 | DepthGen | 12 | 6 | 6 |
| [`2023-shao-iebins`](2023-shao-iebins.yaml) | method | Shao et al. | 2023 | IEBins | 8 | 4 | 4 |
| [`2023-shao-monodiffusion`](2023-shao-monodiffusion.yaml) | method | Shao et al. | 2023 | MonoDiffusion | 4 | 4 |  |
| [`2023-shao-nddepth-completion`](2023-shao-nddepth-completion.yaml) | method | Shao et al. | 2023 | NDDepth | 4 | 2 | 2 |
| [`2023-shao-nddepth`](2023-shao-nddepth.yaml) | method | Shao et al. | 2023 | NDDepth | 4 | 2 | 2 |
| [`2023-shao-urcdc-depth`](2023-shao-urcdc-depth.yaml) | method | Shao et al. | 2023 | URCDC-Depth | 4 | 2 | 2 |
| [`2023-shim-swindepth`](2023-shim-swindepth.yaml) | method | Shim and Kim | 2023 | SwinDepth | 2 | 2 |  |
| [`2023-wang-planedepth`](2023-wang-planedepth.yaml) | method | Wang et al. | 2023 | PlaneDepth | 10 | 10 |  |
| [`2023-wang-sqldepth`](2023-wang-sqldepth.yaml) | method | Wang et al. | 2023 | SQLdepth | 20 | 20 |  |
| [`2023-yao-dgr`](2023-yao-dgr.yaml) | method | Yao et al. | 2023 | Depth Gradient Refinement (DGR) | 0 |  |  |
| [`2023-zhao-vpd`](2023-zhao-vpd.yaml) | method | Zhao et al. | 2023 | VPD | 0 |  |  |
| [`2024-choi-tie-kd`](2024-choi-tie-kd.yaml) | method | Choi et al. | 2024 | TIE-KD | 6 | 6 |  |
| [`2024-feng-scipad`](2024-feng-scipad.yaml) | method | Feng et al. | 2024 | SCIPaD | 6 | 6 |  |
| [`2024-garcia-e2e-ft`](2024-garcia-e2e-ft.yaml) | method | Garcia et al. | 2024 | E2E FT | 6 | 3 | 3 |
| [`2024-he-lotus`](2024-he-lotus.yaml) | method | He et al. | 2024 | Lotus | 0 |  |  |
| [`2024-hu-clip-few-shot`](2024-hu-clip-few-shot.yaml) | method | Hu et al. | 2024 | Few-shot CLIP adaptation | 4 | 2 | 2 |
| [`2024-huang-selfocc`](2024-huang-selfocc.yaml) | method | Huang et al. | 2024 | SelfOcc | 4 | 4 |  |
| [`2024-kim-clip2depth`](2024-kim-clip2depth.yaml) | method | Kim et al. | 2024 | CLIP2Depth | 4 | 2 | 2 |
| [`2024-li-binsformer`](2024-li-binsformer.yaml) | method | Li et al. | 2024 | BinsFormer | 12 | 6 | 6 |
| [`2024-nguyen-dynamic-pseudo-depth`](2024-nguyen-dynamic-pseudo-depth.yaml) | method | Nguyen et al. | 2024 | Self-supervised training with pseudo depth labels for dynamic regions | 3 | 3 |  |
| [`2024-patni-ecodepth`](2024-patni-ecodepth.yaml) | method | Patni et al. | 2024 | ECoDepth | 2 |  | 2 |
| [`2024-wang-dcdepth`](2024-wang-dcdepth.yaml) | method | Wang et al. | 2024 | DCDepth | 4 | 2 | 2 |
| [`2024-yang-depth-anything-v2`](2024-yang-depth-anything-v2.yaml) | method | Yang et al. | 2024 | Depth Anything V2 | 0 |  |  |
| [`2024-yang-depth-anything`](2024-yang-depth-anything.yaml) | method | Yang et al. | 2024 | Depth Anything | 0 |  |  |
| [`2024-zeng-rsa`](2024-zeng-rsa.yaml) | method | Zeng et al. | 2024 | RSA | 12 | 6 | 6 |
| [`2024-zeng-wordepth`](2024-zeng-wordepth.yaml) | method | Zeng et al. | 2024 | WorDepth | 4 | 2 | 2 |
| [`2025-hornauer-gradient-uncertainty`](2025-hornauer-gradient-uncertainty.yaml) | method | Hornauer et al. | 2025 | Gradient-based uncertainty estimation | 0 |  |  |
| [`2025-lavreniuk-spidepth`](2025-lavreniuk-spidepth.yaml) | method | Lavreniuk and Lavreniuk | 2025 | SPIdepth | 4 | 4 |  |
| [`2025-liu-plane2depth`](2025-liu-plane2depth.yaml) | method | Liu et al. | 2025 | Plane2Depth | 12 | 6 | 6 |
| [`2025-long-lmdepth`](2025-long-lmdepth.yaml) | method | Long and Zhou | 2025 | LMDepth | 0 |  |  |
| [`2025-rohan-systematic-review`](2025-rohan-systematic-review.yaml) | review | Rohan et al. | 2025 |  | 0 |  |  |
| [`2025-wang-dar`](2025-wang-dar.yaml) | method | Wang et al. | 2025 | DAR | 6 |  | 6 |
| [`2025-wang-jasmine`](2025-wang-jasmine.yaml) | method | Wang et al. | 2025 | Jasmine | 8 | 8 |  |
| [`2025-zhang-hybrid-depth`](2025-zhang-hybrid-depth.yaml) | method | Zhang et al. | 2025 | Hybrid-depth | 4 | 4 |  |
| [`2025-zhang-metric-depth-survey`](2025-zhang-metric-depth-survey.yaml) | review | Zhang | 2025 |  | 0 |  |  |
| [`2026-hu-depth-pro-2`](2026-hu-depth-pro-2.yaml) | method | Hu et al. | 2026 | Depth Pro 2 | 0 |  |  |
| [`2026-nadalini-multimodal-odl`](2026-nadalini-multimodal-odl.yaml) | method | Nadalini et al. | 2026 | Multi-modal On-Device Learning (ODL) | 0 |  |  |
| [`2026-pavlovic-marigold-v2`](2026-pavlovic-marigold-v2.yaml) | method | Pavlovic et al. | 2026 | Marigold V2 | 0 |  |  |

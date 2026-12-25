# Depth completion

Papers on depth completion, where a model returns a dense depth map from a sparse one (lidar points or sampled depth values) and, in most methods, the colour image, and the results they report: 91 works (90 method papers, 1 dataset paper) and 297 values (176 on KITTI-Depth-Completion, 121 on NYU-Depth-v2). 63 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Two datasets and three metrics are recorded. The values are in the unit that the paper prints, not in percent, and `protocol_stated` names the unit.

1. `KITTI-Depth-Completion`: `rmse` and `mae` of the depth on the test set (the online benchmark) and on the selected validation set, with the lidar of the dataset as sparse input. `protocol_stated` starts with `Test set.` or `Validation set.`.
2. `NYU-Depth-v2`: `rmse` and `abs_rel` (the mean absolute relative error) on the official test set of 654 images. `protocol_stated` starts with `Test set.` and the number of sparse samples (`500 samples.`, `200 samples.` or `Samples not stated.`).

The next sentences are the input (`Depth and image.` or `Depth only.`) and the unit: `Unit mm.`, `Unit m.` or `Unit not stated.` for `rmse` and `mae`, and `Ratio.` or `Percent.` for `abs_rel`. The words of the paper on the training (supervised, self-supervised, unsupervised) and on extra data follow. Two values are comparable only when the split, the number of samples, the input and the unit agree.

Not recorded: the errors of the inverse depth (iRMSE, iMAE), the threshold accuracies, KITTI with fewer lidar lines, other datasets (VOID, nuScenes, Matterport3D), zero-shot and cross-dataset tests. A value is recorded only when the paper names the split of its table. A method paper has the values of its final models only, at most four per dataset and split; each result names its model in `method` when there are several.

The works are the most cited candidates of an abstract search on arXiv (2026-12-25, citation counts of Semantic Scholar), so papers without an arXiv copy are missing. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | KITTI-Depth-Completion | NYU-Depth-v2 |
|---|---|---|---|---|---|---|---|
| [`2017-ma-sparse-to-dense`](2017-ma-sparse-to-dense.yaml) | method | Ma and Karaman | 2017 | Sparse-to-Dense | 4 |  | 4 |
| [`2017-uhrig-sparsity-invariant-cnns`](2017-uhrig-sparsity-invariant-cnns.yaml) | method | Uhrig et al. | 2017 | SparseConvNet | 0 |  |  |
| [`2018-chen-d3`](2018-chen-d3.yaml) | method | Chen et al. | 2018 | D3 (Deep Depth Densification) | 12 |  | 12 |
| [`2018-cheng-cspn`](2018-cheng-cspn.yaml) | method | Cheng et al. | 2018 | CSPN | 2 |  | 2 |
| [`2018-eldesokey-nconv-hms`](2018-eldesokey-nconv-hms.yaml) | method | Eldesokey et al. | 2018 | NConv-HMS | 2 | 2 |  |
| [`2018-jaritz-sparse-and-dense`](2018-jaritz-sparse-and-dense.yaml) | method | Jaritz et al. | 2018 | Sparse training with late fusion (modified NASNet) | 4 | 4 |  |
| [`2018-ku-ip-basic`](2018-ku-ip-basic.yaml) | method | Ku et al. | 2018 | IP-Basic | 2 | 2 |  |
| [`2019-chen-fusenet`](2019-chen-fusenet.yaml) | method | Chen et al. | 2019 | FuseNet | 2 | 2 |  |
| [`2019-cheng-cspn-plus-plus`](2019-cheng-cspn-plus-plus.yaml) | method | Cheng et al. | 2019 | CSPN++ | 2 | 2 |  |
| [`2019-gansbeke-fusionnet`](2019-gansbeke-fusionnet.yaml) | method | Gansbeke et al. | 2019 | FusionNet | 4 | 4 |  |
| [`2019-imran-depth-coefficients`](2019-imran-depth-coefficients.yaml) | method | Imran et al. | 2019 | Depth Coefficients | 4 |  | 4 |
| [`2019-ma-self-supervised-sparse-to-dense`](2019-ma-self-supervised-sparse-to-dense.yaml) | method | Ma et al. | 2019 | Self-Supervised Sparse-to-Dense | 6 | 6 |  |
| [`2019-qiu-deeplidar`](2019-qiu-deeplidar.yaml) | method | Qiu et al. | 2019 | DeepLiDAR | 6 | 4 | 2 |
| [`2019-shivakumar-stereo-sparse-fusion`](2019-shivakumar-stereo-sparse-fusion.yaml) | method | Shivakumar et al. | 2019 | Diffusion Based | 0 |  |  |
| [`2019-wang-pnp`](2019-wang-pnp.yaml) | method | Wang et al. | 2019 | PnP | 4 |  | 4 |
| [`2019-xu-depth-normal-constraints`](2019-xu-depth-normal-constraints.yaml) | method | Xu et al. | 2019 | Depth completion with depth-normal constraints | 2 | 2 |  |
| [`2019-yang-ddp`](2019-yang-ddp.yaml) | method | Yang et al. | 2019 | DDP | 6 | 6 |  |
| [`2019-zhang-dfinenet`](2019-zhang-dfinenet.yaml) | method | Zhang et al. | 2019 | DFineNet | 2 | 2 |  |
| [`2019-zhong-cfcnet`](2019-zhong-cfcnet.yaml) | method | Zhong et al. | 2019 | CFCNet | 2 |  | 2 |
| [`2020-cheng-cspn`](2020-cheng-cspn.yaml) | method | Cheng et al. | 2020 | CSPN | 2 |  | 2 |
| [`2020-eldesokey-nconv-cnn`](2020-eldesokey-nconv-cnn.yaml) | method | Eldesokey et al. | 2020 | NConv-CNN | 16 | 8 | 8 |
| [`2020-eldesokey-pncnn`](2020-eldesokey-pncnn.yaml) | method | Eldesokey et al. | 2020 | pNCNN | 6 | 6 |  |
| [`2020-fu-inductive-late-fusion`](2020-fu-inductive-late-fusion.yaml) | method | Fu et al. | 2020 | Inductive late-fusion network | 0 |  |  |
| [`2020-huang-hms-net`](2020-huang-hms-net.yaml) | method | Huang et al. | 2020 | HMS-Net | 8 | 4 | 4 |
| [`2020-liu-plin`](2020-liu-plin.yaml) | method | Liu et al. | 2020 | PLIN | 0 |  |  |
| [`2020-park-nlspn`](2020-park-nlspn.yaml) | method | Park et al. | 2020 | NLSPN | 4 | 2 | 2 |
| [`2020-qu-deep-basis-fitting`](2020-qu-deep-basis-fitting.yaml) | method | Qu et al. | 2020 | Deep basis fitting (LSF module) | 0 |  |  |
| [`2020-sartipi-vi-slam-depth-completion`](2020-sartipi-vi-slam-depth-completion.yaml) | method | Sartipi et al. | 2020 | VI-SLAM depth completion | 2 |  | 2 |
| [`2020-wong-unsupervised-vio-completion`](2020-wong-unsupervised-vio-completion.yaml) | method | Wong et al. | 2020 | Unsupervised depth completion from visual inertial odometry | 4 | 4 |  |
| [`2020-xiang-3ddepthnet`](2020-xiang-3ddepthnet.yaml) | method | Xiang et al. | 2020 | 3dDepthNet | 4 | 4 |  |
| [`2020-xu-dspn`](2020-xu-dspn.yaml) | method | Xu et al. | 2020 | DSPN | 2 | 2 |  |
| [`2020-zhang-multi-task-gans`](2020-zhang-multi-task-gans.yaml) | method | Zhang et al. | 2020 | Multi-task GANs | 0 |  |  |
| [`2021-bartoccioni-lidartouch`](2021-bartoccioni-lidartouch.yaml) | method | Bartoccioni et al. | 2021 | LiDARTouch | 0 |  |  |
| [`2021-choi-selfdeco`](2021-choi-selfdeco.yaml) | method | Choi et al. | 2021 | SelfDeco | 6 | 2 | 4 |
| [`2021-gofer-ensemble-variance-sampling`](2021-gofer-ensemble-variance-sampling.yaml) | method | Gofer et al. | 2021 | Adaptive sampling with ensemble variance | 0 |  |  |
| [`2021-gu-denselidar`](2021-gu-denselidar.yaml) | method | Gu et al. | 2021 | DenseLiDAR | 2 | 2 |  |
| [`2021-hu-penet`](2021-hu-penet.yaml) | method | Hu et al. | 2021 | PENet | 4 | 4 |  |
| [`2021-imran-twise`](2021-imran-twise.yaml) | method | Imran et al. | 2021 | TWISE | 6 | 4 | 2 |
| [`2021-lee-plane-residual`](2021-lee-plane-residual.yaml) | method | Lee et al. | 2021 | Plane-Residual representation | 4 | 2 | 2 |
| [`2021-liu-fcfr-net`](2021-liu-fcfr-net.yaml) | method | Liu et al. | 2021 | FCFR-Net | 4 | 2 | 2 |
| [`2021-lu-sgtbn`](2021-lu-sgtbn.yaml) | method | Lu et al. | 2021 | SGTBN | 0 |  |  |
| [`2021-tang-guidenet`](2021-tang-guidenet.yaml) | method | Tang et al. | 2021 | GuideNet | 6 | 2 | 4 |
| [`2021-teutscher-pdc`](2021-teutscher-pdc.yaml) | method | Teutscher et al. | 2021 | PDC | 2 | 2 |  |
| [`2021-wong-kbnet`](2021-wong-kbnet.yaml) | method | Wong and Soatto | 2021 | KBNet | 3 | 2 | 1 |
| [`2021-wong-scafffusion`](2021-wong-scafffusion.yaml) | method | Wong et al. | 2021 | ScaffFusion | 4 | 4 |  |
| [`2021-wu-scadc`](2021-wu-scadc.yaml) | method | Wu and Neumann | 2021 | SCADC | 0 |  |  |
| [`2021-yan-rignet`](2021-yan-rignet.yaml) | method | Yan et al. | 2021 | RigNet | 4 | 2 | 2 |
| [`2021-zhao-acmnet`](2021-zhao-acmnet.yaml) | method | Zhao et al. | 2021 | ACMNet | 4 | 2 | 2 |
| [`2021-zhao-surface-geometry-model`](2021-zhao-surface-geometry-model.yaml) | method | Zhao et al. | 2021 | Surface geometry model | 2 | 2 |  |
| [`2021-zhu-uncertainty-driven-loss`](2021-zhu-uncertainty-driven-loss.yaml) | method | Zhu et al. | 2021 | Uncertainty-driven loss functions | 4 | 4 |  |
| [`2022-conti-lidar-confidence`](2022-conti-lidar-confidence.yaml) | method | Conti et al. | 2022 | Unsupervised LiDAR confidence estimation | 0 |  |  |
| [`2022-hou-emdc`](2022-hou-emdc.yaml) | method | Hou et al. | 2022 | EMDC | 0 |  |  |
| [`2022-lagos-semsegdepth`](2022-lagos-semsegdepth.yaml) | method | Lagos and Rahtu | 2022 | SemSegDepth | 0 |  |  |
| [`2022-lin-dyspn`](2022-lin-dyspn.yaml) | method | Lin et al. | 2022 | DySPN | 8 | 2 | 6 |
| [`2022-liu-graphcspn`](2022-liu-graphcspn.yaml) | method | Liu et al. | 2022 | GraphCSPN | 4 | 2 | 2 |
| [`2022-liu-monitored-distillation`](2022-liu-monitored-distillation.yaml) | method | Liu et al. | 2022 | Monitored Distillation | 2 | 2 |  |
| [`2022-nazir-semattnet`](2022-nazir-semattnet.yaml) | method | Nazir et al. | 2022 | SemAttNet | 2 | 2 |  |
| [`2022-qian-sdformer`](2022-qian-sdformer.yaml) | method | Qian et al. | 2022 | SDformer | 4 | 2 | 2 |
| [`2022-wang-rdf-gan`](2022-wang-rdf-gan.yaml) | method | Wang et al. | 2022 | RDF-GAN | 2 |  | 2 |
| [`2022-yan-desnet`](2022-yan-desnet.yaml) | method | Yan et al. | 2022 | DesNet | 3 | 2 | 1 |
| [`2023-chen-uamd-net`](2023-chen-uamd-net.yaml) | method | Chen et al. | 2023 | UAMD-Net | 0 |  |  |
| [`2023-long-sparsedc`](2023-long-sparsedc.yaml) | method | Long et al. | 2023 | SparseDC | 0 |  |  |
| [`2023-lopez-rodriguez-project-to-adapt`](2023-lopez-rodriguez-project-to-adapt.yaml) | method | Lopez-Rodriguez et al. | 2023 | Project to Adapt | 0 |  |  |
| [`2023-sun-redc`](2023-sun-redc.yaml) | method | Sun et al. | 2023 | ReDC | 2 | 2 |  |
| [`2023-wang-lrru`](2023-wang-lrru.yaml) | method | Wang et al. | 2023 | LRRU | 24 | 16 | 8 |
| [`2024-kim-rayfusion`](2024-kim-rayfusion.yaml) | method | Kim et al. | 2024 | RayFusion | 0 |  |  |
| [`2024-liu-chnet`](2024-liu-chnet.yaml) | method | Liu et al. | 2024 | CHNet | 6 | 4 | 2 |
| [`2024-shao-nddepth`](2024-shao-nddepth.yaml) | method | Shao et al. | 2024 | NDDepth | 5 | 2 | 3 |
| [`2024-shi-decotr`](2024-shi-decotr.yaml) | method | Shi et al. | 2024 | DeCoTR | 6 | 2 | 4 |
| [`2024-tang-bp-net`](2024-tang-bp-net.yaml) | method | Tang et al. | 2024 | BP-Net | 4 | 2 | 2 |
| [`2024-wang-dgdf`](2024-wang-dgdf.yaml) | method | Wang et al. | 2024 | DGDF | 8 | 4 | 4 |
| [`2024-wang-g2-monodepth`](2024-wang-g2-monodepth.yaml) | method | Wang et al. | 2024 | G2-MonoDepth | 0 |  |  |
| [`2024-wang-rdfc-gan`](2024-wang-rdfc-gan.yaml) | method | Wang et al. | 2024 | RDFC-GAN | 2 |  | 2 |
| [`2024-yan-tpvd`](2024-yan-tpvd.yaml) | method | Yan et al. | 2024 | TPVD | 6 | 4 | 2 |
| [`2024-zuo-ogni-dc`](2024-zuo-ogni-dc.yaml) | method | Zuo and Deng | 2024 | OGNI-DC | 12 | 6 | 6 |
| [`2025-chen-psd`](2025-chen-psd.yaml) | method | Chen et al. | 2025 | PSD | 0 |  |  |
| [`2025-gregorek-steeredmarigold`](2025-gregorek-steeredmarigold.yaml) | method | Gregorek and Nalpantidis | 2025 | SteeredMarigold | 0 |  |  |
| [`2025-hyoseok-test-time-alignment`](2025-hyoseok-test-time-alignment.yaml) | method | Hyoseok et al. | 2025 | Zero-shot depth completion via test-time alignment | 0 |  |  |
| [`2025-jia-gated-cross-attention-network`](2025-jia-gated-cross-attention-network.yaml) | method | Jia et al. | 2025 | Gated Cross-Attention Network | 8 | 6 | 2 |
| [`2025-liang-dmd3c`](2025-liang-dmd3c.yaml) | method | Liang et al. | 2025 | DMD3C | 4 | 2 | 2 |
| [`2025-viola-marigold-dc`](2025-viola-marigold-dc.yaml) | method | Viola et al. | 2025 | Marigold-DC | 0 |  |  |
| [`2025-wang-lp-net`](2025-wang-lp-net.yaml) | method | Wang et al. | 2025 | LP-Net | 4 | 2 | 2 |
| [`2025-wang-prior-depth-anything`](2025-wang-prior-depth-anything.yaml) | method | Wang et al. | 2025 | Prior Depth Anything | 0 |  |  |
| [`2025-wu-augundo`](2025-wu-augundo.yaml) | method | Wu et al. | 2025 | AugUndo | 6 | 6 |  |
| [`2025-yan-rignet-plus-plus`](2025-yan-rignet-plus-plus.yaml) | method | Yan et al. | 2025 | RigNet++ | 4 | 2 | 2 |
| [`2025-yan-signet`](2025-yan-signet.yaml) | method | Yan et al. | 2025 | SigNet | 0 |  |  |
| [`2025-zuo-omni-dc`](2025-zuo-omni-dc.yaml) | method | Zuo et al. | 2025 | OMNI-DC | 0 |  |  |
| [`2026-seo-streamtto`](2026-seo-streamtto.yaml) | method | Seo et al. | 2026 | StreamTTO | 0 |  |  |
| [`2026-wang-aurora-kitti`](2026-wang-aurora-kitti.yaml) | dataset | Wang et al. | 2026 |  | 0 |  |  |
| [`2026-yuan-denseformer`](2026-yuan-denseformer.yaml) | method | Yuan et al. | 2026 | DenseFormer | 2 | 2 |  |
| [`2026-zhao-s2ml`](2026-zhao-s2ml.yaml) | method | Zhao et al. | 2026 | S2ML | 0 |  |  |

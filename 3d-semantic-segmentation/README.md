# 3D semantic segmentation

Papers on the semantic segmentation of lidar point clouds of driving scenes, where a model gives a class to each point of a scan, and the results they report: 69 works (67 method papers, 1 comparative study, 1 dataset paper) and 193 values (116 on SemanticKITTI, 77 on nuScenes-lidarseg). 62 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Two datasets and one metric are recorded: `miou`, the mean intersection over union over the classes, in percent. `protocol_stated` starts with the split (`Test set.` or `Validation set.`) and the sensors that the model reads at test time (`Lidar.`, `Lidar and camera.` or `Camera.`).

1. `SemanticKITTI`, the single-scan task with 19 classes: the test set (sequences 11 to 21) and the validation set (sequence 08).
2. `nuScenes-lidarseg`, the lidar segmentation task of nuScenes with 16 classes: the test set and the validation set.

After these sentences come the words of the paper on the representation, the number of scans read, extra training data, test-time augmentation and ensembles. Two values are comparable only when the split and the sensors agree; a test value with test-time augmentation, an ensemble or training on the validation set is not comparable with a value of one model without them.

Not recorded: the values per class, the frequency-weighted IoU, the multi-scan task of SemanticKITTI with 25 classes, panoptic segmentation, scene completion, other datasets (Waymo Open, SemanticPOSS, indoor datasets), cross-dataset tests, settings with a part of the labels, and values on corrupted data. A value is recorded only when the paper names the split of its table. A method paper has the values of its final models only, at most four per dataset and split; each result names its model in `method` when there are several.

The works are the most cited candidates of an abstract search on arXiv (2026-12-25, citation counts of Semantic Scholar), so papers without an arXiv copy are missing. Indoor datasets are not part of this round. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | SemanticKITTI | nuScenes-lidarseg |
|---|---|---|---|---|---|---|---|
| [`2019-hu-randla-net`](2019-hu-randla-net.yaml) | method | Hu et al. | 2019 | RandLA-Net | 1 | 1 |  |
| [`2020-alonso-3d-mininet`](2020-alonso-3d-mininet.yaml) | method | Alonso et al. | 2020 | 3D-MiniNet | 4 | 4 |  |
| [`2020-duerr-temporallidarseg`](2020-duerr-temporallidarseg.yaml) | method | Duerr et al. | 2020 | TemporalLidarSeg | 1 | 1 |  |
| [`2020-kochanov-kprnet`](2020-kochanov-kprnet.yaml) | method | Kochanov et al. | 2020 | KPRNet | 1 | 1 |  |
| [`2020-liong-amvnet`](2020-liong-amvnet.yaml) | method | Liong et al. | 2020 | AMVNet | 2 | 1 | 1 |
| [`2020-pan-semanticposs`](2020-pan-semanticposs.yaml) | dataset | Pan et al. | 2020 |  | 0 |  |  |
| [`2020-tang-spvnas`](2020-tang-spvnas.yaml) | method | Tang et al. | 2020 | SPVNAS | 6 | 6 |  |
| [`2020-xu-squeezesegv3`](2020-xu-squeezesegv3.yaml) | method | Xu et al. | 2020 | SqueezeSegV3 | 4 | 4 |  |
| [`2020-zhang-polarnet`](2020-zhang-polarnet.yaml) | method | Zhang et al. | 2020 | PolarNet | 1 | 1 |  |
| [`2020-zhou-cylinder3d`](2020-zhou-cylinder3d.yaml) | method | Zhou et al. | 2020 | Cylinder3D | 1 | 1 |  |
| [`2021-alnaggar-mpf`](2021-alnaggar-mpf.yaml) | method | Alnaggar et al. | 2021 | MPF | 3 | 3 |  |
| [`2021-cheng-af2-s3net`](2021-cheng-af2-s3net.yaml) | method | Cheng et al. | 2021 | (AF)2-S3Net | 2 | 1 | 1 |
| [`2021-gerdzhev-tornado-net`](2021-gerdzhev-tornado-net.yaml) | method | Gerdzhev et al. | 2021 | TORNADO-Net | 2 | 2 |  |
| [`2021-hu-randla-net`](2021-hu-randla-net.yaml) | method | Hu et al. | 2021 | RandLA-Net | 0 |  |  |
| [`2021-razani-lite-hdseg`](2021-razani-lite-hdseg.yaml) | method | Razani et al. | 2021 | Lite-HDSeg | 1 | 1 |  |
| [`2021-xu-rpvnet`](2021-xu-rpvnet.yaml) | method | Xu et al. | 2021 | RPVNet | 3 | 2 | 1 |
| [`2021-zhao-fidnet`](2021-zhao-fidnet.yaml) | method | Zhao et al. | 2021 | FIDNet | 1 | 1 |  |
| [`2021-zhu-cylinder3d`](2021-zhu-cylinder3d.yaml) | method | Zhu et al. | 2021 | Cylinder3D | 2 | 1 | 1 |
| [`2022-cheng-cenet`](2022-cheng-cenet.yaml) | method | Cheng et al. | 2022 | CENet | 3 | 3 |  |
| [`2022-hou-pvd`](2022-hou-pvd.yaml) | method | Hou et al. | 2022 | PVD | 5 | 4 | 1 |
| [`2022-li-cpgnet`](2022-li-cpgnet.yaml) | method | Li et al. | 2022 | CPGNet | 2 | 1 | 1 |
| [`2022-park-pcscnet`](2022-park-pcscnet.yaml) | method | Park et al. | 2022 | PCSCNet | 2 | 1 | 1 |
| [`2022-qiu-gfnet`](2022-qiu-gfnet.yaml) | method | Qiu et al. | 2022 | GFNet | 2 | 1 | 1 |
| [`2022-schutt-abstract-flow`](2022-schutt-abstract-flow.yaml) | method | Schütt et al. | 2022 | Abstract Flow | 0 |  |  |
| [`2022-wang-meta-rangeseg`](2022-wang-meta-rangeseg.yaml) | method | Wang et al. | 2022 | Meta-RangeSeg | 1 | 1 |  |
| [`2022-xiao-polarmix`](2022-xiao-polarmix.yaml) | method | Xiao et al. | 2022 | PolarMix | 4 | 2 | 2 |
| [`2022-yan-2dpass`](2022-yan-2dpass.yaml) | method | Yan et al. | 2022 | 2DPASS | 3 | 1 | 2 |
| [`2022-ye-lidarmultinet`](2022-ye-lidarmultinet.yaml) | method | Ye et al. | 2022 | LidarMultiNet | 2 |  | 2 |
| [`2022-zhu-cylindrical-asymmetrical-convolution`](2022-zhu-cylindrical-asymmetrical-convolution.yaml) | method | Zhu et al. | 2022 | Cylindrical and asymmetrical 3D convolution networks | 2 | 1 | 1 |
| [`2023-ando-rangevit`](2023-ando-rangevit.yaml) | method | Ando et al. | 2023 | RangeViT | 3 | 1 | 2 |
| [`2023-feng-clustering-representation`](2023-feng-clustering-representation.yaml) | method | Feng et al. | 2023 | Clustering based representation learning | 3 | 3 |  |
| [`2023-kong-rangeformer`](2023-kong-rangeformer.yaml) | method | Kong et al. | 2023 | RangeFormer | 8 | 4 | 4 |
| [`2023-lai-sphereformer`](2023-lai-sphereformer.yaml) | method | Lai et al. | 2023 | SphereFormer | 4 | 1 | 3 |
| [`2023-li-lim3d`](2023-li-lim3d.yaml) | method | Li et al. | 2023 | LiM3D | 2 | 2 |  |
| [`2023-li-memoryseg`](2023-li-memoryseg.yaml) | method | Li et al. | 2023 | MemorySeg | 5 | 3 | 2 |
| [`2023-li-mseg3d`](2023-li-mseg3d.yaml) | method | Li et al. | 2023 | MSeg3D | 1 |  | 1 |
| [`2023-liu-mars3d`](2023-liu-mars3d.yaml) | method | Liu et al. | 2023 | MarS3D | 0 |  |  |
| [`2023-liu-uniseg`](2023-liu-uniseg.yaml) | method | Liu et al. | 2023 | UniSeg | 4 | 3 | 1 |
| [`2023-lu-link`](2023-lu-link.yaml) | method | Lu et al. | 2023 | LinK | 3 | 2 | 1 |
| [`2023-puy-waffleiron`](2023-puy-waffleiron.yaml) | method | Puy et al. | 2023 | WaffleIron | 3 | 1 | 2 |
| [`2024-cen-cmdfusion`](2024-cen-cmdfusion.yaml) | method | Cen et al. | 2024 | CMDFusion | 3 | 2 | 1 |
| [`2024-feng-lsk3dnet`](2024-feng-lsk3dnet.yaml) | method | Feng et al. | 2024 | LSK3DNet | 2 | 1 | 1 |
| [`2024-fusaro-waffleandrange`](2024-fusaro-waffleandrange.yaml) | method | Fusaro et al. | 2024 | WaffleAndRange | 2 | 1 | 1 |
| [`2024-haidar-jetson-benchmark`](2024-haidar-jetson-benchmark.yaml) | comparative | Haidar et al. | 2024 |  | 0 |  |  |
| [`2024-huang-epcl`](2024-huang-epcl.yaml) | method | Huang et al. | 2024 | EPCL | 1 | 1 |  |
| [`2024-lang-pattformer`](2024-lang-pattformer.yaml) | method | Lang et al. | 2024 | PAttFormer | 8 | 4 | 4 |
| [`2024-liu-m3net`](2024-liu-m3net.yaml) | method | Liu et al. | 2024 | M3Net | 4 | 2 | 2 |
| [`2024-peng-oa-cnns`](2024-peng-oa-cnns.yaml) | method | Peng et al. | 2024 | OA-CNNs | 2 | 1 | 1 |
| [`2024-qiu-pc-bev`](2024-qiu-pc-bev.yaml) | method | Qiu et al. | 2024 | PC-BEV | 3 | 2 | 1 |
| [`2024-tan-epmf`](2024-tan-epmf.yaml) | method | Tan et al. | 2024 | EPMF | 2 |  | 2 |
| [`2024-viswanath-reflectivity`](2024-viswanath-reflectivity.yaml) | method | Viswanath et al. | 2024 | SalsaNext with calibrated reflectivity | 3 | 3 |  |
| [`2024-wang-serialized-point-mamba`](2024-wang-serialized-point-mamba.yaml) | method | Wang et al. | 2024 | Serialized Point Mamba | 1 |  | 1 |
| [`2024-wu-ptv3`](2024-wu-ptv3.yaml) | method | Wu et al. | 2024 | Point Transformer V3 | 8 | 4 | 4 |
| [`2024-wu-taseg`](2024-wu-taseg.yaml) | method | Wu et al. | 2024 | TASeg | 5 | 4 | 1 |
| [`2024-yang-unipad`](2024-yang-unipad.yaml) | method | Yang et al. | 2024 | UniPAD | 2 |  | 2 |
| [`2024-zhao-lif-seg`](2024-zhao-lif-seg.yaml) | method | Zhao et al. | 2024 | LIF-Seg | 1 |  | 1 |
| [`2025-abdelsamad-dos`](2025-abdelsamad-dos.yaml) | method | Abdelsamad et al. | 2025 | DOS | 5 | 2 | 3 |
| [`2025-chen-fmvnet`](2025-chen-fmvnet.yaml) | method | Chen et al. | 2025 | FMVNet | 9 | 5 | 4 |
| [`2025-haidar-harp-next`](2025-haidar-harp-next.yaml) | method | Haidar et al. | 2025 | HARP-NeXt | 2 | 1 | 1 |
| [`2025-jo-simple-treatments`](2025-jo-simple-treatments.yaml) | method | Jo et al. | 2025 | Simple Treatments | 0 |  |  |
| [`2025-li-pamba`](2025-li-pamba.yaml) | method | Li et al. | 2025 | Pamba | 1 |  | 1 |
| [`2025-li-rapid-seg`](2025-li-rapid-seg.yaml) | method | Li et al. | 2025 | RAPiD-Seg | 2 | 1 | 1 |
| [`2025-mosco-3pnet`](2025-mosco-3pnet.yaml) | method | Mosco et al. | 2025 | 3PNet | 1 | 1 |  |
| [`2025-nisar-psa-ssl`](2025-nisar-psa-ssl.yaml) | method | Nisar and Waslander | 2025 | PSA-SSL | 3 | 1 | 2 |
| [`2025-wang-nuc-net`](2025-wang-nuc-net.yaml) | method | Wang et al. | 2025 | NUC-Net | 3 | 1 | 2 |
| [`2025-wu-sonata`](2025-wu-sonata.yaml) | method | Wu et al. | 2025 | Sonata | 2 | 1 | 1 |
| [`2025-xu-frnet`](2025-xu-frnet.yaml) | method | Xu et al. | 2025 | FRNet | 8 | 4 | 4 |
| [`2025-zhong-4d-cs`](2025-zhong-4d-cs.yaml) | method | Zhong et al. | 2025 | 4D-CS | 0 |  |  |
| [`2026-yang-flares`](2026-yang-flares.yaml) | method | Yang and Condurache | 2026 | FLARES | 13 | 8 | 5 |

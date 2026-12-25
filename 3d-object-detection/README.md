# 3D object detection

Papers on 3D object detection for driving scenes, where a model returns the 3D boxes and the classes of the objects of a scene from lidar point clouds, camera images, radar or several of them, and the results they report: 207 works (201 method papers, 2 comparative studies, 4 dataset papers) and 1910 values (779 on nuScenes, 790 on KITTI, 341 on Waymo-Open). 192 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Three datasets are recorded. `protocol_stated` starts with fixed sentences: the split (`Test set.` or `Validation set.`), the class and the level where the benchmark has them, and the sensors that the model reads at test time (`Lidar.`, `Camera.`, `Radar.`, `Stereo camera.`, `Lidar and camera.`, `Camera and radar.`, `Lidar and radar.` or `Lidar, camera and radar.`).

1. `nuScenes`, the detection task with 10 classes: `nds` (nuScenes detection score) and `map` (mean average precision over the classes), in percent.
2. `KITTI`, the class Car, 3D average precision at IoU 0.7: `ap@easy`, `ap@medium` (the level that KITTI calls Moderate) and `ap@hard`, in percent. After the sensors, `R40.`, `R11.` or `Recall positions not stated.` gives the number of recall positions of the average precision. The validation split is the one the paper names.
3. `Waymo-Open`, the class Vehicle, 3D detection over the full range: `ap` and `aph` (average precision weighted by the heading), in percent, with `Level 1.` or `Level 2.` after the class.

After these sentences come the words of the paper on the backbone, the image size, the number of frames, extra training data, test-time augmentation and ensembles. Two values are comparable only when the split, the sensors and, on KITTI, the recall positions agree; a test value with test-time augmentation or an ensemble is not comparable with a value of one model.

Not recorded: on nuScenes the error terms and the values per class; on KITTI the bird's-eye-view, 2D and orientation scores, the classes Pedestrian and Cyclist and other IoU thresholds; on Waymo the other classes, the mean over classes, the values per range and the camera-only metrics; other datasets (Lyft, Argoverse, ONCE, indoor datasets), cross-dataset tests, settings with a part of the labels, and values on corrupted data. A method paper has the values of its final models only, at most four per dataset and split; each result names its model in `method` when there are several.

The works are the most cited candidates of an abstract search on arXiv (2026-12-25, citation counts of Semantic Scholar), so papers without an arXiv copy are missing. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | nuScenes | KITTI | Waymo-Open |
|---|---|---|---|---|---|---|---|---|
| [`2017-chen-mv3d`](2017-chen-mv3d.yaml) | method | Chen et al. | 2017 | MV3D | 6 |  | 6 |  |
| [`2017-engelcke-vote3deep`](2017-engelcke-vote3deep.yaml) | method | Engelcke et al. | 2017 | Vote3Deep | 0 |  |  |  |
| [`2017-ku-avod`](2017-ku-avod.yaml) | method | Ku et al. | 2017 | AVOD | 9 |  | 9 |  |
| [`2017-li-3d-fcn`](2017-li-3d-fcn.yaml) | method | Li | 2017 | 3D FCN | 0 |  |  |  |
| [`2017-mousavian-multibin`](2017-mousavian-multibin.yaml) | method | Mousavian et al. | 2017 | MultiBin | 0 |  |  |  |
| [`2017-qi-frustum-pointnets`](2017-qi-frustum-pointnets.yaml) | method | Qi et al. | 2017 | Frustum PointNets | 12 |  | 12 |  |
| [`2017-xu-pointfusion`](2017-xu-pointfusion.yaml) | method | Xu et al. | 2017 | PointFusion | 6 |  | 6 |  |
| [`2017-zhou-voxelnet`](2017-zhou-voxelnet.yaml) | method | Zhou and Tuzel | 2017 | VoxelNet | 6 |  | 6 |  |
| [`2018-beltran-birdnet`](2018-beltran-birdnet.yaml) | method | Beltran et al. | 2018 | BirdNet | 3 |  | 3 |  |
| [`2018-chen-stereo-proposals`](2018-chen-stereo-proposals.yaml) | method | Chen et al. | 2018 | Stereo 3D object proposals | 0 |  |  |  |
| [`2018-liang-contfuse`](2018-liang-contfuse.yaml) | method | Liang et al. | 2018 | ContFuse | 3 |  | 3 |  |
| [`2018-roddick-oft-net`](2018-roddick-oft-net.yaml) | method | Roddick et al. | 2018 | OFT-Net | 6 |  | 6 |  |
| [`2018-yang-pixor`](2018-yang-pixor.yaml) | method | Yang et al. | 2018 | PIXOR | 0 |  |  |  |
| [`2019-brazil-m3d-rpn`](2019-brazil-m3d-rpn.yaml) | method | Brazil and Liu | 2019 | M3D-RPN | 9 |  | 9 |  |
| [`2019-caesar-nuscenes`](2019-caesar-nuscenes.yaml) | dataset | Caesar et al. | 2019 |  | 6 | 6 |  |  |
| [`2019-chen-fast-point-r-cnn`](2019-chen-fast-point-r-cnn.yaml) | method | Chen et al. | 2019 | Fast Point R-CNN | 6 |  | 6 |  |
| [`2019-chen-hotspotnet`](2019-chen-hotspotnet.yaml) | method | Chen et al. | 2019 | HotSpotNet | 9 | 6 | 3 |  |
| [`2019-ku-monopsr`](2019-ku-monopsr.yaml) | method | Ku et al. | 2019 | MonoPSR | 9 |  | 9 |  |
| [`2019-lang-pointpillars`](2019-lang-pointpillars.yaml) | method | Lang et al. | 2019 | PointPillars | 4 |  | 4 |  |
| [`2019-li-gs3d`](2019-li-gs3d.yaml) | method | Li et al. | 2019 | GS3D | 15 |  | 15 |  |
| [`2019-li-stereo-r-cnn`](2019-li-stereo-r-cnn.yaml) | method | Li et al. | 2019 | Stereo R-CNN | 6 |  | 6 |  |
| [`2019-liang-mmf`](2019-liang-mmf.yaml) | method | Liang et al. | 2019 | MMF | 3 |  | 3 |  |
| [`2019-liu-tanet`](2019-liu-tanet.yaml) | method | Liu et al. | 2019 | TANet | 6 |  | 6 |  |
| [`2019-ma-color-embedded-reconstruction`](2019-ma-color-embedded-reconstruction.yaml) | method | Ma et al. | 2019 | Color-Embedded 3D Reconstruction | 6 |  | 6 |  |
| [`2019-patil-h3d`](2019-patil-h3d.yaml) | dataset | Patil et al. | 2019 |  | 0 |  |  |  |
| [`2019-shi-pointrcnn`](2019-shi-pointrcnn.yaml) | method | Shi et al. | 2019 | PointRCNN | 6 |  | 6 |  |
| [`2019-shi-pv-rcnn`](2019-shi-pv-rcnn.yaml) | method | Shi et al. | 2019 | PV-RCNN | 15 |  | 7 | 8 |
| [`2019-shin-roarnet`](2019-shin-roarnet.yaml) | method | Shin et al. | 2019 | RoarNet | 3 |  | 3 |  |
| [`2019-simon-complexer-yolo`](2019-simon-complexer-yolo.yaml) | method | Simon et al. | 2019 | Complexer-YOLO | 3 |  | 3 |  |
| [`2019-simonelli-monodis`](2019-simonelli-monodis.yaml) | method | Simonelli et al. | 2019 | MonoDIS | 18 |  | 18 |  |
| [`2019-sindagi-mvx-net`](2019-sindagi-mvx-net.yaml) | method | Sindagi et al. | 2019 | MVX-Net | 9 |  | 9 |  |
| [`2019-wang-f-convnet`](2019-wang-f-convnet.yaml) | method | Wang and Jia | 2019 | F-ConvNet | 6 |  | 6 |  |
| [`2019-wang-pseudo-lidar`](2019-wang-pseudo-lidar.yaml) | method | Wang et al. | 2019 | Pseudo-LiDAR | 18 |  | 18 |  |
| [`2019-weng-monocular-pseudo-lidar`](2019-weng-monocular-pseudo-lidar.yaml) | method | Weng and Kitani | 2019 | Monocular Pseudo-LiDAR | 3 |  | 3 |  |
| [`2019-xie-pi-rcnn`](2019-xie-pi-rcnn.yaml) | method | Xie et al. | 2019 | PI-RCNN | 6 |  | 6 |  |
| [`2019-yang-std`](2019-yang-std.yaml) | method | Yang et al. | 2019 | STD | 6 |  | 6 |  |
| [`2019-you-pseudo-lidar-plus-plus`](2019-you-pseudo-lidar-plus-plus.yaml) | method | You et al. | 2019 | Pseudo-LiDAR++ | 18 |  | 18 |  |
| [`2019-zhou-iou-loss`](2019-zhou-iou-loss.yaml) | method | Zhou et al. | 2019 | IoU loss | 15 |  | 15 |  |
| [`2019-zhou-mvf`](2019-zhou-mvf.yaml) | method | Zhou et al. | 2019 | MVF | 3 |  | 3 |  |
| [`2019-zhu-cbgs`](2019-zhu-cbgs.yaml) | method | Zhu et al. | 2019 | CBGS | 2 | 2 |  |  |
| [`2020-brazil-kinematic-3d`](2020-brazil-kinematic-3d.yaml) | method | Brazil et al. | 2020 | Kinematic 3D object detection framework | 6 |  | 6 |  |
| [`2020-chen-dsgn`](2020-chen-dsgn.yaml) | method | Chen et al. | 2020 | DSGN | 6 |  | 6 |  |
| [`2020-chen-monopair`](2020-chen-monopair.yaml) | method | Chen et al. | 2020 | MonoPair | 6 |  | 6 |  |
| [`2020-deng-voxel-rcnn`](2020-deng-voxel-rcnn.yaml) | method | Deng et al. | 2020 | Voxel R-CNN | 11 |  | 9 | 2 |
| [`2020-huang-epnet`](2020-huang-epnet.yaml) | method | Huang et al. | 2020 | EPNet | 6 |  | 6 |  |
| [`2020-liu-smoke`](2020-liu-smoke.yaml) | method | Liu et al. | 2020 | SMOKE | 6 |  | 6 |  |
| [`2020-pang-clocs`](2020-pang-clocs.yaml) | method | Pang et al. | 2020 | CLOCs | 21 |  | 21 |  |
| [`2020-qian-e2e-pl`](2020-qian-e2e-pl.yaml) | method | Qian et al. | 2020 | E2E-PL | 6 |  | 6 |  |
| [`2020-shi-part-a2`](2020-shi-part-a2.yaml) | method | Shi et al. | 2020 | Part-A2 | 9 |  | 9 |  |
| [`2020-shi-point-gnn`](2020-shi-point-gnn.yaml) | method | Shi and Rajkumar | 2020 | Point-GNN | 3 |  | 3 |  |
| [`2020-sun-waymo-open-dataset`](2020-sun-waymo-open-dataset.yaml) | dataset | Sun et al. | 2020 |  | 4 |  |  | 4 |
| [`2020-vora-pointpainting`](2020-vora-pointpainting.yaml) | method | Vora et al. | 2020 | PointPainting | 14 | 2 | 12 |  |
| [`2020-yang-3dssd`](2020-yang-3dssd.yaml) | method | Yang et al. | 2020 | 3DSSD | 6 |  | 6 |  |
| [`2020-ye-hvnet`](2020-ye-hvnet.yaml) | method | Ye et al. | 2020 | HVNet | 6 |  | 6 |  |
| [`2020-yoo-3d-cvf`](2020-yoo-3d-cvf.yaml) | method | Yoo et al. | 2020 | 3D-CVF | 5 | 2 | 3 |  |
| [`2020-zheng-cia-ssd`](2020-zheng-cia-ssd.yaml) | method | Zheng et al. | 2020 | CIA-SSD | 6 |  | 6 |  |
| [`2021-fan-rangedet`](2021-fan-rangedet.yaml) | method | Fan et al. | 2021 | RangeDet | 1 |  |  | 1 |
| [`2021-huang-bevdet`](2021-huang-bevdet.yaml) | method | Huang et al. | 2021 | BEVDet | 8 | 8 |  |  |
| [`2021-li-lidar-r-cnn`](2021-li-lidar-r-cnn.yaml) | method | Li et al. | 2021 | LiDAR R-CNN | 24 |  |  | 24 |
| [`2021-liu-monocon`](2021-liu-monocon.yaml) | method | Liu et al. | 2021 | MonoCon | 6 |  | 6 |  |
| [`2021-lu-gupnet`](2021-lu-gupnet.yaml) | method | Lu et al. | 2021 | GUP Net | 6 |  | 6 |  |
| [`2021-ma-monodle`](2021-ma-monodle.yaml) | method | Ma et al. | 2021 | Monocular detector with projected 3D center, IoU loss and discarding of distant samples | 6 |  | 6 |  |
| [`2021-mao-once`](2021-mao-once.yaml) | dataset | Mao et al. | 2021 |  | 0 |  |  |  |
| [`2021-mao-votr`](2021-mao-votr.yaml) | method | Mao et al. | 2021 | Voxel Transformer (VoTr) | 12 |  | 12 |  |
| [`2021-nabati-centerfusion`](2021-nabati-centerfusion.yaml) | method | Nabati and Qi | 2021 | CenterFusion | 4 | 4 |  |  |
| [`2021-park-dd3d`](2021-park-dd3d.yaml) | method | Park et al. | 2021 | DD3D | 5 | 2 | 3 |  |
| [`2021-qi-3d-auto-labeling`](2021-qi-3d-auto-labeling.yaml) | method | Qi et al. | 2021 | 3D Auto Labeling | 7 |  |  | 7 |
| [`2021-reading-caddn`](2021-reading-caddn.yaml) | method | Reading et al. | 2021 | CaDDN | 3 |  | 3 |  |
| [`2021-rukhovich-imvoxelnet`](2021-rukhovich-imvoxelnet.yaml) | method | Rukhovich et al. | 2021 | ImVoxelNet | 6 |  | 6 |  |
| [`2021-wang-detr3d`](2021-wang-detr3d.yaml) | method | Wang et al. | 2021 | DETR3D | 8 | 8 |  |  |
| [`2021-wang-fcos3d`](2021-wang-fcos3d.yaml) | method | Wang et al. | 2021 | FCOS3D | 4 | 4 |  |  |
| [`2021-wang-pgd`](2021-wang-pgd.yaml) | method | Wang et al. | 2021 | PGD | 10 | 4 | 6 |  |
| [`2021-xu-btcdet`](2021-xu-btcdet.yaml) | method | Xu et al. | 2021 | BtcDet | 11 |  | 7 | 4 |
| [`2021-xu-fusionpainting`](2021-xu-fusionpainting.yaml) | method | Xu et al. | 2021 | FusionPainting | 8 | 8 |  |  |
| [`2021-yin-centerpoint`](2021-yin-centerpoint.yaml) | method | Yin et al. | 2021 | CenterPoint | 14 | 2 |  | 12 |
| [`2021-zhang-monoflex`](2021-zhang-monoflex.yaml) | method | Zhang et al. | 2021 | MonoFlex | 9 |  | 9 |  |
| [`2021-zheng-se-ssd`](2021-zheng-se-ssd.yaml) | method | Zheng et al. | 2021 | SE-SSD | 7 |  | 7 |  |
| [`2022-bai-transfusion`](2022-bai-transfusion.yaml) | method | Bai et al. | 2022 | TransFusion | 14 | 12 |  | 2 |
| [`2022-chen-autoalign`](2022-chen-autoalign.yaml) | method | Chen et al. | 2022 | AutoAlign | 8 | 2 | 6 |  |
| [`2022-chen-autoalignv2`](2022-chen-autoalignv2.yaml) | method | Chen et al. | 2022 | AutoAlignV2 | 6 | 6 |  |  |
| [`2022-chen-bevdistill`](2022-chen-bevdistill.yaml) | method | Chen et al. | 2022 | BEVDistill | 6 | 6 |  |  |
| [`2022-chen-focals-conv`](2022-chen-focals-conv.yaml) | method | Chen et al. | 2022 | Focals Conv | 37 | 16 | 21 |  |
| [`2022-chen-mppnet`](2022-chen-mppnet.yaml) | method | Chen et al. | 2022 | MPPNet | 12 |  |  | 12 |
| [`2022-chong-monodistill`](2022-chong-monodistill.yaml) | method | Chong et al. | 2022 | MonoDistill | 9 |  | 9 |  |
| [`2022-fan-fsd`](2022-fan-fsd.yaml) | method | Fan et al. | 2022 | FSD | 12 |  |  | 12 |
| [`2022-fan-sst`](2022-fan-sst.yaml) | method | Fan et al. | 2022 | SST | 20 |  |  | 20 |
| [`2022-hu-pdv`](2022-hu-pdv.yaml) | method | Hu et al. | 2022 | PDV | 17 |  | 9 | 8 |
| [`2022-huang-bevdet4d`](2022-huang-bevdet4d.yaml) | method | Huang and Huang | 2022 | BEVDet4D | 8 | 8 |  |  |
| [`2022-huang-monodtr`](2022-huang-monodtr.yaml) | method | Huang et al. | 2022 | MonoDTR | 8 | 2 | 6 |  |
| [`2022-hwang-cramnet`](2022-hwang-cramnet.yaml) | method | Hwang et al. | 2022 | CramNet | 0 |  |  |  |
| [`2022-jiang-polarformer`](2022-jiang-polarformer.yaml) | method | Jiang et al. | 2022 | PolarFormer | 14 | 14 |  |  |
| [`2022-kim-craft`](2022-kim-craft.yaml) | method | Kim et al. | 2022 | CRAFT | 4 | 4 |  |  |
| [`2022-li-bevdepth`](2022-li-bevdepth.yaml) | method | Li et al. | 2022 | BEVDepth | 10 | 10 |  |  |
| [`2022-li-bevformer`](2022-li-bevformer.yaml) | method | Li et al. | 2022 | BEVFormer | 6 | 6 |  |  |
| [`2022-li-bevstereo`](2022-li-bevstereo.yaml) | method | Li et al. | 2022 | BEVStereo | 6 | 6 |  |  |
| [`2022-li-monodde`](2022-li-monodde.yaml) | method | Li et al. | 2022 | MonoDDE | 6 |  | 6 |  |
| [`2022-li-uvtr`](2022-li-uvtr.yaml) | method | Li et al. | 2022 | UVTR | 16 | 16 |  |  |
| [`2022-li-voxel-field-fusion`](2022-li-voxel-field-fusion.yaml) | method | Li et al. | 2022 | VFF | 20 | 2 | 18 |  |
| [`2022-liang-bevfusion`](2022-liang-bevfusion.yaml) | method | Liang et al. | 2022 | BEVFusion | 8 | 8 |  |  |
| [`2022-liu-petr`](2022-liu-petr.yaml) | method | Liu et al. | 2022 | PETR | 16 | 16 |  |  |
| [`2022-park-solofusion`](2022-park-solofusion.yaml) | method | Park et al. | 2022 | SOLOFusion | 8 | 8 |  |  |
| [`2022-qin-monoground`](2022-qin-monoground.yaml) | method | Qin and Li | 2022 | MonoGround | 6 |  | 6 |  |
| [`2022-shi-pillarnet`](2022-shi-pillarnet.yaml) | method | Shi et al. | 2022 | PillarNet | 38 | 6 |  | 32 |
| [`2022-sun-swformer`](2022-sun-swformer.yaml) | method | Sun et al. | 2022 | SWFormer | 12 |  |  | 12 |
| [`2022-wang-depth-from-motion`](2022-wang-depth-from-motion.yaml) | method | Wang et al. | 2022 | Depth from Motion (DfM) | 9 |  | 9 |  |
| [`2022-wei-lidar-distillation`](2022-wei-lidar-distillation.yaml) | method | Wei et al. | 2022 | LiDAR Distillation | 0 |  |  |  |
| [`2022-wu-sfd`](2022-wu-sfd.yaml) | method | Wu et al. | 2022 | SFD | 9 |  | 9 |  |
| [`2022-wu-ted`](2022-wu-ted.yaml) | method | Wu et al. | 2022 | TED | 13 |  | 9 | 4 |
| [`2022-yang-deepinteraction`](2022-yang-deepinteraction.yaml) | method | Yang et al. | 2022 | DeepInteraction | 13 | 13 |  |  |
| [`2022-yang-graph-r-cnn`](2022-yang-graph-r-cnn.yaml) | method | Yang et al. | 2022 | Graph R-CNN | 28 |  | 24 | 4 |
| [`2022-yang-sparsekd`](2022-yang-sparsekd.yaml) | method | Yang et al. | 2022 | SparseKD | 0 |  |  |  |
| [`2022-ye-lidarmultinet`](2022-ye-lidarmultinet.yaml) | method | Ye et al. | 2022 | LidarMultiNet | 6 | 4 |  | 2 |
| [`2022-yin-proficient-teachers`](2022-yin-proficient-teachers.yaml) | method | Yin et al. | 2022 | ProficientTeachers | 0 |  |  |  |
| [`2022-yin-proposalcontrast`](2022-yin-proposalcontrast.yaml) | method | Yin et al. | 2022 | ProposalContrast | 6 |  | 6 |  |
| [`2022-zhang-beverse`](2022-zhang-beverse.yaml) | method | Zhang et al. | 2022 | BEVerse | 8 | 8 |  |  |
| [`2022-zhang-ia-ssd`](2022-zhang-ia-ssd.yaml) | method | Zhang et al. | 2022 | IA-SSD | 10 |  | 6 | 4 |
| [`2022-zhou-centerformer`](2022-zhou-centerformer.yaml) | method | Zhou et al. | 2022 | CenterFormer | 22 | 2 |  | 20 |
| [`2023-cai-bevfusion4d`](2023-cai-bevfusion4d.yaml) | method | Cai et al. | 2023 | BEVFusion4D | 8 | 8 |  |  |
| [`2023-chen-focalformer3d`](2023-chen-focalformer3d.yaml) | method | Chen et al. | 2023 | FocalFormer3D | 10 | 10 |  |  |
| [`2023-chen-futr3d`](2023-chen-futr3d.yaml) | method | Chen et al. | 2023 | FUTR3D | 8 | 8 |  |  |
| [`2023-chen-largekernel3d`](2023-chen-largekernel3d.yaml) | method | Chen et al. | 2023 | LargeKernel3D | 14 | 10 |  | 4 |
| [`2023-chen-voxelnext`](2023-chen-voxelnext.yaml) | method | Chen et al. | 2023 | VoxelNeXt | 20 | 8 |  | 12 |
| [`2023-dong-corruption-robustness`](2023-dong-corruption-robustness.yaml) | comparative | Dong et al. | 2023 |  | 53 | 20 | 33 |  |
| [`2023-hu-ea-lss`](2023-hu-ea-lss.yaml) | method | Hu et al. | 2023 | EA-LSS | 12 | 12 |  |  |
| [`2023-jiang-far3d`](2023-jiang-far3d.yaml) | method | Jiang et al. | 2023 | Far3D | 4 | 4 |  |  |
| [`2023-jiao-msmdfusion`](2023-jiao-msmdfusion.yaml) | method | Jiao et al. | 2023 | MSMDFusion | 2 | 2 |  |  |
| [`2023-kim-crn`](2023-kim-crn.yaml) | method | Kim et al. | 2023 | CRN | 10 | 10 |  |  |
| [`2023-lai-sphereformer`](2023-lai-sphereformer.yaml) | method | Lai et al. | 2023 | SphereFormer | 4 | 4 |  |  |
| [`2023-li-fb-bev`](2023-li-fb-bev.yaml) | method | Li et al. | 2023 | FB-BEV | 8 | 8 |  |  |
| [`2023-li-logonet`](2023-li-logonet.yaml) | method | Li et al. | 2023 | LoGoNet | 26 |  | 6 | 20 |
| [`2023-li-pillarnext`](2023-li-pillarnext.yaml) | method | Li et al. | 2023 | PillarNeXt | 16 | 4 |  | 12 |
| [`2023-lin-sparse4d-v2`](2023-lin-sparse4d-v2.yaml) | method | Lin et al. | 2023 | Sparse4Dv2 | 10 | 10 |  |  |
| [`2023-liu-bevfusion`](2023-liu-bevfusion.yaml) | method | Liu et al. | 2023 | BEVFusion | 4 | 4 |  |  |
| [`2023-liu-petrv2`](2023-liu-petrv2.yaml) | method | Liu et al. | 2023 | PETRv2 | 14 | 14 |  |  |
| [`2023-liu-sparsebev`](2023-liu-sparsebev.yaml) | method | Liu et al. | 2023 | SparseBEV | 12 | 12 |  |  |
| [`2023-shi-pv-rcnn-plus-plus`](2023-shi-pv-rcnn-plus-plus.yaml) | method | Shi et al. | 2023 | PV-RCNN++ | 24 |  |  | 24 |
| [`2023-song-graphalign`](2023-song-graphalign.yaml) | method | Song et al. | 2023 | GraphAlign | 8 | 2 | 6 |  |
| [`2023-song-voxelnextfusion`](2023-song-voxelnextfusion.yaml) | method | Song et al. | 2023 | VoxelNextFusion | 18 | 6 | 12 |  |
| [`2023-wang-distillbev`](2023-wang-distillbev.yaml) | method | Wang et al. | 2023 | DistillBEV | 10 | 10 |  |  |
| [`2023-wang-dsvt`](2023-wang-dsvt.yaml) | method | Wang et al. | 2023 | DSVT | 20 | 4 |  | 16 |
| [`2023-wang-streampetr`](2023-wang-streampetr.yaml) | method | Wang et al. | 2023 | StreamPETR | 10 | 10 |  |  |
| [`2023-wang-unitr`](2023-wang-unitr.yaml) | method | Wang et al. | 2023 | UniTR | 8 | 8 |  |  |
| [`2023-wu-mvfusion`](2023-wu-mvfusion.yaml) | method | Wu et al. | 2023 | MVFusion | 10 | 10 |  |  |
| [`2023-wu-virconv`](2023-wu-virconv.yaml) | method | Wu et al. | 2023 | VirConv | 25 | 4 | 21 |  |
| [`2023-xie-sparsefusion`](2023-xie-sparsefusion.yaml) | method | Xie et al. | 2023 | SparseFusion | 6 | 6 |  |  |
| [`2023-yang-bevformer-v2`](2023-yang-bevformer-v2.yaml) | method | Yang et al. | 2023 | BEVFormer v2 | 4 | 4 |  |  |
| [`2023-yin-gmpnet-ast-gru`](2023-yin-gmpnet-ast-gru.yaml) | method | Yin et al. | 2023 | 3D video object detector with GMPNet and AST-GRU | 6 | 6 |  |  |
| [`2023-zhang-hednet`](2023-zhang-hednet.yaml) | method | Zhang et al. | 2023 | HEDNet | 12 | 4 |  | 8 |
| [`2023-zhang-monodetr`](2023-zhang-monodetr.yaml) | method | Zhang et al. | 2023 | MonoDETR | 10 | 4 | 6 |  |
| [`2023-zhou-rcbev`](2023-zhou-rcbev.yaml) | method | Zhou et al. | 2023 | RCBEV | 6 | 6 |  |  |
| [`2023-zhou-unidistill`](2023-zhou-unidistill.yaml) | method | Zhou et al. | 2023 | UniDistill | 8 | 8 |  |  |
| [`2024-bang-radardistill`](2024-bang-radardistill.yaml) | method | Bang et al. | 2024 | RadarDistill | 2 | 2 |  |  |
| [`2024-baumann-cr3dt`](2024-baumann-cr3dt.yaml) | method | Baumann et al. | 2024 | CR3DT | 2 | 2 |  |  |
| [`2024-beemelmanns-multicorrupt`](2024-beemelmanns-multicorrupt.yaml) | comparative | Beemelmanns et al. | 2024 |  | 10 | 10 |  |  |
| [`2024-ding-monostl`](2024-ding-monostl.yaml) | method | Ding et al. | 2024 | MonoSTL | 18 |  | 18 |  |
| [`2024-han-videobev`](2024-han-videobev.yaml) | method | Han et al. | 2024 | VideoBEV | 6 | 6 |  |  |
| [`2024-ji-qaf2d`](2024-ji-qaf2d.yaml) | method | Ji et al. | 2024 | QAF2D | 10 | 10 |  |  |
| [`2024-kim-crt-fusion`](2024-kim-crt-fusion.yaml) | method | Kim et al. | 2024 | CRT-Fusion | 12 | 12 |  |  |
| [`2024-lentsch-union`](2024-lentsch-union.yaml) | method | Lentsch et al. | 2024 | UNION | 0 |  |  |  |
| [`2024-li-bevnext`](2024-li-bevnext.yaml) | method | Li et al. | 2024 | BEVNeXt | 10 | 10 |  |  |
| [`2024-li-gafusion`](2024-li-gafusion.yaml) | method | Li et al. | 2024 | GAFusion | 4 | 4 |  |  |
| [`2024-lin-rcbevdet-plus-plus`](2024-lin-rcbevdet-plus-plus.yaml) | method | Lin et al. | 2024 | RCBEVDet++ | 14 | 14 |  |  |
| [`2024-lin-rcbevdet`](2024-lin-rcbevdet.yaml) | method | Lin et al. | 2024 | RCBEVDet | 10 | 10 |  |  |
| [`2024-liu-lion`](2024-liu-lion.yaml) | method | Liu et al. | 2024 | LION | 24 | 8 |  | 16 |
| [`2024-liu-raydn`](2024-liu-raydn.yaml) | method | Liu et al. | 2024 | Ray Denoising | 6 | 6 |  |  |
| [`2024-liu-sparsedet`](2024-liu-sparsedet.yaml) | method | Liu et al. | 2024 | SparseDet | 10 | 4 | 6 |  |
| [`2024-pan-clip-bevformer`](2024-pan-clip-bevformer.yaml) | method | Pan et al. | 2024 | CLIP-BEVFormer | 16 | 16 |  |  |
| [`2024-song-graphbev`](2024-song-graphbev.yaml) | method | Song et al. | 2024 | GraphBEV | 4 | 4 |  |  |
| [`2024-song-lirafusion`](2024-song-lirafusion.yaml) | method | Song et al. | 2024 | LiRaFusion | 4 | 4 |  |  |
| [`2024-song-robofusion`](2024-song-robofusion.yaml) | method | Song et al. | 2024 | RoboFusion | 30 | 12 | 18 |  |
| [`2024-wu-cpd`](2024-wu-cpd.yaml) | method | Wu et al. | 2024 | CPD | 0 |  |  |  |
| [`2024-xia-henet`](2024-xia-henet.yaml) | method | Xia et al. | 2024 | HENet | 10 | 10 |  |  |
| [`2024-yan-monocd`](2024-yan-monocd.yaml) | method | Yan et al. | 2024 | MonoCD | 12 |  | 12 |  |
| [`2024-yang-unipad`](2024-yang-unipad.yaml) | method | Yang et al. | 2024 | UniPAD | 8 | 8 |  |  |
| [`2024-yin-is-fusion`](2024-yin-is-fusion.yaml) | method | Yin et al. | 2024 | IS-Fusion | 6 | 6 |  |  |
| [`2024-zhang-geobev`](2024-zhang-geobev.yaml) | method | Zhang et al. | 2024 | GeoBEV | 12 | 12 |  |  |
| [`2024-zhang-safdnet`](2024-zhang-safdnet.yaml) | method | Zhang et al. | 2024 | SAFDNet | 12 | 4 |  | 8 |
| [`2024-zhang-sparselif`](2024-zhang-sparselif.yaml) | method | Zhang et al. | 2024 | SparseLIF | 8 | 8 |  |  |
| [`2024-zhang-voxel-mamba`](2024-zhang-voxel-mamba.yaml) | method | Zhang et al. | 2024 | Voxel Mamba | 12 | 4 |  | 8 |
| [`2024-zhao-crkd`](2024-zhao-crkd.yaml) | method | Zhao et al. | 2024 | CRKD | 6 | 6 |  |  |
| [`2024-zhao-simplebev`](2024-zhao-simplebev.yaml) | method | Zhao et al. | 2024 | SimpleBEV | 4 | 4 |  |  |
| [`2025-bang-rctdistill`](2025-bang-rctdistill.yaml) | method | Bang et al. | 2025 | RCTDistill | 8 | 8 |  |  |
| [`2025-chu-racformer`](2025-chu-racformer.yaml) | method | Chu et al. | 2025 | RaCFormer | 8 | 8 |  |  |
| [`2025-ding-sslfusion`](2025-ding-sslfusion.yaml) | method | Ding et al. | 2025 | SSLFusion | 6 |  | 6 |  |
| [`2025-ji-ropetr`](2025-ji-ropetr.yaml) | method | Ji et al. | 2025 | RoPETR | 6 | 6 |  |  |
| [`2025-kappeler-dualviewdistill`](2025-kappeler-dualviewdistill.yaml) | method | Käppeler et al. | 2025 | DualViewDistill | 8 | 8 |  |  |
| [`2025-li-corenet`](2025-li-corenet.yaml) | method | Li et al. | 2025 | CoreNet | 10 | 10 |  |  |
| [`2025-liu-monotakd`](2025-liu-monotakd.yaml) | method | Liu et al. | 2025 | MonoTAKD | 14 | 8 | 6 |  |
| [`2025-nisar-psa-ssl`](2025-nisar-psa-ssl.yaml) | method | Nisar and Waslander | 2025 | PSA-SSL | 3 |  | 3 |  |
| [`2025-pu-monodgp`](2025-pu-monodgp.yaml) | method | Pu et al. | 2025 | MonoDGP | 6 |  | 6 |  |
| [`2025-sadeghian-relifusion`](2025-sadeghian-relifusion.yaml) | method | Sadeghian et al. | 2025 | ReliFusion | 2 | 2 |  |  |
| [`2025-wang-mambafusion`](2025-wang-mambafusion.yaml) | method | Wang et al. | 2025 | MambaFusion | 8 | 8 |  |  |
| [`2025-yang-monoclue`](2025-yang-monoclue.yaml) | method | Yang et al. | 2025 | MonoCLUE | 12 |  | 12 |  |
| [`2025-ye-bevdiffuser`](2025-ye-bevdiffuser.yaml) | method | Ye et al. | 2025 | BEVDiffuser | 8 | 8 |  |  |
| [`2025-yue-roburcdet`](2025-yue-roburcdet.yaml) | method | Yue et al. | 2025 | RobuRCDet | 4 | 4 |  |  |
| [`2025-zhang-3dgeodet`](2025-zhang-3dgeodet.yaml) | method | Zhang et al. | 2025 | 3DGeoDet | 3 |  | 3 |  |
| [`2025-zhang-bevdilation`](2025-zhang-bevdilation.yaml) | method | Zhang et al. | 2025 | BEVDilation | 7 | 6 |  | 1 |
| [`2025-zhang-fgu3r`](2025-zhang-fgu3r.yaml) | method | Zhang et al. | 2025 | FGU3R | 5 | 2 | 3 |  |
| [`2025-zhao-sp3d`](2025-zhao-sp3d.yaml) | method | Zhao et al. | 2025 | SP3D | 0 |  |  |  |
| [`2025-zhu-cpdet3d`](2025-zhu-cpdet3d.yaml) | method | Zhu et al. | 2025 | CPDet3D | 0 |  |  |  |
| [`2026-jia-dgfusion`](2026-jia-dgfusion.yaml) | method | Jia et al. | 2026 | DGFusion | 4 | 4 |  |  |
| [`2026-sgaravatti-lcf3d`](2026-sgaravatti-lcf3d.yaml) | method | Sgaravatti et al. | 2026 | LCF3D | 26 | 8 | 18 |  |
| [`2026-wang-mv2dfusion`](2026-wang-mv2dfusion.yaml) | method | Wang et al. | 2026 | MV2DFusion | 8 | 8 |  |  |
| [`2026-xu-tigdistill-bev`](2026-xu-tigdistill-bev.yaml) | method | Xu et al. | 2026 | TiGDistill-BEV | 10 | 10 |  |  |
| [`2026-zhang-monoia`](2026-zhang-monoia.yaml) | method | Zhang et al. | 2026 | MonoIA | 6 |  | 6 |  |
| [`2026-zhou-fastpillars`](2026-zhou-fastpillars.yaml) | method | Zhou et al. | 2026 | FastPillars | 20 | 2 |  | 18 |
| [`2026-zhu-ad-l-jepa`](2026-zhu-ad-l-jepa.yaml) | method | Zhu et al. | 2026 | AD-L-JEPA | 24 |  | 24 |  |

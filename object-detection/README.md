# Object detection

Papers on object detection in images, where a model gives the boxes and the classes of the objects from a fixed list of classes, and the results they report on COCO: 153 works (148 method papers, 2 comparative studies, 2 reviews, 1 dataset paper) and 561 values (405 on val2017, 156 on test-dev). 122 works have values; the other 31 are on the task and report only on other datasets, other measures or without the name of the split, as their notes say. No value is checked by a person yet.

One dataset and one metric are recorded:

1. `COCO`: MS COCO with its 80 classes, on val2017 (5,000 images) or on test-dev.
2. `ap`: the average precision of the boxes, averaged over the IoU thresholds from 0.50 to 0.95 and over the classes, in percent.

`protocol_stated` starts with three sentences:

1. The split: `COCO val2017.` or `COCO test-dev.` Papers also write val, minival or val-5k for the same 5,000 images; the word of the paper is in the free words. The validation set of 2014 with about 40,000 images is another set, and its values are not recorded.
2. The test scale: `Single scale.`, `Multi-scale test.` (also written as test-time augmentation or TTA) or `Test scale not stated.` `Single scale.` is also used when the paper gives one test image size for the model, in its text or in a column of the result table, and names no other. A size that is given only for the training does not count.
3. The extra detection data: `Extra data: Objects365.`, `Extra data: <name>.` or `No extra data stated.` The pretraining of the backbone for classification is not extra data and stands in the free words.

After these sentences come words of the paper on the backbone and its pretraining, the training schedule, the input size and the number of queries.

Two values are comparable only when the split, the test scale and the extra data agree. The backbone, its pretraining and the length of the training change the value a lot, so they must be compared too. For real-time detectors the input size is a part of the setup. The numbers on val2017 and on test-dev are close, but they are not the same measure.

Not recorded: AP50, AP75, AP by object size, average recall, speed and FLOPs; Pascal VOC, LVIS, Objects365, OpenImages, CrowdHuman and every other dataset; the mask AP, which belongs to `instance-segmentation`; open-vocabulary, few-shot, semi-supervised, weakly supervised, incremental and domain-adaptive detection; 3D, oriented, face and video object detection; values on COCO-C or on a part of the classes. A value is recorded only when the paper names the split, in the table, its caption or the text. A figure that plots or repeats the value names its split, a figure that only shows sample images does not. A method that is applied without training to a released detector has no value here. A method paper has the values of its final models only, at most four for each split. When there are more, these are the best models; when single-scale and multi-scale values are both printed for these models, they are the two best models with both.

The papers were found in two passes:

1. The first pass (2026-12-27) searched arXiv, Semantic Scholar, OpenAlex and Crossref: 4,279 titles after the removal of duplicates. Its files are the best known methods of the task, then the most cited candidates, then recent ones.
2. The second pass (2026-12-28) searched arXiv and OpenAlex for papers of 2024 to 2026 and for papers with an open copy outside arXiv. Of 212 titles that fit the topic, 88 were read: first the ones with a named venue, then the ones that name COCO and its measures most often. 73 of them have a file here, and the other 15 are not on the task.

For each paper the arXiv copy was read, or the open copy of the publisher when there is no arXiv copy. It can differ from the published version; the notes name the version. What is missing: 81 titles of the second pass that were not read, papers whose download was refused or failed (33 titles), and older papers without an arXiv copy. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched.

| File | Type | Authors | Year | Method | Values | COCO |
|---|---|---|---|---|---|---|
| [`2014-lin-coco`](2014-lin-coco.yaml) | dataset | Lin et al. | 2014 |  | 0 |  |
| [`2016-liu-ssd`](2016-liu-ssd.yaml) | method | Liu et al. | 2016 | SSD | 4 | 4 |
| [`2017-he-mask-r-cnn`](2017-he-mask-r-cnn.yaml) | method | He et al. | 2017 | Mask R-CNN | 4 | 4 |
| [`2017-huang-speed-accuracy-trade-offs`](2017-huang-speed-accuracy-trade-offs.yaml) | comparative | Huang et al. | 2017 |  | 8 | 8 |
| [`2017-lin-fpn`](2017-lin-fpn.yaml) | method | Lin et al. | 2017 | FPN | 2 | 2 |
| [`2017-lin-retinanet`](2017-lin-retinanet.yaml) | method | Lin et al. | 2017 | RetinaNet | 2 | 2 |
| [`2017-redmon-yolov2`](2017-redmon-yolov2.yaml) | method | Redmon and Farhadi | 2017 | YOLOv2 | 1 | 1 |
| [`2017-ren-faster-r-cnn`](2017-ren-faster-r-cnn.yaml) | method | Ren et al. | 2017 | Faster R-CNN | 2 | 2 |
| [`2018-cai-cascade-rcnn`](2018-cai-cascade-rcnn.yaml) | method | Cai and Vasconcelos | 2018 | Cascade R-CNN | 8 | 8 |
| [`2018-redmon-yolov3`](2018-redmon-yolov3.yaml) | method | Redmon and Farhadi | 2018 | YOLOv3 | 0 |  |
| [`2018-zhang-refinedet`](2018-zhang-refinedet.yaml) | method | Zhang et al. | 2018 | RefineDet | 4 | 4 |
| [`2019-chen-htc`](2019-chen-htc.yaml) | method | Chen et al. | 2019 | HTC | 4 | 4 |
| [`2019-chen-mmdetection`](2019-chen-mmdetection.yaml) | comparative | Chen et al. | 2019 |  | 50 | 50 |
| [`2019-duan-centernet`](2019-duan-centernet.yaml) | method | Duan et al. | 2019 | CenterNet | 6 | 6 |
| [`2019-li-tridentnet`](2019-li-tridentnet.yaml) | method | Li et al. | 2019 | TridentNet | 6 | 6 |
| [`2019-pang-libra-r-cnn`](2019-pang-libra-r-cnn.yaml) | method | Pang et al. | 2019 | Libra R-CNN | 5 | 5 |
| [`2019-tian-fcos`](2019-tian-fcos.yaml) | method | Tian et al. | 2019 | FCOS | 6 | 6 |
| [`2019-yang-reppoints`](2019-yang-reppoints.yaml) | method | Yang et al. | 2019 | RepPoints | 8 | 8 |
| [`2019-zhang-freeanchor`](2019-zhang-freeanchor.yaml) | method | Zhang et al. | 2019 | FreeAnchor | 4 | 4 |
| [`2019-zhou-centernet`](2019-zhou-centernet.yaml) | method | Zhou et al. | 2019 | CenterNet | 8 | 8 |
| [`2020-bochkovskiy-yolov4`](2020-bochkovskiy-yolov4.yaml) | method | Bochkovskiy et al. | 2020 | YOLOv4 | 3 | 3 |
| [`2020-carion-detr`](2020-carion-detr.yaml) | method | Carion et al. | 2020 | DETR | 4 | 4 |
| [`2020-du-spinenet`](2020-du-spinenet.yaml) | method | Du et al. | 2020 | SpineNet | 8 | 8 |
| [`2020-kim-paa`](2020-kim-paa.yaml) | method | Kim and Lee | 2020 | PAA | 5 | 5 |
| [`2020-law-cornernet`](2020-law-cornernet.yaml) | method | Law and Deng | 2020 | CornerNet | 3 | 3 |
| [`2020-li-gfl`](2020-li-gfl.yaml) | method | Li et al. | 2020 | GFL | 5 | 5 |
| [`2020-tan-efficientdet`](2020-tan-efficientdet.yaml) | method | Tan et al. | 2020 | EfficientDet | 8 | 8 |
| [`2020-zhang-atss`](2020-zhang-atss.yaml) | method | Zhang et al. | 2020 | ATSS | 6 | 6 |
| [`2021-chen-yolof`](2021-chen-yolof.yaml) | method | Chen et al. | 2021 | YOLOF | 5 | 5 |
| [`2021-dai-dyhead`](2021-dai-dyhead.yaml) | method | Dai et al. | 2021 | DyHead | 7 | 7 |
| [`2021-feng-tood`](2021-feng-tood.yaml) | method | Feng et al. | 2021 | TOOD | 6 | 6 |
| [`2021-ge-ota`](2021-ge-ota.yaml) | method | Ge et al. | 2021 | OTA | 6 | 6 |
| [`2021-ge-yolox`](2021-ge-yolox.yaml) | method | Ge et al. | 2021 | YOLOX | 7 | 7 |
| [`2021-li-gflv2`](2021-li-gflv2.yaml) | method | Li et al. | 2021 | GFLV2 | 8 | 8 |
| [`2021-liu-swin-transformer`](2021-liu-swin-transformer.yaml) | method | Liu et al. | 2021 | Swin Transformer | 5 | 5 |
| [`2021-meng-conditional-detr`](2021-meng-conditional-detr.yaml) | method | Meng et al. | 2021 | Conditional DETR | 4 | 4 |
| [`2021-qiao-detectors`](2021-qiao-detectors.yaml) | method | Qiao et al. | 2021 | DetectoRS | 5 | 5 |
| [`2021-sun-sparse-rcnn`](2021-sun-sparse-rcnn.yaml) | method | Sun et al. | 2021 | Sparse R-CNN | 7 | 7 |
| [`2021-wang-scaled-yolov4`](2021-wang-scaled-yolov4.yaml) | method | Wang et al. | 2021 | Scaled-YOLOv4 | 7 | 7 |
| [`2021-zhang-varifocalnet`](2021-zhang-varifocalnet.yaml) | method | Zhang et al. | 2021 | VarifocalNet | 8 | 8 |
| [`2021-zhu-deformable-detr`](2021-zhu-deformable-detr.yaml) | method | Zhu et al. | 2021 | Deformable DETR | 7 | 7 |
| [`2022-chen-pix2seq`](2022-chen-pix2seq.yaml) | method | Chen et al. | 2022 | Pix2Seq | 4 | 4 |
| [`2022-li-dn-detr`](2022-li-dn-detr.yaml) | method | Li et al. | 2022 | DN-DETR | 4 | 4 |
| [`2022-li-mvitv2`](2022-li-mvitv2.yaml) | method | Li et al. | 2022 | MViTv2 | 4 | 4 |
| [`2022-li-vitdet`](2022-li-vitdet.yaml) | method | Li et al. | 2022 | ViTDet | 4 | 4 |
| [`2022-li-yolov6`](2022-li-yolov6.yaml) | method | Li et al. | 2022 | YOLOv6 | 4 | 4 |
| [`2022-liu-convnext`](2022-liu-convnext.yaml) | method | Liu et al. | 2022 | ConvNeXt | 0 |  |
| [`2022-liu-dab-detr`](2022-liu-dab-detr.yaml) | method | Liu et al. | 2022 | DAB-DETR | 4 | 4 |
| [`2022-liu-swin-transformer-v2`](2022-liu-swin-transformer-v2.yaml) | method | Liu et al. | 2022 | Swin Transformer V2 | 6 | 6 |
| [`2022-lyu-rtmdet`](2022-lyu-rtmdet.yaml) | method | Lyu et al. | 2022 | RTMDet | 4 | 4 |
| [`2022-xu-damo-yolo`](2022-xu-damo-yolo.yaml) | method | Xu et al. | 2022 | DAMO-YOLO | 4 | 4 |
| [`2022-xu-pp-yoloe`](2022-xu-pp-yoloe.yaml) | method | Xu et al. | 2022 | PP-YOLOE | 5 | 5 |
| [`2023-chen-diffusiondet`](2023-chen-diffusiondet.yaml) | method | Chen et al. | 2023 | DiffusionDet | 4 | 4 |
| [`2023-chen-group-detr`](2023-chen-group-detr.yaml) | method | Chen et al. | 2023 | Group DETR | 5 | 5 |
| [`2023-chen-vit-adapter`](2023-chen-vit-adapter.yaml) | method | Chen et al. | 2023 | ViT-Adapter | 8 | 8 |
| [`2023-fang-eva`](2023-fang-eva.yaml) | method | Fang et al. | 2023 | EVA | 5 | 5 |
| [`2023-jia-h-detr`](2023-jia-h-detr.yaml) | method | Jia et al. | 2023 | H-DETR | 4 | 4 |
| [`2023-li-mask-dino`](2023-li-mask-dino.yaml) | method | Li et al. | 2023 | Mask DINO | 4 | 4 |
| [`2023-wang-gold-yolo`](2023-wang-gold-yolo.yaml) | method | Wang et al. | 2023 | Gold-YOLO | 4 | 4 |
| [`2023-wang-internimage`](2023-wang-internimage.yaml) | method | Wang et al. | 2023 | InternImage | 6 | 6 |
| [`2023-wang-yolov7`](2023-wang-yolov7.yaml) | method | Wang et al. | 2023 | YOLOv7 | 8 | 8 |
| [`2023-zhang-ddq`](2023-zhang-ddq.yaml) | method | Zhang et al. | 2023 | DDQ | 8 | 8 |
| [`2023-zhang-dino`](2023-zhang-dino.yaml) | method | Zhang et al. | 2023 | DINO | 6 | 6 |
| [`2023-zong-co-detr`](2023-zong-co-detr.yaml) | method | Zong et al. | 2023 | Co-DETR | 5 | 5 |
| [`2024-chen-lw-detr`](2024-chen-lw-detr.yaml) | method | Chen et al. | 2024 | LW-DETR | 4 | 4 |
| [`2024-chen-pelk`](2024-chen-pelk.yaml) | method | Chen et al. | 2024 | PeLK | 0 |  |
| [`2024-fu-frozen-detr`](2024-fu-frozen-detr.yaml) | method | Fu et al. | 2024 | Frozen-DETR | 4 | 4 |
| [`2024-geetha-what-yolov6-deep`](2024-geetha-what-yolov6-deep.yaml) | review | Geetha | 2024 |  | 0 |  |
| [`2024-heo-rotary-position-embedding`](2024-heo-rotary-position-embedding.yaml) | method | Heo et al. | 2024 | RoPE-ViT | 0 |  |
| [`2024-hou-relation-detr`](2024-hou-relation-detr.yaml) | method | Hou et al. | 2024 | Relation-DETR | 3 | 3 |
| [`2024-hou-salience-detr`](2024-hou-salience-detr.yaml) | method | Hou et al. | 2024 | Salience DETR | 1 | 1 |
| [`2024-huang-hybrid-classification-regressi`](2024-huang-hybrid-classification-regressi.yaml) | method | Huang et al. | 2024 | HCRAL | 4 | 4 |
| [`2024-ji-yolo-tla`](2024-ji-yolo-tla.yaml) | method | Ji et al. | 2024 | YOLO-TLA | 2 | 2 |
| [`2024-jiang-consistencydet`](2024-jiang-consistencydet.yaml) | method | Jiang et al. | 2024 | ConsistencyDet | 3 | 3 |
| [`2024-li-simple-background-augmentation`](2024-li-simple-background-augmentation.yaml) | method | Li et al. | 2024 | Background Augmentation | 0 |  |
| [`2024-liu-improved-method-enhancing`](2024-liu-improved-method-enhancing.yaml) | method | Liu et al. | 2024 | Improved YOLOv8s | 1 | 1 |
| [`2024-liu-knowledge-distillation-query`](2024-liu-knowledge-distillation-query.yaml) | method | Liu et al. | 2024 | QSKD | 4 | 4 |
| [`2024-luo-integer-valued-training`](2024-luo-integer-valued-training.yaml) | method | Luo et al. | 2024 | SpikeYOLO | 4 | 4 |
| [`2024-lv-rt-detrv2`](2024-lv-rt-detrv2.yaml) | method | Lv et al. | 2024 | RT-DETRv2 | 4 | 4 |
| [`2024-nan-di-maskdino`](2024-nan-di-maskdino.yaml) | method | Nan et al. | 2024 | DI-MaskDINO | 4 | 4 |
| [`2024-shi-plain-det`](2024-shi-plain-det.yaml) | method | Shi et al. | 2024 | Plain-Det | 2 | 2 |
| [`2024-singh-sdlnet`](2024-singh-sdlnet.yaml) | method | Singh and Lobo | 2024 | SDLNet | 0 |  |
| [`2024-su-proposal-free-fully`](2024-su-proposal-free-fully.yaml) | method | Su et al. | 2024 | PF-FCN | 0 |  |
| [`2024-tang-online-pseudo-label`](2024-tang-online-pseudo-label.yaml) | method | Tang et al. | 2024 | OPL-UOD | 0 |  |
| [`2024-wang-based-grouped-residuals`](2024-wang-based-grouped-residuals.yaml) | method | Wang et al. | 2024 | G-ResNet50 with MSA and CIoU | 0 |  |
| [`2024-wang-value-guided-adaptive`](2024-wang-value-guided-adaptive.yaml) | method | Wang et al. | 2024 | ValCopy-Paste | 0 |  |
| [`2024-wang-yolov10`](2024-wang-yolov10.yaml) | method | Wang et al. | 2024 | YOLOv10 | 4 | 4 |
| [`2024-wang-yolov9`](2024-wang-yolov9.yaml) | method | Wang et al. | 2024 | YOLOv9 | 4 | 4 |
| [`2024-yang-fisher-aware-quantization`](2024-yang-fisher-aware-quantization.yaml) | method | Yang et al. | 2024 | Fisher-aware quantization | 2 | 2 |
| [`2024-yun-shvit`](2024-yun-shvit.yaml) | method | Yun and Ro | 2024 | SHViT | 0 |  |
| [`2024-zeng-adapt-net`](2024-zeng-adapt-net.yaml) | method | Zeng et al. | 2024 | Adapt-Net | 0 |  |
| [`2024-zhao-rt-detr`](2024-zhao-rt-detr.yaml) | method | Zhao et al. | 2024 | RT-DETR | 4 | 4 |
| [`2024-zhu-vision-mamba`](2024-zhu-vision-mamba.yaml) | method | Zhu et al. | 2024 | Vim | 1 | 1 |
| [`2024-zou-adaptive-noise-powered`](2024-zou-adaptive-noise-powered.yaml) | method | Zou et al. | 2024 | DifAda | 1 | 1 |
| [`2025-cao-cross-dino`](2025-cao-cross-dino.yaml) | method | Cao et al. | 2025 | Cross-DINO | 4 | 4 |
| [`2025-ennaama-enhanced-yolov7-mobilenetv3`](2025-ennaama-enhanced-yolov7-mobilenetv3.yaml) | method | Ennaama et al. | 2025 | MobileNetv3-YOLOv7 | 0 |  |
| [`2025-fan-spikedet`](2025-fan-spikedet.yaml) | method | Fan et al. | 2025 | SpikeDet | 4 | 4 |
| [`2025-guan-gaussian-combined-distance`](2025-guan-gaussian-combined-distance.yaml) | method | Guan et al. | 2025 | GCD | 0 |  |
| [`2025-hatamizadeh-mambavision`](2025-hatamizadeh-mambavision.yaml) | method | Hatamizadeh and Kautz | 2025 | MambaVision | 0 |  |
| [`2025-huang-deim`](2025-huang-deim.yaml) | method | Huang et al. | 2025 | DEIM | 4 | 4 |
| [`2025-huang-deimv2`](2025-huang-deimv2.yaml) | method | Huang et al. | 2025 | DEIMv2 | 4 | 4 |
| [`2025-huang-yolo-pro`](2025-huang-yolo-pro.yaml) | method | Huang et al. | 2025 | YOLO-PRO | 4 | 4 |
| [`2025-jiang-msquant`](2025-jiang-msquant.yaml) | method | Jiang et al. | 2025 | MSQuant | 0 |  |
| [`2025-kang-lp-detr`](2025-kang-lp-detr.yaml) | method | Kang et al. | 2025 | LP-DETR | 3 | 3 |
| [`2025-lei-yolov13`](2025-lei-yolov13.yaml) | method | Lei et al. | 2025 | YOLOv13 | 4 | 4 |
| [`2025-li-lr-net`](2025-li-lr-net.yaml) | method | Li et al. | 2025 | LR-Net | 0 |  |
| [`2025-li-rethinking-features-fused`](2025-li-rethinking-features-fused.yaml) | method | Li | 2025 | SYolo | 3 | 3 |
| [`2025-lin-yolo-master`](2025-lin-yolo-master.yaml) | method | Lin et al. | 2025 | YOLO-Master | 0 |  |
| [`2025-makkar-vajrav1-most-accurate`](2025-makkar-vajrav1-most-accurate.yaml) | method | Makkar | 2025 | VajraV1 | 4 | 4 |
| [`2025-nan-mi-detr`](2025-nan-mi-detr.yaml) | method | Nan et al. | 2025 | MI-DETR | 3 | 3 |
| [`2025-nguyen-enhancing-rt-detr`](2025-nguyen-enhancing-rt-detr.yaml) | method | Nguyen et al. | 2025 | MoE RT-DETR | 4 | 4 |
| [`2025-peng-d-fine`](2025-peng-d-fine.yaml) | method | Peng et al. | 2025 | D-FINE | 4 | 4 |
| [`2025-qi-exploiting-deformable-dilated`](2025-qi-exploiting-deformable-dilated.yaml) | method | Qi et al. | 2025 | D2FM-HierarchyEncoder | 4 | 4 |
| [`2025-sapkota-ultralytics-yolo-evolution`](2025-sapkota-ultralytics-yolo-evolution.yaml) | review | Sapkota and Karkee | 2025 |  | 0 |  |
| [`2025-seo-mcaq-yolo`](2025-seo-mcaq-yolo.yaml) | method | Seo et al. | 2025 | MCAQ-YOLO | 1 | 1 |
| [`2025-shaker-groupmamba`](2025-shaker-groupmamba.yaml) | method | Shaker et al. | 2025 | GroupMamba | 0 |  |
| [`2025-sun-cq-dino`](2025-sun-cq-dino.yaml) | method | Sun et al. | 2025 | CQ-DINO | 1 | 1 |
| [`2025-sun-online-data-curation`](2025-sun-online-data-curation.yaml) | method | Sun et al. | 2025 | DetGain | 4 | 4 |
| [`2025-tian-yolov12`](2025-tian-yolov12.yaml) | method | Tian et al. | 2025 | YOLOv12 | 4 | 4 |
| [`2025-wang-parameter-inverted-pyramid`](2025-wang-parameter-inverted-pyramid.yaml) | method | Wang et al. | 2025 | PIIP | 4 | 4 |
| [`2025-wu-bidirectional-dynamic-threshol`](2025-wu-bidirectional-dynamic-threshol.yaml) | method | Wu et al. | 2025 | BD-SNN | 0 |  |
| [`2025-yagi-extending-dataset-pruning`](2025-yagi-extending-dataset-pruning.yaml) | method | Yagi | 2025 | VPS | 0 |  |
| [`2025-yasir-bn-snn`](2025-yasir-bn-snn.yaml) | method | Yasir and Kim | 2025 | BN-SNN | 0 |  |
| [`2025-yu-brain-inspired-stepwise`](2025-yu-brain-inspired-stepwise.yaml) | method | Yu et al. | 2025 | SPM | 3 | 3 |
| [`2025-zhang-depth-wise-convolutions`](2025-zhang-depth-wise-convolutions.yaml) | method | Zhang et al. | 2025 | Depth-Wise Convolution bypass | 0 |  |
| [`2025-zhang-dual-r-detr`](2025-zhang-dual-r-detr.yaml) | method | Zhang et al. | 2025 | Dual-R-DETR | 4 | 4 |
| [`2026-dara-enyolo-world`](2026-dara-enyolo-world.yaml) | method | Dara et al. | 2026 | EnYOLO-World | 3 | 3 |
| [`2026-guan-rfassigner`](2026-guan-rfassigner.yaml) | method | Guan et al. | 2026 | RFAssigner | 1 | 1 |
| [`2026-he-differentiable-virtual-slot`](2026-he-differentiable-virtual-slot.yaml) | method | He et al. | 2026 | DVSP | 3 | 3 |
| [`2026-hsieh-tinyformer`](2026-hsieh-tinyformer.yaml) | method | Hsieh et al. | 2026 | TinyFormer | 4 | 4 |
| [`2026-huang-le-detr`](2026-huang-le-detr.yaml) | method | Huang et al. | 2026 | Le-DETR | 3 | 3 |
| [`2026-jocher-yolo26`](2026-jocher-yolo26.yaml) | method | Jocher et al. | 2026 | YOLO26 | 4 | 4 |
| [`2026-jung-dependent-inquiry-head`](2026-jung-dependent-inquiry-head.yaml) | method | Jung and Lee | 2026 | Routed MI-DETR | 1 | 1 |
| [`2026-kang-paq-detr`](2026-kang-paq-detr.yaml) | method | Kang et al. | 2026 | PaQ-DETR | 4 | 4 |
| [`2026-kurinov-tape-ml-v3-5`](2026-kurinov-tape-ml-v3-5.yaml) | method | Kurinov and Upatov | 2026 | TAPe+ML v3.5 | 1 | 1 |
| [`2026-lee-mds-detr`](2026-lee-mds-detr.yaml) | method | Lee et al. | 2026 | MDS-DETR | 4 | 4 |
| [`2026-li-don-t-let`](2026-li-don-t-let.yaml) | method | Li et al. | 2026 | Association DETR | 4 | 4 |
| [`2026-liao-rt-detrv4`](2026-liao-rt-detrv4.yaml) | method | Liao et al. | 2026 | RT-DETRv4 | 4 | 4 |
| [`2026-liu-h2-detr`](2026-liu-h2-detr.yaml) | method | Liu et al. | 2026 | H2-DETR | 4 | 4 |
| [`2026-robinson-rf-detr`](2026-robinson-rf-detr.yaml) | method | Robinson et al. | 2026 | RF-DETR | 4 | 4 |
| [`2026-sbeyti-depth-as-prior`](2026-sbeyti-depth-as-prior.yaml) | method | Sbeyti and Klein | 2026 | DepthPrior | 2 | 2 |
| [`2026-wang-reparameterizing-your-weight`](2026-wang-reparameterizing-your-weight.yaml) | method | Wang | 2026 | IR-ODWSP | 0 |  |
| [`2026-xie-does-yolo-really`](2026-xie-does-yolo-really.yaml) | method | Xie et al. | 2026 | AFSS | 0 |  |
| [`2026-xing-enhanced-knowledge-distillatio`](2026-xing-enhanced-knowledge-distillatio.yaml) | method | Xing et al. | 2026 | TPRD | 4 | 4 |
| [`2026-yang-aligndet`](2026-yang-aligndet.yaml) | method | Yang and Li | 2026 | AlignDet | 1 | 1 |
| [`2026-yi-distilling-monte-carlo`](2026-yi-distilling-monte-carlo.yaml) | method | Yi et al. | 2026 | UET | 4 | 4 |
| [`2026-zhang-ca-yolo`](2026-zhang-ca-yolo.yaml) | method | Zhang et al. | 2026 | CA-YOLO | 0 |  |
| [`2026-zhang-dynamic-query-as`](2026-zhang-dynamic-query-as.yaml) | method | Zhang et al. | 2026 | BUTR | 0 |  |
| [`2027-baty-mamba2d`](2027-baty-mamba2d.yaml) | method | Baty et al. | 2027 | Mamba2D | 0 |  |
| [`2027-cao-putting-registers-to-work`](2027-cao-putting-registers-to-work.yaml) | method | Cao et al. | 2027 | TAP | 2 | 2 |
| [`2027-fan-match-one-learn-with-graph`](2027-fan-match-one-learn-with-graph.yaml) | method | Fan et al. | 2027 | BS-O2G | 4 | 4 |
| [`2027-zhang-mr-detr-plusplus`](2027-zhang-mr-detr-plusplus.yaml) | method | Zhang et al. | 2027 | Mr. DETR++ | 4 | 4 |
| [`2027-zhang-unleashing-snns-modulated`](2027-zhang-unleashing-snns-modulated.yaml) | method | Zhang et al. | 2027 | SpikeDet | 4 | 4 |

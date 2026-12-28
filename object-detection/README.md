# Object detection

Papers on object detection in images, where a model gives the boxes and the classes of the objects from a fixed list of classes, and the results they report on COCO: 80 works (77 method papers, 2 comparative studies, 1 dataset paper) and 428 values (276 on val2017, 152 on test-dev). 77 works have values; the other 3 are on the task and report only on other datasets, other measures or without the name of the split, as their notes say. No value is checked by a person yet.

One dataset and one metric are recorded:

1. `COCO`: MS COCO with its 80 classes, on val2017 (5,000 images) or on test-dev.
2. `ap`: the average precision of the boxes, averaged over the IoU thresholds from 0.50 to 0.95 and over the classes, in percent.

`protocol_stated` starts with three sentences:

1. The split: `COCO val2017.` or `COCO test-dev.` Papers also write val, minival or val-5k for the same 5,000 images; the word of the paper is in the free words. The validation set of 2014 with about 40,000 images is another set, and its values are not recorded.
2. The test scale: `Single scale.`, `Multi-scale test.` (also written as test-time augmentation or TTA) or `Test scale not stated.` `Single scale.` is also used when the paper gives one test image size for the model, in its text or in a column of the result table, and names no other. A size that is given only for the training does not count.
3. The extra detection data: `Extra data: Objects365.`, `Extra data: <name>.` or `No extra data stated.` The pretraining of the backbone for classification is not extra data and stands in the free words.

After these sentences come words of the paper on the backbone and its pretraining, the training schedule, the input size and the number of queries.

Two values are comparable only when the split, the test scale and the extra data agree. The backbone, its pretraining and the length of the training change the value a lot, so they must be compared too. For real-time detectors the input size is a part of the setup. The numbers on val2017 and on test-dev are close, but they are not the same measure.

Not recorded: AP50, AP75, AP by object size, average recall, speed and FLOPs; Pascal VOC, LVIS, Objects365, OpenImages, CrowdHuman and every other dataset; the mask AP, which belongs to `instance-segmentation`; open-vocabulary, few-shot, semi-supervised, weakly supervised, incremental and domain-adaptive detection; 3D, oriented, face and video object detection; values on COCO-C or on a part of the classes. A value is recorded only when the paper names the split, in the table, its caption or the text. A method paper has the values of its final models only, at most four for each split. When there are more, these are the best models; when single-scale and multi-scale values are both printed for these models, they are the two best models with both.

The candidates come from arXiv, Semantic Scholar, OpenAlex and Crossref (2026-12-27): 4,279 titles after the removal of duplicates. The files are the best known methods of the task, then the most cited candidates, then recent ones of 2024 to 2026. For each paper the arXiv copy was read, which can differ from the published version; the notes name the version. What is missing: papers without an arXiv copy (they were not looked up elsewhere), most backbone papers with a part on detection, and most papers of the last two years. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched.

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
| [`2024-hou-relation-detr`](2024-hou-relation-detr.yaml) | method | Hou et al. | 2024 | Relation-DETR | 3 | 3 |
| [`2024-lv-rt-detrv2`](2024-lv-rt-detrv2.yaml) | method | Lv et al. | 2024 | RT-DETRv2 | 4 | 4 |
| [`2024-wang-yolov10`](2024-wang-yolov10.yaml) | method | Wang et al. | 2024 | YOLOv10 | 4 | 4 |
| [`2024-wang-yolov9`](2024-wang-yolov9.yaml) | method | Wang et al. | 2024 | YOLOv9 | 4 | 4 |
| [`2024-zhao-rt-detr`](2024-zhao-rt-detr.yaml) | method | Zhao et al. | 2024 | RT-DETR | 4 | 4 |
| [`2025-huang-deim`](2025-huang-deim.yaml) | method | Huang et al. | 2025 | DEIM | 4 | 4 |
| [`2025-huang-deimv2`](2025-huang-deimv2.yaml) | method | Huang et al. | 2025 | DEIMv2 | 4 | 4 |
| [`2025-lei-yolov13`](2025-lei-yolov13.yaml) | method | Lei et al. | 2025 | YOLOv13 | 4 | 4 |
| [`2025-nan-mi-detr`](2025-nan-mi-detr.yaml) | method | Nan et al. | 2025 | MI-DETR | 3 | 3 |
| [`2025-peng-d-fine`](2025-peng-d-fine.yaml) | method | Peng et al. | 2025 | D-FINE | 4 | 4 |
| [`2025-tian-yolov12`](2025-tian-yolov12.yaml) | method | Tian et al. | 2025 | YOLOv12 | 4 | 4 |
| [`2026-jocher-yolo26`](2026-jocher-yolo26.yaml) | method | Jocher et al. | 2026 | YOLO26 | 4 | 4 |
| [`2026-liao-rt-detrv4`](2026-liao-rt-detrv4.yaml) | method | Liao et al. | 2026 | RT-DETRv4 | 4 | 4 |
| [`2026-robinson-rf-detr`](2026-robinson-rf-detr.yaml) | method | Robinson et al. | 2026 | RF-DETR | 4 | 4 |
| [`2027-zhang-mr-detr-plusplus`](2027-zhang-mr-detr-plusplus.yaml) | method | Zhang et al. | 2027 | Mr. DETR++ | 4 | 4 |

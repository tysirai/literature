# Instance segmentation

Papers on instance segmentation in images, where a model gives the mask and the class of each object and keeps two objects of one class apart, and the results they report on COCO: 80 works (78 method papers, 1 comparative study, 1 dataset paper) and 380 values (194 on test-dev, 186 on val2017). 78 works have values; the other 2 are on the task and report only on other datasets, other measures or without the name of the split, as their notes say. No value is checked by a person yet.

One dataset and one metric are recorded:

1. `COCO`: MS COCO with its 80 classes, on val2017 (5,000 images) or on test-dev.
2. `ap`: the average precision of the masks, averaged over the IoU thresholds from 0.50 to 0.95 and over the classes, in percent.

`protocol_stated` starts with three sentences:

1. The split: `COCO val2017.` or `COCO test-dev.` Papers also write val, minival or val-5k for the same 5,000 images; the word of the paper is in the free words. The validation set of 2014 with about 40,000 images is another set, and its values are not recorded.
2. The test scale: `Single scale.`, `Multi-scale test.` (also written as test-time augmentation or TTA) or `Test scale not stated.` `Single scale.` is also used when the paper gives one test image size for the model, in its text or in a column of the result table, and names no other. A size that is given only for the training does not count.
3. The extra detection or segmentation data: `Extra data: Objects365.`, `Extra data: <name>.` or `No extra data stated.` The pretraining of the backbone for classification is not extra data and stands in the free words. The same holds for more labels of the same COCO images, for example the COCO-Stuff labels of the semantic branch of HTC.

After these sentences come words of the paper on the backbone and its pretraining, the training schedule, the input size and the framework that the method is added to.

Two values are comparable only when the split, the test scale and the extra data agree. The backbone, its pretraining and the length of the training change the value a lot, so they must be compared too. For real-time methods the input size is a part of the setup. The mask AP is not the box AP: the same table often has both, and the box AP is in the topic `object-detection`.

Not recorded: AP50, AP75, AP by object size, boundary AP, speed and FLOPs; the box AP; LVIS, Cityscapes, ADE20K and every other dataset; panoptic quality and mean IoU; video instance segmentation; open-vocabulary, few-shot, semi-supervised, weakly supervised (box or point labels) and unsupervised settings; promptable segmentation. A value is recorded only when the paper names the split, in the table, its caption or the text. A method paper has the values of its final models only, at most four for each split. When there are more, these are the best models; when single-scale and multi-scale values are both printed for these models, they are the two best models with both.

The candidates come from arXiv, Semantic Scholar, OpenAlex and Crossref (2026-12-27): 1,412 titles after the removal of duplicates. The files are the best known methods of the task, then the most cited candidates, then recent ones of 2024 to 2026. For each paper the arXiv copy was read, which can differ from the published version; the notes name the version. What is missing: papers without an arXiv copy (they were not looked up elsewhere), most backbone papers with a part on instance segmentation, and most papers of the last two years. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched.

| File | Type | Authors | Year | Method | Values | COCO |
|---|---|---|---|---|---|---|
| [`2014-lin-coco`](2014-lin-coco.yaml) | dataset | Lin et al. | 2014 |  | 0 |  |
| [`2017-he-mask-r-cnn`](2017-he-mask-r-cnn.yaml) | method | He et al. | 2017 | Mask R-CNN | 7 | 7 |
| [`2018-chen-masklab`](2018-chen-masklab.yaml) | method | Chen et al. | 2018 | MaskLab | 3 | 3 |
| [`2018-liu-panet`](2018-liu-panet.yaml) | method | Liu et al. | 2018 | PANet | 5 | 5 |
| [`2019-bolya-yolact`](2019-bolya-yolact.yaml) | method | Bolya et al. | 2019 | YOLACT | 5 | 5 |
| [`2019-chen-htc`](2019-chen-htc.yaml) | method | Chen et al. | 2019 | HTC | 5 | 5 |
| [`2019-chen-mmdetection`](2019-chen-mmdetection.yaml) | comparative | Chen et al. | 2019 |  | 16 | 16 |
| [`2019-chen-tensormask`](2019-chen-tensormask.yaml) | method | Chen et al. | 2019 | TensorMask | 3 | 3 |
| [`2019-fang-instaboost`](2019-fang-instaboost.yaml) | method | Fang et al. | 2019 | InstaBoost | 3 | 3 |
| [`2019-huang-mask-scoring-r-cnn`](2019-huang-mask-scoring-r-cnn.yaml) | method | Huang et al. | 2019 | Mask Scoring R-CNN | 7 | 7 |
| [`2019-ying-embedmask`](2019-ying-embedmask.yaml) | method | Ying et al. | 2019 | EmbedMask | 5 | 5 |
| [`2020-cao-sipmask`](2020-cao-sipmask.yaml) | method | Cao et al. | 2020 | SipMask | 5 | 5 |
| [`2020-chen-blendmask`](2020-chen-blendmask.yaml) | method | Chen et al. | 2020 | BlendMask | 6 | 6 |
| [`2020-cheng-bmask-r-cnn`](2020-cheng-bmask-r-cnn.yaml) | method | Cheng et al. | 2020 | BMask R-CNN | 7 | 7 |
| [`2020-kirillov-pointrend`](2020-kirillov-pointrend.yaml) | method | Kirillov et al. | 2020 | PointRend | 4 | 4 |
| [`2020-lee-centermask`](2020-lee-centermask.yaml) | method | Lee and Park | 2020 | CenterMask | 8 | 8 |
| [`2020-liu-cbnet`](2020-liu-cbnet.yaml) | method | Liu et al. | 2020 | CBNet | 4 | 4 |
| [`2020-peng-deep-snake`](2020-peng-deep-snake.yaml) | method | Peng et al. | 2020 | Deep Snake | 2 | 2 |
| [`2020-tian-condinst`](2020-tian-condinst.yaml) | method | Tian et al. | 2020 | CondInst | 5 | 5 |
| [`2020-wang-centermask`](2020-wang-centermask.yaml) | method | Wang et al. | 2020 | CenterMask | 5 | 5 |
| [`2020-wang-rdsnet`](2020-wang-rdsnet.yaml) | method | Wang et al. | 2020 | RDSNet | 4 | 4 |
| [`2020-wang-solo`](2020-wang-solo.yaml) | method | Wang et al. | 2020 | SOLO | 8 | 8 |
| [`2020-wang-solov2`](2020-wang-solov2.yaml) | method | Wang et al. | 2020 | SOLOv2 | 5 | 5 |
| [`2020-xie-polarmask`](2020-xie-polarmask.yaml) | method | Xie et al. | 2020 | PolarMask | 8 | 8 |
| [`2020-zhang-meinst`](2020-zhang-meinst.yaml) | method | Zhang et al. | 2020 | MEInst | 7 | 7 |
| [`2021-cai-cascade-r-cnn`](2021-cai-cascade-r-cnn.yaml) | method | Cai and Vasconcelos | 2021 | Cascade R-CNN | 4 | 4 |
| [`2021-dong-solq`](2021-dong-solq.yaml) | method | Dong et al. | 2021 | SOLQ | 3 | 3 |
| [`2021-du-orienmask`](2021-du-orienmask.yaml) | method | Du et al. | 2021 | OrienMask | 2 | 2 |
| [`2021-fang-queryinst`](2021-fang-queryinst.yaml) | method | Fang et al. | 2021 | QueryInst | 5 | 5 |
| [`2021-ghiasi-copy-paste`](2021-ghiasi-copy-paste.yaml) | method | Ghiasi et al. | 2021 | Copy-Paste | 4 | 4 |
| [`2021-guo-sotr`](2021-guo-sotr.yaml) | method | Guo et al. | 2021 | SOTR | 3 | 3 |
| [`2021-hu-a2-fpn`](2021-hu-a2-fpn.yaml) | method | Hu et al. | 2021 | A2-FPN | 6 | 6 |
| [`2021-hu-istr`](2021-hu-istr.yaml) | method | Hu et al. | 2021 | ISTR | 2 | 2 |
| [`2021-ke-bcnet`](2021-ke-bcnet.yaml) | method | Ke et al. | 2021 | BCNet | 5 | 5 |
| [`2021-kim-b2inst`](2021-kim-b2inst.yaml) | method | Kim et al. | 2021 | B2Inst | 6 | 6 |
| [`2021-liu-swin-transformer`](2021-liu-swin-transformer.yaml) | method | Liu et al. | 2021 | Swin Transformer | 5 | 5 |
| [`2021-liu-yolactedge`](2021-liu-yolactedge.yaml) | method | Liu et al. | 2021 | YolactEdge | 3 | 3 |
| [`2021-oksuz-maiou`](2021-oksuz-maiou.yaml) | method | Oksuz et al. | 2021 | maIoU | 6 | 6 |
| [`2021-oksuz-rs-loss`](2021-oksuz-rs-loss.yaml) | method | Oksuz et al. | 2021 | RS Loss | 8 | 8 |
| [`2021-qiao-detectors`](2021-qiao-detectors.yaml) | method | Qiao et al. | 2021 | DetectoRS | 5 | 5 |
| [`2021-riaz-fouriernet`](2021-riaz-fouriernet.yaml) | method | Riaz et al. | 2021 | FourierNet | 3 | 3 |
| [`2021-vu-scnet`](2021-vu-scnet.yaml) | method | Vu et al. | 2021 | SCNet | 4 | 4 |
| [`2021-zhang-k-net`](2021-zhang-k-net.yaml) | method | Zhang et al. | 2021 | K-Net | 6 | 6 |
| [`2021-zhang-refinemask`](2021-zhang-refinemask.yaml) | method | Zhang et al. | 2021 | RefineMask | 8 | 8 |
| [`2022-bolya-yolact-plus-plus`](2022-bolya-yolact-plus-plus.yaml) | method | Bolya et al. | 2022 | YOLACT++ | 4 | 4 |
| [`2022-cheng-mask2former`](2022-cheng-mask2former.yaml) | method | Cheng et al. | 2022 | Mask2Former | 5 | 5 |
| [`2022-cheng-sparseinst`](2022-cheng-sparseinst.yaml) | method | Cheng et al. | 2022 | SparseInst | 4 | 4 |
| [`2022-ke-mask-transfiner`](2022-ke-mask-transfiner.yaml) | method | Ke et al. | 2022 | Mask Transfiner | 5 | 5 |
| [`2022-li-mvitv2`](2022-li-mvitv2.yaml) | method | Li et al. | 2022 | MViTv2 | 4 | 4 |
| [`2022-li-vitdet`](2022-li-vitdet.yaml) | method | Li et al. | 2022 | ViTDet | 4 | 4 |
| [`2022-liu-convnext`](2022-liu-convnext.yaml) | method | Liu et al. | 2022 | ConvNeXt | 0 |  |
| [`2022-liu-swin-transformer-v2`](2022-liu-swin-transformer-v2.yaml) | method | Liu et al. | 2022 | Swin Transformer V2 | 6 | 6 |
| [`2022-lyu-rtmdet`](2022-lyu-rtmdet.yaml) | method | Lyu et al. | 2022 | RTMDet | 4 | 4 |
| [`2022-ou-uniinst`](2022-ou-uniinst.yaml) | method | Ou et al. | 2022 | UniInst | 3 | 3 |
| [`2022-rossi-sbr-cnn`](2022-rossi-sbr-cnn.yaml) | method | Rossi et al. | 2022 | SBR-CNN | 3 | 3 |
| [`2022-wang-instance-unique-querying`](2022-wang-instance-unique-querying.yaml) | method | Wang et al. | 2022 | Instance-Unique Querying | 5 | 5 |
| [`2022-xie-polarmask-plus-plus`](2022-xie-polarmask-plus-plus.yaml) | method | Xie et al. | 2022 | PolarMask++ | 7 | 7 |
| [`2022-ying-isda`](2022-ying-isda.yaml) | method | Ying et al. | 2022 | ISDA | 2 | 2 |
| [`2022-yu-soit`](2022-yu-soit.yaml) | method | Yu et al. | 2022 | SOIT | 4 | 4 |
| [`2022-zhang-e2ec`](2022-zhang-e2ec.yaml) | method | Zhang et al. | 2022 | E2EC | 2 | 2 |
| [`2022-zheng-ciou-cluster-nms`](2022-zheng-ciou-cluster-nms.yaml) | method | Zheng et al. | 2022 | CIoU loss and Cluster-NMS | 4 | 4 |
| [`2023-chen-vit-adapter`](2023-chen-vit-adapter.yaml) | method | Chen et al. | 2023 | ViT-Adapter | 8 | 8 |
| [`2023-fang-eva`](2023-fang-eva.yaml) | method | Fang et al. | 2023 | EVA | 2 | 2 |
| [`2023-fang-mimdet`](2023-fang-mimdet.yaml) | method | Fang et al. | 2023 | MIMDet | 2 | 2 |
| [`2023-he-fastinst`](2023-he-fastinst.yaml) | method | He et al. | 2023 | FastInst | 6 | 6 |
| [`2023-jain-oneformer`](2023-jain-oneformer.yaml) | method | Jain et al. | 2023 | OneFormer | 2 | 2 |
| [`2023-ke-bcnet`](2023-ke-bcnet.yaml) | method | Ke et al. | 2023 | BCNet | 5 | 5 |
| [`2023-li-dynamask`](2023-li-dynamask.yaml) | method | Li et al. | 2023 | DynaMask | 7 | 7 |
| [`2023-li-mask-dino`](2023-li-mask-dino.yaml) | method | Li et al. | 2023 | Mask DINO | 5 | 5 |
| [`2023-liang-mask-frozen-detr`](2023-liang-mask-frozen-detr.yaml) | method | Liang and Yuan | 2023 | Mask Frozen-DETR | 5 | 5 |
| [`2023-tian-condinst`](2023-tian-condinst.yaml) | method | Tian et al. | 2023 | CondInst | 5 | 5 |
| [`2023-wang-dformer`](2023-wang-dformer.yaml) | method | Wang et al. | 2023 | DFormer | 3 | 3 |
| [`2023-wang-internimage`](2023-wang-internimage.yaml) | method | Wang et al. | 2023 | InternImage | 4 | 4 |
| [`2023-wen-patchdct`](2023-wen-patchdct.yaml) | method | Wen et al. | 2023 | PatchDCT | 6 | 6 |
| [`2024-fang-eva-02`](2024-fang-eva-02.yaml) | method | Fang et al. | 2024 | EVA-02 | 5 | 5 |
| [`2024-gu-diffusioninst`](2024-gu-diffusioninst.yaml) | method | Gu et al. | 2024 | DiffusionInst | 8 | 8 |
| [`2024-nan-di-maskdino`](2024-nan-di-maskdino.yaml) | method | Nan et al. | 2024 | DI-MaskDINO | 4 | 4 |
| [`2025-yao-contourformer`](2025-yao-contourformer.yaml) | method | Yao et al. | 2025 | Contourformer | 4 | 4 |
| [`2026-jocher-yolo26`](2026-jocher-yolo26.yaml) | method | Jocher et al. | 2026 | YOLO26 | 4 | 4 |
| [`2026-liu-edgecrafter`](2026-liu-edgecrafter.yaml) | method | Liu et al. | 2026 | EdgeCrafter | 4 | 4 |

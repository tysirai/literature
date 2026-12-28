# Instance segmentation

Papers on instance segmentation in images, where a model gives the mask and the class of each object and keeps two objects of one class apart, and the results they report on COCO: 149 works (146 method papers, 2 comparative studies, 1 dataset paper) and 543 values (198 on test-dev, 345 on val2017). 113 works have values; the other 36 are on the task and report only on other datasets, other measures or without the name of the split, as their notes say. No value is checked by a person yet.

One dataset and one metric are recorded:

1. `COCO`: MS COCO with its 80 classes, on val2017 (5,000 images) or on test-dev.
2. `ap`: the average precision of the masks, averaged over the IoU thresholds from 0.50 to 0.95 and over the classes, in percent.

`protocol_stated` starts with three sentences:

1. The split: `COCO val2017.` or `COCO test-dev.` Papers also write val, minival or val-5k for the same 5,000 images; the word of the paper is in the free words. The validation set of 2014 with about 40,000 images is another set, and its values are not recorded.
2. The test scale: `Single scale.`, `Multi-scale test.` (also written as test-time augmentation or TTA) or `Test scale not stated.` `Single scale.` is also used when the paper gives one test image size for the model, in its text or in a column of the result table, and names no other. A size that is given only for the training does not count.
3. The extra detection or segmentation data: `Extra data: Objects365.`, `Extra data: <name>.` or `No extra data stated.` The pretraining of the backbone for classification is not extra data and stands in the free words. The same holds for more labels of the same COCO images, for example the COCO-Stuff labels of the semantic branch of HTC.

After these sentences come words of the paper on the backbone and its pretraining, the training schedule, the input size and the framework that the method is added to.

Two values are comparable only when the split, the test scale and the extra data agree. The backbone, its pretraining and the length of the training change the value a lot, so they must be compared too. For real-time methods the input size is a part of the setup. The mask AP is not the box AP: the same table often has both, and the box AP is in the topic `object-detection`.

Not recorded: AP50, AP75, AP by object size, boundary AP, speed and FLOPs; the box AP; LVIS, Cityscapes, ADE20K and every other dataset; panoptic quality and mean IoU; video instance segmentation; open-vocabulary, few-shot, semi-supervised, weakly supervised (box or point labels) and unsupervised settings; promptable segmentation. A value is recorded only when the paper names the split, in the table, its caption or the text. A figure that plots or repeats the value names its split, a figure that only shows sample images does not. A method that is applied without training to a released model has no value here; a comparative study has the values of the released models that its authors ran themselves. A method paper has the values of its final models only, at most four for each split. When there are more, these are the best models; when single-scale and multi-scale values are both printed for these models, they are the two best models with both.

The papers were found in two passes:

1. The first pass (2026-12-27) searched arXiv, Semantic Scholar, OpenAlex and Crossref: 1,412 titles after the removal of duplicates. Its files are the best known methods of the task, then the most cited candidates, then recent ones.
2. The second pass (2026-12-28) searched arXiv and OpenAlex for papers of 2024 to 2026 and for papers with an open copy outside arXiv. Of 118 titles that fit the topic, 88 were read. 69 of them have a file here, and the other 19 are not on the task.

For each paper the arXiv copy was read, or the open copy of the publisher when there is no arXiv copy. It can differ from the published version; the notes name the version. What is missing: 30 titles of the second pass that were not read (9 of them because the download was refused), and older papers without an arXiv copy. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched.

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
| [`2022-theodoridis-trapped-texture-bias`](2022-theodoridis-trapped-texture-bias.yaml) | comparative | Theodoridis et al. | 2022 |  | 63 | 63 |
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
| [`2024-avery-scaling-graph-convolutions`](2024-avery-scaling-graph-convolutions.yaml) | method | Avery et al. | 2024 | MobileViGv2 | 2 | 2 |
| [`2024-ding-progressive-fine-coarse`](2024-ding-progressive-fine-coarse.yaml) | method | Ding et al. | 2024 | PFCR | 0 |  |
| [`2024-fang-eva-02`](2024-fang-eva-02.yaml) | method | Fang et al. | 2024 | EVA-02 | 5 | 5 |
| [`2024-feng-hyper-yolo`](2024-feng-hyper-yolo.yaml) | method | Feng et al. | 2024 | Hyper-YOLO | 4 | 4 |
| [`2024-gao-experimental-study-exploring`](2024-gao-experimental-study-exploring.yaml) | method | Gao et al. | 2024 | D2-MAE | 0 |  |
| [`2024-gu-diffusioninst`](2024-gu-diffusioninst.yaml) | method | Gu et al. | 2024 | DiffusionInst | 8 | 8 |
| [`2024-haidar-maskuno`](2024-haidar-maskuno.yaml) | method | Haidar et al. | 2024 | MaskUno | 0 |  |
| [`2024-kim-densenets-reloaded`](2024-kim-densenets-reloaded.yaml) | method | Kim et al. | 2024 | RDNet | 0 |  |
| [`2024-li-simple-background-augmentation`](2024-li-simple-background-augmentation.yaml) | method | Li et al. | 2024 | Background Augmentation | 0 |  |
| [`2024-mo-dmt-jepa`](2024-mo-dmt-jepa.yaml) | method | Mo and Yun | 2024 | DMT-JEPA | 0 |  |
| [`2024-nan-di-maskdino`](2024-nan-di-maskdino.yaml) | method | Nan et al. | 2024 | DI-MaskDINO | 4 | 4 |
| [`2024-nikzad-csa-net`](2024-nikzad-csa-net.yaml) | method | Nikzad et al. | 2024 | CSA-Net | 1 | 1 |
| [`2024-setyawan-parformer`](2024-setyawan-parformer.yaml) | method | Setyawan et al. | 2024 | ParFormer | 2 | 2 |
| [`2024-wang-mp-polarmask`](2024-wang-mp-polarmask.yaml) | method | Wang et al. | 2024 | MP-PolarMask | 4 | 4 |
| [`2024-xia-vit-comer`](2024-xia-vit-comer.yaml) | method | Xia et al. | 2024 | ViT-CoMer | 4 | 4 |
| [`2024-xiang-effiperception`](2024-xiang-effiperception.yaml) | method | Xiang et al. | 2024 | EffiPerception | 1 | 1 |
| [`2024-yao-hiri-vit`](2024-yao-hiri-vit.yaml) | method | Yao et al. | 2024 | HIRI-ViT | 2 | 2 |
| [`2024-yin-5-100`](2024-yin-5-100.yaml) | method | Yin et al. | 2024 | Mona | 1 | 1 |
| [`2024-yun-shvit`](2024-yun-shvit.yaml) | method | Yun and Ro | 2024 | SHViT | 0 |  |
| [`2024-zhu-ckd`](2024-zhu-ckd.yaml) | method | Zhu et al. | 2024 | CKD | 3 | 3 |
| [`2024-zhu-vision-mamba`](2024-zhu-vision-mamba.yaml) | method | Zhu et al. | 2024 | Vim | 1 | 1 |
| [`2025-ahmad-visualcent`](2025-ahmad-visualcent.yaml) | method | Ahmad et al. | 2025 | VISUALCENT | 0 |  |
| [`2025-dey-hyb-kan-vit`](2025-dey-hyb-kan-vit.yaml) | method | Dey et al. | 2025 | Hyb-KAN ViT | 0 |  |
| [`2025-fang-scprotonet`](2025-fang-scprotonet.yaml) | method | Fang et al. | 2025 | SCProtoNet | 1 | 1 |
| [`2025-feng-method-based-dpa`](2025-feng-method-based-dpa.yaml) | method | Feng et al. | 2025 | DPA-SOLOV2 | 0 |  |
| [`2025-gedik-attentionvig`](2025-gedik-attentionvig.yaml) | method | Gedik et al. | 2025 | AttentionViG | 0 |  |
| [`2025-hatamizadeh-mambavision`](2025-hatamizadeh-mambavision.yaml) | method | Hatamizadeh and Kautz | 2025 | MambaVision | 0 |  |
| [`2025-huang-partial-convolution-meets`](2025-huang-partial-convolution-meets.yaml) | method | Huang et al. | 2025 | PATNet | 3 | 3 |
| [`2025-kwon-lightweight-structure-aware`](2025-kwon-lightweight-structure-aware.yaml) | method | Kwon et al. | 2025 | LiSA | 2 | 2 |
| [`2025-li-fractalmamba`](2025-li-fractalmamba.yaml) | method | Li et al. | 2025 | FractalMamba++ | 0 |  |
| [`2025-park-latency-integration-channel`](2025-park-latency-integration-channel.yaml) | method | Park et al. | 2025 | SELNeXt | 4 | 4 |
| [`2025-quetin-beyond-the-encoder`](2025-quetin-beyond-the-encoder.yaml) | method | Quetin et al. | 2025 | DeCon | 4 | 4 |
| [`2025-shaker-groupmamba`](2025-shaker-groupmamba.yaml) | method | Shaker et al. | 2025 | GroupMamba | 0 |  |
| [`2025-wang-cocavit`](2025-wang-cocavit.yaml) | method | Wang et al. | 2025 | CoCAViT | 0 |  |
| [`2025-wang-parameter-inverted-pyramid`](2025-wang-parameter-inverted-pyramid.yaml) | method | Wang et al. | 2025 | PIIP | 4 | 4 |
| [`2025-xu-s2aformer`](2025-xu-s2aformer.yaml) | method | Xu et al. | 2025 | S2AFormer | 4 | 4 |
| [`2025-yang-improved-small-target`](2025-yang-improved-small-target.yaml) | method | Yang et al. | 2025 | FFMask Dino | 0 |  |
| [`2025-yao-contourformer`](2025-yao-contourformer.yaml) | method | Yao et al. | 2025 | Contourformer | 4 | 4 |
| [`2025-yu-brain-inspired-stepwise`](2025-yu-brain-inspired-stepwise.yaml) | method | Yu et al. | 2025 | SPM | 3 | 3 |
| [`2025-yun-spectral-adaptive-modulation`](2025-yun-spectral-adaptive-modulation.yaml) | method | Yun et al. | 2025 | SPANetV2 | 4 | 4 |
| [`2025-zhang-lbmamba`](2025-zhang-lbmamba.yaml) | method | Zhang et al. | 2025 | LBMamba | 0 |  |
| [`2025-zhao-polyline-path-masked`](2025-zhao-polyline-path-masked.yaml) | method | Zhao et al. | 2025 | PPMA | 4 | 4 |
| [`2025-zheng-iformer`](2025-zheng-iformer.yaml) | method | Zheng | 2025 | iFormer | 0 |  |
| [`2026-brissman-predicting-signed-distance`](2026-brissman-predicting-signed-distance.yaml) | method | Brissman et al. | 2026 | SDF distance maps | 0 |  |
| [`2026-cavagnero-pmt`](2026-cavagnero-pmt.yaml) | method | Cavagnero et al. | 2026 | PMT | 4 | 4 |
| [`2026-chen-sage`](2026-chen-sage.yaml) | method | Chen et al. | 2026 | SAGE | 2 | 2 |
| [`2026-chiaroni-mindi`](2026-chiaroni-mindi.yaml) | method | Chiaroni and Ahmad | 2026 | MINDI | 0 |  |
| [`2026-du-post-training-quantization`](2026-du-post-training-quantization.yaml) | method | Du et al. | 2026 | Quantization Error Compensation | 0 |  |
| [`2026-feng-gtr`](2026-feng-gtr.yaml) | method | Feng et al. | 2026 | GTR | 4 | 4 |
| [`2026-galagain-token-space-mask`](2026-galagain-token-space-mask.yaml) | method | Galagain et al. | 2026 | TokenMask | 0 |  |
| [`2026-jocher-yolo26`](2026-jocher-yolo26.yaml) | method | Jocher et al. | 2026 | YOLO26 | 4 | 4 |
| [`2026-kang-paq-detr`](2026-kang-paq-detr.yaml) | method | Kang et al. | 2026 | PaQ-DETR | 2 | 2 |
| [`2026-khadka-mfil-mamba`](2026-khadka-mfil-mamba.yaml) | method | Khadka and Santosh | 2026 | MFil-Mamba | 3 | 3 |
| [`2026-kong-tailprop`](2026-kong-tailprop.yaml) | method | Kong and Li | 2026 | TailProp | 0 |  |
| [`2026-kurinov-tape-ml-v3-5`](2026-kurinov-tape-ml-v3-5.yaml) | method | Kurinov and Upatov | 2026 | TAPe+ML v3.5 | 0 |  |
| [`2026-lee-faster-mask-aware`](2026-lee-faster-mask-aware.yaml) | method | Lee | 2026 | Crop-window | 0 |  |
| [`2026-li-ifan`](2026-li-ifan.yaml) | method | Li et al. | 2026 | iFAN | 4 | 4 |
| [`2026-li-regla`](2026-li-regla.yaml) | method | Li et al. | 2026 | ReGLA | 0 |  |
| [`2026-lim-channel-wise-token`](2026-lim-channel-wise-token.yaml) | method | Lim and Yim | 2026 | CTOAC | 0 |  |
| [`2026-liu-edgecrafter`](2026-liu-edgecrafter.yaml) | method | Liu et al. | 2026 | EdgeCrafter | 4 | 4 |
| [`2026-liu-h2-detr`](2026-liu-h2-detr.yaml) | method | Liu et al. | 2026 | H2-DETR | 4 | 4 |
| [`2026-mahdi-ahmad`](2026-mahdi-ahmad.yaml) | method | Mahdi et al. | 2026 | AHMAD | 0 |  |
| [`2026-opi-mixfrag`](2026-opi-mixfrag.yaml) | method | Opi et al. | 2026 | MixFrag | 0 |  |
| [`2026-peng-visionhope`](2026-peng-visionhope.yaml) | method | Peng et al. | 2026 | VisionHOPE | 4 | 4 |
| [`2026-ramachandran-non-causal-trapezoidal`](2026-ramachandran-non-causal-trapezoidal.yaml) | method | Ramachandran et al. | 2026 | VNCT | 0 |  |
| [`2026-saakyan-d-fine-seg`](2026-saakyan-d-fine-seg.yaml) | method | Saakyan and Solntsev | 2026 | D-FINE-seg | 0 |  |
| [`2026-sun-prompt-driven-lightweight`](2026-sun-prompt-driven-lightweight.yaml) | method | Sun et al. | 2026 | SAM FTI-FDet | 0 |  |
| [`2026-wang-memory-as-the-backbone`](2026-wang-memory-as-the-backbone.yaml) | method | Wang et al. | 2026 | DuSAM | 2 | 2 |
| [`2026-yang-agpf`](2026-yang-agpf.yaml) | method | Yang and Agam | 2026 | AGPF | 4 | 4 |
| [`2026-zhao-turbo-inference-strategy`](2026-zhao-turbo-inference-strategy.yaml) | method | Zhao et al. | 2026 | Turbo-inference | 0 |  |
| [`2027-baty-mamba2d`](2027-baty-mamba2d.yaml) | method | Baty et al. | 2027 | Mamba2D | 0 |  |
| [`2027-cao-putting-registers-to-work`](2027-cao-putting-registers-to-work.yaml) | method | Cao et al. | 2027 | TAP | 2 | 2 |
| [`2027-lee-soft-mixture-of-recursions`](2027-lee-soft-mixture-of-recursions.yaml) | method | Lee and Park | 2027 | SR-ViT | 4 | 4 |
| [`2027-yu-lol`](2027-yu-lol.yaml) | method | Yu et al. | 2027 | LOL | 3 | 3 |

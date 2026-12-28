# Semantic segmentation

Papers on the semantic segmentation of images, where a model gives a class from a fixed list to each pixel, and the results they report: 172 works (167 method papers, 3 comparative studies, 2 dataset papers) and 637 values (285 on ADE20K, 352 on Cityscapes). 129 works have values; the other 43 are on the task and report only on other datasets, other measures or without the name of the split, as their notes say. No value is checked by a person yet.

Two datasets and one metric are recorded: `miou`, the mean over the classes of the intersection over union of the pixel labels, in percent.

1. `ADE20K`, 150 classes: the validation set (2,000 images) and the test set.
2. `Cityscapes`, 19 classes: the validation set (500 images) and the test set (1,525 images).

`protocol_stated` starts with three sentences:

1. The split: `Validation set.` or `Test set.`
2. The test scale: `Single scale.`, `Multi-scale test.` (the image is read at several scales, with or without a flip) or `Test scale not stated.`
3. The pretraining of the backbone: `Pretrained on ImageNet-1K.`, `Pretrained on ImageNet-22K.`, `Pretrained on <name>.`, `No pretraining.` or `Pretraining not stated.` The last sentence is also used when the paper says that the backbone is pretrained and does not name the data; the words after it say so. The name of the data is the one that the paper prints: a paper that writes only ImageNet is recorded as `Pretrained on ImageNet.`

After these sentences come words of the paper on the backbone, the segmentation head, the crop size, the training iterations and extra segmentation data.

Two values are comparable only when the dataset, the split, the test scale and the pretraining agree. A Cityscapes value with extra segmentation data (the coarse annotations, Mapillary Vistas) or with training on the validation set is not comparable with a value of a model that is trained on the fine training set only. A value at half resolution is not comparable with one at full resolution.

Not recorded: pixel accuracy, frequency-weighted IoU, IoU per class, category IoU, boundary IoU and speed; the final score of the ADE20K challenge (a mean of two measures); Pascal VOC, Pascal Context, COCO-Stuff, Mapillary, CamVid and every other dataset; panoptic and instance segmentation; open-vocabulary and zero-shot segmentation; domain adaptation; semi-supervised, weakly supervised and few-shot settings; linear probing of a frozen backbone. A value is recorded only when the paper names the split, in the table, its caption or the text. A paragraph that describes only training and validation images of the dataset, without a test set, counts as naming the validation set; a paragraph that lists all three parts does not. A figure that plots or repeats the value names its split, a figure that only shows sample images does not. A method paper has the values of its final models only, at most four for each dataset and split. When there are more, these are the best models; when single-scale and multi-scale values are both printed for these models, they are the two best models with both. A mean and a best value of several runs are both recorded, and the notes of the values say which is which.

The papers were found in two passes:

1. The first pass (2026-12-27) searched arXiv, Semantic Scholar, OpenAlex and Crossref: 3,335 titles after the removal of duplicates. Its files are the best known methods of the task, then the most cited candidates, then recent ones.
2. The second pass (2026-12-28) searched arXiv and OpenAlex for papers of 2024 to 2026 and for papers with an open copy outside arXiv. Of 201 titles that fit the topic, 88 were read: first the ones with a named venue, then the ones that name the two datasets most often. 81 of them have a file here, and the other 7 are not on the task.

For each paper the arXiv copy was read, or the open copy of the publisher when there is no arXiv copy. It can differ from the published version; the notes name the version. What is missing: 81 titles of the second pass that were not read, papers whose publisher refuses automated downloads (26 titles), and older papers without an arXiv copy. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched.

| File | Type | Authors | Year | Method | Values | ADE20K | Cityscapes |
|---|---|---|---|---|---|---|---|
| [`2016-cordts-cityscapes`](2016-cordts-cityscapes.yaml) | dataset | Cordts et al. | 2016 |  | 4 |  | 4 |
| [`2016-paszke-enet`](2016-paszke-enet.yaml) | method | Paszke et al. | 2016 | ENet | 1 |  | 1 |
| [`2017-chen-deeplabv3`](2017-chen-deeplabv3.yaml) | method | Chen et al. | 2017 | DeepLabv3 | 3 |  | 3 |
| [`2017-peng-gcn`](2017-peng-gcn.yaml) | method | Peng et al. | 2017 | GCN | 4 |  | 4 |
| [`2017-shelhamer-fcn`](2017-shelhamer-fcn.yaml) | method | Shelhamer et al. | 2017 | FCN | 0 |  |  |
| [`2017-zhao-pspnet`](2017-zhao-pspnet.yaml) | method | Zhao et al. | 2017 | PSPNet | 6 | 4 | 2 |
| [`2018-chen-deeplab`](2018-chen-deeplab.yaml) | method | Chen et al. | 2018 | DeepLab | 2 |  | 2 |
| [`2018-chen-deeplabv3-plus`](2018-chen-deeplabv3-plus.yaml) | method | Chen et al. | 2018 | DeepLabv3+ | 2 |  | 2 |
| [`2018-wang-duc-hdc`](2018-wang-duc-hdc.yaml) | method | Wang et al. | 2018 | ResNet-DUC-HDC | 7 |  | 7 |
| [`2018-xiao-upernet`](2018-xiao-upernet.yaml) | method | Xiao et al. | 2018 | UPerNet | 0 |  |  |
| [`2018-yu-bisenet`](2018-yu-bisenet.yaml) | method | Yu et al. | 2018 | BiSeNet | 8 |  | 8 |
| [`2018-yu-dfn`](2018-yu-dfn.yaml) | method | Yu et al. | 2018 | DFN | 2 |  | 2 |
| [`2018-zhang-encnet`](2018-zhang-encnet.yaml) | method | Zhang et al. | 2018 | EncNet | 2 | 2 |  |
| [`2018-zhao-icnet`](2018-zhao-icnet.yaml) | method | Zhao et al. | 2018 | ICNet | 3 |  | 3 |
| [`2019-fu-danet`](2019-fu-danet.yaml) | method | Fu et al. | 2019 | DANet | 3 |  | 3 |
| [`2019-howard-mobilenetv3`](2019-howard-mobilenetv3.yaml) | method | Howard et al. | 2019 | MobileNetV3 | 6 |  | 6 |
| [`2019-huang-ccnet`](2019-huang-ccnet.yaml) | method | Huang et al. | 2019 | CCNet | 3 | 1 | 2 |
| [`2019-li-dfanet`](2019-li-dfanet.yaml) | method | Li et al. | 2019 | DFANet | 5 |  | 5 |
| [`2019-li-emanet`](2019-li-emanet.yaml) | method | Li et al. | 2019 | EMANet | 0 |  |  |
| [`2019-liu-auto-deeplab`](2019-liu-auto-deeplab.yaml) | method | Liu et al. | 2019 | Auto-DeepLab | 10 | 3 | 7 |
| [`2019-orsic-swiftnet`](2019-orsic-swiftnet.yaml) | method | Oršić et al. | 2019 | SwiftNet | 7 |  | 7 |
| [`2019-poudel-fast-scnn`](2019-poudel-fast-scnn.yaml) | method | Poudel et al. | 2019 | Fast-SCNN | 7 |  | 7 |
| [`2019-sun-hrnetv2`](2019-sun-hrnetv2.yaml) | method | Sun et al. | 2019 | HRNetV2 | 4 |  | 4 |
| [`2019-takikawa-gscnn`](2019-takikawa-gscnn.yaml) | method | Takikawa et al. | 2019 | GSCNN | 2 |  | 2 |
| [`2019-zhou-ade20k`](2019-zhou-ade20k.yaml) | dataset | Zhou et al. | 2019 |  | 14 | 14 |  |
| [`2019-zhu-asymmetric-non-local`](2019-zhu-asymmetric-non-local.yaml) | method | Zhu et al. | 2019 | Asymmetric Non-local Neural Network | 2 | 1 | 1 |
| [`2020-hou-spnet`](2020-hou-spnet.yaml) | method | Hou et al. | 2020 | SPNet | 3 | 2 | 1 |
| [`2020-kirillov-pointrend`](2020-kirillov-pointrend.yaml) | method | Kirillov et al. | 2020 | PointRend | 3 |  | 3 |
| [`2020-li-sfnet`](2020-li-sfnet.yaml) | method | Li et al. | 2020 | SFNet | 6 | 2 | 4 |
| [`2020-tao-hierarchical-multi-scale-attention`](2020-tao-hierarchical-multi-scale-attention.yaml) | method | Tao et al. | 2020 | Hierarchical multi-scale attention | 1 |  | 1 |
| [`2020-yin-dnl`](2020-yin-dnl.yaml) | method | Yin et al. | 2020 | DNL | 4 | 2 | 2 |
| [`2020-yuan-ocr`](2020-yuan-ocr.yaml) | method | Yuan et al. | 2020 | OCR | 6 | 2 | 4 |
| [`2021-cheng-maskformer`](2021-cheng-maskformer.yaml) | method | Cheng et al. | 2021 | MaskFormer | 7 | 5 | 2 |
| [`2021-chu-twins`](2021-chu-twins.yaml) | method | Chu et al. | 2021 | Twins | 4 | 4 |  |
| [`2021-fan-stdc-seg`](2021-fan-stdc-seg.yaml) | method | Fan et al. | 2021 | STDC-Seg | 8 |  | 8 |
| [`2021-hong-ddrnet`](2021-hong-ddrnet.yaml) | method | Hong et al. | 2021 | DDRNet | 8 |  | 8 |
| [`2021-liu-swin-transformer`](2021-liu-swin-transformer.yaml) | method | Liu et al. | 2021 | Swin Transformer | 4 | 4 |  |
| [`2021-ranftl-dpt`](2021-ranftl-dpt.yaml) | method | Ranftl et al. | 2021 | DPT | 2 | 2 |  |
| [`2021-strudel-segmenter`](2021-strudel-segmenter.yaml) | method | Strudel et al. | 2021 | Segmenter | 8 | 4 | 4 |
| [`2021-wang-contrastiveseg`](2021-wang-contrastiveseg.yaml) | method | Wang et al. | 2021 | ContrastiveSeg | 8 |  | 8 |
| [`2021-wang-hrnet`](2021-wang-hrnet.yaml) | method | Wang et al. | 2021 | HRNet | 6 |  | 6 |
| [`2021-wang-pvt`](2021-wang-pvt.yaml) | method | Wang et al. | 2021 | PVT | 4 | 4 |  |
| [`2021-wu-cgnet`](2021-wu-cgnet.yaml) | method | Wu et al. | 2021 | CGNet | 2 |  | 2 |
| [`2021-xie-segformer`](2021-xie-segformer.yaml) | method | Xie et al. | 2021 | SegFormer | 6 |  | 6 |
| [`2021-yang-focal-transformer`](2021-yang-focal-transformer.yaml) | method | Yang et al. | 2021 | Focal Transformer | 4 | 4 |  |
| [`2021-yu-bisenetv2`](2021-yu-bisenetv2.yaml) | method | Yu et al. | 2021 | BiSeNetV2 | 4 |  | 4 |
| [`2021-yuan-hrformer`](2021-yuan-hrformer.yaml) | method | Yuan et al. | 2021 | HRFormer | 3 | 1 | 2 |
| [`2021-yuan-ocnet`](2021-yuan-ocnet.yaml) | method | Yuan et al. | 2021 | OCNet | 8 | 4 | 4 |
| [`2021-zhang-k-net`](2021-zhang-k-net.yaml) | method | Zhang et al. | 2021 | K-Net | 4 | 4 |  |
| [`2021-zheng-setr`](2021-zheng-setr.yaml) | method | Zheng et al. | 2021 | SETR | 10 | 4 | 6 |
| [`2022-bao-beit`](2022-bao-beit.yaml) | method | Bao et al. | 2022 | BEiT | 0 |  |  |
| [`2022-cheng-mask2former`](2022-cheng-mask2former.yaml) | method | Cheng et al. | 2022 | Mask2Former | 9 | 5 | 4 |
| [`2022-ding-replknet`](2022-ding-replknet.yaml) | method | Ding et al. | 2022 | RepLKNet | 4 | 4 |  |
| [`2022-dong-cswin-transformer`](2022-dong-cswin-transformer.yaml) | method | Dong et al. | 2022 | CSWin Transformer | 0 |  |  |
| [`2022-guo-segnext`](2022-guo-segnext.yaml) | method | Guo et al. | 2022 | SegNeXt | 9 | 4 | 5 |
| [`2022-he-mae`](2022-he-mae.yaml) | method | He et al. | 2022 | MAE | 0 |  |  |
| [`2022-liu-convnext`](2022-liu-convnext.yaml) | method | Liu et al. | 2022 | ConvNeXt | 4 | 4 |  |
| [`2022-liu-swin-transformer-v2`](2022-liu-swin-transformer-v2.yaml) | method | Liu et al. | 2022 | Swin Transformer V2 | 4 | 4 |  |
| [`2022-wang-beit-3`](2022-wang-beit-3.yaml) | method | Wang et al. | 2022 | BEiT-3 | 2 | 2 |  |
| [`2022-yang-focalnet`](2022-yang-focalnet.yaml) | method | Yang et al. | 2022 | FocalNet | 2 | 2 |  |
| [`2022-zhang-segvit`](2022-zhang-segvit.yaml) | method | Zhang et al. | 2022 | SegViT | 4 | 4 |  |
| [`2022-zhang-topformer`](2022-zhang-topformer.yaml) | method | Zhang et al. | 2022 | TopFormer | 6 | 4 | 2 |
| [`2022-zhou-protoseg`](2022-zhou-protoseg.yaml) | method | Zhou et al. | 2022 | ProtoSeg | 9 | 4 | 5 |
| [`2023-cai-efficientvit`](2023-cai-efficientvit.yaml) | method | Cai et al. | 2023 | EfficientViT | 0 |  |  |
| [`2023-chen-vit-adapter`](2023-chen-vit-adapter.yaml) | method | Chen et al. | 2023 | ViT-Adapter | 4 | 4 |  |
| [`2023-fang-eva`](2023-fang-eva.yaml) | method | Fang et al. | 2023 | EVA | 2 | 2 |  |
| [`2023-guo-van`](2023-guo-van.yaml) | method | Guo et al. | 2023 | VAN | 4 | 4 |  |
| [`2023-jain-oneformer`](2023-jain-oneformer.yaml) | method | Jain et al. | 2023 | OneFormer | 8 | 4 | 4 |
| [`2023-jain-semask`](2023-jain-semask.yaml) | method | Jain et al. | 2023 | SeMask | 8 | 4 | 4 |
| [`2023-li-mask-dino`](2023-li-mask-dino.yaml) | method | Li et al. | 2023 | Mask DINO | 7 | 5 | 2 |
| [`2023-li-uniformer`](2023-li-uniformer.yaml) | method | Li et al. | 2023 | UniFormer | 0 |  |  |
| [`2023-lu-scaling-up-quantization`](2023-lu-scaling-up-quantization.yaml) | method | Lu et al. | 2023 | QA-BWNAS | 1 |  | 1 |
| [`2023-wang-internimage`](2023-wang-internimage.yaml) | method | Wang et al. | 2023 | InternImage | 6 | 4 | 2 |
| [`2023-woo-convnext-v2`](2023-woo-convnext-v2.yaml) | method | Woo et al. | 2023 | ConvNeXt V2 | 0 |  |  |
| [`2023-xu-pidnet`](2023-xu-pidnet.yaml) | method | Xu et al. | 2023 | PIDNet | 8 |  | 8 |
| [`2024-arulananth-urban-environments-leveraging`](2024-arulananth-urban-environments-leveraging.yaml) | method | Arulananth et al. | 2024 | U-Net | 0 |  |  |
| [`2024-bi-method-road-scene`](2024-bi-method-road-scene.yaml) | method | Bi et al. | 2024 | improved DeeplabV3+ | 1 |  | 1 |
| [`2024-chen-pelk`](2024-chen-pelk.yaml) | method | Chen et al. | 2024 | PeLK | 0 |  |  |
| [`2024-das-mta-clip`](2024-das-mta-clip.yaml) | method | Das et al. | 2024 | MTA-CLIP | 8 | 4 | 4 |
| [`2024-fan-scalekd`](2024-fan-scalekd.yaml) | method | Fan et al. | 2024 | ScaleKD | 0 |  |  |
| [`2024-feng-multi-path-based`](2024-feng-multi-path-based.yaml) | method | Feng et al. | 2024 | MCAG | 0 |  |  |
| [`2024-gormez-class-based-thresholding`](2024-gormez-class-based-thresholding.yaml) | method | Görmez and Koyuncu | 2024 | CBT | 0 |  |  |
| [`2024-kang-metaseg`](2024-kang-metaseg.yaml) | method | Kang et al. | 2024 | MetaSeg | 0 |  |  |
| [`2024-kim-densenets-reloaded`](2024-kim-densenets-reloaded.yaml) | method | Kim et al. | 2024 | RDNet | 0 |  |  |
| [`2024-liang-relative-difficulty-distillati`](2024-liang-relative-difficulty-distillati.yaml) | method | Liang et al. | 2024 | RDD | 1 | 1 |  |
| [`2024-liu-asymmetric-convolution-guided`](2024-liu-asymmetric-convolution-guided.yaml) | method | Liu et al. | 2024 | Asymmetric-convolution-guided multipath fusion network | 1 |  | 1 |
| [`2024-liu-sparse-refinement-high`](2024-liu-sparse-refinement-high.yaml) | method | Liu et al. | 2024 | SparseRefine | 0 |  |  |
| [`2024-mutze-influence-shape-texture`](2024-mutze-influence-shape-texture.yaml) | comparative | Mütze et al. | 2024 |  | 2 |  | 2 |
| [`2024-ni-context-guided-spatial`](2024-ni-context-guided-spatial.yaml) | method | Ni et al. | 2024 | CGRSeg | 0 |  |  |
| [`2024-qiu-make-strong-teacher`](2024-qiu-make-strong-teacher.yaml) | method | Qiu et al. | 2024 | LAD | 6 |  | 6 |
| [`2024-salgado-global-average-feature`](2024-salgado-global-average-feature.yaml) | method | Salgado et al. | 2024 | CWFA | 8 | 4 | 4 |
| [`2024-shi-transnext`](2024-shi-transnext.yaml) | method | Shi | 2024 | TransNeXt | 0 |  |  |
| [`2024-sung-contextrast`](2024-sung-contextrast.yaml) | method | Sung et al. | 2024 | Contextrast | 9 | 3 | 6 |
| [`2024-wang-deep-contextual-refinements`](2024-wang-deep-contextual-refinements.yaml) | method | Wang et al. | 2024 | SRM + CRM | 8 | 2 | 6 |
| [`2024-wen-depict`](2024-wen-depict.yaml) | method | Wen and Li | 2024 | DEPICT | 6 | 4 | 2 |
| [`2024-xu-haformer`](2024-xu-haformer.yaml) | method | Xu et al. | 2024 | HAFormer | 1 |  | 1 |
| [`2024-xu-macformer`](2024-xu-macformer.yaml) | method | Xu et al. | 2024 | MacFormer | 0 |  |  |
| [`2024-yan-multi-scale-representations`](2024-yan-multi-scale-representations.yaml) | method | Yan et al. | 2024 | VWFormer | 0 |  |  |
| [`2024-yu-embedding-free-transformer`](2024-yu-embedding-free-transformer.yaml) | method | Yu et al. | 2024 | EDAFormer | 6 | 4 | 2 |
| [`2024-zhang-vision-transformers`](2024-zhang-vision-transformers.yaml) | method | Zhang et al. | 2024 | SETR | 10 | 4 | 6 |
| [`2024-zhou-attention-based-multi`](2024-zhou-attention-based-multi.yaml) | method | Zhou et al. | 2024 | AMKBANet | 0 |  |  |
| [`2024-zhu-vim`](2024-zhu-vim.yaml) | method | Zhu et al. | 2024 | Vim | 2 | 2 |  |
| [`2025-abid-contextformer`](2025-abid-contextformer.yaml) | method | Abid et al. | 2025 | ContextFormer | 6 | 4 | 2 |
| [`2025-abid-lemore`](2025-abid-lemore.yaml) | method | Abid et al. | 2025 | LeMoRe | 3 | 2 | 1 |
| [`2025-ali-cosnet`](2025-ali-cosnet.yaml) | method | Ali et al. | 2025 | COSNet | 2 | 2 |  |
| [`2025-chen-sfm`](2025-chen-sfm.yaml) | method | Chen et al. | 2025 | SFM | 6 | 2 | 4 |
| [`2025-fu-segman`](2025-fu-segman.yaml) | method | Fu et al. | 2025 | SegMAN | 0 |  |  |
| [`2025-hatamizadeh-mambavision`](2025-hatamizadeh-mambavision.yaml) | method | Hatamizadeh and Kautz | 2025 | MambaVision | 0 |  |  |
| [`2025-hosseini-fpga-autonomous-vehicles`](2025-hosseini-fpga-autonomous-vehicles.yaml) | method | Hosseini and Mirzakuchaki | 2025 | Quantized LMIINet | 1 |  | 1 |
| [`2025-huang-bevanet`](2025-huang-bevanet.yaml) | method | Huang et al. | 2025 | BEVANet | 1 |  | 1 |
| [`2025-jajal-token-turing-machines`](2025-jajal-token-turing-machines.yaml) | method | Jajal et al. | 2025 | ViTTM | 0 |  |  |
| [`2025-karine-i2ckd`](2025-karine-i2ckd.yaml) | method | Karine et al. | 2025 | I2CKD | 6 |  | 6 |
| [`2025-kerssies-eomt`](2025-kerssies-eomt.yaml) | method | Kerssies et al. | 2025 | EoMT | 2 | 1 | 1 |
| [`2025-lei-benet`](2025-lei-benet.yaml) | method | Lei et al. | 2025 | BENet | 2 |  | 2 |
| [`2025-lei-spike2former`](2025-lei-spike2former.yaml) | method | Lei et al. | 2025 | Spike2Former | 2 | 1 | 1 |
| [`2025-li-based-improved-deeplabv3`](2025-li-based-improved-deeplabv3.yaml) | method | Li et al. | 2025 | Improved DeepLabv3+ | 1 | 1 |  |
| [`2025-li-segret`](2025-li-segret.yaml) | method | Li et al. | 2025 | SegRet | 4 | 4 |  |
| [`2025-liu-large-kernel-convolutional`](2025-liu-large-kernel-convolutional.yaml) | method | Liu et al. | 2025 | LKNTNet | 1 |  | 1 |
| [`2025-patel-ad-sam`](2025-patel-ad-sam.yaml) | method | Patel et al. | 2025 | AD-SAM | 1 |  | 1 |
| [`2025-quetin-beyond-the-encoder`](2025-quetin-beyond-the-encoder.yaml) | method | Quetin et al. | 2025 | DeCon | 8 | 4 | 4 |
| [`2025-sahragard-advancing-enhanced-unet`](2025-sahragard-advancing-enhanced-unet.yaml) | method | Sahragard et al. | 2025 | UNet-IR-AASPP-LKA | 0 |  |  |
| [`2025-sahragard-deep-based-approach`](2025-sahragard-deep-based-approach.yaml) | method | Sahragard et al. | 2025 | Unet_R+ECA_ASPP+PSA | 0 |  |  |
| [`2025-shaker-groupmamba`](2025-shaker-groupmamba.yaml) | method | Shaker et al. | 2025 | GroupMamba | 0 |  |  |
| [`2025-song-road-scene-based`](2025-song-road-scene-based.yaml) | method | Song et al. | 2025 | MPNet | 1 |  | 1 |
| [`2025-tang-classifier-enhancement-extende`](2025-tang-classifier-enhancement-extende.yaml) | method | Tang et al. | 2025 | ECAC | 4 | 4 |  |
| [`2025-tian-framework-attention-driven`](2025-tian-framework-attention-driven.yaml) | method | Tian et al. | 2025 | DriveSegNet | 4 |  | 4 |
| [`2025-wang-cgmiseg`](2025-wang-cgmiseg.yaml) | method | Wang et al. | 2025 | CGMISeg | 3 | 3 |  |
| [`2025-wang-uniconvnet`](2025-wang-uniconvnet.yaml) | method | Wang and Xi | 2025 | UniConvNet | 4 | 4 |  |
| [`2025-wei-mcdcnet`](2025-wei-mcdcnet.yaml) | method | Wei et al. | 2025 | MCDCNet | 2 | 1 | 1 |
| [`2025-xu-s2aformer`](2025-xu-s2aformer.yaml) | method | Xu et al. | 2025 | S2AFormer | 4 | 4 |  |
| [`2025-yang-gcnet`](2025-yang-gcnet.yaml) | method | Yang et al. | 2025 | GCNet | 3 |  | 3 |
| [`2025-ye-dual-attention-dual`](2025-ye-dual-attention-dual.yaml) | method | Ye and Xue | 2025 | DADNet | 2 |  | 2 |
| [`2025-yu-brain-inspired-stepwise`](2025-yu-brain-inspired-stepwise.yaml) | method | Yu et al. | 2025 | SPM | 3 | 3 |  |
| [`2025-yu-hierarchical-region-level`](2025-yu-hierarchical-region-level.yaml) | method | Yu et al. | 2025 | HRDKD | 6 | 2 | 4 |
| [`2025-zhang-2dmamba`](2025-zhang-2dmamba.yaml) | method | Zhang et al. | 2025 | 2DVMamba | 0 |  |  |
| [`2025-zhang-offseg`](2025-zhang-offseg.yaml) | method | Zhang et al. | 2025 | OffSeg | 0 |  |  |
| [`2025-zheng-iformer`](2025-zheng-iformer.yaml) | method | Zheng | 2025 | iFormer | 0 |  |  |
| [`2026-abid-when-simplicity-wins`](2026-abid-when-simplicity-wins.yaml) | method | Abid et al. | 2026 | SiConMo | 6 | 4 | 2 |
| [`2026-ali-surprising-effectiveness-canon`](2026-ali-surprising-effectiveness-canon.yaml) | comparative | Ali et al. | 2026 |  | 14 | 7 | 7 |
| [`2026-bartels-region-interest-warping`](2026-bartels-region-interest-warping.yaml) | method | Bartels et al. | 2026 | HWarp+ | 4 |  | 4 |
| [`2026-bartels-staticsegformer`](2026-bartels-staticsegformer.yaml) | method | Bartels et al. | 2026 | StaticSegFormer | 8 | 4 | 4 |
| [`2026-basu-optimizing-against-infeasible`](2026-basu-optimizing-against-infeasible.yaml) | method | Basu et al. | 2026 | InSeIn | 12 | 4 | 8 |
| [`2026-bercy-decoder-agnostic-token`](2026-bercy-decoder-agnostic-token.yaml) | method | Bercy et al. | 2026 | G2TM | 8 | 4 | 4 |
| [`2026-chan-breaking-the-resource-wall`](2026-chan-breaking-the-resource-wall.yaml) | method | Chan et al. | 2026 | DGM-Net | 7 | 1 | 6 |
| [`2026-chan-reload-mamba`](2026-chan-reload-mamba.yaml) | method | Chan et al. | 2026 | Reload-Mamba | 3 | 2 | 1 |
| [`2026-cheng-cross-layer-attentive`](2026-cheng-cross-layer-attentive.yaml) | method | Cheng et al. | 2026 | GAIN | 5 | 1 | 4 |
| [`2026-du-ecmnet`](2026-du-ecmnet.yaml) | method | Du et al. | 2026 | ECMNet | 1 |  | 1 |
| [`2026-fuller-thicker-and-quicker`](2026-fuller-thicker-and-quicker.yaml) | method | Fuller et al. | 2026 | Jumbo | 0 |  |  |
| [`2026-gupta-hierarchical-patch-splitting`](2026-gupta-hierarchical-patch-splitting.yaml) | method | Gupta et al. | 2026 | SPLIT | 0 |  |  |
| [`2026-hagerman-arta`](2026-hagerman-arta.yaml) | method | Hagerman et al. | 2026 | ARTA | 8 | 4 | 4 |
| [`2026-hajimiri-locality-attending-transformer`](2026-hajimiri-locality-attending-transformer.yaml) | method | Hajimiri et al. | 2026 | LocAtViT | 0 |  |  |
| [`2026-kang-cross-stage-attention`](2026-kang-cross-stage-attention.yaml) | method | Kang | 2026 | CSAP | 2 | 1 | 1 |
| [`2026-khan-bisegunet`](2026-khan-bisegunet.yaml) | method | Khan et al. | 2026 | BiSegUNet | 0 |  |  |
| [`2026-li-ifan`](2026-li-ifan.yaml) | method | Li et al. | 2026 | iFAN | 4 | 2 | 2 |
| [`2026-li-scfi-eseg`](2026-li-scfi-eseg.yaml) | method | Li et al. | 2026 | SCFI-ESeg | 2 | 2 |  |
| [`2026-nguyen-when-token-compression-breaks`](2026-nguyen-when-token-compression-breaks.yaml) | comparative | Nguyen and Cheung | 2026 |  | 30 | 15 | 15 |
| [`2026-rave-mpm`](2026-rave-mpm.yaml) | method | Ravé et al. | 2026 | MPM | 0 |  |  |
| [`2026-roberts-region-aware-squeeze`](2026-roberts-region-aware-squeeze.yaml) | method | Roberts et al. | 2026 | Region-aware Squeeze-and-Excitation | 4 | 4 |  |
| [`2026-shahabodini-vit-p`](2026-shahabodini-vit-p.yaml) | method | Shahabodini et al. | 2026 | ViT-P | 8 | 4 | 4 |
| [`2026-song-wbmm`](2026-song-wbmm.yaml) | method | Song et al. | 2026 | WBMM | 4 | 4 |  |
| [`2026-wang-activation-free-backbones`](2026-wang-activation-free-backbones.yaml) | method | Wang et al. | 2026 | PolyNeXt | 0 |  |  |
| [`2026-wang-memory-as-the-backbone`](2026-wang-memory-as-the-backbone.yaml) | method | Wang et al. | 2026 | DuSAM | 4 | 4 |  |
| [`2026-xu-scaseg`](2026-xu-scaseg.yaml) | method | Xu et al. | 2026 | SCASeg | 0 |  |  |
| [`2026-yang-cirkdv2`](2026-yang-cirkdv2.yaml) | method | Yang et al. | 2026 | CIRKDV2 | 8 | 4 | 4 |
| [`2026-yang-fgd2hf`](2026-yang-fgd2hf.yaml) | method | Yang et al. | 2026 | FGD2HF | 0 |  |  |
| [`2026-yu-discrepancy-guided-boundary`](2026-yu-discrepancy-guided-boundary.yaml) | method | Yu et al. | 2026 | Discrepancy-guided boundary detail enhancement network | 0 |  |  |
| [`2026-yu-hyctas`](2026-yu-hyctas.yaml) | method | Yu et al. | 2026 | HyCTAS | 7 | 1 | 6 |
| [`2027-cao-putting-registers-to-work`](2027-cao-putting-registers-to-work.yaml) | method | Cao et al. | 2027 | TAP | 2 | 2 |  |
| [`2027-lee-soft-mixture-of-recursions`](2027-lee-soft-mixture-of-recursions.yaml) | method | Lee and Park | 2027 | SR-ViT | 4 | 4 |  |
| [`2027-safdar-case-axis-decoupled`](2027-safdar-case-axis-decoupled.yaml) | method | Safdar and Saadeldin | 2027 | ADViT | 0 |  |  |
| [`2027-song-ragc`](2027-song-ragc.yaml) | method | Song et al. | 2027 | RAGC | 0 |  |  |
| [`2027-yu-lol`](2027-yu-lol.yaml) | method | Yu et al. | 2027 | LOL | 0 |  |  |

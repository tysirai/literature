# Scene text detection

Papers that give the location of every text instance in a natural scene image, as boxes, quadrilaterals or polygons, and the results they report on ICDAR 2015, Total-Text and CTW1500: 122 works (119 method papers, 3 dataset papers) and 473 values (145 on CTW1500, 164 on IC15, 164 on Total-Text). 113 works have values. The other 9 are on the task and have none, because they report only on other datasets, other measures or other settings, or because their tables contradict each other, as their notes say. No value is checked by a person yet.

Three datasets and one metric are recorded:

1. `IC15`: ICDAR 2015 Incidental Scene Text, words as quadrilaterals, 500 test images.
2. `Total-Text`: Total-Text, straight and curved words as polygons, 300 test images.
3. `CTW1500`: SCUT-CTW1500, straight and curved text lines as polygons, 500 test images.
4. `f1`: the F-measure of the detection, in percent. It is the harmonic mean of the precision and the recall. Papers also call it F-score, H-mean or Hmean.

`protocol_stated` starts with three sentences:

1. The matching rule: `IoU 0.5.` (a detection counts when its intersection over union with a labelled text reaches 0.5), `DetEval.` (the rule of Wolf and Jolion with thresholds on the area recall and the area precision) or `Matching not stated.` For ICDAR 2015, `IoU 0.5.` is also used when the paper names the official evaluation.
2. The data beyond the training set of the tested dataset: `Extra data: <names>.`, `No extra data.` when the paper says so, or `Extra data not stated.` The pretraining of the backbone on ImageNet is not extra data and stands in the free words.
3. The test scale: `Single scale.`, `Multi-scale test.` or `Test scale not stated.` `Single scale.` is also used when the paper gives exactly one test size.

After these sentences come words of the paper on the backbone, deformable convolutions and the size of the test image.

Two values are comparable only when the dataset, the matching rule, the extra data and the test scale agree. On Total-Text the two matching rules give different values for the same detections. The backbone and the size of the test image change the values too, so they must be compared as well. A setting that is not stated can be another one, so it does not show that two values are comparable.

Not recorded: the precision and the recall; the speed; the F-measure at other IoU thresholds and TIoU; the end-to-end and the word spotting F-measure of text spotting papers; MSRA-TD500, ICDAR 2013, ICDAR 2017 MLT, ICDAR 2019 ArT, COCO-Text and every other dataset; tests on a dataset without training on it; training with a part of the labels or with weaker labels; document text. A method paper has the values of its final models only, at most four models or settings for each dataset.

The papers were found in two passes:

1. The first pass (2026-12-27) searched arXiv, Semantic Scholar, OpenAlex and Crossref: 1,473 titles after the removal of duplicates. Its files are the best known methods of the task, then the most cited candidates, then recent ones.
2. The second pass (2026-12-28) searched arXiv and OpenAlex for papers of 2024 to 2026, also for open copies outside arXiv, and looked up well known methods without an arXiv copy. Of 79 titles that fit the topic, 52 were read. 42 of them have a file here. The other 10 are not on the topic: text spotting papers without an F-measure of the detection, methods without training on the position labels, and papers on recognition or on other data only.

For each paper the arXiv copy was read, or the open copy of the publisher when there is no arXiv copy. It can differ from the published version; the notes name the version. What is missing: 22 titles of the second pass that were not read (the download of 9 was refused, and 13 have no link to an open file), 4 more in which a word search found no table on the three datasets, 1 without a usable record, and older papers without an arXiv copy. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched. Well known methods that are missing for these reasons are PCR, ITN, SAE, TextDragon and OPMP.

| File | Type | Authors | Year | Method | Values | IC15 | Total-Text | CTW1500 |
|---|---|---|---|---|---|---|---|---|
| [`2016-tian-ctpn`](2016-tian-ctpn.yaml) | method | Tian et al. | 2016 | CTPN | 0 |  |  |  |
| [`2016-zhang-text-block-fcn`](2016-zhang-text-block-fcn.yaml) | method | Zhang et al. | 2016 | Text-Block FCN and Character-Centroid FCN | 1 | 1 |  |  |
| [`2017-chng-total-text`](2017-chng-total-text.yaml) | dataset | Chng and Chan | 2017 |  | 0 |  |  |  |
| [`2017-he-deep-direct-regression`](2017-he-deep-direct-regression.yaml) | method | He et al. | 2017 | Deep Direct Regression | 1 | 1 |  |  |
| [`2017-he-sstd`](2017-he-sstd.yaml) | method | He et al. | 2017 | Single Shot Text Detector | 1 | 1 |  |  |
| [`2017-hu-wordsup`](2017-hu-wordsup.yaml) | method | Hu et al. | 2017 | WordSup | 1 | 1 |  |  |
| [`2017-jiang-r2cnn`](2017-jiang-r2cnn.yaml) | method | Jiang et al. | 2017 | R2CNN | 1 | 1 |  |  |
| [`2017-liu-ctd`](2017-liu-ctd.yaml) | method | Liu et al. | 2017 | CTD | 2 |  |  | 2 |
| [`2017-liu-dmpnet`](2017-liu-dmpnet.yaml) | method | Liu and Jin | 2017 | DMPNet | 1 | 1 |  |  |
| [`2017-shi-seglink`](2017-shi-seglink.yaml) | method | Shi et al. | 2017 | SegLink | 1 | 1 |  |  |
| [`2017-zhou-east`](2017-zhou-east.yaml) | method | Zhou et al. | 2017 | EAST | 4 | 4 |  |  |
| [`2018-dai-ftsn`](2018-dai-ftsn.yaml) | method | Dai et al. | 2018 | FTSN | 3 | 2 | 1 |  |
| [`2018-deng-pixellink`](2018-deng-pixellink.yaml) | method | Deng et al. | 2018 | PixelLink | 2 | 2 |  |  |
| [`2018-liao-rrd`](2018-liao-rrd.yaml) | method | Liao et al. | 2018 | RRD | 2 | 2 |  |  |
| [`2018-liao-textboxes-plus-plus`](2018-liao-textboxes-plus-plus.yaml) | method | Liao et al. | 2018 | TextBoxes++ | 2 | 2 |  |  |
| [`2018-liu-fots`](2018-liu-fots.yaml) | method | Liu et al. | 2018 | FOTS | 3 | 3 |  |  |
| [`2018-liu-mcn`](2018-liu-mcn.yaml) | method | Liu et al. | 2018 | MCN | 1 | 1 |  |  |
| [`2018-long-textsnake`](2018-long-textsnake.yaml) | method | Long et al. | 2018 | TextSnake | 3 | 1 | 1 | 1 |
| [`2018-lyu-corner-localization-region-segmentation`](2018-lyu-corner-localization-region-segmentation.yaml) | method | Lyu et al. | 2018 | Corner Localization and Region Segmentation | 2 | 2 |  |  |
| [`2018-lyu-mask-textspotter`](2018-lyu-mask-textspotter.yaml) | method | Lyu et al. | 2018 | Mask TextSpotter | 3 | 2 | 1 |  |
| [`2018-ma-rrpn`](2018-ma-rrpn.yaml) | method | Ma et al. | 2018 | RRPN | 2 | 2 |  |  |
| [`2018-sun-textnet`](2018-sun-textnet.yaml) | method | Sun et al. | 2018 | TextNet | 2 | 1 | 1 |  |
| [`2018-xue-aug-border`](2018-xue-aug-border.yaml) | method | Xue et al. | 2018 | Aug.+Border | 0 |  |  |  |
| [`2018-yang-inceptext`](2018-yang-inceptext.yaml) | method | Yang et al. | 2018 | IncepText | 3 | 3 |  |  |
| [`2019-baek-craft`](2019-baek-craft.yaml) | method | Baek et al. | 2019 | CRAFT | 2 | 1 |  | 1 |
| [`2019-huang-mask-r-cnn-pan`](2019-huang-mask-r-cnn-pan.yaml) | method | Huang et al. | 2019 | Mask R-CNN with Pyramid Attention Network | 2 | 1 |  | 1 |
| [`2019-liu-cse`](2019-liu-cse.yaml) | method | Liu et al. | 2019 | CSE | 3 | 1 | 1 | 1 |
| [`2019-liu-pmtd`](2019-liu-pmtd.yaml) | method | Liu et al. | 2019 | PMTD | 1 | 1 |  |  |
| [`2019-liu-sbd`](2019-liu-sbd.yaml) | method | Liu et al. | 2019 | SBD | 1 | 1 |  |  |
| [`2019-qin-unconstrained-text-spotting`](2019-qin-unconstrained-text-spotting.yaml) | method | Qin et al. | 2019 | Unconstrained End-to-End Text Spotting | 5 | 2 | 3 |  |
| [`2019-wang-adaptive-text-region`](2019-wang-adaptive-text-region.yaml) | method | Wang et al. | 2019 | Adaptive text region representation | 3 | 1 | 1 | 1 |
| [`2019-wang-pan`](2019-wang-pan.yaml) | method | Wang et al. | 2019 | PAN | 10 | 2 | 4 | 4 |
| [`2019-wang-psenet`](2019-wang-psenet.yaml) | method | Wang et al. | 2019 | PSENet | 9 | 3 | 3 | 3 |
| [`2019-wang-sast`](2019-wang-sast.yaml) | method | Wang et al. | 2019 | SAST | 6 | 2 | 2 | 2 |
| [`2019-xie-spcnet`](2019-xie-spcnet.yaml) | method | Xie et al. | 2019 | SPCNET | 2 | 1 | 1 |  |
| [`2019-xing-charnet`](2019-xing-charnet.yaml) | method | Xing et al. | 2019 | CharNet | 8 | 4 | 4 |  |
| [`2019-xu-textfield`](2019-xu-textfield.yaml) | method | Xu et al. | 2019 | TextField | 4 | 2 | 1 | 1 |
| [`2019-xue-msr`](2019-xue-msr.yaml) | method | Xue et al. | 2019 | MSR | 3 | 1 | 1 | 1 |
| [`2019-zhang-lomo`](2019-zhang-lomo.yaml) | method | Zhang et al. | 2019 | LOMO | 6 | 2 | 2 | 2 |
| [`2020-baek-crafts`](2020-baek-crafts.yaml) | method | Baek et al. | 2020 | CRAFTS | 2 | 1 | 1 |  |
| [`2020-liao-db`](2020-liao-db.yaml) | method | Liao et al. | 2020 | DB | 7 | 3 | 2 | 2 |
| [`2020-qiao-text-perceptron`](2020-qiao-text-perceptron.yaml) | method | Qiao et al. | 2020 | Text Perceptron | 6 | 2 | 2 | 2 |
| [`2020-wang-boundary`](2020-wang-boundary.yaml) | method | Wang et al. | 2020 | Boundary | 4 | 2 | 2 |  |
| [`2020-wang-contournet`](2020-wang-contournet.yaml) | method | Wang et al. | 2020 | ContourNet | 3 | 1 | 1 | 1 |
| [`2020-wang-textray`](2020-wang-textray.yaml) | method | Wang et al. | 2020 | TextRay | 2 |  | 1 | 1 |
| [`2020-ye-textfusenet`](2020-ye-textfusenet.yaml) | method | Ye et al. | 2020 | TextFuseNet | 6 | 2 | 2 | 2 |
| [`2020-zhang-drrg`](2020-zhang-drrg.yaml) | method | Zhang et al. | 2020 | DRRG | 3 | 1 | 1 | 1 |
| [`2021-chen-fast`](2021-chen-fast.yaml) | method | Chen et al. | 2021 | FAST | 12 | 4 | 4 | 4 |
| [`2021-he-most`](2021-he-most.yaml) | method | He et al. | 2021 | MOST | 1 | 1 |  |  |
| [`2021-liu-abcnet-v2`](2021-liu-abcnet-v2.yaml) | method | Liu et al. | 2021 | ABCNet v2 | 3 | 1 | 1 | 1 |
| [`2021-ma-relatext`](2021-ma-relatext.yaml) | method | Ma et al. | 2021 | ReLaText | 2 |  | 1 | 1 |
| [`2021-sheng-centripetaltext`](2021-sheng-centripetaltext.yaml) | method | Sheng et al. | 2021 | CentripetalText | 8 |  | 4 | 4 |
| [`2021-wang-pan-plus-plus`](2021-wang-pan-plus-plus.yaml) | method | Wang et al. | 2021 | PAN++ | 12 | 4 | 4 | 4 |
| [`2021-wang-pgnet`](2021-wang-pgnet.yaml) | method | Wang et al. | 2021 | PGNet | 8 | 4 | 4 |  |
| [`2021-zhang-textbpn`](2021-zhang-textbpn.yaml) | method | Zhang et al. | 2021 | TextBPN | 6 |  | 3 | 3 |
| [`2021-zhu-fcenet`](2021-zhu-fcenet.yaml) | method | Zhu et al. | 2021 | FCENet | 6 | 2 | 2 | 2 |
| [`2021-zhu-textmountain`](2021-zhu-textmountain.yaml) | method | Zhu and Du | 2021 | TextMountain | 2 | 1 |  | 1 |
| [`2022-du-i3cl`](2022-du-i3cl.yaml) | method | Du et al. | 2022 | I3CL | 4 |  | 2 | 2 |
| [`2022-huang-swintextspotter`](2022-huang-swintextspotter.yaml) | method | Huang et al. | 2022 | SwinTextSpotter | 3 |  | 2 | 1 |
| [`2022-tang-feature-sampling-grouping`](2022-tang-feature-sampling-grouping.yaml) | method | Tang et al. | 2022 | Feature Sampling and Grouping | 4 | 2 | 1 | 1 |
| [`2022-wang-tpsnet`](2022-wang-tpsnet.yaml) | method | Wang et al. | 2022 | TPSNet | 9 | 3 | 3 | 3 |
| [`2022-xue-oclip`](2022-xue-oclip.yaml) | method | Xue et al. | 2022 | oCLIP | 10 | 2 | 4 | 4 |
| [`2022-zhang-testr`](2022-zhang-testr.yaml) | method | Zhang et al. | 2022 | TESTR | 5 | 1 | 2 | 2 |
| [`2022-zhang-textpms`](2022-zhang-textpms.yaml) | method | Zhang et al. | 2022 | TextPMs | 12 | 4 | 4 | 4 |
| [`2023-huang-estextspotter`](2023-huang-estextspotter.yaml) | method | Huang et al. | 2023 | ESTextSpotter | 3 | 1 | 1 | 1 |
| [`2023-kil-units`](2023-kil-units.yaml) | method | Kil et al. | 2023 | UNITS | 5 | 2 | 2 | 1 |
| [`2023-liao-dbnet-plus-plus`](2023-liao-dbnet-plus-plus.yaml) | method | Liao et al. | 2023 | DBNet++ | 8 | 2 | 2 | 4 |
| [`2023-ye-deepsolo`](2023-ye-deepsolo.yaml) | method | Ye et al. | 2023 | DeepSolo | 7 | 3 | 4 |  |
| [`2023-ye-dptext-detr`](2023-ye-dptext-detr.yaml) | method | Ye et al. | 2023 | DPText-DETR | 2 |  | 1 | 1 |
| [`2023-yu-tcm`](2023-yu-tcm.yaml) | method | Yu et al. | 2023 | TCM | 9 | 4 | 1 | 4 |
| [`2023-zeng-mixnet`](2023-zeng-mixnet.yaml) | method | Zeng et al. | 2023 | MixNet | 6 |  | 2 | 4 |
| [`2023-zhang-kpn`](2023-zhang-kpn.yaml) | method | Zhang et al. | 2023 | KPN | 9 | 3 | 3 | 3 |
| [`2024-aluri-geometric-deep-enhancing`](2024-aluri-geometric-deep-enhancing.yaml) | method | Aluri and Tatavarthi | 2024 | Graph convolution network with U-Net character center point estimation | 1 |  |  | 1 |
| [`2024-bi-text-grouping-adapter`](2024-bi-text-grouping-adapter.yaml) | method | Bi et al. | 2024 | Text Grouping Adapter (TGA) | 0 |  |  |  |
| [`2024-bu-srformer`](2024-bu-srformer.yaml) | method | Bu et al. | 2024 | SRFormer | 6 |  | 3 | 3 |
| [`2024-chen-same-net`](2024-chen-same-net.yaml) | method | Chen et al. | 2024 | SAME-Net | 1 |  | 1 |  |
| [`2024-das-fasttextspotter`](2024-das-fasttextspotter.yaml) | method | Das et al. | 2024 | FastTextSpotter | 3 | 1 | 1 | 1 |
| [`2024-duan-odm`](2024-duan-odm.yaml) | method | Duan et al. | 2024 | ODM | 11 | 4 | 3 | 4 |
| [`2024-han-focus-entirety-perceive`](2024-han-focus-entirety-perceive.yaml) | method | Han et al. | 2024 | FEPE | 7 | 2 | 2 | 3 |
| [`2024-han-similar-mask-traffic`](2024-han-similar-mask-traffic.yaml) | method | Han et al. | 2024 | SMNet | 2 | 2 |  |  |
| [`2024-han-spotlight-text-detector`](2024-han-spotlight-text-detector.yaml) | method | Han et al. | 2024 | STD | 4 | 1 | 1 | 2 |
| [`2024-huang-bridging-gap-between`](2024-huang-bridging-gap-between.yaml) | method | Huang et al. | 2024 | Bridging Text Spotting | 5 | 1 | 3 | 1 |
| [`2024-huang-swintextspotter-v2`](2024-huang-swintextspotter-v2.yaml) | method | Huang et al. | 2024 | SwinTextSpotter v2 | 4 |  | 2 | 2 |
| [`2024-li-scale-method-attention`](2024-li-scale-method-attention.yaml) | method | Li et al. | 2024 | DBNet with DSAF, PFFM and SAM modules | 5 | 3 | 2 |  |
| [`2024-lin-region-prompt-tuning`](2024-lin-region-prompt-tuning.yaml) | method | Lin et al. | 2024 | RPT | 3 | 1 | 1 | 1 |
| [`2024-lu-real-time-text-detector`](2024-lu-real-time-text-detector.yaml) | method | Lu et al. | 2024 | YOLOv6-based arbitrary-shape text detector | 6 | 2 | 2 | 2 |
| [`2024-lyu-reading-order-spotter`](2024-lyu-reading-order-spotter.yaml) | method | Lyu et al. | 2024 | LSGSpotter | 0 |  |  |  |
| [`2024-nguyen-efficiently-leveraging-linguis`](2024-nguyen-efficiently-leveraging-linguis.yaml) | method | Nguyen et al. | 2024 | ABCNetv2+L | 6 | 2 | 2 | 2 |
| [`2024-shao-ct-net`](2024-shao-ct-net.yaml) | method | Shao et al. | 2024 | CT-Net | 6 | 2 | 2 | 2 |
| [`2024-su-lranet`](2024-su-lranet.yaml) | method | Su et al. | 2024 | LRANet | 4 |  | 2 | 2 |
| [`2024-wan-unified-granularity-interactiv`](2024-wan-unified-granularity-interactiv.yaml) | method | Wan et al. | 2024 | DAT | 6 | 2 | 2 | 2 |
| [`2024-wu-cpn`](2024-wu-cpn.yaml) | method | Wu et al. | 2024 | CPN | 2 | 1 |  | 1 |
| [`2024-xie-dntextspotter`](2024-xie-dntextspotter.yaml) | method | Xie et al. | 2024 | DNTextSpotter | 6 |  | 3 | 3 |
| [`2024-xu-morphtext`](2024-xu-morphtext.yaml) | method | Xu et al. | 2024 | MorphText | 4 |  | 2 | 2 |
| [`2024-ye-hi-sam`](2024-ye-hi-sam.yaml) | method | Ye et al. | 2024 | Hi-SAM | 0 |  |  |  |
| [`2024-yin-method-emphasis-component`](2024-yin-method-emphasis-component.yaml) | method | Yin and Wu | 2024 | CITC | 0 |  |  |  |
| [`2024-zhang-inverse-like-antagonistic`](2024-zhang-inverse-like-antagonistic.yaml) | method | Zhang et al. | 2024 | IAST | 2 |  | 1 | 1 |
| [`2024-zhang-textbpn-plus-plus`](2024-zhang-textbpn-plus-plus.yaml) | method | Zhang et al. | 2024 | TextBPN++ | 8 |  | 4 | 4 |
| [`2024-zhao-orientedformer`](2024-zhao-orientedformer.yaml) | method | Zhao et al. | 2024 | OrientedFormer | 1 | 1 |  |  |
| [`2024-zheng-bpdo`](2024-zheng-bpdo.yaml) | method | Zheng et al. | 2024 | BPDO | 2 |  | 1 | 1 |
| [`2024-zheng-region-multiple-information`](2024-zheng-region-multiple-information.yaml) | method | Zheng et al. | 2024 | RMIPN | 1 |  | 1 |  |
| [`2024-zhu-ek-net`](2024-zhu-ek-net.yaml) | method | Zhu et al. | 2024 | EK-Net | 2 | 1 |  | 1 |
| [`2025-cao-devil-fine-tuning`](2025-cao-devil-fine-tuning.yaml) | dataset | Cao et al. | 2025 |  | 8 | 4 | 4 |  |
| [`2025-dong-large-scale-dataset`](2025-dong-large-scale-dataset.yaml) | dataset | Dong et al. | 2025 |  | 1 | 1 |  |  |
| [`2025-mahesha-doubleyolo`](2025-mahesha-doubleyolo.yaml) | method | Mahesha et al. | 2025 | DoubleYolo | 0 |  |  |  |
| [`2025-su-errnet`](2025-su-errnet.yaml) | method | Su et al. | 2025 | ERRNet | 4 |  | 2 | 2 |
| [`2025-yang-edgetext`](2025-yang-edgetext.yaml) | method | Yang et al. | 2025 | EdgeText | 3 | 1 | 1 | 1 |
| [`2025-zhao-textmamba`](2025-zhao-textmamba.yaml) | method | Zhao et al. | 2025 | TextMamba | 2 |  | 1 | 1 |
| [`2025-zighem-savil-det`](2025-zighem-savil-det.yaml) | method | Zighem and Hadid | 2025 | SAViL-Det | 1 |  |  | 1 |
| [`2026-anand-mevl-stp`](2026-anand-mevl-stp.yaml) | method | Anand et al. | 2026 | MEVL-STP | 3 | 1 | 1 | 1 |
| [`2026-chen-textds`](2026-chen-textds.yaml) | method | Chen et al. | 2026 | TextDS | 2 |  | 1 | 1 |
| [`2026-haadi-polygon-aware-scenes`](2026-haadi-polygon-aware-scenes.yaml) | method | Haadi et al. | 2026 | Polygon-aware segmentation-based text detector | 3 | 1 | 1 | 1 |
| [`2026-patil-novel-blended-ensemble`](2026-patil-novel-blended-ensemble.yaml) | method | Patil and Dammergidda | 2026 | YOLOv8 detection with adaptive preprocessing and EasyOCR | 0 |  |  |  |
| [`2026-qian-asm-dbnet`](2026-qian-asm-dbnet.yaml) | method | Qian et al. | 2026 | ASM-DBNet | 2 | 1 | 1 |  |
| [`2026-qiao-mbg-psenet`](2026-qiao-mbg-psenet.yaml) | method | Qiao et al. | 2026 | MBG-PSENet | 1 | 1 |  |  |
| [`2026-su-lranet-plus-plus`](2026-su-lranet-plus-plus.yaml) | method | Su et al. | 2026 | LRANet++ | 9 | 3 | 3 | 3 |
| [`2026-su-prism`](2026-su-prism.yaml) | method | Su et al. | 2026 | Prism | 2 |  | 1 | 1 |
| [`2026-subbukalai-dlfanet`](2026-subbukalai-dlfanet.yaml) | method | Subbukalai and Vijayan | 2026 | DLFANet | 3 | 1 | 1 | 1 |
| [`2026-tang-one-patch-is-enough`](2026-tang-one-patch-is-enough.yaml) | method | Tang et al. | 2026 | SPaTS | 6 | 2 | 2 | 2 |
| [`2026-xie-supgrpo`](2026-xie-supgrpo.yaml) | method | Xie et al. | 2026 | SupGRPO | 6 | 3 | 3 |  |
| [`2026-yang-text-pass-filter`](2026-yang-text-pass-filter.yaml) | method | Yang et al. | 2026 | TPF | 8 | 2 | 3 | 3 |
| [`2026-zhang-et-sam`](2026-zhang-et-sam.yaml) | method | Zhang et al. | 2026 | ET-SAM | 6 | 2 | 2 | 2 |

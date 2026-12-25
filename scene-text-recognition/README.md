# Scene text recognition

Papers on scene text recognition, where a model reads the word in a cropped image of text in a natural scene, and the results they report: 102 works (95 method papers, 2 comparative studies, 4 dataset papers, 1 review) and 1549 values (247 on IIIT5K-STR, 258 on SVT-STR, 290 on IC13-STR, 285 on IC15-STR, 232 on SVTP-STR, 237 on CUTE80-STR). 89 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Six benchmarks and one metric are recorded: the word accuracy without a lexicon (`accuracy`, in percent) on IIIT5K, SVT, ICDAR 2013, ICDAR 2015, SVT-Perspective and CUTE80. The datasets are named by their cards in the catalog, so the values stand next to the results of the STR board.

`protocol_stated` starts with two fixed sentences:

1. The number of test images as the paper states it (`857 images.` or `1,015 images.` on ICDAR 2013, `1,811 images.` or `2,077 images.` on ICDAR 2015), or `Number of images not stated.`.
2. The training data: `Synthetic training data.`, `Real training data.`, `Synthetic and real training data.` or `Training data not stated.`.

The words of the paper follow: the training datasets, the pretraining, the character set, the backbone. Two values are comparable only when the test version and the kind of training data agree; the character set and the evaluation of the case differ between papers too.

Not recorded: results with a lexicon, results of models whose output is limited to a dictionary that contains the test words, results on corrected test labels, the edit distance, the average over the benchmarks, other benchmarks (IC03, the Union14M benchmark, COCO-Text, ArT, occluded sets), other languages, text detection and spotting. A method paper has the values of its final models only, at most three per kind of training data; each result names its model in `method` when there are several.

The works are the most cited candidates of an abstract search on arXiv (2026-12-25, citation counts of Semantic Scholar), so papers without an arXiv copy are missing. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | IIIT5K-STR | SVT-STR | IC13-STR | IC15-STR | SVTP-STR | CUTE80-STR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [`2013-alsharif-hybrid-hmm-maxout`](2013-alsharif-hybrid-hmm-maxout.yaml) | method | Alsharif and Pineau | 2013 | Hybrid HMM Maxout | 0 |  |  |  |  |  |  |
| [`2014-jaderberg-joint-model`](2014-jaderberg-joint-model.yaml) | method | Jaderberg et al. | 2014 | JOINT | 2 |  | 1 | 1 |  |  |  |
| [`2014-jaderberg-synthetic-data`](2014-jaderberg-synthetic-data.yaml) | method | Jaderberg et al. | 2014 | Whole-word CNNs trained on synthetic data | 2 |  | 1 | 1 |  |  |  |
| [`2015-shi-crnn`](2015-shi-crnn.yaml) | method | Shi et al. | 2015 | CRNN | 3 | 1 | 1 | 1 |  |  |  |
| [`2016-he-dtrn`](2016-he-dtrn.yaml) | method | He et al. | 2016 | DTRN | 0 |  |  |  |  |  |  |
| [`2016-jaderberg-dictionary-cnn`](2016-jaderberg-dictionary-cnn.yaml) | method | Jaderberg et al. | 2016 | Whole-word dictionary CNN | 0 |  |  |  |  |  |  |
| [`2016-lee-r2am`](2016-lee-r2am.yaml) | method | Lee and Osindero | 2016 | R2AM | 3 | 1 | 1 | 1 |  |  |  |
| [`2016-mishra-higher-order-crf`](2016-mishra-higher-order-crf.yaml) | method | Mishra et al. | 2016 | Higher order CRF | 0 |  |  |  |  |  |  |
| [`2016-shi-rare`](2016-shi-rare.yaml) | method | Shi et al. | 2016 | RARE | 5 | 1 | 1 | 1 |  | 1 | 1 |
| [`2017-cheng-fan`](2017-cheng-fan.yaml) | method | Cheng et al. | 2017 | FAN | 4 | 1 | 1 | 1 | 1 |  |  |
| [`2017-gao-attention-convolutional-network`](2017-gao-attention-convolutional-network.yaml) | method | Gao et al. | 2017 | Attention convolutional network | 3 | 1 | 1 | 1 |  |  |  |
| [`2017-ghosh-visual-attention`](2017-ghosh-visual-attention.yaml) | method | Ghosh et al. | 2017 | LSTM visual attention model | 2 |  | 2 |  |  |  |  |
| [`2017-mathew-iiit-ilst`](2017-mathew-iiit-ilst.yaml) | dataset | Mathew et al. | 2017 |  | 0 |  |  |  |  |  |  |
| [`2017-yin-sliding-convolutional-character-models`](2017-yin-sliding-convolutional-character-models.yaml) | method | Yin et al. | 2017 | Sliding convolutional character model | 18 | 6 | 6 | 6 |  |  |  |
| [`2018-bai-edit-probability`](2018-bai-edit-probability.yaml) | method | Bai et al. | 2018 | Edit Probability (EP) | 8 | 2 | 2 | 2 | 2 |  |  |
| [`2018-li-sar`](2018-li-sar.yaml) | method | Li et al. | 2018 | SAR | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2018-liao-ca-fcn`](2018-liao-ca-fcn.yaml) | method | Liao et al. | 2018 | CA-FCN | 8 | 2 | 2 | 2 |  |  | 2 |
| [`2018-yousef-fully-convolutional`](2018-yousef-fully-convolutional.yaml) | method | Yousef et al. | 2018 | Fully convolutional CTC text recognizer | 0 |  |  |  |  |  |  |
| [`2019-baek-str-benchmark`](2019-baek-str-benchmark.yaml) | comparative | Baek et al. | 2019 |  | 96 | 12 | 12 | 24 | 24 | 12 | 12 |
| [`2019-chen-aeg`](2019-chen-aeg.yaml) | method | Chen et al. | 2019 | AEG | 18 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2019-lu-master`](2019-lu-master.yaml) | method | Lu et al. | 2019 | MASTER | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2019-luo-moran`](2019-luo-moran.yaml) | method | Luo et al. | 2019 | MORAN | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2019-sheng-nrtr`](2019-sheng-nrtr.yaml) | method | Sheng et al. | 2019 | NRTR | 9 | 2 | 2 | 2 | 1 | 1 | 1 |
| [`2019-wan-2d-ctc`](2019-wan-2d-ctc.yaml) | method | Wan et al. | 2019 | 2D-CTC | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2019-wan-textscanner`](2019-wan-textscanner.yaml) | method | Wan et al. | 2019 | TextScanner | 24 | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2019-wang-dan`](2019-wang-dan.yaml) | method | Wang et al. | 2019 | DAN | 12 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2019-yang-holistic-attention`](2019-yang-holistic-attention.yaml) | method | Yang et al. | 2019 | Holistic representation guided attention network | 8 | 1 | 1 | 1 | 3 | 1 | 1 |
| [`2019-yang-scrn`](2019-yang-scrn.yaml) | method | Yang et al. | 2019 | ScRN | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2019-zhan-esir`](2019-zhan-esir.yaml) | method | Zhan and Lu | 2019 | ESIR | 18 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2020-aberdam-seqclr`](2020-aberdam-seqclr.yaml) | method | Aberdam et al. | 2020 | SeqCLR | 4 | 2 |  | 2 |  |  |  |
| [`2020-hu-gtc`](2020-hu-gtc.yaml) | method | Hu et al. | 2020 | GTC | 18 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2020-lee-satrn`](2020-lee-satrn.yaml) | method | Lee et al. | 2020 | SATRN | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2020-litman-scatter`](2020-litman-scatter.yaml) | method | Litman et al. | 2020 | SCATTER | 18 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2020-luo-learn-to-augment`](2020-luo-learn-to-augment.yaml) | method | Luo et al. | 2020 | Learn to Augment | 3 |  |  |  | 1 | 1 | 1 |
| [`2020-qiao-seed`](2020-qiao-seed.yaml) | method | Qiao et al. | 2020 | SEED | 10 | 1 | 2 | 2 | 2 | 2 | 1 |
| [`2020-wan-vocabulary-reliance`](2020-wan-vocabulary-reliance.yaml) | comparative | Wan et al. | 2020 |  | 44 | 4 | 8 | 8 | 8 | 8 | 8 |
| [`2020-wang-faclstm`](2020-wang-faclstm.yaml) | method | Wang et al. | 2020 | FACLSTM | 3 | 1 | 1 |  |  |  | 1 |
| [`2020-yu-srn`](2020-yu-srn.yaml) | method | Yu et al. | 2020 | SRN | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2020-yue-robustscanner`](2020-yue-robustscanner.yaml) | method | Yue et al. | 2020 | RobustScanner | 12 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2020-zhang-spin`](2020-zhang-spin.yaml) | method | Zhang et al. | 2020 | SPIN | 14 | 2 | 2 | 2 | 4 | 2 | 2 |
| [`2021-atienza-straug`](2021-atienza-straug.yaml) | method | Atienza | 2021 | STRAug | 24 | 3 | 3 | 6 | 6 | 3 | 3 |
| [`2021-atienza-vitstr`](2021-atienza-vitstr.yaml) | method | Atienza | 2021 | ViTSTR | 24 | 3 | 3 | 6 | 6 | 3 | 3 |
| [`2021-baek-trba-pr`](2021-baek-trba-pr.yaml) | method | Baek et al. | 2021 | TRBA-PR | 24 | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2021-bhunia-multi-stage-decoder`](2021-bhunia-multi-stage-decoder.yaml) | method | Bhunia et al. | 2021 | Multi-stage attentional decoder | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2021-bhunia-unified-kd`](2021-bhunia-unified-kd.yaml) | method | Bhunia et al. | 2021 | Unified text recognition by knowledge distillation | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2021-fang-abinet`](2021-fang-abinet.yaml) | method | Fang et al. | 2021 | ABINet | 24 | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2021-gunna-indian-transfer-learning`](2021-gunna-indian-transfer-learning.yaml) | method | Gunna et al. | 2021 | Transfer learning among Indian languages with STAR-Net | 0 |  |  |  |  |  |  |
| [`2021-he-s-gtr`](2021-he-s-gtr.yaml) | method | He et al. | 2021 | S-GTR | 24 | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2021-liu-label-to-prototype`](2021-liu-label-to-prototype.yaml) | method | Liu et al. | 2021 | Label-to-Prototype Learning | 8 | 2 | 2 | 2 |  |  | 2 |
| [`2021-na-matrn`](2021-na-matrn.yaml) | method | Na et al. | 2021 | MATRN | 8 | 1 | 1 | 2 | 2 | 1 | 1 |
| [`2021-qiao-gcan`](2021-qiao-gcan.yaml) | method | Qiao et al. | 2021 | GCAN | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2021-qiao-pimnet`](2021-qiao-pimnet.yaml) | method | Qiao et al. | 2021 | PIMNet | 16 | 2 | 2 | 4 | 4 | 2 | 2 |
| [`2021-wang-visionlan`](2021-wang-visionlan.yaml) | method | Wang et al. | 2021 | VisionLAN | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2021-yan-pren2d`](2021-yan-pren2d.yaml) | method | Yan et al. | 2021 | PREN2D | 12 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2021-yim-synthtiger`](2021-yim-synthtiger.yaml) | method | Yim et al. | 2021 | SynthTIGER | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2022-aberdam-semimtr`](2022-aberdam-semimtr.yaml) | method | Aberdam et al. | 2022 | SemiMTR | 12 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2022-bautista-parseq`](2022-bautista-parseq.yaml) | method | Bautista and Atienza | 2022 | PARSeq | 32 | 4 | 4 | 8 | 8 | 4 | 4 |
| [`2022-da-levocr`](2022-da-levocr.yaml) | method | Da et al. | 2022 | LevOCR | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2022-du-svtr`](2022-du-svtr.yaml) | method | Du et al. | 2022 | SVTR | 18 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2022-lyu-maskocr`](2022-lyu-maskocr.yaml) | method | Lyu et al. | 2022 | MaskOCR | 24 | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2022-tan-ptie`](2022-tan-ptie.yaml) | method | Tan et al. | 2022 | PTIE | 28 | 4 | 4 | 4 | 8 | 4 | 4 |
| [`2022-wang-mgp-str`](2022-wang-mgp-str.yaml) | method | Wang et al. | 2022 | MGP-STR | 12 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2022-xie-cornertransformer`](2022-xie-cornertransformer.yaml) | method | Xie et al. | 2022 | CornerTransformer | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2022-yang-dig`](2022-yang-dig.yaml) | method | Yang et al. | 2022 | DiG | 36 | 6 | 6 | 6 | 6 | 6 | 6 |
| [`2022-zhong-sgbanet`](2022-zhong-sgbanet.yaml) | method | Zhong et al. | 2022 | SGBANet | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2023-aberdam-clipter`](2023-aberdam-clipter.yaml) | method | Aberdam et al. | 2023 | CLIPTER | 8 |  | 4 |  | 4 |  |  |
| [`2023-cheng-lister`](2023-cheng-lister.yaml) | method | Cheng et al. | 2023 | LISTER | 18 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2023-guan-ccd`](2023-guan-ccd.yaml) | method | Guan et al. | 2023 | CCD | 36 | 6 | 6 | 6 | 6 | 6 | 6 |
| [`2023-guan-siga`](2023-guan-siga.yaml) | method | Guan et al. | 2023 | SIGA | 22 | 3 | 3 | 5 | 5 | 3 | 3 |
| [`2023-jiang-union14m`](2023-jiang-union14m.yaml) | dataset | Jiang et al. | 2023 |  | 132 | 22 | 22 | 22 | 22 | 22 | 22 |
| [`2023-lunia-indicstr12`](2023-lunia-indicstr12.yaml) | dataset | Lunia et al. | 2023 |  | 0 |  |  |  |  |  |  |
| [`2023-patel-seq-ups`](2023-patel-seq-ups.yaml) | method | Patel et al. | 2023 | Seq-UPS | 18 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2023-wang-clip-ocr`](2023-wang-clip-ocr.yaml) | method | Wang et al. | 2023 | CLIP-OCR | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2023-xue-i2c2w`](2023-xue-i2c2w.yaml) | method | Xue et al. | 2023 | I2C2W | 12 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2023-zhang-lpv`](2023-zhang-lpv.yaml) | method | Zhang et al. | 2023 | LPV | 18 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2023-zhang-rclstr`](2023-zhang-rclstr.yaml) | method | Zhang et al. | 2023 | RCLSTR | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2023-zheng-tps-plus-plus`](2023-zheng-tps-plus-plus.yaml) | method | Zheng et al. | 2023 | TPS++ | 21 | 4 | 4 | 3 | 3 | 3 | 4 |
| [`2024-du-smtr`](2024-du-smtr.yaml) | method | Du et al. | 2024 | SMTR | 12 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2024-gao-ssm`](2024-gao-ssm.yaml) | method | Gao et al. | 2024 | SSM | 30 | 5 | 5 | 5 | 5 | 5 | 5 |
| [`2024-nguyen-did`](2024-nguyen-did.yaml) | method | Nguyen et al. | 2024 | Diffusion in the Dark (DiD) | 0 |  |  |  |  |  |  |
| [`2024-qu-visu`](2024-qu-visu.yaml) | method | Qu et al. | 2024 | ViSu | 24 | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2024-yang-cam`](2024-yang-cam.yaml) | method | Yang et al. | 2024 | CAM | 18 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2024-yang-sequential-consistency`](2024-yang-sequential-consistency.yaml) | method | Yang et al. | 2024 | Sequential visual and semantic consistency | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2024-zhao-clip4str`](2024-zhao-clip4str.yaml) | method | Zhao et al. | 2024 | CLIP4STR | 35 | 5 | 5 | 5 | 10 | 5 | 5 |
| [`2024-zhao-dptr`](2024-zhao-dptr.yaml) | method | Zhao et al. | 2024 | DPTR | 48 | 6 | 6 | 12 | 12 | 6 | 6 |
| [`2024-zheng-cdistnet`](2024-zheng-cdistnet.yaml) | method | Zheng et al. | 2024 | CDistNet | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2024-zheng-cmfn`](2024-zheng-cmfn.yaml) | method | Zheng et al. | 2024 | CMFN | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2025-chang-dlora-trocr`](2025-chang-dlora-trocr.yaml) | method | Chang and Li | 2025 | DLoRA-TrOCR | 0 |  |  |  |  |  |  |
| [`2025-du-cppd`](2025-du-cppd.yaml) | method | Du et al. | 2025 | CPPD | 18 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2025-du-igtr`](2025-du-igtr.yaml) | method | Du et al. | 2025 | IGTR | 48 | 8 | 8 | 8 | 8 | 8 | 8 |
| [`2025-du-mdiff4str`](2025-du-mdiff4str.yaml) | method | Du et al. | 2025 | MDiff4STR | 42 | 7 | 7 | 7 | 7 | 7 | 7 |
| [`2025-du-svtrv2`](2025-du-svtrv2.yaml) | method | Du et al. | 2025 | SVTRv2 | 30 | 5 | 5 | 5 | 5 | 5 | 5 |
| [`2025-khan-survey`](2025-khan-survey.yaml) | review | Khan et al. | 2025 |  | 0 |  |  |  |  |  |  |
| [`2025-maracani-csd`](2025-maracani-csd.yaml) | method | Maracani et al. | 2025 | CSD | 24 | 3 | 3 | 6 | 6 | 3 | 3 |
| [`2025-wang-estr-cot`](2025-wang-estr-cot.yaml) | method | Wang et al. | 2025 | ESTR-CoT | 0 |  |  |  |  |  |  |
| [`2025-wang-eventstr`](2025-wang-eventstr.yaml) | dataset | Wang et al. | 2025 |  | 0 |  |  |  |  |  |  |
| [`2025-yang-ipad`](2025-yang-ipad.yaml) | method | Yang et al. | 2025 | IPAD | 16 | 2 | 2 | 4 | 4 | 2 | 2 |
| [`2025-yang-teach`](2025-yang-teach.yaml) | method | Yang and Zheng | 2025 | TEACH | 20 | 4 | 4 | 4 |  | 4 | 4 |
| [`2025-ye-textssr`](2025-ye-textssr.yaml) | method | Ye et al. | 2025 | TextSSR | 30 | 5 | 5 | 5 | 5 | 5 | 5 |
| [`2025-zhang-lmim`](2025-zhang-lmim.yaml) | method | Zhang et al. | 2025 | LMIM | 12 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2026-ye-unionst`](2026-ye-unionst.yaml) | method | Ye et al. | 2026 | UnionST | 30 | 5 | 5 | 5 | 5 | 5 | 5 |
| [`2026-ye-waterec`](2026-ye-waterec.yaml) | method | Ye et al. | 2026 | WATERec | 12 | 2 | 2 | 2 | 2 | 2 | 2 |

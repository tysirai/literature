# Facial micro-expression recognition

Papers on the recognition of the emotion class of a spontaneous facial micro-expression from a video clip or its frames, and the results they report: 170 works (144 method papers, 8 comparative studies, 7 dataset papers, 11 reviews) and 746 values (268 on CASME-II, 223 on SAMM, 168 on SMIC-HS, 87 on MEGC2019-composite). 80 works have values; the others are on the task and report only on other datasets, measures or protocols, which their notes name. No value is checked by a person yet.

Four test sets are recorded, with `accuracy`, `f1` (the macro F1 over the classes, which the papers call UF1 or F1-score) and `uar` (the unweighted average recall), all in percent.

1. `CASME-II`: CASME II, 26 subjects; papers use 3, 4, 5 or 7 classes.
2. `SAMM`: Spontaneous Actions and Micro-Movements; papers use 3, 5 or more classes.
3. `SMIC-HS`: the high-speed part of SMIC (164 clips, 16 subjects, 3 classes), also when the paper writes SMIC and describes this part.
4. `MEGC2019-composite`: the composite database of the Micro-Expression Grand Challenge 2019 (442 samples of SMIC-HS, CASME II and SAMM, 3 classes), with `f1` and `uar` only.

The first words of `protocol_stated` give the number of classes: `<N> classes, ` or `Number of classes not stated. `. Values with different numbers of classes are not comparable. Only subject-independent protocols are recorded: leave-one-subject-out, or a k-fold cross-validation over the subjects. The columns of a composite table for the single datasets are recorded under the dataset, with `leave-one-subject-out on the MEGC 2019 composite database` in `protocol_stated`.

Not recorded: values of a split over samples or of a protocol that the paper does not state, cross-database values, micro-expression spotting and spot-then-recognise values, the weighted F1 and the F1 pooled over the samples (micro F1), CASME, CAS(ME)2, CAS(ME)3, MMEW, 4DME, DFME and other datasets, other composite sets than the one of MEGC 2019, values printed only in a figure, and ablation rows. A method paper has the values of its final models only; when it has several, each result names its model.

Open points.

1. Many papers write SMIC without the part; the value is recorded as `SMIC-HS` only when the paper describes the high-speed part (164 clips, 16 subjects, 100 frames per second), and `protocol_stated` says so.
2. Many papers print an F1-score without its averaging; `protocol_stated` then says that the averaging is not stated.
3. The class sets differ between papers with the same number of classes (emotion labels or the objective classes derived from action units); `protocol_stated` names them when the paper does.
4. Several papers choose their settings on the test folds; their values are recorded with this stated in the notes.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-25) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | CASME-II | SAMM | SMIC-HS | MEGC2019-composite |
|---|---|---|---|---|---|---|---|---|---|
| [`2014-yan-casme-ii`](2014-yan-casme-ii.yaml) | dataset | Yan et al. | 2014 |  | 0 |  |  |  |  |
| [`2015-wang-lbp-sip-mop`](2015-wang-lbp-sip-mop.yaml) | method | Wang et al. | 2015 | LBP-SIP and LBP-MOP | 4 | 2 |  | 2 |  |
| [`2017-borza-difference-images`](2017-borza-difference-images.yaml) | method | Borza et al. | 2017 | Difference-image motion descriptors with 2D Gaussians | 0 |  |  |  |  |
| [`2017-peng-dtscnn`](2017-peng-dtscnn.yaml) | method | Peng et al. | 2017 | DTSCNN | 0 |  |  |  |  |
| [`2017-takalkar-image-based-cnn`](2017-takalkar-image-based-cnn.yaml) | method | Takalkar and Xu | 2017 | CNN with data augmentation | 0 |  |  |  |  |
| [`2018-jia-macro-to-micro`](2018-jia-macro-to-micro.yaml) | method | Jia et al. | 2018 | macro-to-micro transformation model | 0 |  |  |  |  |
| [`2018-khor-elrcn`](2018-khor-elrcn.yaml) | method | Khor et al. | 2018 | ELRCN | 4 | 4 |  |  |  |
| [`2018-li-higo-mag`](2018-li-higo-mag.yaml) | method | Li et al. | 2018 | HIGO+Mag | 2 | 1 |  | 1 |  |
| [`2018-liong-bi-woof`](2018-liong-bi-woof.yaml) | method | Liong et al. | 2018 | Bi-WOOF | 2 | 1 |  | 1 |  |
| [`2018-merghani-review`](2018-merghani-review.yaml) | review | Merghani et al. | 2018 |  | 0 |  |  |  |  |
| [`2018-oh-survey`](2018-oh-survey.yaml) | review | Oh et al. | 2018 |  | 0 |  |  |  |  |
| [`2019-gan-off-apexnet`](2019-gan-off-apexnet.yaml) | method | Gan et al. | 2019 | OFF-ApexNet | 6 | 2 | 2 | 2 |  |
| [`2019-guo-elbptop`](2019-guo-elbptop.yaml) | method | Guo et al. | 2019 | ELBPTOP | 12 | 4 | 3 | 3 | 2 |
| [`2019-huang-distlbp-iip`](2019-huang-distlbp-iip.yaml) | method | Huang et al. | 2019 | DiSTLBP-IIP | 4 | 2 |  | 2 |  |
| [`2019-liong-ststnet`](2019-liong-ststnet.yaml) | method | Liong et al. | 2019 | STSTNet | 8 | 2 | 2 | 2 | 2 |
| [`2019-mao-extended-lbp`](2019-mao-extended-lbp.yaml) | method | Mao et al. | 2019 | Extended LBP with projection error | 0 |  |  |  |  |
| [`2019-nag-time-contrasted-feature`](2019-nag-time-contrasted-feature.yaml) | method | Nag et al. | 2019 | time contrasted feature with visual memory | 0 |  |  |  |  |
| [`2019-pei-improved-optical-flow`](2019-pei-improved-optical-flow.yaml) | method | Pei and Shan | 2019 | improved optical-flow features with SVM | 0 |  |  |  |  |
| [`2019-peng-atnet`](2019-peng-atnet.yaml) | method | Peng et al. | 2019 | ATNet | 11 | 3 | 3 | 3 | 2 |
| [`2019-reddy-microexpstcnn`](2019-reddy-microexpstcnn.yaml) | method | Reddy et al. | 2019 | MicroExpSTCNN and MicroExpFuseNet | 0 |  |  |  |  |
| [`2019-song-tscnn`](2019-song-tscnn.yaml) | method | Song et al. | 2019 | TSCNN | 10 | 4 | 4 | 2 |  |
| [`2019-yu-lcbp`](2019-yu-lcbp.yaml) | method | Yu et al. | 2019 | LCBP | 0 |  |  |  |  |
| [`2019-zhao-compound-micro-expression-cnn`](2019-zhao-compound-micro-expression-cnn.yaml) | method | Zhao and Xu | 2019 | shallow network on optical flow feature maps | 0 |  |  |  |  |
| [`2019-zhao-necessary-morphological-patches`](2019-zhao-necessary-morphological-patches.yaml) | method | Zhao and Xu | 2019 | necessary morphological patches (NMPs) | 0 |  |  |  |  |
| [`2019-zhao-open-challenges`](2019-zhao-open-challenges.yaml) | review | Zhao and Li | 2019 |  | 0 |  |  |  |  |
| [`2019-zhi-3d-cnn-transfer-learning`](2019-zhi-3d-cnn-transfer-learning.yaml) | method | ZHI et al. | 2019 | 3D-CNNs with transfer learning | 2 | 1 |  | 1 |  |
| [`2020-belaiche-cost-effective-cnn`](2020-belaiche-cost-effective-cnn.yaml) | method | Belaiche et al. | 2020 | cost-effective CNN on optical flow | 0 |  |  |  |  |
| [`2020-cen-enhanced-lcbp`](2020-cen-enhanced-lcbp.yaml) | method | Cen et al. | 2020 | Enhanced LCBP | 6 | 2 | 2 | 2 |  |
| [`2020-chen-cbamnet`](2020-chen-cbamnet.yaml) | method | Chen et al. | 2020 | CBAMNet | 0 |  |  |  |  |
| [`2020-choi-lfm`](2020-choi-lfm.yaml) | method | Choi and Song | 2020 | LFM | 24 | 8 | 4 | 8 | 4 |
| [`2020-duque-morf`](2020-duque-morf.yaml) | method | Duque et al. | 2020 | Mean Oriented Riesz Features (MORF) | 12 | 6 |  | 6 |  |
| [`2020-liong-modified-off-apexnet`](2020-liong-modified-off-apexnet.yaml) | method | Liong et al. | 2020 | modified OFF-ApexNet | 7 |  |  | 4 | 3 |
| [`2020-liu-mscnn`](2020-liu-mscnn.yaml) | method | Liu et al. | 2020 | multi-stream convolutional neural network (MSCNN) | 7 | 4 | 3 |  |  |
| [`2020-lo-mer-gcn`](2020-lo-mer-gcn.yaml) | method | Lo et al. | 2020 | MER-GCN | 1 | 1 |  |  |  |
| [`2020-verma-learnet`](2020-verma-learnet.yaml) | method | Verma et al. | 2020 | LEARNet | 0 |  |  |  |  |
| [`2020-verma-originet`](2020-verma-originet.yaml) | method | Verma et al. | 2020 | OrigiNet | 2 | 1 | 1 |  |  |
| [`2020-wang-micro-attention`](2020-wang-micro-attention.yaml) | method | Wang et al. | 2020 | Micro-Attention | 4 | 2 | 2 |  |  |
| [`2020-wu-off3wd`](2020-wu-off3wd.yaml) | method | Wu et al. | 2020 | optical flow filtering (OFF2BD and OFF3WD) | 0 |  |  |  |  |
| [`2020-xia-rcn`](2020-xia-rcn.yaml) | method | Xia et al. | 2020 | RCN | 32 | 8 | 8 | 8 | 8 |
| [`2020-xia-strcn`](2020-xia-strcn.yaml) | method | Xia et al. | 2020 | STRCN | 6 | 2 | 2 | 2 |  |
| [`2020-zhang-local-region-relieff`](2020-zhang-local-region-relieff.yaml) | method | Zhang et al. | 2020 | local-region division with ReliefF feature selection | 3 | 3 |  |  |  |
| [`2021-aouayeb-cnn-lstm-local-regions`](2021-aouayeb-cnn-lstm-local-regions.yaml) | method | Aouayeb et al. | 2021 | CNN-LSTM on local facial regions | 4 | 2 | 2 |  |  |
| [`2021-ben-survey`](2021-ben-survey.yaml) | review | Ben et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-gajjala-meranet`](2021-gajjala-meranet.yaml) | method | Gajjala et al. | 2021 | MERANet | 0 |  |  |  |  |
| [`2021-hashmi-larnet`](2021-hashmi-larnet.yaml) | method | Hashmi et al. | 2021 | LARNet | 0 |  |  |  |  |
| [`2021-rosiani-motion-detection`](2021-rosiani-motion-detection.yaml) | comparative | Rosiani et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-sian-vgg-m-spp`](2021-sian-vgg-m-spp.yaml) | method | Sian et al. | 2021 | VGG-M with spatial pyramid pooling | 0 |  |  |  |  |
| [`2021-verma-affectivenet`](2021-verma-affectivenet.yaml) | method | Verma et al. | 2021 | AffectiveNet | 4 | 2 | 2 |  |  |
| [`2021-wei-lbp-sdg`](2021-wei-lbp-sdg.yaml) | method | Wei et al. | 2021 | LBP-SDG | 2 | 1 |  | 1 |  |
| [`2021-xia-macro-to-micro`](2021-xia-macro-to-micro.yaml) | method | Xia and Wang | 2021 | Macro-to-micro transformation framework (MiNet) | 14 | 4 | 4 | 4 | 2 |
| [`2021-zhang-review`](2021-zhang-review.yaml) | review | Zhang and Arandjelović | 2021 |  | 0 |  |  |  |  |
| [`2021-zhao-cropnet`](2021-zhao-cropnet.yaml) | method | Zhao et al. | 2021 | CropNet | 20 | 8 | 4 | 4 | 4 |
| [`2022-esmaeili-multi-color-ulbp-higd`](2022-esmaeili-multi-color-ulbp-higd.yaml) | method | Esmaeili et al. | 2022 | Multi-color ULBP and HiGD on six intersection planes | 0 |  |  |  |  |
| [`2022-guerdelli-facial-datasets-survey`](2022-guerdelli-facial-datasets-survey.yaml) | review | Guerdelli et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-hong-late-fusion-video-transformer`](2022-hong-late-fusion-video-transformer.yaml) | method | Hong et al. | 2022 | late fusion-based video transformer | 4 | 2 |  | 2 |  |
| [`2022-jiang-tgsr`](2022-jiang-tgsr.yaml) | method | Jiang et al. | 2022 | TGSR | 0 |  |  |  |  |
| [`2022-koo-oc-net`](2022-koo-oc-net.yaml) | method | Sie-Min et al. | 2022 | OC-Net | 0 |  |  |  |  |
| [`2022-lee-n-step-decalcomanie`](2022-lee-n-step-decalcomanie.yaml) | method | Lee et al. | 2022 | N-step pre-training and Décalcomanie data augmentation | 3 |  |  | 3 |  |
| [`2022-li-deep-mer-survey`](2022-li-deep-mer-survey.yaml) | review | Li et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-li-dlhn`](2022-li-dlhn.yaml) | method | Li et al. | 2022 | DLHN | 0 |  |  |  |  |
| [`2022-li-mmnet`](2022-li-mmnet.yaml) | method | Li et al. | 2022 | MMNet | 8 | 4 | 4 |  |  |
| [`2022-liu-mobilevit`](2022-liu-mobilevit.yaml) | method | Liu et al. | 2022 | MobileViT | 0 |  |  |  |  |
| [`2022-mao-rrrn`](2022-mao-rrrn.yaml) | method | Mao et al. | 2022 | RRRN | 0 |  |  |  |  |
| [`2022-saffaryazdi-micro-expressions-eeg`](2022-saffaryazdi-micro-expressions-eeg.yaml) | method | Saffaryazdi et al. | 2022 | Fusion of facial micro-expressions, EEG and physiological signals | 0 |  |  |  |  |
| [`2022-song-attribute-embedding`](2022-song-attribute-embedding.yaml) | method | Song et al. | 2022 | attribute information embedding and cross-modal contrastive learning | 0 |  |  |  |  |
| [`2022-stofa-waspp-net`](2022-stofa-waspp-net.yaml) | method | Stofa et al. | 2022 | WASPP-Net | 0 |  |  |  |  |
| [`2022-talluri-3d-cnn`](2022-talluri-3d-cnn.yaml) | method | Talluri et al. | 2022 | 3D CNN (Model-A) | 0 |  |  |  |  |
| [`2022-tang-tdsgcn`](2022-tang-tdsgcn.yaml) | method | Tang et al. | 2022 | TDSGCN | 0 |  |  |  |  |
| [`2022-uzun-cnn-pso-svm`](2022-uzun-cnn-pso-svm.yaml) | method | Uzun et al. | 2022 | CNN+PSO+SVM | 0 |  |  |  |  |
| [`2022-wang-of-pcanet-plus`](2022-wang-of-pcanet-plus.yaml) | method | Wang et al. | 2022 | OF-PCANet+ | 4 | 2 |  | 2 |  |
| [`2022-wei-uamrn`](2022-wei-uamrn.yaml) | method | Wei et al. | 2022 | UAMRN | 6 | 2 | 2 | 2 |  |
| [`2022-zhang-cdmer-benchmark`](2022-zhang-cdmer-benchmark.yaml) | comparative | Zhang et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-zhang-slstt`](2022-zhang-slstt.yaml) | method | Zhang et al. | 2022 | SLSTT | 26 | 8 | 8 | 6 | 4 |
| [`2022-zhou-feature-refinement`](2022-zhou-feature-refinement.yaml) | method | Zhou et al. | 2022 | FR | 13 | 4 | 3 | 4 | 2 |
| [`2023-choirina-klt-feature-tracking`](2023-choirina-klt-feature-tracking.yaml) | method | Choirina et al. | 2023 | KLT feature point tracking with MLP-Backpropagation and SVM | 0 |  |  |  |  |
| [`2023-indolia-convolution-patch-vit`](2023-indolia-convolution-patch-vit.yaml) | method | Indolia et al. | 2023 | Convolution patch based vision transformer | 0 |  |  |  |  |
| [`2023-li-4dme`](2023-li-4dme.yaml) | dataset | Li et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-li-ds-3dcnn`](2023-li-ds-3dcnn.yaml) | method | Li et al. | 2023 | DS-3DCNN | 12 |  | 6 | 6 |  |
| [`2023-mousavi-matlab-fmer`](2023-mousavi-matlab-fmer.yaml) | method | Mousavi | 2023 | MATLAB facial micro-expression recognition experiment on IKFDB | 0 |  |  |  |  |
| [`2023-nguyen-micron-bert`](2023-nguyen-micron-bert.yaml) | method | Nguyen et al. | 2023 | Micron-BERT | 10 | 4 | 2 | 2 | 2 |
| [`2023-pan-mfvan`](2023-pan-mfvan.yaml) | method | Pan et al. | 2023 | MFVAN | 10 | 2 | 2 | 4 | 2 |
| [`2023-perveen-multi-stream-cnn-stacking`](2023-perveen-multi-stream-cnn-stacking.yaml) | method | Perveen et al. | 2023 | Multi-stream deep CNN with stacking | 0 |  |  |  |  |
| [`2023-qi-dcbam-efficientnet`](2023-qi-dcbam-efficientnet.yaml) | method | Qi et al. | 2023 | DCBAM-EfficientNet | 0 |  |  |  |  |
| [`2023-razak-efficient-me`](2023-razak-efficient-me.yaml) | method | Razak and Sahran | 2023 | Efficient-ME | 0 |  |  |  |  |
| [`2023-verma-deep-insights`](2023-verma-deep-insights.yaml) | review | Verma et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-wei-cmnet`](2023-wei-cmnet.yaml) | method | Wei et al. | 2023 | CMNet | 6 | 2 | 2 | 2 |  |
| [`2023-wei-dere-grl`](2023-wei-dere-grl.yaml) | method | WEI et al. | 2023 | DeRe-GRL | 4 | 2 | 2 |  |  |
| [`2023-wu-facereader-recognition-system`](2023-wu-facereader-recognition-system.yaml) | method | Wu et al. | 2023 | FaceReader-based real-time microexpression recognition system | 0 |  |  |  |  |
| [`2023-xie-overview`](2023-xie-overview.yaml) | review | Xie et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-yang-madfn`](2023-yang-madfn.yaml) | method | Yang et al. | 2023 | MADFN | 0 |  |  |  |  |
| [`2023-zhao-overview`](2023-zhao-overview.yaml) | review | Zhao et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-zheng-hybrid-convlstm-vit`](2023-zheng-hybrid-convlstm-vit.yaml) | method | Zheng and Blasch | 2023 | Hybrid ConvLSTM and vision transformer with score fusion | 0 |  |  |  |  |
| [`2023-zhou-dual-atme`](2023-zhou-dual-atme.yaml) | method | Zhou et al. | 2023 | Dual-ATME | 11 | 3 | 3 | 3 | 2 |
| [`2024-bakiasi-dimensionality-reduction`](2024-bakiasi-dimensionality-reduction.yaml) | comparative | Bakiasi et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-gong-meta-mmfnet`](2024-gong-meta-mmfnet.yaml) | method | Gong et al. | 2024 | Meta-MMFNet | 2 | 1 |  | 1 |  |
| [`2024-hao-hsta`](2024-hao-hsta.yaml) | method | Hao et al. | 2024 | HSTA | 4 | 2 | 2 |  |  |
| [`2024-jin-multi-scale-3d-resnet`](2024-jin-multi-scale-3d-resnet.yaml) | method | Jin et al. | 2024 | multi-scale 3D residual CNN | 0 |  |  |  |  |
| [`2024-li-ma2mi`](2024-li-ma2mi.yaml) | method | Li et al. | 2024 | MA2MI | 4 | 2 | 2 |  |  |
| [`2024-li-moext`](2024-li-moext.yaml) | method | Li et al. | 2024 | MoExt | 8 |  | 4 | 2 | 2 |
| [`2024-varanka-data-leakage`](2024-varanka-data-leakage.yaml) | comparative | Varanka et al. | 2024 |  | 24 | 8 | 8 | 4 | 4 |
| [`2024-wang-htnet`](2024-wang-htnet.yaml) | method | Wang et al. | 2024 | HTNet | 8 | 2 | 2 | 2 | 2 |
| [`2024-wang-mcnet`](2024-wang-mcnet.yaml) | method | Wang et al. | 2024 | MCNet | 0 |  |  |  |  |
| [`2024-wang-mfe-net`](2024-wang-mfe-net.yaml) | method | Wang et al. | 2024 | MFE-Net | 12 | 6 | 2 | 2 | 2 |
| [`2024-wang-tft`](2024-wang-tft.yaml) | method | Wang et al. | 2024 | TFT | 8 | 2 | 2 | 2 | 2 |
| [`2024-wei-gts-gn`](2024-wei-gts-gn.yaml) | method | Wei et al. | 2024 | GTS-GN | 8 | 4 | 4 |  |  |
| [`2024-xie-dual-branch-cross-attention`](2024-xie-dual-branch-cross-attention.yaml) | method | Xie and Zhao | 2024 | Dual-Branch Cross-Attention Network | 0 |  |  |  |  |
| [`2024-xue-ast-svmnet`](2024-xue-ast-svmnet.yaml) | method | Xue et al. | 2024 | AST+SVMNet | 8 | 2 | 2 | 2 | 2 |
| [`2024-yang-fau-gcn`](2024-yang-fau-gcn.yaml) | method | Yang et al. | 2024 | FAU-GCN | 0 |  |  |  |  |
| [`2024-zhang-atm-gcn`](2024-zhang-atm-gcn.yaml) | method | Zhang et al. | 2024 | ATM-GCN | 6 | 2 | 2 |  | 2 |
| [`2024-zhang-depth-map-point-cloud`](2024-zhang-depth-map-point-cloud.yaml) | method | Zhang et al. | 2024 | PointNet++ on depth-map point clouds | 0 |  |  |  |  |
| [`2024-zhang-mcca-vnet`](2024-zhang-mcca-vnet.yaml) | method | Zhang et al. | 2024 | MCCA-VNet | 8 | 2 | 2 | 2 | 2 |
| [`2024-zhao-dfme`](2024-zhao-dfme.yaml) | dataset | Zhao et al. | 2024 |  | 0 |  |  |  |  |
| [`2025-ahmad-idsscnn-xgboost`](2025-ahmad-idsscnn-xgboost.yaml) | method | Ahmad et al. | 2025 | IDSSCNN-XgBoost | 0 |  |  |  |  |
| [`2025-fan-megc2025`](2025-fan-megc2025.yaml) | comparative | Fan et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-fu-famnet`](2025-fu-famnet.yaml) | method | Fu et al. | 2025 | FAMNet | 0 |  |  |  |  |
| [`2025-guo-prior-guided-video-regression`](2025-guo-prior-guided-video-regression.yaml) | method | Guo et al. | 2025 | Prior-guided video-level regression | 0 |  |  |  |  |
| [`2025-khor-ethnic-context-mer`](2025-khor-ethnic-context-mer.yaml) | method | Khor et al. | 2025 | Ethnically aware framework | 0 |  |  |  |  |
| [`2025-khuong-dianet`](2025-khuong-dianet.yaml) | method | Khuong et al. | 2025 | DIANet | 2 | 1 | 1 |  |  |
| [`2025-khuong-dual-phase-di-augmentation`](2025-khuong-dual-phase-di-augmentation.yaml) | method | Khuong et al. | 2025 | Dual-phase DI augmentation | 0 |  |  |  |  |
| [`2025-li-fed-psyau`](2025-li-fed-psyau.yaml) | method | Li et al. | 2025 | FED-PsyAU | 0 |  |  |  |  |
| [`2025-liu-ammsm`](2025-liu-ammsm.yaml) | method | Liu et al. | 2025 | AMMSM | 6 | 4 | 2 |  |  |
| [`2025-liu-mer-clip`](2025-liu-mer-clip.yaml) | method | Liu et al. | 2025 | MER-CLIP | 8 | 4 | 4 |  |  |
| [`2025-liu-mpt`](2025-liu-mpt.yaml) | method | Liu et al. | 2025 | MPT | 6 | 2 | 2 | 2 |  |
| [`2025-liu-prnet`](2025-liu-prnet.yaml) | method | Liu et al. | 2025 | PRNet | 0 |  |  |  |  |
| [`2025-man-midi-trdi-afn`](2025-man-midi-trdi-afn.yaml) | method | Man et al. | 2025 | MIDI + TRDI + AFN | 5 | 2 | 3 |  |  |
| [`2025-mao-merba`](2025-mao-merba.yaml) | method | Mao et al. | 2025 | MERba | 8 | 2 | 2 | 2 | 2 |
| [`2025-matharaarachchi-cmed`](2025-matharaarachchi-cmed.yaml) | dataset | Matharaarachchi et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-nguyen-fmanet`](2025-nguyen-fmanet.yaml) | method | Nguyen et al. | 2025 | FMANet | 24 | 12 | 12 |  |  |
| [`2025-nguyen-mesti-meganet`](2025-nguyen-mesti-meganet.yaml) | method | Nguyen et al. | 2025 | MESTI-MEGANet | 15 | 6 | 6 | 3 |  |
| [`2025-salagean-au-llm`](2025-salagean-au-llm.yaml) | method | Sălăgean et al. | 2025 | hybrid AU-LLM architecture | 0 |  |  |  |  |
| [`2025-shao-fdp`](2025-shao-fdp.yaml) | method | Shao et al. | 2025 | FDP | 8 | 4 | 4 |  |  |
| [`2025-shao-mol`](2025-shao-mol.yaml) | method | Shao et al. | 2025 | MOL | 13 | 4 | 4 | 3 | 2 |
| [`2025-shuai-review`](2025-shuai-review.yaml) | review | Shuai et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-talib-cabm-fmer`](2025-talib-cabm-fmer.yaml) | method | Talib et al. | 2025 | CABM-FMER | 0 |  |  |  |  |
| [`2025-talib-convat`](2025-talib-convat.yaml) | method | Talib et al. | 2025 | ConVAT | 0 |  |  |  |  |
| [`2025-wang-mobilevit-lda`](2025-wang-mobilevit-lda.yaml) | method | Wang et al. | 2025 | MobileViT-LDA | 3 | 1 | 2 |  |  |
| [`2025-wang-msmmt`](2025-wang-msmmt.yaml) | method | Wang et al. | 2025 | MSMMT | 14 | 4 | 4 | 4 | 2 |
| [`2025-zhang-ahmsa-net`](2025-zhang-ahmsa-net.yaml) | method | Zhang et al. | 2025 | AHMSA-Net | 8 | 2 | 2 | 2 | 2 |
| [`2025-zhang-causalnet`](2025-zhang-causalnet.yaml) | method | Zhang et al. | 2025 | CausalNet | 11 | 3 | 3 | 3 | 2 |
| [`2025-zhang-deft-llm`](2025-zhang-deft-llm.yaml) | method | Zhang et al. | 2025 | DEFT-LLM | 0 |  |  |  |  |
| [`2025-zhang-glfnet`](2025-zhang-glfnet.yaml) | method | Zhang et al. | 2025 | GLFNet | 11 | 3 | 3 | 3 | 2 |
| [`2025-zhao-m3enet`](2025-zhao-m3enet.yaml) | method | Zhao et al. | 2025 | M3ENet | 0 |  |  |  |  |
| [`2025-zhao-mellm`](2025-zhao-mellm.yaml) | method | Zhao et al. | 2025 | MELLM | 0 |  |  |  |  |
| [`2025-zhou-mer-augcn`](2025-zhou-mer-augcn.yaml) | method | Zhou et al. | 2025 | MER-auGCN | 0 |  |  |  |  |
| [`2025-zhou-sr-mer-benchmark`](2025-zhou-sr-mer-benchmark.yaml) | comparative | Zhou et al. | 2025 |  | 21 | 7 | 7 | 7 |  |
| [`2025-zhu-ltr3o`](2025-zhu-ltr3o.yaml) | method | Zhu et al. | 2025 | LTR3O | 14 | 4 | 4 | 4 | 2 |
| [`2025-zou-temporal-state-transition`](2025-zou-temporal-state-transition.yaml) | method | Zou et al. | 2025 | temporal state transition architecture | 0 |  |  |  |  |
| [`2026-fan-megc2026`](2026-fan-megc2026.yaml) | comparative | Fan et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-guo-me-tst-plus`](2026-guo-me-tst-plus.yaml) | method | Guo et al. | 2026 | ME-TST+ | 0 |  |  |  |  |
| [`2026-he-m2e`](2026-he-m2e.yaml) | method | He et al. | 2026 | M2E | 16 | 4 | 4 | 4 | 4 |
| [`2026-hu-medn`](2026-hu-medn.yaml) | method | Hu et al. | 2026 | MEDN | 4 | 2 | 2 |  |  |
| [`2026-khuong-combined-optical-flow`](2026-khuong-combined-optical-flow.yaml) | method | Khuong et al. | 2026 | Combined Optical Flow (COF) | 0 |  |  |  |  |
| [`2026-lai-imer`](2026-lai-imer.yaml) | comparative | Lai et al. | 2026 |  | 9 | 9 |  |  |  |
| [`2026-li-cder-sme`](2026-li-cder-sme.yaml) | dataset | Li et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-li-lightmannet`](2026-li-lightmannet.yaml) | method | Li et al. | 2026 | LightmanNet | 0 |  |  |  |  |
| [`2026-liu-gamdss`](2026-liu-gamdss.yaml) | method | Liu et al. | 2026 | GAMDSS | 24 | 12 | 12 |  |  |
| [`2026-liu-tsfmicro`](2026-liu-tsfmicro.yaml) | method | Liu et al. | 2026 | TSFmicro | 8 | 4 | 4 |  |  |
| [`2026-ma-mmme`](2026-ma-mmme.yaml) | dataset | Ma et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-ma-mpfnet`](2026-ma-mpfnet.yaml) | method | Ma et al. | 2026 | MPFNet | 28 | 8 | 8 | 8 | 4 |
| [`2026-nguyen-microattnet`](2026-nguyen-microattnet.yaml) | method | Nguyen et al. | 2026 | Triple-stream MicroAttNet | 0 |  |  |  |  |
| [`2026-sharma-stag`](2026-sharma-stag.yaml) | method | Sharma et al. | 2026 | STAG | 0 |  |  |  |  |
| [`2026-wang-epir`](2026-wang-epir.yaml) | method | Wang et al. | 2026 | EPIR | 14 | 4 | 4 | 4 | 2 |
| [`2026-wang-tricome`](2026-wang-tricome.yaml) | dataset | Wang et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-wei-micro-au-clip`](2026-wei-micro-au-clip.yaml) | method | Wei et al. | 2026 | Micro-AU CLIP | 0 |  |  |  |  |
| [`2026-wu-facesleuth-r`](2026-wu-facesleuth-r.yaml) | method | Wu et al. | 2026 | FaceSleuth-R | 6 | 2 | 2 | 2 |  |
| [`2026-zhang-dbfem-caffm`](2026-zhang-dbfem-caffm.yaml) | method | Zhang et al. | 2026 | DBFEM+CAFFM | 0 |  |  |  |  |
| [`2026-zhang-flowreasoning`](2026-zhang-flowreasoning.yaml) | method | Zhang et al. | 2026 | FlowReasoning | 8 | 2 | 2 | 2 | 2 |
| [`2026-zhang-me-physiological`](2026-zhang-me-physiological.yaml) | method | Zhang et al. | 2026 | Multimodal learning framework combining ME and PS | 0 |  |  |  |  |
| [`2026-zheng-sac2-net`](2026-zheng-sac2-net.yaml) | method | Zheng et al. | 2026 | SAC2-Net | 12 | 4 | 4 | 2 | 2 |
| [`2027-zhu-skd-tstsan`](2027-zhu-skd-tstsan.yaml) | method | Zhu et al. | 2027 | SKD-TSTSAN | 10 | 4 | 2 | 2 | 2 |

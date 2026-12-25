# Facial expression recognition

Papers on facial expression recognition, where a model names the expression class (basic emotions and neutral) of a face image or clip, and the results they report: 217 works (185 method papers, 17 comparative studies, 6 dataset papers, 9 reviews) and 348 values (121 on RAF-DB, 122 on AffectNet, 57 on FER2013, 48 on FERPlus). 95 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Four test sets are recorded, all with `accuracy`, the share of the test images whose predicted class is the label (overall accuracy), in percent.

1. `RAF-DB`: the test set of the basic expression subset (3,068 images, 7 classes).
2. `AffectNet`: the validation set, which papers use as test set, with 7 classes or with 8 (contempt added).
3. `FER2013`: the test set of the challenge (7 classes). When a paper does not say whether it is the private or the public test set, `protocol_stated` says so.
4. `FERPlus`: FER-2013 images with the crowd-sourced labels (8 classes).

The first words of `protocol_stated` give the number of classes: `7 classes.`, `8 classes.` or `Number of classes not stated.`. Values with 7 and with 8 classes on AffectNet are not comparable.

Not recorded: CK+, JAFFE, MMI, Oulu-CASIA, SFEW, AFEW, DFEW, FERV39k, Aff-Wild2 and other datasets, the mean of the class accuracies, F1, values per class, cross-dataset and zero-shot values, values obtained with a part of the training labels (semi-supervised settings), values with synthetic label noise or occlusion, values on a split made by the authors, and ablation rows. A method paper has the values of its final models only; when it has several (backbones, pretraining), each result names its model in `method`. Micro-expression recognition, action unit detection, valence and arousal estimation and pain estimation are other tasks.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-25) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | RAF-DB | AffectNet | FER2013 | FERPlus |
|---|---|---|---|---|---|---|---|---|---|
| [`2013-ghimire-geometric-features-adaboost-svm`](2013-ghimire-geometric-features-adaboost-svm.yaml) | method | Ghimire and Lee | 2013 | geometric features with multi-class AdaBoost and SVM | 0 |  |  |  |  |
| [`2014-liu-bdbn`](2014-liu-bdbn.yaml) | method | Liu et al. | 2014 | BDBN | 0 |  |  |  |  |
| [`2014-liu-stm-explet`](2014-liu-stm-explet.yaml) | method | Liu et al. | 2014 | STM-ExpLet | 0 |  |  |  |  |
| [`2015-goodfellow-fer2013`](2015-goodfellow-fer2013.yaml) | comparative | Goodfellow et al. | 2015 |  | 4 |  |  | 4 |  |
| [`2015-happy-salient-facial-patches`](2015-happy-salient-facial-patches.yaml) | method | Happy and Routray | 2015 | salient facial patches | 0 |  |  |  |  |
| [`2016-barsoum-ferplus`](2016-barsoum-ferplus.yaml) | dataset | Barsoum et al. | 2016 |  | 4 |  |  |  | 4 |
| [`2016-mollahosseini-inception-cnn`](2016-mollahosseini-inception-cnn.yaml) | method | Mollahosseini et al. | 2016 | deep neural network with Inception layers | 0 |  |  |  |  |
| [`2016-pramerdorfer-cnn-comparison`](2016-pramerdorfer-cnn-comparison.yaml) | comparative | Pramerdorfer and Kampel | 2016 |  | 4 |  |  | 4 |  |
| [`2016-zhao-ppdn`](2016-zhao-ppdn.yaml) | method | Zhao et al. | 2016 | PPDN | 0 |  |  |  |  |
| [`2018-acharya-covariance-pooling`](2018-acharya-covariance-pooling.yaml) | method | Acharya et al. | 2018 | covariance pooling | 1 | 1 |  |  |  |
| [`2018-cai-il-cnn`](2018-cai-il-cnn.yaml) | method | Cai et al. | 2018 | IL-CNN | 0 |  |  |  |  |
| [`2018-jeong-hierarchical-wrf`](2018-jeong-hierarchical-wrf.yaml) | method | Jeong and Ko | 2018 | hierarchical WRF | 0 |  |  |  |  |
| [`2018-ko-review`](2018-ko-review.yaml) | review | Ko | 2018 |  | 0 |  |  |  |  |
| [`2018-yang-derl`](2018-yang-derl.yaml) | method | Yang et al. | 2018 | DeRL | 0 |  |  |  |  |
| [`2018-zhang-dcn-ap`](2018-zhang-dcn-ap.yaml) | method | Zhang et al. | 2018 | DCN+AP | 0 |  |  |  |  |
| [`2018-zhang-joint-pose-gan`](2018-zhang-joint-pose-gan.yaml) | method | Zhang et al. | 2018 | GAN-based joint pose and expression model | 0 |  |  |  |  |
| [`2019-ahmed-cnn-data-augmentation`](2019-ahmed-cnn-data-augmentation.yaml) | method | Ahmed et al. | 2019 | CNN with data augmentation | 0 |  |  |  |  |
| [`2019-bendjillali-dwt-cnn`](2019-bendjillali-dwt-cnn.yaml) | method | Bendjillali et al. | 2019 | DWT and deep CNN | 0 |  |  |  |  |
| [`2019-canedo-systematic-review`](2019-canedo-systematic-review.yaml) | review | Canedo and Neves | 2019 |  | 0 |  |  |  |  |
| [`2019-chen-fmpn`](2019-chen-fmpn.yaml) | method | Chen et al. | 2019 | FMPN | 0 |  |  |  |  |
| [`2019-fernandez-feratt`](2019-fernandez-feratt.yaml) | method | Fernandez et al. | 2019 | FERAtt | 0 |  |  |  |  |
| [`2019-georgescu-cnns-bovw-local-svm`](2019-georgescu-cnns-bovw-local-svm.yaml) | method | Georgescu et al. | 2019 | CNNs and BOVW + local SVM | 8 |  | 4 | 2 | 2 |
| [`2019-kim-hierarchical-deep-network`](2019-kim-hierarchical-deep-network.yaml) | method | Kim et al. | 2019 | hierarchical deep neural network | 0 |  |  |  |  |
| [`2019-meng-fan`](2019-meng-fan.yaml) | method | Meng et al. | 2019 | FAN | 0 |  |  |  |  |
| [`2019-mollahosseini-affectnet`](2019-mollahosseini-affectnet.yaml) | dataset | Mollahosseini et al. | 2019 |  | 6 |  | 6 |  |  |
| [`2019-wang-2att-2mt`](2019-wang-2att-2mt.yaml) | method | Xiaohua et al. | 2019 | 2Att-2Mt | 1 |  | 1 |  |  |
| [`2019-zhang-hybrid-deep-learning`](2019-zhang-hybrid-deep-learning.yaml) | method | Zhang et al. | 2019 | hybrid deep learning model | 0 |  |  |  |  |
| [`2020-alreshidi-neighborhood-difference-features`](2020-alreshidi-neighborhood-difference-features.yaml) | method | Alreshidi and Ullah | 2020 | neighborhood difference features with random forest | 0 |  |  |  |  |
| [`2020-chen-ldl-alsg`](2020-chen-ldl-alsg.yaml) | method | Chen et al. | 2020 | LDL-ALSG | 2 | 1 | 1 |  |  |
| [`2020-ding-oadn`](2020-ding-oadn.yaml) | method | Ding et al. | 2020 | OADN | 4 | 2 | 2 |  |  |
| [`2020-gan-multiple-attention-network`](2020-gan-multiple-attention-network.yaml) | method | Gan et al. | 2020 | multiple attention network | 1 | 1 |  |  |  |
| [`2020-jeong-djstn`](2020-jeong-djstn.yaml) | method | Jeong et al. | 2020 | DJSTN | 0 |  |  |  |  |
| [`2020-kusuma-vgg-16-gap`](2020-kusuma-vgg-16-gap.yaml) | method | Kusuma et al. | 2020 | VGG-16 + GAP | 1 |  |  | 1 |  |
| [`2020-vo-psr`](2020-vo-psr.yaml) | method | Vo et al. | 2020 | PSR | 4 | 1 | 2 |  | 1 |
| [`2020-wang-ls-relu`](2020-wang-ls-relu.yaml) | method | Wang et al. | 2020 | LS-ReLu | 0 |  |  |  |  |
| [`2020-wang-ran`](2020-wang-ran.yaml) | method | Wang et al. | 2020 | RAN | 5 | 1 | 2 |  | 2 |
| [`2020-wang-scn`](2020-wang-scn.yaml) | method | Wang et al. | 2020 | SCN | 4 | 2 |  |  | 2 |
| [`2020-xu-bias-fairness`](2020-xu-bias-fairness.yaml) | comparative | Xu et al. | 2020 |  | 0 |  |  |  |  |
| [`2021-akhand-transfer-learning-dcnn`](2021-akhand-transfer-learning-dcnn.yaml) | method | Akhand et al. | 2021 | DCNN with transfer learning | 0 |  |  |  |  |
| [`2021-aouayeb-vit-se`](2021-aouayeb-vit-se.yaml) | method | Aouayeb et al. | 2021 | ViT+SE | 1 | 1 |  |  |  |
| [`2021-cai-if-gan`](2021-cai-if-gan.yaml) | method | Cai et al. | 2021 | IF-GAN | 1 | 1 |  |  |  |
| [`2021-chen-auc-fer`](2021-chen-auc-fer.yaml) | method | Chen and Joo | 2021 | AUC-FER | 0 |  |  |  |  |
| [`2021-gera-scan-cci`](2021-gera-scan-cci.yaml) | method | Gera and Balasubramanian | 2021 | SCAN-CCI | 4 | 1 | 2 |  | 1 |
| [`2021-khaireddin-vggnet`](2021-khaireddin-vggnet.yaml) | method | Khaireddin and Chen | 2021 | VGGNet | 1 |  |  | 1 |  |
| [`2021-kim-fit-machine`](2021-kim-fit-machine.yaml) | method | Kim et al. | 2021 | FIT machine | 0 |  |  |  |  |
| [`2021-kuntzler-commercial-fer-comparison`](2021-kuntzler-commercial-fer-comparison.yaml) | comparative | Küntzler et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-li-mvt`](2021-li-mvt.yaml) | method | Li et al. | 2021 | MVT | 4 | 1 | 2 |  | 1 |
| [`2021-minaee-deep-emotion`](2021-minaee-deep-emotion.yaml) | method | Minaee et al. | 2021 | Deep-Emotion | 1 |  |  | 1 |  |
| [`2021-pham-residual-masking-network`](2021-pham-residual-masking-network.yaml) | method | Pham et al. | 2021 | Residual Masking Network | 2 |  |  | 2 |  |
| [`2021-ruan-fdrl`](2021-ruan-fdrl.yaml) | method | Ruan et al. | 2021 | FDRL | 1 | 1 |  |  |  |
| [`2021-she-dmue`](2021-she-dmue.yaml) | method | She et al. | 2021 | DMUE | 7 | 3 | 2 |  | 2 |
| [`2021-shi-mbcc-cnn`](2021-shi-mbcc-cnn.yaml) | method | Shi et al. | 2021 | MBCC-CNN | 3 | 1 |  | 1 | 1 |
| [`2021-yang-au-edge`](2021-yang-au-edge.yaml) | method | Yang et al. | 2021 | action unit based expression recognition | 0 |  |  |  |  |
| [`2022-alsharekh-lightweight-cnn`](2022-alsharekh-lightweight-cnn.yaml) | method | Alsharekh | 2022 | lightweight four-layer CNN | 0 |  |  |  |  |
| [`2022-borgalli-custom-cnn`](2022-borgalli-custom-cnn.yaml) | method | Borgalli and Surve | 2022 | custom CNN | 0 |  |  |  |  |
| [`2022-chaudhari-vitfer`](2022-chaudhari-vitfer.yaml) | method | Chaudhari et al. | 2022 | ViTFER | 1 |  | 1 |  |  |
| [`2022-chen-agra`](2022-chen-agra.yaml) | method | Chen et al. | 2022 | Adversarial Graph Representation Adaptation (AGRA) | 0 |  |  |  |  |
| [`2022-dukic-inception-resnet-ensemble`](2022-dukic-inception-resnet-ensemble.yaml) | method | Dukić and Krzic | 2022 | Inception-v3 and ResNet-34 ensemble | 0 |  |  |  |  |
| [`2022-fakhar-smart-classroom-cnn`](2022-fakhar-smart-classroom-cnn.yaml) | method | Fakhar et al. | 2022 | HOG and CNN classroom emotion recognition system | 0 |  |  |  |  |
| [`2022-fard-ad-corre`](2022-fard-ad-corre.yaml) | method | Fard and Mahoor | 2022 | Ad-Corre | 2 | 1 | 1 |  |  |
| [`2022-haghpanah-landmark-mlp`](2022-haghpanah-landmark-mlp.yaml) | method | Haghpanah et al. | 2022 | MLP on facial landmark and texture features | 0 |  |  |  |  |
| [`2022-hou-vgg16-ecanet`](2022-hou-vgg16-ecanet.yaml) | method | Hou et al. | 2022 | VGG16 network with ECANet | 1 |  |  | 1 |  |
| [`2022-jiang-ipd-fer`](2022-jiang-ipd-fer.yaml) | method | Jiang and Deng | 2022 | IPD-FER | 3 | 1 | 1 |  | 1 |
| [`2022-khan-fer-review`](2022-khan-fer-review.yaml) | review | Khan | 2022 |  | 0 |  |  |  |  |
| [`2022-kim-hybrid-cnn-svm`](2022-kim-hybrid-cnn-svm.yaml) | method | Kim et al. | 2022 | hybrid CNN and SVM model | 0 |  |  |  |  |
| [`2022-kim-squeeze-vit`](2022-kim-squeeze-vit.yaml) | method | Kim et al. | 2022 | Squeeze ViT | 1 | 1 |  |  |  |
| [`2022-kim-swin-transformer`](2022-kim-swin-transformer.yaml) | method | Kim et al. | 2022 | Swin transformer three-stream network | 0 |  |  |  |  |
| [`2022-kumar-unet-alexnet`](2022-kumar-unet-alexnet.yaml) | method | Kumar et al. | 2022 | U-Net face detection with AlexNet classification | 0 |  |  |  |  |
| [`2022-li-ada-cm`](2022-li-ada-cm.yaml) | method | Li et al. | 2022 | Ada-CM | 0 |  |  |  |  |
| [`2022-li-nr-dfernet`](2022-li-nr-dfernet.yaml) | method | Li et al. | 2022 | NR-DFERNet | 0 |  |  |  |  |
| [`2022-li-survey`](2022-li-survey.yaml) | review | Li and Deng | 2022 |  | 0 |  |  |  |  |
| [`2022-liu-amp-net`](2022-liu-amp-net.yaml) | method | Liu et al. | 2022 | AMP-Net | 6 | 2 | 4 |  |  |
| [`2022-ma-stt`](2022-ma-stt.yaml) | method | Ma et al. | 2022 | STT | 0 |  |  |  |  |
| [`2022-pascual-light-fer`](2022-pascual-light-fer.yaml) | method | Pascual et al. | 2022 | Light-FER | 1 |  |  | 1 |  |
| [`2022-pecoraro-lhc-net`](2022-pecoraro-lhc-net.yaml) | method | Pecoraro et al. | 2022 | LHC-Net | 4 |  |  | 4 |  |
| [`2022-poux-optical-flow-reconstruction`](2022-poux-optical-flow-reconstruction.yaml) | method | Poux et al. | 2022 | auto-encoder optical flow reconstruction | 0 |  |  |  |  |
| [`2022-psaroudakis-mixaugment`](2022-psaroudakis-mixaugment.yaml) | method | Psaroudakis and Kollias | 2022 | MixAugment | 1 | 1 |  |  |  |
| [`2022-rajasimman-rfer-eadl`](2022-rajasimman-rfer-eadl.yaml) | method | Rajasimman et al. | 2022 | RFER-EADL | 0 |  |  |  |  |
| [`2022-ruan-addl`](2022-ruan-addl.yaml) | method | Ruan et al. | 2022 | ADDL | 2 | 1 | 1 |  |  |
| [`2022-tsalera-handcrafted-vs-cnn-features`](2022-tsalera-handcrafted-vs-cnn-features.yaml) | comparative | Tsalera et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-wang-ferv39k`](2022-wang-ferv39k.yaml) | dataset | Wang et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-xue-cfc-sp`](2022-xue-cfc-sp.yaml) | method | Xue et al. | 2022 | CFC-SP | 0 |  |  |  |  |
| [`2022-zeng-face2exp`](2022-zeng-face2exp.yaml) | method | Zeng et al. | 2022 | Meta-Face2Exp | 0 |  |  |  |  |
| [`2022-zhang-eac`](2022-zhang-eac.yaml) | method | Zhang et al. | 2022 | Erasing Attention Consistency (EAC) | 3 | 1 | 1 |  | 1 |
| [`2022-zhu-cascade-attention`](2022-zhu-cascade-attention.yaml) | method | Zhu et al. | 2022 | cascade attention-based facial expression recognition network | 1 | 1 |  |  |  |
| [`2022-zou-egs-net`](2022-zou-egs-net.yaml) | method | Zou et al. | 2022 | EGS-Net | 0 |  |  |  |  |
| [`2023-ahmad-ssae-fer`](2023-ahmad-ssae-fer.yaml) | method | Ahmad et al. | 2023 | SSAE-FER | 0 |  |  |  |  |
| [`2023-aleisa-hgso-dlfer`](2023-aleisa-hgso-dlfer.yaml) | method | AlEisa et al. | 2023 | HGSO-DLFER | 0 |  |  |  |  |
| [`2023-alhussan-ferm`](2023-alhussan-ferm.yaml) | method | Alhussan et al. | 2023 | FERM | 0 |  |  |  |  |
| [`2023-alonazi-afer-poadcnn`](2023-alonazi-afer-poadcnn.yaml) | method | Alonazi et al. | 2023 | AFER-POADCNN | 0 |  |  |  |  |
| [`2023-aly-improved-resnet-50`](2023-aly-improved-resnet-50.yaml) | method | Aly et al. | 2023 | Improved ResNet-50 with CBAM | 2 | 1 |  | 1 |  |
| [`2023-arnaud-thin`](2023-arnaud-thin.yaml) | method | Arnaud et al. | 2023 | THIN | 2 | 1 | 1 |  |  |
| [`2023-barchid-spiking-fer`](2023-barchid-spiking-fer.yaml) | method | Barchid et al. | 2023 | Spiking-FER | 0 |  |  |  |  |
| [`2023-berlincioni-nefer`](2023-berlincioni-nefer.yaml) | dataset | Berlincioni et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-bobojanov-vit-comparison`](2023-bobojanov-vit-comparison.yaml) | comparative | Bobojanov et al. | 2023 |  | 26 | 13 |  | 13 |  |
| [`2023-boudouri-emonext`](2023-boudouri-emonext.yaml) | method | Boudouri and Bohi | 2023 | EmoNeXt | 5 |  |  | 5 |  |
| [`2023-cai-pat-cnn`](2023-cai-pat-cnn.yaml) | method | Cai et al. | 2023 | PAT-CNN | 2 | 2 |  |  |  |
| [`2023-chaudhari-inter-modality-attention`](2023-chaudhari-inter-modality-attention.yaml) | method | Chaudhari et al. | 2023 | inter-modality attention transformer | 0 |  |  |  |  |
| [`2023-cheong-counterfactual-fairness`](2023-cheong-counterfactual-fairness.yaml) | method | Cheong et al. | 2023 | Counterfactual fairness bias mitigation (pre-processing, in-processing, post-processing, combined) | 0 |  |  |  |  |
| [`2023-deng-enas-fernet`](2023-deng-enas-fernet.yaml) | method | Deng et al. | 2023 | ENAS-FERNet | 4 | 2 | 2 |  |  |
| [`2023-dirik-anfispso`](2023-dirik-anfispso.yaml) | method | Dirik | 2023 | ANFISPSO | 0 |  |  |  |  |
| [`2023-dominguez-catena-gender-stereotyping`](2023-dominguez-catena-gender-stereotyping.yaml) | comparative | Dominguez-Catena et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-echoukairi-cnn-vgg16-resnet50`](2023-echoukairi-cnn-vgg16-resnet50.yaml) | method | Echoukairi et al. | 2023 | CNN, VGG-16 and ResNet50 transfer learning | 2 |  |  | 2 |  |
| [`2023-fang-education-review`](2023-fang-education-review.yaml) | review | Fang et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-fang-rethink-self-ssl`](2023-fang-rethink-self-ssl.yaml) | method | Fang et al. | 2023 | Rethink-Self-SSL | 0 |  |  |  |  |
| [`2023-feng-fst-mwos`](2023-feng-fst-mwos.yaml) | method | Feng et al. | 2023 | FST-MWOS | 3 | 1 | 1 |  | 1 |
| [`2023-gera-dnfer`](2023-gera-dnfer.yaml) | method | Gera et al. | 2023 | DNFER | 4 | 1 | 2 |  | 1 |
| [`2023-he-multi-branch-attention-cnn`](2023-he-multi-branch-attention-cnn.yaml) | method | He | 2023 | Multi-branch attention CNN | 2 |  |  | 1 | 1 |
| [`2023-kalyta-geometric-hyperplane`](2023-kalyta-geometric-hyperplane.yaml) | method | Kalyta et al. | 2023 | geometric interpretation of facial areas with hyperplane classification | 0 |  |  |  |  |
| [`2023-kim-g2cn`](2023-kim-g2cn.yaml) | method | Kim et al. | 2023 | G2CN | 2 | 1 | 1 |  |  |
| [`2023-le-ldlva`](2023-le-ldlva.yaml) | method | Le et al. | 2023 | LDLVA | 4 | 2 | 2 |  |  |
| [`2023-lee-latent-ofer`](2023-lee-latent-ofer.yaml) | method | Lee et al. | 2023 | Latent-OFER | 2 | 1 | 1 |  |  |
| [`2023-li-gca-ial`](2023-li-gca-ial.yaml) | method | Li et al. | 2023 | GCA+IAL | 0 |  |  |  |  |
| [`2023-liao-rcl-net`](2023-liao-rcl-net.yaml) | method | Liao et al. | 2023 | RCL-Net | 3 | 1 |  | 1 | 1 |
| [`2023-liu-est`](2023-liu-est.yaml) | method | Liu et al. | 2023 | Expression snippet Transformer (EST) | 0 |  |  |  |  |
| [`2023-ma-logo-former`](2023-ma-logo-former.yaml) | method | Ma et al. | 2023 | LOGO-Former | 0 |  |  |  |  |
| [`2023-ma-vtff`](2023-ma-vtff.yaml) | method | Ma et al. | 2023 | VTFF | 2 | 1 |  |  | 1 |
| [`2023-punuri-efficientnet-xgboost`](2023-punuri-efficientnet-xgboost.yaml) | method | Punuri et al. | 2023 | EfficientNet-XGBoost | 0 |  |  |  |  |
| [`2023-shahzad-cnn-features`](2023-shahzad-cnn-features.yaml) | method | Shahzad et al. | 2023 | AlexNet and VGG-16 features with SVM and ensemble classifiers | 0 |  |  |  |  |
| [`2023-sharmili-ewoisn-fer`](2023-sharmili-ewoisn-fer.yaml) | method | Sharmili et al. | 2023 | EWOISN-FER | 0 |  |  |  |  |
| [`2023-stoychev-model-compression`](2023-stoychev-model-compression.yaml) | comparative | Stoychev and Gunes | 2023 |  | 1 | 1 |  |  |  |
| [`2023-subudhiray-knn`](2023-subudhiray-knn.yaml) | method | Subudhiray et al. | 2023 | kNN with HOG, LBP and Gabor features | 0 |  |  |  |  |
| [`2023-sun-mae-dfer`](2023-sun-mae-dfer.yaml) | method | Sun et al. | 2023 | MAE-DFER | 0 |  |  |  |  |
| [`2023-wadhawan-part-based-ensemble`](2023-wadhawan-part-based-ensemble.yaml) | method | Wadhawan and Gandhi | 2023 | Part-based Ensemble Transfer Learning network | 0 |  |  |  |  |
| [`2023-wang-m3dfel`](2023-wang-m3dfel.yaml) | method | Wang et al. | 2023 | M3DFEL | 0 |  |  |  |  |
| [`2023-wen-dan`](2023-wen-dan.yaml) | method | Wen et al. | 2023 | DAN | 3 | 1 | 2 |  |  |
| [`2023-wu-la-net`](2023-wu-la-net.yaml) | method | Wu and Cui | 2023 | LA-Net | 10 | 3 | 5 |  | 2 |
| [`2023-xue-apvit`](2023-xue-apvit.yaml) | method | Xue et al. | 2023 | APViT | 3 | 1 | 1 |  | 1 |
| [`2023-yu-ssl-dtm`](2023-yu-ssl-dtm.yaml) | method | Yu et al. | 2023 | SSL + DTM | 0 |  |  |  |  |
| [`2023-zhang-ddamfn`](2023-zhang-ddamfn.yaml) | method | Zhang et al. | 2023 | DDAMFN | 4 | 1 | 2 |  | 1 |
| [`2023-zhang-mobilenet-v2-vr`](2023-zhang-mobilenet-v2-vr.yaml) | method | Zhang et al. | 2023 | MobileNet V2 VR facial expression recognition system | 0 |  |  |  |  |
| [`2023-zhang-rac-rsl`](2023-zhang-rac-rsl.yaml) | method | Zhang et al. | 2023 | re-balanced attention consistency and re-balanced smooth labels | 6 | 4 | 2 |  |  |
| [`2023-zhao-dfer-clip`](2023-zhao-dfer-clip.yaml) | method | Zhao and Patras | 2023 | DFER-CLIP | 0 |  |  |  |  |
| [`2023-zheng-poster`](2023-zheng-poster.yaml) | method | Zheng et al. | 2023 | POSTER | 4 | 1 | 2 |  | 1 |
| [`2024-ballesteros-resnet-emotion-classifier`](2024-ballesteros-resnet-emotion-classifier.yaml) | method | Ballesteros et al. | 2024 | ResNet-based emotion classifier | 0 |  |  |  |  |
| [`2024-bie-swin-fer`](2024-bie-swin-fer.yaml) | method | Bie et al. | 2024 | Swin-Fer | 1 |  | 1 |  |  |
| [`2024-chowdhury-histogram-vgg`](2024-chowdhury-histogram-vgg.yaml) | method | Chowdhury et al. | 2024 | Histogram + Pre-trained VGG | 0 |  |  |  |  |
| [`2024-dominguez-catena-bias-metrics`](2024-dominguez-catena-bias-metrics.yaml) | comparative | Dominguez-Catena et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-ezati-lanmsff`](2024-ezati-lanmsff.yaml) | method | Ezati et al. | 2024 | LANMSFF | 2 |  |  | 1 | 1 |
| [`2024-foteinopoulou-emoclip`](2024-foteinopoulou-emoclip.yaml) | method | Foteinopoulou and Patras | 2024 | EmoCLIP | 0 |  |  |  |  |
| [`2024-gao-aglrls`](2024-gao-aglrls.yaml) | method | Gao et al. | 2024 | AGLRLS | 0 |  |  |  |  |
| [`2024-gaya-morey-fer-explainability`](2024-gaya-morey-fer-explainability.yaml) | comparative | Gaya-Morey et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-gursesli-clcm`](2024-gursesli-clcm.yaml) | method | Gursesli et al. | 2024 | CLCM | 3 | 1 | 1 | 1 |  |
| [`2024-haq-mobilenet-v1`](2024-haq-mobilenet-v1.yaml) | method | Haq et al. | 2024 | MobileNet-V1 | 0 |  |  |  |  |
| [`2024-hebri-knn-lstm`](2024-hebri-knn-lstm.yaml) | method | Hebri et al. | 2024 | KNN and LSTM with LBP features | 0 |  |  |  |  |
| [`2024-heidari-diversified-features`](2024-heidari-diversified-features.yaml) | method | Heidari and Iosifidis | 2024 | Diversified feature learning (ESR and MA-Net) | 9 | 3 | 3 |  | 3 |
| [`2024-hossain-eqcnn`](2024-hossain-eqcnn.yaml) | method | Hossain et al. | 2024 | EQCNN | 0 |  |  |  |  |
| [`2024-kassab-gcf`](2024-kassab-gcf.yaml) | method | Kassab et al. | 2024 | GCF | 0 |  |  |  |  |
| [`2024-kawamura-midas`](2024-kawamura-midas.yaml) | method | Kawamura et al. | 2024 | MIDAS | 0 |  |  |  |  |
| [`2024-kim-cvgg-19`](2024-kim-cvgg-19.yaml) | method | Kim et al. | 2024 | CVGG-19 | 1 | 1 |  |  |  |
| [`2024-kopalidis-survey`](2024-kopalidis-survey.yaml) | review | Kopalidis et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-lawpanom-hoe-cnn`](2024-lawpanom-hoe-cnn.yaml) | method | Lawpanom et al. | 2024 | HoE-CNN | 2 |  |  | 2 |  |
| [`2024-li-cliper`](2024-li-cliper.yaml) | method | Li et al. | 2024 | CLIPER | 3 | 1 | 2 |  |  |
| [`2024-li-hybrid-vit-patch-dropping`](2024-li-hybrid-vit-patch-dropping.yaml) | method | Li et al. | 2024 | Hybrid vision transformer with IEMA and patch dropping | 2 | 1 |  | 1 |  |
| [`2024-liu-ada-df`](2024-liu-ada-df.yaml) | method | Liu et al. | 2024 | Ada-DF | 4 | 2 | 2 |  |  |
| [`2024-liu-hesp`](2024-liu-hesp.yaml) | method | Liu et al. | 2024 | HESP | 0 |  |  |  |  |
| [`2024-liu-mtac`](2024-liu-mtac.yaml) | method | Liu et al. | 2024 | MTAC | 6 | 2 | 4 |  |  |
| [`2024-nguyen-fusion-mae-face`](2024-nguyen-fusion-mae-face.yaml) | method | Nguyen et al. | 2024 | Fusion MAE-Face | 0 |  |  |  |  |
| [`2024-ngwe-patt-lite`](2024-ngwe-patt-lite.yaml) | method | Ngwe et al. | 2024 | PAtt-Lite | 3 | 1 |  | 1 | 1 |
| [`2024-ortmann-emohevrdb`](2024-ortmann-emohevrdb.yaml) | dataset | Ortmann et al. | 2024 |  | 1 |  | 1 |  |  |
| [`2024-pordoy-mftl`](2024-pordoy-mftl.yaml) | method | Pordoy et al. | 2024 | Multi-Frame Transfer Learning (MFTL) | 0 |  |  |  |  |
| [`2024-roy-resemotenet-augmentation`](2024-roy-resemotenet-augmentation.yaml) | method | Roy et al. | 2024 | ResEmoteNet with diffusion-based data augmentation | 2 | 1 |  | 1 |  |
| [`2024-savchenko-hsemotion`](2024-savchenko-hsemotion.yaml) | method | Savchenko | 2024 | HSEmotion pipeline | 0 |  |  |  |  |
| [`2024-tao-a3lign-dfer`](2024-tao-a3lign-dfer.yaml) | method | Tao et al. | 2024 | A3lign-DFER | 0 |  |  |  |  |
| [`2024-tian-hla-vit`](2024-tian-hla-vit.yaml) | method | Tian et al. | 2024 | HLA-ViT | 3 | 1 | 1 |  | 1 |
| [`2024-tutuianu-btfer`](2024-tutuianu-btfer.yaml) | comparative | Tutuianu et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-verma-crip`](2024-verma-crip.yaml) | method | Verma and Vipparthi | 2024 | CRIP | 1 |  |  | 1 |  |
| [`2024-waldner-arcface-pairwise`](2024-waldner-arcface-pairwise.yaml) | method | Waldner and Mitra | 2024 | ArcFace fine-tuned with pairwise discernment | 2 |  | 2 |  |  |
| [`2024-wang-msstnet`](2024-wang-msstnet.yaml) | method | Wang et al. | 2024 | MSSTNet | 0 |  |  |  |  |
| [`2024-wang-survey`](2024-wang-survey.yaml) | review | Wang et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-xiong-cot-adaptivevit`](2024-xiong-cot-adaptivevit.yaml) | method | Xiong et al. | 2024 | CoT_AdaptiveViT | 2 | 1 |  |  | 1 |
| [`2024-yang-la-cmfer`](2024-yang-la-cmfer.yaml) | method | Yang et al. | 2024 | LA-CMFER | 0 |  |  |  |  |
| [`2024-yang-mul-dml`](2024-yang-mul-dml.yaml) | method | Yang et al. | 2024 | Mul-DML | 1 | 1 |  |  |  |
| [`2024-yu-mixcut`](2024-yu-mixcut.yaml) | method | Yu et al. | 2024 | MixCut | 2 | 1 |  |  | 1 |
| [`2024-yu-semi-supervised-temporal`](2024-yu-semi-supervised-temporal.yaml) | method | Yu et al. | 2024 | semi-supervised pre-training with a temporal encoder | 0 |  |  |  |  |
| [`2024-zhang-noisy-label-open-set`](2024-zhang-noisy-label-open-set.yaml) | method | Zhang et al. | 2024 | noisy label detection with attention map consistency and cycle training | 0 |  |  |  |  |
| [`2025-cabacas-maso-ddamfn`](2025-cabacas-maso-ddamfn.yaml) | method | Cabacas-Maso et al. | 2025 | Multitask DDAMFN | 0 |  |  |  |  |
| [`2025-chen-s2d`](2025-chen-s2d.yaml) | method | Chen et al. | 2025 | S2D | 8 | 2 | 4 |  | 2 |
| [`2025-cui-hdf`](2025-cui-hdf.yaml) | method | Cui et al. | 2025 | HDF | 0 |  |  |  |  |
| [`2025-cui-micacl`](2025-cui-micacl.yaml) | method | Cui et al. | 2025 | MICACL | 0 |  |  |  |  |
| [`2025-ding-amy`](2025-ding-amy.yaml) | method | Ding et al. | 2025 | AMY | 2 | 2 |  |  |  |
| [`2025-dominguez-catena-gender-bias`](2025-dominguez-catena-gender-bias.yaml) | comparative | Dominguez-Catena et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-he-msafnet`](2025-he-msafnet.yaml) | method | He et al. | 2025 | MSAFNet | 3 | 1 |  | 1 | 1 |
| [`2025-he-synfer`](2025-he-synfer.yaml) | method | He et al. | 2025 | SynFER | 22 | 11 | 11 |  |  |
| [`2025-kumar-transfer-learning`](2025-kumar-transfer-learning.yaml) | method | Kumar et al. | 2025 | VGG-19 and ResNet-152 transfer learning | 0 |  |  |  |  |
| [`2025-lan-expllm`](2025-lan-expllm.yaml) | method | Lan et al. | 2025 | ExpLLM | 3 | 1 | 2 |  |  |
| [`2025-lee-nla`](2025-lee-nla.yaml) | method | Lee et al. | 2025 | NLA | 2 | 1 | 1 |  |  |
| [`2025-lee-v-naw`](2025-lee-v-naw.yaml) | method | Lee et al. | 2025 | V-NAW | 0 |  |  |  |  |
| [`2025-li-emotional-to-neutral`](2025-li-emotional-to-neutral.yaml) | method | Li et al. | 2025 | Knowledge-enhanced FER with emotional-to-neutral transformation | 8 | 2 | 4 |  | 2 |
| [`2025-liu-rdfer`](2025-liu-rdfer.yaml) | method | Liu et al. | 2025 | RDFER | 0 |  |  |  |  |
| [`2025-mao-poster-plus-plus`](2025-mao-poster-plus-plus.yaml) | method | Mao et al. | 2025 | POSTER++ | 3 | 1 | 2 |  |  |
| [`2025-moon-simfle`](2025-moon-simfle.yaml) | method | Moon et al. | 2025 | SimFLE | 10 | 2 | 6 |  | 2 |
| [`2025-mousavi-bees-lpq`](2025-mousavi-bees-lpq.yaml) | method | Mousavi and Ilanloo | 2025 | Bees LPQ | 0 |  |  |  |  |
| [`2025-nahulanthran-defaults`](2025-nahulanthran-defaults.yaml) | method | Nahulanthran et al. | 2025 | DEFAULTS | 0 |  |  |  |  |
| [`2025-rehman-review`](2025-rehman-review.yaml) | review | Rehman et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-roy-resemotenet`](2025-roy-resemotenet.yaml) | method | Roy et al. | 2025 | ResEmoteNet | 3 | 1 | 1 | 1 |  |
| [`2025-roy-semi-supervised-fer`](2025-roy-semi-supervised-fer.yaml) | comparative | Roy and Etemad | 2025 |  | 7 | 4 | 3 |  |  |
| [`2025-tian-pcnn`](2025-tian-pcnn.yaml) | method | Tian et al. | 2025 | PCNN | 3 | 1 |  | 1 | 1 |
| [`2025-wang-qcs`](2025-wang-qcs.yaml) | method | Wang et al. | 2025 | QCS | 10 | 3 | 4 |  | 3 |
| [`2025-xiang-mtcae-dfer`](2025-xiang-mtcae-dfer.yaml) | method | Xiang et al. | 2025 | MTCAE-DFER | 0 |  |  |  |  |
| [`2025-zhang-cafe`](2025-zhang-cafe.yaml) | method | Zhang et al. | 2025 | CAFE | 2 | 1 | 1 |  |  |
| [`2025-zhang-leaf`](2025-zhang-leaf.yaml) | method | Zhang et al. | 2025 | LEAF | 0 |  |  |  |  |
| [`2025-zhang-resup`](2025-zhang-resup.yaml) | method | Zhang et al. | 2025 | ReSup | 3 | 1 | 1 |  | 1 |
| [`2025-zhao-exp-clip`](2025-zhao-exp-clip.yaml) | method | Zhao et al. | 2025 | Exp-CLIP | 0 |  |  |  |  |
| [`2025-zhou-faml-fga-t2v`](2025-zhou-faml-fga-t2v.yaml) | method | Zhou et al. | 2025 | R18+FAML-FGA-T2V | 10 | 4 | 6 |  |  |
| [`2026-dominguez-catena-biased-heritage`](2026-dominguez-catena-biased-heritage.yaml) | comparative | Dominguez-Catena et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-fard-affectnet-plus`](2026-fard-affectnet-plus.yaml) | dataset | Fard et al. | 2026 |  | 2 |  | 2 |  |  |
| [`2026-gaya-morey-elderly-survey`](2026-gaya-morey-elderly-survey.yaml) | review | Gaya-Morey et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-gaya-morey-fer-dataset-benchmark`](2026-gaya-morey-fer-dataset-benchmark.yaml) | comparative | Gaya-Morey et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-gaya-morey-intellectual-disabilities`](2026-gaya-morey-intellectual-disabilities.yaml) | comparative | Gaya-Morey et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-hosseini-fer-bias`](2026-hosseini-fer-bias.yaml) | comparative | Hosseini et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-lian-feature-level-bias`](2026-lian-feature-level-bias.yaml) | method | Lian and Celiktutan | 2026 | feature-level bias evaluation framework | 0 |  |  |  |  |
| [`2026-naik-efficientnetb2`](2026-naik-efficientnetb2.yaml) | method | Naik et al. | 2026 | EfficientNetB2-based approach | 1 |  |  | 1 |  |
| [`2026-saadi-pe-clip`](2026-saadi-pe-clip.yaml) | method | Saadi et al. | 2026 | PE-CLIP | 0 |  |  |  |  |
| [`2026-song-ssfer`](2026-song-ssfer.yaml) | method | Song et al. | 2026 | SSFER | 0 |  |  |  |  |
| [`2026-verschae-evtransfer`](2026-verschae-evtransfer.yaml) | method | Verschae and Bugueno-Cordova | 2026 | evTransFER | 0 |  |  |  |  |
| [`2026-zeeshan-p-msda`](2026-zeeshan-p-msda.yaml) | method | Zeeshan et al. | 2026 | P-MSDA | 0 |  |  |  |  |

# Face detection

Papers on face detection, where a model returns a box for every face in an image, and the results they report: 178 works (143 method papers, 18 comparative studies, 7 dataset papers, 10 reviews) and 495 values (439 on WIDER-FACE, of which 306 on the validation set and 133 on the test set, 31 on AFW, 25 on PASCAL-Face). 72 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Four datasets are recorded.

1. `WIDER-FACE`: the validation set, or the test set, whose annotations are held by the dataset authors. `protocol_stated` starts with `Validation set.` or `Test set.`; do not compare a value of one set with a value of the other. To see one set on the page, search for these words. The metrics are `ap@easy`, `ap@medium` and `ap@hard`, the average precision at an intersection over union of 0.5 on the three subsets, in percent.
2. `AFW` and `PASCAL-Face`, with `ap`, the average precision in percent. Most of these values are printed only in the legend of a precision-recall figure.

The next words of `protocol_stated` (the first ones for `AFW` and `PASCAL-Face`) say how the test images were scaled: `Single-scale test.`, `Multi-scale test.` (an image pyramid, with or without flipping) or `Test scale not stated.`.

Not recorded: FDDB (true positive rate at a number of false positives, discrete or continuous score), MALF, UFDD, DARK FACE and other datasets, an average precision over several intersection over union thresholds, values on a part of a set or on the authors' own images, and Easy, Medium and Hard values of WIDER FACE when the paper does not say whether they are on the validation set or the test set. A method paper has the values of its final models only; when it has several (backbones, sizes), each result names its model in `method`.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-24) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | WIDER FACE validation | WIDER FACE test | AFW | PASCAL Face |
|---|---|---|---|---|---|---|---|---|---|
| [`2006-osadchy-energy-based-model`](2006-osadchy-energy-based-model.yaml) | method | Osadchy et al. | 2006 | convolutional network with energy-based model | 0 |  |  |  |  |
| [`2010-sznitman-active-testing`](2010-sznitman-active-testing.yaml) | method | Sznitman and Jedynak | 2010 | Active Testing | 0 |  |  |  |  |
| [`2011-korshunov-video-quality`](2011-korshunov-video-quality.yaml) | comparative | Korshunov and Ooi | 2011 |  | 0 |  |  |  |  |
| [`2012-hog-rgb-d-database`](2012-hog-rgb-d-database.yaml) | dataset | Høg et al. | 2012 |  | 0 |  |  |  |  |
| [`2013-ahmad-detection-recognition-evaluation`](2013-ahmad-detection-recognition-evaluation.yaml) | comparative | Ahmad et al. | 2013 |  | 0 |  |  |  |  |
| [`2014-al-allaf-ann-review`](2014-al-allaf-ann-review.yaml) | review | AL-Allaf | 2014 |  | 0 |  |  |  |  |
| [`2014-li-boosted-exemplar`](2014-li-boosted-exemplar.yaml) | method | Li et al. | 2014 | Boosted exemplar-based face detector | 0 |  |  |  |  |
| [`2014-wang-viola-jones`](2014-wang-viola-jones.yaml) | method | Wang | 2014 | Viola-Jones | 0 |  |  |  |  |
| [`2014-yang-aggregate-channel-features`](2014-yang-aggregate-channel-features.yaml) | method | Yang et al. | 2014 | Aggregate channel features | 2 |  |  | 2 |  |
| [`2015-farfade-ddfd`](2015-farfade-ddfd.yaml) | method | Farfade et al. | 2015 | DDFD | 2 |  |  | 1 | 1 |
| [`2015-kalinovskii-compact-cnn-cascade`](2015-kalinovskii-compact-cnn-cascade.yaml) | method | Kalinovskii and Spitsyn | 2015 | compact convolutional neural networks cascade | 0 |  |  |  |  |
| [`2015-klare-ijb-a`](2015-klare-ijb-a.yaml) | dataset | Klare et al. | 2015 |  | 0 |  |  |  |  |
| [`2015-li-cnn-cascade`](2015-li-cnn-cascade.yaml) | method | Li et al. | 2015 | CNN cascade | 1 |  |  | 1 |  |
| [`2015-ranjan-dp2mfd`](2015-ranjan-dp2mfd.yaml) | method | Ranjan et al. | 2015 | DP2MFD | 2 |  |  | 2 |  |
| [`2015-saeed-vj-head-pose`](2015-saeed-vj-head-pose.yaml) | method | Saeed et al. | 2015 | Head pose estimation on top of the Viola and Jones face detector | 0 |  |  |  |  |
| [`2015-yang-faceness-net`](2015-yang-faceness-net.yaml) | method | Yang et al. | 2015 | Faceness-Net | 2 |  |  | 1 | 1 |
| [`2016-barnouti-viola-jones-pca-lda`](2016-barnouti-viola-jones-pca-lda.yaml) | method | Barnouti et al. | 2016 | Viola-Jones with PCA-LDA and Square Euclidean Distance | 0 |  |  |  |  |
| [`2016-bruce-deep-parameter-optimisation`](2016-bruce-deep-parameter-optimisation.yaml) | method | Bruce et al. | 2016 | Deep parameter optimisation of Viola-Jones | 0 |  |  |  |  |
| [`2016-chen-supervised-transformer-network`](2016-chen-supervised-transformer-network.yaml) | method | Chen et al. | 2016 | Supervised Transformer Network | 2 |  |  | 1 | 1 |
| [`2016-li-convnet-3d-model`](2016-li-convnet-3d-model.yaml) | method | Li et al. | 2016 | Ours-Conv3D | 1 |  |  | 1 |  |
| [`2016-liao-npd`](2016-liao-npd.yaml) | method | Liao et al. | 2016 | NPD | 0 |  |  |  |  |
| [`2016-mahbub-fsfd`](2016-mahbub-fsfd.yaml) | method | Mahbub et al. | 2016 | FSFD | 0 |  |  |  |  |
| [`2016-qin-facecraft`](2016-qin-facecraft.yaml) | method | Qin et al. | 2016 | FaceCraft | 0 |  |  |  |  |
| [`2016-sarkar-dffdm`](2016-sarkar-dffdm.yaml) | method | Sarkar et al. | 2016 | DFFDM | 0 |  |  |  |  |
| [`2016-wan-faster-rcnn-hard-negative-mining`](2016-wan-faster-rcnn-hard-negative-mining.yaml) | method | Wan et al. | 2016 | FRCNN_R50_HNM | 0 |  |  |  |  |
| [`2016-wilber-evading-face-detection`](2016-wilber-evading-face-detection.yaml) | comparative | Wilber et al. | 2016 |  | 0 |  |  |  |  |
| [`2016-yang-fcn-cascade`](2016-yang-fcn-cascade.yaml) | method | Yang and Nevatia | 2016 | FCN cascade | 2 |  |  | 1 | 1 |
| [`2016-yang-wider-face`](2016-yang-wider-face.yaml) | dataset | Yang et al. | 2016 |  | 27 |  | 27 |  |  |
| [`2016-zhang-multi-task-cascaded-cnn`](2016-zhang-multi-task-cascaded-cnn.yaml) | method | Zhang et al. | 2016 | multi-task cascaded convolutional networks | 0 |  |  |  |  |
| [`2016-zheng-ms-frcnn`](2016-zheng-ms-frcnn.yaml) | method | Zheng et al. | 2016 | MS-FRCNN | 3 |  | 3 |  |  |
| [`2017-feng-face-detector-aggregation`](2017-feng-face-detector-aggregation.yaml) | method | Feng et al. | 2017 | Multiple face detectors with bounding box aggregation | 0 |  |  |  |  |
| [`2017-gunther-uccs-challenge`](2017-gunther-uccs-challenge.yaml) | comparative | Gunther et al. | 2017 |  | 0 |  |  |  |  |
| [`2017-hao-safd`](2017-hao-safd.yaml) | method | Hao et al. | 2017 | SAFD | 1 |  |  | 1 |  |
| [`2017-hu-hr`](2017-hu-hr.yaml) | method | Hu and Ramanan | 2017 | HR | 13 | 12 | 1 |  |  |
| [`2017-jiang-faster-r-cnn`](2017-jiang-faster-r-cnn.yaml) | method | Jiang and Learned-Miller | 2017 | Faster R-CNN | 0 |  |  |  |  |
| [`2017-jin-detection-tracking`](2017-jin-detection-tracking.yaml) | method | Jin et al. | 2017 | Faster R-CNN face detector combined with distribution field tracking | 0 |  |  |  |  |
| [`2017-ma-thermal-cascade`](2017-ma-thermal-cascade.yaml) | method | Ma et al. | 2017 | AdaBoost cascade classifiers with multiple types of local features | 0 |  |  |  |  |
| [`2017-najibi-ssh`](2017-najibi-ssh.yaml) | method | Najibi et al. | 2017 | SSH | 10 | 6 | 3 |  | 1 |
| [`2017-wang-face-r-fcn`](2017-wang-face-r-fcn.yaml) | method | Wang et al. | 2017 | Face R-FCN | 6 | 3 | 3 |  |  |
| [`2017-wang-fan`](2017-wang-fan.yaml) | method | Wang et al. | 2017 | FAN | 9 | 6 | 3 |  |  |
| [`2017-wu-fust`](2017-wu-fust.yaml) | method | Wu et al. | 2017 | FuSt | 1 |  |  | 1 |  |
| [`2017-yang-scaleface`](2017-yang-scaleface.yaml) | method | Yang et al. | 2017 | ScaleFace | 4 |  | 4 |  |  |
| [`2017-zhang-faceboxes`](2017-zhang-faceboxes.yaml) | method | Zhang et al. | 2017 | FaceBoxes | 2 |  |  | 1 | 1 |
| [`2017-zhang-lbp-adaboost-cascade`](2017-zhang-lbp-adaboost-cascade.yaml) | method | Zhang et al. | 2017 | LBP cascade classifier with Haar-like eye detection | 0 |  |  |  |  |
| [`2017-zhang-s3fd`](2017-zhang-s3fd.yaml) | method | Zhang et al. | 2017 | S3FD | 20 | 9 | 9 | 1 | 1 |
| [`2017-zhu-cms-rcnn`](2017-zhu-cms-rcnn.yaml) | method | Zhu et al. | 2017 | CMS-RCNN | 3 |  | 3 |  |  |
| [`2018-bai-tiny-face-gan`](2018-bai-tiny-face-gan.yaml) | method | Bai et al. | 2018 | MB-FCN detector with super-resolution and refinement GAN | 3 | 3 |  |  |  |
| [`2018-bose-adversarial-generator`](2018-bose-adversarial-generator.yaml) | method | Bose and Aarabi | 2018 | Adversarial generator network | 0 |  |  |  |  |
| [`2018-chen-aofd`](2018-chen-aofd.yaml) | method | Chen et al. | 2018 | AOFD | 0 |  |  |  |  |
| [`2018-cho-two-step-faster-r-cnn`](2018-cho-two-step-faster-r-cnn.yaml) | method | Cho et al. | 2018 | Two-Step Faster R-CNN | 0 |  |  |  |  |
| [`2018-nada-ufdd`](2018-nada-ufdd.yaml) | dataset | Nada et al. | 2018 |  | 0 |  |  |  |  |
| [`2018-shen-aaqr`](2018-shen-aaqr.yaml) | method | Shen et al. | 2018 | AAQR | 0 |  |  |  |  |
| [`2018-shi-pcn`](2018-shi-pcn.yaml) | method | Shi et al. | 2018 | PCN | 0 |  |  |  |  |
| [`2018-song-s2ap`](2018-song-s2ap.yaml) | method | Song et al. | 2018 | S2AP | 1 |  |  | 1 |  |
| [`2018-sun-improved-faster-rcnn`](2018-sun-improved-faster-rcnn.yaml) | method | Sun et al. | 2018 | Improved Faster RCNN | 0 |  |  |  |  |
| [`2018-tang-pyramidbox`](2018-tang-pyramidbox.yaml) | method | Tang et al. | 2018 | PyramidBox | 6 | 3 | 3 |  |  |
| [`2018-tian-df2s2`](2018-tian-df2s2.yaml) | method | Tian et al. | 2018 | DF2S2 | 12 | 6 | 6 |  |  |
| [`2018-wu-cnn-cascade`](2018-wu-cnn-cascade.yaml) | method | Wu et al. | 2018 | multi-task CNN cascade | 0 |  |  |  |  |
| [`2018-yang-faceness-net`](2018-yang-faceness-net.yaml) | method | Yang et al. | 2018 | Faceness-Net | 8 |  |  | 4 | 4 |
| [`2018-zhang-fdnet`](2018-zhang-fdnet.yaml) | method | Zhang et al. | 2018 | FDNet1.0 | 3 | 3 |  |  |  |
| [`2018-zhou-survey`](2018-zhou-survey.yaml) | review | Zhou et al. | 2018 |  | 0 |  |  |  |  |
| [`2019-bazarevsky-blazeface`](2019-bazarevsky-blazeface.yaml) | method | Bazarevsky et al. | 2019 | BlazeFace | 0 |  |  |  |  |
| [`2019-chaudhuri-mfn`](2019-chaudhuri-mfn.yaml) | method | Chaudhuri et al. | 2019 | MFN | 0 |  |  |  |  |
| [`2019-chi-srn`](2019-chi-srn.yaml) | method | Chi et al. | 2019 | SRN | 8 | 3 | 3 | 1 | 1 |
| [`2019-deng-retinaface`](2019-deng-retinaface.yaml) | method | Deng et al. | 2019 | RetinaFace | 6 | 3 | 3 |  |  |
| [`2019-he-lffd`](2019-he-lffd.yaml) | method | He et al. | 2019 | LFFD | 6 | 3 | 3 |  |  |
| [`2019-kaziakhmedov-mtcnn-adversarial-attack`](2019-kaziakhmedov-mtcnn-adversarial-attack.yaml) | method | Kaziakhmedov et al. | 2019 | adversarial patch attack with Expectation-over-Transformation | 0 |  |  |  |  |
| [`2019-li-dsfd`](2019-li-dsfd.yaml) | method | Li et al. | 2019 | DSFD | 6 | 3 | 3 |  |  |
| [`2019-li-pyramidbox-plus-plus`](2019-li-pyramidbox-plus-plus.yaml) | method | Li et al. | 2019 | PyramidBox++ | 6 | 3 | 3 |  |  |
| [`2019-loy-wider-challenge`](2019-loy-wider-challenge.yaml) | comparative | Loy et al. | 2019 |  | 0 |  |  |  |  |
| [`2019-ming-group-sampling`](2019-ming-group-sampling.yaml) | method | Ming et al. | 2019 | Group Sampling | 3 | 3 |  |  |  |
| [`2019-najibi-fa-rpn`](2019-najibi-fa-rpn.yaml) | method | Najibi et al. | 2019 | FA-RPN | 5 | 3 |  | 1 | 1 |
| [`2019-qi-separable-residual-cascade`](2019-qi-separable-residual-cascade.yaml) | method | Qi et al. | 2019 | cascaded network with separable residual modules | 0 |  |  |  |  |
| [`2019-ranjan-dpssd`](2019-ranjan-dpssd.yaml) | method | Ranjan et al. | 2019 | DPSSD | 4 | 3 |  |  | 1 |
| [`2019-ranjan-hyperface`](2019-ranjan-hyperface.yaml) | method | Ranjan et al. | 2019 | HyperFace | 4 |  |  | 2 | 2 |
| [`2019-yoo-extd`](2019-yoo-extd.yaml) | method | Yoo et al. | 2019 | EXTD | 12 | 9 | 3 |  |  |
| [`2019-yu-anchor-cascade`](2019-yu-anchor-cascade.yaml) | method | Yu and Tao | 2019 | Anchor Cascade | 6 | 6 |  |  |  |
| [`2019-zhang-ainnoface`](2019-zhang-ainnoface.yaml) | method | Zhang et al. | 2019 | AInnoFace | 6 | 3 | 3 |  |  |
| [`2019-zhang-isrn`](2019-zhang-isrn.yaml) | method | Zhang et al. | 2019 | ISRN | 6 | 3 | 3 |  |  |
| [`2019-zhang-vim-fd`](2019-zhang-vim-fd.yaml) | method | Zhang et al. | 2019 | VIM-FD | 6 | 3 | 3 |  |  |
| [`2019-zhao-eagleeye`](2019-zhao-eagleeye.yaml) | method | Zhao et al. | 2019 | EagleEye | 7 | 6 |  |  | 1 |
| [`2020-chaves-speed-accuracy`](2020-chaves-speed-accuracy.yaml) | comparative | Chaves et al. | 2020 |  | 0 |  |  |  |  |
| [`2020-chun-adj-yolov3`](2020-chun-adj-yolov3.yaml) | method | Chun et al. | 2020 | Adj_YOLOV3 | 3 | 3 |  |  |  |
| [`2020-deng-retinaface`](2020-deng-retinaface.yaml) | method | Deng et al. | 2020 | RetinaFace | 4 | 3 | 1 |  |  |
| [`2020-guo-dcfs`](2020-guo-dcfs.yaml) | method | Guo et al. | 2020 | DCFs-based face detection | 1 |  |  | 1 |  |
| [`2020-lenz-eye-blink-event-detection`](2020-lenz-eye-blink-event-detection.yaml) | method | Lenz et al. | 2020 | Event-based face detection and tracking by eye blinks | 0 |  |  |  |  |
| [`2020-li-rfe-mtcnn`](2020-li-rfe-mtcnn.yaml) | method | Li et al. | 2020 | RFE-MTCNN | 5 | 3 |  | 1 | 1 |
| [`2020-liu-hambox`](2020-liu-hambox.yaml) | method | Liu et al. | 2020 | HAMBox | 8 | 3 | 3 | 1 | 1 |
| [`2020-rahmad-viola-jones-hog`](2020-rahmad-viola-jones-hog.yaml) | comparative | Rahmad et al. | 2020 |  | 0 |  |  |  |  |
| [`2020-siddiqui-cascade-classification`](2020-siddiqui-cascade-classification.yaml) | method | Siddiqui | 2020 | Cascade classification | 0 |  |  |  |  |
| [`2020-xu-centerface`](2020-xu-centerface.yaml) | method | Xu et al. | 2020 | CenterFace | 9 | 6 | 3 |  |  |
| [`2020-yang-adversarial-patch`](2020-yang-adversarial-patch.yaml) | method | Yang et al. | 2020 | Patch-Combination | 0 |  |  |  |  |
| [`2020-zhang-dplh`](2020-zhang-dplh.yaml) | method | Zhang et al. | 2020 | DPLH | 0 |  |  |  |  |
| [`2020-zhang-fanet`](2020-zhang-fanet.yaml) | method | Zhang et al. | 2020 | FANet | 13 | 9 | 3 |  | 1 |
| [`2020-zhang-hard-image-mining`](2020-zhang-hard-image-mining.yaml) | method | Zhang et al. | 2020 | Single-level small face detector with hard image mining | 6 | 3 | 1 | 1 | 1 |
| [`2020-zhu-tinaface`](2020-zhu-tinaface.yaml) | method | Zhu et al. | 2020 | TinaFace | 12 | 6 | 6 |  |  |
| [`2021-al-galib-matlab-cascade-detector`](2021-al-galib-matlab-cascade-detector.yaml) | method | al_galib et al. | 2021 | CNN with MATLAB Cascade Object Detector | 0 |  |  |  |  |
| [`2021-devi-haar-lbp-neural-network`](2021-devi-haar-lbp-neural-network.yaml) | comparative | Devi and Shitharth | 2021 |  | 0 |  |  |  |  |
| [`2021-dooley-robustness-benchmark`](2021-dooley-robustness-benchmark.yaml) | comparative | Dooley et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-guo-scrfd`](2021-guo-scrfd.yaml) | method | Guo et al. | 2021 | SCRFD | 12 | 12 |  |  |  |
| [`2021-hasan-survey`](2021-hasan-survey.yaml) | review | Hasan et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-khairuddin-haar-cascade-hog`](2021-khairuddin-haar-cascade-hog.yaml) | method | Khairuddin et al. | 2021 | Haar Cascade + HOG | 0 |  |  |  |  |
| [`2021-li-asfd`](2021-li-asfd.yaml) | method | Li et al. | 2021 | ASFD | 6 | 3 | 3 |  |  |
| [`2021-liu-yolov3-attention`](2021-liu-yolov3-attention.yaml) | method | Liu et al. | 2021 | YOLOv3-attention | 3 | 3 |  |  |  |
| [`2021-menaka-deblurring-yolov2`](2021-menaka-deblurring-yolov2.yaml) | method | Menaka and Yogameena | 2021 | Blind deconvolution + DWT ringing suppression + Yolo v2 | 0 |  |  |  |  |
| [`2021-minaee-survey`](2021-minaee-survey.yaml) | review | Minaee et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-ramos-swiftface`](2021-ramos-swiftface.yaml) | method | Ramos et al. | 2021 | SwiftFace | 0 |  |  |  |  |
| [`2021-sriman-viola-jones-hog`](2021-sriman-viola-jones-hog.yaml) | comparative | Sriman et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-vesdapunt-crface`](2021-vesdapunt-crface.yaml) | method | Vesdapunt and Wang | 2021 | CRFace | 12 | 12 |  |  |  |
| [`2021-vukovic-image-enhancement-hog`](2021-vukovic-image-enhancement-hog.yaml) | method | Vukovic et al. | 2021 | Dlib HOG face detector + ResNet face features with image enhancement | 0 |  |  |  |  |
| [`2021-wang-hla-face`](2021-wang-hla-face.yaml) | method | Wang et al. | 2021 | HLA-Face | 0 |  |  |  |  |
| [`2021-yan-faster-rcnn-linear-nms`](2021-yan-faster-rcnn-linear-nms.yaml) | method | Yan et al. | 2021 | Faster RCNN with linear weighted NMS | 0 |  |  |  |  |
| [`2021-zhang-improved-yolov2`](2021-zhang-improved-yolov2.yaml) | method | Zhang et al. | 2021 | Improved YOLOV2 | 0 |  |  |  |  |
| [`2021-zhang-refineface`](2021-zhang-refineface.yaml) | method | Zhang et al. | 2021 | RefineFace | 17 | 12 | 3 | 1 | 1 |
| [`2022-abdurrasyid-haar-cascade`](2022-abdurrasyid-haar-cascade.yaml) | method | Abdurrasyid et al. | 2022 | Haar cascade walking aid | 0 |  |  |  |  |
| [`2022-al-ghrairi-viola-jones-pca`](2022-al-ghrairi-viola-jones-pca.yaml) | method | Al-Ghrairi et al. | 2022 | Viola-Jones + PCA (eigenfaces) | 0 |  |  |  |  |
| [`2022-alharbey-improved-yolov4`](2022-alharbey-improved-yolov4.yaml) | method | Alharbey et al. | 2022 | improved Yolo v4 | 0 |  |  |  |  |
| [`2022-archana-haar-cascade`](2022-archana-haar-cascade.yaml) | method | Archana et al. | 2022 | Haar cascade + LBPH/CNN attendance system | 0 |  |  |  |  |
| [`2022-arora-web-application`](2022-arora-web-application.yaml) | comparative | Arora et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-ayo-afdug-sys`](2022-ayo-afdug-sys.yaml) | method | Ayo et al. | 2022 | AFDUG-SYS | 0 |  |  |  |  |
| [`2022-dhahir-review`](2022-dhahir-review.yaml) | review | Dhahir and Salman | 2022 |  | 0 |  |  |  |  |
| [`2022-dooley-robustness-disparities`](2022-dooley-robustness-disparities.yaml) | comparative | Dooley et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-feng-detect-faces-efficiently`](2022-feng-detect-faces-efficiently.yaml) | comparative | Feng et al. | 2022 |  | 24 | 24 |  |  |  |
| [`2022-gunay-lpyolo`](2022-gunay-lpyolo.yaml) | method | Gunay et al. | 2022 | LPYOLO | 3 | 3 |  |  |  |
| [`2022-hashmi-mtcnn`](2022-hashmi-mtcnn.yaml) | method | Hashmi | 2022 | cascaded multi-task CNN (MTCNN) | 0 |  |  |  |  |
| [`2022-hedman-beautification-filters`](2022-hedman-beautification-filters.yaml) | method | Hedman et al. | 2022 | modified U-NET reversal of selfie filters | 0 |  |  |  |  |
| [`2022-islam-partial-face-detection`](2022-islam-partial-face-detection.yaml) | comparative | Islam et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-kim-fafd`](2022-kim-fafd.yaml) | method | Kim et al. | 2022 | FAFD | 6 | 6 |  |  |  |
| [`2022-liang-regdet`](2022-liang-regdet.yaml) | method | Liang et al. | 2022 | REGDet | 0 |  |  |  |  |
| [`2022-liu-mogface`](2022-liu-mogface.yaml) | method | Liu et al. | 2022 | MogFace | 14 | 6 | 6 | 1 | 1 |
| [`2022-liu-rest-ssd`](2022-liu-rest-ssd.yaml) | method | Liu et al. | 2022 | Rest-SSD | 3 | 3 |  |  |  |
| [`2022-lu-inter-channel-fusion`](2022-lu-inter-channel-fusion.yaml) | method | Lu and Chuang | 2022 | inter-channel fusion with face tracking | 0 |  |  |  |  |
| [`2022-obaida-viola-jones-cnn`](2022-obaida-viola-jones-cnn.yaml) | method | Obaida et al. | 2022 | Viola-Jones + CNN | 0 |  |  |  |  |
| [`2022-rao-skin-tone-viola-jones`](2022-rao-skin-tone-viola-jones.yaml) | method | Rao et al. | 2022 | skin tone detection + Viola-Jones face detector on FPGA and DSP | 0 |  |  |  |  |
| [`2022-uddin-survey`](2022-uddin-survey.yaml) | review | Uddin et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-yan-hyperfd`](2022-yan-hyperfd.yaml) | method | Yan et al. | 2022 | HyperFD | 0 |  |  |  |  |
| [`2022-yang-iexam`](2022-yang-iexam.yaml) | method | Yang et al. | 2022 | iExam | 0 |  |  |  |  |
| [`2023-akbari-hog-svm`](2023-akbari-hog-svm.yaml) | method | Akbari et al. | 2023 | HOG + SVM | 0 |  |  |  |  |
| [`2023-liu-csp`](2023-liu-csp.yaml) | method | Liu et al. | 2023 | CSP | 6 | 3 | 3 |  |  |
| [`2023-mamieva-retinanet`](2023-mamieva-retinanet.yaml) | method | Mamieva et al. | 2023 | RetinaNet-based single-stage face detector | 0 |  |  |  |  |
| [`2023-mccullagh-haar-cascade`](2023-mccullagh-haar-cascade.yaml) | review | Mccullagh | 2023 |  | 0 |  |  |  |  |
| [`2023-mittal-face-detection-bias`](2023-mittal-face-detection-bias.yaml) | comparative | Mittal et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-pai-semi-dense-u-net`](2023-pai-semi-dense-u-net.yaml) | method | Pai and M | 2023 | Semi-Dense U-Net | 0 |  |  |  |  |
| [`2023-qi-yolo5face`](2023-qi-yolo5face.yaml) | method | Qi et al. | 2023 | YOLO5Face | 39 | 33 | 6 |  |  |
| [`2023-sun-lad-rcnn`](2023-sun-lad-rcnn.yaml) | method | Sun et al. | 2023 | LAD-RCNN | 0 |  |  |  |  |
| [`2023-vijayalakshmi-viola-jones-pca-svm`](2023-vijayalakshmi-viola-jones-pca-svm.yaml) | method | Vijayalakshmi et al. | 2023 | Viola Jones Algorithm + PCA + SVM | 0 |  |  |  |  |
| [`2023-wang-efficientface`](2023-wang-efficientface.yaml) | method | Wang et al. | 2023 | EfficientFace | 8 | 3 | 3 | 1 | 1 |
| [`2024-aggarwal-fdlite`](2024-aggarwal-fdlite.yaml) | method | Aggarwal and Guha | 2024 | FDLite | 3 | 3 |  |  |  |
| [`2024-ali-yolov3-vgg16`](2024-ali-yolov3-vgg16.yaml) | method | Ali et al. | 2024 | improved YOLO v3 and VGG 16 | 0 |  |  |  |  |
| [`2024-girbau-face-detection-tracking-classification`](2024-girbau-face-detection-tracking-classification.yaml) | method | Girbau et al. | 2024 | face detection, tracking, and classification method | 0 |  |  |  |  |
| [`2024-gkrispanis-fpgm-pruning`](2024-gkrispanis-fpgm-pruning.yaml) | method | Gkrispanis et al. | 2024 | FPGM filter pruning with Soft Filter Pruning | 0 |  |  |  |  |
| [`2024-haq-adaboost-haar`](2024-haq-adaboost-haar.yaml) | method | Haq et al. | 2024 | AdaBoost with Haar-like features | 0 |  |  |  |  |
| [`2024-islam-sefd`](2024-islam-sefd.yaml) | dataset | Islam et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-jeong-eresfd`](2024-jeong-eresfd.yaml) | method | Jeong et al. | 2024 | EResFD | 3 | 3 |  |  |  |
| [`2024-kasim-watchlist-challenge`](2024-kasim-watchlist-challenge.yaml) | comparative | Kasım et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-liu-adyolov5-face`](2024-liu-adyolov5-face.yaml) | method | Liu et al. | 2024 | ADYOLOv5-Face | 3 | 3 |  |  |  |
| [`2024-okano-borderline-false-positive-loss`](2024-okano-borderline-false-positive-loss.yaml) | method | Okano et al. | 2024 | Borderline False Positive Loss with scaled and tiled patches | 0 |  |  |  |  |
| [`2024-pane-haar-cascade-cctv`](2024-pane-haar-cascade-cctv.yaml) | method | Pane et al. | 2024 | Haar cascade detection with LBPH recognition | 0 |  |  |  |  |
| [`2024-prabhat-survey`](2024-prabhat-survey.yaml) | review | Prabhat et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-shi-lighterface`](2024-shi-lighterface.yaml) | method | Shi et al. | 2024 | LighterFace | 0 |  |  |  |  |
| [`2024-yu-yolo-facev2`](2024-yu-yolo-facev2.yaml) | method | Yu et al. | 2024 | YOLO-FaceV2 | 3 | 3 |  |  |  |
| [`2025-ariffin-haar-cascade-cnn`](2025-ariffin-haar-cascade-cnn.yaml) | method | Ariffin et al. | 2025 | Haar cascade + CNN | 0 |  |  |  |  |
| [`2025-guo-depth-copy-paste`](2025-guo-depth-copy-paste.yaml) | method | Guo | 2025 | Depth-Copy-Paste | 3 | 3 |  |  |  |
| [`2025-haq-survey`](2025-haq-survey.yaml) | review | Haq et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-kaparinos-b-fpgm`](2025-kaparinos-b-fpgm.yaml) | method | Kaparinos and Mezaris | 2025 | B-FPGM | 18 | 18 |  |  |  |
| [`2025-kim-featherface`](2025-kim-featherface.yaml) | method | Kim et al. | 2025 | FeatherFace | 3 | 3 |  |  |  |
| [`2025-naser-mtcnn-haar`](2025-naser-mtcnn-haar.yaml) | comparative | Naser et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-omercikoglu-resolution-comparison`](2025-omercikoglu-resolution-comparison.yaml) | comparative | Ömercikoğlu et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-roux-face-backdoor`](2025-roux-face-backdoor.yaml) | method | Roux et al. | 2025 | Face Generation Attack and Landmark Shift Attack | 0 |  |  |  |  |
| [`2025-song-extreme-amodal`](2025-song-extreme-amodal.yaml) | method | Song et al. | 2025 | Extreme amodal face detector | 0 |  |  |  |  |
| [`2025-soni-clahe-cnn`](2025-soni-clahe-cnn.yaml) | method | Soni and Waoo | 2025 | CLAHE + modified CNN hybrid model | 3 | 3 |  |  |  |
| [`2025-thaher-survey`](2025-thaher-survey.yaml) | review | Thaher et al. | 2025 |  | 0 |  |  |  |  |
| [`2026-baobaid-edge-gpu-face-tracking`](2026-baobaid-edge-gpu-face-tracking.yaml) | method | Baobaid and Meribout | 2026 | FaceDetect + FaceNet pipeline with face tracker | 0 |  |  |  |  |
| [`2026-baobaid-multi-engine-face-pipeline`](2026-baobaid-multi-engine-face-pipeline.yaml) | method | Baobaid and Meribout | 2026 | FaceDetect + FaceNet pipeline on multiple hardware engines | 0 |  |  |  |  |
| [`2026-khan-birdseye-ru`](2026-khan-birdseye-ru.yaml) | dataset | Khan et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-kim-weaveface`](2026-kim-weaveface.yaml) | method | Kim and Jung | 2026 | WeaveFace | 5 | 3 |  | 1 | 1 |
| [`2026-vasko-archival-faces`](2026-vasko-archival-faces.yaml) | dataset | Vaško et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-yu-vipatch`](2026-yu-vipatch.yaml) | method | Yu et al. | 2026 | VIPatch | 0 |  |  |  |  |

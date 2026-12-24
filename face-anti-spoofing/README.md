# Face anti-spoofing

Papers on face anti-spoofing (face presentation attack detection), where a model decides whether a face presented to a camera is a live person or a presentation attack (print, replay, mask), and the results they report: 234 works (195 method papers, 19 comparative studies, 12 dataset papers, 8 reviews) and 1815 values (931 on OULU-NPU, 345 on CASIA-FASD, 315 on Replay-Attack, 224 on MSU-MFSD). 121 works have values; the others are on the task and report only on other datasets or settings, which their notes name. No value is checked by a person yet.

Four datasets and three settings are recorded. The first words of `protocol_stated` say which setting a value belongs to.

1. The four protocols of OULU-NPU: `Protocol 1.` to `Protocol 4.`. The metrics are `apcer`, `bpcer` and `acer`, in percent. Protocols 3 and 4 are printed as a mean over the folds, and the standard deviation is in `protocol_stated` when the paper gives it.
2. The intra-dataset test on CASIA-FASD, Replay-Attack and MSU-MFSD: `Intra-dataset.` (`Intra-dataset. Development set.` for an equal error rate on the development set of Replay-Attack). The metrics are `eer` and `hter`, in percent.
3. The cross-dataset test among the four datasets: `Cross-dataset, trained on <datasets>.`, with the training datasets in the order OULU-NPU, CASIA-FASD, Replay-Attack, MSU-MFSD. `dataset` is the test dataset. The leave-one-out protocol that papers write `O&C&I to M` is `Cross-dataset, trained on OULU-NPU, CASIA-FASD and Replay-Attack.` on MSU-MFSD. The metrics are `hter` and `auroc` (written AUC in the papers), in percent.

Not recorded: other datasets (SiW, SiW-M, CelebA-Spoof, CASIA-SURF, CeFA, WMCA, HiFiMask and others), the true positive rate at a fixed false positive rate, the values per attack type or per quality, settings that use samples of the test dataset (few-shot, domain adaptation), and cross-dataset settings that add a training set outside the four. A method paper has the values of its final method only; when it proposes several named variants, each result names its variant in `method`.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-24) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | OULU-NPU | CASIA-FASD | Replay-Attack | MSU-MFSD |
|---|---|---|---|---|---|---|---|---|---|
| [`2008-pan-blinking-liveness`](2008-pan-blinking-liveness.yaml) | method | Pan et al. | 2008 | blinking-based liveness detection | 0 |  |  |  |  |
| [`2013-erdogmus-3dmad`](2013-erdogmus-3dmad.yaml) | dataset | Erdogmus and Marcel | 2013 |  | 0 |  |  |  |  |
| [`2013-komulainen-motion-lbp-fusion`](2013-komulainen-motion-lbp-fusion.yaml) | method | Komulainen et al. | 2013 | fusion of motion and texture based countermeasures | 2 |  |  | 2 |  |
| [`2013-pereira-lbp-top`](2013-pereira-lbp-top.yaml) | method | Pereira et al. | 2013 | LBP-TOP | 1 |  |  | 1 |  |
| [`2014-chakraborty-liveness-overview`](2014-chakraborty-liveness-overview.yaml) | review | Chakraborty and Das | 2014 |  | 0 |  |  |  |  |
| [`2014-erdogmus-3d-mask-study`](2014-erdogmus-3d-mask-study.yaml) | comparative | Erdogmus and Marcel | 2014 |  | 0 |  |  |  |  |
| [`2014-kim-light-field`](2014-kim-light-field.yaml) | method | Kim et al. | 2014 | light field camera face liveness detection | 0 |  |  |  |  |
| [`2014-yang-cnn`](2014-yang-cnn.yaml) | method | Yang et al. | 2014 | CNN | 3 |  | 1 | 2 |  |
| [`2015-arashloo-mbsif-top`](2015-arashloo-mbsif-top.yaml) | method | Arashloo et al. | 2015 | Kernel fusion of MBSIF-TOP and MLPQ-TOP | 2 |  | 1 | 1 |  |
| [`2015-boulkenafet-color-lbp`](2015-boulkenafet-color-lbp.yaml) | method | Boulkenafet et al. | 2015 | Color LBP (YCbCr+HSV-LBP) | 7 |  | 3 | 4 |  |
| [`2015-chingovska-client-specific`](2015-chingovska-client-specific.yaml) | method | Chingovska and Anjos | 2015 | Client-specific anti-spoofing | 12 |  |  | 12 |  |
| [`2015-tirunagari-dmd-lbp-svm`](2015-tirunagari-dmd-lbp-svm.yaml) | method | Tirunagari et al. | 2015 | DMD+LBP+SVM | 3 |  | 1 | 2 |  |
| [`2016-chingovska-survey`](2016-chingovska-survey.yaml) | review | Chingovska et al. | 2016 |  | 0 |  |  |  |  |
| [`2016-costa-pazo-replay-mobile`](2016-costa-pazo-replay-mobile.yaml) | dataset | Costa-Pazo et al. | 2016 |  | 4 |  |  | 4 |  |
| [`2016-parveen-dltp`](2016-parveen-dltp.yaml) | method | Parveen et al. | 2016 | Dynamic Local Ternary Pattern (DLTP) | 2 |  | 1 | 1 |  |
| [`2017-arashloo-anomaly-detection`](2017-arashloo-anomaly-detection.yaml) | comparative | Arashloo et al. | 2017 |  | 0 |  |  |  |  |
| [`2018-bhattacharjee-cs-mad`](2018-bhattacharjee-cs-mad.yaml) | dataset | Bhattacharjee et al. | 2018 |  | 0 |  |  |  |  |
| [`2018-jourabloo-face-de-spoofing`](2018-jourabloo-face-de-spoofing.yaml) | method | Jourabloo et al. | 2018 | Face De-Spoofing | 15 | 13 | 1 | 1 |  |
| [`2018-liu-auxiliary-supervision`](2018-liu-auxiliary-supervision.yaml) | method | Liu et al. | 2018 | CNN-RNN with auxiliary supervision | 14 | 12 | 1 | 1 |  |
| [`2018-nguyen-deep-mlbp`](2018-nguyen-deep-mlbp.yaml) | method | Nguyen et al. | 2018 | Deep (CNN) and handcrafted (MLBP) features with SVM | 0 |  |  |  |  |
| [`2018-nikisins-iqm-gmm`](2018-nikisins-iqm-gmm.yaml) | method | Nikisins et al. | 2018 | IQM + one-class GMM | 0 |  |  |  |  |
| [`2018-souza-survey`](2018-souza-survey.yaml) | review | Souza et al. | 2018 |  | 0 |  |  |  |  |
| [`2018-tang-face-flashing`](2018-tang-face-flashing.yaml) | method | Tang et al. | 2018 | Face Flashing | 0 |  |  |  |  |
| [`2018-wang-multi-frame-depth`](2018-wang-multi-frame-depth.yaml) | method | Wang et al. | 2018 | Depth-supervised multi-frame network with OFFB and ConvGRU | 14 | 12 | 1 | 1 |  |
| [`2019-chen-farcnn-retinex-lbp`](2019-chen-farcnn-retinex-lbp.yaml) | method | Chen et al. | 2019 | FARCNN+HS-Retinex-YCbCr | 17 | 12 | 2 | 3 |  |
| [`2019-fatemifar-one-class-ensemble`](2019-fatemifar-one-class-ensemble.yaml) | method | Fatemifar et al. | 2019 | Weighted averaging ensemble of client-specific one-class classifiers | 1 |  |  | 1 |  |
| [`2019-george-deeppixbis`](2019-george-deeppixbis.yaml) | method | George and Marcel | 2019 | DeepPixBiS | 12 | 12 |  |  |  |
| [`2019-hasan-dog-lbpv`](2019-hasan-dog-lbpv.yaml) | method | Hasan et al. | 2019 | Modified DoG-LBPV | 0 |  |  |  |  |
| [`2019-liu-dtn`](2019-liu-dtn.yaml) | method | Liu et al. | 2019 | Deep Tree Network (DTN) | 0 |  |  |  |  |
| [`2019-nagpal-cnn-evaluation`](2019-nagpal-cnn-evaluation.yaml) | comparative | Nagpal and Dubey | 2019 |  | 0 |  |  |  |  |
| [`2019-nikisins-mc-autoencoder`](2019-nikisins-mc-autoencoder.yaml) | method | Nikisins et al. | 2019 | Autoencoders + MLP | 0 |  |  |  |  |
| [`2019-perez-cabo-deep-anomaly-detection`](2019-perez-cabo-deep-anomaly-detection.yaml) | method | Perez-Cabo et al. | 2019 | Deep anomaly detection with triplet focal loss and metric-softmax | 0 |  |  |  |  |
| [`2019-shao-maddg`](2019-shao-maddg.yaml) | method | Shao et al. | 2019 | MADDG | 12 | 4 | 4 | 2 | 2 |
| [`2019-song-spmt-ssd`](2019-song-spmt-ssd.yaml) | method | Song et al. | 2019 | SPMT+SSD | 3 |  | 1 | 2 |  |
| [`2019-yang-stasn`](2019-yang-stasn.yaml) | method | Yang et al. | 2019 | STASN | 26 | 24 | 1 | 1 |  |
| [`2019-zhang-casia-surf`](2019-zhang-casia-surf.yaml) | dataset | Zhang et al. | 2019 |  | 0 |  |  |  |  |
| [`2019-zhang-feathernets`](2019-zhang-feathernets.yaml) | method | Zhang et al. | 2019 | FeatherNets | 0 |  |  |  |  |
| [`2020-almeida-patch-cnn-sensor-loss`](2020-almeida-patch-cnn-sensor-loss.yaml) | method | Almeida et al. | 2020 | Patch-based CNN with sensor-aware loss | 8 | 4 | 2 | 2 |  |
| [`2020-baweja-pseudo-negative-anomaly`](2020-baweja-pseudo-negative-anomaly.yaml) | method | Baweja et al. | 2020 | Anomaly detection with pseudo-negative sampling | 0 |  |  |  |  |
| [`2020-feng-spoof-cue-learning`](2020-feng-spoof-cue-learning.yaml) | method | Feng et al. | 2020 | Spoof cue learning framework | 14 | 12 | 1 | 1 |  |
| [`2020-george-mc-cnn`](2020-george-mc-cnn.yaml) | method | George et al. | 2020 | MC-CNN | 0 |  |  |  |  |
| [`2020-heusch-mc-pixbis-swir`](2020-heusch-mc-pixbis-swir.yaml) | method | Heusch et al. | 2020 | MC-PixBiS with SWIR image differences | 0 |  |  |  |  |
| [`2020-jia-ssdg`](2020-jia-ssdg.yaml) | method | Jia et al. | 2020 | SSDG | 20 | 6 | 6 | 4 | 4 |
| [`2020-liu-stdn`](2020-liu-stdn.yaml) | method | Liu et al. | 2020 | STDN | 12 | 12 |  |  |  |
| [`2020-ming-survey`](2020-ming-survey.yaml) | review | Ming et al. | 2020 |  | 0 |  |  |  |  |
| [`2020-qin-aim-fas`](2020-qin-aim-fas.yaml) | method | Qin et al. | 2020 | AIM-FAS | 0 |  |  |  |  |
| [`2020-saha-domain-agnostic-features`](2020-saha-domain-agnostic-features.yaml) | method | Saha et al. | 2020 | Domain agnostic feature learning | 9 | 2 | 2 | 3 | 2 |
| [`2020-shao-rfm`](2020-shao-rfm.yaml) | method | Shao et al. | 2020 | Regularized Fine-grained Meta-learning | 8 | 2 | 2 | 2 | 2 |
| [`2020-tu-gfa-cnn`](2020-tu-gfa-cnn.yaml) | method | Tu et al. | 2020 | GFA-CNN | 19 | 12 | 1 | 3 | 3 |
| [`2020-wang-dr-net-md-net`](2020-wang-dr-net-md-net.yaml) | method | Wang et al. | 2020 | Multi-domain disentangled representation learning (DR-Net and MD-Net) | 24 | 7 | 7 | 5 | 5 |
| [`2020-wang-fas-sgtd`](2020-wang-fas-sgtd.yaml) | method | Wang et al. | 2020 | FAS-SGTD | 14 | 12 | 1 | 1 |  |
| [`2020-yu-bcn`](2020-yu-bcn.yaml) | method | Yu et al. | 2020 | Bilateral Convolutional Networks (BCN) | 14 | 12 | 1 | 1 |  |
| [`2020-yu-cdcn`](2020-yu-cdcn.yaml) | method | Yu et al. | 2020 | CDCN | 28 | 24 | 2 | 2 |  |
| [`2020-yu-multi-modal-cdcn`](2020-yu-multi-modal-cdcn.yaml) | method | Yu et al. | 2020 | Multi-Modal CDCN | 0 |  |  |  |  |
| [`2020-zhang-casia-surf`](2020-zhang-casia-surf.yaml) | dataset | Zhang et al. | 2020 |  | 12 | 12 |  |  |  |
| [`2020-zhang-celeba-spoof`](2020-zhang-celeba-spoof.yaml) | dataset | Zhang et al. | 2020 |  | 0 |  |  |  |  |
| [`2020-zhang-disentangled-representation`](2020-zhang-disentangled-representation.yaml) | method | Zhang et al. | 2020 | Disentangled representation learning | 14 | 12 | 1 | 1 |  |
| [`2021-cai-drl-fas`](2021-cai-drl-fas.yaml) | method | Cai et al. | 2021 | DRL-FAS | 21 | 12 | 3 | 5 | 1 |
| [`2021-chen-camera-invariant`](2021-chen-camera-invariant.yaml) | method | Chen et al. | 2021 | Camera invariant feature learning | 20 | 12 | 3 | 3 | 2 |
| [`2021-chen-d2am`](2021-chen-d2am.yaml) | method | Chen et al. | 2021 | D2AM | 12 | 4 | 4 | 2 | 2 |
| [`2021-deb-ssr-fcn`](2021-deb-ssr-fcn.yaml) | method | Deb and Jain | 2021 | SSR-FCN | 14 | 12 | 1 | 1 |  |
| [`2021-george-cmfl`](2021-george-cmfl.yaml) | method | George and Marcel | 2021 | CMFL | 0 |  |  |  |  |
| [`2021-george-mccnn-occl`](2021-george-mccnn-occl.yaml) | method | George and Marcel | 2021 | MCCNN(BCE+OCCL)-GMM | 0 |  |  |  |  |
| [`2021-george-vitranzfas`](2021-george-vitranzfas.yaml) | method | George and Marcel | 2021 | ViTranZFAS | 0 |  |  |  |  |
| [`2021-liu-anrl`](2021-liu-anrl.yaml) | method | Liu et al. | 2021 | ANRL | 12 | 4 | 4 | 2 | 2 |
| [`2021-liu-casia-surf-cefa`](2021-liu-casia-surf-cefa.yaml) | dataset | Liu et al. | 2021 |  | 12 | 12 |  |  |  |
| [`2021-liu-cross-ethnicity-challenge`](2021-liu-cross-ethnicity-challenge.yaml) | comparative | Liu et al. | 2021 |  | 0 |  |  |  |  |
| [`2021-liu-drdg`](2021-liu-drdg.yaml) | method | Liu et al. | 2021 | DRDG | 12 | 4 | 4 | 2 | 2 |
| [`2021-rostami-nacl`](2021-rostami-nacl.yaml) | method | Rostami et al. | 2021 | NACL | 0 |  |  |  |  |
| [`2021-wang-self-domain-adaptation`](2021-wang-self-domain-adaptation.yaml) | method | Wang et al. | 2021 | Self-domain adaptation | 0 |  |  |  |  |
| [`2021-yu-dc-cdn`](2021-yu-dc-cdn.yaml) | method | Yu et al. | 2021 | DC-CDN | 14 | 12 | 1 | 1 |  |
| [`2021-yu-nas-fas`](2021-yu-nas-fas.yaml) | method | Yu et al. | 2021 | NAS-FAS | 28 | 16 | 4 | 4 | 4 |
| [`2021-yu-pyramid-supervision`](2021-yu-pyramid-supervision.yaml) | method | Yu et al. | 2021 | Pyramid supervision | 40 | 28 | 4 | 4 | 4 |
| [`2021-yu-transrppg`](2021-yu-transrppg.yaml) | method | Yu et al. | 2021 | TransRPPG | 0 |  |  |  |  |
| [`2021-zhang-dcn`](2021-zhang-dcn.yaml) | method | Zhang et al. | 2021 | DCN | 14 | 12 | 1 | 1 |  |
| [`2022-abdullakutty-clbp-deep-fusion`](2022-abdullakutty-clbp-deep-fusion.yaml) | method | Abdullakutty et al. | 2022 | CLBP and deep feature fusion | 8 |  | 4 | 4 |  |
| [`2022-benlamoudi-bs-cnn-mv`](2022-benlamoudi-bs-cnn-mv.yaml) | method | Benlamoudi et al. | 2022 | BS-CNN+MV | 10 |  | 3 | 4 | 3 |
| [`2022-bian-megc`](2022-bian-megc.yaml) | method | Bian et al. | 2022 | MEGC | 2 |  | 1 | 1 |  |
| [`2022-cai-meta-pattern`](2022-cai-meta-pattern.yaml) | method | Cai et al. | 2022 | HFN+MP | 12 | 4 | 4 | 2 | 2 |
| [`2022-fang-crma`](2022-fang-crma.yaml) | dataset | Fang et al. | 2022 |  | 14 |  | 7 |  | 7 |
| [`2022-fang-lmfd-pad`](2022-fang-lmfd-pad.yaml) | method | Fang et al. | 2022 | LMFD-PAD | 20 | 14 | 2 | 2 | 2 |
| [`2022-guo-fas-wrapper`](2022-guo-fas-wrapper.yaml) | method | Guo et al. | 2022 | FAS-wrapper | 12 | 12 |  |  |  |
| [`2022-huang-vitaf`](2022-huang-vitaf.yaml) | method | Huang et al. | 2022 | ViTAF* | 0 |  |  |  |  |
| [`2022-kong-se-resnet50`](2022-kong-se-resnet50.yaml) | method | Kong et al. | 2022 | SE-ResNet50 | 5 |  | 2 | 3 |  |
| [`2022-kumar-unet-alexnet`](2022-kumar-unet-alexnet.yaml) | method | Kumar et al. | 2022 | U-Net + AlexNet | 0 |  |  |  |  |
| [`2022-li-one-class-knowledge-distillation`](2022-li-one-class-knowledge-distillation.yaml) | method | Li et al. | 2022 | One-class knowledge distillation | 0 |  |  |  |  |
| [`2022-liu-ccl`](2022-liu-ccl.yaml) | method | Liu et al. | 2022 | CCL | 0 |  |  |  |  |
| [`2022-liu-fghv`](2022-liu-fghv.yaml) | method | Liu et al. | 2022 | FGHV | 8 | 2 | 2 | 2 | 2 |
| [`2022-liu-ma-vit`](2022-liu-ma-vit.yaml) | method | Liu and Liang | 2022 | MA-ViT | 0 |  |  |  |  |
| [`2022-liu-phystd`](2022-liu-phystd.yaml) | method | Liu and Liu | 2022 | PhySTD | 12 | 12 |  |  |  |
| [`2022-liu-two-stage-cascade`](2022-liu-two-stage-cascade.yaml) | method | Liu et al. | 2022 | two-stage cascade framework | 0 |  |  |  |  |
| [`2022-ming-vitranspad`](2022-ming-vitranspad.yaml) | method | Ming et al. | 2022 | ViTransPAD | 16 | 13 | 1 | 1 | 1 |
| [`2022-muhtasim-patch-based-cnn-lstm`](2022-muhtasim-patch-based-cnn-lstm.yaml) | method | Muhtasim et al. | 2022 | Patch-Based Modified CNN with LSTM | 4 |  | 2 | 2 |  |
| [`2022-qin-meta-teacher`](2022-qin-meta-teacher.yaml) | method | Qin et al. | 2022 | Meta-Teacher (MT-FAS) | 40 | 28 | 4 | 4 | 4 |
| [`2022-rusia-color-lbp-transfer-learning`](2022-rusia-color-lbp-transfer-learning.yaml) | method | Rusia and Singh | 2022 | Color-based LBP and CNN transfer learning | 0 |  |  |  |  |
| [`2022-wang-dual-stage-disentanglement`](2022-wang-dual-stage-disentanglement.yaml) | method | Wang et al. | 2022 | dual-stage disentangled representation learning | 0 |  |  |  |  |
| [`2022-wang-patchnet`](2022-wang-patchnet.yaml) | method | Wang et al. | 2022 | PatchNet | 24 | 14 | 3 | 5 | 2 |
| [`2022-wang-ssan`](2022-wang-ssan.yaml) | method | Wang et al. | 2022 | SSAN | 21 | 6 | 7 | 4 | 4 |
| [`2022-wu-dsdg`](2022-wu-dsdg.yaml) | method | Wu et al. | 2022 | DSDG | 14 | 12 | 1 | 1 |  |
| [`2022-yu-survey`](2022-yu-survey.yaml) | review | Yu et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-zhang-frt-pad`](2022-zhang-frt-pad.yaml) | method | Zhang et al. | 2022 | FRT-PAD | 8 | 2 | 2 | 2 | 2 |
| [`2022-zhou-amel`](2022-zhou-amel.yaml) | method | Zhou et al. | 2022 | AMEL | 12 | 4 | 4 | 2 | 2 |
| [`2022-zhou-gda`](2022-zhou-gda.yaml) | method | Zhou et al. | 2022 | Generative Domain Adaptation (GDA) | 0 |  |  |  |  |
| [`2023-alassafi-interpolation-image-diffusion-mobilenet`](2023-alassafi-interpolation-image-diffusion-mobilenet.yaml) | method | Alassafi et al. | 2023 | Interpolation-based image diffusion with MobileNet | 6 |  | 3 | 3 |  |
| [`2023-arashloo-localised-mkl`](2023-arashloo-localised-mkl.yaml) | method | Arashloo | 2023 | Localised MKL | 3 | 3 |  |  |  |
| [`2023-cai-dcdca-ppcr`](2023-cai-dcdca-ppcr.yaml) | method | Cai et al. | 2023 | ViT-DCDCA-PPCR | 0 |  |  |  |  |
| [`2023-chen-advfas`](2023-chen-advfas.yaml) | method | Chen et al. | 2023 | AdvFAS | 0 |  |  |  |  |
| [`2023-fang-suhifimask-challenge`](2023-fang-suhifimask-challenge.yaml) | comparative | Fang et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-fang-synfacepad-2023`](2023-fang-synfacepad-2023.yaml) | comparative | Fang et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-fang-synthaspoof`](2023-fang-synthaspoof.yaml) | dataset | Fang et al. | 2023 |  | 24 | 6 | 6 | 6 | 6 |
| [`2023-hernandez-ortega-survey`](2023-hernandez-ortega-survey.yaml) | review | Hernandez-Ortega et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-hong-dgua-fas`](2023-hong-dgua-fas.yaml) | method | Hong et al. | 2023 | DGUA-FAS | 12 | 5 | 5 | 1 | 1 |
| [`2023-huber-explainability-gender-bias`](2023-huber-explainability-gender-bias.yaml) | comparative | Huber et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-khairnar-survey`](2023-khairnar-survey.yaml) | review | Khairnar et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-lee-convit`](2023-lee-convit.yaml) | method | Lee et al. | 2023 | ConViT-based framework | 16 | 4 | 4 | 4 | 4 |
| [`2023-li-multimodal-disentanglement`](2023-li-multimodal-disentanglement.yaml) | method | Li et al. | 2023 | Multi-modal disentanglement network | 0 |  |  |  |  |
| [`2023-liu-fm-vit`](2023-liu-fm-vit.yaml) | method | Liu et al. | 2023 | FM-ViT | 0 |  |  |  |  |
| [`2023-muhammad-deep-ensemble-frame-skipping`](2023-muhammad-deep-ensemble-frame-skipping.yaml) | method | Muhammad et al. | 2023 | Deep ensemble learning with frame skipping (Meta-Model) | 8 | 2 | 2 | 2 | 2 |
| [`2023-muhammad-dgs`](2023-muhammad-dgs.yaml) | method | Muhammad and Oussalah | 2023 | DGS | 18 | 12 | 2 | 3 | 1 |
| [`2023-solomon-fass`](2023-solomon-fass.yaml) | method | Solomon and Cios | 2023 | FASS | 34 | 24 | 4 | 4 | 2 |
| [`2023-srivatsan-flip`](2023-srivatsan-flip.yaml) | method | Srivatsan et al. | 2023 | FLIP | 0 |  |  |  |  |
| [`2023-sun-sa-fas`](2023-sun-sa-fas.yaml) | method | Sun et al. | 2023 | SA-FAS | 16 | 4 | 4 | 4 | 4 |
| [`2023-wang-epcr`](2023-wang-epcr.yaml) | method | Wang et al. | 2023 | EPCR | 28 | 16 | 4 | 4 | 4 |
| [`2023-wang-wfas`](2023-wang-wfas.yaml) | comparative | Wang et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-yu-flexible-modal`](2023-yu-flexible-modal.yaml) | comparative | Yu et al. | 2023 |  | 0 |  |  |  |  |
| [`2023-yue-cdftn`](2023-yue-cdftn.yaml) | method | Yue et al. | 2023 | CDFTN | 0 |  |  |  |  |
| [`2023-zhou-iadg`](2023-zhou-iadg.yaml) | method | Zhou et al. | 2023 | IADG | 12 | 4 | 4 | 2 | 2 |
| [`2024-cai-s-adapter`](2024-cai-s-adapter.yaml) | method | Cai et al. | 2024 | S-Adapter | 24 | 16 | 4 | 2 | 2 |
| [`2024-fang-cf-pad`](2024-fang-cf-pad.yaml) | method | Fang and Damer | 2024 | CF-PAD | 24 | 7 | 7 | 5 | 5 |
| [`2024-fang-fairswap`](2024-fang-fairswap.yaml) | method | Fang et al. | 2024 | FairSWAP | 0 |  |  |  |  |
| [`2024-fang-suhifimask`](2024-fang-suhifimask.yaml) | dataset | Fang et al. | 2024 |  | 6 |  | 3 | 3 |  |
| [`2024-he-spsc-sdsc`](2024-he-spsc-sdsc.yaml) | method | He et al. | 2024 | SPSC and SDSC augmentation | 0 |  |  |  |  |
| [`2024-hu-dhu`](2024-hu-dhu.yaml) | method | Hu et al. | 2024 | DHU | 0 |  |  |  |  |
| [`2024-hu-hpdr`](2024-hu-hpdr.yaml) | method | Hu et al. | 2024 | HPDR | 12 | 4 | 4 | 2 | 2 |
| [`2024-huang-ifast`](2024-huang-ifast.yaml) | method | Huang et al. | 2024 | IFAST | 0 |  |  |  |  |
| [`2024-huang-oc-scmnet`](2024-huang-oc-scmnet.yaml) | method | Huang et al. | 2024 | OC-SCMNet | 18 | 14 | 3 | 1 |  |
| [`2024-jha-gw-lbp`](2024-jha-gw-lbp.yaml) | method | Jha et al. | 2024 | GW-LBP | 0 |  |  |  |  |
| [`2024-keresh-vit-dino`](2024-keresh-vit-dino.yaml) | method | Keresh and Shamoi | 2024 | ViT (DINO) | 0 |  |  |  |  |
| [`2024-kim-eclips`](2024-kim-eclips.yaml) | method | Kim et al. | 2024 | ECLIPS | 8 | 2 | 2 | 2 | 2 |
| [`2024-kong-dtda`](2024-kong-dtda.yaml) | method | Kong et al. | 2024 | DTDA | 12 | 4 | 4 | 2 | 2 |
| [`2024-kong-m3fas`](2024-kong-m3fas.yaml) | method | Kong et al. | 2024 | M3FAS | 0 |  |  |  |  |
| [`2024-le-gac-fas`](2024-le-gac-fas.yaml) | method | Le and Woo | 2024 | GAC-FAS | 20 | 6 | 6 | 4 | 4 |
| [`2024-lin-mmdg`](2024-lin-mmdg.yaml) | method | Lin et al. | 2024 | MMDG | 0 |  |  |  |  |
| [`2024-liu-cfpl`](2024-liu-cfpl.yaml) | method | Liu et al. | 2024 | CFPL | 8 | 2 | 2 | 2 | 2 |
| [`2024-madi-cnn-lpq`](2024-madi-cnn-lpq.yaml) | method | Madi et al. | 2024 | CNN-LPQ | 0 |  |  |  |  |
| [`2024-mu-teg-dg`](2024-mu-teg-dg.yaml) | method | Mu et al. | 2024 | TeG-DG | 14 | 4 | 4 | 4 | 2 |
| [`2024-muhammad-meta-model`](2024-muhammad-meta-model.yaml) | method | Muhammad et al. | 2024 | Meta-Model (Stacked) | 18 | 4 | 6 | 4 | 4 |
| [`2024-muhammad-saliency-video-summarization`](2024-muhammad-saliency-video-summarization.yaml) | method | Muhammad et al. | 2024 | saliency-based video summarization | 12 | 4 | 4 | 2 | 2 |
| [`2024-narayan-hyp-oc`](2024-narayan-hyp-oc.yaml) | method | Narayan and Patel | 2024 | Hyp-OC | 19 | 4 | 5 | 5 | 5 |
| [`2024-ramachandra-voxatnnet`](2024-ramachandra-voxatnnet.yaml) | method | Ramachandra et al. | 2024 | VoxAtnNet | 0 |  |  |  |  |
| [`2024-song-rebalanced-contrastive`](2024-song-rebalanced-contrastive.yaml) | method | Song et al. | 2024 | re-balanced contrastive learning | 0 |  |  |  |  |
| [`2024-sundharam-occlusion-reevaluation`](2024-sundharam-occlusion-reevaluation.yaml) | comparative | Sundharam et al. | 2024 |  | 4 |  |  | 4 |  |
| [`2024-vetrekar-multispectral-fusion`](2024-vetrekar-multispectral-fusion.yaml) | method | Vetrekar et al. | 2024 | Multispectral LBP + SVM with score fusion and image fusion | 0 |  |  |  |  |
| [`2024-wang-ade`](2024-wang-ade.yaml) | method | Wang et al. | 2024 | Adaptive Domain-specific Experts (ADE) | 8 | 2 | 2 | 2 | 2 |
| [`2024-xu-remote-fas-principles`](2024-xu-remote-fas-principles.yaml) | comparative | Xu et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-yang-aavit`](2024-yang-aavit.yaml) | method | Yang et al. | 2024 | AAViT | 3 |  |  | 3 |  |
| [`2024-yang-dlif`](2024-yang-dlif.yaml) | method | Yang et al. | 2024 | DLIF | 12 | 4 | 4 | 2 | 2 |
| [`2024-yu-ama-m2a2e`](2024-yu-ama-m2a2e.yaml) | method | Yu et al. | 2024 | ViT+AMA+M2A2E | 0 |  |  |  |  |
| [`2024-yu-joint-spoofing-forgery-benchmark`](2024-yu-joint-spoofing-forgery-benchmark.yaml) | comparative | Yu et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-zhou-ttdg`](2024-zhou-ttdg.yaml) | method | Zhou et al. | 2024 | TTDG | 20 | 6 | 6 | 4 | 4 |
| [`2025-balykin-paired-sampling-contrastive`](2025-balykin-paired-sampling-contrastive.yaml) | method | Balykin et al. | 2025 | Paired-Sampling Contrastive Framework | 0 |  |  |  |  |
| [`2025-cai-fas-aug`](2025-cai-fas-aug.yaml) | method | Cai et al. | 2025 | FAS-Aug | 12 | 4 | 4 | 2 | 2 |
| [`2025-chen-mmfas`](2025-chen-mmfas.yaml) | method | Chen et al. | 2025 | mmFAS | 0 |  |  |  |  |
| [`2025-ersan-rgb-thermal-fusion`](2025-ersan-rgb-thermal-fusion.yaml) | method | Ersan et al. | 2025 | RGB-thermal image fusion with YOLOv8-Face | 0 |  |  |  |  |
| [`2025-feng-dinov2-registers`](2025-feng-dinov2-registers.yaml) | method | Feng et al. | 2025 | DINOv2 with registers | 0 |  |  |  |  |
| [`2025-feng-vit-intermediate-features`](2025-feng-vit-intermediate-features.yaml) | method | Feng et al. | 2025 | ViT intermediate features | 24 | 24 |  |  |  |
| [`2025-finke-ct-lstm`](2025-finke-ct-lstm.yaml) | method | Finke and Dmitrienko | 2025 | C&T-LSTM | 2 | 2 |  |  |  |
| [`2025-ge-difffas`](2025-ge-difffas.yaml) | method | Ge et al. | 2025 | DiffFAS | 20 | 6 | 6 | 4 | 4 |
| [`2025-gonzalez-soler-avg-dino-clip`](2025-gonzalez-soler-avg-dino-clip.yaml) | method | Gonzalez-Soler et al. | 2025 | AVG[DINO(ViT-L-14), CLIP(ViT-L-14)] | 20 | 14 | 2 | 2 | 2 |
| [`2025-hsu-mfas-danet`](2025-hsu-mfas-danet.yaml) | method | Hsu et al. | 2025 | MFAS-DANet | 0 |  |  |  |  |
| [`2025-huang-slip`](2025-huang-slip.yaml) | method | Huang et al. | 2025 | SLIP | 20 | 14 | 2 | 2 | 2 |
| [`2025-huang-ssfdanet`](2025-huang-ssfdanet.yaml) | method | Huang et al. | 2025 | ssFDANet | 18 | 14 | 3 | 1 |  |
| [`2025-iwamatsu-backdoor-poisoning-attack`](2025-iwamatsu-backdoor-poisoning-attack.yaml) | method | Iwamatsu et al. | 2025 | Backdoor poisoning attack | 0 |  |  |  |  |
| [`2025-jiang-reinforcement-fine-tuning`](2025-jiang-reinforcement-fine-tuning.yaml) | method | Jiang et al. | 2025 | Reinforcement fine-tuning-based face anti-spoofing | 0 |  |  |  |  |
| [`2025-jung-gd-fas`](2025-jung-gd-fas.yaml) | method | Jung et al. | 2025 | GD-FAS | 12 | 4 | 4 | 2 | 2 |
| [`2025-komaty-chatgpt-pad`](2025-komaty-chatgpt-pad.yaml) | comparative | Komaty et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-li-eca-icd`](2025-li-eca-icd.yaml) | method | Li et al. | 2025 | ECA + ICD | 13 | 12 | 1 |  |  |
| [`2025-li-ota`](2025-li-ota.yaml) | method | Li et al. | 2025 | OTA | 16 | 4 | 4 | 4 | 4 |
| [`2025-li-svlp-il`](2025-li-svlp-il.yaml) | method | Li et al. | 2025 | SVLP-IL | 8 | 2 | 2 | 2 | 2 |
| [`2025-lin-instructflip`](2025-lin-instructflip.yaml) | method | Lin et al. | 2025 | InstructFLIP | 0 |  |  |  |  |
| [`2025-long-ag-fas`](2025-long-ag-fas.yaml) | method | Long et al. | 2025 | AG-FAS | 12 | 4 | 4 | 2 | 2 |
| [`2025-long-ca-fas`](2025-long-ca-fas.yaml) | method | Long et al. | 2025 | CA-FAS | 8 | 2 | 2 | 2 | 2 |
| [`2025-ma-big-moe`](2025-ma-big-moe.yaml) | method | Ma et al. | 2025 | BIG-MoE | 0 |  |  |  |  |
| [`2025-ozgur-foundpad`](2025-ozgur-foundpad.yaml) | method | Ozgur et al. | 2025 | FoundPAD | 48 | 14 | 14 | 10 | 10 |
| [`2025-raha-lightweight-cnn`](2025-raha-lightweight-cnn.yaml) | method | Raha and Chae | 2025 | Light-weight CNN liveness detection | 0 |  |  |  |  |
| [`2025-shadman-ensemble-cam`](2025-shadman-ensemble-cam.yaml) | method | Shadman et al. | 2025 | Ensemble-CAM | 0 |  |  |  |  |
| [`2025-shi-shield`](2025-shi-shield.yaml) | comparative | Shi et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-sokolov-optical-flow`](2025-sokolov-optical-flow.yaml) | method | Sokolov et al. | 2025 | Cooperative face liveness detection from optical flow | 0 |  |  |  |  |
| [`2025-wang-fs-vfm`](2025-wang-fs-vfm.yaml) | method | Wang et al. | 2025 | FS-VFM | 48 | 12 | 12 | 12 | 12 |
| [`2025-xie-suede`](2025-xie-suede.yaml) | method | Xie et al. | 2025 | SUEDE | 0 |  |  |  |  |
| [`2025-xing-survey`](2025-xing-survey.yaml) | review | Xing et al. | 2025 |  | 0 |  |  |  |  |
| [`2025-yang-dadm`](2025-yang-dadm.yaml) | method | Yang et al. | 2025 | DADM | 0 |  |  |  |  |
| [`2025-yang-g2v2former`](2025-yang-g2v2former.yaml) | method | Yang et al. | 2025 | G2V2former | 12 | 4 | 4 | 2 | 2 |
| [`2025-yu-mvp-fas`](2025-yu-mvp-fas.yaml) | method | Yu et al. | 2025 | MVP-FAS | 8 | 2 | 2 | 2 | 2 |
| [`2025-yu-vp-fas`](2025-yu-vp-fas.yaml) | method | Yu et al. | 2025 | VP-FAS | 0 |  |  |  |  |
| [`2025-zhang-dpm`](2025-zhang-dpm.yaml) | method | Zhang et al. | 2025 | Dual Probabilistic Modeling (DPM) | 14 | 12 | 1 | 1 |  |
| [`2025-zhang-i-fas`](2025-zhang-i-fas.yaml) | method | Zhang et al. | 2025 | I-FAS | 8 | 2 | 2 | 2 | 2 |
| [`2025-zhang-sptd`](2025-zhang-sptd.yaml) | method | Zhang et al. | 2025 | SPTD | 0 |  |  |  |  |
| [`2025-zhou-rma`](2025-zhou-rma.yaml) | method | Zhou et al. | 2025 | Reference-free Multi-level Alignment (RMA) | 0 |  |  |  |  |
| [`2026-chi-tdsl`](2026-chi-tdsl.yaml) | method | Chi et al. | 2026 | TDSL | 0 |  |  |  |  |
| [`2026-chong-ctnet`](2026-chong-ctnet.yaml) | method | Chong et al. | 2026 | CTNet | 0 |  |  |  |  |
| [`2026-feng-vision-foundation-models`](2026-feng-vision-foundation-models.yaml) | comparative | Feng et al. | 2026 |  | 72 | 19 | 19 | 17 | 17 |
| [`2026-gallin-martel-dino-vpt`](2026-gallin-martel-dino-vpt.yaml) | method | Gallin-Martel et al. | 2026 | DINO-VPT | 8 | 2 | 2 | 2 | 2 |
| [`2026-gao-fma-net`](2026-gao-fma-net.yaml) | method | Gao et al. | 2026 | FMA-Net | 0 |  |  |  |  |
| [`2026-guo-ccpe`](2026-guo-ccpe.yaml) | method | Guo et al. | 2026 | CCPE | 8 | 2 | 2 | 2 | 2 |
| [`2026-huang-ldcformer`](2026-huang-ldcformer.yaml) | method | Huang et al. | 2026 | LDCformer | 24 | 16 | 4 | 2 | 2 |
| [`2026-ibrahim-dinofas`](2026-ibrahim-dinofas.yaml) | method | Ibrahim et al. | 2026 | DINOFAS | 20 | 14 | 2 | 2 | 2 |
| [`2026-ibsen-spatial-consistency-check`](2026-ibsen-spatial-consistency-check.yaml) | method | Ibsen et al. | 2026 | spatial consistency check | 0 |  |  |  |  |
| [`2026-jabbar-flow-augmentation-distillation`](2026-jabbar-flow-augmentation-distillation.yaml) | method | Jabbar et al. | 2026 | Flow augmentation with knowledge distillation | 3 |  |  | 3 |  |
| [`2026-jiang-compositional-forensic-visual-prompting`](2026-jiang-compositional-forensic-visual-prompting.yaml) | method | Jiang et al. | 2026 | compositional forensic visual prompt learning | 0 |  |  |  |  |
| [`2026-jiang-knowledge-based-prompt-learning`](2026-jiang-knowledge-based-prompt-learning.yaml) | method | Jiang et al. | 2026 | knowledge-based prompt learning | 0 |  |  |  |  |
| [`2026-jiang-unknown-spoof-prompts`](2026-jiang-unknown-spoof-prompts.yaml) | method | Jiang et al. | 2026 | unknown spoof prompt learning | 0 |  |  |  |  |
| [`2026-jung-pcgan-pmn`](2026-jung-pcgan-pmn.yaml) | method | Jung et al. | 2026 | PCGAN + PMN | 8 | 2 | 2 | 2 | 2 |
| [`2026-khan-caso-pad`](2026-khan-caso-pad.yaml) | method | Khan | 2026 | CASO-PAD | 2 |  |  | 2 |  |
| [`2026-kuznetsov-attacknet`](2026-kuznetsov-attacknet.yaml) | method | Kuznetsov et al. | 2026 | AttackNet V2.2 | 0 |  |  |  |  |
| [`2026-larey-disparity-model`](2026-larey-disparity-model.yaml) | method | Larey et al. | 2026 | Disparity Model | 0 |  |  |  |  |
| [`2026-lin-rise`](2026-lin-rise.yaml) | method | Lin et al. | 2026 | RiSe | 0 |  |  |  |  |
| [`2026-lorenz-linear-probing-benchmark`](2026-lorenz-linear-probing-benchmark.yaml) | comparative | Lorenz et al. | 2026 |  | 27 | 27 |  |  |  |
| [`2026-lorenz-lora-pad-benchmark`](2026-lorenz-lora-pad-benchmark.yaml) | comparative | Lorenz et al. | 2026 |  | 46 | 46 |  |  |  |
| [`2026-ma-mmda`](2026-ma-mmda.yaml) | method | Ma et al. | 2026 | MMDA | 0 |  |  |  |  |
| [`2026-ma-pa-fas`](2026-ma-pa-fas.yaml) | method | Ma et al. | 2026 | PA-FAS | 0 |  |  |  |  |
| [`2026-manasa-nylon-face-mask`](2026-manasa-nylon-face-mask.yaml) | dataset | Manasa et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-ntung-vit-cnn-bias`](2026-ntung-vit-cnn-bias.yaml) | comparative | Ntung et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-ozgur-tpo`](2026-ozgur-tpo.yaml) | dataset | Ozgur et al. | 2026 |  | 36 | 10 | 10 | 8 | 8 |
| [`2026-pararajasingham-combined-feature-pipelines`](2026-pararajasingham-combined-feature-pipelines.yaml) | comparative | Pararajasingham | 2026 |  | 0 |  |  |  |  |
| [`2026-ramachandra-decouppad-fas`](2026-ramachandra-decouppad-fas.yaml) | method | Ramachandra et al. | 2026 | DeCoupPAD-FAS++ | 0 |  |  |  |  |
| [`2026-sun-mps-vqc`](2026-sun-mps-vqc.yaml) | method | Sun et al. | 2026 | MPS-VQC | 0 |  |  |  |  |
| [`2026-wang-faceshield`](2026-wang-faceshield.yaml) | method | Wang et al. | 2026 | FaceShield | 0 |  |  |  |  |
| [`2026-wang-fas-r1`](2026-wang-fas-r1.yaml) | method | Wang et al. | 2026 | FAS-R1 | 0 |  |  |  |  |
| [`2026-yu-grounding-aware-judge-reward`](2026-yu-grounding-aware-judge-reward.yaml) | method | Yu and Yu | 2026 | grounding-aware judge reward RL | 0 |  |  |  |  |
| [`2026-yu-mfad`](2026-yu-mfad.yaml) | method | Yu et al. | 2026 | MFAD | 0 |  |  |  |  |
| [`2026-yusuf-cp-jepa`](2026-yusuf-cp-jepa.yaml) | method | Yusuf et al. | 2026 | CP-JEPA | 24 | 7 | 7 | 5 | 5 |
| [`2026-zhang-cepl`](2026-zhang-cepl.yaml) | method | Zhang et al. | 2026 | CEPL | 8 | 2 | 2 | 2 | 2 |
| [`2026-zhang-tar-fas`](2026-zhang-tar-fas.yaml) | method | Zhang et al. | 2026 | TAR-FAS | 0 |  |  |  |  |

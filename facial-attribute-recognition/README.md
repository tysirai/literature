# Facial attribute recognition

Papers on facial attribute recognition, where a model predicts several attributes of a face at once (glasses, beard, hair colour, smiling and others), and the results they report: 68 works (60 method papers, 2 comparative studies, 3 dataset papers, 3 reviews) and 70 values (40 on CelebA, 30 on LFWA). 26 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Two test sets are recorded, both with `accuracy`: the accuracy of the binary attributes averaged over the 40 attributes, in percent, as the paper prints it.

1. `CelebA`: CelebFaces Attributes, the test set (19,962 images).
2. `LFWA`: the LFW images with the 40 attributes of CelebA; the usual split has 6,263 training and 6,880 test images.

The first words of `protocol_stated` give the training set: `Trained on <training set>.` or `Training set not stated.`. A few values are cross-dataset (trained on CelebA and tested on LFWA, or the reverse) and are not comparable with the others.

Not recorded: a mean that the paper does not print, a mean error rate (it is given in the notes of the file and not converted), a mean over fewer than 40 attributes, the accuracy of single attributes, the balanced accuracy, F1, average precision and fairness measures, values obtained with a part of the training labels, linear-probe and zero-shot values, values on a split made by the authors, MAAD-Face, FairFace, UTKFace and other datasets, and ablation rows. A method paper has the values of its final models only; when it has several, each result names its model in `method`. The editing or generation of face attributes and the attributes of the whole person are other tasks; a work on fairness or on face representation learning that reports attribute accuracy on a face benchmark has `coverage: partial`.

Open points.

1. Several known works print only the mean error rate (MOON, AFFACT and others) and have no value here.
2. The LFWA split differs between papers: some state 6,880 test images, others 6,970, 6,571 or 4,080 (with a validation part). `protocol_stated` gives the count where the paper states it.
3. Papers on age, gender and race only, and fairness papers on single CelebA attributes, are in the topic with empty results.

The works are the candidates of a title search (OpenAlex and arXiv, 2026-12-25) that have an open full text. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | CelebA | LFWA |
|---|---|---|---|---|---|---|---|
| [`2015-liu-lnets-anet`](2015-liu-lnets-anet.yaml) | method | Liu et al. | 2015 | LNets+ANet | 2 | 1 | 1 |
| [`2016-dantcheva-survey`](2016-dantcheva-survey.yaml) | review | Dantcheva et al. | 2016 |  | 0 |  |  |
| [`2016-rozsa-separate-dcnns`](2016-rozsa-separate-dcnns.yaml) | method | Rozsa et al. | 2016 | Separate DCNN per attribute | 0 |  |  |
| [`2016-rudd-moon`](2016-rudd-moon.yaml) | method | Rudd et al. | 2016 | MOON | 0 |  |  |
| [`2016-wang-walk-and-learn`](2016-wang-walk-and-learn.yaml) | method | Wang et al. | 2016 | Walk and Learn | 2 | 1 | 1 |
| [`2016-zhong-off-the-shelf-cnn-features`](2016-zhong-off-the-shelf-cnn-features.yaml) | method | Zhong et al. | 2016 | Off-the-shelf CNN features | 0 |  |  |
| [`2017-gunther-affact`](2017-gunther-affact.yaml) | method | Gunther et al. | 2017 | AFFACT | 0 |  |  |
| [`2017-hand-mcnn-aux`](2017-hand-mcnn-aux.yaml) | method | Hand and Chellappa | 2017 | MCNN-AUX | 0 |  |  |
| [`2017-kalayeh-ssp-ssg`](2017-kalayeh-ssp-ssg.yaml) | method | Kalayeh et al. | 2017 | SSP + SSG | 0 |  |  |
| [`2017-lu-adaptive-feature-sharing`](2017-lu-adaptive-feature-sharing.yaml) | method | Lu et al. | 2017 | Fully-adaptive feature sharing | 5 | 5 |  |
| [`2017-ryu-inclusivefacenet`](2017-ryu-inclusivefacenet.yaml) | method | Ryu et al. | 2017 | InclusiveFaceNet | 0 |  |  |
| [`2018-aly-multi-label-networks`](2018-aly-multi-label-networks.yaml) | method | Aly and Yanikoglu | 2018 | VGG19 multi-task attribute groups | 1 |  | 1 |
| [`2018-cao-ps-mcnn-lc`](2018-cao-ps-mcnn-lc.yaml) | method | Cao et al. | 2018 | PS-MCNN-LC | 0 |  |  |
| [`2018-ding-paw`](2018-ding-paw.yaml) | method | Ding et al. | 2018 | PaW | 2 | 2 |  |
| [`2018-gonzalez-sosa-cots-soft-biometrics`](2018-gonzalez-sosa-cots-soft-biometrics.yaml) | comparative | Gonzalez-Sosa et al. | 2018 |  | 0 |  |  |
| [`2018-han-dmtl`](2018-han-dmtl.yaml) | method | Han et al. | 2018 | DMTL | 5 | 3 | 2 |
| [`2018-zhuang-mcfa`](2018-zhuang-mcfa.yaml) | method | Zhuang et al. | 2018 | MCFA | 2 | 1 | 1 |
| [`2019-ahmed-within-network-ensemble`](2019-ahmed-within-network-ensemble.yaml) | method | Ahmed and Yanikoglu | 2019 | Within-network ensemble | 2 | 1 | 1 |
| [`2019-fan-task-dependencies`](2019-fan-task-dependencies.yaml) | method | Fan et al. | 2019 | Multi-task learning using task dependencies | 0 |  |  |
| [`2019-jang-face-ssd`](2019-jang-face-ssd.yaml) | method | Jang et al. | 2019 | Face-SSD | 0 |  |  |
| [`2019-karkkainen-fairface`](2019-karkkainen-fairface.yaml) | dataset | Kärkkäinen and Joo | 2019 |  | 0 |  |  |
| [`2019-nian-feature-decoupling-gcn`](2019-nian-feature-decoupling-gcn.yaml) | method | Nian et al. | 2019 | Feature decoupling and graph convolutional networks | 2 | 1 | 1 |
| [`2019-rozsa-separate-attribute-networks`](2019-rozsa-separate-attribute-networks.yaml) | method | Rozsa et al. | 2019 | Separate attribute networks | 0 |  |  |
| [`2019-sethi-r-codean`](2019-sethi-r-codean.yaml) | method | Sethi et al. | 2019 | R-Codean autoencoder | 2 | 1 | 1 |
| [`2020-abate-mobilenetv2`](2020-abate-mobilenetv2.yaml) | method | Abate et al. | 2020 | MobileNetV2 fine-tuned | 0 |  |  |
| [`2020-arya-iiitm-face`](2020-arya-iiitm-face.yaml) | dataset | Arya et al. | 2020 |  | 0 |  |  |
| [`2020-bhattarai-auglabel`](2020-bhattarai-auglabel.yaml) | method | Bhattarai et al. | 2020 | AugLabel | 2 | 1 | 1 |
| [`2020-huang-clmle`](2020-huang-clmle.yaml) | method | Huang et al. | 2020 | CLMLE | 1 | 1 |  |
| [`2020-khan-rag-mcfp-dcnns`](2020-khan-rag-mcfp-dcnns.yaml) | method | Khan et al. | 2020 | RAG-MCFP-DCNNs | 0 |  |  |
| [`2020-mahbub-splitface`](2020-mahbub-splitface.yaml) | method | Mahbub et al. | 2020 | SPLITFACE | 10 | 5 | 5 |
| [`2020-sharma-slim-cnn`](2020-sharma-slim-cnn.yaml) | method | Sharma and Foroosh | 2020 | Slim-CNN | 1 | 1 |  |
| [`2020-zheng-survey`](2020-zheng-survey.yaml) | review | Zheng et al. | 2020 |  | 0 |  |  |
| [`2021-berrahal-abm-cnn`](2021-berrahal-abm-cnn.yaml) | method | Berrahal and Azizi | 2021 | ABM-CNN | 0 |  |  |
| [`2021-chen-mgg-net`](2021-chen-mgg-net.yaml) | method | Chen et al. | 2021 | MGG-Net | 2 | 1 | 1 |
| [`2021-duan-mtcn`](2021-duan-mtcn.yaml) | method | Duan et al. | 2021 | MTCN | 2 | 1 | 1 |
| [`2021-park-fd-vae`](2021-park-fd-vae.yaml) | method | Park et al. | 2021 | FD-VAE | 0 |  |  |
| [`2021-savchenko-multi-task-lightweight-cnn`](2021-savchenko-multi-task-lightweight-cnn.yaml) | method | Savchenko | 2021 | multi-task lightweight CNN | 0 |  |  |
| [`2021-shu-sspl`](2021-shu-sspl.yaml) | method | Shu et al. | 2021 | SSPL | 2 | 1 | 1 |
| [`2021-taherkhani-mtfap`](2021-taherkhani-mtfap.yaml) | method | Taherkhani et al. | 2021 | MTFAP | 0 |  |  |
| [`2022-banati-enhanced-mobilenetv2`](2022-banati-enhanced-mobilenetv2.yaml) | method | Banati et al. | 2022 | enhanced MobileNetV2 | 0 |  |  |
| [`2022-kawai-mm-cnn`](2022-kawai-mm-cnn.yaml) | method | Kawai et al. | 2022 | MM-CNN | 8 | 4 | 4 |
| [`2022-lin-fairgrape`](2022-lin-fairgrape.yaml) | method | Lin et al. | 2022 | FairGRAPE | 0 |  |  |
| [`2022-mao-dmm-cnn`](2022-mao-dmm-cnn.yaml) | method | Mao et al. | 2022 | DMM-CNN | 2 | 1 | 1 |
| [`2022-park-fscl`](2022-park-fscl.yaml) | method | Park et al. | 2022 | FSCL+ | 0 |  |  |
| [`2022-zheng-farl`](2022-zheng-farl.yaml) | method | Zheng et al. | 2022 | FaRL | 2 | 1 | 1 |
| [`2023-chiu-multi-exit`](2023-chiu-multi-exit.yaml) | method | Chiu et al. | 2023 | Multi-Exit (ME) training framework | 0 |  |  |
| [`2023-thamizharasan-end-to-end-irdp`](2023-thamizharasan-end-to-end-irdp.yaml) | method | Thamizharasan et al. | 2023 | end-to-end gender and age estimation from IRDP | 0 |  |  |
| [`2023-wu-lcploss`](2023-wu-lcploss.yaml) | method | Wu et al. | 2023 | LCPLoss | 0 |  |  |
| [`2023-yan-spl-net`](2023-yan-spl-net.yaml) | method | Yan et al. | 2023 | SPL-Net | 2 | 1 | 1 |
| [`2023-zeng-robust-fair-training`](2023-zeng-robust-fair-training.yaml) | method | Zeng et al. | 2023 | robust-fair training | 0 |  |  |
| [`2024-deandres-tame-chatgpt`](2024-deandres-tame-chatgpt.yaml) | comparative | Deandres-Tame et al. | 2024 |  | 0 |  |  |
| [`2024-hu-asd`](2024-hu-asd.yaml) | method | Hu et al. | 2024 | ASD | 2 | 1 | 1 |
| [`2024-qin-swinface`](2024-qin-swinface.yaml) | method | Qin et al. | 2024 | SwinFace | 1 | 1 |  |
| [`2024-ramachandran-meta-weighted-supcon`](2024-ramachandran-meta-weighted-supcon.yaml) | method | Ramachandran and Rattani | 2024 | self-supervised pipeline with meta-weighted SupCon | 0 |  |  |
| [`2024-sarridis-facex`](2024-sarridis-facex.yaml) | method | Sarridis et al. | 2024 | FaceX | 0 |  |  |
| [`2024-seraj-multi-task-resnet`](2024-seraj-multi-task-resnet.yaml) | method | Seraj and Talamonti | 2024 | multi-task ResNet | 0 |  |  |
| [`2024-yuan-dmtl`](2024-yuan-dmtl.yaml) | method | Yuan et al. | 2024 | DMTL | 0 |  |  |
| [`2025-cascone-slim-cnn-synthetic`](2025-cascone-slim-cnn-synthetic.yaml) | method | Cascone et al. | 2025 | Slim-CNN with synthetic data augmentation | 0 |  |  |
| [`2025-gao-far-amtn`](2025-gao-far-amtn.yaml) | method | Gao et al. | 2025 | FAR-AMTN | 2 | 1 | 1 |
| [`2025-ibrahem-review`](2025-ibrahem-review.yaml) | review | Ibrahem and Abdulazeez | 2025 |  | 0 |  |  |
| [`2025-liu-bnmr`](2025-liu-bnmr.yaml) | method | Liu et al. | 2025 | BNMR | 0 |  |  |
| [`2025-patel-dual-attention-kl`](2025-patel-dual-attention-kl.yaml) | method | Patel and Kisku | 2025 | Dual attention Inception-ResNet V1 with KL-divergence regularization | 0 |  |  |
| [`2025-wang-facebench`](2025-wang-facebench.yaml) | dataset | Wang et al. | 2025 |  | 0 |  |  |
| [`2025-wu-logicnet`](2025-wu-logicnet.yaml) | method | Wu et al. | 2025 | LogicNet | 0 |  |  |
| [`2026-aldahoul-facescanpaligemma`](2026-aldahoul-facescanpaligemma.yaml) | method | AlDahoul et al. | 2026 | FaceScanPaliGemma | 0 |  |  |
| [`2026-gao-mgmtn`](2026-gao-mgmtn.yaml) | method | Gao et al. | 2026 | MGMTN | 4 | 2 | 2 |
| [`2026-liu-transfa`](2026-liu-transfa.yaml) | method | Liu et al. | 2026 | TransFA | 2 | 1 | 1 |
| [`2026-majee-shasam`](2026-majee-shasam.yaml) | method | Majee and Iyer | 2026 | SHaSaM | 0 |  |  |

# Medical image classification

Papers on medical image classification over several kinds of images in one work (pathology, dermatoscopy, radiography, OCT, fundus, ultrasound, blood cell and kidney microscopy, abdominal CT), where a model gives the diagnostic label of an image, and the results they report on the MedMNIST benchmark: 157 works (126 method papers, 27 comparative studies, 4 dataset papers) and 2536 values (243 on PathMNIST, 155 on ChestMNIST, 307 on DermaMNIST, 198 on OCTMNIST, 236 on PneumoniaMNIST, 211 on RetinaMNIST, 189 on BreastMNIST, 222 on BloodMNIST, 163 on TissueMNIST, 202 on OrganAMNIST, 180 on OrganCMNIST, 230 on OrganSMNIST). 79 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

One benchmark and two metrics are recorded: the accuracy (`accuracy`) and the area under the ROC curve (`auroc`) on the test set of the twelve sets of 2D images of MedMNIST v2, both in percent. A paper that prints 0.909 is recorded as 90.9.

`protocol_stated` starts with three fixed sentences:

1. The split: `Official split.` when the paper says that it uses the split of the benchmark, or `Split not stated.`.
2. The size of the input images: `Size 28.` (the original images), `Size 224.` (resized from 28, or the larger images of MedMNIST+), another size, or `Size not stated.`.
3. The training: `Trained from scratch.`, `Pretrained.` (fine-tuned from weights learned on other data), `Frozen backbone.` (a classifier on frozen features) or `Training not stated.`.

The words of the paper follow: the backbone, the pretraining data, the number of runs. Two values are comparable only when the split, the size and the training agree.

Not recorded: the six sets of 3D images, the averages over the sets, other metrics (F1, precision, recall), other datasets, values on another split than the one of the benchmark, and values under another setting than supervised classification on the whole training set (few labels, federated or continual learning, noisy labels, corrupted test images, zero-shot classification). A method paper has the values of its final models only, at most three models and two input sizes; each result names its model in `method` when there are several. A comparative study has at most twelve models.

A work called fine-grained medical or biomedical classification is in this folder only when it reports on these sets. Papers on one kind of image that has its own task (chest X-ray, histopathology, retina, brain tumor) belong to the folder of that task.

The works were found on Semantic Scholar (2026-12-25): a search of titles and abstracts, and the papers that cite the two MedMNIST papers. A work was read when it has an open full text that names sets of MedMNIST, so papers behind a paywall are missing; the candidates with their status are kept outside this repository. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | PathMNIST | ChestMNIST | DermaMNIST | OCTMNIST | PneumoniaMNIST | RetinaMNIST | BreastMNIST | BloodMNIST | TissueMNIST | OrganAMNIST | OrganCMNIST | OrganSMNIST |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [`2021-yang-medmnist-decathlon`](2021-yang-medmnist-decathlon.yaml) | dataset | Yang et al. | 2021 |  | 140 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |  |  | 14 | 14 | 14 |
| [`2022-franchini-lrbs`](2022-franchini-lrbs.yaml) | method | Franchini et al. | 2022 | LRBS | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2022-jiang-lsanet`](2022-jiang-lsanet.yaml) | method | Jiang et al. | 2022 | LSANet | 24 | 6 |  | 6 |  |  | 6 |  | 6 |  |  |  |  |
| [`2022-sangalli-se3movfnet`](2022-sangalli-se3movfnet.yaml) | method | Sangalli et al. | 2022 | SE3MovFNet | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2022-zhang-aoc-caps`](2022-zhang-aoc-caps.yaml) | method | Zhang et al. | 2022 | AOC-Caps | 14 | 2 |  | 2 | 2 | 2 |  |  |  |  | 2 | 2 | 2 |
| [`2022-zhang-usaa`](2022-zhang-usaa.yaml) | method | Zhang et al. | 2022 | USAA | 30 | 2 | 2 | 4 | 2 | 4 | 4 | 4 |  |  | 2 | 2 | 4 |
| [`2022-zheng-implicit-distribution-representation`](2022-zheng-implicit-distribution-representation.yaml) | method | Zheng and Jia | 2022 | Implicit distribution representation | 20 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |  |  | 2 | 2 | 2 |
| [`2023-chen-tower`](2023-chen-tower.yaml) | method | Chen et al. | 2023 | TOWER | 5 | 1 |  | 1 |  |  | 1 | 1 |  |  | 1 |  |  |
| [`2023-gao-cct`](2023-gao-cct.yaml) | method | Gao | 2023 | Compact Convolutional Transformer (CCT) | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2023-jiang-smart`](2023-jiang-smart.yaml) | method | Jiang et al. | 2023 | SMART | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2023-kuipers-se3-cnn`](2023-kuipers-se3-cnn.yaml) | method | Kuipers and Bekkers | 2023 | SE(3)-CNN | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2023-li-sample-selection`](2023-li-sample-selection.yaml) | method | Li and Tarroni | 2023 | Sample selection with noise rate estimation | 3 | 1 |  |  | 1 | 1 |  |  |  |  |  |  |  |
| [`2023-lin-pmc-clip`](2023-lin-pmc-clip.yaml) | method | Lin et al. | 2023 | PMC-CLIP | 6 |  |  | 2 |  | 2 |  | 2 |  |  |  |  |  |
| [`2023-liu-omcl`](2023-liu-omcl.yaml) | method | Liu et al. | 2023 | OMCL | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2023-majee-score`](2023-majee-score.yaml) | method | Majee et al. | 2023 | SCoRe | 6 |  |  | 3 |  |  |  |  |  |  | 3 |  |  |
| [`2023-manzari-medvit`](2023-manzari-medvit.yaml) | method | Manzari et al. | 2023 | MedViT | 72 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| [`2023-mercaldo-extreme-learning-machine`](2023-mercaldo-extreme-learning-machine.yaml) | comparative | Mercaldo et al. | 2023 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2023-sangalli-aucocl`](2023-sangalli-aucocl.yaml) | method | Sangalli et al. | 2023 | AUCOCLoss | 4 |  |  | 2 |  |  | 2 |  |  |  |  |  |  |
| [`2023-wang-csa-cnn`](2023-wang-csa-cnn.yaml) | method | Wang and Wang | 2023 | Cost-sensitive AdaBoost-CNN (CSA-CNN) | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2023-yang-medmnist-v2`](2023-yang-medmnist-v2.yaml) | dataset | Yang et al. | 2023 |  | 168 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |
| [`2024-ahmad-stability-vector`](2024-ahmad-stability-vector.yaml) | method | Ahmad et al. | 2024 | Stability-vector training stop | 18 | 2 |  | 2 | 2 |  | 2 |  | 2 | 2 | 2 | 2 | 2 |
| [`2024-bourriez-chada-vit`](2024-bourriez-chada-vit.yaml) | method | Bourriez et al. | 2024 | ChAda-ViT | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2024-brigato-twin`](2024-brigato-twin.yaml) | method | Brigato and Mougiakakou | 2024 | Twin | 11 | 1 |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2024-cheng-monet`](2024-cheng-monet.yaml) | method | Cheng et al. | 2024 | MONet | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2024-ferianc-sae`](2024-ferianc-sae.yaml) | method | Ferianc et al. | 2024 | SAE | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2024-ibrahim-diet`](2024-ibrahim-diet.yaml) | method | Ibrahim et al. | 2024 | DIET | 9 | 3 |  | 3 |  |  |  |  | 3 |  |  |  |  |
| [`2024-jia-asymmetric-distillation`](2024-jia-asymmetric-distillation.yaml) | method | Jia et al. | 2024 | Asymmetric distillation framework | 6 |  | 2 |  | 2 | 2 |  |  |  |  |  |  |  |
| [`2024-mercaldo-elm`](2024-mercaldo-elm.yaml) | method | Mercaldo et al. | 2024 | Extreme Learning Machine (ELM) | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2024-nwabufo-medical-t-simcne`](2024-nwabufo-medical-t-simcne.yaml) | comparative | Nwabufo et al. | 2024 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2024-salvo-medmnist-c`](2024-salvo-medmnist-c.yaml) | dataset | Salvo et al. | 2024 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2024-singh-gcnn-ec`](2024-singh-gcnn-ec.yaml) | method | Singh et al. | 2024 | GCNN-EC | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2024-srinivas-feature-map-distillation`](2024-srinivas-feature-map-distillation.yaml) | method | Srinivas and Sheet | 2024 | CNN to decision tree distillation through feature map transformation | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2024-tian-movl`](2024-tian-movl.yaml) | method | Tian et al. | 2024 | MoVL | 6 | 3 |  |  |  |  |  |  | 3 |  |  |  |  |
| [`2024-vasilescu-abbanet`](2024-vasilescu-abbanet.yaml) | method | Vasilescu et al. | 2024 | ABBAnet | 6 |  |  | 2 |  | 2 |  |  | 2 |  |  |  |  |
| [`2024-wolf-hash-slice-reduction`](2024-wolf-hash-slice-reduction.yaml) | method | Wolf et al. | 2024 | HASH-6 dataset reduction | 6 |  |  |  |  |  |  |  |  |  |  |  | 6 |
| [`2024-xie-zo-darts-plus`](2024-xie-zo-darts-plus.yaml) | method | Xie et al. | 2024 | ZO-DARTS+ | 5 |  |  |  | 1 | 1 |  | 1 |  |  | 1 |  | 1 |
| [`2024-zhang-biomedgpt`](2024-zhang-biomedgpt.yaml) | method | Zhang et al. | 2024 | BiomedGPT | 24 | 3 |  | 3 |  | 3 |  | 3 | 3 |  | 3 | 3 | 3 |
| [`2024-zhu-bsda`](2024-zhu-bsda.yaml) | method | Zhu et al. | 2024 | BSDA | 22 | 2 |  | 2 | 2 | 6 | 2 | 2 | 2 | 2 |  |  | 2 |
| [`2024-zhu-uni-med`](2024-zhu-uni-med.yaml) | method | Zhu et al. | 2024 | Uni-Med | 2 |  |  | 1 |  |  |  |  |  |  |  |  | 1 |
| [`2025-adzkia-breastmnist-cnn-comparison`](2025-adzkia-breastmnist-cnn-comparison.yaml) | comparative | Adzkia and Arifin | 2025 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-aumon-rf-ae`](2025-aumon-rf-ae.yaml) | method | Aumon et al. | 2025 | RF-AE | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-baghbanzadeh-open-pmc-18m`](2025-baghbanzadeh-open-pmc-18m.yaml) | dataset | Baghbanzadeh et al. | 2025 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-becirovic-framework-comparison`](2025-becirovic-framework-comparison.yaml) | comparative | Bećirović et al. | 2025 |  | 6 |  |  |  |  |  |  |  | 6 |  |  |  |  |
| [`2025-bizeul-pmae`](2025-bizeul-pmae.yaml) | method | Bizeul et al. | 2025 | PMAE | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-carpinlioglu-optical-random-network`](2025-carpinlioglu-optical-random-network.yaml) | method | Çarpınlıoğlu and Teğin | 2025 | genetically programmable optical random neural network | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-chu-frepa`](2025-chu-frepa.yaml) | method | Chu et al. | 2025 | Frepa | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-doerrich-medmnist-plus`](2025-doerrich-medmnist-plus.yaml) | comparative | Doerrich et al. | 2025 |  | 480 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 |
| [`2025-du-cilmp`](2025-du-cilmp.yaml) | method | Du et al. | 2025 | CILMP | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-fang-moment-kernels`](2025-fang-moment-kernels.yaml) | method | Fang et al. | 2025 | Moment kernels | 4 |  |  | 2 |  |  |  |  | 2 |  |  |  |  |
| [`2025-florindo-mo-mae`](2025-florindo-mo-mae.yaml) | method | Florindo and Moura | 2025 | MO-MAE | 11 | 1 |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2025-hofmann-bsqh`](2025-hofmann-bsqh.yaml) | method | Hofmann and Borzì | 2025 | bSQH | 2 |  |  |  |  |  |  |  |  |  | 2 |  |  |
| [`2025-jabareen-afpe`](2025-jabareen-afpe.yaml) | method | Jabareen et al. | 2025 | AFPE | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-kadric-dermamnist-cnns`](2025-kadric-dermamnist-cnns.yaml) | comparative | Kadric et al. | 2025 |  | 4 |  |  | 4 |  |  |  |  |  |  |  |  |  |
| [`2025-kim-cyclicaugment`](2025-kim-cyclicaugment.yaml) | method | Kim et al. | 2025 | CyclicAugment | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-kladny-penex`](2025-kladny-penex.yaml) | method | Kladny et al. | 2025 | PENEX | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-kokilepersaud-adadim`](2025-kokilepersaud-adadim.yaml) | method | Kokilepersaud et al. | 2025 | AdaDim | 13 |  |  |  |  |  |  |  | 4 |  | 3 | 3 | 3 |
| [`2025-li-compound-tropical-convolution`](2025-li-compound-tropical-convolution.yaml) | method | Li et al. | 2025 | cTCNN and pTCNN | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-liu-biovfm`](2025-liu-biovfm.yaml) | method | Liu et al. | 2025 | BioVFM | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-livne-cmim`](2025-livne-cmim.yaml) | method | Livne | 2025 | cMIM | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-makwe-aggrnet`](2025-makwe-aggrnet.yaml) | method | Makwe et al. | 2025 | AGGRNet | 4 | 2 |  |  |  |  | 2 |  |  |  |  |  |  |
| [`2025-mecharbat-mednns`](2025-mecharbat-mednns.yaml) | method | Mecharbat et al. | 2025 | MedNNS | 18 |  |  | 3 |  | 3 |  | 3 | 3 | 3 |  |  | 3 |
| [`2025-nezovic-keras-pytorch-jax`](2025-nezovic-keras-pytorch-jax.yaml) | comparative | Nezović et al. | 2025 |  | 3 | 3 |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-puppala-mpoxnet`](2025-puppala-mpoxnet.yaml) | method | Puppala | 2025 | MpoxNet | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-ramesh-multimodal-resnet50`](2025-ramesh-multimodal-resnet50.yaml) | method | Ramesh and Koneru | 2025 | Multi-modal ResNet-50 pipeline | 2 | 2 |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-ren-medalmighty`](2025-ren-medalmighty.yaml) | method | Ren et al. | 2025 | MedAlmighty | 24 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2025-rodas-diet-cp`](2025-rodas-diet-cp.yaml) | method | Rodas et al. | 2025 | DIET-CP | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-shakarami-velu`](2025-shakarami-velu.yaml) | method | Shakarami et al. | 2025 | VeLU | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-shams-prm`](2025-shams-prm.yaml) | method | Shams et al. | 2025 | Projected Representation Matching (PRM) | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-simionescu-medformer`](2025-simionescu-medformer.yaml) | method | Simionescu | 2025 | Medformer | 44 | 4 | 4 | 4 | 4 | 4 |  | 4 | 4 | 4 | 4 | 4 | 4 |
| [`2025-singh-imet`](2025-singh-imet.yaml) | method | Singh and Guggilam | 2025 | Iterative Misclassification Error Training (IMET) | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-walczak-bitmedvit`](2025-walczak-bitmedvit.yaml) | method | Walczak et al. | 2025 | BiTMedViT | 24 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2025-wang-bsda-mamba`](2025-wang-bsda-mamba.yaml) | method | Wang et al. | 2025 | BSDA-Mamba | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-wu-centroid-discriminant-analysis`](2025-wu-centroid-discriminant-analysis.yaml) | method | Wu et al. | 2025 | Centroid Discriminant Analysis (CDA) | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-wu-foundation-medmnist-benchmark`](2025-wu-foundation-medmnist-benchmark.yaml) | comparative | Wu and Papiez | 2025 |  | 336 | 24 | 24 | 72 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 |
| [`2025-yang-medkan`](2025-yang-medkan.yaml) | method | Yang et al. | 2025 | MedKAN | 54 |  |  | 6 | 6 | 6 |  | 6 | 6 | 6 | 6 | 6 | 6 |
| [`2025-zenoozi-pruning-strategies`](2025-zenoozi-pruning-strategies.yaml) | comparative | Zenoozi et al. | 2025 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-zou-mambamic`](2025-zou-mambamic.yaml) | method | Zou et al. | 2025 | MambaMIC | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2025-zuo-cls-unbias`](2025-zuo-cls-unbias.yaml) | method | Zuo et al. | 2025 | Cls-unbias | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-abe-sulba`](2026-abe-sulba.yaml) | method | Abe and Nyathi | 2026 | SULBA | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-afrin-medspectralnet`](2026-afrin-medspectralnet.yaml) | method | Afrin et al. | 2026 | MedSpectralNet | 6 |  |  | 1 |  | 1 |  | 1 | 1 |  |  | 1 | 1 |
| [`2026-agrahari-hospital-trust-aggregation`](2026-agrahari-hospital-trust-aggregation.yaml) | method | Agrahari and Chauhan | 2026 | Hospital Trust Aggregation (HTA) | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-almpanakis-icone`](2026-almpanakis-icone.yaml) | method | Almpanakis and Kreshuk | 2026 | IConE | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-almughrabi-fusion-benchmark`](2026-almughrabi-fusion-benchmark.yaml) | comparative | AlMughrabi et al. | 2026 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-anderson-distributional-loss`](2026-anderson-distributional-loss.yaml) | method | Anderson and Martinetz | 2026 | Distributional loss | 1 |  |  |  |  |  |  |  | 1 |  |  |  |  |
| [`2026-angelakis-hzach-vit`](2026-angelakis-hzach-vit.yaml) | method | Angelakis | 2026 | hZACH-ViT | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-angelakis-qzach-vit`](2026-angelakis-qzach-vit.yaml) | method | Angelakis | 2026 | qZACH-ViT | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-angelakis-zach-low-data-benchmark`](2026-angelakis-zach-low-data-benchmark.yaml) | comparative | Angelakis | 2026 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-chowdhury-moxie`](2026-chowdhury-moxie.yaml) | method | Chowdhury and Dubey | 2026 | MOXIE | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-chu-grid-inspired-position-encoding`](2026-chu-grid-inspired-position-encoding.yaml) | method | Chu et al. | 2026 | grid-inspired position encodings (GL-PE and HSR) | 3 |  |  |  | 3 |  |  |  |  |  |  |  |  |
| [`2026-clifton-mamba-ensemble`](2026-clifton-mamba-ensemble.yaml) | method | Clifton et al. | 2026 | Mamba-based ensemble | 1 |  |  |  |  |  |  |  | 1 |  |  |  |  |
| [`2026-dehghan-vit-patch-size`](2026-dehghan-vit-patch-size.yaml) | comparative | Dehghan et al. | 2026 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-deng-parallel-neural-web`](2026-deng-parallel-neural-web.yaml) | method | Deng | 2026 | Parallel neural web (PNW) | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-dhar-mail`](2026-dhar-mail.yaml) | method | Dhar et al. | 2026 | MAIL | 24 | 4 |  |  |  | 4 | 4 | 4 |  | 4 | 4 |  |  |
| [`2026-doerrich-mopet`](2026-doerrich-mopet.yaml) | method | Doerrich et al. | 2026 | MoPET | 7 | 1 |  | 2 |  |  | 1 | 2 | 1 |  |  |  |  |
| [`2026-dogan-transfer-learning-comparison`](2026-dogan-transfer-learning-comparison.yaml) | comparative | Doğan | 2026 |  | 36 |  |  | 12 |  | 12 |  |  | 12 |  |  |  |  |
| [`2026-farooq-spatial-mambavision`](2026-farooq-spatial-mambavision.yaml) | method | Farooq and Zia | 2026 | Spatial-MambaVision | 3 |  | 3 |  |  |  |  |  |  |  |  |  |  |
| [`2026-gao-medmamba-ess`](2026-gao-medmamba-ess.yaml) | method | Gao et al. | 2026 | MedMamba-ESS | 20 | 2 |  | 2 | 2 | 2 | 2 | 2 | 2 |  | 2 | 2 | 2 |
| [`2026-gavril-shared-backbone`](2026-gavril-shared-backbone.yaml) | method | Gavril et al. | 2026 | Shared-backbone multi-task classifier | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-ghoshal-gradattn`](2026-ghoshal-gradattn.yaml) | method | Ghoshal and Buckchash | 2026 | GradAttn | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-gritskikh-heavy-tailed-vit-spectra`](2026-gritskikh-heavy-tailed-vit-spectra.yaml) | comparative | Gritskikh et al. | 2026 |  | 6 | 4 |  | 1 |  |  |  |  | 1 |  |  |  |  |
| [`2026-gu-trist`](2026-gu-trist.yaml) | method | Gu et al. | 2026 | TRiST | 6 |  |  |  |  |  | 6 |  |  |  |  |  |  |
| [`2026-guo-gpt-6-3-astra-study`](2026-guo-gpt-6-3-astra-study.yaml) | comparative | Guo et al. | 2026 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-hasan-transfer-learning-limited-samples`](2026-hasan-transfer-learning-limited-samples.yaml) | comparative | Hasan et al. | 2026 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-haule-clai`](2026-haule-clai.yaml) | method | Haule and Escudero | 2026 | CLaI | 2 | 2 |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-he-medxplore`](2026-he-medxplore.yaml) | method | He et al. | 2026 | MedXplore | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-hossain-biofuse`](2026-hossain-biofuse.yaml) | method | Hossain and Harris-Birtill | 2026 | BioFuse | 24 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2026-iversen-wilson-score-kdc`](2026-iversen-wilson-score-kdc.yaml) | method | Iversen et al. | 2026 | Wilson Score Kernel Density Classification | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-jeon-psan`](2026-jeon-psan.yaml) | method | Jeon et al. | 2026 | PSAN | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-jiang-dagman`](2026-jiang-dagman.yaml) | method | Jiang et al. | 2026 | DAGMaN | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-kallel-ric-spo`](2026-kallel-ric-spo.yaml) | method | Kallel et al. | 2026 | RIC-SPO | 4 |  |  | 1 | 1 | 1 |  |  |  | 1 |  |  |  |
| [`2026-karumarot-polarhist-net`](2026-karumarot-polarhist-net.yaml) | method | Karumarot | 2026 | PolarHist-Net | 22 | 2 |  | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2026-keuth-metaformer-token-mixers`](2026-keuth-metaformer-token-mixers.yaml) | comparative | Keuth et al. | 2026 |  | 96 | 24 |  | 24 |  | 24 |  |  |  |  |  |  | 24 |
| [`2026-kheiri-color-features`](2026-kheiri-color-features.yaml) | comparative | Kheiri et al. | 2026 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-krishnakumar-extreme-mil`](2026-krishnakumar-extreme-mil.yaml) | method | Krishnakumar et al. | 2026 | Extreme MIL | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-kundu-orvit-dr`](2026-kundu-orvit-dr.yaml) | method | Kundu et al. | 2026 | ORViT-DR | 1 |  |  |  |  |  | 1 |  |  |  |  |  |  |
| [`2026-latibari-mamba-reliability`](2026-latibari-mamba-reliability.yaml) | comparative | Latibari et al. | 2026 |  | 11 | 2 |  | 1 | 1 | 1 | 1 | 1 | 1 |  | 1 | 1 | 1 |
| [`2026-lee-transfer-aware-allocation`](2026-lee-transfer-aware-allocation.yaml) | method | Lee et al. | 2026 | Transfer-Aware allocation | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-li-noise-robust-frozen-benchmark`](2026-li-noise-robust-frozen-benchmark.yaml) | comparative | Li and Wang | 2026 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-liang-phenolip`](2026-liang-phenolip.yaml) | method | Liang et al. | 2026 | PhenoLIP | 4 |  |  | 1 | 1 |  | 1 | 1 |  |  |  |  |  |
| [`2026-limantoro-resevit`](2026-limantoro-resevit.yaml) | method | Limantoro et al. | 2026 | ReSEViT | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-lindholz-weight-space-programming`](2026-lindholz-weight-space-programming.yaml) | method | Lindholz et al. | 2026 | Weight-space programming | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-lyra-fisher-vector`](2026-lyra-fisher-vector.yaml) | method | Lyra et al. | 2026 | MIT-EfficientViT with Fisher Vector encoding | 24 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2026-ma-anchorscore`](2026-ma-anchorscore.yaml) | comparative | Ma and Zhang | 2026 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-mabrok-energy-mamba`](2026-mabrok-energy-mamba.yaml) | method | Mabrok et al. | 2026 | Energy-Mamba | 8 |  |  |  | 2 | 2 |  |  | 2 |  |  | 2 |  |
| [`2026-manzari-medvitv2`](2026-manzari-medvitv2.yaml) | method | Manzari et al. | 2026 | MedViTV2 | 72 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| [`2026-mecharbat-carve-vfm`](2026-mecharbat-carve-vfm.yaml) | method | Mecharbat et al. | 2026 | Carve VFM | 9 |  |  |  |  | 3 |  |  | 3 |  | 3 |  |  |
| [`2026-meng-topocl`](2026-meng-topocl.yaml) | method | Meng et al. | 2026 | TopoCL | 18 | 6 |  |  | 6 |  |  |  |  |  |  |  | 6 |
| [`2026-mohammad-upsampling-comparison`](2026-mohammad-upsampling-comparison.yaml) | comparative | Mohammad et al. | 2026 |  | 2 |  |  |  |  |  |  |  | 2 |  |  |  |  |
| [`2026-mohammed-medfusenet`](2026-mohammed-medfusenet.yaml) | method | Mohammed and Al-Rikabi | 2026 | MedFuseNet | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-mouton-nonrobust-features`](2026-mouton-nonrobust-features.yaml) | comparative | Mouton et al. | 2026 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-neto-spooky-transfer-learning`](2026-neto-spooky-transfer-learning.yaml) | method | Neto and Valle | 2026 | Spooky transfer learning | 2 |  |  |  |  |  |  |  | 2 |  |  |  |  |
| [`2026-nurlanbekova-ssl-fundus`](2026-nurlanbekova-ssl-fundus.yaml) | comparative | Nurlanbekova and Ting | 2026 |  | 10 |  |  |  |  |  | 10 |  |  |  |  |  |  |
| [`2026-obernolte-graph-lasing-networks`](2026-obernolte-graph-lasing-networks.yaml) | method | Obernolte et al. | 2026 | Graph-theoretic design of lasing networks | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-perkins-armdil`](2026-perkins-armdil.yaml) | method | Perkins et al. | 2026 | ARMDIL | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-prvan-lightweight-hybrid-ensemble`](2026-prvan-lightweight-hybrid-ensemble.yaml) | method | Prvan et al. | 2026 | Lightweight hybrid ensemble | 6 | 2 |  |  | 2 |  |  |  |  |  | 2 |  |  |
| [`2026-ren-medfuse`](2026-ren-medfuse.yaml) | method | Ren et al. | 2026 | MedFuse | 24 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2026-rotenberg-classifier-pooling`](2026-rotenberg-classifier-pooling.yaml) | method | Rotenberg et al. | 2026 | Difference and tree-based ordinal classification (statlab) | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-rustamov-graph-coverage-selection`](2026-rustamov-graph-coverage-selection.yaml) | method | Rustamov et al. | 2026 | Graph coverage selection | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-safdar-cavit`](2026-safdar-cavit.yaml) | method | Safdar and Saadeldin | 2026 | CAViT | 2 |  |  |  |  | 1 |  | 1 |  |  |  |  |  |
| [`2026-safdar-comvit`](2026-safdar-comvit.yaml) | method | Safdar and Saadeldin | 2026 | CoMViT | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-safdar-fad-vit`](2026-safdar-fad-vit.yaml) | method | Safdar and Saadeldin | 2026 | FAD-ViT | 28 | 3 |  | 3 | 3 | 1 | 3 | 3 | 3 | 2 | 3 | 2 | 2 |
| [`2026-sharma-balanced-prototypes`](2026-sharma-balanced-prototypes.yaml) | method | Sharma and Mourya | 2026 | Balanced prototype geometry | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-shehu-a-star-bs`](2026-shehu-a-star-bs.yaml) | method | Shehu et al. | 2026 | A*-BS | 24 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2026-shehu-litemed-vit`](2026-shehu-litemed-vit.yaml) | method | Shehu et al. | 2026 | LiteMed-ViT | 3 | 1 |  | 1 |  |  |  |  | 1 |  |  |  |  |
| [`2026-simo-second-order-dynamics`](2026-simo-second-order-dynamics.yaml) | comparative | Simo et al. | 2026 |  | 56 | 7 |  | 7 | 7 |  | 7 |  | 7 | 7 | 7 |  | 7 |
| [`2026-srinivas-klue`](2026-srinivas-klue.yaml) | method | Srinivas et al. | 2026 | KLUE | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-taki-kira`](2026-taki-kira.yaml) | method | Taki and Fattah | 2026 | KiRA | 3 |  |  | 1 |  |  |  |  | 1 |  | 1 |  |  |
| [`2026-thomas-true-negatives`](2026-thomas-true-negatives.yaml) | method | Thomas | 2026 | new definition of true negatives | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-vishal-dmdsc`](2026-vishal-dmdsc.yaml) | method | Vishal et al. | 2026 | DMDSC | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-wachira-cnmtdl`](2026-wachira-cnmtdl.yaml) | method | Wachira et al. | 2026 | CNMTDL | 12 |  |  | 2 |  |  | 2 |  | 2 |  | 2 | 2 | 2 |
| [`2026-wang-clear-mamba`](2026-wang-clear-mamba.yaml) | method | Wang et al. | 2026 | CLEAR-Mamba | 6 |  |  |  |  |  | 6 |  |  |  |  |  |  |
| [`2026-wang-g-log`](2026-wang-g-log.yaml) | method | Wang et al. | 2026 | G-LoG | 24 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| [`2026-wen-bloodmnist-analysis`](2026-wen-bloodmnist-analysis.yaml) | comparative | Wen | 2026 |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-wu-foundation-model-transferability`](2026-wu-foundation-model-transferability.yaml) | comparative | Wu et al. | 2026 |  | 288 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 |
| [`2026-zhan-epee`](2026-zhan-epee.yaml) | method | Zhan et al. | 2026 | EPEE | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-zhang-medjev`](2026-zhang-medjev.yaml) | method | Zhang et al. | 2026 | MedJev | 0 |  |  |  |  |  |  |  |  |  |  |  |  |
| [`2026-zhao-fanl`](2026-zhao-fanl.yaml) | method | Zhao et al. | 2026 | FANL | 2 | 1 |  |  |  |  |  |  | 1 |  |  |  |  |

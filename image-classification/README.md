# Image classification

Papers on the classification of natural images, and the results they report: 1142 works (1112 method papers, 28 comparative studies, 1 dataset paper, 1 thesis) and 7875 values (4551 on ImageNet-1K, 1576 on CIFAR-10, 1748 on CIFAR-100). 1085 works have values; the others are on the task and print no top-1 value on the three test sets, which their notes explain. No value is checked by a person yet.

Three test sets are recorded: `ImageNet-1K` (the validation set of ILSVRC 2012, 50,000 images, 1000 classes), `CIFAR-10` and `CIFAR-100` (the test sets of 10,000 images).

1. `accuracy` is the top-1 accuracy in percent. Many papers print the top-1 error: the value is then 100 minus the error, and the notes of the result give the printed number (`Printed as top-1 error 23.45.`). Top-5 values are not recorded.
2. The first words of `protocol_stated` give the training data: `No extra data. ` (only the training images of the dataset, also for a pre-training without labels on them), `Extra data: <name>. ` (any other images or image and text pairs) or `Extra data not stated. `. Data that only a distillation teacher saw is not extra data of the model; the teacher is named in the protocol.
3. The next words give the input size at test time (`Resolution 224.`), and then, when it applies: the distillation teacher, a self-supervised pre-training followed by fine-tuning with all labels, a 10-crop or multi-crop test, an ensemble, the number of runs, and the training length. A single center crop on ImageNet is not written.
4. A paper gives the values of its own models or of its own training method, one row per backbone, size and resolution, at most twelve for one test set (a few papers have more, when two tables of the paper differ). A comparative study gives the models it trained or ran itself. Values that a paper takes from other papers are not recorded.
5. The accuracy of a network found by architecture search counts when the network is then trained in full, also when the search ran on another dataset.
6. A classifier trained on the encoder of a supervised contrastive method counts, because the encoder saw all the labels; the protocol says `Linear classifier on the frozen encoder.`

Values with different training data, input size or teacher are not comparable.

Not recorded: linear probes and nearest neighbours on self-supervised features, zero-shot and few-shot results, semi-supervised, long-tailed and noisy-label settings, robustness sets (ImageNet-A, -R, -C, -V2, ReaL), pruned, quantized, binary and spiking networks, federated, continual and private training, ablation rows, and other datasets (ImageNet-21K, ImageNet-100, Tiny ImageNet, SVHN, the fine-grained sets).

Open points.

1. The task has many thousands of papers, and this list is a part of it. The candidates come from a title search (9,216 hits) narrowed to papers on supervised classification with these datasets in the abstract; the most cited of each year were read, and a list of well-known papers was added. A second and a third pass added the further candidates with an arXiv copy. 1,308 candidates are left, none of them with an arXiv copy.
2. The three test sets have a dataset card in the catalog (`ImageNet-1K`, `CIFAR-10`, `CIFAR-100`) and a protocol (`cls/imagenet-1k@v1`, `cls/cifar-10@v1`, `cls/cifar-100@v1`). There is no board yet, so no value is joined, and every `protocol_id` is empty: no paper was compared with the protocol.
3. A paper with more than twelve rows for one test set keeps the ones of its main table; its notes name the tables that are left out.
4. A few early papers print an error without saying top-1 or top-5; the value is recorded as top-1 when the paper does not speak of top-5 for it, and the notes of the result say so.
5. Compressed networks (pruned, quantized) can become an own topic; they are not mixed in here.
6. The papers of this topic were read by a smaller model than the ones of the first topics; the values were compared with the text of the papers by a script, and the doubtful tables were read again.

The works are candidates with an open copy on arXiv (search of 2026-12-26), which was read and can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | ImageNet-1K | CIFAR-10 | CIFAR-100 |
|---|---|---|---|---|---|---|---|---|
| [`2013-goodfellow-maxout`](2013-goodfellow-maxout.yaml) | method | Goodfellow et al. | 2013 | Maxout | 4 |  | 3 | 1 |
| [`2013-lin-network-in-network`](2013-lin-network-in-network.yaml) | method | Lin et al. | 2013 | Network In Network | 3 |  | 2 | 1 |
| [`2013-malinowski-learnable-pooling-regions`](2013-malinowski-learnable-pooling-regions.yaml) | method | Malinowski and Fritz | 2013 | Learnable pooling regions | 3 |  | 2 | 1 |
| [`2013-springenberg-probout`](2013-springenberg-probout.yaml) | method | Springenberg and Riedmiller | 2013 | Probout | 3 |  | 2 | 1 |
| [`2014-graham-deepcnin`](2014-graham-deepcnin.yaml) | method | Graham | 2014 | DeepCNiN | 2 |  | 1 | 1 |
| [`2014-he-spp-net`](2014-he-spp-net.yaml) | method | He et al. | 2014 | SPP-net | 9 | 9 |  |  |
| [`2014-lee-dsn`](2014-lee-dsn.yaml) | method | Lee et al. | 2014 | DSN | 3 |  | 2 | 1 |
| [`2014-papandreou-deep-epitomic`](2014-papandreou-deep-epitomic.yaml) | method | Papandreou | 2014 | Mini-epitomic deep network | 1 |  | 1 |  |
| [`2014-romero-fitnets-hints`](2014-romero-fitnets-hints.yaml) | method | Romero et al. | 2014 | FitNets | 2 |  | 1 | 1 |
| [`2014-simonyan-vgg`](2014-simonyan-vgg.yaml) | method | Simonyan and Zisserman | 2014 | VGG | 6 | 6 |  |  |
| [`2014-springenberg-all-cnn`](2014-springenberg-all-cnn.yaml) | method | Springenberg et al. | 2014 | All-CNN | 7 | 1 | 5 | 1 |
| [`2014-stollenga-dasnet`](2014-stollenga-dasnet.yaml) | method | Stollenga et al. | 2014 | dasNet | 2 |  | 1 | 1 |
| [`2014-szegedy-googlenet`](2014-szegedy-googlenet.yaml) | method | Szegedy et al. | 2014 | GoogLeNet | 0 |  |  |  |
| [`2014-wang-channel-out`](2014-wang-channel-out.yaml) | method | Wang and JaJa | 2014 | Channel-out | 2 |  | 1 | 1 |
| [`2014-yan-hd-cnn`](2014-yan-hd-cnn.yaml) | method | Yan et al. | 2014 | HD-CNN | 3 | 2 |  | 1 |
| [`2014-zeiler-deconvnet`](2014-zeiler-deconvnet.yaml) | method | Zeiler and Fergus | 2014 | Deconvnet | 5 | 5 |  |  |
| [`2014-zhang-easgd`](2014-zhang-easgd.yaml) | method | Zhang et al. | 2014 | EASGD | 0 |  |  |  |
| [`2015-chang-min`](2015-chang-min.yaml) | method | Chang and Chen | 2015 | Maxout network In Network (MIN) | 3 |  | 2 | 1 |
| [`2015-clevert-fast-accurate`](2015-clevert-fast-accurate.yaml) | method | Clevert et al. | 2015 | ELU | 2 |  | 1 | 1 |
| [`2015-he-convolutional-neural`](2015-he-convolutional-neural.yaml) | method | He and Sun | 2015 | Model J | 1 | 1 |  |  |
| [`2015-he-delving-deep`](2015-he-delving-deep.yaml) | method | He et al. | 2015 | PReLU-net | 3 | 3 |  |  |
| [`2015-hinton-distillation`](2015-hinton-distillation.yaml) | method | Hinton et al. | 2015 | Distillation | 0 |  |  |  |
| [`2015-ioffe-batch-normalization`](2015-ioffe-batch-normalization.yaml) | method | Ioffe and Szegedy | 2015 | Batch Normalization | 3 | 3 |  |  |
| [`2015-krahenbuhl-data-dependent`](2015-krahenbuhl-data-dependent.yaml) | method | Krähenbühl et al. | 2015 | Data-dependent initialization | 0 |  |  |  |
| [`2015-liao-competitive-multi-scale`](2015-liao-competitive-multi-scale.yaml) | method | Liao and Carneiro | 2015 | Competitive Multi-scale Convolution | 4 |  | 2 | 2 |
| [`2015-singh-layer-specific`](2015-singh-layer-specific.yaml) | method | Singh et al. | 2015 | Layer-Specific Adaptive Learning Rates | 6 | 3 | 3 |  |
| [`2015-srivastava-highway-networks`](2015-srivastava-highway-networks.yaml) | method | Srivastava et al. | 2015 | Highway networks | 2 |  | 2 |  |
| [`2015-srivastava-training-very-deep`](2015-srivastava-training-very-deep.yaml) | method | Srivastava et al. | 2015 | Highway networks | 5 |  | 4 | 1 |
| [`2015-szegedy-inception-v3`](2015-szegedy-inception-v3.yaml) | method | Szegedy et al. | 2015 | Inception-v3 | 4 | 4 |  |  |
| [`2015-wu-flip-rotate-pooling`](2015-wu-flip-rotate-pooling.yaml) | method | Wu et al. | 2015 | Flip-Rotate-Pooling Convolution and Split Dropout | 6 | 6 |  |  |
| [`2015-xu-empirical-evaluation`](2015-xu-empirical-evaluation.yaml) | comparative | Xu et al. | 2015 |  | 11 |  | 5 | 6 |
| [`2016-abdi-multi-resnet`](2016-abdi-multi-resnet.yaml) | method | Abdi and Nahavandi | 2016 | Multi-ResNet | 12 | 4 | 4 | 4 |
| [`2016-ahmed-network-of-experts`](2016-ahmed-network-of-experts.yaml) | method | Ahmed et al. | 2016 | Network of Experts | 6 | 1 |  | 5 |
| [`2016-alvarez-decomposeme`](2016-alvarez-decomposeme.yaml) | method | Alvarez and Petersson | 2016 | DecomposeMe | 13 | 9 | 4 |  |
| [`2016-gusmao-kernel-rescaling`](2016-gusmao-kernel-rescaling.yaml) | method | Gusmão et al. | 2016 | Kernel rescaling | 2 | 2 |  |  |
| [`2016-han-dsd`](2016-han-dsd.yaml) | method | Han et al. | 2016 | DSD | 5 | 4 | 1 |  |
| [`2016-he-pre-activation-resnet`](2016-he-pre-activation-resnet.yaml) | method | He et al. | 2016 | Pre-activation ResNet | 9 | 3 | 4 | 2 |
| [`2016-he-resnet`](2016-he-resnet.yaml) | method | He et al. | 2016 | ResNet | 18 | 12 | 6 |  |
| [`2016-huang-densenet`](2016-huang-densenet.yaml) | method | Huang et al. | 2016 | DenseNet | 30 | 8 | 11 | 11 |
| [`2016-huang-stochastic-depth`](2016-huang-stochastic-depth.yaml) | method | Huang et al. | 2016 | Stochastic depth | 6 | 1 | 3 | 2 |
| [`2016-iandola-squeezenet`](2016-iandola-squeezenet.yaml) | method | Iandola et al. | 2016 | SqueezeNet | 1 | 1 |  |  |
| [`2016-ioannou-conditional`](2016-ioannou-conditional.yaml) | method | Ioannou et al. | 2016 | conditional networks | 0 |  |  |  |
| [`2016-jacobsen-rfnn`](2016-jacobsen-rfnn.yaml) | method | Jacobsen et al. | 2016 | RFNN | 2 |  | 1 | 1 |
| [`2016-larsson-fractalnet`](2016-larsson-fractalnet.yaml) | method | Larsson et al. | 2016 | FractalNet | 17 | 1 | 8 | 8 |
| [`2016-li-fbn`](2016-li-fbn.yaml) | method | Li et al. | 2016 | FBN | 9 | 3 | 3 | 3 |
| [`2016-liao-mim`](2016-liao-mim.yaml) | method | Liao and Carneiro | 2016 | MIM | 2 |  | 1 | 1 |
| [`2016-loshchilov-sgdr`](2016-loshchilov-sgdr.yaml) | method | Loshchilov and Hutter | 2016 | SGDR | 5 |  | 2 | 3 |
| [`2016-martinez-relaxed-emd`](2016-martinez-relaxed-emd.yaml) | method | Martinez et al. | 2016 | Relaxed EMD | 0 |  |  |  |
| [`2016-murdock-blockout`](2016-murdock-blockout.yaml) | method | Murdock et al. | 2016 | Blockout (hard, learned) | 3 | 1 | 1 | 1 |
| [`2016-pan-hope`](2016-pan-hope.yaml) | method | Pan and Jiang | 2016 | HOPE | 6 |  | 3 | 3 |
| [`2016-shah-resnet-elu`](2016-shah-resnet-elu.yaml) | method | Shah et al. | 2016 | ResNet with ELU | 6 |  | 5 | 1 |
| [`2016-shang-crelu`](2016-shang-crelu.yaml) | method | Shang et al. | 2016 | CReLU | 16 | 10 | 3 | 3 |
| [`2016-simon-batch-norm-pretrained`](2016-simon-batch-norm-pretrained.yaml) | method | Simon et al. | 2016 | Pre-trained models with batch normalization | 4 | 4 |  |  |
| [`2016-sun-latent-model`](2016-sun-latent-model.yaml) | method | Sun et al. | 2016 | Latent Model Ensemble | 2 |  | 1 | 1 |
| [`2016-ullah-spyr-cnn`](2016-ullah-spyr-cnn.yaml) | method | Ullah and Petrosino | 2016 | SPyr CNN | 14 | 7 | 4 | 3 |
| [`2016-wu-wider-or-deeper-resnet`](2016-wu-wider-or-deeper-resnet.yaml) | method | Wu et al. | 2016 | Wider or Deeper ResNet | 7 | 7 |  |  |
| [`2016-zagoruyko-attention-transfer`](2016-zagoruyko-attention-transfer.yaml) | method | Zagoruyko and Komodakis | 2016 | Attention transfer (AT) | 5 | 1 | 4 |  |
| [`2016-zagoruyko-wide-residual-networks`](2016-zagoruyko-wide-residual-networks.yaml) | method | Zagoruyko and Komodakis | 2016 | Wide Residual Networks | 12 | 6 | 3 | 3 |
| [`2016-zhai-dcnn`](2016-zhai-dcnn.yaml) | method | Zhai et al. | 2016 | DCNN | 5 | 1 | 2 | 2 |
| [`2016-zoph-neural-architecture-search`](2016-zoph-neural-architecture-search.yaml) | method | Zoph and Le | 2016 | Neural Architecture Search | 4 |  | 4 |  |
| [`2017-bolukbasi-adaptive-network-selection`](2017-bolukbasi-adaptive-network-selection.yaml) | method | Bolukbasi et al. | 2017 | adaptive network selection | 0 |  |  |  |
| [`2017-boulch-sharesnet`](2017-boulch-sharesnet.yaml) | method | Boulch | 2017 | ShaResNet | 7 | 4 | 2 | 1 |
| [`2017-chen-dpn`](2017-chen-dpn.yaml) | method | Chen et al. | 2017 | DPN | 6 | 6 |  |  |
| [`2017-chen-gm-net`](2017-chen-gm-net.yaml) | method | Chen and Li | 2017 | GM-Net | 8 |  | 4 | 4 |
| [`2017-chollet-xception`](2017-chollet-xception.yaml) | method | Chollet | 2017 | Xception | 1 | 1 |  |  |
| [`2017-codreanu-large-minibatch-sgd`](2017-codreanu-large-minibatch-sgd.yaml) | method | Codreanu et al. | 2017 | Large minibatch SGD | 9 | 9 |  |  |
| [`2017-devries-cutout`](2017-devries-cutout.yaml) | method | DeVries and Taylor | 2017 | Cutout | 10 |  | 5 | 5 |
| [`2017-dong-eraserelu`](2017-dong-eraserelu.yaml) | method | Dong et al. | 2017 | EraseReLU | 25 | 2 | 12 | 11 |
| [`2017-figurnov-sact`](2017-figurnov-sact.yaml) | method | Figurnov et al. | 2017 | SACT | 6 | 6 |  |  |
| [`2017-gastaldi-shake-shake`](2017-gastaldi-shake-shake.yaml) | method | Gastaldi | 2017 | Shake-Shake regularization | 4 |  | 3 | 1 |
| [`2017-gitman-batch-weight-norm`](2017-gitman-batch-weight-norm.yaml) | comparative | Gitman and Ginsburg | 2017 |  | 0 |  |  |  |
| [`2017-gomez-revnet`](2017-gomez-revnet.yaml) | method | Gomez et al. | 2017 | RevNet | 7 | 1 | 3 | 3 |
| [`2017-han-pyramidnet`](2017-han-pyramidnet.yaml) | method | Han et al. | 2017 | PyramidNet | 20 | 6 | 7 | 7 |
| [`2017-howard-mobilenets`](2017-howard-mobilenets.yaml) | method | Howard et al. | 2017 | MobileNets | 8 | 8 |  |  |
| [`2017-hu-senet`](2017-hu-senet.yaml) | method | Hu et al. | 2017 | SENet | 19 | 11 | 4 | 4 |
| [`2017-huang-pbwn`](2017-huang-pbwn.yaml) | method | Huang et al. | 2017 | PBWN | 16 | 2 | 7 | 7 |
| [`2017-huang-snapshot-ensembles`](2017-huang-snapshot-ensembles.yaml) | method | Huang et al. | 2017 | Snapshot Ensembles | 9 | 1 | 4 | 4 |
| [`2017-kim-branched-resnet`](2017-kim-branched-resnet.yaml) | method | Kim et al. | 2017 | Branched ResNet | 2 | 2 |  |  |
| [`2017-kossaifi-tensor-regression-networks`](2017-kossaifi-tensor-regression-networks.yaml) | method | Kossaifi et al. | 2017 | Tensor Regression Networks | 8 | 8 |  |  |
| [`2017-kuen-delugenet`](2017-kuen-delugenet.yaml) | method | Kuen et al. | 2017 | DelugeNet | 9 | 3 | 3 | 3 |
| [`2017-li-isqrt-cov`](2017-li-isqrt-cov.yaml) | method | Li et al. | 2017 | iSQRT-COV | 3 | 3 |  |  |
| [`2017-liu-hierarchical-representations`](2017-liu-hierarchical-representations.yaml) | method | Liu et al. | 2017 | Hierarchical Representations | 3 | 1 | 2 |  |
| [`2017-liu-progressive-neural-architecture-search`](2017-liu-progressive-neural-architecture-search.yaml) | method | Liu et al. | 2017 | Progressive Neural Architecture Search | 7 | 2 | 5 |  |
| [`2017-qiu-frelu`](2017-qiu-frelu.yaml) | method | Qiu et al. | 2017 | FReLU | 13 | 1 | 6 | 6 |
| [`2017-ramachandran-swish`](2017-ramachandran-swish.yaml) | method | Ramachandran et al. | 2017 | Swish | 15 | 9 | 3 | 3 |
| [`2017-real-large-scale-evolution`](2017-real-large-scale-evolution.yaml) | method | Real et al. | 2017 | Large-Scale Evolution | 3 |  | 2 | 1 |
| [`2017-redmon-yolo9000`](2017-redmon-yolo9000.yaml) | method | Redmon and Farhadi | 2017 | YOLO9000 | 2 | 2 |  |  |
| [`2017-sabour-capsnet`](2017-sabour-capsnet.yaml) | method | Sabour et al. | 2017 | CapsNet | 1 |  | 1 |  |
| [`2017-sun-scn`](2017-sun-scn.yaml) | method | Sun et al. | 2017 | SCN | 6 |  | 3 | 3 |
| [`2017-sun-unreasonable-effectiveness`](2017-sun-unreasonable-effectiveness.yaml) | comparative | Sun et al. | 2017 |  | 1 | 1 |  |  |
| [`2017-szegedy-inception-v4`](2017-szegedy-inception-v4.yaml) | method | Szegedy et al. | 2017 | Inception-v4, Inception-ResNet | 10 | 10 |  |  |
| [`2017-takeda-swgridnet`](2017-takeda-swgridnet.yaml) | method | Takeda | 2017 | SwGridNet | 5 |  | 3 | 2 |
| [`2017-thoma-analysis-optimization`](2017-thoma-analysis-optimization.yaml) | thesis | Thoma | 2017 |  | 8 |  | 4 | 4 |
| [`2017-wang-residual-attention`](2017-wang-residual-attention.yaml) | method | Wang et al. | 2017 | Residual Attention Network | 10 | 4 | 3 | 3 |
| [`2017-wu-blockdrop`](2017-wu-blockdrop.yaml) | method | Wu et al. | 2017 | BlockDrop | 9 | 3 | 4 | 2 |
| [`2017-wu-shift`](2017-wu-shift.yaml) | method | Wu et al. | 2017 | Shift | 30 | 6 | 12 | 12 |
| [`2017-xie-resnext`](2017-xie-resnext.yaml) | method | Xie et al. | 2017 | ResNeXt | 6 | 2 | 2 | 2 |
| [`2017-zagoruyko-diracnets`](2017-zagoruyko-diracnets.yaml) | method | Zagoruyko and Komodakis | 2017 | DiracNets | 6 | 2 | 2 | 2 |
| [`2017-zhang-mixup`](2017-zhang-mixup.yaml) | method | Zhang et al. | 2017 | mixup | 13 | 7 | 3 | 3 |
| [`2017-zhang-shufflenet`](2017-zhang-shufflenet.yaml) | method | Zhang et al. | 2017 | ShuffleNet | 6 | 6 |  |  |
| [`2017-zhao-2w-cnn`](2017-zhao-2w-cnn.yaml) | method | Zhao and Itti | 2017 | 2W-CNN | 0 |  |  |  |
| [`2017-zhong-blockqnn`](2017-zhong-blockqnn.yaml) | method | Zhong et al. | 2017 | BlockQNN | 10 | 2 | 4 | 4 |
| [`2017-zhong-random-erasing`](2017-zhong-random-erasing.yaml) | method | Zhong et al. | 2017 | Random Erasing | 24 |  | 12 | 12 |
| [`2017-zoph-nasnet`](2017-zoph-nasnet.yaml) | method | Zoph et al. | 2017 | NASNet | 12 | 6 | 6 |  |
| [`2017-zoumpourlis-volterra-convolution`](2017-zoumpourlis-volterra-convolution.yaml) | method | Zoumpourlis et al. | 2017 | Volterra-based convolution | 2 |  | 1 | 1 |
| [`2018-bagherinezhad-label-refinery`](2018-bagherinezhad-label-refinery.yaml) | method | Bagherinezhad et al. | 2018 | Label Refinery | 12 | 12 |  |  |
| [`2018-belilovsky-simcnn`](2018-belilovsky-simcnn.yaml) | method | Belilovsky et al. | 2018 | SimCNN | 7 | 4 | 3 |  |
| [`2018-berestizshevsky-cascaded-inference`](2018-berestizshevsky-cascaded-inference.yaml) | method | Berestizshevsky and Even | 2018 | Cascaded inference | 18 | 6 | 6 | 6 |
| [`2018-cai-path-level-transformation`](2018-cai-path-level-transformation.yaml) | method | Cai et al. | 2018 | Path-Level Network Transformation | 10 | 2 | 8 |  |
| [`2018-cai-proxylessnas`](2018-cai-proxylessnas.yaml) | method | Cai et al. | 2018 | ProxylessNAS | 7 | 5 | 2 |  |
| [`2018-chen-a2-nets`](2018-chen-a2-nets.yaml) | method | Chen et al. | 2018 | A2-Net | 1 | 1 |  |  |
| [`2018-chen-kdfm`](2018-chen-kdfm.yaml) | method | Chen et al. | 2018 | KDFM | 6 | 1 |  | 5 |
| [`2018-chen-renas`](2018-chen-renas.yaml) | method | Chen et al. | 2018 | RENAS | 2 | 1 | 1 |  |
| [`2018-cheng-drop-and-refresh`](2018-cheng-drop-and-refresh.yaml) | method | Cheng et al. | 2018 | Drop-and-Refresh (DaR) | 13 | 7 | 3 | 3 |
| [`2018-cubuk-autoaugment`](2018-cubuk-autoaugment.yaml) | method | Cubuk et al. | 2018 | AutoAugment | 13 | 4 | 6 | 3 |
| [`2018-dong-dpp-net`](2018-dong-dpp-net.yaml) | method | Dong et al. | 2018 | DPP-Net | 7 | 2 | 5 |  |
| [`2018-ebrahimi-residual-study`](2018-ebrahimi-residual-study.yaml) | comparative | Ebrahimi and Abadi | 2018 |  | 0 |  |  |  |
| [`2018-elfwing-ubrnet`](2018-elfwing-ubrnet.yaml) | method | Elfwing et al. | 2018 | UBRnet | 9 |  | 6 | 3 |
| [`2018-furlanello-born-again-networks`](2018-furlanello-born-again-networks.yaml) | method | Furlanello et al. | 2018 | Born-Again Networks | 20 |  | 8 | 12 |
| [`2018-ghiasi-dropblock`](2018-ghiasi-dropblock.yaml) | method | Ghiasi et al. | 2018 | DropBlock | 3 | 3 |  |  |
| [`2018-han-pcn`](2018-han-pcn.yaml) | method | Han et al. | 2018 | PCN | 6 | 2 | 2 | 2 |
| [`2018-hu-gather-excite`](2018-hu-gather-excite.yaml) | method | Hu et al. | 2018 | Gather-Excite | 24 | 6 | 9 | 9 |
| [`2018-hua-cgnet`](2018-hua-cgnet.yaml) | method | Hua et al. | 2018 | CGNet (channel gating neural network) | 13 | 7 | 6 |  |
| [`2018-huang-gpipe`](2018-huang-gpipe.yaml) | method | Huang et al. | 2018 | GPipe | 3 | 1 | 1 | 1 |
| [`2018-izmailov-swa`](2018-izmailov-swa.yaml) | method | Izmailov et al. | 2018 | SWA | 28 | 6 | 11 | 11 |
| [`2018-juefei-xu-pnn`](2018-juefei-xu-pnn.yaml) | method | Juefei-Xu et al. | 2018 | PNN | 3 | 2 | 1 |  |
| [`2018-lan-one`](2018-lan-one.yaml) | method | Lan et al. | 2018 | ONE | 11 | 3 | 4 | 4 |
| [`2018-li-polu`](2018-li-polu.yaml) | method | Li et al. | 2018 | PoLU | 24 |  | 12 | 12 |
| [`2018-liang-drop-activation`](2018-liang-drop-activation.yaml) | method | Liang et al. | 2018 | Drop-Activation | 18 | 2 | 8 | 8 |
| [`2018-liu-darts`](2018-liu-darts.yaml) | method | Liu et al. | 2018 | DARTS | 3 | 1 | 2 |  |
| [`2018-liu-vclt`](2018-liu-vclt.yaml) | method | Liu et al. | 2018 | VCLT | 4 | 2 |  | 2 |
| [`2018-liu-vt-cnn`](2018-liu-vt-cnn.yaml) | method | Liu et al. | 2018 | VT-CNN | 5 |  | 2 | 3 |
| [`2018-luo-neural-architecture-optimization`](2018-luo-neural-architecture-optimization.yaml) | method | Luo et al. | 2018 | Neural Architecture Optimization | 9 | 1 | 6 | 2 |
| [`2018-ma-shufflenet-v2`](2018-ma-shufflenet-v2.yaml) | method | Ma et al. | 2018 | ShuffleNet V2 | 5 | 5 |  |  |
| [`2018-mahajan-weakly-supervised-pretraining`](2018-mahajan-weakly-supervised-pretraining.yaml) | method | Mahajan et al. | 2018 | Weakly supervised pretraining | 3 | 3 |  |  |
| [`2018-manjunatha-class-subset-selection`](2018-manjunatha-class-subset-selection.yaml) | method | Manjunatha et al. | 2018 | Class subset selection | 0 |  |  |  |
| [`2018-nayebi-convrnn`](2018-nayebi-convrnn.yaml) | method | Nayebi et al. | 2018 | ConvRNN | 1 | 1 |  |  |
| [`2018-pham-enas`](2018-pham-enas.yaml) | method | Pham et al. | 2018 | ENAS | 4 |  | 4 |  |
| [`2018-real-regularized-evolution`](2018-real-regularized-evolution.yaml) | method | Real et al. | 2018 | Regularized evolution | 4 | 2 | 2 |  |
| [`2018-sadigh-ccnn`](2018-sadigh-ccnn.yaml) | method | Sadigh and Sen | 2018 | CCNN | 20 |  | 12 | 8 |
| [`2018-saha-class2str`](2018-saha-class2str.yaml) | method | Saha et al. | 2018 | Class2Str | 3 | 1 | 1 | 1 |
| [`2018-sandler-mobilenetv2`](2018-sandler-mobilenetv2.yaml) | method | Sandler et al. | 2018 | MobileNetV2 | 2 | 2 |  |  |
| [`2018-shaw-base`](2018-shaw-base.yaml) | method | Shaw et al. | 2018 | BASE | 5 | 2 | 3 |  |
| [`2018-streeter-cascade-generation`](2018-streeter-cascade-generation.yaml) | method | Streeter | 2018 | Cascade generation algorithm | 0 |  |  |  |
| [`2018-wang-batch-kalman-normalization`](2018-wang-batch-kalman-normalization.yaml) | method | Wang et al. | 2018 | Batch Kalman Normalization | 4 | 2 | 1 | 1 |
| [`2018-woo-cbam`](2018-woo-cbam.yaml) | method | Woo et al. | 2018 | CBAM | 10 | 10 |  |  |
| [`2018-wu-group-normalization`](2018-wu-group-normalization.yaml) | method | Wu and He | 2018 | Group Normalization | 1 | 1 |  |  |
| [`2018-xie-snas`](2018-xie-snas.yaml) | method | Xie et al. | 2018 | SNAS | 4 | 1 | 3 |  |
| [`2018-yang-cliquenet`](2018-yang-cliquenet.yaml) | method | Yang et al. | 2018 | CliqueNet | 24 | 6 | 9 | 9 |
| [`2018-yu-epsilon-resnet`](2018-yu-epsilon-resnet.yaml) | method | Yu et al. | 2018 | ε-ResNet | 0 |  |  |  |
| [`2018-zhang-dpl`](2018-zhang-dpl.yaml) | method | Zhang and Xu | 2018 | DPL | 24 |  | 12 | 12 |
| [`2018-zhang-dso-nas`](2018-zhang-dso-nas.yaml) | method | Zhang et al. | 2018 | DSO-NAS | 5 | 3 | 2 |  |
| [`2018-zhang-evolved-cnn-topologies`](2018-zhang-evolved-cnn-topologies.yaml) | method | Zhang et al. | 2018 | Evolved CNN topologies | 14 |  | 7 | 7 |
| [`2018-zhang-graph-hypernetwork`](2018-zhang-graph-hypernetwork.yaml) | method | Zhang et al. | 2018 | GHN | 3 | 1 | 2 |  |
| [`2018-zhang-prognet`](2018-zhang-prognet.yaml) | method | Zhang et al. | 2018 | ProgNet | 5 | 5 |  |  |
| [`2019-abai-densenet`](2019-abai-densenet.yaml) | method | Abai and Rajmalwar | 2019 | DenseNet-based models | 0 |  |  |  |
| [`2019-asif-ekd`](2019-asif-ekd.yaml) | method | Asif et al. | 2019 | EKD | 3 |  | 2 | 1 |
| [`2019-assuncao-denser`](2019-assuncao-denser.yaml) | method | Assunção et al. | 2019 | DENSER | 4 |  | 2 | 2 |
| [`2019-azim-dilated-vgg`](2019-azim-dilated-vgg.yaml) | method | Azim and Ratul | 2019 | Dilated VGG | 4 |  | 2 | 2 |
| [`2019-baran-safe-augmentation`](2019-baran-safe-augmentation.yaml) | method | Baran et al. | 2019 | Safe Augmentation | 12 |  | 8 | 4 |
| [`2019-bashivan-tg-sage`](2019-bashivan-tg-sage.yaml) | method | Bashivan et al. | 2019 | TG-SAGE | 7 | 3 | 2 | 2 |
| [`2019-bejnordi-batch-shaping`](2019-bejnordi-batch-shaping.yaml) | method | Bejnordi et al. | 2019 | Batch-Shaping | 6 | 6 |  |  |
| [`2019-bello-attention-augmentation`](2019-bello-attention-augmentation.yaml) | method | Bello et al. | 2019 | Attention Augmentation | 9 | 8 |  | 1 |
| [`2019-berman-multigrain`](2019-berman-multigrain.yaml) | method | Berman et al. | 2019 | MultiGrain | 2 | 2 |  |  |
| [`2019-birodkar-closed-form-learned-pooling`](2019-birodkar-closed-form-learned-pooling.yaml) | method | Birodkar et al. | 2019 | Closed-Form Learned Pooling | 4 |  | 2 | 2 |
| [`2019-cai-once-for-all`](2019-cai-once-for-all.yaml) | method | Cai et al. | 2019 | Once-for-All | 6 | 6 |  |  |
| [`2019-casale-parsec`](2019-casale-parsec.yaml) | method | Casale et al. | 2019 | PARSEC | 4 | 2 | 2 |  |
| [`2019-chen-addernet`](2019-chen-addernet.yaml) | method | Chen et al. | 2019 | AdderNet | 9 | 3 | 3 | 3 |
| [`2019-chen-deepsquare`](2019-chen-deepsquare.yaml) | method | Chen et al. | 2019 | DeepSquare | 14 | 12 | 2 |  |
| [`2019-chen-fe-net`](2019-chen-fe-net.yaml) | method | Chen et al. | 2019 | FE-Net | 4 | 4 |  |  |
| [`2019-chen-hcot`](2019-chen-hcot.yaml) | method | Chen et al. | 2019 | HCOT | 9 | 1 |  | 8 |
| [`2019-chen-metakernel`](2019-chen-metakernel.yaml) | method | Chen et al. | 2019 | metaKernel | 2 | 2 |  |  |
| [`2019-chen-octconv`](2019-chen-octconv.yaml) | method | Chen et al. | 2019 | OctConv | 12 | 12 |  |  |
| [`2019-chen-p-darts`](2019-chen-p-darts.yaml) | method | Chen et al. | 2019 | P-DARTS | 10 | 2 | 4 | 4 |
| [`2019-cheng-msnet`](2019-cheng-msnet.yaml) | method | Cheng et al. | 2019 | MSNet | 12 | 12 |  |  |
| [`2019-cheng-swiftnet`](2019-cheng-swiftnet.yaml) | method | Cheng et al. | 2019 | SwiftNet | 12 | 12 |  |  |
| [`2019-chitta-ensemble-active-learning`](2019-chitta-ensemble-active-learning.yaml) | method | Chitta et al. | 2019 | Ensemble Active Learning | 0 |  |  |  |
| [`2019-chu-fair-darts`](2019-chu-fair-darts.yaml) | method | Chu et al. | 2019 | Fair DARTS | 7 | 5 | 2 |  |
| [`2019-dai-chamnet`](2019-dai-chamnet.yaml) | method | Dai et al. | 2019 | ChamNet | 5 | 5 |  |  |
| [`2019-dogan-lcl`](2019-dogan-lcl.yaml) | method | Dogan et al. | 2019 | Label-similarity curriculum learning (LCL) | 15 | 9 |  | 6 |
| [`2019-dong-htcnn`](2019-dong-htcnn.yaml) | method | Dong et al. | 2019 | HTCNN | 0 |  |  |  |
| [`2019-dong-setn`](2019-dong-setn.yaml) | method | Dong and Yang | 2019 | SETN | 6 | 4 | 1 | 1 |
| [`2019-elsayed-saccader`](2019-elsayed-saccader.yaml) | method | Elsayed et al. | 2019 | Saccader | 1 | 1 |  |  |
| [`2019-fang-betanas`](2019-fang-betanas.yaml) | method | Fang et al. | 2019 | BETANAS | 6 | 6 |  |  |
| [`2019-fang-densenas`](2019-fang-densenas.yaml) | method | Fang et al. | 2019 | DenseNAS | 7 | 7 |  |  |
| [`2019-feng-resnetx`](2019-feng-resnetx.yaml) | method | Feng et al. | 2019 | ResNetX | 21 |  | 12 | 9 |
| [`2019-fong-occlusion-augmentation`](2019-fong-occlusion-augmentation.yaml) | method | Fong and Vedaldi | 2019 | Occlusion augmentation with joint training | 4 | 4 |  |  |
| [`2019-gowda-colornet`](2019-gowda-colornet.yaml) | method | Gowda and Yuan | 2019 | ColorNet | 10 | 2 | 4 | 4 |
| [`2019-guo-single-path-one-shot`](2019-guo-single-path-one-shot.yaml) | method | Guo et al. | 2019 | Single Path One-Shot | 2 | 2 |  |  |
| [`2019-han-ghostnet`](2019-han-ghostnet.yaml) | method | Han et al. | 2019 | GhostNet | 7 | 5 | 2 |  |
| [`2019-he-bag-of-tricks`](2019-he-bag-of-tricks.yaml) | method | He et al. | 2019 | Bag of Tricks | 3 | 3 |  |  |
| [`2019-he-mgnet`](2019-he-mgnet.yaml) | method | He and Xu | 2019 | MgNet | 8 |  | 4 | 4 |
| [`2019-henaff-cpc-v2`](2019-henaff-cpc-v2.yaml) | method | Hénaff et al. | 2019 | CPC v2 | 1 | 1 |  |  |
| [`2019-howard-mobilenetv3`](2019-howard-mobilenetv3.yaml) | method | Howard et al. | 2019 | MobileNetV3 | 4 | 4 |  |  |
| [`2019-hundt-sharpdarts`](2019-hundt-sharpdarts.yaml) | method | Hundt et al. | 2019 | sharpDARTS | 9 | 3 | 6 |  |
| [`2019-inoue-multi-sample-dropout`](2019-inoue-multi-sample-dropout.yaml) | method | Inoue | 2019 | Multi-sample dropout | 5 | 1 | 2 | 2 |
| [`2019-javaheripi-swnet`](2019-javaheripi-swnet.yaml) | method | Javaheripi et al. | 2019 | SWNet | 5 | 2 | 2 | 1 |
| [`2019-jin-rc-darts`](2019-jin-rc-darts.yaml) | method | Jin et al. | 2019 | RC-DARTS | 7 | 4 | 3 |  |
| [`2019-jin-rco`](2019-jin-rco.yaml) | method | Jin et al. | 2019 | RCO | 2 | 1 |  | 1 |
| [`2019-kang-kdas`](2019-kang-kdas.yaml) | method | Kang et al. | 2019 | KDAS | 4 |  |  | 4 |
| [`2019-kolesnikov-big-transfer`](2019-kolesnikov-big-transfer.yaml) | method | Kolesnikov et al. | 2019 | Big Transfer (BiT) | 9 | 3 | 3 | 3 |
| [`2019-kopuklu-lrunet`](2019-kopuklu-lrunet.yaml) | method | Köpüklü et al. | 2019 | LruNet | 2 |  | 1 | 1 |
| [`2019-kundu-psconv`](2019-kundu-psconv.yaml) | method | Kundu et al. | 2019 | pSConv | 6 |  | 6 |  |
| [`2019-li-attentive-normalization`](2019-li-attentive-normalization.yaml) | method | Li et al. | 2019 | Attentive Normalization | 11 | 11 |  |  |
| [`2019-li-dna`](2019-li-dna.yaml) | method | Li et al. | 2019 | DNA | 7 | 5 | 1 | 1 |
| [`2019-li-hbonet`](2019-li-hbonet.yaml) | method | Li et al. | 2019 | HBONet | 6 | 6 |  |  |
| [`2019-li-improved-techniques`](2019-li-improved-techniques.yaml) | method | Li et al. | 2019 | Improved techniques | 7 |  |  | 7 |
| [`2019-li-linear-schedule`](2019-li-linear-schedule.yaml) | method | Li et al. | 2019 | linear schedule | 1 | 1 |  |  |
| [`2019-li-scalenet`](2019-li-scalenet.yaml) | method | Li et al. | 2019 | ScaleNet | 7 | 4 |  | 3 |
| [`2019-li-sge`](2019-li-sge.yaml) | method | Li et al. | 2019 | SGE | 2 | 2 |  |  |
| [`2019-li-sknet`](2019-li-sknet.yaml) | method | Li et al. | 2019 | SKNet | 9 | 7 | 1 | 1 |
| [`2019-li-stacnas`](2019-li-stacnas.yaml) | method | Li et al. | 2019 | StacNAS | 4 | 2 | 1 | 1 |
| [`2019-lim-fast-autoaugment`](2019-lim-fast-autoaugment.yaml) | method | Lim et al. | 2019 | Fast AutoAugment | 12 | 2 | 6 | 4 |
| [`2019-liu-akd`](2019-liu-akd.yaml) | method | Liu et al. | 2019 | AKD | 6 | 6 |  |  |
| [`2019-liu-bad-global`](2019-liu-bad-global.yaml) | comparative | Liu et al. | 2019 |  | 8 |  | 8 |  |
| [`2019-lu-nsganetv1`](2019-lu-nsganetv1.yaml) | method | Lu et al. | 2019 | NSGANetV1 | 13 | 3 | 5 | 5 |
| [`2019-luo-balanced-nao`](2019-luo-balanced-nao.yaml) | method | Luo et al. | 2019 | Balanced NAO | 2 | 1 | 1 |  |
| [`2019-mehta-dicenet`](2019-mehta-dicenet.yaml) | method | Mehta et al. | 2019 | DiCENet | 12 | 12 |  |  |
| [`2019-mehta-espnetv2`](2019-mehta-espnetv2.yaml) | method | Mehta et al. | 2019 | ESPNetv2 | 2 | 2 |  |  |
| [`2019-michel-dvolver`](2019-michel-dvolver.yaml) | method | Michel et al. | 2019 | DVOLVER | 13 | 10 | 3 |  |
| [`2019-misra-mish`](2019-misra-mish.yaml) | method | Misra | 2019 | Mish | 20 | 8 | 12 |  |
| [`2019-muller-label-smoothing`](2019-muller-label-smoothing.yaml) | comparative | Müller et al. | 2019 |  | 0 |  |  |  |
| [`2019-nayman-xnas`](2019-nayman-xnas.yaml) | method | Nayman et al. | 2019 | XNAS | 5 | 1 | 3 | 1 |
| [`2019-peng-cckd`](2019-peng-cckd.yaml) | method | Peng et al. | 2019 | CCKD | 3 | 1 |  | 2 |
| [`2019-qiu-sdas`](2019-qiu-sdas.yaml) | method | Qiu et al. | 2019 | SDAS | 6 | 3 | 3 |  |
| [`2019-ramachandran-stand-alone-self-attention`](2019-ramachandran-stand-alone-self-attention.yaml) | method | Ramachandran et al. | 2019 | Stand-Alone Self-Attention | 6 | 6 |  |  |
| [`2019-retsinas-recnets`](2019-retsinas-recnets.yaml) | method | Retsinas et al. | 2019 | RecNets | 24 |  | 12 | 12 |
| [`2019-shridhar-probact`](2019-shridhar-probact.yaml) | method | Shridhar et al. | 2019 | ProbAct | 2 |  | 1 | 1 |
| [`2019-stamoulis-single-path-nas-device-aware`](2019-stamoulis-single-path-nas-device-aware.yaml) | method | Stamoulis et al. | 2019 | Single-Path NAS | 1 | 1 |  |  |
| [`2019-stamoulis-single-path-nas`](2019-stamoulis-single-path-nas.yaml) | method | Stamoulis et al. | 2019 | Single-Path NAS | 1 | 1 |  |  |
| [`2019-sun-dks`](2019-sun-dks.yaml) | method | Sun et al. | 2019 | DKS | 11 | 3 |  | 8 |
| [`2019-sun-fishnet`](2019-sun-fishnet.yaml) | method | Sun et al. | 2019 | FishNet | 2 | 2 |  |  |
| [`2019-tan-efficientnet`](2019-tan-efficientnet.yaml) | method | Tan and Le | 2019 | EfficientNet | 12 | 8 | 2 | 2 |
| [`2019-tan-mixconv`](2019-tan-mixconv.yaml) | method | Tan and Le | 2019 | MixConv | 3 | 3 |  |  |
| [`2019-tan-mnasnet`](2019-tan-mnasnet.yaml) | method | Tan et al. | 2019 | MnasNet | 3 | 3 |  |  |
| [`2019-tian-crd`](2019-tian-crd.yaml) | method | Tian et al. | 2019 | CRD | 8 | 1 |  | 7 |
| [`2019-touvron-train-test-resolution-adaptation`](2019-touvron-train-test-resolution-adaptation.yaml) | method | Touvron et al. | 2019 | Train-test resolution adaptation | 6 | 6 |  |  |
| [`2019-wan-dtnh`](2019-wan-dtnh.yaml) | method | Wan et al. | 2019 | DTNH | 6 |  | 6 |  |
| [`2019-wang-a-darts`](2019-wang-a-darts.yaml) | method | Wang et al. | 2019 | A-DARTS | 3 | 2 | 1 |  |
| [`2019-wang-eca-net`](2019-wang-eca-net.yaml) | method | Wang et al. | 2019 | ECA-Net | 6 | 6 |  |  |
| [`2019-wang-elastic`](2019-wang-elastic.yaml) | method | Wang et al. | 2019 | ELASTIC | 7 | 7 |  |  |
| [`2019-wang-hrnet`](2019-wang-hrnet.yaml) | method | Wang et al. | 2019 | HRNet | 6 | 6 |  |  |
| [`2019-wang-icasc`](2019-wang-icasc.yaml) | method | Wang et al. | 2019 | ICASC | 3 | 2 |  | 1 |
| [`2019-wen-dtd-ka`](2019-wen-dtd-ka.yaml) | method | Wen et al. | 2019 | DTD-KA | 3 |  |  | 3 |
| [`2019-wortsman-dnw`](2019-wortsman-dnw.yaml) | method | Wortsman et al. | 2019 | DNW | 9 | 5 | 4 |  |
| [`2019-wu-deep-octonion-networks`](2019-wu-deep-octonion-networks.yaml) | method | Wu et al. | 2019 | Deep Octonion Networks | 0 |  |  |  |
| [`2019-wu-fbnet`](2019-wu-fbnet.yaml) | method | Wu et al. | 2019 | FBNet | 9 | 9 |  |  |
| [`2019-xie-noisy-student`](2019-xie-noisy-student.yaml) | method | Xie et al. | 2019 | Noisy Student Training | 1 | 1 |  |  |
| [`2019-xie-online-distillation`](2019-xie-online-distillation.yaml) | method | Xie et al. | 2019 | Online distillation (OD) | 15 | 7 | 8 |  |
| [`2019-xiong-antnet`](2019-xiong-antnet.yaml) | method | Xiong et al. | 2019 | ANTNet | 7 | 4 |  | 3 |
| [`2019-xu-pc-darts`](2019-xu-pc-darts.yaml) | method | Xu et al. | 2019 | PC-DARTS | 3 | 2 | 1 |  |
| [`2019-yang-cars`](2019-yang-cars.yaml) | method | Yang et al. | 2019 | CARS | 18 | 9 | 9 |  |
| [`2019-yang-condconv`](2019-yang-condconv.yaml) | method | Yang et al. | 2019 | CondConv | 6 | 6 |  |  |
| [`2019-yazdanbakhsh-deep-neuro-fuzzy`](2019-yazdanbakhsh-deep-neuro-fuzzy.yaml) | method | Yazdanbakhsh and Dick | 2019 | Deep neuro-fuzzy network | 2 |  | 1 | 1 |
| [`2019-yu-autoslim`](2019-yu-autoslim.yaml) | method | Yu and Huang | 2019 | AutoSlim | 16 | 12 | 4 |  |
| [`2019-yuan-tf-kd`](2019-yuan-tf-kd.yaml) | method | Yuan et al. | 2019 | Tf-KD | 18 | 8 |  | 10 |
| [`2019-yun-cutmix`](2019-yun-cutmix.yaml) | method | Yun et al. | 2019 | CutMix | 7 | 3 | 1 | 3 |
| [`2019-zhang-autoshrink`](2019-zhang-autoshrink.yaml) | method | Zhang et al. | 2019 | AutoShrink | 3 | 2 | 1 |  |
| [`2019-zhang-en2as`](2019-zhang-en2as.yaml) | method | Zhang et al. | 2019 | EN2AS | 3 | 1 | 2 |  |
| [`2019-zheng-mdenas`](2019-zheng-mdenas.yaml) | method | Zheng et al. | 2019 | MdeNAS | 4 | 3 | 1 |  |
| [`2019-zhou-epnas`](2019-zhou-epnas.yaml) | method | Zhou et al. | 2019 | EPNAS | 11 | 2 | 9 |  |
| [`2019-zhu-eena`](2019-zhu-eena.yaml) | method | Zhu et al. | 2019 | EENA | 3 |  | 2 | 1 |
| [`2019-zhu-functionally-incremental-search`](2019-zhu-functionally-incremental-search.yaml) | method | Zhu et al. | 2019 | Functionally incremental search | 14 |  | 8 | 6 |
| [`2020-aich-multi-scale`](2020-aich-multi-scale.yaml) | method | Aich et al. | 2020 | Multi-Scale Weight Sharing Network | 6 | 6 |  |  |
| [`2020-alom-irrcnn`](2020-alom-irrcnn.yaml) | method | Alom et al. | 2020 | IRRCNN | 9 |  | 4 | 5 |
| [`2020-bai-mdeq`](2020-bai-mdeq.yaml) | method | Bai et al. | 2020 | MDEQ | 5 | 3 | 2 |  |
| [`2020-bender-tunas`](2020-bender-tunas.yaml) | method | Bender et al. | 2020 | TuNAS | 4 | 4 |  |  |
| [`2020-berman-aows`](2020-berman-aows.yaml) | method | Berman et al. | 2020 | AOWS | 11 | 11 |  |  |
| [`2020-biswas-tanhsoft`](2020-biswas-tanhsoft.yaml) | method | Biswas et al. | 2020 | TanhSoft | 20 |  | 8 | 12 |
| [`2020-can-data-ordering`](2020-can-data-ordering.yaml) | comparative | Can and Ezen-Can | 2020 |  | 0 |  |  |  |
| [`2020-cenggoro-incorporating-knowledge`](2020-cenggoro-incorporating-knowledge.yaml) | method | Cenggoro | 2020 | Transfer learning with knowledge distillation | 7 |  | 7 |  |
| [`2020-chen-drnas`](2020-chen-drnas.yaml) | method | Chen et al. | 2020 | DrNAS | 2 | 1 | 1 |  |
| [`2020-chen-dy-cnn`](2020-chen-dy-cnn.yaml) | method | Chen et al. | 2020 | DY-CNN | 7 | 7 |  |  |
| [`2020-chen-dy-relu`](2020-chen-dy-relu.yaml) | method | Chen et al. | 2020 | DY-ReLU | 10 | 10 |  |  |
| [`2020-chen-stackmix`](2020-chen-stackmix.yaml) | method | Chen et al. | 2020 | StackMix | 5 | 1 | 2 | 2 |
| [`2020-coiffier-thriftynets`](2020-coiffier-thriftynets.yaml) | method | Coiffier et al. | 2020 | ThriftyNets | 3 |  | 2 | 1 |
| [`2020-cubuk-randaugment`](2020-cubuk-randaugment.yaml) | method | Cubuk et al. | 2020 | RandAugment | 9 | 3 | 4 | 2 |
| [`2020-dabouei-supermix`](2020-dabouei-supermix.yaml) | method | Dabouei et al. | 2020 | SuperMix | 10 | 4 |  | 6 |
| [`2020-dai-nars`](2020-dai-nars.yaml) | method | Dai et al. | 2020 | NARS | 12 | 12 |  |  |
| [`2020-dao-kaleidoscope`](2020-dao-kaleidoscope.yaml) | method | Dao et al. | 2020 | Kaleidoscope | 3 | 3 |  |  |
| [`2020-daquan-mobilenext`](2020-daquan-mobilenext.yaml) | method | Daquan et al. | 2020 | MobileNeXt | 7 | 7 |  |  |
| [`2020-deng-lookup-vnets`](2020-deng-lookup-vnets.yaml) | method | Deng et al. | 2020 | Lookup-VNets | 8 | 2 | 3 | 3 |
| [`2020-ding-bnas-v2`](2020-ding-bnas-v2.yaml) | method | Ding et al. | 2020 | BNAS-v2 | 8 | 4 | 4 |  |
| [`2020-ding-bnas`](2020-ding-bnas.yaml) | method | Ding et al. | 2020 | BNAS | 10 | 1 | 9 |  |
| [`2020-dong-autohas`](2020-dong-autohas.yaml) | method | Dong et al. | 2020 | AutoHAS | 4 | 2 | 1 | 1 |
| [`2020-dosovitskiy-vit`](2020-dosovitskiy-vit.yaml) | method | Dosovitskiy et al. | 2020 | ViT | 9 | 3 | 3 | 3 |
| [`2020-du-lpt`](2020-du-lpt.yaml) | method | Du et al. | 2020 | LPT | 20 | 4 | 7 | 9 |
| [`2020-duta-pyconv`](2020-duta-pyconv.yaml) | method | Duta et al. | 2020 | PyConv | 6 | 6 |  |  |
| [`2020-fooladgar-rdensecnn`](2020-fooladgar-rdensecnn.yaml) | method | Fooladgar and Kasaei | 2020 | RDenseCNN | 9 | 3 | 3 | 3 |
| [`2020-foret-sam`](2020-foret-sam.yaml) | method | Foret et al. | 2020 | SAM | 11 | 3 | 4 | 4 |
| [`2020-freddi-cyclenet`](2020-freddi-cyclenet.yaml) | method | Freddi et al. | 2020 | CycleNet | 6 | 6 |  |  |
| [`2020-gao-rkd`](2020-gao-rkd.yaml) | method | Gao et al. | 2020 | RKD | 4 | 2 |  | 2 |
| [`2020-giuste-feature-set-ensembles`](2020-giuste-feature-set-ensembles.yaml) | method | Giuste and Vizcarra | 2020 | Feature set ensembles | 1 |  | 1 |  |
| [`2020-gong-maxup`](2020-gong-maxup.yaml) | method | Gong et al. | 2020 | MaxUp | 13 | 7 | 3 | 3 |
| [`2020-gruning-fp-resnet`](2020-gruning-fp-resnet.yaml) | method | Grüning et al. | 2020 | FP-ResNet | 1 | 1 |  |  |
| [`2020-guo-st-nas`](2020-guo-st-nas.yaml) | method | Guo et al. | 2020 | ST-NAS | 2 | 2 |  |  |
| [`2020-han-tinynet`](2020-han-tinynet.yaml) | method | Han et al. | 2020 | TinyNet | 6 | 6 |  |  |
| [`2020-hu-dsnas`](2020-hu-dsnas.yaml) | method | Hu et al. | 2020 | DSNAS | 1 | 1 |  |  |
| [`2020-hu-rwe`](2020-hu-rwe.yaml) | method | Hu et al. | 2020 | RWE | 5 | 1 | 4 |  |
| [`2020-hu-tf-nas`](2020-hu-tf-nas.yaml) | method | Hu et al. | 2020 | TF-NAS | 12 | 12 |  |  |
| [`2020-huang-stretchable-cells`](2020-huang-stretchable-cells.yaml) | method | Huang et al. | 2020 | Stretchable cells | 5 | 2 | 3 |  |
| [`2020-jordao-stage-wise-neural-architecture-search`](2020-jordao-stage-wise-neural-architecture-search.yaml) | method | Jordao et al. | 2020 | Stage-Wise Neural Architecture Search | 9 |  | 9 |  |
| [`2020-khosla-supcon`](2020-khosla-supcon.yaml) | method | Khosla et al. | 2020 | SupCon | 5 | 3 | 1 | 1 |
| [`2020-kumawat-depthwise-stft`](2020-kumawat-depthwise-stft.yaml) | method | Kumawat and Raman | 2020 | Depthwise-STFT | 12 |  | 6 | 6 |
| [`2020-lee-s3nas`](2020-lee-s3nas.yaml) | method | Lee et al. | 2020 | S3NAS | 5 | 5 |  |  |
| [`2020-li-autonl`](2020-li-autonl.yaml) | method | Li et al. | 2020 | AutoNL | 2 | 2 |  |  |
| [`2020-li-gaea`](2020-li-gaea.yaml) | method | Li et al. | 2020 | GAEA | 3 | 2 | 1 |  |
| [`2020-li-hexa`](2020-li-hexa.yaml) | method | Li et al. | 2020 | HEXA | 17 | 7 | 5 | 5 |
| [`2020-li-micronet`](2020-li-micronet.yaml) | method | Li et al. | 2020 | MicroNet | 8 | 8 |  |  |
| [`2020-li-pc-nas`](2020-li-pc-nas.yaml) | method | Li et al. | 2020 | PC-NAS | 2 | 2 |  |  |
| [`2020-li-san`](2020-li-san.yaml) | method | Li et al. | 2020 | SAN | 3 | 3 |  |  |
| [`2020-liu-adarem`](2020-liu-adarem.yaml) | method | Liu et al. | 2020 | AdaRem | 7 | 7 |  |  |
| [`2020-long-conditionally-deep`](2020-long-conditionally-deep.yaml) | method | Long et al. | 2020 | Conditionally deep hybrid network | 0 |  |  |  |
| [`2020-lu-muxconv`](2020-lu-muxconv.yaml) | method | Lu et al. | 2020 | MUXConv | 6 | 4 | 1 | 1 |
| [`2020-lu-nat`](2020-lu-nat.yaml) | method | Lu et al. | 2020 | NAT | 4 | 4 |  |  |
| [`2020-lu-nsganetv2`](2020-lu-nsganetv2.yaml) | method | Lu et al. | 2020 | NSGANetV2 | 4 | 4 |  |  |
| [`2020-luo-g-softmax`](2020-luo-g-softmax.yaml) | method | Luo et al. | 2020 | G-softmax | 8 |  | 4 | 4 |
| [`2020-luo-gbdt-nas`](2020-luo-gbdt-nas.yaml) | method | Luo et al. | 2020 | GBDT-NAS | 3 | 3 |  |  |
| [`2020-lyu-autoshufflenet`](2020-lyu-autoshufflenet.yaml) | method | Lyu et al. | 2020 | AutoShuffleNet | 4 | 4 |  |  |
| [`2020-ma-dcanet`](2020-ma-dcanet.yaml) | method | Ma et al. | 2020 | DCANet | 11 | 11 |  |  |
| [`2020-machida-msr-darts`](2020-machida-msr-darts.yaml) | method | Machida et al. | 2020 | MSR-DARTS | 2 | 1 | 1 |  |
| [`2020-markovich-golan-feature-whitening`](2020-markovich-golan-feature-whitening.yaml) | method | Markovich-Golan et al. | 2020 | Feature whitening via gradient transformation | 4 | 2 |  | 2 |
| [`2020-merchant-weak-augment`](2020-merchant-weak-augment.yaml) | method | Merchant et al. | 2020 | Weak Augment | 5 | 1 | 2 | 2 |
| [`2020-neyshabur-beta-lasso`](2020-neyshabur-beta-lasso.yaml) | method | Neyshabur | 2020 | β-lasso | 2 |  | 1 | 1 |
| [`2020-olmo-not-all`](2020-olmo-not-all.yaml) | method | Olmo et al. | 2020 | EKL | 4 | 1 | 2 | 1 |
| [`2020-osawa-sp-ngd`](2020-osawa-sp-ngd.yaml) | method | Osawa et al. | 2020 | SP-NGD | 6 | 6 |  |  |
| [`2020-ottelander-local-search`](2020-ottelander-local-search.yaml) | method | Ottelander et al. | 2020 | Local Search | 0 |  |  |  |
| [`2020-qi-isonet`](2020-qi-isonet.yaml) | method | Qi et al. | 2020 | ISONet | 8 | 8 |  |  |
| [`2020-radosavovic-regnet`](2020-radosavovic-regnet.yaml) | method | Radosavovic et al. | 2020 | RegNet | 12 | 12 |  |  |
| [`2020-safayenikoo-wus`](2020-safayenikoo-wus.yaml) | method | Safayenikoo and Akturk | 2020 | WUS | 16 |  | 8 | 8 |
| [`2020-saini-ulsam`](2020-saini-ulsam.yaml) | method | Saini et al. | 2020 | ULSAM | 4 | 4 |  |  |
| [`2020-shao-channel-equilibrium`](2020-shao-channel-equilibrium.yaml) | method | Shao et al. | 2020 | Channel Equilibrium | 6 | 6 |  |  |
| [`2020-shen-bs-nas`](2020-shen-bs-nas.yaml) | method | Shen et al. | 2020 | BS-NAS | 2 | 2 |  |  |
| [`2020-shen-meal-v2`](2020-shen-meal-v2.yaml) | method | Shen and Savvides | 2020 | MEAL V2 | 7 | 7 |  |  |
| [`2020-singh-frn`](2020-singh-frn.yaml) | method | Singh and Krishnan | 2020 | FRN | 3 | 3 |  |  |
| [`2020-singh-pbitt`](2020-singh-pbitt.yaml) | method | Singh et al. | 2020 | PBITT | 9 | 3 | 3 | 3 |
| [`2020-stamoulis-single-path-nas`](2020-stamoulis-single-path-nas.yaml) | method | Stamoulis et al. | 2020 | Single-Path NAS | 1 | 1 |  |  |
| [`2020-su-dgc`](2020-su-dgc.yaml) | method | Su et al. | 2020 | DGC | 5 | 5 |  |  |
| [`2020-sypetkowski-inside-augmentation`](2020-sypetkowski-inside-augmentation.yaml) | method | Sypetkowski et al. | 2020 | Inside-augmentation | 0 |  |  |  |
| [`2020-tan-expatt`](2020-tan-expatt.yaml) | method | Tan et al. | 2020 | ExpAtt | 6 | 4 | 1 | 1 |
| [`2020-touvron-deit`](2020-touvron-deit.yaml) | method | Touvron et al. | 2020 | DeiT | 21 | 12 | 5 | 4 |
| [`2020-touvron-fixefficientnet`](2020-touvron-fixefficientnet.yaml) | method | Touvron et al. | 2020 | FixEfficientNet | 10 | 10 |  |  |
| [`2020-wan-nbdt`](2020-wan-nbdt.yaml) | method | Wan et al. | 2020 | NBDT | 6 | 2 | 2 | 2 |
| [`2020-wang-alphax`](2020-wang-alphax.yaml) | method | Wang et al. | 2020 | AlphaX | 4 | 1 | 3 |  |
| [`2020-wang-dc-nas`](2020-wang-dc-nas.yaml) | method | Wang et al. | 2020 | DC-NAS | 5 | 5 |  |  |
| [`2020-wang-gfnet`](2020-wang-gfnet.yaml) | method | Wang et al. | 2020 | GFNet | 0 |  |  |  |
| [`2020-wang-moarr`](2020-wang-moarr.yaml) | method | Wang et al. | 2020 | MoARR | 7 | 1 | 5 | 1 |
| [`2020-wang-srsgd`](2020-wang-srsgd.yaml) | method | Wang et al. | 2020 | SRSGD | 22 | 4 | 8 | 10 |
| [`2020-wei-autoaugment-knowledge-distillation`](2020-wei-autoaugment-knowledge-distillation.yaml) | method | Wei et al. | 2020 | AutoAugment with knowledge distillation | 13 | 5 | 5 | 3 |
| [`2020-weinstein-mmr`](2020-weinstein-mmr.yaml) | method | Weinstein et al. | 2020 | MMR | 5 | 1 | 2 | 2 |
| [`2020-wong-attendnets`](2020-wong-attendnets.yaml) | method | Wong et al. | 2020 | AttendNets | 0 |  |  |  |
| [`2020-wu-pcl`](2020-wu-pcl.yaml) | method | Wu and Gong | 2020 | PCL | 13 | 1 | 6 | 6 |
| [`2020-wu-visual-transformer`](2020-wu-visual-transformer.yaml) | method | Wu et al. | 2020 | Visual Transformer | 6 | 6 |  |  |
| [`2020-xia-lc-net`](2020-xia-lc-net.yaml) | method | Xia et al. | 2020 | LC-Net | 4 | 1 | 3 |  |
| [`2020-xu-learning-in-the-frequency-domain`](2020-xu-learning-in-the-frequency-domain.yaml) | method | Xu et al. | 2020 | Learning in the Frequency Domain | 12 | 12 |  |  |
| [`2020-xu-pkkd`](2020-xu-pkkd.yaml) | method | Xu et al. | 2020 | PKKD | 8 | 2 | 3 | 3 |
| [`2020-xu-sskd`](2020-xu-sskd.yaml) | method | Xu et al. | 2020 | SSKD | 12 | 1 |  | 11 |
| [`2020-xu-unixkd`](2020-xu-unixkd.yaml) | method | Xu et al. | 2020 | UNIXKD | 14 | 2 |  | 12 |
| [`2020-yang-gradaug`](2020-yang-gradaug.yaml) | method | Yang et al. | 2020 | GradAug | 9 | 3 | 1 | 5 |
| [`2020-yang-ista-nas`](2020-yang-ista-nas.yaml) | method | Yang et al. | 2020 | ISTA-NAS | 4 | 2 | 2 |  |
| [`2020-yang-mutualnet`](2020-yang-mutualnet.yaml) | method | Yang et al. | 2020 | MutualNet | 5 | 3 | 1 | 1 |
| [`2020-you-greedynas`](2020-you-greedynas.yaml) | method | You et al. | 2020 | GreedyNAS | 5 | 5 |  |  |
| [`2020-yu-bignas`](2020-yu-bignas.yaml) | method | Yu et al. | 2020 | BigNAS | 4 | 4 |  |  |
| [`2020-yuan-enas4d`](2020-yuan-enas4d.yaml) | method | Yuan et al. | 2020 | ENAS4D | 10 | 10 |  |  |
| [`2020-yuan-hs-resnet`](2020-yuan-hs-resnet.yaml) | method | Yuan et al. | 2020 | HS-ResNet | 2 | 2 |  |  |
| [`2020-zarka-scattering-concentration`](2020-zarka-scattering-concentration.yaml) | method | Zarka et al. | 2020 | Scattering concentration network | 4 | 2 | 2 |  |
| [`2020-zhang-autobss`](2020-zhang-autobss.yaml) | method | Zhang et al. | 2020 | AutoBSS | 8 | 8 |  |  |
| [`2020-zhang-dynet`](2020-zhang-dynet.yaml) | method | Zhang et al. | 2020 | DyNet | 6 | 6 |  |  |
| [`2020-zhang-exemplar-normalization`](2020-zhang-exemplar-normalization.yaml) | method | Zhang et al. | 2020 | Exemplar Normalization | 8 | 2 | 3 | 3 |
| [`2020-zhang-resnest`](2020-zhang-resnest.yaml) | method | Zhang et al. | 2020 | ResNeSt | 3 | 3 |  |  |
| [`2020-zhao-event-based`](2020-zhao-event-based.yaml) | method | Zhao et al. | 2020 | D-EB E/PD | 6 |  | 3 | 3 |
| [`2020-zhou-batch-group-normalization`](2020-zhou-batch-group-normalization.yaml) | method | Zhou et al. | 2020 | Batch Group Normalization | 9 | 7 | 2 |  |
| [`2020-zhou-channel-distillation`](2020-zhou-channel-distillation.yaml) | method | Zhou et al. | 2020 | Channel Distillation | 2 | 1 |  | 1 |
| [`2020-zhou-pgnas`](2020-zhou-pgnas.yaml) | method | Zhou et al. | 2020 | PGNAS | 5 | 2 | 2 | 1 |
| [`2020-zhu-micro-dense-nets`](2020-zhu-micro-dense-nets.yaml) | method | Zhu et al. | 2020 | Micro-Dense Nets | 9 | 1 | 4 | 4 |
| [`2020-zhuang-adabelief`](2020-zhuang-adabelief.yaml) | method | Zhuang et al. | 2020 | AdaBelief | 1 | 1 |  |  |
| [`2021-alom-ircnn`](2021-alom-ircnn.yaml) | method | Alom et al. | 2021 | IRCNN | 8 |  | 4 | 4 |
| [`2021-arar-inaugment`](2021-arar-inaugment.yaml) | method | Arar et al. | 2021 | InAugment | 8 | 2 | 3 | 3 |
| [`2021-atienza-agmax`](2021-atienza-agmax.yaml) | method | Atienza | 2021 | AgMax | 10 | 6 | 2 | 2 |
| [`2021-bai-jacobian-regularization`](2021-bai-jacobian-regularization.yaml) | method | Bai et al. | 2021 | Jacobian regularization | 3 | 2 | 1 |  |
| [`2021-ban-interleaving-learning`](2021-ban-interleaving-learning.yaml) | method | Ban and Xie | 2021 | Interleaving learning | 8 | 2 | 3 | 3 |
| [`2021-bao-beit`](2021-bao-beit.yaml) | method | Bao et al. | 2021 | BEiT | 9 | 9 |  |  |
| [`2021-baozhou-aw-convolution`](2021-baozhou-aw-convolution.yaml) | method | Baozhou et al. | 2021 | AW-convolution | 17 | 10 |  | 7 |
| [`2021-bello-resnet-rs`](2021-bello-resnet-rs.yaml) | method | Bello et al. | 2021 | ResNet-RS | 11 | 11 |  |  |
| [`2021-bhojanapalli-reproducibility-neural`](2021-bhojanapalli-reproducibility-neural.yaml) | method | Bhojanapalli et al. | 2021 | Co-distillSKL | 12 | 4 | 4 | 4 |
| [`2021-brock-nfnet`](2021-brock-nfnet.yaml) | method | Brock et al. | 2021 | NFNet | 8 | 8 |  |  |
| [`2021-cai-netaug`](2021-cai-netaug.yaml) | method | Cai et al. | 2021 | NetAug | 8 | 8 |  |  |
| [`2021-chen-addernet`](2021-chen-addernet.yaml) | method | Chen et al. | 2021 | AdderNet | 8 | 2 | 3 | 3 |
| [`2021-chen-autoformer`](2021-chen-autoformer.yaml) | method | Chen et al. | 2021 | AutoFormer | 6 | 4 | 1 | 1 |
| [`2021-chen-cyclemlp`](2021-chen-cyclemlp.yaml) | method | Chen et al. | 2021 | CycleMLP | 10 | 10 |  |  |
| [`2021-chen-dpt`](2021-chen-dpt.yaml) | method | Chen et al. | 2021 | DPT | 3 | 3 |  |  |
| [`2021-chen-drconv`](2021-chen-drconv.yaml) | method | Chen et al. | 2021 | DRConv | 8 | 8 |  |  |
| [`2021-chen-glit`](2021-chen-glit.yaml) | method | Chen et al. | 2021 | GLiT | 3 | 3 |  |  |
| [`2021-chen-neas`](2021-chen-neas.yaml) | method | Chen et al. | 2021 | NEAS | 3 | 3 |  |  |
| [`2021-chen-psvit`](2021-chen-psvit.yaml) | method | Chen et al. | 2021 | PSViT | 6 | 6 |  |  |
| [`2021-chen-when-vision`](2021-chen-when-vision.yaml) | comparative | Chen et al. | 2021 |  | 12 | 12 |  |  |
| [`2021-chen-x-volution`](2021-chen-x-volution.yaml) | method | Chen et al. | 2021 | X-volution | 2 | 2 |  |  |
| [`2021-cheng-ba2m`](2021-cheng-ba2m.yaml) | method | Cheng et al. | 2021 | BA^2M | 12 | 6 |  | 6 |
| [`2021-chin-joslim`](2021-chin-joslim.yaml) | method | Chin et al. | 2021 | Joslim | 8 | 8 |  |  |
| [`2021-chin-width-transfer`](2021-chin-width-transfer.yaml) | method | Chin et al. | 2021 | Width transfer | 3 | 3 |  |  |
| [`2021-cho-convolutional-unit-optimization`](2021-cho-convolutional-unit-optimization.yaml) | method | Cho et al. | 2021 | Convolutional Unit Optimization | 18 | 2 | 8 | 8 |
| [`2021-chu-scarlet-nas`](2021-chu-scarlet-nas.yaml) | method | Chu et al. | 2021 | SCARLET-NAS | 8 | 5 | 3 |  |
| [`2021-chu-twins`](2021-chu-twins.yaml) | method | Chu et al. | 2021 | Twins | 6 | 6 |  |  |
| [`2021-ci-nsenet`](2021-ci-nsenet.yaml) | method | Ci et al. | 2021 | NSENet | 4 | 4 |  |  |
| [`2021-cui-network-distillation-unlabeled-data`](2021-cui-network-distillation-unlabeled-data.yaml) | method | Cui et al. | 2021 | Network distillation with unlabeled data | 9 | 9 |  |  |
| [`2021-cui-paco`](2021-cui-paco.yaml) | method | Cui et al. | 2021 | PaCo | 5 | 4 |  | 1 |
| [`2021-d-ascoli-transformed-cnns`](2021-d-ascoli-transformed-cnns.yaml) | method | d'Ascoli et al. | 2021 | Transformed CNNs | 6 | 6 |  |  |
| [`2021-dai-coatnet`](2021-dai-coatnet.yaml) | method | Dai et al. | 2021 | CoAtNet | 12 | 12 |  |  |
| [`2021-dan-dynamics-local`](2021-dan-dynamics-local.yaml) | method | Dan et al. | 2021 | Srel | 0 |  |  |  |
| [`2021-ding-diverse-branch-block`](2021-ding-diverse-branch-block.yaml) | method | Ding et al. | 2021 | Diverse Branch Block | 6 | 4 | 1 | 1 |
| [`2021-ding-repvgg`](2021-ding-repvgg.yaml) | method | Ding et al. | 2021 | RepVGG | 12 | 12 |  |  |
| [`2021-dong-peco`](2021-dong-peco.yaml) | method | Dong et al. | 2021 | PeCo | 5 | 5 |  |  |
| [`2021-el-nouby-xcit`](2021-el-nouby-xcit.yaml) | method | El-Nouby et al. | 2021 | XCiT | 12 | 12 |  |  |
| [`2021-fan-contextual-dropout`](2021-fan-contextual-dropout.yaml) | method | Fan et al. | 2021 | Contextual dropout | 6 | 2 | 2 | 2 |
| [`2021-fan-mvit`](2021-fan-mvit.yaml) | method | Fan et al. | 2021 | MViT | 5 | 5 |  |  |
| [`2021-fan-spatial-shuffle`](2021-fan-spatial-shuffle.yaml) | method | Fan et al. | 2021 | Spatial shuffle and GAP+FC | 7 | 6 |  | 1 |
| [`2021-fang-eat-nas`](2021-fang-eat-nas.yaml) | method | Fang et al. | 2021 | EAT-NAS | 3 | 3 |  |  |
| [`2021-fang-intra-model-collaborative-learning`](2021-fang-intra-model-collaborative-learning.yaml) | method | Fang and Lin | 2021 | Intra-model collaborative learning | 8 |  | 4 | 4 |
| [`2021-feng-rethinking-supervised`](2021-feng-rethinking-supervised.yaml) | method | Feng et al. | 2021 | LOOK | 0 |  |  |  |
| [`2021-gala-lfm-cw`](2021-gala-lfm-cw.yaml) | method | Gala and Xie | 2021 | LFM-CW | 13 | 5 | 4 | 4 |
| [`2021-gao-res2net`](2021-gao-res2net.yaml) | method | Gao et al. | 2021 | Res2Net | 16 | 10 |  | 6 |
| [`2021-ge-bake`](2021-ge-bake.yaml) | method | Ge et al. | 2021 | BAKE | 11 | 9 |  | 2 |
| [`2021-georgiou-norm-loss`](2021-georgiou-norm-loss.yaml) | method | Georgiou et al. | 2021 | Norm Loss | 5 | 1 | 2 | 2 |
| [`2021-gong-sabn`](2021-gong-sabn.yaml) | method | Gong et al. | 2021 | Sandwich Batch Normalization (SaBN) | 1 |  |  | 1 |
| [`2021-goyal-parnet`](2021-goyal-parnet.yaml) | method | Goyal et al. | 2021 | ParNet | 11 | 5 | 3 | 3 |
| [`2021-graham-levit`](2021-graham-levit.yaml) | method | Graham et al. | 2021 | LeViT | 5 | 5 |  |  |
| [`2021-guo-dna`](2021-guo-dna.yaml) | method | Guo et al. | 2021 | DNA | 7 | 7 |  |  |
| [`2021-hamdi-signature-graph`](2021-hamdi-signature-graph.yaml) | method | Hamdi et al. | 2021 | Signature-Graph Networks | 2 |  | 1 | 1 |
| [`2021-han-dwnet`](2021-han-dwnet.yaml) | method | Han et al. | 2021 | DWNet | 9 | 9 |  |  |
| [`2021-han-knowledge-consistent-distillation`](2021-han-knowledge-consistent-distillation.yaml) | method | Han et al. | 2021 | Knowledge consistent distillation | 20 | 10 |  | 10 |
| [`2021-han-tnt`](2021-han-tnt.yaml) | method | Han et al. | 2021 | TNT | 9 | 5 | 2 | 2 |
| [`2021-hassani-cct`](2021-hassani-cct.yaml) | method | Hassani et al. | 2021 | Compact Convolutional Transformers | 12 | 2 | 5 | 5 |
| [`2021-he-mae`](2021-he-mae.yaml) | method | He et al. | 2021 | MAE | 4 | 4 |  |  |
| [`2021-heo-pit`](2021-heo-pit.yaml) | method | Heo et al. | 2021 | PiT | 8 | 8 |  |  |
| [`2021-huang-cmab-nas`](2021-huang-cmab-nas.yaml) | method | Huang et al. | 2021 | CMAB-NAS | 4 | 1 | 3 |  |
| [`2021-huang-group-whitening`](2021-huang-group-whitening.yaml) | method | Huang et al. | 2021 | Group Whitening | 6 | 6 |  |  |
| [`2021-huang-ponas`](2021-huang-ponas.yaml) | method | Huang and Chu | 2021 | PONAS | 3 | 3 |  |  |
| [`2021-inkawhich-untapped-potential`](2021-inkawhich-untapped-potential.yaml) | method | Inkawhich et al. | 2021 | inference-time-dynamic (ITD) models | 0 |  |  |  |
| [`2021-inturrisi-pilu`](2021-inturrisi-pilu.yaml) | method | Inturrisi et al. | 2021 | PiLU | 2 |  | 1 | 1 |
| [`2021-jha-lightlayers`](2021-jha-lightlayers.yaml) | method | Jha et al. | 2021 | LightLayers | 10 |  | 5 | 5 |
| [`2021-jiang-token-labeling`](2021-jiang-token-labeling.yaml) | method | Jiang et al. | 2021 | Token labeling | 9 | 9 |  |  |
| [`2021-jung-mdt-kd`](2021-jung-mdt-kd.yaml) | method | Jung et al. | 2021 | mDT-KD | 4 |  | 2 | 2 |
| [`2021-kalgaonkar-condensenext`](2021-kalgaonkar-condensenext.yaml) | method | Kalgaonkar and El-Sharkawy | 2021 | CondenseNeXt | 3 | 1 | 1 | 1 |
| [`2021-kalgaonkar-effcnet-efficient`](2021-kalgaonkar-effcnet-efficient.yaml) | method | Kalgaonkar and El-Sharkawy | 2021 | EffCNet | 2 |  | 1 | 1 |
| [`2021-lan-couplformer`](2021-lan-couplformer.yaml) | method | Lan et al. | 2021 | Couplformer | 13 | 6 | 3 | 4 |
| [`2021-lee-spt-lsa`](2021-lee-spt-lsa.yaml) | method | Lee et al. | 2021 | SPT and LSA | 17 | 3 | 7 | 7 |
| [`2021-li-bossnas`](2021-li-bossnas.yaml) | method | Li et al. | 2021 | BossNAS | 7 | 7 |  |  |
| [`2021-li-ds-net-plus-plus`](2021-li-ds-net-plus-plus.yaml) | method | Li et al. | 2021 | DS-Net++ | 12 | 12 |  |  |
| [`2021-li-involution`](2021-li-involution.yaml) | method | Li et al. | 2021 | Involution | 5 | 5 |  |  |
| [`2021-li-micronet`](2021-li-micronet.yaml) | method | Li et al. | 2021 | MicroNet | 7 | 7 |  |  |
| [`2021-li-reskd`](2021-li-reskd.yaml) | method | Li et al. | 2021 | ResKD | 3 | 1 | 1 | 1 |
| [`2021-li-teskd`](2021-li-teskd.yaml) | method | Li et al. | 2021 | TESKD | 8 | 1 |  | 7 |
| [`2021-lian-as-mlp`](2021-lian-as-mlp.yaml) | method | Lian et al. | 2021 | AS-MLP | 4 | 4 |  |  |
| [`2021-liu-gmlp`](2021-liu-gmlp.yaml) | method | Liu et al. | 2021 | gMLP | 3 | 3 |  |  |
| [`2021-liu-greedy-network-enlarging`](2021-liu-greedy-network-enlarging.yaml) | method | Liu et al. | 2021 | Greedy Network Enlarging | 12 | 12 |  |  |
| [`2021-liu-ickd-c`](2021-liu-ickd-c.yaml) | method | Liu et al. | 2021 | ICKD-C | 8 | 1 |  | 7 |
| [`2021-liu-sokd`](2021-liu-sokd.yaml) | method | Liu et al. | 2021 | Semi-Online Knowledge Distillation (SOKD) | 16 | 4 |  | 12 |
| [`2021-liu-swin-transformer`](2021-liu-swin-transformer.yaml) | method | Liu et al. | 2021 | Swin Transformer | 7 | 7 |  |  |
| [`2021-liu-uninet`](2021-liu-uninet.yaml) | method | Liu et al. | 2021 | UniNet | 6 | 6 |  |  |
| [`2021-lou-sparse-mlp`](2021-lou-sparse-mlp.yaml) | method | Lou et al. | 2021 | Sparse-MLP | 9 | 3 | 3 | 3 |
| [`2021-lu-soft`](2021-lu-soft.yaml) | method | Lu et al. | 2021 | SOFT | 5 | 5 |  |  |
| [`2021-ma-meta-acon`](2021-ma-meta-acon.yaml) | method | Ma et al. | 2021 | meta-ACON | 10 | 10 |  |  |
| [`2021-mao-ds-net`](2021-mao-ds-net.yaml) | method | Mao et al. | 2021 | DS-Net | 6 | 6 |  |  |
| [`2021-marin-token-pooling`](2021-marin-token-pooling.yaml) | method | Marin et al. | 2021 | Token Pooling | 12 | 12 |  |  |
| [`2021-masters-making-efficientnet`](2021-masters-making-efficientnet.yaml) | method | Masters et al. | 2021 | EfficientNet with group convolutions, LN+PN and half-resolution training | 12 | 12 |  |  |
| [`2021-mehta-mobilevit`](2021-mehta-mobilevit.yaml) | method | Mehta and Rastegari | 2021 | MobileViT | 2 | 2 |  |  |
| [`2021-melas-kyriazi-ff-only`](2021-melas-kyriazi-ff-only.yaml) | method | Melas-Kyriazi | 2021 | FF Only | 3 | 3 |  |  |
| [`2021-mills-insight-driven-search`](2021-mills-insight-driven-search.yaml) | method | Mills et al. | 2021 | Insight-driven search | 3 | 3 |  |  |
| [`2021-moons-donna`](2021-moons-donna.yaml) | method | Moons et al. | 2021 | DONNA | 1 | 1 |  |  |
| [`2021-muller-trivialaugment`](2021-muller-trivialaugment.yaml) | method | Müller and Hutter | 2021 | TrivialAugment | 8 | 1 | 4 | 3 |
| [`2021-na-proxy-data-selection`](2021-na-proxy-data-selection.yaml) | method | Na et al. | 2021 | Proxy data selection | 8 | 2 | 6 |  |
| [`2021-neill-semantically-conditioned`](2021-neill-semantically-conditioned.yaml) | method | Neill and Bollegala | 2021 | Semantically-Conditioned Negative Sampling with Latent Mixup | 6 |  | 6 |  |
| [`2021-ozerov-ipkd-ta-m`](2021-ozerov-ipkd-ta-m.yaml) | method | Ozerov and Duong | 2021 | IPKD-TA-M | 22 |  | 11 | 11 |
| [`2021-pan-afinet`](2021-pan-afinet.yaml) | method | Pan et al. | 2021 | AFINet | 10 | 5 |  | 5 |
| [`2021-pan-hvt`](2021-pan-hvt.yaml) | method | Pan et al. | 2021 | HVT | 3 | 3 |  |  |
| [`2021-papadopoulos-tnet`](2021-papadopoulos-tnet.yaml) | method | Papadopoulos et al. | 2021 | TNet | 1 | 1 |  |  |
| [`2021-pham-meta-pseudo-labels`](2021-pham-meta-pseudo-labels.yaml) | method | Pham et al. | 2021 | Meta Pseudo Labels | 3 | 3 |  |  |
| [`2021-pouransari-xcl`](2021-pouransari-xcl.yaml) | method | Pouransari et al. | 2021 | Extracurricular learning (XCL) | 6 | 3 |  | 3 |
| [`2021-qiu-slimconv`](2021-qiu-slimconv.yaml) | method | Qiu et al. | 2021 | SlimConv | 16 | 8 |  | 8 |
| [`2021-ramapuram-stochastic-contrastive`](2021-ramapuram-stochastic-contrastive.yaml) | method | Ramapuram et al. | 2021 | StochCon | 4 | 2 | 2 |  |
| [`2021-rame-mixmo`](2021-rame-mixmo.yaml) | method | Rame et al. | 2021 | MixMo | 10 | 2 | 4 | 4 |
| [`2021-rao-dynamicvit`](2021-rao-dynamicvit.yaml) | method | Rao et al. | 2021 | DynamicViT | 10 | 10 |  |  |
| [`2021-rao-gfnet`](2021-rao-gfnet.yaml) | method | Rao et al. | 2021 | GFNet | 14 | 10 | 2 | 2 |
| [`2021-ren-kln`](2021-ren-kln.yaml) | method | Ren et al. | 2021 | KLN | 2 |  | 1 | 1 |
| [`2021-rezagholizadeh-pro-kd`](2021-rezagholizadeh-pro-kd.yaml) | method | Rezagholizadeh et al. | 2021 | Pro-KD | 2 |  | 1 | 1 |
| [`2021-ridnik-tresnet`](2021-ridnik-tresnet.yaml) | method | Ridnik et al. | 2021 | TResNet | 8 | 6 | 1 | 1 |
| [`2021-riquelme-v-moe`](2021-riquelme-v-moe.yaml) | method | Riquelme et al. | 2021 | V-MoE | 4 | 4 |  |  |
| [`2021-savarese-avagrad`](2021-savarese-avagrad.yaml) | method | Savarese et al. | 2021 | AvaGrad | 6 | 2 | 2 | 2 |
| [`2021-shao-dtn`](2021-shao-dtn.yaml) | method | Shao et al. | 2021 | DTN | 11 | 11 |  |  |
| [`2021-shen-fkd`](2021-shen-fkd.yaml) | method | Shen and Xing | 2021 | FKD | 4 | 4 |  |  |
| [`2021-shen-sret`](2021-shen-sret.yaml) | method | Shen et al. | 2021 | SReT | 9 | 9 |  |  |
| [`2021-sheynin-locally-shifted-attention`](2021-sheynin-locally-shifted-attention.yaml) | method | Sheynin et al. | 2021 | Locally Shifted Attention With Early Global Integration | 8 | 2 | 3 | 3 |
| [`2021-sinha-evnas`](2021-sinha-evnas.yaml) | method | Sinha and Chen | 2021 | EvNAS | 9 | 3 | 3 | 3 |
| [`2021-soori-tengrad`](2021-soori-tengrad.yaml) | method | Soori et al. | 2021 | TENGraD | 6 |  | 3 | 3 |
| [`2021-srinivas-botnet`](2021-srinivas-botnet.yaml) | method | Srinivas et al. | 2021 | BoTNet | 5 | 5 |  |  |
| [`2021-steiner-augreg`](2021-steiner-augreg.yaml) | comparative | Steiner et al. | 2021 |  | 9 | 9 |  |  |
| [`2021-su-bcnet`](2021-su-bcnet.yaml) | method | Su et al. | 2021 | BCNet | 17 | 9 | 8 |  |
| [`2021-su-mct-nas`](2021-su-mct-nas.yaml) | method | Su et al. | 2021 | MCT-NAS | 3 | 3 |  |  |
| [`2021-su-vitas`](2021-su-vitas.yaml) | method | Su et al. | 2021 | ViTAS | 9 | 9 |  |  |
| [`2021-tan-efficientnetv2`](2021-tan-efficientnetv2.yaml) | method | Tan and Le | 2021 | EfficientNetV2 | 13 | 7 | 3 | 3 |
| [`2021-tang-smlpnet`](2021-tang-smlpnet.yaml) | method | Tang et al. | 2021 | sMLPNet | 4 | 4 |  |  |
| [`2021-tanveer-fine-tuned-darts`](2021-tanveer-fine-tuned-darts.yaml) | method | Tanveer et al. | 2021 | Fine-tuned DARTS | 2 |  | 1 | 1 |
| [`2021-tendle-generalizability`](2021-tendle-generalizability.yaml) | comparative | Tendle and Hasan | 2021 |  | 20 |  | 10 | 10 |
| [`2021-tolstikhin-mlp-mixer`](2021-tolstikhin-mlp-mixer.yaml) | method | Tolstikhin et al. | 2021 | MLP-Mixer | 12 | 12 |  |  |
| [`2021-touvron-cait`](2021-touvron-cait.yaml) | method | Touvron et al. | 2021 | CaiT | 16 | 8 | 4 | 4 |
| [`2021-tsaregorodtsev-particleaugment`](2021-tsaregorodtsev-particleaugment.yaml) | method | Tsaregorodtsev and Belagiannis | 2021 | ParticleAugment | 6 | 1 | 3 | 2 |
| [`2021-vasconcelos-anti-aliased-resnet`](2021-vasconcelos-anti-aliased-resnet.yaml) | method | Vasconcelos et al. | 2021 | Anti-aliased ResNet | 2 | 2 |  |  |
| [`2021-vaswani-halonet`](2021-vaswani-halonet.yaml) | method | Vaswani et al. | 2021 | HaloNet | 7 | 7 |  |  |
| [`2021-wang-alphanet`](2021-wang-alphanet.yaml) | method | Wang et al. | 2021 | AlphaNet | 9 | 9 |  |  |
| [`2021-wang-attentivenas`](2021-wang-attentivenas.yaml) | method | Wang et al. | 2021 | AttentiveNAS | 7 | 7 |  |  |
| [`2021-wang-daas`](2021-wang-daas.yaml) | method | Wang et al. | 2021 | DAAS | 5 | 1 | 2 | 2 |
| [`2021-wang-neighborhood-aware`](2021-wang-neighborhood-aware.yaml) | method | Wang et al. | 2021 | Neighborhood-aware NAS | 9 | 1 | 4 | 4 |
| [`2021-wang-pvt-v2`](2021-wang-pvt-v2.yaml) | method | Wang et al. | 2021 | PVT v2 | 7 | 7 |  |  |
| [`2021-wang-pvt`](2021-wang-pvt.yaml) | method | Wang et al. | 2021 | PVT | 4 | 4 |  |  |
| [`2021-wang-zarts`](2021-wang-zarts.yaml) | method | Wang et al. | 2021 | ZARTS | 14 | 2 | 6 | 6 |
| [`2021-wightman-resnet-strikes-back`](2021-wightman-resnet-strikes-back.yaml) | method | Wightman et al. | 2021 | ResNet strikes back | 3 | 3 |  |  |
| [`2021-wongpanich-large-batch-efficientnet`](2021-wongpanich-large-batch-efficientnet.yaml) | method | Wongpanich et al. | 2021 | Large-batch training of EfficientNets | 2 | 2 |  |  |
| [`2021-wu-cvt`](2021-wu-cvt.yaml) | method | Wu et al. | 2021 | CvT | 14 | 8 | 3 | 3 |
| [`2021-wu-fbnetv5`](2021-wu-fbnetv5.yaml) | method | Wu et al. | 2021 | FBNetV5 | 5 | 5 |  |  |
| [`2021-wu-irpe`](2021-wu-irpe.yaml) | method | Wu et al. | 2021 | iRPE | 6 | 6 |  |  |
| [`2021-wu-pale-transformer`](2021-wu-pale-transformer.yaml) | method | Wu et al. | 2021 | Pale Transformer | 6 | 6 |  |  |
| [`2021-wu-weaknas`](2021-wu-weaknas.yaml) | method | Wu et al. | 2021 | WeakNAS | 3 | 3 |  |  |
| [`2021-xiao-vitc`](2021-xiao-vitc.yaml) | method | Xiao et al. | 2021 | ViTC | 9 | 9 |  |  |
| [`2021-xie-cut-thumbnail`](2021-xie-cut-thumbnail.yaml) | method | Xie et al. | 2021 | Cut-Thumbnail | 10 | 4 | 2 | 4 |
| [`2021-xie-sot`](2021-xie-sot.yaml) | method | Xie et al. | 2021 | SoT | 12 | 12 |  |  |
| [`2021-xie-trd`](2021-xie-trd.yaml) | method | Xie et al. | 2021 | TRD | 36 | 12 | 12 | 12 |
| [`2021-xu-evo-vit`](2021-xu-evo-vit.yaml) | method | Xu et al. | 2021 | Evo-ViT | 11 | 11 |  |  |
| [`2021-xu-nasoa`](2021-xu-nasoa.yaml) | method | Xu et al. | 2021 | NASOA | 12 | 12 |  |  |
| [`2021-yan-contnet`](2021-yan-contnet.yaml) | method | Yan et al. | 2021 | ConTNet | 7 | 7 |  |  |
| [`2021-yan-fp-nas`](2021-yan-fp-nas.yaml) | method | Yan et al. | 2021 | FP-NAS | 7 | 7 |  |  |
| [`2021-yang-entrannas`](2021-yang-entrannas.yaml) | method | Yang et al. | 2021 | EnTranNAS | 6 | 3 | 3 |  |
| [`2021-yang-focal-transformer`](2021-yang-focal-transformer.yaml) | method | Yang et al. | 2021 | Focal Transformer | 3 | 3 |  |  |
| [`2021-yang-hournas`](2021-yang-hournas.yaml) | method | Yang et al. | 2021 | HourNAS | 6 | 6 |  |  |
| [`2021-yang-hsakd`](2021-yang-hsakd.yaml) | method | Yang et al. | 2021 | HSAKD | 9 | 1 |  | 8 |
| [`2021-yang-netadaptv2`](2021-yang-netadaptv2.yaml) | method | Yang et al. | 2021 | NetAdaptV2 | 2 | 2 |  |  |
| [`2021-yu-s2-mlpv2`](2021-yu-s2-mlpv2.yaml) | method | Yu et al. | 2021 | S2-MLPv2 | 2 | 2 |  |  |
| [`2021-yuan-t2t-vit`](2021-yuan-t2t-vit.yaml) | method | Yuan et al. | 2021 | T2T-ViT | 15 | 11 | 2 | 2 |
| [`2021-yue-ps-vit`](2021-yue-ps-vit.yaml) | method | Yue et al. | 2021 | PS-ViT | 6 | 4 | 1 | 1 |
| [`2021-zhang-coe`](2021-zhang-coe.yaml) | method | Zhang et al. | 2021 | CoE | 5 | 5 |  |  |
| [`2021-zhang-eat`](2021-zhang-eat.yaml) | method | Zhang et al. | 2021 | EAT | 6 | 6 |  |  |
| [`2021-zhang-excon`](2021-zhang-excon.yaml) | method | Zhang et al. | 2021 | ExCon | 0 |  |  |  |
| [`2021-zhang-rlnas`](2021-zhang-rlnas.yaml) | method | Zhang et al. | 2021 | RLNAS | 6 | 6 |  |  |
| [`2021-zhang-sa-net`](2021-zhang-sa-net.yaml) | method | Zhang and Yang | 2021 | SA-Net | 2 | 2 |  |  |
| [`2021-zhao-stkd`](2021-zhao-stkd.yaml) | method | Zhao et al. | 2021 | STKD | 9 |  | 3 | 6 |
| [`2021-zhmoginov-compositional-models`](2021-zhmoginov-compositional-models.yaml) | method | Zhmoginov et al. | 2021 | Compositional models | 2 | 2 |  |  |
| [`2021-zhou-deepvit`](2021-zhou-deepvit.yaml) | method | Zhou et al. | 2021 | DeepViT | 8 | 8 |  |  |
| [`2021-zhou-elsa`](2021-zhou-elsa.yaml) | method | Zhou et al. | 2021 | ELSA | 9 | 9 |  |  |
| [`2021-zhou-fixnorm`](2021-zhou-fixnorm.yaml) | method | Zhou et al. | 2021 | FixNorm | 9 | 9 |  |  |
| [`2021-zhou-ibot`](2021-zhou-ibot.yaml) | method | Zhou et al. | 2021 | iBOT | 6 | 6 |  |  |
| [`2021-zhou-pwlu`](2021-zhou-pwlu.yaml) | method | Zhou et al. | 2021 | PWLU | 5 | 5 |  |  |
| [`2021-zhou-refiner`](2021-zhou-refiner.yaml) | method | Zhou et al. | 2021 | Refiner | 7 | 7 |  |  |
| [`2021-zhu-drnet`](2021-zhu-drnet.yaml) | method | Zhu et al. | 2021 | DRNet | 7 | 7 |  |  |
| [`2021-zhuang-mali`](2021-zhuang-mali.yaml) | method | Zhuang et al. | 2021 | MALI | 1 | 1 |  |  |
| [`2021-zong-sit`](2021-zong-sit.yaml) | method | Zong et al. | 2021 | SiT | 9 | 9 |  |  |
| [`2022-amik-dr-kd`](2022-amik-dr-kd.yaml) | method | Amik et al. | 2022 | DR-KD | 8 |  | 4 | 4 |
| [`2022-arizumi-inductive-biases`](2022-arizumi-inductive-biases.yaml) | comparative | Arizumi | 2022 |  | 5 | 5 |  |  |
| [`2022-avidor-lasgd`](2022-avidor-lasgd.yaml) | method | Avidor and Israel | 2022 | LASGD | 8 | 8 |  |  |
| [`2022-azadbakht-kernel-sharing`](2022-azadbakht-kernel-sharing.yaml) | method | Azadbakht et al. | 2022 | Kernel-sharing | 8 |  | 5 | 3 |
| [`2022-belhasin-transboost`](2022-belhasin-transboost.yaml) | method | Belhasin et al. | 2022 | TransBoost | 13 | 11 | 1 | 1 |
| [`2022-beyer-better-plain-vit`](2022-beyer-better-plain-vit.yaml) | method | Beyer et al. | 2022 | Better plain ViT baselines | 3 | 3 |  |  |
| [`2022-beyer-funmatch`](2022-beyer-funmatch.yaml) | method | Beyer et al. | 2022 | FunMatch | 5 | 5 |  |  |
| [`2022-bingham-pangaea`](2022-bingham-pangaea.yaml) | method | Bingham and Miikkulainen | 2022 | PANGAEA | 7 |  | 1 | 6 |
| [`2022-cai-revcol`](2022-cai-revcol.yaml) | method | Cai et al. | 2022 | RevCol | 12 | 12 |  |  |
| [`2022-cao-idmm`](2022-cao-idmm.yaml) | method | Cao et al. | 2022 | IDMM | 4 | 4 |  |  |
| [`2022-chatterjee-lpp-sgd`](2022-chatterjee-lpp-sgd.yaml) | method | Chatterjee et al. | 2022 | LPP-SGD | 22 | 2 | 12 | 8 |
| [`2022-chebykin-encas`](2022-chebykin-encas.yaml) | method | Chebykin et al. | 2022 | ENCAS | 6 | 2 | 2 | 2 |
| [`2022-chen-as-vit`](2022-chen-as-vit.yaml) | method | Chen et al. | 2022 | As-ViT | 3 | 3 |  |  |
| [`2022-chen-dearkd`](2022-chen-dearkd.yaml) | method | Chen et al. | 2022 | DearKD | 12 | 6 | 3 | 3 |
| [`2022-chen-jigsaw-vit`](2022-chen-jigsaw-vit.yaml) | method | Chen et al. | 2022 | Jigsaw-ViT | 6 | 6 |  |  |
| [`2022-chen-lomar`](2022-chen-lomar.yaml) | method | Chen et al. | 2022 | LoMaR | 5 | 5 |  |  |
| [`2022-chen-mobile-former`](2022-chen-mobile-former.yaml) | method | Chen et al. | 2022 | Mobile-Former | 7 | 7 |  |  |
| [`2022-chen-qb-heat`](2022-chen-qb-heat.yaml) | method | Chen et al. | 2022 | QB-Heat | 6 | 6 |  |  |
| [`2022-chen-sdae`](2022-chen-sdae.yaml) | method | Chen et al. | 2022 | SdAE | 3 | 3 |  |  |
| [`2022-chen-tri-level-diversity`](2022-chen-tri-level-diversity.yaml) | method | Chen et al. | 2022 | Tri-level diversity regularization | 7 | 7 |  |  |
| [`2022-chen-vit-p`](2022-chen-vit-p.yaml) | method | Chen et al. | 2022 | ViT-P | 9 | 3 | 3 | 3 |
| [`2022-choi-tokenmixup`](2022-choi-tokenmixup.yaml) | method | Choi et al. | 2022 | TokenMixup | 9 | 3 | 3 | 3 |
| [`2022-croitoru-discriminability-enforcing`](2022-croitoru-discriminability-enforcing.yaml) | method | Croitoru et al. | 2022 | Discriminability-enforcing loss | 4 |  |  | 4 |
| [`2022-dai-sdnet`](2022-dai-sdnet.yaml) | method | Dai et al. | 2022 | SDNet | 6 | 2 | 2 | 2 |
| [`2022-dao-monarch`](2022-dao-monarch.yaml) | method | Dao et al. | 2022 | Monarch | 4 | 4 |  |  |
| [`2022-dascoli-convit`](2022-dascoli-convit.yaml) | method | d’Ascoli et al. | 2022 | ConViT | 7 | 7 |  |  |
| [`2022-deng-distpro`](2022-deng-distpro.yaml) | method | Deng et al. | 2022 | DistPro | 9 | 3 |  | 6 |
| [`2022-ding-davit`](2022-ding-davit.yaml) | method | Ding et al. | 2022 | DaViT | 7 | 7 |  |  |
| [`2022-ding-replknet`](2022-ding-replknet.yaml) | method | Ding et al. | 2022 | RepLKNet | 6 | 6 |  |  |
| [`2022-dong-bootmae`](2022-dong-bootmae.yaml) | method | Dong et al. | 2022 | BootMAE | 4 | 4 |  |  |
| [`2022-dong-cswin-transformer`](2022-dong-cswin-transformer.yaml) | method | Dong et al. | 2022 | CSWin Transformer | 8 | 8 |  |  |
| [`2023-fang-eva`](2023-fang-eva.yaml) | method | Fang et al. | 2022 | EVA | 2 | 2 |  |  |
| [`2022-faramarzi-patchup`](2022-faramarzi-patchup.yaml) | method | Faramarzi et al. | 2022 | PatchUp | 14 | 2 | 6 | 6 |
| [`2022-fayyaz-ats`](2022-fayyaz-ats.yaml) | method | Fayyaz et al. | 2022 | ATS | 7 | 7 |  |  |
| [`2022-ganesan-fuseconv`](2022-ganesan-fuseconv.yaml) | method | Ganesan and Kumar | 2022 | FuSeConv | 6 | 6 |  |  |
| [`2022-gani-low-resolution-view-prediction`](2022-gani-low-resolution-view-prediction.yaml) | method | Gani et al. | 2022 | Low-resolution View Prediction | 8 |  | 4 | 4 |
| [`2022-gao-convmae`](2022-gao-convmae.yaml) | method | Gao et al. | 2022 | ConvMAE | 1 | 1 |  |  |
| [`2022-guo-cmt`](2022-guo-cmt.yaml) | method | Guo et al. | 2022 | CMT | 5 | 5 |  |  |
| [`2022-guo-fastmim`](2022-guo-fastmim.yaml) | method | Guo et al. | 2022 | FastMIM | 10 | 10 |  |  |
| [`2022-guo-hire-mlp`](2022-guo-hire-mlp.yaml) | method | Guo et al. | 2022 | Hire-MLP | 4 | 4 |  |  |
| [`2022-guo-mim-darts`](2022-guo-mim-darts.yaml) | method | Guo et al. | 2022 | MIM-DARTS | 10 | 2 | 4 | 4 |
| [`2022-guo-nar`](2022-guo-nar.yaml) | method | Guo et al. | 2022 | NAR | 0 |  |  |  |
| [`2022-han-las-resnet`](2022-han-las-resnet.yaml) | method | Han et al. | 2022 | LAS-ResNet | 2 | 2 |  |  |
| [`2022-hong-dropnas`](2022-hong-dropnas.yaml) | method | Hong et al. | 2022 | DropNAS | 8 | 2 | 3 | 3 |
| [`2022-huang-greedynasv2`](2022-huang-greedynasv2.yaml) | method | Huang et al. | 2022 | GreedyNASv2 | 5 | 5 |  |  |
| [`2022-huang-greenmim`](2022-huang-greenmim.yaml) | method | Huang et al. | 2022 | GreenMIM | 3 | 3 |  |  |
| [`2022-huang-lightvit`](2022-huang-lightvit.yaml) | method | Huang et al. | 2022 | LightViT | 3 | 3 |  |  |
| [`2022-huang-stvit`](2022-huang-stvit.yaml) | method | Huang et al. | 2022 | STViT | 6 | 6 |  |  |
| [`2022-ju-shortnet`](2022-ju-shortnet.yaml) | method | Ju et al. | 2022 | ShortNet | 4 |  | 4 |  |
| [`2022-kataoka-fdsl`](2022-kataoka-fdsl.yaml) | method | Kataoka et al. | 2022 | Formula-driven supervised learning (FDSL) | 10 | 10 |  |  |
| [`2022-kim-genscl`](2022-kim-genscl.yaml) | method | Kim et al. | 2022 | GenSCL | 3 | 1 | 1 | 1 |
| [`2022-ko-ggem`](2022-ko-ggem.yaml) | method | Ko et al. | 2022 | GGeM | 9 | 9 |  |  |
| [`2022-kwan-ssbnet`](2022-kwan-ssbnet.yaml) | method | Kwan and Song | 2022 | SSBNet | 10 | 10 |  |  |
| [`2022-lee-mpvit`](2022-lee-mpvit.yaml) | method | Lee et al. | 2022 | MPViT | 4 | 4 |  |  |
| [`2022-lee-rc-mae`](2022-lee-rc-mae.yaml) | method | Lee et al. | 2022 | RC-MAE | 3 | 3 |  |  |
| [`2022-lee-ssm`](2022-lee-ssm.yaml) | method | Lee et al. | 2022 | SSM | 5 | 5 |  |  |
| [`2022-lee-ttma-du`](2022-lee-ttma-du.yaml) | method | Lee et al. | 2022 | TTMA-DU | 0 |  |  |  |
| [`2022-li-efficientformer`](2022-li-efficientformer.yaml) | method | Li et al. | 2022 | EfficientFormer | 4 | 4 |  |  |
| [`2022-li-mc-beit`](2022-li-mc-beit.yaml) | method | Li et al. | 2022 | mc-BEiT | 5 | 5 |  |  |
| [`2022-li-mvitv2`](2022-li-mvitv2.yaml) | method | Li et al. | 2022 | MViTv2 | 11 | 11 |  |  |
| [`2022-li-odconv`](2022-li-odconv.yaml) | method | Li et al. | 2022 | ODConv | 12 | 12 |  |  |
| [`2022-li-sepvit`](2022-li-sepvit.yaml) | method | Li et al. | 2022 | SepViT | 4 | 4 |  |  |
| [`2022-li-simvit`](2022-li-simvit.yaml) | method | Li et al. | 2022 | SimViT | 5 | 5 |  |  |
| [`2022-li-sswp-nas`](2022-li-sswp-nas.yaml) | method | Li et al. | 2022 | SSWP-NAS | 6 | 2 | 2 | 2 |
| [`2022-li-uniformer`](2022-li-uniformer.yaml) | method | Li et al. | 2022 | UniFormer | 11 | 11 |  |  |
| [`2022-liang-evit`](2022-liang-evit.yaml) | method | Liang et al. | 2022 | EViT | 12 | 12 |  |  |
| [`2022-liang-nal`](2022-liang-nal.yaml) | method | Liang and Sun | 2022 | NAL | 2 | 1 | 1 |  |
| [`2022-lin-tat`](2022-lin-tat.yaml) | method | Lin et al. | 2022 | TaT | 9 | 2 |  | 7 |
| [`2022-lin-wpnas`](2022-lin-wpnas.yaml) | method | Lin et al. | 2022 | WPNAS | 16 | 8 | 8 |  |
| [`2022-liu-convnext`](2022-liu-convnext.yaml) | method | Liu et al. | 2022 | ConvNeXt | 12 | 12 |  |  |
| [`2022-liu-focusformer`](2022-liu-focusformer.yaml) | method | Liu et al. | 2022 | FocusFormer | 3 | 3 |  |  |
| [`2022-liu-meta-knowledge-distillation`](2022-liu-meta-knowledge-distillation.yaml) | method | Liu et al. | 2022 | Meta Knowledge Distillation (MKD) | 14 | 6 |  | 8 |
| [`2022-liu-nommer`](2022-liu-nommer.yaml) | method | Liu et al. | 2022 | NomMer | 8 | 8 |  |  |
| [`2022-liu-slak`](2022-liu-slak.yaml) | method | Liu et al. | 2022 | SLaK | 4 | 4 |  |  |
| [`2022-liu-swin-transformer-v2`](2022-liu-swin-transformer-v2.yaml) | method | Liu et al. | 2022 | Swin Transformer V2 | 3 | 3 |  |  |
| [`2022-liu-tokenmix`](2022-liu-tokenmix.yaml) | method | Liu et al. | 2022 | TokenMix | 6 | 6 |  |  |
| [`2022-ma-fcvit`](2022-ma-fcvit.yaml) | method | Ma et al. | 2022 | FCViT | 6 | 6 |  |  |
| [`2022-ma-sage`](2022-ma-sage.yaml) | method | Ma et al. | 2022 | SAGE | 4 |  | 1 | 3 |
| [`2022-maaz-edgenext`](2022-maaz-edgenext.yaml) | method | Maaz et al. | 2022 | EdgeNeXt | 7 | 7 |  |  |
| [`2022-mai-metamixup`](2022-mai-metamixup.yaml) | method | Mai et al. | 2022 | MetaMixUp | 9 | 3 | 3 | 3 |
| [`2022-mcdanel-pss`](2022-mcdanel-pss.yaml) | method | McDanel and Huynh | 2022 | PSS | 6 | 6 |  |  |
| [`2022-mehta-mobilevitv2`](2022-mehta-mobilevitv2.yaml) | method | Mehta and Rastegari | 2022 | MobileViTv2 | 6 | 6 |  |  |
| [`2022-mehta-rangeaugment`](2022-mehta-rangeaugment.yaml) | method | Mehta et al. | 2022 | RangeAugment | 12 | 12 |  |  |
| [`2022-meng-adavit`](2022-meng-adavit.yaml) | method | Meng et al. | 2022 | AdaViT | 1 | 1 |  |  |
| [`2022-min-pervit`](2022-min-pervit.yaml) | method | Min et al. | 2022 | PerViT | 3 | 3 |  |  |
| [`2022-nakata-knn-system`](2022-nakata-knn-system.yaml) | method | Nakata et al. | 2022 | kNN-based image classification system | 0 |  |  |  |
| [`2022-nia-pareto-frontier`](2022-nia-pareto-frontier.yaml) | comparative | Nia et al. | 2022 |  | 0 |  |  |  |
| [`2022-ouderaa-soft-equivariance`](2022-ouderaa-soft-equivariance.yaml) | method | Ouderaa et al. | 2022 | Soft equivariance | 16 |  | 8 | 8 |
| [`2022-pan-coin`](2022-pan-coin.yaml) | method | Pan et al. | 2022 | COIN | 4 |  | 2 | 2 |
| [`2022-park-hmix-gmix`](2022-park-hmix-gmix.yaml) | method | Park et al. | 2022 | HMix and GMix | 12 | 2 |  | 10 |
| [`2022-peiwen-anact`](2022-peiwen-anact.yaml) | method | Peiwen et al. | 2022 | ANAct | 2 |  |  | 2 |
| [`2022-peng-beitv2`](2022-peng-beitv2.yaml) | method | Peng et al. | 2022 | BEiT v2 | 8 | 8 |  |  |
| [`2022-peng-maskdistill`](2022-peng-maskdistill.yaml) | method | Peng et al. | 2022 | MaskDistill | 7 | 7 |  |  |
| [`2022-peng-pre-nas`](2022-peng-pre-nas.yaml) | method | Peng et al. | 2022 | PRE-NAS | 2 | 1 | 1 |  |
| [`2022-petersen-topk-learning`](2022-petersen-topk-learning.yaml) | method | Petersen et al. | 2022 | Differentiable top-k classification learning | 4 |  |  | 4 |
| [`2022-qi-saim`](2022-qi-saim.yaml) | method | Qi et al. | 2022 | SAIM | 2 | 2 |  |  |
| [`2022-qiu-dpk`](2022-qiu-dpk.yaml) | method | Qiu et al. | 2022 | DPK | 8 | 2 |  | 6 |
| [`2022-ren-dw-vit`](2022-ren-dw-vit.yaml) | method | Ren et al. | 2022 | DW-ViT | 2 | 2 |  |  |
| [`2022-riad-diffstride`](2022-riad-diffstride.yaml) | method | Riad et al. | 2022 | DiffStride | 7 | 1 | 3 | 3 |
| [`2022-ridnik-usi`](2022-ridnik-usi.yaml) | method | Ridnik et al. | 2022 | USI | 12 | 12 |  |  |
| [`2022-sariyildiz-t-rex`](2022-sariyildiz-t-rex.yaml) | method | Sariyildiz et al. | 2022 | t-ReX | 0 |  |  |  |
| [`2022-shavit-nexception`](2022-shavit-nexception.yaml) | method | Shavit et al. | 2022 | NEXcepTion | 5 | 5 |  |  |
| [`2022-si-iformer`](2022-si-iformer.yaml) | method | Si et al. | 2022 | iFormer | 6 | 6 |  |  |
| [`2022-tang-ghostnetv2`](2022-tang-ghostnetv2.yaml) | method | Tang et al. | 2022 | GhostNetV2 | 3 | 3 |  |  |
| [`2022-tang-quadtree`](2022-tang-quadtree.yaml) | method | Tang et al. | 2022 | QuadTree Attention | 6 | 6 |  |  |
| [`2022-tang-wsebp`](2022-tang-wsebp.yaml) | method | Tang et al. | 2022 | WSEBP | 4 |  | 2 | 2 |
| [`2022-tatsunami-sequencer`](2022-tatsunami-sequencer.yaml) | method | Tatsunami and Taki | 2022 | Sequencer | 4 | 4 |  |  |
| [`2022-touvron-deit-iii`](2022-touvron-deit-iii.yaml) | method | Touvron et al. | 2022 | DeiT III | 12 | 12 |  |  |
| [`2022-touvron-three-things`](2022-touvron-three-things.yaml) | comparative | Touvron et al. | 2022 |  | 8 | 8 |  |  |
| [`2022-trockman-convmixer`](2022-trockman-convmixer.yaml) | method | Trockman and Kolter | 2022 | ConvMixer | 2 | 2 |  |  |
| [`2022-tseng-pugd`](2022-tseng-pugd.yaml) | method | Tseng et al. | 2022 | PUGD | 15 |  | 10 | 5 |
| [`2022-tu-maxvit`](2022-tu-maxvit.yaml) | method | Tu et al. | 2022 | MaxViT | 12 | 12 |  |  |
| [`2022-tuggener-is-it-enough`](2022-tuggener-is-it-enough.yaml) | comparative | Tuggener et al. | 2022 |  | 4 |  | 4 |  |
| [`2022-utasi-pea`](2022-utasi-pea.yaml) | method | Utasi | 2022 | PEA | 5 | 5 |  |  |
| [`2022-wadekar-mobilevitv3`](2022-wadekar-mobilevitv3.yaml) | method | Wadekar and Chaurasia | 2022 | MobileViTv3 | 12 | 12 |  |  |
| [`2022-wang-attndistill`](2022-wang-attndistill.yaml) | method | Wang et al. | 2022 | AttnDistill | 2 | 2 |  |  |
| [`2022-wang-beit-3`](2022-wang-beit-3.yaml) | method | Wang et al. | 2022 | BEIT-3 | 1 | 1 |  |  |
| [`2022-wang-cetnet`](2022-wang-cetnet.yaml) | method | Wang et al. | 2022 | CETNet | 6 | 6 |  |  |
| [`2022-wang-dnc`](2022-wang-dnc.yaml) | method | Wang et al. | 2022 | Deep Nearest Centroids (DNC) | 12 | 7 | 3 | 2 |
| [`2022-wang-dynamixer`](2022-wang-dynamixer.yaml) | method | Wang et al. | 2022 | DynaMixer | 5 | 3 | 1 | 1 |
| [`2022-wang-eedl`](2022-wang-eedl.yaml) | method | Wang et al. | 2022 | EEDL | 4 |  | 2 | 2 |
| [`2022-wang-eekd`](2022-wang-eekd.yaml) | method | Wang et al. | 2022 | EEKD | 14 | 2 |  | 12 |
| [`2022-wang-maformer`](2022-wang-maformer.yaml) | method | Wang et al. | 2022 | MAFormer | 4 | 4 |  |  |
| [`2022-wang-ntaa`](2022-wang-ntaa.yaml) | method | Wang et al. | 2022 | NTAA | 4 |  | 4 |  |
| [`2022-wei-feature-distillation`](2022-wei-feature-distillation.yaml) | method | Wei et al. | 2022 | Feature distillation | 7 | 7 |  |  |
| [`2022-wei-mvp`](2022-wei-mvp.yaml) | method | Wei et al. | 2022 | MVP | 2 | 2 |  |  |
| [`2022-wong-attendnext`](2022-wong-attendnext.yaml) | method | Wong et al. | 2022 | AttendNeXt | 1 | 1 |  |  |
| [`2022-wortsman-model-soups`](2022-wortsman-model-soups.yaml) | method | Wortsman et al. | 2022 | Model soups | 2 | 2 |  |  |
| [`2022-wu-tinyvit`](2022-wu-tinyvit.yaml) | method | Wu et al. | 2022 | TinyViT | 8 | 8 |  |  |
| [`2022-xia-eit`](2022-xia-eit.yaml) | method | Xia et al. | 2022 | EIT | 6 | 4 | 1 | 1 |
| [`2022-xia-pad-nas`](2022-xia-pad-nas.yaml) | method | Xia et al. | 2022 | PAD-NAS | 11 | 11 |  |  |
| [`2022-xia-trt-vit`](2022-xia-trt-vit.yaml) | method | Xia et al. | 2022 | TRT-ViT | 4 | 4 |  |  |
| [`2022-xie-giaug`](2022-xie-giaug.yaml) | method | Xie et al. | 2022 | GIAug | 1 | 1 |  |  |
| [`2022-xie-simmim`](2022-xie-simmim.yaml) | method | Xie et al. | 2022 | SimMIM | 6 | 6 |  |  |
| [`2022-xu-covt`](2022-xu-covt.yaml) | method | Xu et al. | 2022 | COVT | 2 | 2 |  |  |
| [`2022-xu-eurnet`](2022-xu-eurnet.yaml) | method | Xu et al. | 2022 | EurNet | 6 | 6 |  |  |
| [`2022-xu-uada`](2022-xu-uada.yaml) | method | Xu and Zhao | 2022 | UADA | 10 | 2 | 4 | 4 |
| [`2022-xue-bamboo`](2022-xue-bamboo.yaml) | method | Xue et al. | 2022 | Bamboo | 3 | 3 |  |  |
| [`2022-xue-ones`](2022-xue-ones.yaml) | method | Xue et al. | 2022 | OneS | 4 | 2 | 2 |  |
| [`2022-yang-dery`](2022-yang-dery.yaml) | method | Yang et al. | 2022 | Deep Model Reassembly (DeRy) | 13 | 13 |  |  |
| [`2022-yang-focalnet`](2022-yang-focalnet.yaml) | method | Yang et al. | 2022 | FocalNet | 10 | 10 |  |  |
| [`2022-yang-mfenas`](2022-yang-mfenas.yaml) | method | Yang et al. | 2022 | MFENAS | 3 | 1 | 1 | 1 |
| [`2022-yang-moat`](2022-yang-moat.yaml) | method | Yang et al. | 2022 | MOAT | 12 | 12 |  |  |
| [`2022-yang-nkd`](2022-yang-nkd.yaml) | method | Yang et al. | 2022 | NKD | 17 | 12 |  | 5 |
| [`2022-yu-coca`](2022-yu-coca.yaml) | method | Yu et al. | 2022 | CoCa | 1 | 1 |  |  |
| [`2022-yu-lape`](2022-yu-lape.yaml) | method | Yu et al. | 2022 | LaPE | 15 | 9 | 3 | 3 |
| [`2022-yu-metaformer-baselines`](2022-yu-metaformer-baselines.yaml) | method | Yu et al. | 2022 | MetaFormer baselines | 8 | 8 |  |  |
| [`2022-yu-poolformer`](2022-yu-poolformer.yaml) | method | Yu et al. | 2022 | PoolFormer | 5 | 5 |  |  |
| [`2022-yuan-prednas`](2022-yuan-prednas.yaml) | method | Yuan et al. | 2022 | PredNAS | 10 | 10 |  |  |
| [`2022-yuan-volo`](2022-yuan-volo.yaml) | method | Yuan et al. | 2022 | VOLO | 11 | 11 |  |  |
| [`2022-yuzuguler-u-boost`](2022-yuzuguler-u-boost.yaml) | method | Yüzügüler et al. | 2022 | U-Boost | 4 |  | 4 |  |
| [`2022-zhai-vit-g14`](2022-zhai-vit-g14.yaml) | method | Zhai et al. | 2022 | ViT-G/14 | 1 | 1 |  |  |
| [`2022-zhang-aida`](2022-zhang-aida.yaml) | method | Zhang et al. | 2022 | Aida | 5 | 1 | 2 | 2 |
| [`2022-zhang-hivit`](2022-zhang-hivit.yaml) | method | Zhang et al. | 2022 | HiViT | 5 | 5 |  |  |
| [`2022-zhang-parc`](2022-zhang-parc.yaml) | method | Zhang et al. | 2022 | ParC-Net | 4 | 4 |  |  |
| [`2022-zhang-restv2`](2022-zhang-restv2.yaml) | method | Zhang and Yang | 2022 | ResTv2 | 8 | 8 |  |  |
| [`2022-zhang-vsa`](2022-zhang-vsa.yaml) | method | Zhang et al. | 2022 | VSA | 10 | 10 |  |  |
| [`2022-zhang-vtcas`](2022-zhang-vtcas.yaml) | method | Zhang et al. | 2022 | VTCAS | 1 | 1 |  |  |
| [`2022-zhao-ctkd`](2022-zhao-ctkd.yaml) | method | Zhao et al. | 2022 | CTKD | 3 |  | 2 | 1 |
| [`2022-zhao-dkd`](2022-zhao-dkd.yaml) | method | Zhao et al. | 2022 | DKD | 13 | 2 |  | 11 |
| [`2022-zhao-wa-cnn`](2022-zhao-wa-cnn.yaml) | method | Zhao et al. | 2022 | WA-CNN | 10 |  | 5 | 5 |
| [`2022-zheng-ms-mlp`](2022-zheng-ms-mlp.yaml) | method | Zheng et al. | 2022 | MS-MLP | 9 | 9 |  |  |
| [`2022-zhou-sp-vit`](2022-zhou-sp-vit.yaml) | method | Zhou et al. | 2022 | SP-ViT | 6 | 6 |  |  |
| [`2022-zhuang-gsam`](2022-zhuang-gsam.yaml) | method | Zhuang et al. | 2022 | Surrogate Gap Guided Sharpness-Aware Minimization (GSAM) | 12 | 12 |  |  |
| [`2022-zou-mixupe`](2022-zou-mixupe.yaml) | method | Zou et al. | 2022 | MixupE | 9 | 3 | 3 | 3 |
| [`2023-atito-gmml`](2023-atito-gmml.yaml) | method | Atito et al. | 2023 | GMML | 1 | 1 |  |  |
| [`2023-azizi-fine-tuned-imagen`](2023-azizi-fine-tuned-imagen.yaml) | method | Azizi et al. | 2023 | Fine-tuned Imagen | 12 | 12 |  |  |
| [`2023-bae-selfcon`](2023-bae-selfcon.yaml) | method | Bae et al. | 2023 | SelfCon | 7 | 3 | 2 | 2 |
| [`2023-bai-dmae`](2023-bai-dmae.yaml) | method | Bai et al. | 2023 | DMAE | 6 | 6 |  |  |
| [`2023-bhardwaj-steerable-equivariant`](2023-bhardwaj-steerable-equivariant.yaml) | method | Bhardwaj et al. | 2023 | Steerable equivariant representation learning | 1 | 1 |  |  |
| [`2023-borji-d2o`](2023-borji-d2o.yaml) | dataset | Borji | 2023 |  | 0 |  |  |  |
| [`2023-bosnjak-semppl`](2023-bosnjak-semppl.yaml) | method | Bošnjak et al. | 2023 | SEMPPL | 4 | 4 |  |  |
| [`2023-cai-leni`](2023-cai-leni.yaml) | method | Cai et al. | 2023 | LENI | 12 | 6 | 3 | 3 |
| [`2023-chen-fasternet`](2023-chen-fasternet.yaml) | method | Chen et al. | 2023 | FasterNet | 6 | 6 |  |  |
| [`2023-chen-lion`](2023-chen-lion.yaml) | method | Chen et al. | 2023 | Lion | 11 | 11 |  |  |
| [`2023-chen-mthl`](2023-chen-mthl.yaml) | method | Chen et al. | 2023 | MTHL | 12 | 12 |  |  |
| [`2023-chen-self-attentive-pooling`](2023-chen-self-attentive-pooling.yaml) | method | Chen et al. | 2023 | Self-attentive pooling | 4 | 4 |  |  |
| [`2023-chen-sgelu`](2023-chen-sgelu.yaml) | method | Chen and Pan | 2023 | SGELU | 6 |  |  | 6 |
| [`2023-chen-smmix`](2023-chen-smmix.yaml) | method | Chen et al. | 2023 | SMMix | 10 | 10 |  |  |
| [`2023-chen-supervised-mim`](2023-chen-supervised-mim.yaml) | method | Chen et al. | 2023 | Supervised MIM | 5 | 5 |  |  |
| [`2023-chi-normkd-normalized`](2023-chi-normkd-normalized.yaml) | method | Chi et al. | 2023 | NormKD | 13 | 2 |  | 11 |
| [`2023-chiu-flowaug`](2023-chiu-flowaug.yaml) | method | Chiu et al. | 2023 | FlowAug | 12 |  | 6 | 6 |
| [`2023-chu-dualtoken-vit`](2023-chu-dualtoken-vit.yaml) | method | Chu et al. | 2023 | DualToken-ViT | 3 | 3 |  |  |
| [`2023-chu-mixpath`](2023-chu-mixpath.yaml) | method | Chu et al. | 2023 | MixPath | 5 | 2 | 3 |  |
| [`2023-cui-cs-mixer`](2023-cui-cs-mixer.yaml) | method | Cui et al. | 2023 | CS-Mixer | 12 | 4 | 4 | 4 |
| [`2023-cui-ikl`](2023-cui-ikl.yaml) | method | Cui et al. | 2023 | IKL | 13 | 2 |  | 11 |
| [`2023-dagli-astroformer`](2023-dagli-astroformer.yaml) | method | Dagli | 2023 | Astroformer | 2 |  | 1 | 1 |
| [`2023-dehghani-vit-22b`](2023-dehghani-vit-22b.yaml) | method | Dehghani et al. | 2023 | ViT-22B | 5 | 5 |  |  |
| [`2023-ding-stacked-bnas`](2023-ding-stacked-bnas.yaml) | method | Ding et al. | 2023 | Stacked BNAS | 3 | 1 | 2 |  |
| [`2023-dong-diswot`](2023-dong-diswot.yaml) | method | Dong et al. | 2023 | DisWOT | 3 | 2 |  | 1 |
| [`2023-dong-meta-pooling`](2023-dong-meta-pooling.yaml) | method | Dong et al. | 2023 | Meta-Pooling | 3 | 3 |  |  |
| [`2023-dutta-dca-nas`](2023-dutta-dca-nas.yaml) | method | Dutta et al. | 2023 | DCA-NAS | 3 | 2 | 1 |  |
| [`2023-fang-linmapper`](2023-fang-linmapper.yaml) | method | Fang et al. | 2023 | LINMAPPER | 3 | 3 |  |  |
| [`2023-fu-monarch-mixer`](2023-fu-monarch-mixer.yaml) | method | Fu et al. | 2023 | Monarch Mixer | 3 | 2 | 1 |  |
| [`2023-garcia-garcia-cgp-nas`](2023-garcia-garcia-cgp-nas.yaml) | method | Garcia-Garcia et al. | 2023 | CGP-NAS | 4 |  | 2 | 2 |
| [`2023-ge-advancing-vision`](2023-ge-advancing-vision.yaml) | method | Ge et al. | 2023 | GroupMixFormer | 12 | 12 |  |  |
| [`2023-gong-dynamic-shuffle`](2023-gong-dynamic-shuffle.yaml) | method | Gong et al. | 2023 | Dynamic Shuffle | 10 | 1 | 4 | 5 |
| [`2023-gopal-lissnas`](2023-gopal-lissnas.yaml) | method | Gopal et al. | 2023 | LISSNAS | 1 | 1 |  |  |
| [`2023-grainger-paca`](2023-grainger-paca.yaml) | method | Grainger et al. | 2023 | PaCa | 6 | 6 |  |  |
| [`2023-granmo-tm-composites`](2023-granmo-tm-composites.yaml) | method | Granmo | 2023 | TM Composites | 2 |  | 1 | 1 |
| [`2023-guo-van`](2023-guo-van.yaml) | method | Guo et al. | 2023 | VAN | 11 | 11 |  |  |
| [`2023-han-revcolv2`](2023-han-revcolv2.yaml) | method | Han et al. | 2023 | RevColV2 | 9 | 9 |  |  |
| [`2023-hao-vanilla-kd`](2023-hao-vanilla-kd.yaml) | comparative | Hao et al. | 2023 |  | 14 | 12 |  | 2 |
| [`2023-hassani-nat`](2023-hassani-nat.yaml) | method | Hassani et al. | 2023 | NAT | 4 | 4 |  |  |
| [`2023-hong-ldl`](2023-hong-ldl.yaml) | method | Hong et al. | 2023 | LDL | 36 | 12 | 12 | 12 |
| [`2023-horton-byteformer`](2023-horton-byteformer.yaml) | method | Horton et al. | 2023 | ByteFormer | 5 | 5 |  |  |
| [`2023-hou-vision-permutator`](2023-hou-vision-permutator.yaml) | method | Hou et al. | 2023 | Vision Permutator | 5 | 5 |  |  |
| [`2023-hu-dsm`](2023-hu-dsm.yaml) | method | Hu and Yu | 2023 | DSM | 3 | 3 |  |  |
| [`2023-hu-rwe`](2023-hu-rwe.yaml) | method | Hu et al. | 2023 | RWE | 5 | 1 | 4 |  |
| [`2023-huang-large-kernel-teachers`](2023-huang-large-kernel-teachers.yaml) | comparative | Huang et al. | 2023 |  | 11 | 11 |  |  |
| [`2023-huang-mirl`](2023-huang-mirl.yaml) | method | Huang et al. | 2023 | MIRL | 7 | 7 |  |  |
| [`2023-iakovleva-modulation-adapters`](2023-iakovleva-modulation-adapters.yaml) | method | Iakovleva et al. | 2023 | Modulation Adapters | 0 |  |  |  |
| [`2023-jeong-genas`](2023-jeong-genas.yaml) | method | Jeong et al. | 2023 | GeNAS | 4 | 4 |  |  |
| [`2023-jiang-dualformer`](2023-jiang-dualformer.yaml) | method | Jiang et al. | 2023 | DualFormer | 4 | 4 |  |  |
| [`2023-jiang-layer-grafted-pre-training`](2023-jiang-layer-grafted-pre-training.yaml) | method | Jiang et al. | 2023 | Layer Grafted Pre-training | 2 | 2 |  |  |
| [`2023-jiao-dilateformer`](2023-jiao-dilateformer.yaml) | method | Jiao et al. | 2023 | DilateFormer | 9 | 9 |  |  |
| [`2023-kao-stablekd`](2023-kao-stablekd.yaml) | method | Kao et al. | 2023 | StableKD | 6 | 3 |  | 3 |
| [`2023-kim-dtm`](2023-kim-dtm.yaml) | method | Kim et al. | 2023 | Dynamic Token Morphing (DTM) | 3 | 3 |  |  |
| [`2023-kim-padchannel`](2023-kim-padchannel.yaml) | method | Kim | 2023 | PadChannel | 4 | 4 |  |  |
| [`2023-kirichenko-class-conditional-da`](2023-kirichenko-class-conditional-da.yaml) | method | Kirichenko et al. | 2023 | Class-conditional DA | 3 | 3 |  |  |
| [`2023-kuriyama-latentaugment`](2023-kuriyama-latentaugment.yaml) | method | Kuriyama | 2023 | LatentAugment | 10 | 1 | 6 | 3 |
| [`2023-kurtulus-tied-augment`](2023-kurtulus-tied-augment.yaml) | method | Kurtulus et al. | 2023 | Tied-Augment | 14 | 6 | 4 | 4 |
| [`2023-lee-mixed-precision`](2023-lee-mixed-precision.yaml) | method | Lee et al. | 2023 | Mixed-precision floating-point assignment | 0 |  |  |  |
| [`2023-li-convmlp`](2023-li-convmlp.yaml) | method | Li et al. | 2023 | ConvMLP | 9 | 3 | 3 | 3 |
| [`2023-li-efficientformerv2`](2023-li-efficientformerv2.yaml) | method | Li et al. | 2023 | EfficientFormerV2 | 11 | 11 |  |  |
| [`2023-li-kernelwarehouse`](2023-li-kernelwarehouse.yaml) | method | Li and Yao | 2023 | KernelWarehouse | 9 | 9 |  |  |
| [`2023-li-pattern-transformer`](2023-li-pattern-transformer.yaml) | method | Li et al. | 2023 | Pattern Transformer | 15 | 1 | 7 | 7 |
| [`2023-li-uniformer`](2023-li-uniformer.yaml) | method | Li et al. | 2023 | UniFormer | 11 | 11 |  |  |
| [`2023-lin-smt`](2023-lin-smt.yaml) | method | Lin et al. | 2023 | SMT | 7 | 7 |  |  |
| [`2023-lin-supervit`](2023-lin-supervit.yaml) | method | Lin et al. | 2023 | SuperViT | 5 | 4 |  | 1 |
| [`2023-liu-mixmae`](2023-liu-mixmae.yaml) | method | Liu et al. | 2023 | MixMAE | 8 | 8 |  |  |
| [`2023-liu-norm`](2023-liu-norm.yaml) | method | Liu et al. | 2023 | NORM | 10 | 3 |  | 7 |
| [`2023-liu-patchdropout`](2023-liu-patchdropout.yaml) | method | Liu et al. | 2023 | PatchDropout | 6 | 3 |  | 3 |
| [`2023-liu-soft-augmentation`](2023-liu-soft-augmentation.yaml) | method | Liu et al. | 2023 | Soft Augmentation | 12 | 2 | 5 | 5 |
| [`2023-long-schane`](2023-long-schane.yaml) | method | Long et al. | 2023 | SCHaNe | 2 | 1 |  | 1 |
| [`2023-lu-tformer`](2023-lu-tformer.yaml) | method | Lu et al. | 2023 | TFormer | 3 | 3 |  |  |
| [`2023-luo-dynamical-isometry`](2023-luo-dynamical-isometry.yaml) | method | Luo et al. | 2023 | Dynamical isometry based rigorous fair neural architecture search | 2 | 2 |  |  |
| [`2023-ma-dit`](2023-ma-dit.yaml) | method | Ma et al. | 2023 | DiT | 5 | 5 |  |  |
| [`2023-munir-mobilevig`](2023-munir-mobilevig.yaml) | method | Munir et al. | 2023 | MobileViG | 4 | 4 |  |  |
| [`2023-n-sae`](2023-n-sae.yaml) | method | N | 2023 | SaE | 4 |  |  | 4 |
| [`2023-pan-img2vec`](2023-pan-img2vec.yaml) | method | Pan et al. | 2023 | Img2Vec | 3 | 3 |  |  |
| [`2023-patro-svt`](2023-patro-svt.yaml) | method | Patro and Agneeswaran | 2023 | SVT | 13 | 11 | 1 | 1 |
| [`2023-peychev-automated-error-analysis`](2023-peychev-automated-error-analysis.yaml) | comparative | Peychev et al. | 2023 |  | 0 |  |  |  |
| [`2023-qi-jcc`](2023-qi-jcc.yaml) | method | Qi et al. | 2023 | JCC | 0 |  |  |  |
| [`2023-qi-lipsformer`](2023-qi-lipsformer.yaml) | method | Qi et al. | 2023 | LipsFormer | 7 | 7 |  |  |
| [`2023-qian-hvp-mtl`](2023-qian-hvp-mtl.yaml) | method | Qian | 2023 | HVP-MTL | 2 | 2 |  |  |
| [`2023-quezada-ravitt`](2023-quezada-ravitt.yaml) | method | Quezada et al. | 2023 | RaViTT | 3 | 1 |  | 2 |
| [`2023-ramesh-mabvit`](2023-ramesh-mabvit.yaml) | method | Ramesh and Ramkumar | 2023 | MABViT | 6 | 6 |  |  |
| [`2023-ren-d-igpt`](2023-ren-d-igpt.yaml) | method | Ren et al. | 2023 | D-iGPT | 4 | 4 |  |  |
| [`2023-ren-sg-former`](2023-ren-sg-former.yaml) | method | Ren et al. | 2023 | SG-Former | 6 | 6 |  |  |
| [`2023-ren-tinymim`](2023-ren-tinymim.yaml) | method | Ren et al. | 2023 | TinyMIM | 4 | 4 |  |  |
| [`2023-rohlfs-problem-dependent`](2023-rohlfs-problem-dependent.yaml) | comparative | Rohlfs | 2023 |  | 16 | 12 | 4 |  |
| [`2023-rojas-gomez-sassl`](2023-rojas-gomez-sassl.yaml) | method | Rojas-Gomez et al. | 2023 | SASSL | 1 | 1 |  |  |
| [`2023-rosales-confidence-based-ensembling`](2023-rosales-confidence-based-ensembling.yaml) | method | Rosales et al. | 2023 | Confidence-based ensembling | 0 |  |  |  |
| [`2023-ryali-hiera`](2023-ryali-hiera.yaml) | method | Ryali et al. | 2023 | Hiera | 6 | 6 |  |  |
| [`2023-seo-dckd`](2023-seo-dckd.yaml) | method | Seo et al. | 2023 | DCKD | 14 | 1 | 1 | 12 |
| [`2023-shahadat-phm`](2023-shahadat-phm.yaml) | method | Shahadat and Maida | 2023 | PHM | 18 |  | 9 | 9 |
| [`2023-shahadat-rans`](2023-shahadat-rans.yaml) | method | Shahadat and Maida | 2023 | RANs | 16 |  | 8 | 8 |
| [`2023-shaker-swiftformer`](2023-shaker-swiftformer.yaml) | method | Shaker et al. | 2023 | SwiftFormer | 4 | 4 |  |  |
| [`2023-shao-tst`](2023-shao-tst.yaml) | method | Shao et al. | 2023 | TST | 12 | 3 |  | 9 |
| [`2023-shen-deepmad`](2023-shen-deepmad.yaml) | method | Shen et al. | 2023 | DeepMAD | 11 | 11 |  |  |
| [`2023-shen-ferkd`](2023-shen-ferkd.yaml) | method | Shen | 2023 | FerKD | 5 | 5 |  |  |
| [`2023-shen-patchmix`](2023-shen-patchmix.yaml) | method | Shen et al. | 2023 | PatchMix | 13 | 3 | 5 | 5 |
| [`2023-shrivastava-mimkd`](2023-shrivastava-mimkd.yaml) | method | Shrivastava et al. | 2023 | MIMKD | 8 | 1 |  | 7 |
| [`2023-smith-convnets-match`](2023-smith-convnets-match.yaml) | comparative | Smith et al. | 2023 |  | 2 | 2 |  |  |
| [`2023-song-semaim`](2023-song-semaim.yaml) | method | Song et al. | 2023 | SemAIM | 6 | 6 |  |  |
| [`2023-su-m3i-pre-training`](2023-su-m3i-pre-training.yaml) | method | Su et al. | 2023 | M3I Pre-training | 3 | 3 |  |  |
| [`2023-sun-vvt`](2023-sun-vvt.yaml) | method | Sun et al. | 2023 | VVT | 6 | 4 | 1 | 1 |
| [`2023-takashima-visual-atoms`](2023-takashima-visual-atoms.yaml) | method | Takashima et al. | 2023 | VisualAtom | 5 | 5 |  |  |
| [`2023-tan-fmvit`](2023-tan-fmvit.yaml) | method | Tan et al. | 2023 | FMViT | 5 | 5 |  |  |
| [`2023-tan-m-mae`](2023-tan-m-mae.yaml) | method | Tan et al. | 2023 | M-MAE | 3 | 2 |  | 1 |
| [`2023-tan-relativenas`](2023-tan-relativenas.yaml) | method | Tan et al. | 2023 | RelativeNAS | 3 | 1 | 1 | 1 |
| [`2023-tang-elasticvit`](2023-tang-elasticvit.yaml) | method | Tang et al. | 2023 | ElasticViT | 16 | 10 | 3 | 3 |
| [`2023-tian-resformer`](2023-tian-resformer.yaml) | method | Tian et al. | 2023 | ResFormer | 6 | 6 |  |  |
| [`2023-touvron-resmlp`](2023-touvron-resmlp.yaml) | method | Touvron et al. | 2023 | ResMLP | 3 | 3 |  |  |
| [`2023-trockman-mimetic-initialization`](2023-trockman-mimetic-initialization.yaml) | method | Trockman and Kolter | 2023 | Mimetic initialization | 15 | 4 | 10 | 1 |
| [`2023-trofimov-mf-kd`](2023-trofimov-mf-kd.yaml) | method | Trofimov et al. | 2023 | MF-KD | 0 |  |  |  |
| [`2023-tu-muller`](2023-tu-muller.yaml) | method | Tu et al. | 2023 | MULLER | 7 | 7 |  |  |
| [`2023-tukra-msg-mae`](2023-tukra-msg-mae.yaml) | method | Tukra et al. | 2023 | MSG-MAE | 2 | 2 |  |  |
| [`2023-vasu-fastvit`](2023-vasu-fastvit.yaml) | method | Vasu et al. | 2023 | FastViT | 9 | 9 |  |  |
| [`2023-vasu-mobileone`](2023-vasu-mobileone.yaml) | method | Vasu et al. | 2023 | MobileOne | 5 | 5 |  |  |
| [`2023-venkataramanan-skip-attention`](2023-venkataramanan-skip-attention.yaml) | method | Venkataramanan et al. | 2023 | SKIPAT | 3 | 3 |  |  |
| [`2023-wang-efficientnet-elite`](2023-wang-efficientnet-elite.yaml) | method | Wang et al. | 2023 | EfficientNet-eLite | 10 | 10 |  |  |
| [`2023-wang-ftso`](2023-wang-ftso.yaml) | method | Wang and Chen | 2023 | FTSO | 9 | 3 | 6 |  |
| [`2023-wang-idarts`](2023-wang-idarts.yaml) | method | Wang et al. | 2023 | iDARTS | 6 | 2 | 4 |  |
| [`2023-wang-improving-knowledge`](2023-wang-improving-knowledge.yaml) | method | Wang et al. | 2023 | KD++ | 8 | 2 |  | 6 |
| [`2023-wang-internimage`](2023-wang-internimage.yaml) | method | Wang et al. | 2023 | InternImage | 7 | 7 |  |  |
| [`2023-wang-ma2ml`](2023-wang-ma2ml.yaml) | method | Wang et al. | 2023 | MA2ML | 13 | 9 | 2 | 2 |
| [`2023-wang-scsc`](2023-wang-scsc.yaml) | method | Wang et al. | 2023 | SCSC | 5 | 5 |  |  |
| [`2023-wang-transhp-hierarchical`](2023-wang-transhp-hierarchical.yaml) | method | Wang et al. | 2023 | TransHP | 7 | 5 |  | 2 |
| [`2023-wang-twist`](2023-wang-twist.yaml) | method | Wang et al. | 2023 | TWIST | 3 | 3 |  |  |
| [`2023-wei-dmformer`](2023-wei-dmformer.yaml) | method | Wei et al. | 2023 | DMFormer | 2 | 2 |  |  |
| [`2023-wei-sparsifiner`](2023-wei-sparsifiner.yaml) | method | Wei et al. | 2023 | Sparsifiner | 7 | 7 |  |  |
| [`2023-woo-convnext-v2`](2023-woo-convnext-v2.yaml) | method | Woo et al. | 2023 | ConvNeXt V2 | 8 | 8 |  |  |
| [`2023-wu-cat`](2023-wu-cat.yaml) | method | Wu et al. | 2023 | CAT | 6 | 2 |  | 4 |
| [`2023-wu-pslt`](2023-wu-pslt.yaml) | method | Wu et al. | 2023 | PSLT | 5 | 3 | 1 | 1 |
| [`2023-wu-pvg`](2023-wu-pvg.yaml) | method | Wu et al. | 2023 | PVG | 3 | 3 |  |  |
| [`2023-xia-dat`](2023-xia-dat.yaml) | method | Xia et al. | 2023 | DAT++ | 4 | 4 |  |  |
| [`2023-xu-channel-shuffle-module`](2023-xu-channel-shuffle-module.yaml) | method | Xu et al. | 2023 | Channel shuffle module | 3 | 3 |  |  |
| [`2023-xu-idlevit`](2023-xu-idlevit.yaml) | method | Xu et al. | 2023 | IdleViT | 12 | 12 |  |  |
| [`2023-xue-adarts`](2023-xue-adarts.yaml) | method | Xue and Qin | 2023 | ADARTS | 4 |  | 2 | 2 |
| [`2023-yan-ccvit`](2023-yan-ccvit.yaml) | method | Yan et al. | 2023 | CCViT | 3 | 3 |  |  |
| [`2023-yang-angleloss`](2023-yang-angleloss.yaml) | method | Yang et al. | 2023 | AngleLoss | 6 | 4 | 2 |  |
| [`2023-yang-exmobilevit`](2023-yang-exmobilevit.yaml) | method | Yang et al. | 2023 | ExMobileViT | 9 | 9 |  |  |
| [`2023-yang-nkd-uskd`](2023-yang-nkd-uskd.yaml) | method | Yang et al. | 2023 | NKD and USKD | 17 | 12 |  | 5 |
| [`2023-yang-sector-patch-embedding`](2023-yang-sector-patch-embedding.yaml) | method | Yang et al. | 2023 | Sector Patch Embedding | 0 |  |  |  |
| [`2023-yao-asp`](2023-yao-asp.yaml) | method | Yao et al. | 2023 | ASP | 2 | 1 | 1 |  |
| [`2023-yu-cdarts`](2023-yu-cdarts.yaml) | method | Yu et al. | 2023 | CDARTS | 8 | 5 | 2 | 1 |
| [`2023-yu-corsd`](2023-yu-corsd.yaml) | method | Yu et al. | 2023 | CORSD | 13 | 3 |  | 10 |
| [`2023-yu-irepresnet`](2023-yu-irepresnet.yaml) | method | Yu et al. | 2023 | IrepResNet | 5 | 3 | 2 |  |
| [`2023-yuan-skd`](2023-yuan-skd.yaml) | method | Yuan et al. | 2023 | SKD | 13 | 2 |  | 11 |
| [`2023-yun-dynamic-mobile-former`](2023-yun-dynamic-mobile-former.yaml) | method | Yun and Ro | 2023 | Dynamic Mobile-Former | 3 | 3 |  |  |
| [`2023-zeng-mpcvit`](2023-zeng-mpcvit.yaml) | method | Zeng et al. | 2023 | MPCViT | 2 |  | 1 | 1 |
| [`2023-zhang-adclr`](2023-zhang-adclr.yaml) | method | Zhang et al. | 2023 | ADCLR | 2 | 2 |  |  |
| [`2023-zhang-emo`](2023-zhang-emo.yaml) | method | Zhang et al. | 2023 | EMO | 4 | 4 |  |  |
| [`2023-zhang-epsanet`](2023-zhang-epsanet.yaml) | method | Zhang et al. | 2023 | EPSANet | 4 | 4 |  |  |
| [`2023-zhang-fcaformer`](2023-zhang-fcaformer.yaml) | method | Zhang et al. | 2023 | FcaFormer | 5 | 5 |  |  |
| [`2023-zhang-positional-label`](2023-zhang-positional-label.yaml) | method | Zhang and Gong | 2023 | Positional label | 10 | 10 |  |  |
| [`2023-zhang-set-adam`](2023-zhang-set-adam.yaml) | method | Zhang | 2023 | SET-Adam | 5 | 1 | 2 | 2 |
| [`2023-zhang-tic`](2023-zhang-tic.yaml) | method | Zhang et al. | 2023 | TiC | 5 | 2 |  | 3 |
| [`2023-zhao-dot`](2023-zhao-dot.yaml) | method | Zhao et al. | 2023 | DOT | 4 | 4 |  |  |
| [`2023-zhao-mixpro`](2023-zhao-mixpro.yaml) | method | Zhao et al. | 2023 | MixPro | 12 | 12 |  |  |
| [`2023-zhao-stl`](2023-zhao-stl.yaml) | method | Zhao et al. | 2023 | STL | 4 | 4 |  |  |
| [`2023-zheng-cagevit`](2023-zheng-cagevit.yaml) | method | Zheng et al. | 2023 | CageViT | 4 | 4 |  |  |
| [`2023-zheng-cone`](2023-zheng-cone.yaml) | method | Zheng et al. | 2023 | CoNe | 15 | 12 | 1 | 2 |
| [`2023-zhu-dynamickd`](2023-zhu-dynamickd.yaml) | method | Zhu et al. | 2023 | DynamicKD | 8 | 1 |  | 7 |
| [`2024-adigun-soft-diamond`](2024-adigun-soft-diamond.yaml) | method | Adigun and Kosko | 2024 | Soft diamond regularizers | 2 |  | 1 | 1 |
| [`2024-alkhalefi-leoclr`](2024-alkhalefi-leoclr.yaml) | method | Alkhalefi et al. | 2024 | LeOCLR | 2 |  | 1 | 1 |
| [`2024-annavajjala-dps`](2024-annavajjala-dps.yaml) | method | Annavajjala et al. | 2024 | DpS | 5 | 5 |  |  |
| [`2024-avery-mobilevigv2`](2024-avery-mobilevigv2.yaml) | method | Avery et al. | 2024 | MobileViGv2 | 4 | 4 |  |  |
| [`2024-bae-mvformer`](2024-bae-mvformer.yaml) | method | Bae et al. | 2024 | MVFormer | 6 | 6 |  |  |
| [`2027-baty-mamba2d`](2027-baty-mamba2d.yaml) | method | Baty et al. | 2024 | Mamba2D | 3 | 3 |  |  |
| [`2024-behrouz-vision-mambamixer`](2024-behrouz-vision-mambamixer.yaml) | method | Behrouz et al. | 2024 | Vision MambaMixer (ViM2) | 3 | 3 |  |  |
| [`2024-cakaj-squeeze-and-remember`](2024-cakaj-squeeze-and-remember.yaml) | method | Cakaj et al. | 2024 | Squeeze-and-Remember block | 30 | 6 | 12 | 12 |
| [`2024-chen-carelu`](2024-chen-carelu.yaml) | method | Chen and Pan | 2024 | CAReLU | 6 |  |  | 6 |
| [`2024-chen-pelk`](2024-chen-pelk.yaml) | method | Chen et al. | 2024 | PeLK | 5 | 5 |  |  |
| [`2024-cui-gpaco`](2024-cui-gpaco.yaml) | method | Cui et al. | 2024 | GPaCo | 4 | 3 |  | 1 |
| [`2024-cunningham-mrconv`](2024-cunningham-mrconv.yaml) | method | Cunningham et al. | 2024 | MRConv | 3 | 3 |  |  |
| [`2024-dhakad-sha-cnn`](2024-dhakad-sha-cnn.yaml) | method | Dhakad et al. | 2024 | SHA-CNN | 2 |  | 1 | 1 |
| [`2024-everett-mcae`](2024-everett-mcae.yaml) | method | Everett et al. | 2024 | MCAE | 2 |  | 2 |  |
| [`2024-fan-scalekd`](2024-fan-scalekd.yaml) | method | Fan et al. | 2024 | ScaleKD | 11 | 11 |  |  |
| [`2024-fang-eva-02`](2024-fang-eva-02.yaml) | method | Fang et al. | 2024 | EVA-02 | 4 | 4 |  |  |
| [`2024-fuller-lookhere`](2024-fuller-lookhere.yaml) | method | Fuller et al. | 2024 | LookHere | 9 | 9 |  |  |
| [`2024-gao-mr-mae`](2024-gao-mr-mae.yaml) | method | Gao et al. | 2024 | MR-MAE | 6 | 6 |  |  |
| [`2024-guo-slab`](2024-guo-slab.yaml) | method | Guo et al. | 2024 | SLAB | 6 | 6 |  |  |
| [`2024-han-amd`](2024-han-amd.yaml) | method | Han et al. | 2024 | AMD | 10 | 2 | 4 | 4 |
| [`2024-he-resfri`](2024-he-resfri.yaml) | method | He et al. | 2024 | ResFRI | 12 |  | 8 | 4 |
| [`2024-huang-cmae`](2024-huang-cmae.yaml) | method | Huang et al. | 2024 | CMAE | 4 | 4 |  |  |
| [`2024-hwang-hydra`](2024-hwang-hydra.yaml) | method | Hwang et al. | 2024 | Hydra | 1 | 1 |  |  |
| [`2024-ibtehaz-acc-vit`](2024-ibtehaz-acc-vit.yaml) | method | Ibtehaz et al. | 2024 | ACC-ViT | 5 | 5 |  |  |
| [`2024-ibtehaz-fusion-regional`](2024-ibtehaz-fusion-regional.yaml) | method | Ibtehaz et al. | 2024 | ACC-ViT | 0 |  |  |  |
| [`2024-jang-atsc`](2024-jang-atsc.yaml) | method | Jang et al. | 2024 | ATSC | 15 | 3 |  | 12 |
| [`2024-khan-kdgqa`](2024-khan-kdgqa.yaml) | method | Khan et al. | 2024 | Key-Driven Grouped Query Attention | 27 | 9 | 9 | 9 |
| [`2024-kim-correlation-structures-transfo`](2024-kim-correlation-structures-transfo.yaml) | method | Kim et al. | 2024 | StructViT | 12 | 12 |  |  |
| [`2024-kumar-keeporiginalaugment`](2024-kumar-keeporiginalaugment.yaml) | method | Kumar et al. | 2024 | KeepOriginalAugment | 11 |  | 8 | 3 |
| [`2024-lawton-gauss-newton-morphisms`](2024-lawton-gauss-newton-morphisms.yaml) | method | Lawton et al. | 2024 | Gauss-Newton morphisms | 10 |  | 5 | 5 |
| [`2024-lee-dtem`](2024-lee-dtem.yaml) | method | Lee and Hong | 2024 | DTEM | 9 | 9 |  |  |
| [`2024-lee-memory-efficient-cnn`](2024-lee-memory-efficient-cnn.yaml) | method | Lee et al. | 2024 | Memory-efficient CNN | 2 | 2 |  |  |
| [`2024-li-bvit`](2024-li-bvit.yaml) | method | Li et al. | 2024 | BViT | 8 | 6 | 1 | 1 |
| [`2024-li-kernelwarehouse`](2024-li-kernelwarehouse.yaml) | method | Li and Yao | 2024 | KernelWarehouse | 10 | 10 |  |  |
| [`2024-li-noah`](2024-li-noah.yaml) | method | Li et al. | 2024 | NOAH | 9 | 9 |  |  |
| [`2024-lin-patch-autoaugment`](2024-lin-patch-autoaugment.yaml) | method | Lin et al. | 2024 | Patch AutoAugment | 10 | 2 | 5 | 3 |
| [`2024-liu-dms`](2024-liu-dms.yaml) | method | Liu et al. | 2024 | DMS | 10 | 10 |  |  |
| [`2024-liu-ghostnetv3`](2024-liu-ghostnetv3.yaml) | method | Liu et al. | 2024 | GhostNetV3 | 6 | 6 |  |  |
| [`2024-liu-little-big`](2024-liu-little-big.yaml) | method | Liu et al. | 2024 | Little-Big | 12 | 12 |  |  |
| [`2024-liu-msun`](2024-liu-msun.yaml) | method | Liu et al. | 2024 | Multi-scale Unified Network (MSUN) | 4 | 4 |  |  |
| [`2024-liu-vmamba`](2024-liu-vmamba.yaml) | method | Liu et al. | 2024 | VMamba | 8 | 8 |  |  |
| [`2024-lo-m2mkd`](2024-lo-m2mkd.yaml) | method | Lo et al. | 2024 | m2mKD | 5 | 5 |  |  |
| [`2024-lopes-manas`](2024-lopes-manas.yaml) | method | Lopes et al. | 2024 | MANAS | 9 | 4 | 5 |  |
| [`2024-lu-sbcformer`](2024-lu-sbcformer.yaml) | method | Lu et al. | 2024 | SBCFormer | 4 | 4 |  |  |
| [`2024-lu-soft`](2024-lu-soft.yaml) | method | Lu et al. | 2024 | SOFT | 8 | 8 |  |  |
| [`2024-ma-auglocal`](2024-ma-auglocal.yaml) | method | Ma et al. | 2024 | AugLocal | 13 | 3 | 10 |  |
| [`2024-meng-manifold-key`](2024-meng-manifold-key.yaml) | method | Meng et al. | 2024 | Manifold representation of the key | 12 | 12 |  |  |
| [`2024-miles-simple-recipe`](2024-miles-simple-recipe.yaml) | method | Miles and Mikolajczyk | 2024 | Simple recipe for knowledge distillation | 13 | 3 |  | 10 |
| [`2024-miles-vkd`](2024-miles-vkd.yaml) | method | Miles et al. | 2024 | VkD | 8 | 2 |  | 6 |
| [`2024-morgan-nos`](2024-morgan-nos.yaml) | method | Morgan and Hougen | 2024 | NOS (neural optimizer search) | 20 |  | 10 | 10 |
| [`2024-munir-greedyvig`](2024-munir-greedyvig.yaml) | method | Munir et al. | 2024 | GreedyViG | 3 | 3 |  |  |
| [`2024-obadage-re-network`](2024-obadage-re-network.yaml) | comparative | Obadage et al. | 2024 |  | 6 | 6 |  |  |
| [`2024-ou-fngd`](2024-ou-fngd.yaml) | method | Ou et al. | 2024 | FNGD | 0 |  |  |  |
| [`2024-papachristodoulou-cfse-cwc`](2024-papachristodoulou-cfse-cwc.yaml) | method | Papachristodoulou et al. | 2024 | CFSE-CwC | 2 |  | 1 | 1 |
| [`2024-park-aekt`](2024-park-aekt.yaml) | method | Park and Lee | 2024 | AEKT | 17 | 6 |  | 11 |
| [`2024-park-graft`](2024-park-graft.yaml) | method | Park et al. | 2024 | GrafT | 9 | 9 |  |  |
| [`2024-patro-heracles`](2024-patro-heracles.yaml) | method | Patro et al. | 2024 | Heracles | 3 | 3 |  |  |
| [`2024-pham-mixturegrowth`](2024-pham-mixturegrowth.yaml) | method | Pham et al. | 2024 | MixtureGrowth | 3 | 1 | 1 | 1 |
| [`2024-qiao-tg-nas`](2024-qiao-tg-nas.yaml) | method | Qiao et al. | 2024 | TG-NAS | 1 | 1 |  |  |
| [`2024-qin-mobilenetv4`](2024-qin-mobilenetv4.yaml) | method | Qin et al. | 2024 | MobileNetV4 | 10 | 10 |  |  |
| [`2024-ren-arm`](2024-ren-arm.yaml) | method | Ren et al. | 2024 | ARM | 7 | 7 |  |  |
| [`2024-sarode-classroom-inspired-mentor`](2024-sarode-classroom-inspired-mentor.yaml) | method | Sarode et al. | 2024 | ClassroomKD | 7 | 1 |  | 6 |
| [`2024-shi-msvmamba`](2024-shi-msvmamba.yaml) | method | Shi et al. | 2024 | MSVMamba | 3 | 3 |  |  |
| [`2024-sporer-subset-pretraining`](2024-sporer-subset-pretraining.yaml) | method | Spörer et al. | 2024 | Subset pretraining | 0 |  |  |  |
| [`2024-su-momentum-auxiliary-network`](2024-su-momentum-auxiliary-network.yaml) | method | Su et al. | 2024 | Momentum Auxiliary Network | 19 | 7 | 12 |  |
| [`2024-sun-logit-standardization`](2024-sun-logit-standardization.yaml) | method | Sun et al. | 2024 | Logit standardization | 9 | 2 |  | 7 |
| [`2024-tian-fast-itpn`](2024-tian-fast-itpn.yaml) | method | Tian et al. | 2024 | Fast-iTPN | 10 | 10 |  |  |
| [`2024-tofik-fast-focused-net`](2024-tofik-fast-focused-net.yaml) | method | Tofik and Pratim | 2024 | Fast&Focused-Net | 4 | 2 | 1 | 1 |
| [`2024-wang-dna`](2024-wang-dna.yaml) | method | Wang et al. | 2024 | DNA | 10 | 10 |  |  |
| [`2024-wang-illama`](2024-wang-illama.yaml) | method | Wang et al. | 2024 | iLLaMA | 8 | 8 |  |  |
| [`2024-wang-mcld`](2024-wang-mcld.yaml) | method | Wang and Zhou | 2024 | MCLD | 9 | 2 |  | 7 |
| [`2024-wang-repvit`](2024-wang-repvit.yaml) | method | Wang et al. | 2024 | RepViT | 10 | 10 |  |  |
| [`2024-xu-gtp-vit`](2024-xu-gtp-vit.yaml) | method | Xu et al. | 2024 | GTP-ViT | 11 | 11 |  |  |
| [`2024-xu-sgd-sai`](2024-xu-sgd-sai.yaml) | method | Xu et al. | 2024 | SGD-SaI | 2 | 1 | 1 |  |
| [`2024-yang-crate-alpha`](2024-yang-crate-alpha.yaml) | method | Yang et al. | 2024 | CRATE-α | 6 | 6 |  |  |
| [`2024-yao-hiri`](2024-yao-hiri.yaml) | method | Yao et al. | 2024 | HIRI-ViT | 12 | 12 |  |  |
| [`2024-yin-visiongru`](2024-yin-visiongru.yaml) | method | Yin et al. | 2024 | VisionGRU | 2 | 2 |  |  |
| [`2024-yoa-imagepiece`](2024-yoa-imagepiece.yaml) | method | Yoa et al. | 2024 | ImagePiece | 6 | 6 |  |  |
| [`2024-yu-decef`](2024-yu-decef.yaml) | method | Yu et al. | 2024 | DeCEF | 9 | 6 | 3 |  |
| [`2024-yu-inceptionnext`](2024-yu-inceptionnext.yaml) | method | Yu et al. | 2024 | InceptionNeXt | 5 | 5 |  |  |
| [`2024-yun-shvit`](2024-yun-shvit.yaml) | method | Yun and Ro | 2024 | SHViT | 6 | 6 |  |  |
| [`2024-zakarias-bissl`](2024-zakarias-bissl.yaml) | method | Zakarias et al. | 2024 | BiSSL | 5 | 1 | 2 | 2 |
| [`2024-zhang-bav2`](2024-zhang-bav2.yaml) | method | Zhang et al. | 2024 | BAv2 | 18 | 10 | 4 | 4 |
| [`2024-zhang-crld`](2024-zhang-crld.yaml) | method | Zhang et al. | 2024 | CRLD | 16 | 4 |  | 12 |
| [`2024-zhang-eatformer`](2024-zhang-eatformer.yaml) | method | Zhang et al. | 2024 | EATFormer | 10 | 10 |  |  |
| [`2024-zhang-lakd`](2024-zhang-lakd.yaml) | method | Zhang et al. | 2024 | LAKD | 7 | 1 |  | 6 |
| [`2024-zhao-ce-nas`](2024-zhao-ce-nas.yaml) | method | Zhao et al. | 2024 | CE-NAS | 4 | 2 | 2 |  |
| [`2024-zhao-h4h-nas`](2024-zhao-h4h-nas.yaml) | method | Zhao et al. | 2024 | H4H-NAS | 0 |  |  |  |
| [`2024-zhao-lamoo`](2024-zhao-lamoo.yaml) | method | Zhao et al. | 2024 | LaMOO | 6 | 4 | 2 |  |
| [`2024-zhao-repnext`](2024-zhao-repnext.yaml) | method | Zhao et al. | 2024 | RepNeXt | 10 | 10 |  |  |
| [`2024-zhou-rcka`](2024-zhou-rcka.yaml) | method | Zhou et al. | 2024 | RCKA | 11 | 2 |  | 9 |
| [`2024-zhu-dcl`](2024-zhu-dcl.yaml) | method | Zhu and Saligrama | 2024 | DCL | 9 | 4 |  | 5 |
| [`2024-zhu-tpc`](2024-zhu-tpc.yaml) | method | Zhu | 2024 | TPC-ViT | 7 | 7 |  |  |
| [`2024-zhu-vim`](2024-zhu-vim.yaml) | method | Zhu et al. | 2024 | Vim | 9 | 9 |  |  |
| [`2024-zhu-wavelet-based-image-tokenizer`](2024-zhu-wavelet-based-image-tokenizer.yaml) | method | Zhu and Soricut | 2024 | Wavelet-based image tokenizer | 4 | 4 |  |  |
| [`2024-zou-g-evonas`](2024-zou-g-evonas.yaml) | method | Zou et al. | 2024 | G-EvoNAS | 3 | 1 | 1 | 1 |
| [`2025-adelow-deep-probabilistic`](2025-adelow-deep-probabilistic.yaml) | method | Adelöw et al. | 2025 | Deep Probabilistic Supervision (DPS) | 8 | 2 | 3 | 3 |
| [`2025-alhazmi-tripse`](2025-alhazmi-tripse.yaml) | method | Alhazmi and Altahhan | 2025 | TripSE | 5 | 2 |  | 3 |
| [`2025-babaiee-universal-master-key-filters`](2025-babaiee-universal-master-key-filters.yaml) | method | Babaiee et al. | 2025 | Universal Master Key Filters | 6 | 5 | 1 |  |
| [`2025-bashar-ensembles`](2025-bashar-ensembles.yaml) | comparative | Bashar et al. | 2025 |  | 15 | 8 | 7 |  |
| [`2025-cai-refconv`](2025-cai-refconv.yaml) | method | Cai et al. | 2025 | RefConv | 35 | 12 | 12 | 11 |
| [`2025-cao-saga`](2025-cao-saga.yaml) | method | Cao and Wang | 2025 | SAGA | 4 | 4 |  |  |
| [`2025-chen-gmconv`](2025-chen-gmconv.yaml) | method | Chen et al. | 2025 | GMConv | 10 | 4 | 3 | 3 |
| [`2025-cheng-enn`](2025-cheng-enn.yaml) | method | Cheng et al. | 2025 | Eigen Neural Network (ENN) | 18 | 6 | 6 | 6 |
| [`2025-cheng-sosr`](2025-cheng-sosr.yaml) | method | Cheng et al. | 2025 | SOSR | 13 | 2 |  | 11 |
| [`2025-dey-hyb-kan`](2025-dey-hyb-kan.yaml) | method | Dey et al. | 2025 | Hyb-KAN ViT | 9 | 9 |  |  |
| [`2025-digiugno-neural-attention`](2025-digiugno-neural-attention.yaml) | method | DiGiugno and Mahmood | 2025 | Neural Attention | 2 |  | 1 | 1 |
| [`2025-eisenberg-seg-mil-cbm`](2025-eisenberg-seg-mil-cbm.yaml) | method | Eisenberg et al. | 2025 | SEG-MIL-CBM | 6 | 2 | 2 | 2 |
| [`2025-fuller-vit-jumbo`](2025-fuller-vit-jumbo.yaml) | method | Fuller et al. | 2025 | ViT+Jumbo | 5 | 5 |  |  |
| [`2025-gadzicki-smt`](2025-gadzicki-smt.yaml) | method | Gadzicki et al. | 2025 | Sensorimotor Transformer (SMT) | 4 | 4 |  |  |
| [`2025-gambella-a2m`](2025-gambella-a2m.yaml) | method | Gambella et al. | 2025 | A2M | 14 |  | 7 | 7 |
| [`2025-gao-d2-mae`](2025-gao-d2-mae.yaml) | method | Gao et al. | 2025 | D2-MAE | 3 | 3 |  |  |
| [`2025-gong-adaptive-spatial-goodness-encoding`](2025-gong-adaptive-spatial-goodness-encoding.yaml) | method | Gong et al. | 2025 | Adaptive Spatial Goodness Encoding | 7 | 3 | 2 | 2 |
| [`2025-hamdan-hma`](2025-hamdan-hma.yaml) | method | Hamdan et al. | 2025 | HMA | 6 |  | 3 | 3 |
| [`2025-hamzaoui-neural-architecture`](2025-hamzaoui-neural-architecture.yaml) | method | Hamzaoui and Baghdadi | 2025 | BioNAS (BioNAS-DARTS, BioNAS-EG) | 6 | 2 | 2 | 2 |
| [`2025-hasan-evcc-enhanced`](2025-hasan-evcc-enhanced.yaml) | method | Hasan et al. | 2025 | EVCC | 1 |  |  | 1 |
| [`2025-hatamizadeh-mambavision`](2025-hatamizadeh-mambavision.yaml) | method | Hatamizadeh and Kautz | 2025 | MambaVision | 10 | 10 |  |  |
| [`2025-hernandez-gvit`](2025-hernandez-gvit.yaml) | method | Hernandez et al. | 2025 | GViT | 2 | 2 |  |  |
| [`2025-hesse-beyond-accuracy`](2025-hesse-beyond-accuracy.yaml) | comparative | Hesse et al. | 2025 |  | 4 | 4 |  |  |
| [`2025-huang-partialnet`](2025-huang-partialnet.yaml) | method | Huang et al. | 2025 | PartialNet | 6 | 6 |  |  |
| [`2025-huang-patnet`](2025-huang-patnet.yaml) | method | Huang et al. | 2025 | PATNet | 6 | 6 |  |  |
| [`2025-huo-iwin-transformer`](2025-huo-iwin-transformer.yaml) | method | Huo and Li | 2025 | Iwin | 12 | 12 |  |  |
| [`2025-jajal-vittm`](2025-jajal-vittm.yaml) | method | Jajal et al. | 2025 | ViTTM | 2 | 2 |  |  |
| [`2025-kang-convnn`](2025-kang-convnn.yaml) | method | Kang and Neto | 2025 | ConvNN | 7 | 7 |  |  |
| [`2025-khadka-coswin`](2025-khadka-coswin.yaml) | method | Khadka et al. | 2025 | CoSwin | 2 |  | 1 | 1 |
| [`2025-kim-lut`](2025-kim-lut.yaml) | method | Kim et al. | 2025 | LUT | 3 | 3 |  |  |
| [`2025-krishna-kamim`](2025-krishna-kamim.yaml) | method | Krishna and Subramanyam | 2025 | KAMIM | 5 | 5 |  |  |
| [`2025-kutscher-reorder`](2025-kutscher-reorder.yaml) | method | Kutscher et al. | 2025 | REOrder | 2 | 2 |  |  |
| [`2025-lee-seit-plus-plus`](2025-lee-seit-plus-plus.yaml) | method | Lee et al. | 2025 | SeiT++ | 5 | 5 |  |  |
| [`2025-li-dvhgnn`](2025-li-dvhgnn.yaml) | method | Li et al. | 2025 | DVHGNN | 4 | 4 |  |  |
| [`2025-li-geometry-aware-distance`](2025-li-geometry-aware-distance.yaml) | method | Li et al. | 2025 | Geometry-aware distance measure | 4 |  | 1 | 3 |
| [`2025-li-noprop`](2025-li-noprop.yaml) | method | Li et al. | 2025 | NoProp | 18 |  | 9 | 9 |
| [`2025-li-pure`](2025-li-pure.yaml) | method | Li et al. | 2025 | PURe | 10 | 3 | 7 |  |
| [`2025-liao-disentangleformer-spatial`](2025-liao-disentangleformer-spatial.yaml) | method | Liao et al. | 2025 | DisentangleFormer | 1 | 1 |  |  |
| [`2025-lou-transxnet`](2025-lou-transxnet.yaml) | method | Lou et al. | 2025 | TransXNet | 4 | 4 |  |  |
| [`2025-lv-hypernas`](2025-lv-hypernas.yaml) | method | Lv et al. | 2025 | HyperNAS | 3 | 1 | 2 |  |
| [`2025-mantzaris-hrm-study`](2025-mantzaris-hrm-study.yaml) | comparative | Mantzaris | 2025 |  | 4 |  | 2 | 2 |
| [`2025-munir-logvig`](2025-munir-logvig.yaml) | method | Munir et al. | 2025 | LogViG | 3 | 3 |  |  |
| [`2025-munir-rapidnet`](2025-munir-rapidnet.yaml) | method | Munir et al. | 2025 | RapidNet | 4 | 4 |  |  |
| [`2025-munir-vcmamba`](2025-munir-vcmamba.yaml) | method | Munir et al. | 2025 | VCMamba | 3 | 3 |  |  |
| [`2025-nauen-foraug`](2025-nauen-foraug.yaml) | method | Nauen et al. | 2025 | ForAug | 10 | 10 |  |  |
| [`2025-oh-orthogonal-residual-update`](2025-oh-orthogonal-residual-update.yaml) | method | Oh et al. | 2025 | Orthogonal Residual Update | 22 | 2 | 10 | 10 |
| [`2025-patro-spectformer`](2025-patro-spectformer.yaml) | method | Patro et al. | 2025 | SpectFormer | 11 | 11 |  |  |
| [`2025-pay-spartan`](2025-pay-spartan.yaml) | method | Pay et al. | 2025 | SpaRTAN | 4 | 4 |  |  |
| [`2025-pu-vca`](2025-pu-vca.yaml) | method | Pu et al. | 2025 | VCA | 10 | 10 |  |  |
| [`2025-qi-balance-divergence-distillation`](2025-qi-balance-divergence-distillation.yaml) | method | Qi et al. | 2025 | Balance Divergence Distillation | 13 | 2 |  | 11 |
| [`2025-rao-dnad`](2025-rao-dnad.yaml) | method | Rao et al. | 2025 | DNAD | 16 | 8 | 8 |  |
| [`2025-ren-deepmim`](2025-ren-deepmim.yaml) | method | Ren et al. | 2025 | DeepMIM | 6 | 6 |  |  |
| [`2025-riera-ode-vit`](2025-riera-ode-vit.yaml) | method | Riera et al. | 2025 | ODE-ViT | 6 |  | 3 | 3 |
| [`2025-roshtkhari-mcts-learned`](2025-roshtkhari-mcts-learned.yaml) | method | Roshtkhari et al. | 2025 | MCTS + Learned | 1 | 1 |  |  |
| [`2025-roy-eam`](2025-roy-eam.yaml) | method | Roy et al. | 2025 | Edge Attention Module (EAM) | 0 |  |  |  |
| [`2025-safder-magdrop`](2025-safder-magdrop.yaml) | method | Safder and Kim | 2025 | MAGDrop | 4 | 2 | 2 |  |
| [`2025-shaker-groupmamba`](2025-shaker-groupmamba.yaml) | method | Shaker et al. | 2025 | GroupMamba | 3 | 3 |  |  |
| [`2025-shan-anchorformer`](2025-shan-anchorformer.yaml) | method | Shan et al. | 2025 | AnchorFormer | 3 | 3 |  |  |
| [`2025-sinha-msr-cnn`](2025-sinha-msr-cnn.yaml) | method | Sinha et al. | 2025 | MSR-CNN | 20 | 8 | 6 | 6 |
| [`2025-sivakumar-cascadedvit`](2025-sivakumar-cascadedvit.yaml) | method | Sivakumar and Qureshi | 2025 | Cascaded-ViT | 4 | 4 |  |  |
| [`2025-su-msgc`](2025-su-msgc.yaml) | method | Su et al. | 2025 | MSGC | 4 | 4 |  |  |
| [`2025-wang-e-convnext`](2025-wang-e-convnext.yaml) | method | Wang et al. | 2025 | E-ConvNeXt | 3 | 3 |  |  |
| [`2025-wang-mamba-reg`](2025-wang-mamba-reg.yaml) | method | Wang et al. | 2025 | Mamba-Reg | 6 | 6 |  |  |
| [`2025-wang-patchification-scaling`](2025-wang-patchification-scaling.yaml) | comparative | Wang et al. | 2025 |  | 10 | 10 |  |  |
| [`2025-wang-scs-supcon`](2025-wang-scs-supcon.yaml) | method | Wang and Dornaika | 2025 | SCS-SupCon | 4 |  | 2 | 2 |
| [`2025-wang-topkd-top`](2025-wang-topkd-top.yaml) | method | Wang and Zhou | 2025 | TopKD | 14 | 2 |  | 12 |
| [`2025-wang-uniconvnet`](2025-wang-uniconvnet.yaml) | method | Wang and Xi | 2025 | UniConvNet | 12 | 12 |  |  |
| [`2025-wang-varcon`](2025-wang-varcon.yaml) | method | Wang et al. | 2025 | VarCon | 8 | 6 | 1 | 1 |
| [`2025-wei-vit-linearizer`](2025-wei-vit-linearizer.yaml) | method | Wei and Chellappa | 2025 | ViT-Linearizer | 2 | 2 |  |  |
| [`2025-xiao-sra`](2025-xiao-sra.yaml) | method | Xiao et al. | 2025 | SRA | 11 | 7 | 2 | 2 |
| [`2025-xie-mamba-adaptor`](2025-xie-mamba-adaptor.yaml) | method | Xie et al. | 2025 | Mamba-Adaptor | 5 | 5 |  |  |
| [`2025-xu-hcd`](2025-xu-hcd.yaml) | method | Xu et al. | 2025 | HCD | 13 | 7 |  | 6 |
| [`2025-xu-hsvit`](2025-xu-hsvit.yaml) | method | Xu et al. | 2025 | HSViT | 11 | 5 | 3 | 3 |
| [`2025-xu-ldrld`](2025-xu-ldrld.yaml) | method | Xu et al. | 2025 | LDRLD | 9 | 2 |  | 7 |
| [`2025-xu-nepa`](2025-xu-nepa.yaml) | method | Xu et al. | 2025 | NEPA | 4 | 4 |  |  |
| [`2025-xu-s2aformer`](2025-xu-s2aformer.yaml) | method | Xu et al. | 2025 | S2AFormer | 12 | 12 |  |  |
| [`2025-yang-geometric-illusion`](2025-yang-geometric-illusion.yaml) | method | Yang et al. | 2025 | Geometric illusion auxiliary task | 6 |  |  | 6 |
| [`2025-yilmaz-efficient-transformations`](2025-yilmaz-efficient-transformations.yaml) | method | Yilmaz et al. | 2025 | Signal processing transformation layers (WHT, DCT, FFT) in ResNet-50 | 9 |  |  | 9 |
| [`2025-yu-atconv`](2025-yu-atconv.yaml) | method | Yu et al. | 2025 | ATConv | 12 | 12 |  |  |
| [`2025-zhang-hcnet`](2025-zhang-hcnet.yaml) | method | Zhang and Gong | 2025 | HcNet | 3 | 3 |  |  |
| [`2025-zhang-lbmamba`](2025-zhang-lbmamba.yaml) | method | Zhang et al. | 2025 | LBMamba | 4 | 4 |  |  |
| [`2025-zhang-saevit`](2025-zhang-saevit.yaml) | method | Zhang et al. | 2025 | SAEViT | 2 | 2 |  |  |
| [`2025-zhang-ssvit`](2025-zhang-ssvit.yaml) | method | Zhang et al. | 2025 | SSViT | 10 | 10 |  |  |
| [`2025-zhang-unireplknet`](2025-zhang-unireplknet.yaml) | method | Zhang et al. | 2025 | UniRepLKNet | 10 | 10 |  |  |
| [`2025-zhang-vrm`](2025-zhang-vrm.yaml) | method | Zhang et al. | 2025 | VRM | 2 | 2 |  |  |
| [`2025-zheng-evmlp`](2025-zheng-evmlp.yaml) | method | Zheng | 2025 | evMLP | 4 | 4 |  |  |
| [`2025-zheng-iformer`](2025-zheng-iformer.yaml) | method | Zheng | 2025 | iFormer | 7 | 7 |  |  |
| [`2025-zheng-l2vit`](2025-zheng-l2vit.yaml) | method | Zheng | 2025 | L2ViT | 5 | 5 |  |  |
| [`2025-zhou-rethinking-vision`](2025-zhou-rethinking-vision.yaml) | method | Zhou et al. | 2025 | Re-parameterized ViT (D-arch-l-R) | 18 | 6 | 6 | 6 |
| [`2025-zhou-siamnas`](2025-zhou-siamnas.yaml) | method | Zhou et al. | 2025 | SiamNAS | 0 |  |  |  |
| [`2025-zhu-ckd`](2025-zhu-ckd.yaml) | method | Zhu et al. | 2025 | CKD | 13 | 2 |  | 11 |
| [`2025-zhu-fmce-net`](2025-zhu-fmce-net.yaml) | method | Zhu et al. | 2025 | FMCE-Net++ | 4 |  | 2 | 2 |
| [`2026-a-fact`](2026-a-fact.yaml) | method | A | 2026 | FAct | 1 | 1 |  |  |
| [`2026-akazan-vitrm`](2026-akazan-vitrm.yaml) | method | Akazan et al. | 2026 | ViTRM | 10 |  | 5 | 5 |
| [`2026-albool-pbn`](2026-albool-pbn.yaml) | method | Albool et al. | 2026 | PBN | 7 | 2 | 3 | 2 |
| [`2026-alharbi-dian-kd`](2026-alharbi-dian-kd.yaml) | method | Alharbi et al. | 2026 | DIAN-KD | 11 | 2 |  | 9 |
| [`2026-ameer-mfspnet`](2026-ameer-mfspnet.yaml) | method | Ameer et al. | 2026 | MFSPNet | 5 | 1 | 2 | 2 |
| [`2026-bai-aot-admm`](2026-bai-aot-admm.yaml) | method | Bai et al. | 2026 | AoT-ADMM | 2 |  | 1 | 1 |
| [`2026-bassam-treemapmix`](2026-bassam-treemapmix.yaml) | method | Bassam et al. | 2026 | TreemapMix | 8 | 4 |  | 4 |
| [`2026-berreby-canvit`](2026-berreby-canvit.yaml) | method | Berreby et al. | 2026 | CanViT | 2 | 2 |  |  |
| [`2026-bulat-revit`](2026-bulat-revit.yaml) | method | Bulat et al. | 2026 | reViT | 3 | 3 |  |  |
| [`2026-chan-hace`](2026-chan-hace.yaml) | method | Chan et al. | 2026 | HACE | 6 |  |  | 6 |
| [`2026-chauhan-failure-universality`](2026-chauhan-failure-universality.yaml) | comparative | Chauhan | 2026 |  | 0 |  |  |  |
| [`2026-christensen-ctrl-a`](2026-christensen-ctrl-a.yaml) | method | Christensen et al. | 2026 | ControlAugment (Ctrl-A) | 3 |  | 2 | 1 |
| [`2026-corti-reds`](2026-corti-reds.yaml) | method | Corti et al. | 2026 | REDS | 3 | 3 |  |  |
| [`2026-cui-gkl`](2026-cui-gkl.yaml) | method | Cui et al. | 2026 | Generalized Kullback-Leibler Divergence Loss (GKL) | 14 | 3 |  | 11 |
| [`2026-demidovich-distance-aware-muon`](2026-demidovich-distance-aware-muon.yaml) | method | Demidovich et al. | 2026 | Distance-Aware Muon | 3 |  |  | 3 |
| [`2026-ding-dct-rep`](2026-ding-dct-rep.yaml) | method | Ding et al. | 2026 | DCT-Rep | 2 | 2 |  |  |
| [`2026-fan-evt`](2026-fan-evt.yaml) | method | Fan et al. | 2026 | EVT | 7 | 7 |  |  |
| [`2026-fischer-effective-depth`](2026-fischer-effective-depth.yaml) | comparative | Fischer and Pitts | 2026 |  | 8 |  | 8 |  |
| [`2026-george-utvaa`](2026-george-utvaa.yaml) | method | George et al. | 2026 | UtVAA | 6 |  | 3 | 3 |
| [`2026-gu-iterative-llm-nas`](2026-gu-iterative-llm-nas.yaml) | method | Gu et al. | 2026 | Iterative LLM-based NAS with feedback memory | 0 |  |  |  |
| [`2026-guidez-covig`](2026-guidez-covig.yaml) | method | Guidez et al. | 2026 | CoViG | 2 | 2 |  |  |
| [`2026-guidez-ravit`](2026-guidez-ravit.yaml) | method | Guidez et al. | 2026 | RAViT | 7 | 4 | 3 |  |
| [`2026-guo-et`](2026-guo-et.yaml) | method | Guo et al. | 2026 | ET | 3 | 3 |  |  |
| [`2026-hannagan-fixed-point-curve`](2026-hannagan-fixed-point-curve.yaml) | comparative | Hannagan | 2026 |  | 0 |  |  |  |
| [`2026-hu-p2hct`](2026-hu-p2hct.yaml) | method | Hu et al. | 2026 | P2HCT | 5 | 5 |  |  |
| [`2026-islam-hiro`](2026-islam-hiro.yaml) | method | Islam et al. | 2026 | HiRo | 2 |  | 1 | 1 |
| [`2026-jeon-tas-lora`](2026-jeon-tas-lora.yaml) | method | Jeon et al. | 2026 | TAS-LoRA | 6 | 4 | 1 | 1 |
| [`2026-jiang-ar-kd`](2026-jiang-ar-kd.yaml) | method | Jiang et al. | 2026 | AR-KD | 12 | 2 |  | 10 |
| [`2026-jung-scalestate`](2026-jung-scalestate.yaml) | method | Jung et al. | 2026 | ScaleState | 2 | 2 |  |  |
| [`2026-khadka-mfil-mamba`](2026-khadka-mfil-mamba.yaml) | method | Khadka and Santosh | 2026 | MFil-Mamba | 3 | 3 |  |  |
| [`2026-khazem-msvp`](2026-khazem-msvp.yaml) | method | Khazem | 2026 | Multi-Scale Visual Prompting (MSVP) | 3 |  | 3 |  |
| [`2026-kong-tailprop`](2026-kong-tailprop.yaml) | method | Kong and Li | 2026 | TailProp | 3 | 3 |  |  |
| [`2026-kurinov-tape-ml-v3-5`](2026-kurinov-tape-ml-v3-5.yaml) | method | Kurinov and Upatov | 2026 | TAPe+ML | 2 | 2 |  |  |
| [`2026-kyuroson-tide`](2026-kyuroson-tide.yaml) | method | Kyuroson et al. | 2026 | TIDE | 5 | 2 | 1 | 2 |
| [`2027-lee-soft-mixture-of-recursions`](2027-lee-soft-mixture-of-recursions.yaml) | method | Lee and Park | 2026 | Soft Mixture-of-Recursions (SoftMoR) | 7 | 7 |  |  |
| [`2026-li-flag`](2026-li-flag.yaml) | method | Li et al. | 2026 | FLaG | 2 |  | 1 | 1 |
| [`2026-li-regla`](2026-li-regla.yaml) | method | Li et al. | 2026 | ReGLA | 8 | 8 |  |  |
| [`2026-liu-mg-darts`](2026-liu-mg-darts.yaml) | method | Liu et al. | 2026 | MG-DARTS | 7 | 3 | 2 | 2 |
| [`2026-liu-star`](2026-liu-star.yaml) | method | Liu et al. | 2026 | STAR | 2 | 2 |  |  |
| [`2026-lou-a2mamba-attention`](2026-lou-a2mamba-attention.yaml) | method | Lou et al. | 2026 | A2Mamba | 7 | 7 |  |  |
| [`2026-mishra-xray-visual`](2026-mishra-xray-visual.yaml) | method | Mishra et al. | 2026 | X-Ray Visual | 0 |  |  |  |
| [`2026-mohammed-gem-fi`](2026-mohammed-gem-fi.yaml) | method | Mohammed et al. | 2026 | GEM-FI | 1 |  | 1 |  |
| [`2026-osband-horizon-loss`](2026-osband-horizon-loss.yaml) | method | Osband | 2026 | Horizon loss | 12 | 12 |  |  |
| [`2026-patro-qit`](2026-patro-qit.yaml) | method | Patro and Agneeswaran | 2026 | QiT | 5 | 3 | 1 | 1 |
| [`2026-patro-rlpf`](2026-patro-rlpf.yaml) | method | Patro and Agneeswaran | 2026 | Riemannian-Lorentz Parameter Fusion (RLPF) | 2 | 1 | 1 |  |
| [`2026-rahman-wtconv`](2026-rahman-wtconv.yaml) | method | Rahman | 2026 | WTConv | 1 |  | 1 |  |
| [`2026-rammohan-lookthere`](2026-rammohan-lookthere.yaml) | method | Rammohan et al. | 2026 | LookThere | 0 |  |  |  |
| [`2026-raza-asd`](2026-raza-asd.yaml) | method | Raza et al. | 2026 | Anti-Shortcut Distillation (ASD) | 10 |  |  | 10 |
| [`2026-reza-mcl`](2026-reza-mcl.yaml) | method | Reza et al. | 2026 | MCL | 17 | 7 | 5 | 5 |
| [`2026-safdar-advit`](2026-safdar-advit.yaml) | method | Safdar and Saadeldin | 2026 | ADViT | 7 | 1 | 3 | 3 |
| [`2026-sanyal-klas`](2026-sanyal-klas.yaml) | method | Sanyal et al. | 2026 | KLAS | 0 |  |  |  |
| [`2026-sarode-hff`](2026-sarode-hff.yaml) | method | Sarode et al. | 2026 | Hyperspherical Forward-Forward (HFF) | 4 | 1 | 2 | 1 |
| [`2026-shi-mobilemambav2`](2026-shi-mobilemambav2.yaml) | method | Shi et al. | 2026 | MobileMambaV2 | 10 | 10 |  |  |
| [`2026-shinnick-procedural-core`](2026-shinnick-procedural-core.yaml) | method | Shinnick et al. | 2026 | Procedural Core | 2 |  |  | 2 |
| [`2026-singh-ghs`](2026-singh-ghs.yaml) | method | Singh et al. | 2026 | Gaussian-Hermite Sampling (GHS) | 5 |  | 4 | 1 |
| [`2026-song-psd`](2026-song-psd.yaml) | method | Song et al. | 2026 | PSD | 27 | 15 |  | 12 |
| [`2026-tareen-unify`](2026-tareen-unify.yaml) | method | Tareen and Yuan | 2026 | UNIFY | 12 |  | 6 | 6 |
| [`2026-usatyuk-ksse`](2026-usatyuk-ksse.yaml) | method | Usatyuk et al. | 2026 | Kohn-Sham Spectral Embedding (KSSE) | 0 |  |  |  |
| [`2026-wang-memory-as-the-backbone`](2026-wang-memory-as-the-backbone.yaml) | method | Wang et al. | 2026 | DuSAM | 2 | 2 |  |  |
| [`2026-wang-loopsight`](2026-wang-loopsight.yaml) | method | Wang et al. | 2026 | LoopSight | 0 |  |  |  |
| [`2026-wang-v-hmn`](2026-wang-v-hmn.yaml) | method | Wang et al. | 2026 | V-HMN | 3 | 1 | 1 | 1 |
| [`2026-wang-vit-5`](2026-wang-vit-5.yaml) | method | Wang et al. | 2026 | ViT-5 | 5 | 5 |  |  |
| [`2026-wei-acsan`](2026-wei-acsan.yaml) | method | Wei et al. | 2026 | ACSAN | 8 | 2 | 3 | 3 |
| [`2026-xue-moea-bus`](2026-xue-moea-bus.yaml) | method | Xue et al. | 2026 | MOEA-BUS | 12 | 4 | 4 | 4 |
| [`2026-xue-smemnas`](2026-xue-smemnas.yaml) | method | Xue et al. | 2026 | SMEMNAS | 9 | 3 | 3 | 3 |
| [`2026-yan-era`](2026-yan-era.yaml) | method | Yan et al. | 2026 | ERA | 15 | 6 |  | 9 |
| [`2026-yang-looped-convnext`](2026-yang-looped-convnext.yaml) | method | Yang et al. | 2026 | Looped ConvNeXt | 11 | 11 |  |  |
| [`2026-ye-dci`](2026-ye-dci.yaml) | method | Ye et al. | 2026 | Divide-and-Conquer Inference (DCI) | 0 |  |  |  |
| [`2026-ye-ncmi`](2026-ye-ncmi.yaml) | method | Ye et al. | 2026 | Normalized Conditional Mutual Information surrogate loss (NCMI) | 6 | 2 |  | 4 |
| [`2026-yin-equal-importance-not`](2026-yin-equal-importance-not.yaml) | method | Yin et al. | 2026 | EquiTok | 7 | 7 |  |  |
| [`2026-zhang-cas-vit`](2026-zhang-cas-vit.yaml) | method | Zhang et al. | 2026 | CAS-ViT | 8 | 8 |  |  |
| [`2026-zhang-klein`](2026-zhang-klein.yaml) | method | Zhang et al. | 2026 | Klein-HNN++ | 7 | 2 | 2 | 3 |
| [`2026-zhang-mhla`](2026-zhang-mhla.yaml) | method | Zhang et al. | 2026 | MHLA | 6 | 6 |  |  |
| [`2027-harel-when-frequency`](2027-harel-when-frequency.yaml) | comparative | Harel et al. | 2027 |  | 0 |  |  |  |

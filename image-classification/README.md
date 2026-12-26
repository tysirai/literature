# Image classification

Papers on the classification of natural images, and the results they report: 518 works (505 method papers, 12 comparative studies, 1 thesis) and 3679 values (2344 on ImageNet-1K, 638 on CIFAR-10, 697 on CIFAR-100). 504 works have values; the others are on the task and print no top-1 value on the three test sets, which their notes explain. No value is checked by a person yet.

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

1. The task has many thousands of papers, and this list is a part of it. The candidates come from a title search (9,216 hits) narrowed to papers on supervised classification with these datasets in the abstract; the most cited of each year were read, and a list of well-known papers was added. 2,121 further candidates are kept for a second pass.
2. The three test sets have no dataset card in the catalog yet, so no value is joined with a board and every `protocol_id` is empty.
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
| [`2016-murdock-blockout`](2016-murdock-blockout.yaml) | method | Murdock et al. | 2016 | Blockout (hard, learned) | 3 | 1 | 1 | 1 |
| [`2016-pan-hope`](2016-pan-hope.yaml) | method | Pan and Jiang | 2016 | HOPE | 6 |  | 3 | 3 |
| [`2016-shah-resnet-elu`](2016-shah-resnet-elu.yaml) | method | Shah et al. | 2016 | ResNet with ELU | 6 |  | 5 | 1 |
| [`2016-shang-crelu`](2016-shang-crelu.yaml) | method | Shang et al. | 2016 | CReLU | 16 | 10 | 3 | 3 |
| [`2016-simon-batch-norm-pretrained`](2016-simon-batch-norm-pretrained.yaml) | method | Simon et al. | 2016 | Pre-trained models with batch normalization | 4 | 4 |  |  |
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
| [`2018-cai-path-level-transformation`](2018-cai-path-level-transformation.yaml) | method | Cai et al. | 2018 | Path-Level Network Transformation | 10 | 2 | 8 |  |
| [`2018-cai-proxylessnas`](2018-cai-proxylessnas.yaml) | method | Cai et al. | 2018 | ProxylessNAS | 7 | 5 | 2 |  |
| [`2018-chen-a2-nets`](2018-chen-a2-nets.yaml) | method | Chen et al. | 2018 | A2-Net | 1 | 1 |  |  |
| [`2018-chen-kdfm`](2018-chen-kdfm.yaml) | method | Chen et al. | 2018 | KDFM | 6 | 1 |  | 5 |
| [`2018-cubuk-autoaugment`](2018-cubuk-autoaugment.yaml) | method | Cubuk et al. | 2018 | AutoAugment | 13 | 4 | 6 | 3 |
| [`2018-dong-dpp-net`](2018-dong-dpp-net.yaml) | method | Dong et al. | 2018 | DPP-Net | 7 | 2 | 5 |  |
| [`2018-ebrahimi-residual-study`](2018-ebrahimi-residual-study.yaml) | comparative | Ebrahimi and Abadi | 2018 |  | 0 |  |  |  |
| [`2018-furlanello-born-again-networks`](2018-furlanello-born-again-networks.yaml) | method | Furlanello et al. | 2018 | Born-Again Networks | 20 |  | 8 | 12 |
| [`2018-ghiasi-dropblock`](2018-ghiasi-dropblock.yaml) | method | Ghiasi et al. | 2018 | DropBlock | 3 | 3 |  |  |
| [`2018-han-pcn`](2018-han-pcn.yaml) | method | Han et al. | 2018 | PCN | 6 | 2 | 2 | 2 |
| [`2018-hu-gather-excite`](2018-hu-gather-excite.yaml) | method | Hu et al. | 2018 | Gather-Excite | 24 | 6 | 9 | 9 |
| [`2018-hua-cgnet`](2018-hua-cgnet.yaml) | method | Hua et al. | 2018 | CGNet (channel gating neural network) | 13 | 7 | 6 |  |
| [`2018-huang-gpipe`](2018-huang-gpipe.yaml) | method | Huang et al. | 2018 | GPipe | 3 | 1 | 1 | 1 |
| [`2018-izmailov-swa`](2018-izmailov-swa.yaml) | method | Izmailov et al. | 2018 | SWA | 28 | 6 | 11 | 11 |
| [`2018-juefei-xu-pnn`](2018-juefei-xu-pnn.yaml) | method | Juefei-Xu et al. | 2018 | PNN | 3 | 2 | 1 |  |
| [`2018-lan-one`](2018-lan-one.yaml) | method | Lan et al. | 2018 | ONE | 11 | 3 | 4 | 4 |
| [`2018-liu-darts`](2018-liu-darts.yaml) | method | Liu et al. | 2018 | DARTS | 3 | 1 | 2 |  |
| [`2018-luo-neural-architecture-optimization`](2018-luo-neural-architecture-optimization.yaml) | method | Luo et al. | 2018 | Neural Architecture Optimization | 9 | 1 | 6 | 2 |
| [`2018-ma-shufflenet-v2`](2018-ma-shufflenet-v2.yaml) | method | Ma et al. | 2018 | ShuffleNet V2 | 5 | 5 |  |  |
| [`2018-mahajan-weakly-supervised-pretraining`](2018-mahajan-weakly-supervised-pretraining.yaml) | method | Mahajan et al. | 2018 | Weakly supervised pretraining | 3 | 3 |  |  |
| [`2018-nayebi-convrnn`](2018-nayebi-convrnn.yaml) | method | Nayebi et al. | 2018 | ConvRNN | 1 | 1 |  |  |
| [`2018-pham-enas`](2018-pham-enas.yaml) | method | Pham et al. | 2018 | ENAS | 4 |  | 4 |  |
| [`2018-real-regularized-evolution`](2018-real-regularized-evolution.yaml) | method | Real et al. | 2018 | Regularized evolution | 4 | 2 | 2 |  |
| [`2018-sandler-mobilenetv2`](2018-sandler-mobilenetv2.yaml) | method | Sandler et al. | 2018 | MobileNetV2 | 2 | 2 |  |  |
| [`2018-shaw-base`](2018-shaw-base.yaml) | method | Shaw et al. | 2018 | BASE | 5 | 2 | 3 |  |
| [`2018-woo-cbam`](2018-woo-cbam.yaml) | method | Woo et al. | 2018 | CBAM | 10 | 10 |  |  |
| [`2018-wu-group-normalization`](2018-wu-group-normalization.yaml) | method | Wu and He | 2018 | Group Normalization | 1 | 1 |  |  |
| [`2018-xie-snas`](2018-xie-snas.yaml) | method | Xie et al. | 2018 | SNAS | 4 | 1 | 3 |  |
| [`2018-yang-cliquenet`](2018-yang-cliquenet.yaml) | method | Yang et al. | 2018 | CliqueNet | 24 | 6 | 9 | 9 |
| [`2018-zhang-dso-nas`](2018-zhang-dso-nas.yaml) | method | Zhang et al. | 2018 | DSO-NAS | 5 | 3 | 2 |  |
| [`2018-zhang-graph-hypernetwork`](2018-zhang-graph-hypernetwork.yaml) | method | Zhang et al. | 2018 | GHN | 3 | 1 | 2 |  |
| [`2019-asif-ekd`](2019-asif-ekd.yaml) | method | Asif et al. | 2019 | EKD | 3 |  | 2 | 1 |
| [`2019-assuncao-denser`](2019-assuncao-denser.yaml) | method | Assunção et al. | 2019 | DENSER | 4 |  | 2 | 2 |
| [`2019-bejnordi-batch-shaping`](2019-bejnordi-batch-shaping.yaml) | method | Bejnordi et al. | 2019 | Batch-Shaping | 6 | 6 |  |  |
| [`2019-bello-attention-augmentation`](2019-bello-attention-augmentation.yaml) | method | Bello et al. | 2019 | Attention Augmentation | 9 | 8 |  | 1 |
| [`2019-berman-multigrain`](2019-berman-multigrain.yaml) | method | Berman et al. | 2019 | MultiGrain | 2 | 2 |  |  |
| [`2019-cai-once-for-all`](2019-cai-once-for-all.yaml) | method | Cai et al. | 2019 | Once-for-All | 6 | 6 |  |  |
| [`2019-chen-addernet`](2019-chen-addernet.yaml) | method | Chen et al. | 2019 | AdderNet | 9 | 3 | 3 | 3 |
| [`2019-chen-fe-net`](2019-chen-fe-net.yaml) | method | Chen et al. | 2019 | FE-Net | 4 | 4 |  |  |
| [`2019-chen-octconv`](2019-chen-octconv.yaml) | method | Chen et al. | 2019 | OctConv | 12 | 12 |  |  |
| [`2019-chen-p-darts`](2019-chen-p-darts.yaml) | method | Chen et al. | 2019 | P-DARTS | 10 | 2 | 4 | 4 |
| [`2019-chu-fair-darts`](2019-chu-fair-darts.yaml) | method | Chu et al. | 2019 | Fair DARTS | 7 | 5 | 2 |  |
| [`2019-dai-chamnet`](2019-dai-chamnet.yaml) | method | Dai et al. | 2019 | ChamNet | 5 | 5 |  |  |
| [`2019-dong-setn`](2019-dong-setn.yaml) | method | Dong and Yang | 2019 | SETN | 6 | 4 | 1 | 1 |
| [`2019-elsayed-saccader`](2019-elsayed-saccader.yaml) | method | Elsayed et al. | 2019 | Saccader | 1 | 1 |  |  |
| [`2019-fang-densenas`](2019-fang-densenas.yaml) | method | Fang et al. | 2019 | DenseNAS | 7 | 7 |  |  |
| [`2019-gowda-colornet`](2019-gowda-colornet.yaml) | method | Gowda and Yuan | 2019 | ColorNet | 10 | 2 | 4 | 4 |
| [`2019-guo-single-path-one-shot`](2019-guo-single-path-one-shot.yaml) | method | Guo et al. | 2019 | Single Path One-Shot | 2 | 2 |  |  |
| [`2019-han-ghostnet`](2019-han-ghostnet.yaml) | method | Han et al. | 2019 | GhostNet | 7 | 5 | 2 |  |
| [`2019-he-bag-of-tricks`](2019-he-bag-of-tricks.yaml) | method | He et al. | 2019 | Bag of Tricks | 3 | 3 |  |  |
| [`2019-he-mgnet`](2019-he-mgnet.yaml) | method | He and Xu | 2019 | MgNet | 8 |  | 4 | 4 |
| [`2019-henaff-cpc-v2`](2019-henaff-cpc-v2.yaml) | method | Hénaff et al. | 2019 | CPC v2 | 1 | 1 |  |  |
| [`2019-howard-mobilenetv3`](2019-howard-mobilenetv3.yaml) | method | Howard et al. | 2019 | MobileNetV3 | 4 | 4 |  |  |
| [`2019-inoue-multi-sample-dropout`](2019-inoue-multi-sample-dropout.yaml) | method | Inoue | 2019 | Multi-sample dropout | 5 | 1 | 2 | 2 |
| [`2019-jin-rco`](2019-jin-rco.yaml) | method | Jin et al. | 2019 | RCO | 2 | 1 |  | 1 |
| [`2019-kolesnikov-big-transfer`](2019-kolesnikov-big-transfer.yaml) | method | Kolesnikov et al. | 2019 | Big Transfer (BiT) | 9 | 3 | 3 | 3 |
| [`2019-li-dna`](2019-li-dna.yaml) | method | Li et al. | 2019 | DNA | 7 | 5 | 1 | 1 |
| [`2019-li-improved-techniques`](2019-li-improved-techniques.yaml) | method | Li et al. | 2019 | Improved techniques | 7 |  |  | 7 |
| [`2019-li-sge`](2019-li-sge.yaml) | method | Li et al. | 2019 | SGE | 2 | 2 |  |  |
| [`2019-li-sknet`](2019-li-sknet.yaml) | method | Li et al. | 2019 | SKNet | 9 | 7 | 1 | 1 |
| [`2019-lim-fast-autoaugment`](2019-lim-fast-autoaugment.yaml) | method | Lim et al. | 2019 | Fast AutoAugment | 12 | 2 | 6 | 4 |
| [`2019-liu-bad-global`](2019-liu-bad-global.yaml) | comparative | Liu et al. | 2019 |  | 8 |  | 8 |  |
| [`2019-mehta-espnetv2`](2019-mehta-espnetv2.yaml) | method | Mehta et al. | 2019 | ESPNetv2 | 2 | 2 |  |  |
| [`2019-misra-mish`](2019-misra-mish.yaml) | method | Misra | 2019 | Mish | 20 | 8 | 12 |  |
| [`2019-muller-label-smoothing`](2019-muller-label-smoothing.yaml) | comparative | Müller et al. | 2019 |  | 0 |  |  |  |
| [`2019-nayman-xnas`](2019-nayman-xnas.yaml) | method | Nayman et al. | 2019 | XNAS | 5 | 1 | 3 | 1 |
| [`2019-peng-cckd`](2019-peng-cckd.yaml) | method | Peng et al. | 2019 | CCKD | 3 | 1 |  | 2 |
| [`2019-ramachandran-stand-alone-self-attention`](2019-ramachandran-stand-alone-self-attention.yaml) | method | Ramachandran et al. | 2019 | Stand-Alone Self-Attention | 6 | 6 |  |  |
| [`2019-stamoulis-single-path-nas`](2019-stamoulis-single-path-nas.yaml) | method | Stamoulis et al. | 2019 | Single-Path NAS | 1 | 1 |  |  |
| [`2019-sun-fishnet`](2019-sun-fishnet.yaml) | method | Sun et al. | 2019 | FishNet | 2 | 2 |  |  |
| [`2019-tan-efficientnet`](2019-tan-efficientnet.yaml) | method | Tan and Le | 2019 | EfficientNet | 12 | 8 | 2 | 2 |
| [`2019-tan-mixconv`](2019-tan-mixconv.yaml) | method | Tan and Le | 2019 | MixConv | 3 | 3 |  |  |
| [`2019-tan-mnasnet`](2019-tan-mnasnet.yaml) | method | Tan et al. | 2019 | MnasNet | 3 | 3 |  |  |
| [`2019-tian-crd`](2019-tian-crd.yaml) | method | Tian et al. | 2019 | CRD | 8 | 1 |  | 7 |
| [`2019-touvron-train-test-resolution-adaptation`](2019-touvron-train-test-resolution-adaptation.yaml) | method | Touvron et al. | 2019 | Train-test resolution adaptation | 6 | 6 |  |  |
| [`2019-wang-eca-net`](2019-wang-eca-net.yaml) | method | Wang et al. | 2019 | ECA-Net | 6 | 6 |  |  |
| [`2019-wang-elastic`](2019-wang-elastic.yaml) | method | Wang et al. | 2019 | ELASTIC | 7 | 7 |  |  |
| [`2019-wang-hrnet`](2019-wang-hrnet.yaml) | method | Wang et al. | 2019 | HRNet | 6 | 6 |  |  |
| [`2019-wang-icasc`](2019-wang-icasc.yaml) | method | Wang et al. | 2019 | ICASC | 3 | 2 |  | 1 |
| [`2019-wen-dtd-ka`](2019-wen-dtd-ka.yaml) | method | Wen et al. | 2019 | DTD-KA | 3 |  |  | 3 |
| [`2019-wortsman-dnw`](2019-wortsman-dnw.yaml) | method | Wortsman et al. | 2019 | DNW | 9 | 5 | 4 |  |
| [`2019-wu-fbnet`](2019-wu-fbnet.yaml) | method | Wu et al. | 2019 | FBNet | 9 | 9 |  |  |
| [`2019-xie-noisy-student`](2019-xie-noisy-student.yaml) | method | Xie et al. | 2019 | Noisy Student Training | 1 | 1 |  |  |
| [`2019-xu-pc-darts`](2019-xu-pc-darts.yaml) | method | Xu et al. | 2019 | PC-DARTS | 3 | 2 | 1 |  |
| [`2019-yang-cars`](2019-yang-cars.yaml) | method | Yang et al. | 2019 | CARS | 18 | 9 | 9 |  |
| [`2019-yang-condconv`](2019-yang-condconv.yaml) | method | Yang et al. | 2019 | CondConv | 6 | 6 |  |  |
| [`2019-yuan-tf-kd`](2019-yuan-tf-kd.yaml) | method | Yuan et al. | 2019 | Tf-KD | 18 | 8 |  | 10 |
| [`2019-yun-cutmix`](2019-yun-cutmix.yaml) | method | Yun et al. | 2019 | CutMix | 7 | 3 | 1 | 3 |
| [`2019-zheng-mdenas`](2019-zheng-mdenas.yaml) | method | Zheng et al. | 2019 | MdeNAS | 4 | 3 | 1 |  |
| [`2020-alom-irrcnn`](2020-alom-irrcnn.yaml) | method | Alom et al. | 2020 | IRRCNN | 9 |  | 4 | 5 |
| [`2020-bai-mdeq`](2020-bai-mdeq.yaml) | method | Bai et al. | 2020 | MDEQ | 5 | 3 | 2 |  |
| [`2020-bender-tunas`](2020-bender-tunas.yaml) | method | Bender et al. | 2020 | TuNAS | 4 | 4 |  |  |
| [`2020-chen-drnas`](2020-chen-drnas.yaml) | method | Chen et al. | 2020 | DrNAS | 2 | 1 | 1 |  |
| [`2020-chen-dy-cnn`](2020-chen-dy-cnn.yaml) | method | Chen et al. | 2020 | DY-CNN | 7 | 7 |  |  |
| [`2020-chen-dy-relu`](2020-chen-dy-relu.yaml) | method | Chen et al. | 2020 | DY-ReLU | 10 | 10 |  |  |
| [`2020-cubuk-randaugment`](2020-cubuk-randaugment.yaml) | method | Cubuk et al. | 2020 | RandAugment | 9 | 3 | 4 | 2 |
| [`2020-dabouei-supermix`](2020-dabouei-supermix.yaml) | method | Dabouei et al. | 2020 | SuperMix | 10 | 4 |  | 6 |
| [`2020-dai-nars`](2020-dai-nars.yaml) | method | Dai et al. | 2020 | NARS | 12 | 12 |  |  |
| [`2020-daquan-mobilenext`](2020-daquan-mobilenext.yaml) | method | Daquan et al. | 2020 | MobileNeXt | 7 | 7 |  |  |
| [`2020-dosovitskiy-vit`](2020-dosovitskiy-vit.yaml) | method | Dosovitskiy et al. | 2020 | ViT | 9 | 3 | 3 | 3 |
| [`2020-duta-pyconv`](2020-duta-pyconv.yaml) | method | Duta et al. | 2020 | PyConv | 6 | 6 |  |  |
| [`2020-foret-sam`](2020-foret-sam.yaml) | method | Foret et al. | 2020 | SAM | 11 | 3 | 4 | 4 |
| [`2020-han-tinynet`](2020-han-tinynet.yaml) | method | Han et al. | 2020 | TinyNet | 6 | 6 |  |  |
| [`2020-hu-dsnas`](2020-hu-dsnas.yaml) | method | Hu et al. | 2020 | DSNAS | 1 | 1 |  |  |
| [`2020-khosla-supcon`](2020-khosla-supcon.yaml) | method | Khosla et al. | 2020 | SupCon | 5 | 3 | 1 | 1 |
| [`2020-li-gaea`](2020-li-gaea.yaml) | method | Li et al. | 2020 | GAEA | 3 | 2 | 1 |  |
| [`2020-lu-nat`](2020-lu-nat.yaml) | method | Lu et al. | 2020 | NAT | 4 | 4 |  |  |
| [`2020-lu-nsganetv2`](2020-lu-nsganetv2.yaml) | method | Lu et al. | 2020 | NSGANetV2 | 4 | 4 |  |  |
| [`2020-neyshabur-beta-lasso`](2020-neyshabur-beta-lasso.yaml) | method | Neyshabur | 2020 | β-lasso | 2 |  | 1 | 1 |
| [`2020-radosavovic-regnet`](2020-radosavovic-regnet.yaml) | method | Radosavovic et al. | 2020 | RegNet | 12 | 12 |  |  |
| [`2020-saini-ulsam`](2020-saini-ulsam.yaml) | method | Saini et al. | 2020 | ULSAM | 4 | 4 |  |  |
| [`2020-shen-meal-v2`](2020-shen-meal-v2.yaml) | method | Shen and Savvides | 2020 | MEAL V2 | 7 | 7 |  |  |
| [`2020-singh-frn`](2020-singh-frn.yaml) | method | Singh and Krishnan | 2020 | FRN | 3 | 3 |  |  |
| [`2020-touvron-deit`](2020-touvron-deit.yaml) | method | Touvron et al. | 2020 | DeiT | 21 | 12 | 5 | 4 |
| [`2020-touvron-fixefficientnet`](2020-touvron-fixefficientnet.yaml) | method | Touvron et al. | 2020 | FixEfficientNet | 10 | 10 |  |  |
| [`2020-wan-nbdt`](2020-wan-nbdt.yaml) | method | Wan et al. | 2020 | NBDT | 6 | 2 | 2 | 2 |
| [`2020-wang-alphax`](2020-wang-alphax.yaml) | method | Wang et al. | 2020 | AlphaX | 4 | 1 | 3 |  |
| [`2020-wang-gfnet`](2020-wang-gfnet.yaml) | method | Wang et al. | 2020 | GFNet | 0 |  |  |  |
| [`2020-wei-autoaugment-knowledge-distillation`](2020-wei-autoaugment-knowledge-distillation.yaml) | method | Wei et al. | 2020 | AutoAugment with knowledge distillation | 13 | 5 | 5 | 3 |
| [`2020-wu-pcl`](2020-wu-pcl.yaml) | method | Wu and Gong | 2020 | PCL | 13 | 1 | 6 | 6 |
| [`2020-wu-visual-transformer`](2020-wu-visual-transformer.yaml) | method | Wu et al. | 2020 | Visual Transformer | 6 | 6 |  |  |
| [`2020-xu-learning-in-the-frequency-domain`](2020-xu-learning-in-the-frequency-domain.yaml) | method | Xu et al. | 2020 | Learning in the Frequency Domain | 12 | 12 |  |  |
| [`2020-xu-sskd`](2020-xu-sskd.yaml) | method | Xu et al. | 2020 | SSKD | 12 | 1 |  | 11 |
| [`2020-yang-ista-nas`](2020-yang-ista-nas.yaml) | method | Yang et al. | 2020 | ISTA-NAS | 4 | 2 | 2 |  |
| [`2020-yang-mutualnet`](2020-yang-mutualnet.yaml) | method | Yang et al. | 2020 | MutualNet | 5 | 3 | 1 | 1 |
| [`2020-you-greedynas`](2020-you-greedynas.yaml) | method | You et al. | 2020 | GreedyNAS | 5 | 5 |  |  |
| [`2020-yu-bignas`](2020-yu-bignas.yaml) | method | Yu et al. | 2020 | BigNAS | 4 | 4 |  |  |
| [`2020-zhang-dynet`](2020-zhang-dynet.yaml) | method | Zhang et al. | 2020 | DyNet | 6 | 6 |  |  |
| [`2020-zhang-resnest`](2020-zhang-resnest.yaml) | method | Zhang et al. | 2020 | ResNeSt | 3 | 3 |  |  |
| [`2020-zhou-channel-distillation`](2020-zhou-channel-distillation.yaml) | method | Zhou et al. | 2020 | Channel Distillation | 2 | 1 |  | 1 |
| [`2020-zhuang-adabelief`](2020-zhuang-adabelief.yaml) | method | Zhuang et al. | 2020 | AdaBelief | 1 | 1 |  |  |
| [`2021-alom-ircnn`](2021-alom-ircnn.yaml) | method | Alom et al. | 2021 | IRCNN | 8 |  | 4 | 4 |
| [`2021-bai-jacobian-regularization`](2021-bai-jacobian-regularization.yaml) | method | Bai et al. | 2021 | Jacobian regularization | 3 | 2 | 1 |  |
| [`2021-bao-beit`](2021-bao-beit.yaml) | method | Bao et al. | 2021 | BEiT | 9 | 9 |  |  |
| [`2021-bello-resnet-rs`](2021-bello-resnet-rs.yaml) | method | Bello et al. | 2021 | ResNet-RS | 11 | 11 |  |  |
| [`2021-brock-nfnet`](2021-brock-nfnet.yaml) | method | Brock et al. | 2021 | NFNet | 8 | 8 |  |  |
| [`2021-chen-autoformer`](2021-chen-autoformer.yaml) | method | Chen et al. | 2021 | AutoFormer | 6 | 4 | 1 | 1 |
| [`2021-chen-cyclemlp`](2021-chen-cyclemlp.yaml) | method | Chen et al. | 2021 | CycleMLP | 10 | 10 |  |  |
| [`2021-chen-dpt`](2021-chen-dpt.yaml) | method | Chen et al. | 2021 | DPT | 3 | 3 |  |  |
| [`2021-chen-drconv`](2021-chen-drconv.yaml) | method | Chen et al. | 2021 | DRConv | 8 | 8 |  |  |
| [`2021-chen-glit`](2021-chen-glit.yaml) | method | Chen et al. | 2021 | GLiT | 3 | 3 |  |  |
| [`2021-chen-when-vision`](2021-chen-when-vision.yaml) | comparative | Chen et al. | 2021 |  | 12 | 12 |  |  |
| [`2021-chu-twins`](2021-chu-twins.yaml) | method | Chu et al. | 2021 | Twins | 6 | 6 |  |  |
| [`2021-cui-paco`](2021-cui-paco.yaml) | method | Cui et al. | 2021 | PaCo | 5 | 4 |  | 1 |
| [`2021-dai-coatnet`](2021-dai-coatnet.yaml) | method | Dai et al. | 2021 | CoAtNet | 12 | 12 |  |  |
| [`2021-ding-diverse-branch-block`](2021-ding-diverse-branch-block.yaml) | method | Ding et al. | 2021 | Diverse Branch Block | 6 | 4 | 1 | 1 |
| [`2021-ding-repvgg`](2021-ding-repvgg.yaml) | method | Ding et al. | 2021 | RepVGG | 12 | 12 |  |  |
| [`2021-dong-peco`](2021-dong-peco.yaml) | method | Dong et al. | 2021 | PeCo | 5 | 5 |  |  |
| [`2021-el-nouby-xcit`](2021-el-nouby-xcit.yaml) | method | El-Nouby et al. | 2021 | XCiT | 12 | 12 |  |  |
| [`2021-fan-mvit`](2021-fan-mvit.yaml) | method | Fan et al. | 2021 | MViT | 5 | 5 |  |  |
| [`2021-gao-res2net`](2021-gao-res2net.yaml) | method | Gao et al. | 2021 | Res2Net | 16 | 10 |  | 6 |
| [`2021-goyal-parnet`](2021-goyal-parnet.yaml) | method | Goyal et al. | 2021 | ParNet | 11 | 5 | 3 | 3 |
| [`2021-graham-levit`](2021-graham-levit.yaml) | method | Graham et al. | 2021 | LeViT | 5 | 5 |  |  |
| [`2021-han-dwnet`](2021-han-dwnet.yaml) | method | Han et al. | 2021 | DWNet | 9 | 9 |  |  |
| [`2021-han-tnt`](2021-han-tnt.yaml) | method | Han et al. | 2021 | TNT | 9 | 5 | 2 | 2 |
| [`2021-hassani-cct`](2021-hassani-cct.yaml) | method | Hassani et al. | 2021 | Compact Convolutional Transformers | 12 | 2 | 5 | 5 |
| [`2021-he-mae`](2021-he-mae.yaml) | method | He et al. | 2021 | MAE | 4 | 4 |  |  |
| [`2021-heo-pit`](2021-heo-pit.yaml) | method | Heo et al. | 2021 | PiT | 8 | 8 |  |  |
| [`2021-jiang-token-labeling`](2021-jiang-token-labeling.yaml) | method | Jiang et al. | 2021 | Token labeling | 9 | 9 |  |  |
| [`2021-lee-spt-lsa`](2021-lee-spt-lsa.yaml) | method | Lee et al. | 2021 | SPT and LSA | 17 | 3 | 7 | 7 |
| [`2021-li-bossnas`](2021-li-bossnas.yaml) | method | Li et al. | 2021 | BossNAS | 7 | 7 |  |  |
| [`2021-li-involution`](2021-li-involution.yaml) | method | Li et al. | 2021 | Involution | 5 | 5 |  |  |
| [`2021-li-micronet`](2021-li-micronet.yaml) | method | Li et al. | 2021 | MicroNet | 7 | 7 |  |  |
| [`2021-li-reskd`](2021-li-reskd.yaml) | method | Li et al. | 2021 | ResKD | 3 | 1 | 1 | 1 |
| [`2021-lian-as-mlp`](2021-lian-as-mlp.yaml) | method | Lian et al. | 2021 | AS-MLP | 4 | 4 |  |  |
| [`2021-liu-gmlp`](2021-liu-gmlp.yaml) | method | Liu et al. | 2021 | gMLP | 3 | 3 |  |  |
| [`2021-liu-ickd-c`](2021-liu-ickd-c.yaml) | method | Liu et al. | 2021 | ICKD-C | 8 | 1 |  | 7 |
| [`2021-liu-swin`](2021-liu-swin.yaml) | method | Liu et al. | 2021 | Swin Transformer | 7 | 7 |  |  |
| [`2021-lu-soft`](2021-lu-soft.yaml) | method | Lu et al. | 2021 | SOFT | 5 | 5 |  |  |
| [`2021-ma-meta-acon`](2021-ma-meta-acon.yaml) | method | Ma et al. | 2021 | meta-ACON | 10 | 10 |  |  |
| [`2021-mehta-mobilevit`](2021-mehta-mobilevit.yaml) | method | Mehta and Rastegari | 2021 | MobileViT | 2 | 2 |  |  |
| [`2021-melas-kyriazi-ff-only`](2021-melas-kyriazi-ff-only.yaml) | method | Melas-Kyriazi | 2021 | FF Only | 3 | 3 |  |  |
| [`2021-muller-trivialaugment`](2021-muller-trivialaugment.yaml) | method | Müller and Hutter | 2021 | TrivialAugment | 8 | 1 | 4 | 3 |
| [`2021-pan-hvt`](2021-pan-hvt.yaml) | method | Pan et al. | 2021 | HVT | 3 | 3 |  |  |
| [`2021-pham-meta-pseudo-labels`](2021-pham-meta-pseudo-labels.yaml) | method | Pham et al. | 2021 | Meta Pseudo Labels | 3 | 3 |  |  |
| [`2021-rao-dynamicvit`](2021-rao-dynamicvit.yaml) | method | Rao et al. | 2021 | DynamicViT | 10 | 10 |  |  |
| [`2021-rao-gfnet`](2021-rao-gfnet.yaml) | method | Rao et al. | 2021 | GFNet | 14 | 10 | 2 | 2 |
| [`2021-ridnik-tresnet`](2021-ridnik-tresnet.yaml) | method | Ridnik et al. | 2021 | TResNet | 8 | 6 | 1 | 1 |
| [`2021-riquelme-v-moe`](2021-riquelme-v-moe.yaml) | method | Riquelme et al. | 2021 | V-MoE | 4 | 4 |  |  |
| [`2021-srinivas-botnet`](2021-srinivas-botnet.yaml) | method | Srinivas et al. | 2021 | BoTNet | 5 | 5 |  |  |
| [`2021-steiner-augreg`](2021-steiner-augreg.yaml) | comparative | Steiner et al. | 2021 |  | 9 | 9 |  |  |
| [`2021-tan-efficientnetv2`](2021-tan-efficientnetv2.yaml) | method | Tan and Le | 2021 | EfficientNetV2 | 13 | 7 | 3 | 3 |
| [`2021-tang-smlpnet`](2021-tang-smlpnet.yaml) | method | Tang et al. | 2021 | sMLPNet | 4 | 4 |  |  |
| [`2021-tolstikhin-mlp-mixer`](2021-tolstikhin-mlp-mixer.yaml) | method | Tolstikhin et al. | 2021 | MLP-Mixer | 12 | 12 |  |  |
| [`2021-touvron-cait`](2021-touvron-cait.yaml) | method | Touvron et al. | 2021 | CaiT | 16 | 8 | 4 | 4 |
| [`2021-vaswani-halonet`](2021-vaswani-halonet.yaml) | method | Vaswani et al. | 2021 | HaloNet | 7 | 7 |  |  |
| [`2021-wang-attentivenas`](2021-wang-attentivenas.yaml) | method | Wang et al. | 2021 | AttentiveNAS | 7 | 7 |  |  |
| [`2021-wang-pvt-v2`](2021-wang-pvt-v2.yaml) | method | Wang et al. | 2021 | PVT v2 | 7 | 7 |  |  |
| [`2021-wang-pvt`](2021-wang-pvt.yaml) | method | Wang et al. | 2021 | PVT | 4 | 4 |  |  |
| [`2021-wightman-resnet-strikes-back`](2021-wightman-resnet-strikes-back.yaml) | method | Wightman et al. | 2021 | ResNet strikes back | 3 | 3 |  |  |
| [`2021-wu-cvt`](2021-wu-cvt.yaml) | method | Wu et al. | 2021 | CvT | 14 | 8 | 3 | 3 |
| [`2021-wu-irpe`](2021-wu-irpe.yaml) | method | Wu et al. | 2021 | iRPE | 6 | 6 |  |  |
| [`2021-xiao-vitc`](2021-xiao-vitc.yaml) | method | Xiao et al. | 2021 | ViTC | 9 | 9 |  |  |
| [`2021-xu-evo-vit`](2021-xu-evo-vit.yaml) | method | Xu et al. | 2021 | Evo-ViT | 11 | 11 |  |  |
| [`2021-yan-contnet`](2021-yan-contnet.yaml) | method | Yan et al. | 2021 | ConTNet | 7 | 7 |  |  |
| [`2021-yang-focal-transformer`](2021-yang-focal-transformer.yaml) | method | Yang et al. | 2021 | Focal Transformer | 3 | 3 |  |  |
| [`2021-yang-hsakd`](2021-yang-hsakd.yaml) | method | Yang et al. | 2021 | HSAKD | 9 | 1 |  | 8 |
| [`2021-yuan-t2t-vit`](2021-yuan-t2t-vit.yaml) | method | Yuan et al. | 2021 | T2T-ViT | 15 | 11 | 2 | 2 |
| [`2021-yue-ps-vit`](2021-yue-ps-vit.yaml) | method | Yue et al. | 2021 | PS-ViT | 6 | 4 | 1 | 1 |
| [`2021-zhang-sa-net`](2021-zhang-sa-net.yaml) | method | Zhang and Yang | 2021 | SA-Net | 2 | 2 |  |  |
| [`2021-zhou-deepvit`](2021-zhou-deepvit.yaml) | method | Zhou et al. | 2021 | DeepViT | 8 | 8 |  |  |
| [`2021-zhou-ibot`](2021-zhou-ibot.yaml) | method | Zhou et al. | 2021 | iBOT | 6 | 6 |  |  |
| [`2022-beyer-better-plain-vit`](2022-beyer-better-plain-vit.yaml) | method | Beyer et al. | 2022 | Better plain ViT baselines | 3 | 3 |  |  |
| [`2022-beyer-funmatch`](2022-beyer-funmatch.yaml) | method | Beyer et al. | 2022 | FunMatch | 5 | 5 |  |  |
| [`2022-bingham-pangaea`](2022-bingham-pangaea.yaml) | method | Bingham and Miikkulainen | 2022 | PANGAEA | 7 |  | 1 | 6 |
| [`2022-cai-revcol`](2022-cai-revcol.yaml) | method | Cai et al. | 2022 | RevCol | 12 | 12 |  |  |
| [`2022-chen-dearkd`](2022-chen-dearkd.yaml) | method | Chen et al. | 2022 | DearKD | 12 | 6 | 3 | 3 |
| [`2022-chen-mobile-former`](2022-chen-mobile-former.yaml) | method | Chen et al. | 2022 | Mobile-Former | 7 | 7 |  |  |
| [`2022-chen-sdae`](2022-chen-sdae.yaml) | method | Chen et al. | 2022 | SdAE | 3 | 3 |  |  |
| [`2022-dao-monarch`](2022-dao-monarch.yaml) | method | Dao et al. | 2022 | Monarch | 4 | 4 |  |  |
| [`2022-dascoli-convit`](2022-dascoli-convit.yaml) | method | d’Ascoli et al. | 2022 | ConViT | 7 | 7 |  |  |
| [`2022-ding-davit`](2022-ding-davit.yaml) | method | Ding et al. | 2022 | DaViT | 7 | 7 |  |  |
| [`2022-ding-replknet`](2022-ding-replknet.yaml) | method | Ding et al. | 2022 | RepLKNet | 6 | 6 |  |  |
| [`2022-dong-bootmae`](2022-dong-bootmae.yaml) | method | Dong et al. | 2022 | BootMAE | 4 | 4 |  |  |
| [`2022-dong-cswin-transformer`](2022-dong-cswin-transformer.yaml) | method | Dong et al. | 2022 | CSWin Transformer | 8 | 8 |  |  |
| [`2022-fang-eva`](2022-fang-eva.yaml) | method | Fang et al. | 2022 | EVA | 2 | 2 |  |  |
| [`2022-fayyaz-ats`](2022-fayyaz-ats.yaml) | method | Fayyaz et al. | 2022 | ATS | 7 | 7 |  |  |
| [`2022-gani-low-resolution-view-prediction`](2022-gani-low-resolution-view-prediction.yaml) | method | Gani et al. | 2022 | Low-resolution View Prediction | 8 |  | 4 | 4 |
| [`2022-gao-convmae`](2022-gao-convmae.yaml) | method | Gao et al. | 2022 | ConvMAE | 1 | 1 |  |  |
| [`2022-guo-cmt`](2022-guo-cmt.yaml) | method | Guo et al. | 2022 | CMT | 5 | 5 |  |  |
| [`2022-guo-hire-mlp`](2022-guo-hire-mlp.yaml) | method | Guo et al. | 2022 | Hire-MLP | 4 | 4 |  |  |
| [`2022-huang-greenmim`](2022-huang-greenmim.yaml) | method | Huang et al. | 2022 | GreenMIM | 3 | 3 |  |  |
| [`2022-huang-lightvit`](2022-huang-lightvit.yaml) | method | Huang et al. | 2022 | LightViT | 3 | 3 |  |  |
| [`2022-huang-stvit`](2022-huang-stvit.yaml) | method | Huang et al. | 2022 | STViT | 6 | 6 |  |  |
| [`2022-lee-mpvit`](2022-lee-mpvit.yaml) | method | Lee et al. | 2022 | MPViT | 4 | 4 |  |  |
| [`2022-li-efficientformer`](2022-li-efficientformer.yaml) | method | Li et al. | 2022 | EfficientFormer | 4 | 4 |  |  |
| [`2022-li-mvitv2`](2022-li-mvitv2.yaml) | method | Li et al. | 2022 | MViTv2 | 11 | 11 |  |  |
| [`2022-li-odconv`](2022-li-odconv.yaml) | method | Li et al. | 2022 | ODConv | 12 | 12 |  |  |
| [`2022-li-uniformer`](2022-li-uniformer.yaml) | method | Li et al. | 2022 | UniFormer | 11 | 11 |  |  |
| [`2022-liang-evit`](2022-liang-evit.yaml) | method | Liang et al. | 2022 | EViT | 12 | 12 |  |  |
| [`2022-lin-tat`](2022-lin-tat.yaml) | method | Lin et al. | 2022 | TaT | 9 | 2 |  | 7 |
| [`2022-liu-convnext`](2022-liu-convnext.yaml) | method | Liu et al. | 2022 | ConvNeXt | 12 | 12 |  |  |
| [`2022-liu-slak`](2022-liu-slak.yaml) | method | Liu et al. | 2022 | SLaK | 4 | 4 |  |  |
| [`2022-liu-swin-transformer-v2`](2022-liu-swin-transformer-v2.yaml) | method | Liu et al. | 2022 | Swin Transformer V2 | 3 | 3 |  |  |
| [`2022-liu-tokenmix`](2022-liu-tokenmix.yaml) | method | Liu et al. | 2022 | TokenMix | 6 | 6 |  |  |
| [`2022-maaz-edgenext`](2022-maaz-edgenext.yaml) | method | Maaz et al. | 2022 | EdgeNeXt | 7 | 7 |  |  |
| [`2022-mehta-mobilevitv2`](2022-mehta-mobilevitv2.yaml) | method | Mehta and Rastegari | 2022 | MobileViTv2 | 6 | 6 |  |  |
| [`2022-meng-adavit`](2022-meng-adavit.yaml) | method | Meng et al. | 2022 | AdaViT | 1 | 1 |  |  |
| [`2022-peng-beitv2`](2022-peng-beitv2.yaml) | method | Peng et al. | 2022 | BEiT v2 | 8 | 8 |  |  |
| [`2022-qiu-dpk`](2022-qiu-dpk.yaml) | method | Qiu et al. | 2022 | DPK | 8 | 2 |  | 6 |
| [`2022-si-iformer`](2022-si-iformer.yaml) | method | Si et al. | 2022 | iFormer | 6 | 6 |  |  |
| [`2022-tang-ghostnetv2`](2022-tang-ghostnetv2.yaml) | method | Tang et al. | 2022 | GhostNetV2 | 3 | 3 |  |  |
| [`2022-tang-quadtree`](2022-tang-quadtree.yaml) | method | Tang et al. | 2022 | QuadTree Attention | 6 | 6 |  |  |
| [`2022-tatsunami-sequencer`](2022-tatsunami-sequencer.yaml) | method | Tatsunami and Taki | 2022 | Sequencer | 4 | 4 |  |  |
| [`2022-touvron-deit-iii`](2022-touvron-deit-iii.yaml) | method | Touvron et al. | 2022 | DeiT III | 12 | 12 |  |  |
| [`2022-touvron-three-things`](2022-touvron-three-things.yaml) | comparative | Touvron et al. | 2022 |  | 8 | 8 |  |  |
| [`2022-trockman-convmixer`](2022-trockman-convmixer.yaml) | method | Trockman and Kolter | 2022 | ConvMixer | 2 | 2 |  |  |
| [`2022-tu-maxvit`](2022-tu-maxvit.yaml) | method | Tu et al. | 2022 | MaxViT | 12 | 12 |  |  |
| [`2022-wadekar-mobilevitv3`](2022-wadekar-mobilevitv3.yaml) | method | Wadekar and Chaurasia | 2022 | MobileViTv3 | 12 | 12 |  |  |
| [`2022-wang-beit-3`](2022-wang-beit-3.yaml) | method | Wang et al. | 2022 | BEIT-3 | 1 | 1 |  |  |
| [`2022-wang-dnc`](2022-wang-dnc.yaml) | method | Wang et al. | 2022 | Deep Nearest Centroids (DNC) | 12 | 7 | 3 | 2 |
| [`2022-wei-feature-distillation`](2022-wei-feature-distillation.yaml) | method | Wei et al. | 2022 | Feature distillation | 7 | 7 |  |  |
| [`2022-wei-mvp`](2022-wei-mvp.yaml) | method | Wei et al. | 2022 | MVP | 2 | 2 |  |  |
| [`2022-wortsman-model-soups`](2022-wortsman-model-soups.yaml) | method | Wortsman et al. | 2022 | Model soups | 2 | 2 |  |  |
| [`2022-wu-tinyvit`](2022-wu-tinyvit.yaml) | method | Wu et al. | 2022 | TinyViT | 8 | 8 |  |  |
| [`2022-xie-simmim`](2022-xie-simmim.yaml) | method | Xie et al. | 2022 | SimMIM | 6 | 6 |  |  |
| [`2022-yang-dery`](2022-yang-dery.yaml) | method | Yang et al. | 2022 | Deep Model Reassembly (DeRy) | 13 | 13 |  |  |
| [`2022-yang-focalnet`](2022-yang-focalnet.yaml) | method | Yang et al. | 2022 | FocalNet | 10 | 10 |  |  |
| [`2022-yang-moat`](2022-yang-moat.yaml) | method | Yang et al. | 2022 | MOAT | 12 | 12 |  |  |
| [`2022-yu-coca`](2022-yu-coca.yaml) | method | Yu et al. | 2022 | CoCa | 1 | 1 |  |  |
| [`2022-yu-metaformer-baselines`](2022-yu-metaformer-baselines.yaml) | method | Yu et al. | 2022 | MetaFormer baselines | 8 | 8 |  |  |
| [`2022-yu-poolformer`](2022-yu-poolformer.yaml) | method | Yu et al. | 2022 | PoolFormer | 5 | 5 |  |  |
| [`2022-yuan-volo`](2022-yuan-volo.yaml) | method | Yuan et al. | 2022 | VOLO | 11 | 11 |  |  |
| [`2022-zhai-vit-g14`](2022-zhai-vit-g14.yaml) | method | Zhai et al. | 2022 | ViT-G/14 | 1 | 1 |  |  |
| [`2022-zhang-parc`](2022-zhang-parc.yaml) | method | Zhang et al. | 2022 | ParC-Net | 4 | 4 |  |  |
| [`2022-zhang-vsa`](2022-zhang-vsa.yaml) | method | Zhang et al. | 2022 | VSA | 10 | 10 |  |  |
| [`2022-zhao-dkd`](2022-zhao-dkd.yaml) | method | Zhao et al. | 2022 | DKD | 13 | 2 |  | 11 |
| [`2022-zhao-wa-cnn`](2022-zhao-wa-cnn.yaml) | method | Zhao et al. | 2022 | WA-CNN | 10 |  | 5 | 5 |
| [`2022-zhuang-gsam`](2022-zhuang-gsam.yaml) | method | Zhuang et al. | 2022 | Surrogate Gap Guided Sharpness-Aware Minimization (GSAM) | 12 | 12 |  |  |
| [`2023-azizi-fine-tuned-imagen`](2023-azizi-fine-tuned-imagen.yaml) | method | Azizi et al. | 2023 | Fine-tuned Imagen | 12 | 12 |  |  |
| [`2023-bai-dmae`](2023-bai-dmae.yaml) | method | Bai et al. | 2023 | DMAE | 6 | 6 |  |  |
| [`2023-chen-fasternet`](2023-chen-fasternet.yaml) | method | Chen et al. | 2023 | FasterNet | 6 | 6 |  |  |
| [`2023-chen-lion`](2023-chen-lion.yaml) | method | Chen et al. | 2023 | Lion | 11 | 11 |  |  |
| [`2023-chi-normkd-normalized`](2023-chi-normkd-normalized.yaml) | method | Chi et al. | 2023 | NormKD | 13 | 2 |  | 11 |
| [`2023-cui-ikl`](2023-cui-ikl.yaml) | method | Cui et al. | 2023 | IKL | 13 | 2 |  | 11 |
| [`2023-dehghani-vit-22b`](2023-dehghani-vit-22b.yaml) | method | Dehghani et al. | 2023 | ViT-22B | 5 | 5 |  |  |
| [`2023-dong-diswot`](2023-dong-diswot.yaml) | method | Dong et al. | 2023 | DisWOT | 3 | 2 |  | 1 |
| [`2023-fu-monarch-mixer`](2023-fu-monarch-mixer.yaml) | method | Fu et al. | 2023 | Monarch Mixer | 3 | 2 | 1 |  |
| [`2023-ge-advancing-vision`](2023-ge-advancing-vision.yaml) | method | Ge et al. | 2023 | GroupMixFormer | 12 | 12 |  |  |
| [`2023-guo-van`](2023-guo-van.yaml) | method | Guo et al. | 2023 | VAN | 11 | 11 |  |  |
| [`2023-hassani-nat`](2023-hassani-nat.yaml) | method | Hassani et al. | 2023 | NAT | 4 | 4 |  |  |
| [`2023-hou-vision-permutator`](2023-hou-vision-permutator.yaml) | method | Hou et al. | 2023 | Vision Permutator | 5 | 5 |  |  |
| [`2023-jiao-dilateformer`](2023-jiao-dilateformer.yaml) | method | Jiao et al. | 2023 | DilateFormer | 9 | 9 |  |  |
| [`2023-li-convmlp`](2023-li-convmlp.yaml) | method | Li et al. | 2023 | ConvMLP | 9 | 3 | 3 | 3 |
| [`2023-li-efficientformerv2`](2023-li-efficientformerv2.yaml) | method | Li et al. | 2023 | EfficientFormerV2 | 11 | 11 |  |  |
| [`2023-li-uniformer`](2023-li-uniformer.yaml) | method | Li et al. | 2023 | UniFormer | 11 | 11 |  |  |
| [`2023-lin-smt`](2023-lin-smt.yaml) | method | Lin et al. | 2023 | SMT | 7 | 7 |  |  |
| [`2023-liu-mixmae`](2023-liu-mixmae.yaml) | method | Liu et al. | 2023 | MixMAE | 8 | 8 |  |  |
| [`2023-liu-norm`](2023-liu-norm.yaml) | method | Liu et al. | 2023 | NORM | 10 | 3 |  | 7 |
| [`2023-munir-mobilevig`](2023-munir-mobilevig.yaml) | method | Munir et al. | 2023 | MobileViG | 4 | 4 |  |  |
| [`2023-patro-svt`](2023-patro-svt.yaml) | method | Patro and Agneeswaran | 2023 | SVT | 13 | 11 | 1 | 1 |
| [`2023-qi-lipsformer`](2023-qi-lipsformer.yaml) | method | Qi et al. | 2023 | LipsFormer | 7 | 7 |  |  |
| [`2023-ren-sg-former`](2023-ren-sg-former.yaml) | method | Ren et al. | 2023 | SG-Former | 6 | 6 |  |  |
| [`2023-ren-tinymim`](2023-ren-tinymim.yaml) | method | Ren et al. | 2023 | TinyMIM | 4 | 4 |  |  |
| [`2023-ryali-hiera`](2023-ryali-hiera.yaml) | method | Ryali et al. | 2023 | Hiera | 6 | 6 |  |  |
| [`2023-shaker-swiftformer`](2023-shaker-swiftformer.yaml) | method | Shaker et al. | 2023 | SwiftFormer | 4 | 4 |  |  |
| [`2023-shen-deepmad`](2023-shen-deepmad.yaml) | method | Shen et al. | 2023 | DeepMAD | 11 | 11 |  |  |
| [`2023-smith-convnets-match`](2023-smith-convnets-match.yaml) | comparative | Smith et al. | 2023 |  | 2 | 2 |  |  |
| [`2023-takashima-visual-atoms`](2023-takashima-visual-atoms.yaml) | method | Takashima et al. | 2023 | VisualAtom | 5 | 5 |  |  |
| [`2023-touvron-resmlp`](2023-touvron-resmlp.yaml) | method | Touvron et al. | 2023 | ResMLP | 3 | 3 |  |  |
| [`2023-trockman-mimetic-initialization`](2023-trockman-mimetic-initialization.yaml) | method | Trockman and Kolter | 2023 | Mimetic initialization | 15 | 4 | 10 | 1 |
| [`2023-vasu-fastvit`](2023-vasu-fastvit.yaml) | method | Vasu et al. | 2023 | FastViT | 9 | 9 |  |  |
| [`2023-vasu-mobileone`](2023-vasu-mobileone.yaml) | method | Vasu et al. | 2023 | MobileOne | 5 | 5 |  |  |
| [`2023-venkataramanan-skip-attention`](2023-venkataramanan-skip-attention.yaml) | method | Venkataramanan et al. | 2023 | SKIPAT | 3 | 3 |  |  |
| [`2023-wang-improving-knowledge`](2023-wang-improving-knowledge.yaml) | method | Wang et al. | 2023 | KD++ | 8 | 2 |  | 6 |
| [`2023-wang-internimage`](2023-wang-internimage.yaml) | method | Wang et al. | 2023 | InternImage | 7 | 7 |  |  |
| [`2023-wang-transhp-hierarchical`](2023-wang-transhp-hierarchical.yaml) | method | Wang et al. | 2023 | TransHP | 7 | 5 |  | 2 |
| [`2023-wei-sparsifiner`](2023-wei-sparsifiner.yaml) | method | Wei et al. | 2023 | Sparsifiner | 7 | 7 |  |  |
| [`2023-woo-convnext-v2`](2023-woo-convnext-v2.yaml) | method | Woo et al. | 2023 | ConvNeXt V2 | 8 | 8 |  |  |
| [`2023-wu-pslt`](2023-wu-pslt.yaml) | method | Wu et al. | 2023 | PSLT | 5 | 3 | 1 | 1 |
| [`2023-xia-dat`](2023-xia-dat.yaml) | method | Xia et al. | 2023 | DAT++ | 4 | 4 |  |  |
| [`2023-xue-adarts`](2023-xue-adarts.yaml) | method | Xue and Qin | 2023 | ADARTS | 4 |  | 2 | 2 |
| [`2023-yang-nkd-uskd`](2023-yang-nkd-uskd.yaml) | method | Yang et al. | 2023 | NKD and USKD | 17 | 12 |  | 5 |
| [`2023-yuan-skd`](2023-yuan-skd.yaml) | method | Yuan et al. | 2023 | SKD | 13 | 2 |  | 11 |
| [`2023-zhang-emo`](2023-zhang-emo.yaml) | method | Zhang et al. | 2023 | EMO | 4 | 4 |  |  |
| [`2023-zhang-epsanet`](2023-zhang-epsanet.yaml) | method | Zhang et al. | 2023 | EPSANet | 4 | 4 |  |  |
| [`2024-avery-mobilevigv2`](2024-avery-mobilevigv2.yaml) | method | Avery et al. | 2024 | MobileViGv2 | 4 | 4 |  |  |
| [`2024-behrouz-vision-mambamixer`](2024-behrouz-vision-mambamixer.yaml) | method | Behrouz et al. | 2024 | Vision MambaMixer (ViM2) | 3 | 3 |  |  |
| [`2024-chen-pelk`](2024-chen-pelk.yaml) | method | Chen et al. | 2024 | PeLK | 5 | 5 |  |  |
| [`2024-cui-gpaco`](2024-cui-gpaco.yaml) | method | Cui et al. | 2024 | GPaCo | 4 | 3 |  | 1 |
| [`2024-fan-scalekd`](2024-fan-scalekd.yaml) | method | Fan et al. | 2024 | ScaleKD | 11 | 11 |  |  |
| [`2024-fang-eva-02`](2024-fang-eva-02.yaml) | method | Fang et al. | 2024 | EVA-02 | 4 | 4 |  |  |
| [`2024-fuller-lookhere`](2024-fuller-lookhere.yaml) | method | Fuller et al. | 2024 | LookHere | 9 | 9 |  |  |
| [`2024-gao-mr-mae`](2024-gao-mr-mae.yaml) | method | Gao et al. | 2024 | MR-MAE | 6 | 6 |  |  |
| [`2024-guo-slab`](2024-guo-slab.yaml) | method | Guo et al. | 2024 | SLAB | 6 | 6 |  |  |
| [`2024-han-amd`](2024-han-amd.yaml) | method | Han et al. | 2024 | AMD | 10 | 2 | 4 | 4 |
| [`2024-huang-cmae`](2024-huang-cmae.yaml) | method | Huang et al. | 2024 | CMAE | 4 | 4 |  |  |
| [`2024-hwang-hydra`](2024-hwang-hydra.yaml) | method | Hwang et al. | 2024 | Hydra | 1 | 1 |  |  |
| [`2024-kim-structvit`](2024-kim-structvit.yaml) | method | Kim et al. | 2024 | StructViT | 12 | 12 |  |  |
| [`2024-kumar-keeporiginalaugment`](2024-kumar-keeporiginalaugment.yaml) | method | Kumar et al. | 2024 | KeepOriginalAugment | 11 |  | 8 | 3 |
| [`2024-lee-dtem`](2024-lee-dtem.yaml) | method | Lee and Hong | 2024 | DTEM | 9 | 9 |  |  |
| [`2024-li-kernelwarehouse`](2024-li-kernelwarehouse.yaml) | method | Li and Yao | 2024 | KernelWarehouse | 10 | 10 |  |  |
| [`2024-liu-ghostnetv3`](2024-liu-ghostnetv3.yaml) | method | Liu et al. | 2024 | GhostNetV3 | 6 | 6 |  |  |
| [`2024-liu-vmamba`](2024-liu-vmamba.yaml) | method | Liu et al. | 2024 | VMamba | 8 | 8 |  |  |
| [`2024-lu-sbcformer`](2024-lu-sbcformer.yaml) | method | Lu et al. | 2024 | SBCFormer | 4 | 4 |  |  |
| [`2024-ma-auglocal`](2024-ma-auglocal.yaml) | method | Ma et al. | 2024 | AugLocal | 13 | 3 | 10 |  |
| [`2024-miles-simple-recipe`](2024-miles-simple-recipe.yaml) | method | Miles and Mikolajczyk | 2024 | Simple recipe for knowledge distillation | 13 | 3 |  | 10 |
| [`2024-miles-vkd`](2024-miles-vkd.yaml) | method | Miles et al. | 2024 | VkD | 8 | 2 |  | 6 |
| [`2024-munir-greedyvig`](2024-munir-greedyvig.yaml) | method | Munir et al. | 2024 | GreedyViG | 3 | 3 |  |  |
| [`2024-papachristodoulou-cfse-cwc`](2024-papachristodoulou-cfse-cwc.yaml) | method | Papachristodoulou et al. | 2024 | CFSE-CwC | 2 |  | 1 | 1 |
| [`2024-qin-mobilenetv4`](2024-qin-mobilenetv4.yaml) | method | Qin et al. | 2024 | MobileNetV4 | 10 | 10 |  |  |
| [`2024-ren-arm`](2024-ren-arm.yaml) | method | Ren et al. | 2024 | ARM | 7 | 7 |  |  |
| [`2024-shi-msvmamba`](2024-shi-msvmamba.yaml) | method | Shi et al. | 2024 | MSVMamba | 3 | 3 |  |  |
| [`2024-su-momentum-auxiliary-network`](2024-su-momentum-auxiliary-network.yaml) | method | Su et al. | 2024 | Momentum Auxiliary Network | 19 | 7 | 12 |  |
| [`2024-sun-logit-standardization`](2024-sun-logit-standardization.yaml) | method | Sun et al. | 2024 | Logit standardization | 9 | 2 |  | 7 |
| [`2024-wang-repvit`](2024-wang-repvit.yaml) | method | Wang et al. | 2024 | RepViT | 10 | 10 |  |  |
| [`2024-xu-gtp-vit`](2024-xu-gtp-vit.yaml) | method | Xu et al. | 2024 | GTP-ViT | 11 | 11 |  |  |
| [`2024-yang-crate-alpha`](2024-yang-crate-alpha.yaml) | method | Yang et al. | 2024 | CRATE-α | 6 | 6 |  |  |
| [`2024-yao-hiri`](2024-yao-hiri.yaml) | method | Yao et al. | 2024 | HIRI-ViT | 12 | 12 |  |  |
| [`2024-yu-inceptionnext`](2024-yu-inceptionnext.yaml) | method | Yu et al. | 2024 | InceptionNeXt | 5 | 5 |  |  |
| [`2024-yun-shvit`](2024-yun-shvit.yaml) | method | Yun and Ro | 2024 | SHViT | 6 | 6 |  |  |
| [`2024-zhang-crld`](2024-zhang-crld.yaml) | method | Zhang et al. | 2024 | CRLD | 16 | 4 |  | 12 |
| [`2024-zhou-rcka`](2024-zhou-rcka.yaml) | method | Zhou et al. | 2024 | RCKA | 11 | 2 |  | 9 |
| [`2024-zhu-vim`](2024-zhu-vim.yaml) | method | Zhu et al. | 2024 | Vim | 9 | 9 |  |  |
| [`2024-zhu-wavelet-based-image-tokenizer`](2024-zhu-wavelet-based-image-tokenizer.yaml) | method | Zhu and Soricut | 2024 | Wavelet-based image tokenizer | 4 | 4 |  |  |
| [`2025-bashar-ensembles`](2025-bashar-ensembles.yaml) | comparative | Bashar et al. | 2025 |  | 15 | 8 | 7 |  |
| [`2025-cai-refconv`](2025-cai-refconv.yaml) | method | Cai et al. | 2025 | RefConv | 35 | 12 | 12 | 11 |
| [`2025-fuller-vit-jumbo`](2025-fuller-vit-jumbo.yaml) | method | Fuller et al. | 2025 | ViT+Jumbo | 5 | 5 |  |  |
| [`2025-gao-d2-mae`](2025-gao-d2-mae.yaml) | method | Gao et al. | 2025 | D2-MAE | 3 | 3 |  |  |
| [`2025-gong-adaptive-spatial-goodness-encoding`](2025-gong-adaptive-spatial-goodness-encoding.yaml) | method | Gong et al. | 2025 | Adaptive Spatial Goodness Encoding | 7 | 3 | 2 | 2 |
| [`2025-hatamizadeh-mambavision`](2025-hatamizadeh-mambavision.yaml) | method | Hatamizadeh and Kautz | 2025 | MambaVision | 10 | 10 |  |  |
| [`2025-huang-partialnet`](2025-huang-partialnet.yaml) | method | Huang et al. | 2025 | PartialNet | 6 | 6 |  |  |
| [`2025-huang-patnet`](2025-huang-patnet.yaml) | method | Huang et al. | 2025 | PATNet | 6 | 6 |  |  |
| [`2025-khadka-coswin`](2025-khadka-coswin.yaml) | method | Khadka et al. | 2025 | CoSwin | 2 |  | 1 | 1 |
| [`2025-kutscher-reorder`](2025-kutscher-reorder.yaml) | method | Kutscher et al. | 2025 | REOrder | 2 | 2 |  |  |
| [`2025-li-dvhgnn`](2025-li-dvhgnn.yaml) | method | Li et al. | 2025 | DVHGNN | 4 | 4 |  |  |
| [`2025-li-noprop`](2025-li-noprop.yaml) | method | Li et al. | 2025 | NoProp | 18 |  | 9 | 9 |
| [`2025-lou-transxnet`](2025-lou-transxnet.yaml) | method | Lou et al. | 2025 | TransXNet | 4 | 4 |  |  |
| [`2025-munir-logvig`](2025-munir-logvig.yaml) | method | Munir et al. | 2025 | LogViG | 3 | 3 |  |  |
| [`2025-munir-rapidnet`](2025-munir-rapidnet.yaml) | method | Munir et al. | 2025 | RapidNet | 4 | 4 |  |  |
| [`2025-munir-vcmamba`](2025-munir-vcmamba.yaml) | method | Munir et al. | 2025 | VCMamba | 3 | 3 |  |  |
| [`2025-oh-orthogonal-residual-update`](2025-oh-orthogonal-residual-update.yaml) | method | Oh et al. | 2025 | Orthogonal Residual Update | 22 | 2 | 10 | 10 |
| [`2025-patro-spectformer`](2025-patro-spectformer.yaml) | method | Patro et al. | 2025 | SpectFormer | 11 | 11 |  |  |
| [`2025-pu-vca`](2025-pu-vca.yaml) | method | Pu et al. | 2025 | VCA | 10 | 10 |  |  |
| [`2025-qi-balance-divergence-distillation`](2025-qi-balance-divergence-distillation.yaml) | method | Qi et al. | 2025 | Balance Divergence Distillation | 13 | 2 |  | 11 |
| [`2025-ren-deepmim`](2025-ren-deepmim.yaml) | method | Ren et al. | 2025 | DeepMIM | 6 | 6 |  |  |
| [`2025-shaker-groupmamba`](2025-shaker-groupmamba.yaml) | method | Shaker et al. | 2025 | GroupMamba | 3 | 3 |  |  |
| [`2025-shan-anchorformer`](2025-shan-anchorformer.yaml) | method | Shan et al. | 2025 | AnchorFormer | 3 | 3 |  |  |
| [`2025-wang-e-convnext`](2025-wang-e-convnext.yaml) | method | Wang et al. | 2025 | E-ConvNeXt | 3 | 3 |  |  |
| [`2025-wang-mamba-reg`](2025-wang-mamba-reg.yaml) | method | Wang et al. | 2025 | Mamba-Reg | 6 | 6 |  |  |
| [`2025-wang-patchification-scaling`](2025-wang-patchification-scaling.yaml) | comparative | Wang et al. | 2025 |  | 10 | 10 |  |  |
| [`2025-wang-uniconvnet`](2025-wang-uniconvnet.yaml) | method | Wang and Xi | 2025 | UniConvNet | 12 | 12 |  |  |
| [`2025-wang-varcon`](2025-wang-varcon.yaml) | method | Wang et al. | 2025 | VarCon | 8 | 6 | 1 | 1 |
| [`2025-wei-vit-linearizer`](2025-wei-vit-linearizer.yaml) | method | Wei and Chellappa | 2025 | ViT-Linearizer | 2 | 2 |  |  |
| [`2025-xiao-sra`](2025-xiao-sra.yaml) | method | Xiao et al. | 2025 | SRA | 11 | 7 | 2 | 2 |
| [`2025-xie-mamba-adaptor`](2025-xie-mamba-adaptor.yaml) | method | Xie et al. | 2025 | Mamba-Adaptor | 5 | 5 |  |  |
| [`2025-xu-hcd`](2025-xu-hcd.yaml) | method | Xu et al. | 2025 | HCD | 13 | 7 |  | 6 |
| [`2025-xu-ldrld`](2025-xu-ldrld.yaml) | method | Xu et al. | 2025 | LDRLD | 9 | 2 |  | 7 |
| [`2025-xu-nepa`](2025-xu-nepa.yaml) | method | Xu et al. | 2025 | NEPA | 4 | 4 |  |  |
| [`2025-xu-s2aformer`](2025-xu-s2aformer.yaml) | method | Xu et al. | 2025 | S2AFormer | 12 | 12 |  |  |
| [`2025-zhang-saevit`](2025-zhang-saevit.yaml) | method | Zhang et al. | 2025 | SAEViT | 2 | 2 |  |  |
| [`2025-zhang-ssvit`](2025-zhang-ssvit.yaml) | method | Zhang et al. | 2025 | SSViT | 10 | 10 |  |  |
| [`2025-zhang-unireplknet`](2025-zhang-unireplknet.yaml) | method | Zhang et al. | 2025 | UniRepLKNet | 10 | 10 |  |  |
| [`2025-zhang-vrm`](2025-zhang-vrm.yaml) | method | Zhang et al. | 2025 | VRM | 2 | 2 |  |  |
| [`2025-zheng-iformer`](2025-zheng-iformer.yaml) | method | Zheng | 2025 | iFormer | 7 | 7 |  |  |
| [`2025-zheng-l2vit`](2025-zheng-l2vit.yaml) | method | Zheng | 2025 | L2ViT | 5 | 5 |  |  |
| [`2025-zhu-ckd`](2025-zhu-ckd.yaml) | method | Zhu et al. | 2025 | CKD | 13 | 2 |  | 11 |
| [`2026-berreby-canvit`](2026-berreby-canvit.yaml) | method | Berreby et al. | 2026 | CanViT | 2 | 2 |  |  |
| [`2026-bulat-revit`](2026-bulat-revit.yaml) | method | Bulat et al. | 2026 | reViT | 3 | 3 |  |  |
| [`2026-cui-gkl`](2026-cui-gkl.yaml) | method | Cui et al. | 2026 | Generalized Kullback-Leibler Divergence Loss (GKL) | 14 | 3 |  | 11 |
| [`2026-demidovich-distance-aware-muon`](2026-demidovich-distance-aware-muon.yaml) | method | Demidovich et al. | 2026 | Distance-Aware Muon | 3 |  |  | 3 |
| [`2026-gu-iterative-llm-nas`](2026-gu-iterative-llm-nas.yaml) | method | Gu et al. | 2026 | Iterative LLM-based NAS with feedback memory | 0 |  |  |  |
| [`2026-lee-softmor`](2026-lee-softmor.yaml) | method | Lee and Park | 2026 | Soft Mixture-of-Recursions (SoftMoR) | 7 | 7 |  |  |
| [`2026-raza-asd`](2026-raza-asd.yaml) | method | Raza et al. | 2026 | Anti-Shortcut Distillation (ASD) | 10 |  |  | 10 |
| [`2026-sanyal-klas`](2026-sanyal-klas.yaml) | method | Sanyal et al. | 2026 | KLAS | 0 |  |  |  |
| [`2026-sarode-hff`](2026-sarode-hff.yaml) | method | Sarode et al. | 2026 | Hyperspherical Forward-Forward (HFF) | 4 | 1 | 2 | 1 |
| [`2026-shinnick-procedural-core`](2026-shinnick-procedural-core.yaml) | method | Shinnick et al. | 2026 | Procedural Core | 2 |  |  | 2 |
| [`2026-wang-loopsight`](2026-wang-loopsight.yaml) | method | Wang et al. | 2026 | LoopSight | 0 |  |  |  |
| [`2026-wang-vit-5`](2026-wang-vit-5.yaml) | method | Wang et al. | 2026 | ViT-5 | 5 | 5 |  |  |
| [`2026-xue-moea-bus`](2026-xue-moea-bus.yaml) | method | Xue et al. | 2026 | MOEA-BUS | 12 | 4 | 4 | 4 |
| [`2026-xue-smemnas`](2026-xue-smemnas.yaml) | method | Xue et al. | 2026 | SMEMNAS | 9 | 3 | 3 | 3 |
| [`2026-ye-ncmi`](2026-ye-ncmi.yaml) | method | Ye et al. | 2026 | Normalized Conditional Mutual Information surrogate loss (NCMI) | 6 | 2 |  | 4 |
| [`2026-zhang-cas-vit`](2026-zhang-cas-vit.yaml) | method | Zhang et al. | 2026 | CAS-ViT | 8 | 8 |  |  |
| [`2026-zhang-mhla`](2026-zhang-mhla.yaml) | method | Zhang et al. | 2026 | MHLA | 6 | 6 |  |  |

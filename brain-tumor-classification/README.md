# Brain tumor classification

Papers on brain tumor classification, where a model gives an MRI slice the type of its tumor (meningioma, glioma or pituitary tumor), and the results they report: 14 works (14 method papers) and 15 values on Figshare-Brain-Tumor-Cls. No value is checked by a person yet.

One dataset and two metrics are recorded.

1. `Figshare-Brain-Tumor-Cls`: the brain tumor dataset of Cheng et al. on Figshare, 3,064 T1-weighted contrast-enhanced slices of 233 patients, with five folds that keep the patients apart.
2. `accuracy` (14 values): the share of the test slices whose predicted class is the label, in percent.
3. `f1` (1 value): the macro F1, the mean of the F1 scores of the three classes, in percent.

`protocol_stated` gives the split as the paper states it, and whether the slices of a patient are kept in one set. This is the main difference between the values:

1. Six values are on a split that keeps the patients apart: the folds of the dataset, or folds by patient of the authors.
2. Nine values are on a random split of the slices, or on a split that the paper does not describe. Slices of one patient can then be in the training set and in the test set, and the values are higher.

Two values are comparable only when the split agrees. One paper uses the axial slices only, which its notes say.

A method paper has the value of its final model. The notes of a file name the other values of the paper, for example the accuracy per patient or the value without augmentation.

[`tools/boards.json`](../tools/boards.json) names the TysirAI board of this dataset, so the build adds our value on the same dataset and metric to each reported value.

| File | Type | Authors | Year | Method | Values |
|---|---|---|---|---|---|
| [`2015-cheng-bow-augmented-tumor-region`](2015-cheng-bow-augmented-tumor-region.yaml) | method | Cheng et al. | 2015 | BoW with augmented tumor region and ring-form partition | 1 |
| [`2017-paul-vanilla-cnn`](2017-paul-vanilla-cnn.yaml) | method | Paul et al. | 2017 | Vanilla CNN (256x256) | 1 |
| [`2018-afshar-capsnet`](2018-afshar-capsnet.yaml) | method | Afshar et al. | 2018 | CapsNet | 1 |
| [`2019-afshar-capsnet-boundaries`](2019-afshar-capsnet-boundaries.yaml) | method | Afshar et al. | 2019 | CapsNet with coarse tumor boundary | 1 |
| [`2020-badza-cnn`](2020-badza-cnn.yaml) | method | Badža and Barjaktarović | 2020 | 22-layer CNN | 2 |
| [`2021-diaz-pernas-multiscale-cnn`](2021-diaz-pernas-multiscale-cnn.yaml) | method | Díaz-Pernas et al. | 2021 | Multiscale CNN | 1 |
| [`2021-gab-allah-vgg19-pggan`](2021-gab-allah-vgg19-pggan.yaml) | method | Gab Allah et al. | 2021 | VGG19 + CNN with PGGAN augmentation | 1 |
| [`2021-gupta-mag-net`](2021-gupta-mag-net.yaml) | method | Gupta et al. | 2021 | MAG-Net | 1 |
| [`2021-sobhaninia-multiscale-multitask`](2021-sobhaninia-multiscale-multitask.yaml) | method | Sobhaninia et al. | 2021 | Multiscale cascaded multitask network | 1 |
| [`2022-ahmad-ed-gan`](2022-ahmad-ed-gan.yaml) | method | Ahmad et al. | 2022 | ED-GAN augmentation + ResNet50 | 1 |
| [`2022-tummala-vit-ensemble`](2022-tummala-vit-ensemble.yaml) | method | Tummala et al. | 2022 | Ensemble of ViT-B/16, B/32, L/16, L/32 | 1 |
| [`2023-babu-vimala-efficientnetb2`](2023-babu-vimala-efficientnetb2.yaml) | method | Babu Vimala et al. | 2023 | Fine-tuned EfficientNetB2 | 1 |
| [`2026-akter-tg-sspanet`](2026-akter-tg-sspanet.yaml) | method | Akter et al. | 2026 | TG-SSPANet (ResNet50) | 1 |
| [`2026-vu-ma-cam`](2026-vu-ma-cam.yaml) | method | Vu | 2026 | MA-CAM (MobileNetV3-Large) | 1 |

<img alt="TysirAI logo" src="https://raw.githubusercontent.com/tysirai/.github/main/profile/logo.svg" width="72">

# TysirAI literature

The papers of each topic and the results they report, for [TysirAI](https://github.com/tysirai/tysirai). The tables are published at [tysirai.com/literature](https://tysirai.com/literature/). One YAML file describes one paper: its method, its links to code and weights, and each reported value with the dataset, the protocol stated in the paper and the table it comes from.

A literature table is not a leaderboard. The [TysirAI leaderboards](https://huggingface.co/tysirai) contain only models that are run by the framework under one protocol. The values here are copied from papers, which use different splits and setups. The two are joined, never merged: when TysirAI has tested the model of a paper, the table shows our value next to the reported one.

| Path | Content |
|---|---|
| `<task>/` | One folder per task, with the name of the task in [`tasks.yaml`](https://github.com/tysirai/catalog/blob/main/tasks.yaml) of tysirai/catalog. One file per paper, `<year>-<first-author>-<method>.yaml`. Every other YAML file below the root is also read as a paper file, except `datasets.yaml`. |
| [`template.yaml`](template.yaml) | A paper file to copy |
| [`schema/paper.schema.json`](schema/paper.schema.json) | The schema of a paper file (`literature/1`) |
| [`datasets.yaml`](datasets.yaml) | Names of datasets that have no card in [tysirai/catalog](https://github.com/tysirai/catalog) |
| [`tools/check_catalog.py`](tools/check_catalog.py) | The check of the dataset and protocol names against the catalog |
| [`tools/check_metrics.py`](tools/check_metrics.py) | The check of the metric names against the metric cards of TysirAI |

## Tasks and modalities

The tasks and the modalities are lists of [tysirai/catalog](https://github.com/tysirai/catalog), which the framework reads too: [`tasks.yaml`](https://github.com/tysirai/catalog/blob/main/tasks.yaml) gives one name per task, with its input modalities, a definition and the tasks it is easily confused with, and [`modalities.yaml`](https://github.com/tysirai/catalog/blob/main/modalities.yaml) gives the modalities with the named axes of one sample. A task is listed before it has papers. The build reads the two files from a checkout of the catalog and puts them in `index.json`.

## Topics

| Topic | Papers |
|---|---|
| [`facial-action-unit-detection/`](facial-action-unit-detection/) | Facial action unit detection on BP4D and DISFA, with the average F1 score over the action units: 74 works (71 method papers, 3 comparative studies), 104 values (56 on BP4D and 48 on DISFA), none checked by a person yet; the number of action units and the split are in `protocol_stated`, and the F1 of single action units is not recorded. |
| [`facial-age-estimation/`](facial-age-estimation/) | Age estimation from face images: 122 works (98 method papers, 13 comparative studies, 3 dataset papers, 6 reviews, 2 theses), 1081 values, none checked by a person yet. |
| [`visual-question-answering/`](visual-question-answering/) | Vision-language models on the MMMU, POPE, Video-MME, MMBench, MME, SEED-Bench, MVBench, MLVU, LongVideoBench, MMStar, MathVista, OCRBench, ChartQA, InfoVQA, AI2D, ScienceQA, OK-VQA, VQAv2, GQA, EgoSchema, VizWiz, BLINK, PerceptionTest, LVBench, TempCompass, MuirBench, MathVerse, MATH-Vision, MMT-Bench, MMMU-Pro, CharXiv, Q-Bench, HallusionBench, ActivityNet-QA, Mantis-Eval, STAR, NExT-QA, RealWorldQA, OCR-VQA, MSVD-QA, MSRVTT-QA, TGIF-QA, MM-Vet, VCGBench and LLaVA-Bench benchmarks: 110 works (71 method papers, 39 dataset papers), 3942 values (201 of the overall accuracy on MMMU, 153 of the accuracy or the F1 score on POPE, 203 of the overall accuracy on Video-MME, 349 of the overall score on MMBench, 193 of the score on MME, 134 of the accuracy on SEED-Bench, 102 of the average accuracy on MVBench, 126 of the multiple-choice average on MLVU, 112 of the overall accuracy on LongVideoBench, 88 of the overall accuracy on MMStar, 152 of the overall accuracy on MathVista, 107 of the accuracy on OCRBench, 116 of the relaxed accuracy on ChartQA, 100 of the ANLS on InfoVQA, 142 of the accuracy on AI2D, 74 of the accuracy on ScienceQA, 27 of the VQA accuracy on OK-VQA, 70 of the VQA accuracy on VQAv2, 55 of the accuracy on GQA, 41 of the accuracy on EgoSchema, 33 of the VQA accuracy on VizWiz, 98 of the accuracy on BLINK, 45 of the accuracy on PerceptionTest, 59 of the accuracy on LVBench, 31 of the accuracy on TempCompass, 64 of the accuracy on MuirBench, 76 of the accuracy on MathVerse, 83 of the accuracy on MATH-Vision, 61 of the accuracy on MMT-Bench, 109 of the accuracy on MMMU-Pro, 124 of the accuracy on CharXiv, 33 of the accuracy on Q-Bench, 66 of the accuracy on HallusionBench, 34 of the accuracy on ActivityNet-QA, 32 of the accuracy on Mantis-Eval, 6 of the accuracy on STAR, 51 of the accuracy on NExT-QA, 94 of the accuracy on RealWorldQA, 6 of the accuracy on OCR-VQA, 10 of the accuracy on MSVD-QA, 6 of the accuracy on MSRVTT-QA, 16 of the accuracy on TGIF-QA, 115 of the total score on MM-Vet, 107 of the judge scores on VCGBench, 38 of the relative score on LLaVA-Bench (In-the-Wild)), none checked by a person yet. |
| [`visual-grounding/`](visual-grounding/) | Referring expression comprehension of vision-language models on RefCOCO, RefCOCO+ and RefCOCOg: 10 works (10 method papers), 280 values (105 on RefCOCO, 105 on RefCOCO+ and 70 on RefCOCOg), none checked by a person yet. |
| [`image-captioning/`](image-captioning/) | Image captioning of vision-language models, CIDEr on COCO Captions, NoCaps and Flickr30k: 8 works (8 method papers), 41 values (19 on COCO-Captions, 14 on NoCaps and 8 on Flickr30k-Captions), none checked by a person yet. |
| [`video-temporal-grounding/`](video-temporal-grounding/) | Video temporal grounding of vision-language models on Charades-STA: 6 works (6 method papers), 27 values (27 on Charades-STA), none checked by a person yet. |
| [`lip-reading/`](lip-reading/) | Lip reading (visual speech recognition, the video as the only input) on LRW and LRW-1000 with the word accuracy and on LRS2 and LRS3 with the word error rate: 102 works (92 method papers, 3 comparative studies, 7 dataset papers), 214 values (33 on LRW, 23 on LRW-1000, 66 on LRS2 and 92 on LRS3), none checked by a person yet; the split and, on LRS2 and LRS3, the amount of training data are in `protocol_stated`, and audio-visual results are not recorded. |
| [`monocular-depth-estimation/`](monocular-depth-estimation/) | Models that estimate a depth map from a single colour image: 130 works (126 method papers, 2 comparative studies, 2 reviews), 626 values of the mean absolute relative error and the root mean squared error of the depth (426 on the Eigen split of KITTI, 200 on NYU Depth v2), none checked by a person yet. |
| [`medical-image-classification/`](medical-image-classification/) | Models that classify medical images of several kinds, on the twelve 2D sets of MedMNIST v2 with the accuracy and the area under the ROC curve: 157 works (126 method papers, 27 comparative studies, 4 dataset papers) and 2536 values (243 on PathMNIST, 155 on ChestMNIST, 307 on DermaMNIST, 198 on OCTMNIST, 236 on PneumoniaMNIST, 211 on RetinaMNIST, 189 on BreastMNIST, 222 on BloodMNIST, 163 on TissueMNIST, 202 on OrganAMNIST, 180 on OrganCMNIST, 230 on OrganSMNIST), none checked by a person yet. |
| [`scene-text-recognition/`](scene-text-recognition/) | Models that read the word in a cropped image of text in a natural scene: 102 works (95 method papers, 2 comparative studies, 4 dataset papers, 1 review), 1549 values of the word accuracy without a lexicon (247 on IIIT5K, 258 on SVT, 290 on ICDAR 2013, 285 on ICDAR 2015, 232 on SVT-Perspective, 237 on CUTE80), none checked by a person yet. |
| [`scene-text-visual-question-answering/`](scene-text-visual-question-answering/) | Vision-language models on the DocVQA, TextVQA and ST-VQA benchmarks, where the answer needs the text in the image to be read: 46 works (43 method papers, 3 dataset papers), 298 values (140 of the ANLS on DocVQA, 145 of the VQA accuracy on TextVQA, 13 of the ANLS on ST-VQA), none checked by a person yet. |
| [`face-anti-spoofing/`](face-anti-spoofing/) | Face anti-spoofing (face presentation attack detection) on OULU-NPU, CASIA-FASD, Replay-Attack and MSU-MFSD, with the protocols of OULU-NPU, the intra-dataset test and the cross-dataset test: 234 works (195 method papers, 19 comparative studies, 12 dataset papers, 8 reviews), 1815 values (931 on OULU-NPU, 345 on CASIA-FASD, 315 on Replay-Attack and 224 on MSU-MFSD), none checked by a person yet. |
| [`face-clustering/`](face-clustering/) | Methods that group face images by identity without identity labels at test time: 34 works (34 method papers), 139 values of the pairwise and the BCubed F-score (114 on the test parts of MS-Celeb-1M, 25 on the IJB-B subsets), none checked by a person yet. |
| [`face-deepfake-detection/`](face-deepfake-detection/) | Face deepfake detection on FaceForensics++, Celeb-DF (v2), DFDC and DFDC Preview (area under the ROC curve), with the training set in `protocol_stated`: 345 works (260 method papers, 25 comparative studies, 30 dataset papers, 30 reviews), 1208 values (356 on FaceForensics++, 465 on Celeb-DF-v2, 237 on DFDC and 150 on DFDC-Preview), none checked by a person yet. |
| [`face-detection/`](face-detection/) | Face detection on the validation and test sets of WIDER FACE (average precision on the Easy, Medium and Hard subsets), AFW and PASCAL Face: 178 works (143 method papers, 18 comparative studies, 7 dataset papers, 10 reviews), 495 values (306 on the validation set and 133 on the test set of WIDER FACE, 31 on AFW and 25 on PASCAL Face), none checked by a person yet. |
| [`face-recognition/`](face-recognition/) | Face recognition on LFW, CFP-FP, AgeDB-30, CALFW and CPLFW (verification accuracy) and on IJB-B and IJB-C (true accept rate at a false accept rate of 1e-4), with the training set in `protocol_stated`: 271 works (210 method papers, 23 comparative studies, 15 dataset papers, 23 reviews), 1980 values (431 on LFW, 274 on CFP-FP, 303 on AgeDB-30, 253 on CALFW, 255 on CPLFW, 177 on IJB-B and 287 on IJB-C), none checked by a person yet. |
| [`facial-expression-recognition/`](facial-expression-recognition/) | Facial expression recognition on RAF-DB, AffectNet, FER2013 and FERPlus (overall accuracy), with the number of classes in `protocol_stated`: 217 works (185 method papers, 17 comparative studies, 6 dataset papers, 9 reviews), 348 values (121 on RAF-DB, 122 on AffectNet, 57 on FER2013 and 48 on FERPlus), none checked by a person yet. |
| [`face-parsing/`](face-parsing/) | Face parsing on Helen, LaPa and CelebAMask-HQ, with the overall F1 of Helen, the mean F1 and the mean intersection over union: 50 works (42 method papers, 2 comparative studies, 5 dataset papers, 1 review), 76 values (23 on Helen, 22 on LaPa and 31 on CelebAMask-HQ), none checked by a person yet. |
| [`facial-landmark-localization/`](facial-landmark-localization/) | Facial landmark localization (face alignment) on 300W, WFLW, COFW and AFLW, with the normalized mean error, the failure rate and the area under the cumulative error curve: 122 works (114 method papers, 3 comparative studies, 1 dataset paper, 4 reviews), 715 values (396 on 300W, 141 on WFLW, 107 on COFW and 71 on AFLW), none checked by a person yet. |
| [`facial-gender-classification/`](facial-gender-classification/) | Models that predict the gender label of a face image: 52 works (43 method papers, 5 comparative studies, 3 dataset papers, 1 review), 56 values of the accuracy (47 on Adience, 9 on FairFace), none checked by a person yet. Most works report on other datasets with their own splits and have no value. |
| [`facial-kinship-verification/`](facial-kinship-verification/) | Kinship verification from faces on KinFaceW-I, KinFaceW-II, TSKinFace, Cornell KinFace, UB KinFace and Families in the Wild, with the verification accuracy per relation and its mean: 53 works (43 method papers, 4 comparative studies, 2 dataset papers, 3 reviews, 1 thesis), 594 values (219 on KinFaceW-I, 218 on KinFaceW-II, 65 on TSKinFace, 17 on Cornell-KinFace, 19 on UB-KinFace and 56 on FIW), none checked by a person yet. |
| [`face-tracking/`](face-tracking/) | Face tracking in videos on the music video dataset, The Big Bang Theory, ChokePoint and MobiFace, with the tracking accuracy, the identity F1 and the area under the success plot: 90 works (83 method papers, 1 comparative study, 3 dataset papers, 3 reviews), 72 values (19 on the music video dataset, 7 on The Big Bang Theory, 2 on ChokePoint and 44 on MobiFace), none checked by a person yet; 6 works have values, since few papers of this task share a benchmark. |
| [`head-pose-estimation/`](head-pose-estimation/) | Head pose estimation on AFLW2000 and BIWI (mean absolute error over yaw, pitch and roll, in degrees), with the training set in `protocol_stated`: 103 works (97 method papers, 2 comparative studies, 4 dataset papers), 126 values (57 on AFLW2000 and 69 on BIWI), none checked by a person yet. |
| [`facial-attribute-recognition/`](facial-attribute-recognition/) | Facial attribute recognition on CelebA and LFWA (accuracy averaged over the 40 attributes), with the training set in `protocol_stated`: 68 works (60 method papers, 2 comparative studies, 3 dataset papers, 3 reviews), 70 values (40 on CelebA and 30 on LFWA), none checked by a person yet. |
| [`gaze-estimation/`](gaze-estimation/) | Gaze estimation from eye or face images on MPIIGaze, MPIIFaceGaze, Gaze360 and ETH-XGaze (mean angular error, in degrees), with the training set in `protocol_stated`: 169 works (149 method papers, 5 comparative studies, 8 dataset papers, 6 reviews, 1 thesis), 380 values (29 on MPIIGaze, 157 on MPIIFaceGaze, 149 on Gaze360 and 45 on ETH-XGaze), none checked by a person yet. |
| [`gaze-following/`](gaze-following/) | Gaze following (gaze target detection in the scene) on GazeFollow and VideoAttentionTarget, with the AUC of the gaze target heatmap and, on VideoAttentionTarget, the average precision of the decision whether the target is inside the frame; the head boxes (given or detected) are in `protocol_stated`: 45 works (40 method papers, 2 comparative studies, 3 dataset papers) and 129 values (45 on GazeFollow, 84 on VideoAttentionTarget). The distance errors and the values of models trained without the training set of the dataset are not recorded |
| [`brain-tumor-classification/`](brain-tumor-classification/) | Brain tumor classification (meningioma, glioma, pituitary tumor) on the MRI slices of the Figshare dataset, with the split of each paper in `protocol_stated`: 14 works (14 method papers), 15 values (14 of the accuracy and 1 of the macro F1 on Figshare-Brain-Tumor-Cls), none checked by a person yet. |
| [`3d-object-detection/`](3d-object-detection/) | 3D object detection for driving scenes on nuScenes, KITTI and the Waymo Open Dataset, with the nuScenes detection score, the mean average precision, the 3D average precision of the class Car per difficulty level and the average precision of the class Vehicle with and without the heading: 207 works (201 method papers, 2 comparative studies, 4 dataset papers), 1,910 values (779 on nuScenes, 790 on KITTI and 341 on the Waymo Open Dataset), none checked by a person yet; the split and the sensors are in `protocol_stated`. |
| [`3d-semantic-segmentation/`](3d-semantic-segmentation/) | Semantic segmentation of lidar point clouds of driving scenes on SemanticKITTI (single scan, 19 classes) and the lidar segmentation task of nuScenes, with the mean intersection over union: 69 works (67 method papers, 1 comparative study, 1 dataset paper), 193 values (116 on SemanticKITTI and 77 on nuScenes), none checked by a person yet; the split and the sensors are in `protocol_stated`, and indoor datasets are not part of this round. |
| [`depth-completion/`](depth-completion/) | Depth completion (a dense depth map from a sparse one and, in most methods, the colour image) on the KITTI depth completion benchmark and on NYU Depth v2, with the root mean squared error, the mean absolute error and the mean absolute relative error: 91 works (90 method papers, 1 dataset paper), 297 values (176 on KITTI and 121 on NYU Depth v2), none checked by a person yet; the split, the number of samples, the input and the unit are in `protocol_stated`, and the values are in the unit that the paper prints. |
| [`facial-micro-expression-recognition/`](facial-micro-expression-recognition/) | Facial micro-expression recognition on CASME II, SAMM, SMIC-HS and the composite database of MEGC 2019, with the accuracy, the macro F1 and the unweighted average recall under subject-independent protocols: 170 works (144 method papers, 8 comparative studies, 7 dataset papers, 11 reviews), 746 values (268 on CASME-II, 223 on SAMM, 168 on SMIC-HS and 87 on MEGC2019-composite), none checked by a person yet. |
| [`facial-valence-arousal-estimation/`](facial-valence-arousal-estimation/) | Valence and arousal estimation from the face on AffectNet, Aff-Wild, Aff-Wild2 and AFEW-VA, with the concordance correlation coefficient and the root mean squared error, from the face alone: 81 works (56 method papers, 20 comparative studies, 5 dataset papers), 219 values (62 on AffectNet-VA, 18 on Aff-Wild, 131 on Aff-Wild2 and 8 on AFEW-VA), none checked by a person yet. |
| [`facial-heart-rate-estimation/`](facial-heart-rate-estimation/) | Heart rate estimation from a face video (remote photoplethysmography) on UBFC-rPPG, PURE, VIPL-HR, COHFACE and MMSE-HR, with the mean absolute error and the root mean squared error in beats per minute; the training set of each value is in its protocol: 185 works (150 method papers, 22 comparative studies, 6 dataset papers, 7 reviews), 955 values (406 on UBFC-rPPG, 350 on PURE, 84 on VIPL-HR, 65 on COHFACE and 50 on MMSE-HR), none checked by a person yet. |

Other topics are added one at a time.

## Types of papers

A value does not mean the same thing in every paper, so each paper file states its type (`paper.type`), and the tables keep the types apart.

| Type | The paper | Its results |
|---|---|---|
| `method` | proposes a method | the values of its own method, as the authors report them |
| `comparative` | runs several existing methods under one protocol | one value per evaluated method, each with `method` and, when the original paper is listed, `method_paper` |
| `review` | surveys the literature | none: a review copies its values from other papers, and each value belongs to the file of the paper that reports it |
| `dataset` | introduces a dataset | the baselines that it reports, if any |
| `thesis` | is a doctoral or master's thesis | the values that it reports and that no listed paper of the same author reports, each with `method` |

A work that is only partly about the topic of its folder, for example a thesis on face analysis with one chapter on age estimation, is marked `coverage: partial`, and its notes name the part.

A method can therefore have several values on one dataset: the value of its own paper, and the values of the comparative studies that ran it again.

## How a paper is linked to what TysirAI tested

1. `tysirai_model` names the model of the TysirAI catalog that corresponds to the paper, or is `null`.
2. `dataset` is a dataset card of the catalog when one exists.
3. `protocol_id` is a protocol of the catalog only when the paper uses the same protocol; `protocol_stated` always keeps the words of the paper.

From these three fields, the build (`tools/build.py`) adds to each reported value our value on the same dataset and metric, read from the published leaderboard of the topic, the protocol match and a status:

| Status | Meaning |
|---|---|
| `reproduced` | our model, the same protocol, and our value is within 5 % of the reported one (for a cumulative score or an accuracy, within 1 percentage point) |
| `differs` | our model, the same protocol, and our value is farther |
| `not_comparable` | our model and the same dataset, but the protocol differs or is not stated as one of ours (`protocol_match` is `different` or `unknown`): both values are shown and not compared |
| `not_on_board` | our model, but the leaderboard has no value on this dataset |
| `no_board` | our model, but the topic has no leaderboard in `tools/boards.json` |
| `not_covered` | no model of ours for this paper |

Only the values of a method paper are joined. The values of a comparative study or of a thesis are never joined with our value of the method: a second run by other authors is another model.

## Build

```bash
uv run --no-project --with pyyaml python tools/build.py --out build
```

It writes `build/<topic>.json` (the papers, the values and the join, schema `literature-table/1`), `build/index.json` (the topics with their counts and the names of their datasets, the tasks and the modalities) and the static pages that read them: `build/index.html` (one card per task), `build/<topic>/index.html` (the table of a task) and `build/tasks/index.html` (the lists of tasks and modalities). The three are written from one file, [`tools/page.html`](tools/page.html), and take their colors and icons from the shared style of the TysirAI pages. The JSON files are the interface for other tools. Each push to `main`, and a weekly run, publishes the build with GitHub Pages: the first page at `https://tysirai.com/literature/`, the page of a task at `https://tysirai.com/literature/<topic>/`, the index at `https://tysirai.com/literature/index.json` and one table per topic, for example `https://tysirai.com/literature/facial-age-estimation.json` (the tables are also served under the earlier names `age.json` and `vlm.json`). The leaderboards read by the build are listed in [`tools/boards.json`](tools/boards.json): one base URL per topic that serves `board.json` and `results.jsonl`.

## Search for new papers

Every Monday, [`tools/find_new.py`](tools/find_new.py) searches arXiv for the papers of the last 15 days on each topic, with the query of [`tools/searches.json`](tools/searches.json), and drops those that already have a paper file (same arXiv identifier or same title) or that an earlier issue of the search already lists. When papers remain, the workflow opens an issue with the label `new papers` that lists them. The search is by words, so the list is a proposal: a person reads it, adds the papers that belong to the topic and dismisses the rest. Papers that are not on arXiv are not found by this search.

```bash
uv run --no-project --with pyyaml python tools/find_new.py --days 30
```

## Rules

1. Every value has its source (a table or a page) and a `checked` flag. `checked: true` means that a person compared the value with the paper. A value extracted by an LLM or an agent stays `checked: false` until then.
2. The protocol is written as the paper states it. Values under different protocols are not comparable, and the tables group them by protocol.
3. Only facts are stored: numbers, links and our own notes. No abstracts, figures or tables are copied.
4. CI validates every paper file against the schema and checks every dataset and protocol name against the catalog, at each pull request and every week.

## Status

The repository contains the schema, the template, the checks, the thirty-three topics `3d-object-detection`, `3d-semantic-segmentation`, `brain-tumor-classification`, `depth-completion`, `face-anti-spoofing`, `face-clustering`, `face-deepfake-detection`, `face-detection`, `face-parsing`, `face-recognition`, `face-tracking`, `facial-action-unit-detection`, `facial-age-estimation`, `facial-attribute-recognition`, `facial-expression-recognition`, `facial-gender-classification`, `facial-heart-rate-estimation`, `facial-kinship-verification`, `facial-landmark-localization`, `facial-micro-expression-recognition`, `facial-valence-arousal-estimation`, `gaze-estimation`, `gaze-following`, `head-pose-estimation`, `image-captioning`, `lip-reading`, `medical-image-classification`, `monocular-depth-estimation`, `scene-text-recognition`, `scene-text-visual-question-answering`, `video-temporal-grounding`, `visual-grounding`, `visual-question-answering`, and the build of the tables. The tables are mirrored on the Hub as the dataset [tysirai/literature](https://huggingface.co/datasets/tysirai/literature) (the paper files and the built JSON; this repository stays the source). The `literature` tool of the TysirAI MCP server reads the tables, and a weekly search opens an issue with new candidate papers. Still open: the values are not yet checked by a person, and the age papers without an open full text have no values. The work is tracked in [tysirai/tysirai#462](https://github.com/tysirai/tysirai/issues/462).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The content is released under the Apache License 2.0.

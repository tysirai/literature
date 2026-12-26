# Contributing

A contribution is a new paper, a new result of a listed paper, or a correction. All of them are pull requests. The general rules are in the [organization guide](https://github.com/tysirai/.github/blob/main/CONTRIBUTING.md); every commit is signed off (`git commit -s`).

## Choose the type

1. `method`: the paper proposes a method. `method` is its name, and `results` holds the values of this method only. When the paper releases several models under this name (the sizes of a model family), each result names its model in its own `method` field, as the paper writes it (for example `InternVL3-8B`). Such a result is not compared with `tysirai_model`, which names one model for the paper as a whole.
2. `comparative`: the paper runs several existing methods itself under one protocol. `method` is `null`. Each result names the evaluated method in its own `method` field; when the paper that proposed this method is listed, `method_paper` points to its file (for example `facial-age-estimation/2018-doe-somenet`).
3. `review`: the paper surveys the literature. `method` is `null` and `results` is empty. The notes state its scope.
4. `dataset`: the paper introduces a dataset. `method` is `null`, and `results` holds the baselines that it reports, with `method` in each result.

5. `thesis`: a doctoral or master's thesis. `venue` is the institution and `url` the page of the thesis when it has no DOI. `method` is `null`, and each result names its method. Record only the values that no listed paper of the same author reports; the notes name the chapters on the topic and the papers that the thesis includes.

When only a part of a work is about the topic of the folder, add `coverage: partial` to the `paper` block and name the part in the notes.

A paper that proposes a method and also compares it with values cited from other papers is a `method` paper: the cited values are not copied.

## Add a paper

1. Copy [`template.yaml`](template.yaml) to `<task>/<year>-<first-author>-<method>.yaml`, in lowercase with hyphens, for example `facial-age-estimation/2020-doe-somenet.yaml`. The folder has the name of the task in [`tasks.yaml`](https://github.com/tysirai/catalog/blob/main/tasks.yaml) of tysirai/catalog. A comparative study or a review takes a short name in place of the method, for example `facial-age-estimation/2021-doe-survey.yaml`.
2. Set `taxonomy.task` to the name of the folder. Read the definition of the task in `tasks.yaml` first: a paper belongs to the task whose definition covers it. A task that is not listed is first added to `tasks.yaml` in a pull request on [tysirai/catalog](https://github.com/tysirai/catalog), with the fields that the head of the file describes: its input modalities as names of [`modalities.yaml`](https://github.com/tysirai/catalog/blob/main/modalities.yaml), a definition that says what goes in, what comes out and where the task ends, and in `excludes` the names of the listed tasks that it is easily confused with. Its `name` names the modality when the task exists on another one (age from a face or from a voice), and a variant of a listed task is added as an alias.
3. Fill in the `paper` block. Write the authors with their full names, in the order of the paper. Give the DOI or the arXiv id when one exists (`2001.01234`, `2001.01234v2` or the old form `cs/0112017`).
4. Add one item to `results` for each reported value that you take from the paper:
   1. `dataset`: the name of the dataset card in [tysirai/catalog](https://github.com/tysirai/catalog/tree/main/datasets) (for example `AgeDB-Age`). When the dataset has no card, add its name to [`datasets.yaml`](datasets.yaml) in the same pull request and use that name.
   2. `protocol_stated`: the split and the setup, in the words of the paper. Write `not stated` when the paper does not say.
   3. `protocol_id`: leave `null` unless the paper uses exactly a protocol of the catalog, written `<name>@<version>` (for example `age/agedb@v1`).
   4. `metric` and `value`: one of the metrics below, with the value in its unit.

      | Metric | Meaning | Unit |
      |---|---|---|
      | `mae` | mean absolute error of the age. In `depth-completion`: the mean absolute error of the depth, in the unit that `protocol_stated` names. In `head-pose-estimation`: the mean absolute error of the head angles, averaged over yaw, pitch and roll. In `facial-heart-rate-estimation`: the mean absolute error of the heart rate. In `facial-beauty-prediction`: the mean absolute error of the beauty score, in the points of the scale of the dataset. In `3d-face-reconstruction`: the mean distance between the reference scan and the reconstructed face, in millimetres | years; millimetres or metres in `depth-completion`; degrees in `head-pose-estimation`; beats per minute in `facial-heart-rate-estimation` |
      | `cs@5` | cumulative score: the share of test images with an absolute error of at most 5 years (any threshold, `cs@3`, `cs@10`) | percent |
      | `accuracy` | in `facial-age-estimation`: accuracy of a classification into age groups, exact group. In `face-recognition`: the verification accuracy on the pairs of a test set (LFW, CFP-FP, AgeDB-30, CALFW, CPLFW). In `heterogeneous-face-recognition`: the rank-1 identification accuracy of probes of one modality against a gallery of the other. In `facial-expression-recognition`: share of the test images whose predicted expression class is the label (overall accuracy, not the mean of the class accuracies), with the number of classes in `protocol_stated`. In `facial-attribute-recognition`: the accuracy of the binary attributes, averaged over the 40 attributes of the benchmark. In `visual-question-answering` and `scene-text-visual-question-answering`: share of the questions of a benchmark answered correctly; for TextVQA, VQAv2, OK-VQA and VizWiz it is the VQA accuracy, where an answer scores by its agreement with the reference answers of the annotators. In `visual-grounding`: share of the referring expressions whose predicted box has an intersection over union of at least 0.5 with the reference box. In `video-temporal-grounding`: share of the sentences whose predicted moment has a temporal intersection over union with the reference of at least the threshold named in `protocol_stated` (recall at rank 1) In `brain-tumor-classification`: share of the test slices or volumes whose predicted class is the label In `facial-kinship-verification`: share of the test pairs (or parent and child groups) whose kinship decision is correct, for the relation named in `protocol_stated`. In `scene-text-recognition`: the word accuracy without a lexicon. In `facial-gender-classification`: the accuracy of the two-class gender label of the dataset. In `facial-micro-expression-recognition`: the share of test samples with the right class, with the number of classes in `protocol_stated`. In `medical-image-classification`: the accuracy on the test set of a MedMNIST set as the benchmark defines it (for the 14 labels of ChestMNIST, the share of correct binary decisions at the threshold 0.5). | percent |
      | `f1` | in `visual-question-answering`: F1 score of the answer yes, for a benchmark of yes/no questions (POPE). In `brain-tumor-classification`: the macro F1, the mean of the F1 scores of the classes. In `face-parsing`: the F1 score of the pixel labels, as the mean over the classes or, on Helen, over the merged inner components (Overall); `protocol_stated` says which. In `face-clustering`: the pairwise or the BCubed F-score of the clusters; `protocol_stated` says which. In `facial-micro-expression-recognition`: the macro F1 over the classes, which the papers call UF1 or F1-score | percent, or a ratio when `protocol_stated` says so |
      | `mme_score` | in `visual-question-answering`: the score of the MME benchmark, the accuracy plus the accuracy+ summed over the subtasks (perception at most 2000, cognition at most 800, their sum at most 2800) | points, as printed |
      | `anls` | in `visual-question-answering` and `scene-text-visual-question-answering`: the average normalized Levenshtein similarity between the answer and the reference, the metric of DocVQA | percent |
      | `judge_score` | in `visual-question-answering`: a score that a language model gives to an open answer as judge, for a benchmark that defines its result this way (MM-Vet, 0 to 100); the scale and the judge are in `protocol_stated` and in `datasets.yaml` | points on the scale of the benchmark, as printed |
      | `cider` | in `image-captioning`: the CIDEr score of a caption against the reference captions | points as printed, where papers print the score multiplied by 100 |
      | `miou` | in `video-temporal-grounding`: the mean temporal intersection over union between the predicted moment and the reference. In `face-parsing`: the mean over the classes of the intersection over union of the pixel labels. In `3d-semantic-segmentation`: the same mean over the classes, of the point labels | percent |
      | `apcer`, `bpcer`, `acer` | in `face-anti-spoofing`: the attack presentation classification error rate (the share of attacks accepted as live, of the worst attack type), the bona fide presentation classification error rate (the share of live faces rejected) and their mean, as ISO/IEC 30107-3 defines them and the protocols of OULU-NPU report them | percent |
      | `hter` | in `face-anti-spoofing`: the half total error rate, the mean of the false acceptance rate and the false rejection rate on the test set, at a threshold chosen on other data | percent |
      | `eer` | in `face-anti-spoofing`: the equal error rate, the error at the threshold where the false acceptance rate equals the false rejection rate | percent |
      | `auroc` | in `face-anti-spoofing`: the area under the ROC curve of the live or attack decision, which papers write AUC. In `face-deepfake-detection`: the area under the ROC curve of the real or fake decision, at the frame level or at the video level as `protocol_stated` says. In `gaze-following`: the AUC of the gaze target heatmap. In `medical-image-classification`: the area under the ROC curve on the test set of a MedMNIST set, which papers write AUC (averaged over the classes or the labels), in percent. | percent, or a ratio when `protocol_stated` says so |
      | `ap`, `ap@easy`, `ap@medium`, `ap@hard` | in `face-detection`: the average precision of the detected boxes, a box matching a face at an intersection over union of at least 0.5; on WIDER FACE it is given for the Easy, Medium and Hard subsets (`ap@easy`, `ap@medium`, `ap@hard`), on AFW and PASCAL Face for the whole set (`ap`). In `gaze-following`: the average precision of the decision whether the gaze target is inside the frame, on VideoAttentionTarget (`ap`) | percent; in `gaze-following` a ratio when `protocol_stated` says so |
      | `tar@far1e-4` | in `face-recognition`: the true accept rate of 1:1 verification at a false accept rate of 1e-4 (0.01%), on IJB-B and IJB-C; in `heterogeneous-face-recognition`: the verification rate across two modalities at that false accept rate; the card `tar_at_far` of the framework takes the false accept rate in whole percent, so this name has no card | percent |
      | `nme` | in `facial-landmark-localization`: the normalized mean error, the mean distance between the predicted and the reference points divided by a reference length (the distance between the outer eye corners, the distance between the pupils, the size of the face box or its diagonal); `protocol_stated` names the reference length. In `3d-face-reconstruction`: the mean distance between the points of the reconstructed and of the reference 3D face, divided by a reference length that `protocol_stated` names; lower is better | percent |
      | `failure_rate` | in `facial-landmark-localization`: the share of test images whose normalized error is above a threshold (often 10%, or 8% on 300W), named in `protocol_stated`; lower is better | percent |
      | `ced_auc` | in `facial-landmark-localization`: the area under the cumulative error distribution curve up to a threshold of the normalized error, named in `protocol_stated`, which papers write AUC | percent |
      | `mota` | in `face-tracking`: the multiple object tracking accuracy, which counts the missed faces, the false tracks and the identity switches against the number of annotated faces; it can be negative | percent |
      | `idf1` | in `face-tracking`: the identity F1 score, the F1 of the detections that keep the right identity over the video | percent |
      | `success_auc` | in `face-tracking`: the area under the success plot of a single-face tracker, the share of frames whose overlap with the reference box is above a threshold, for thresholds from 0 to 1 | percent |
      | `nds` | in `3d-object-detection`: the nuScenes detection score, a weighted sum of the mean average precision and of five error terms (translation, scale, orientation, velocity, attribute) | percent |
      | `map` | in `3d-object-detection`: the mean average precision over the classes of nuScenes, with matching by the distance between the box centres | percent |
      | `aph` | in `3d-object-detection`: the average precision weighted by the heading accuracy, on the Waymo Open Dataset | percent |
      | `rmse` | in `depth-completion` and `monocular-depth-estimation`: the root mean squared error of the depth. In `facial-valence-arousal-estimation`: the root mean squared error of the valence or of the arousal. In `facial-heart-rate-estimation`: the root mean squared error of the heart rate. In `facial-beauty-prediction`: the root mean squared error of the beauty score, in the points of the scale of the dataset. In `3d-face-reconstruction`: the root mean squared distance between the reconstructed face and the reference scan | in `facial-valence-arousal-estimation` the scale of the labels, which `protocol_stated` names; in `facial-heart-rate-estimation` beats per minute; in `3d-face-reconstruction` millimetres; else the unit that `protocol_stated` names (millimetres on the KITTI depth completion benchmark, metres elsewhere) |
      | `abs_rel` | in `depth-completion` and `monocular-depth-estimation`: the mean absolute relative error of the depth | ratio, or percent when `protocol_stated` says so |
      | `angular_error` | in `gaze-estimation`: the mean angle between the predicted and the reference gaze direction | degrees |
      | `wer` | in `lip-reading`: the word error rate of the recognized sentences (lower is better) | percent |
      | `uar` | in `facial-micro-expression-recognition`: the unweighted average recall, the mean of the recalls of the classes | percent |
      | `ccc` | in `facial-valence-arousal-estimation`: the concordance correlation coefficient between the predicted and the reference values, for valence, for arousal or their mean; `protocol_stated` says which | a ratio from -1 to 1, as printed |
      | `median_error` | in `3d-face-reconstruction`: the median distance between the points of the reference scan and the reconstructed face, the ranking measure of the NoW benchmark; lower is better | millimetres |
      | `tar@far1e-3` | in `heterogeneous-face-recognition`: the verification rate across two modalities at a false accept rate of 1e-3 (0.1%) | percent |
      | `tar@far1e-2` | in `heterogeneous-face-recognition`: the verification rate across two modalities at a false accept rate of 1e-2 (1%) | percent |
      | `pcc` | in `facial-beauty-prediction`: the Pearson correlation coefficient between the predicted and the rated beauty scores; higher is better | none (between -1 and 1) |
      | `accuracy_one_off` | in `facial-age-estimation`: the accuracy over age groups, where an error of one adjacent group counts as correct | percent |
      | `epsilon_error` | the error of the ChaLearn apparent age challenges, which weights each error by the standard deviation of the votes of the annotators; lower is better | a number between 0 and 1 |

      A cumulative score is recorded only when the paper gives it as a number, not when it is only a curve. A paper that writes 0.83 is recorded as 83. A score that counts the correct answers of a benchmark of 1,000 questions (OCRBench) is an accuracy: a paper that writes 822 is recorded as 82.2, and `protocol_stated` keeps the printed number. A new metric is added to this table and to the schema in the same pull request, and it needs a [metric card](https://github.com/tysirai/tysirai/blob/main/docs/reference/metrics.md) in TysirAI: `tools/check_metrics.py` refuses a name without one. The exception is a score that papers report and that no scorer of TysirAI computes yet (`mme_score`, `anls`, `acer`, `hter`): it is listed in `NO_CARD` of `tools/build.py` with the reason in the pull request, the check skips it, and it leaves the list when its card exists. In `facial-age-estimation`, `accuracy` and `accuracy_one_off` are the cards `class_accuracy` and `one_off`, and in `brain-tumor-classification` `f1` is the card `f1_macro`; the map per topic is `CARD_OF` in `tools/build.py`.
   5. `source`: the table or the page of the value.
   6. `checked`: `true` only if you compared the value with the paper yourself.
5. Leave `tysirai_model` as `null` unless the model is published under [huggingface.co/tysirai](https://huggingface.co/tysirai).
6. Run the checks, then open the pull request.

## Run the checks

```bash
git add .                      # pre-commit reads only the files that git tracks
uvx pre-commit run --all-files
git clone --depth 1 https://github.com/tysirai/catalog _catalog    # the first time
git -C _catalog pull           # the next times, to check against the current catalog
uv run --no-project --with pyyaml python tools/check_catalog.py _catalog
git clone --depth 1 https://github.com/tysirai/tysirai _tysirai    # the first time, for the metric cards
uv run --no-project --with pyyaml python tools/check_metrics.py _tysirai
```

## What is not accepted

1. A value without a source, or a value that the paper does not report (for example a value read from a plot, or a value from another paper that cites it). A result reproduced by a third paper is added in the file of that third paper, with a note.
2. Copied text, figures or tables of a paper. Notes are written in your own words.
3. Judgements on a paper. Notes state facts that a reader needs to compare the value, for example the pretraining data or a different test subset.

## Correct a value

Open a pull request that changes the value and names the table or the page in its description. Set `checked: true` if you compared it with the paper.

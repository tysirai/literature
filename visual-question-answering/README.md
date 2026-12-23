# Vision-language models

Papers on vision-language models and the results they report on fixed benchmarks: 82 works (68 method papers, 14 dataset papers) and 2036 values, 201 on MMMU, 153 on POPE, 203 on Video-MME, 349 on MMBench, 193 on MME, 134 on SEED-Bench, 102 on MVBench, 126 on MLVU, 112 on LongVideoBench, 88 on MMStar, 152 on MathVista, 107 on OCRBench and 116 on ChartQA. A paper that releases several models gives one value per model, named in `method` of the result. The built table is at [tysirai.com/literature](https://tysirai.com/literature/). The work is tracked in [tysirai/tysirai#462](https://github.com/tysirai/tysirai/issues/462).

1. MMMU (Massive Multi-discipline Multimodal Understanding). The metric is the overall accuracy (`accuracy`, in percent) on the validation set or on the test set; the split is the first words of `protocol_stated` (`Validation set.`, `Test set.` or `Split not stated.`). The scores per discipline and MMMU-Pro are not recorded.
2. POPE (Polling-based Object Probing Evaluation), yes/no questions on objects in MSCOCO images. The metrics are the accuracy (`accuracy`) and the F1 score (`f1`), both in percent; the setting is the first words of `protocol_stated` (`Random.`, `Popular.`, `Adversarial.`, `Average of the three settings.` or `Setting not stated.`). Precision, recall, the yes ratio and the A-OKVQA and GQA variants are not recorded. A paper on a decoding or correction method gives one value per base model, with `method` written as `method (base model)`.
3. Video-MME, multiple-choice questions on short, medium and long videos. The metric is the overall accuracy (`accuracy`, in percent) over all videos; the subtitle setting is the first words of `protocol_stated` (`Without subtitles.`, `With subtitles.` or `Subtitles not stated.`), followed by the number of frames when the paper states it. The values per duration and per task are not recorded. A model evaluated at several frame counts has one value per frame count.
4. MMBench, multiple-choice questions on images. The metric is the overall score (`accuracy`, in percent); the scores per ability, MMBench-Video and the multilingual variants are not recorded. `protocol_stated` starts with the variant and the split, written `variant, split.`: the variant is `English`, `Chinese`, `English V1.1`, `Chinese V1.1`, `V1.1 language not stated` or `Variant not stated`, and the split is `test`, `dev` or `split not stated`. A plain MMBench column counts as English only when the paper says so or prints a Chinese column next to it.
5. MME, yes/no questions on images in 14 subtasks. The metric is the MME score (`mme_score`, in points as printed, not in percent): per subtask the accuracy plus the accuracy+ (both answers of an image correct), summed over the subtasks. The score is the first words of `protocol_stated`: `Perception.` (10 subtasks, at most 2000 points), `Cognition.` (4 subtasks, at most 800 points), `Sum of perception and cognition.` (at most 2800 points) or `Part not stated.` when a paper prints an MME number without naming the score. The scores per subtask, a score on a subset of the subtasks and a score rescaled to 100 are not recorded. `mme_score` has no metric card in TysirAI yet, so the table build joins no board value with it.
6. SEED-Bench, multiple-choice questions in 12 dimensions, 9 on images and 3 on videos. The metric is the accuracy (`accuracy`, in percent) averaged over a part of the benchmark; the part is the first word of `protocol_stated`: `Image.` (the 9 image dimensions), `Video.` (the 3 video dimensions), `All.` (all 12 dimensions) or `Part not stated.` when a paper prints one SEED-Bench number without naming the part. The accuracy per dimension is not recorded, and neither are SEED-Bench-2, SEED-Bench-2-Plus and SEED-Bench-H, which are other benchmarks.
7. MVBench, multiple-choice questions on videos in 20 tasks of temporal understanding. The metric is the accuracy (`accuracy`, in percent) averaged over the 20 tasks; `protocol_stated` gives the column and, when the paper states it, the number of frames. The accuracy per task is not recorded. A model evaluated at several frame counts in a main table has one value per frame count.
8. MLVU, a benchmark of long video understanding with multiple-choice tasks and generation tasks. The metric is the average accuracy of the multiple-choice tasks, called M-Avg (`accuracy`, in percent); the split is the first words of `protocol_stated` (`Dev.`, `Test.` or `Split not stated.`), followed by the number of frames when the paper states it. The dev set has 4 options per question and the test set 6, so the two are not comparable. The score of the generation tasks (G-Avg, in points) and the accuracy per task are not recorded.
9. LongVideoBench, multiple-choice questions on long videos with subtitles. The metric is the overall accuracy (`accuracy`, in percent); the split is the first words of `protocol_stated` (`Val.`, `Test.` or `Split not stated.`), followed by the number of frames when the paper states it. The accuracy per duration group and per question category is not recorded. LVBench is another benchmark and is not recorded.
10. MMStar, 1,500 multiple-choice questions on images that need the image to be answered, in six core capabilities. The metric is the overall accuracy (`accuracy`, in percent); `protocol_stated` gives the column and the setup the paper states. The accuracy per capability is not recorded, and neither are the multi-modal gain and leakage values of the MMStar paper, which are not accuracies.
11. MathVista, questions of mathematical reasoning on figures, charts and diagrams. The metric is the overall accuracy (`accuracy`, in percent); the subset is the first words of `protocol_stated` (`Testmini.`, `Test.` or `Split not stated.`). The accuracy per question type or reasoning type is not recorded. From the MathVista paper only the models that take the image as input are recorded, not its heuristic baselines, text-only and caption-fed models or the human row.
12. OCRBench, 1,000 questions on text in images (text recognition, scene text and document questions, key information extraction, handwritten mathematical expressions). The score is the number of correct answers, so the metric is the accuracy (`accuracy`, in percent). Papers print the score in points of 1000 or in percent; the form is the first words of `protocol_stated`: `Points of 1000. Printed as N.` when the paper prints points, recorded as N divided by 10, or `Percent.`. The scores per task are not recorded, and neither is OCRBench v2, which is another benchmark. From the OCRBench paper only its own evaluation (Table 3) is recorded, not the scores it lists from a leaderboard.
13. ChartQA, questions on charts, with a test set of 1,250 human-written and 1,250 machine-generated questions. The metric is the relaxed accuracy (a numeric answer within 5% of the reference counts as correct), averaged over the two halves (`accuracy`, in percent); the split is the first words of `protocol_stated` (`Test.` or `Split not stated.`). The values of one half alone, values on the validation set and values scored with exact match are not recorded. From the ChartQA paper the test column of its main table is recorded, with and without the gold data table.

Many model papers print one POPE number without saying whether it is the accuracy or the F1 score. Such a number is not recorded, since the metric would be a guess; the notes of the file give the table where it is printed. For this reason 11 of the 23 papers read for POPE have no POPE value.

Every value was read from the arXiv version named in the notes of its file, and none is checked by a person yet. The values of two papers on one model can differ, since the prompt, the answer format and the evaluation toolkit differ; `protocol_stated` gives what each paper says.

| File | Type | Authors | Year | Method | Values | MMMU | POPE | Video-MME | MMBench | MME | SEED-Bench | MVBench | MLVU | LongVideoBench | MMStar | MathVista | OCRBench | ChartQA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [`2022-masry-chartqa`](2022-masry-chartqa.yaml) | dataset | Masry et al. | 2022 |  | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| [`2023-bai-qwen-vl`](2023-bai-qwen-vl.yaml) | method | Bai et al. | 2023 | Qwen-VL | 10 | 0 | 0 | 0 | 0 | 2 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| [`2023-chen-shikra`](2023-chen-shikra.yaml) | method | Chen et al. | 2023 | Shikra | 6 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2023-li-pope`](2023-li-pope.yaml) | dataset | Li et al. | 2023 |  | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2023-li-seed-bench`](2023-li-seed-bench.yaml) | dataset | Li et al. | 2023 |  | 54 | 0 | 0 | 0 | 0 | 0 | 54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2023-lin-sphinx`](2023-lin-sphinx.yaml) | method | Lin et al. | 2023 | SPHINX | 18 | 0 | 0 | 0 | 6 | 6 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| [`2023-lu-mathvista`](2023-lu-mathvista.yaml) | dataset | Lu et al. | 2023 |  | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 |
| [`2023-ye-mplug-owl2`](2023-ye-mplug-owl2.yaml) | method | Ye et al. | 2023 | mPLUG-Owl2 | 10 | 0 | 6 | 0 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-abdin-phi-3`](2024-abdin-phi-3.yaml) | method | Abdin et al. | 2024 | Phi-3 | 5 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| [`2024-agrawal-pixtral-12b`](2024-agrawal-pixtral-12b.yaml) | method | Agrawal et al. | 2024 | Pixtral 12B | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| [`2024-cha-honeybee`](2024-cha-honeybee.yaml) | method | Cha et al. | 2024 | Honeybee | 34 | 0 | 0 | 0 | 6 | 21 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-chen-internvl1.5`](2024-chen-internvl1.5.yaml) | method | Chen et al. | 2024 | InternVL 1.5 | 8 | 1 | 0 | 0 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| [`2024-chen-internvl2.5`](2024-chen-internvl2.5.yaml) | method | Chen et al. | 2024 | InternVL 2.5 | 112 | 14 | 7 | 14 | 21 | 7 | 0 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| [`2024-chen-longvila`](2024-chen-longvila.yaml) | method | Chen et al. | 2024 | LongVILA | 6 | 0 | 0 | 4 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| [`2024-chen-mmstar`](2024-chen-mmstar.yaml) | dataset | Chen et al. | 2024 |  | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 0 | 0 | 0 |
| [`2024-chen-sharegpt4v`](2024-chen-sharegpt4v.yaml) | method | Chen et al. | 2024 | ShareGPT4V-7B | 5 | 0 | 0 | 0 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-chen-timemarker`](2024-chen-timemarker.yaml) | method | Chen et al. | 2024 | TimeMarker | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| [`2024-cheng-videollama2`](2024-cheng-videollama2.yaml) | method | Cheng et al. | 2024 | VideoLLaMA 2 | 20 | 0 | 0 | 13 | 0 | 0 | 0 | 5 | 2 | 0 | 0 | 0 | 0 | 0 |
| [`2024-chu-mobilevlm-v2`](2024-chu-mobilevlm-v2.yaml) | method | Chu et al. | 2024 | MobileVLM V2 | 6 | 0 | 0 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-dai-nvlm`](2024-dai-nvlm.yaml) | method | Dai et al. | 2024 | NVLM | 30 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 6 |
| [`2024-dong-internlm-xcomposer2-4khd`](2024-dong-internlm-xcomposer2-4khd.yaml) | method | Dong et al. | 2024 | InternLM-XComposer2-4KHD | 10 | 0 | 0 | 0 | 2 | 3 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| [`2024-dong-internlm-xcomposer2`](2024-dong-internlm-xcomposer2.yaml) | method | Dong et al. | 2024 | InternLM-XComposer2 | 8 | 0 | 0 | 0 | 2 | 3 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| [`2024-fei-video-ccam`](2024-fei-video-ccam.yaml) | method | Fei et al. | 2024 | Video-CCAM | 12 | 0 | 0 | 6 | 0 | 0 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| [`2024-he-bunny`](2024-he-bunny.yaml) | method | He et al. | 2024 | Bunny | 14 | 0 | 2 | 0 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-hong-cogvlm2`](2024-hong-cogvlm2.yaml) | method | Hong et al. | 2024 | CogVLM2 | 20 | 3 | 0 | 0 | 3 | 3 | 0 | 2 | 0 | 0 | 3 | 0 | 3 | 3 |
| [`2024-huang-opera`](2024-huang-opera.yaml) | method | Huang et al. | 2024 | OPERA | 6 | 0 | 4 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-laurencon-idefics2`](2024-laurencon-idefics2.yaml) | method | Laurençon et al. | 2024 | Idefics2 | 8 | 4 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| [`2024-leng-vcd`](2024-leng-vcd.yaml) | method | Leng et al. | 2024 | Visual Contrastive Decoding (VCD) | 36 | 0 | 30 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-li-aria`](2024-li-aria.yaml) | method | Li et al. | 2024 | Aria | 5 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| [`2024-li-llava-next-interleave`](2024-li-llava-next-interleave.yaml) | method | Li et al. | 2024 | LLaVA-NeXT-Interleave | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 3 |
| [`2024-li-llava-onevision`](2024-li-llava-onevision.yaml) | method | Li et al. | 2024 | LLaVA-OneVision | 68 | 6 | 0 | 6 | 6 | 12 | 6 | 3 | 6 | 5 | 6 | 6 | 0 | 6 |
| [`2024-li-monkey`](2024-li-monkey.yaml) | method | Li et al. | 2024 | Monkey | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| [`2024-li-mvbench`](2024-li-mvbench.yaml) | dataset | Li et al. | 2024 |  | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 17 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-li-videochat-flash`](2024-li-videochat-flash.yaml) | method | Li et al. | 2024 | VideoChat-Flash | 15 | 0 | 0 | 6 | 0 | 0 | 0 | 3 | 3 | 3 | 0 | 0 | 0 | 0 |
| [`2024-lin-vila`](2024-lin-vila.yaml) | method | Lin et al. | 2024 | VILA | 8 | 0 | 0 | 0 | 4 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-liu-llava-1.5`](2024-liu-llava-1.5.yaml) | method | Liu et al. | 2024 | LLaVA-1.5 | 27 | 0 | 9 | 0 | 6 | 3 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-liu-mmbench`](2024-liu-mmbench.yaml) | dataset | Liu et al. | 2024 |  | 120 | 0 | 0 | 0 | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-liu-ocrbench`](2024-liu-ocrbench.yaml) | dataset | Liu et al. | 2024 |  | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 0 |
| [`2024-liu-oryx`](2024-liu-oryx.yaml) | method | Liu et al. | 2024 | Oryx | 28 | 0 | 0 | 8 | 4 | 0 | 0 | 4 | 4 | 4 | 0 | 0 | 4 | 0 |
| [`2024-lu-deepseek-vl`](2024-lu-deepseek-vl.yaml) | method | Lu et al. | 2024 | DeepSeek-VL | 12 | 2 | 0 | 0 | 4 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | 2 | 0 |
| [`2024-lu-ovis`](2024-lu-ovis.yaml) | method | Lu et al. | 2024 | Ovis | 21 | 6 | 0 | 0 | 6 | 3 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | 0 |
| [`2024-mckinzie-mm1`](2024-mckinzie-mm1.yaml) | method | McKinzie et al. | 2024 | MM1 | 40 | 10 | 0 | 0 | 5 | 10 | 10 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| [`2024-shen-longvu`](2024-shen-longvu.yaml) | method | Shen et al. | 2024 | LongVU | 7 | 0 | 0 | 3 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| [`2024-shi-eagle`](2024-shi-eagle.yaml) | method | Shi et al. | 2024 | Eagle | 53 | 7 | 4 | 0 | 7 | 7 | 7 | 0 | 0 | 0 | 0 | 7 | 7 | 7 |
| [`2024-tong-cambrian-1`](2024-tong-cambrian-1.yaml) | method | Tong et al. | 2024 | Cambrian-1 | 24 | 6 | 0 | 0 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 3 | 3 |
| [`2024-wang-cogvlm`](2024-wang-cogvlm.yaml) | method | Wang et al. | 2024 | CogVLM | 4 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| [`2024-wang-qwen2-vl`](2024-wang-qwen2-vl.yaml) | method | Wang et al. | 2024 | Qwen2-VL | 36 | 3 | 0 | 6 | 9 | 3 | 0 | 3 | 0 | 0 | 3 | 3 | 3 | 3 |
| [`2024-wu-deepseek-vl2`](2024-wu-deepseek-vl2.yaml) | method | Wu et al. | 2024 | DeepSeek-VL2 | 27 | 3 | 0 | 0 | 9 | 3 | 0 | 0 | 0 | 0 | 3 | 3 | 3 | 3 |
| [`2024-wu-longvideobench`](2024-wu-longvideobench.yaml) | dataset | Wu et al. | 2024 |  | 46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 46 | 0 | 0 | 0 | 0 |
| [`2024-yao-minicpm-v`](2024-yao-minicpm-v.yaml) | method | Yao et al. | 2024 | MiniCPM-V | 18 | 3 | 0 | 0 | 6 | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 3 | 0 |
| [`2024-ye-mplug-owl3`](2024-ye-mplug-owl3.yaml) | method | Ye et al. | 2024 | mPLUG-Owl3 | 5 | 0 | 0 | 1 | 2 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| [`2024-yin-woodpecker`](2024-yin-woodpecker.yaml) | method | Yin et al. | 2024 | Woodpecker | 24 | 0 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-yue-mmmu`](2024-yue-mmmu.yaml) | dataset | Yue et al. | 2024 |  | 53 | 53 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2024-zhang-llava-video`](2024-zhang-llava-video.yaml) | method | Zhang et al. | 2024 | LLaVA-Video | 8 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 0 |
| [`2024-zhang-longva`](2024-zhang-longva.yaml) | method | Zhang et al. | 2024 | LongVA | 8 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| [`2024-zhou-tinyllava`](2024-zhou-tinyllava.yaml) | method | Zhou et al. | 2024 | TinyLLaVA | 4 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2025-bai-qwen2.5-vl`](2025-bai-qwen2.5-vl.yaml) | method | Bai et al. | 2025 | Qwen2.5-VL | 39 | 3 | 0 | 6 | 9 | 0 | 0 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| [`2025-bai-qwen3-vl`](2025-bai-qwen3-vl.yaml) | method | Bai et al. | 2025 | Qwen3-VL | 108 | 0 | 0 | 12 | 24 | 0 | 0 | 12 | 12 | 0 | 12 | 12 | 12 | 12 |
| [`2025-chen-florence-vl`](2025-chen-florence-vl.yaml) | method | Chen et al. | 2025 | Florence-VL | 38 | 2 | 0 | 0 | 10 | 10 | 2 | 0 | 0 | 0 | 5 | 5 | 2 | 2 |
| [`2025-cho-perceptionlm`](2025-cho-perceptionlm.yaml) | method | Cho et al. | 2025 | PerceptionLM | 18 | 0 | 0 | 3 | 0 | 0 | 3 | 3 | 3 | 3 | 0 | 0 | 3 | 0 |
| [`2025-deitke-molmo`](2025-deitke-molmo.yaml) | method | Deitke et al. | 2025 | Molmo | 12 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 4 |
| [`2025-fu-mme`](2025-fu-mme.yaml) | dataset | Fu et al. | 2025 |  | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2025-fu-video-mme`](2025-fu-video-mme.yaml) | dataset | Fu et al. | 2025 |  | 32 | 0 | 0 | 32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2025-gemma-team-gemma-3`](2025-gemma-team-gemma-3.yaml) | method | Gemma Team | 2025 | Gemma 3 | 12 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| [`2025-kimi-team-kimi-vl`](2025-kimi-team-kimi-vl.yaml) | method | Kimi Team | 2025 | Kimi-VL | 25 | 3 | 0 | 5 | 4 | 0 | 0 | 0 | 1 | 1 | 4 | 3 | 4 | 0 |
| [`2025-liu-nvila`](2025-liu-nvila.yaml) | method | Liu et al. | 2025 | NVILA | 27 | 8 | 0 | 3 | 0 | 0 | 4 | 1 | 1 | 2 | 0 | 4 | 0 | 4 |
| [`2025-marafioti-smolvlm`](2025-marafioti-smolvlm.yaml) | method | Marafioti et al. | 2025 | SmolVLM | 21 | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 3 | 3 | 3 | 3 |
| [`2025-shu-video-xl`](2025-shu-video-xl.yaml) | method | Shu et al. | 2025 | Video-XL | 12 | 0 | 0 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 0 | 0 | 0 | 0 |
| [`2025-wang-internvideo2.5`](2025-wang-internvideo2.5.yaml) | method | Wang et al. | 2025 | InternVideo2.5 | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| [`2025-wang-internvl3.5`](2025-wang-internvl3.5.yaml) | method | Wang et al. | 2025 | InternVL3.5 | 108 | 0 | 0 | 18 | 9 | 9 | 0 | 9 | 9 | 9 | 9 | 18 | 9 | 9 |
| [`2025-wang-longllava`](2025-wang-longllava.yaml) | method | Wang et al. | 2025 | LongLLaVA | 22 | 0 | 0 | 2 | 4 | 4 | 4 | 2 | 0 | 2 | 0 | 0 | 0 | 4 |
| [`2025-xu-slowfast-llava-1.5`](2025-xu-slowfast-llava-1.5.yaml) | method | Xu et al. | 2025 | SlowFast-LLaVA-1.5 | 24 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | 6 | 6 | 0 |
| [`2025-yu-minicpm-v-4.5`](2025-yu-minicpm-v-4.5.yaml) | method | Yu et al. | 2025 | MiniCPM-V 4.5 | 10 | 0 | 0 | 2 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| [`2025-yuan-tarsier2`](2025-yuan-tarsier2.yaml) | method | Yuan et al. | 2025 | Tarsier2 | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| [`2025-yue-mmmu-pro`](2025-yue-mmmu-pro.yaml) | dataset | Yue et al. | 2025 |  | 22 | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2025-zhang-videollama3`](2025-zhang-videollama3.yaml) | method | Zhang et al. | 2025 | VideoLLaMA3 | 18 | 0 | 0 | 4 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| [`2025-zhou-mlvu`](2025-zhou-mlvu.yaml) | dataset | Zhou et al. | 2025 |  | 45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 45 | 0 | 0 | 0 | 0 | 0 |
| [`2025-zhu-internvl3`](2025-zhu-internvl3.yaml) | method | Zhu et al. | 2025 | InternVL3 | 112 | 14 | 0 | 14 | 21 | 7 | 0 | 7 | 7 | 7 | 7 | 14 | 7 | 7 |
| [`2025-zohar-apollo`](2025-zohar-apollo.yaml) | method | Zohar et al. | 2025 | Apollo | 12 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | 0 | 0 | 0 |
| [`2026-li-mini-gemini`](2026-li-mini-gemini.yaml) | method | Li et al. | 2026 | Mini-Gemini | 36 | 0 | 0 | 0 | 9 | 18 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 |
| [`2026-lin-moe-llava`](2026-lin-moe-llava.yaml) | method | Lin et al. | 2026 | MoE-LLaVA | 40 | 0 | 30 | 0 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [`2026-liu-kangaroo`](2026-liu-kangaroo.yaml) | method | Liu et al. | 2026 | Kangaroo | 5 | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

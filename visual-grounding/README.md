# Visual grounding

Papers on vision-language models and the results they report on referring expression comprehension, where the model gives the box of the object that a text describes: 10 works (10 method papers) and 280 values, 105 on RefCOCO, 105 on RefCOCO+ and 70 on RefCOCOg. A file holds only the results of this task: a paper that also reports another task has a file with the same name in the folder of that task. The candidates so far are the papers of `visual-question-answering/`. No value is checked by a person yet.

1. RefCOCO, referring expressions on COCO images. The metric is the accuracy (`accuracy`, in percent): the share of the expressions whose predicted box has an intersection over union of at least 0.5 with the reference box. `protocol_stated` starts with the split: `Val.`, `TestA.`, `TestB.` or `Split not stated.`.
2. RefCOCO+, as RefCOCO, with expressions that do not use absolute location words. Same metric and the same first words of `protocol_stated`.
3. RefCOCOg, longer expressions on COCO images. Same metric. `protocol_stated` starts with the split: `Val.`, `Test.` or `Split not stated.`, and names the partition (UMD or Google) when the paper states it. An average over the splits of the three datasets is not recorded, and neither are segmentation masks (referring expression segmentation).

| File | Type | Authors | Year | Method | Values | RefCOCO | RefCOCO+ | RefCOCOg |
|---|---|---|---|---|---|---|---|---|
| [`2023-bai-qwen-vl`](2023-bai-qwen-vl.yaml) | method | Bai et al. | 2023 | Qwen-VL | 16 | 6 | 6 | 4 |
| [`2023-chen-shikra`](2023-chen-shikra.yaml) | method | Chen et al. | 2023 | Shikra | 16 | 6 | 6 | 4 |
| [`2023-lin-sphinx`](2023-lin-sphinx.yaml) | method | Lin et al. | 2023 | SPHINX | 24 | 9 | 9 | 6 |
| [`2024-chen-internvl2.5`](2024-chen-internvl2.5.yaml) | method | Chen et al. | 2024 | InternVL 2.5 | 16 | 6 | 6 | 4 |
| [`2024-wang-cogvlm`](2024-wang-cogvlm.yaml) | method | Wang et al. | 2024 | CogVLM | 8 | 3 | 3 | 2 |
| [`2024-wang-qwen2-vl`](2024-wang-qwen2-vl.yaml) | method | Wang et al. | 2024 | Qwen2-VL | 24 | 9 | 9 | 6 |
| [`2024-wu-deepseek-vl2`](2024-wu-deepseek-vl2.yaml) | method | Wu et al. | 2024 | DeepSeek-VL2 | 24 | 9 | 9 | 6 |
| [`2025-cho-perceptionlm`](2025-cho-perceptionlm.yaml) | method | Cho et al. | 2025 | PerceptionLM | 24 | 9 | 9 | 6 |
| [`2025-wang-internvl3.5`](2025-wang-internvl3.5.yaml) | method | Wang et al. | 2025 | InternVL3.5 | 72 | 27 | 27 | 18 |
| [`2025-zhu-internvl3`](2025-zhu-internvl3.yaml) | method | Zhu et al. | 2025 | InternVL3 | 56 | 21 | 21 | 14 |

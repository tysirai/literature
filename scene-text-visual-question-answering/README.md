# Visual question answering on scene text

Papers on vision-language models and the results they report on benchmarks of questions whose answer needs the text in the image to be read: 46 works (43 method papers, 3 dataset papers) and 298 values, 140 on DocVQA, 145 on TextVQA and 13 on ST-VQA. A file holds only the results of this task: a paper that also reports another task has a file with the same name in the folder of that task. The values were recorded in `visual-question-answering/` and moved here, since the task list names this task apart. A paper that releases several models gives one value per model, named in `method` of the result. No value is checked by a person yet.

1. DocVQA, questions on document images (the single-page task). The metric is the ANLS, the average normalized Levenshtein similarity between the answer and the reference (`anls`, in percent; a paper that prints 0.665 is recorded as 66.5). `protocol_stated` starts with the split (`Test.`, `Val.` or `Split not stated.`) and then says whether the paper names the metric: `ANLS stated.` or `Metric not named.`, for a paper that prints a DocVQA number and never says how it is scored. Such a number is recorded, since ANLS is the one official metric of the benchmark and its test set is scored by the benchmark server. A DocVQA number that a paper scores in another way and MP-DocVQA are not recorded; InfographicVQA is in `visual-question-answering/`. DocVQA is on document images and is kept in this folder with the two scene text benchmarks. `anls` has no metric card in TysirAI yet, so the table build joins no board value with it.
2. TextVQA, questions that need reading the text in an image. The metric is the VQA accuracy (`accuracy`, in percent). `protocol_stated` starts with the split (`Val.`, `Test.` or `Split not stated.`) and says when the paper states that OCR tokens were given to the model.
3. ST-VQA (Scene Text VQA), questions that need the text in natural scene images. The metric is the ANLS (`anls`, in percent; a paper that prints 0.272 is recorded as 27.2). As for DocVQA, `protocol_stated` starts with the split (`Test.`, `Val.` or `Split not stated.`) and then says whether the paper names the metric (`ANLS stated.` or `Metric not named.`). A number that a paper scores in another way is not recorded.

| File | Type | Authors | Year | Method | Values | DocVQA | TextVQA | ST-VQA |
|---|---|---|---|---|---|---|---|---|
| [`2019-biten-st-vqa`](2019-biten-st-vqa.yaml) | dataset | Biten et al. | 2019 |  | 12 | 0 | 0 | 12 |
| [`2019-singh-textvqa`](2019-singh-textvqa.yaml) | dataset | Singh et al. | 2019 |  | 13 | 0 | 13 | 0 |
| [`2021-mathew-docvqa`](2021-mathew-docvqa.yaml) | dataset | Mathew et al. | 2021 |  | 15 | 15 | 0 | 0 |
| [`2023-bai-qwen-vl`](2023-bai-qwen-vl.yaml) | method | Bai et al. | 2023 | Qwen-VL | 4 | 2 | 2 | 0 |
| [`2023-lin-sphinx`](2023-lin-sphinx.yaml) | method | Lin et al. | 2023 | SPHINX | 3 | 0 | 3 | 0 |
| [`2023-ye-mplug-owl2`](2023-ye-mplug-owl2.yaml) | method | Ye et al. | 2023 | mPLUG-Owl2 | 2 | 0 | 2 | 0 |
| [`2024-agrawal-pixtral-12b`](2024-agrawal-pixtral-12b.yaml) | method | Agrawal et al. | 2024 | Pixtral 12B | 1 | 1 | 0 | 0 |
| [`2024-chen-internvl1.5`](2024-chen-internvl1.5.yaml) | method | Chen et al. | 2024 | InternVL 1.5 | 2 | 1 | 1 | 0 |
| [`2024-chen-internvl2.5`](2024-chen-internvl2.5.yaml) | method | Chen et al. | 2024 | InternVL 2.5 | 14 | 7 | 7 | 0 |
| [`2024-chu-mobilevlm-v2`](2024-chu-mobilevlm-v2.yaml) | method | Chu et al. | 2024 | MobileVLM V2 | 4 | 0 | 4 | 0 |
| [`2024-dai-nvlm`](2024-dai-nvlm.yaml) | method | Dai et al. | 2024 | NVLM | 12 | 6 | 6 | 0 |
| [`2024-dong-internlm-xcomposer2-4khd`](2024-dong-internlm-xcomposer2-4khd.yaml) | method | Dong et al. | 2024 | InternLM-XComposer2-4KHD | 2 | 1 | 1 | 0 |
| [`2024-hong-cogvlm2`](2024-hong-cogvlm2.yaml) | method | Hong et al. | 2024 | CogVLM2 | 6 | 3 | 3 | 0 |
| [`2024-laurencon-idefics2`](2024-laurencon-idefics2.yaml) | method | Laurençon et al. | 2024 | Idefics2 | 5 | 2 | 3 | 0 |
| [`2024-li-llava-next-interleave`](2024-li-llava-next-interleave.yaml) | method | Li et al. | 2024 | LLaVA-NeXT-Interleave | 3 | 3 | 0 | 0 |
| [`2024-li-llava-onevision`](2024-li-llava-onevision.yaml) | method | Li et al. | 2024 | LLaVA-OneVision | 12 | 12 | 0 | 0 |
| [`2024-li-monkey`](2024-li-monkey.yaml) | method | Li et al. | 2024 | Monkey | 3 | 1 | 1 | 1 |
| [`2024-lin-vila`](2024-lin-vila.yaml) | method | Lin et al. | 2024 | VILA | 2 | 0 | 2 | 0 |
| [`2024-liu-llava-1.5`](2024-liu-llava-1.5.yaml) | method | Liu et al. | 2024 | LLaVA-1.5 | 3 | 0 | 3 | 0 |
| [`2024-liu-oryx`](2024-liu-oryx.yaml) | method | Liu et al. | 2024 | Oryx | 8 | 4 | 4 | 0 |
| [`2024-mckinzie-mm1`](2024-mckinzie-mm1.yaml) | method | McKinzie et al. | 2024 | MM1 | 5 | 0 | 5 | 0 |
| [`2024-shi-eagle`](2024-shi-eagle.yaml) | method | Shi et al. | 2024 | Eagle | 10 | 3 | 7 | 0 |
| [`2024-tong-cambrian-1`](2024-tong-cambrian-1.yaml) | method | Tong et al. | 2024 | Cambrian-1 | 6 | 3 | 3 | 0 |
| [`2024-wang-cogvlm`](2024-wang-cogvlm.yaml) | method | Wang et al. | 2024 | CogVLM | 1 | 0 | 1 | 0 |
| [`2024-wang-qwen2-vl`](2024-wang-qwen2-vl.yaml) | method | Wang et al. | 2024 | Qwen2-VL | 6 | 3 | 3 | 0 |
| [`2024-wu-deepseek-vl2`](2024-wu-deepseek-vl2.yaml) | method | Wu et al. | 2024 | DeepSeek-VL2 | 6 | 3 | 3 | 0 |
| [`2024-yao-minicpm-v`](2024-yao-minicpm-v.yaml) | method | Yao et al. | 2024 | MiniCPM-V | 6 | 3 | 3 | 0 |
| [`2024-ye-mplug-owl3`](2024-ye-mplug-owl3.yaml) | method | Ye et al. | 2024 | mPLUG-Owl3 | 1 | 0 | 1 | 0 |
| [`2024-zhang-longva`](2024-zhang-longva.yaml) | method | Zhang et al. | 2024 | LongVA | 1 | 1 | 0 | 0 |
| [`2024-zhou-tinyllava`](2024-zhou-tinyllava.yaml) | method | Zhou et al. | 2024 | TinyLLaVA | 2 | 0 | 2 | 0 |
| [`2025-bai-qwen2.5-vl`](2025-bai-qwen2.5-vl.yaml) | method | Bai et al. | 2025 | Qwen2.5-VL | 6 | 3 | 3 | 0 |
| [`2025-bai-qwen3-vl`](2025-bai-qwen3-vl.yaml) | method | Bai et al. | 2025 | Qwen3-VL | 12 | 12 | 0 | 0 |
| [`2025-chen-florence-vl`](2025-chen-florence-vl.yaml) | method | Chen et al. | 2025 | Florence-VL | 4 | 2 | 2 | 0 |
| [`2025-cho-perceptionlm`](2025-cho-perceptionlm.yaml) | method | Cho et al. | 2025 | PerceptionLM | 3 | 0 | 3 | 0 |
| [`2025-deitke-molmo`](2025-deitke-molmo.yaml) | method | Deitke et al. | 2025 | Molmo | 8 | 4 | 4 | 0 |
| [`2025-gemma-team-gemma-3`](2025-gemma-team-gemma-3.yaml) | method | Gemma Team | 2025 | Gemma 3 | 18 | 9 | 9 | 0 |
| [`2025-liu-nvila`](2025-liu-nvila.yaml) | method | Liu et al. | 2025 | NVILA | 8 | 4 | 4 | 0 |
| [`2025-marafioti-smolvlm`](2025-marafioti-smolvlm.yaml) | method | Marafioti et al. | 2025 | SmolVLM | 3 | 3 | 0 | 0 |
| [`2025-wang-internvl3.5`](2025-wang-internvl3.5.yaml) | method | Wang et al. | 2025 | InternVL3.5 | 18 | 9 | 9 | 0 |
| [`2025-wang-longllava`](2025-wang-longllava.yaml) | method | Wang et al. | 2025 | LongLLaVA | 4 | 4 | 0 | 0 |
| [`2025-xu-slowfast-llava-1.5`](2025-xu-slowfast-llava-1.5.yaml) | method | Xu et al. | 2025 | SlowFast-LLaVA-1.5 | 12 | 6 | 6 | 0 |
| [`2025-yu-minicpm-v-4.5`](2025-yu-minicpm-v-4.5.yaml) | method | Yu et al. | 2025 | MiniCPM-V 4.5 | 2 | 1 | 1 | 0 |
| [`2025-zhang-videollama3`](2025-zhang-videollama3.yaml) | method | Zhang et al. | 2025 | VideoLLaMA3 | 2 | 2 | 0 | 0 |
| [`2025-zhu-internvl3`](2025-zhu-internvl3.yaml) | method | Zhu et al. | 2025 | InternVL3 | 14 | 7 | 7 | 0 |
| [`2026-li-mini-gemini`](2026-li-mini-gemini.yaml) | method | Li et al. | 2026 | Mini-Gemini | 9 | 0 | 9 | 0 |
| [`2026-lin-moe-llava`](2026-lin-moe-llava.yaml) | method | Lin et al. | 2026 | MoE-LLaVA | 5 | 0 | 5 | 0 |

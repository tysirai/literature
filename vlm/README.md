# Vision-language models

Papers on vision-language models and the results they report on fixed benchmarks: 43 works (40 method papers, 3 dataset papers) and 354 values, 201 on MMMU and 153 on POPE. A paper that releases several models gives one value per model, named in `method` of the result. The built table is at [tysirai.com/literature](https://tysirai.com/literature/). The work is tracked in [tysirai/tysirai#462](https://github.com/tysirai/tysirai/issues/462).

1. MMMU (Massive Multi-discipline Multimodal Understanding). The metric is the overall accuracy (`accuracy`, in percent) on the validation set or on the test set; the split is the first words of `protocol_stated` (`Validation set.`, `Test set.` or `Split not stated.`). The scores per discipline and MMMU-Pro are not recorded.
2. POPE (Polling-based Object Probing Evaluation), yes/no questions on objects in MSCOCO images. The metrics are the accuracy (`accuracy`) and the F1 score (`f1`), both in percent; the setting is the first words of `protocol_stated` (`Random.`, `Popular.`, `Adversarial.`, `Average of the three settings.` or `Setting not stated.`). Precision, recall, the yes ratio and the A-OKVQA and GQA variants are not recorded. A paper on a decoding or correction method gives one value per base model, with `method` written as `method (base model)`.

Many model papers print one POPE number without saying whether it is the accuracy or the F1 score. Such a number is not recorded, since the metric would be a guess; the notes of the file give the table where it is printed. For this reason 11 of the 23 papers read for POPE have no POPE value.

Every value was read from the arXiv version named in the notes of its file, and none is checked by a person yet. The values of two papers on one model can differ, since the prompt, the answer format and the evaluation toolkit differ; `protocol_stated` gives what each paper says.

| File | Type | Authors | Year | Method | Values | MMMU | POPE |
|---|---|---|---|---|---|---|---|
| [`2023-chen-shikra`](2023-chen-shikra.yaml) | method | Chen et al. | 2023 | Shikra | 6 | 0 | 6 |
| [`2023-li-pope`](2023-li-pope.yaml) | dataset | Li et al. | 2023 |  | 30 | 0 | 30 |
| [`2023-lin-sphinx`](2023-lin-sphinx.yaml) | method | Lin et al. | 2023 | SPHINX | 0 | 0 | 0 |
| [`2023-ye-mplug-owl2`](2023-ye-mplug-owl2.yaml) | method | Ye et al. | 2023 | mPLUG-Owl2 | 6 | 0 | 6 |
| [`2024-abdin-phi-3`](2024-abdin-phi-3.yaml) | method | Abdin et al. | 2024 | Phi-3 | 1 | 1 | 0 |
| [`2024-agrawal-pixtral-12b`](2024-agrawal-pixtral-12b.yaml) | method | Agrawal et al. | 2024 | Pixtral 12B | 1 | 1 | 0 |
| [`2024-cha-honeybee`](2024-cha-honeybee.yaml) | method | Cha et al. | 2024 | Honeybee | 0 | 0 | 0 |
| [`2024-chen-internvl1.5`](2024-chen-internvl1.5.yaml) | method | Chen et al. | 2024 | InternVL 1.5 | 1 | 1 | 0 |
| [`2024-chen-internvl2.5`](2024-chen-internvl2.5.yaml) | method | Chen et al. | 2024 | InternVL 2.5 | 21 | 14 | 7 |
| [`2024-chu-mobilevlm-v2`](2024-chu-mobilevlm-v2.yaml) | method | Chu et al. | 2024 | MobileVLM V2 | 0 | 0 | 0 |
| [`2024-dai-nvlm`](2024-dai-nvlm.yaml) | method | Dai et al. | 2024 | NVLM | 12 | 12 | 0 |
| [`2024-he-bunny`](2024-he-bunny.yaml) | method | He et al. | 2024 | Bunny | 2 | 0 | 2 |
| [`2024-hong-cogvlm2`](2024-hong-cogvlm2.yaml) | method | Hong et al. | 2024 | CogVLM2 | 3 | 3 | 0 |
| [`2024-huang-opera`](2024-huang-opera.yaml) | method | Huang et al. | 2024 | OPERA | 4 | 0 | 4 |
| [`2024-laurencon-idefics2`](2024-laurencon-idefics2.yaml) | method | Laurençon et al. | 2024 | Idefics2 | 4 | 4 | 0 |
| [`2024-leng-vcd`](2024-leng-vcd.yaml) | method | Leng et al. | 2024 | Visual Contrastive Decoding (VCD) | 30 | 0 | 30 |
| [`2024-li-aria`](2024-li-aria.yaml) | method | Li et al. | 2024 | Aria | 1 | 1 | 0 |
| [`2024-li-llava-next-interleave`](2024-li-llava-next-interleave.yaml) | method | Li et al. | 2024 | LLaVA-NeXT-Interleave | 0 | 0 | 0 |
| [`2024-li-llava-onevision`](2024-li-llava-onevision.yaml) | method | Li et al. | 2024 | LLaVA-OneVision | 6 | 6 | 0 |
| [`2024-liu-llava-1.5`](2024-liu-llava-1.5.yaml) | method | Liu et al. | 2024 | LLaVA-1.5 | 9 | 0 | 9 |
| [`2024-lu-deepseek-vl`](2024-lu-deepseek-vl.yaml) | method | Lu et al. | 2024 | DeepSeek-VL | 2 | 2 | 0 |
| [`2024-lu-ovis`](2024-lu-ovis.yaml) | method | Lu et al. | 2024 | Ovis | 6 | 6 | 0 |
| [`2024-mckinzie-mm1`](2024-mckinzie-mm1.yaml) | method | McKinzie et al. | 2024 | MM1 | 10 | 10 | 0 |
| [`2024-shi-eagle`](2024-shi-eagle.yaml) | method | Shi et al. | 2024 | Eagle | 11 | 7 | 4 |
| [`2024-tong-cambrian-1`](2024-tong-cambrian-1.yaml) | method | Tong et al. | 2024 | Cambrian-1 | 6 | 6 | 0 |
| [`2024-wang-cogvlm`](2024-wang-cogvlm.yaml) | method | Wang et al. | 2024 | CogVLM | 1 | 0 | 1 |
| [`2024-wang-qwen2-vl`](2024-wang-qwen2-vl.yaml) | method | Wang et al. | 2024 | Qwen2-VL | 3 | 3 | 0 |
| [`2024-wu-deepseek-vl2`](2024-wu-deepseek-vl2.yaml) | method | Wu et al. | 2024 | DeepSeek-VL2 | 3 | 3 | 0 |
| [`2024-yao-minicpm-v`](2024-yao-minicpm-v.yaml) | method | Yao et al. | 2024 | MiniCPM-V | 3 | 3 | 0 |
| [`2024-ye-mplug-owl3`](2024-ye-mplug-owl3.yaml) | method | Ye et al. | 2024 | mPLUG-Owl3 | 0 | 0 | 0 |
| [`2024-yin-woodpecker`](2024-yin-woodpecker.yaml) | method | Yin et al. | 2024 | Woodpecker | 24 | 0 | 24 |
| [`2024-yue-mmmu`](2024-yue-mmmu.yaml) | dataset | Yue et al. | 2024 |  | 53 | 53 | 0 |
| [`2024-zhou-tinyllava`](2024-zhou-tinyllava.yaml) | method | Zhou et al. | 2024 | TinyLLaVA | 0 | 0 | 0 |
| [`2025-bai-qwen2.5-vl`](2025-bai-qwen2.5-vl.yaml) | method | Bai et al. | 2025 | Qwen2.5-VL | 3 | 3 | 0 |
| [`2025-chen-florence-vl`](2025-chen-florence-vl.yaml) | method | Chen et al. | 2025 | Florence-VL | 2 | 2 | 0 |
| [`2025-deitke-molmo`](2025-deitke-molmo.yaml) | method | Deitke et al. | 2025 | Molmo | 4 | 4 | 0 |
| [`2025-gemma-team-gemma-3`](2025-gemma-team-gemma-3.yaml) | method | Gemma Team | 2025 | Gemma 3 | 6 | 6 | 0 |
| [`2025-kimi-team-kimi-vl`](2025-kimi-team-kimi-vl.yaml) | method | Kimi Team | 2025 | Kimi-VL | 3 | 3 | 0 |
| [`2025-liu-nvila`](2025-liu-nvila.yaml) | method | Liu et al. | 2025 | NVILA | 8 | 8 | 0 |
| [`2025-marafioti-smolvlm`](2025-marafioti-smolvlm.yaml) | method | Marafioti et al. | 2025 | SmolVLM | 3 | 3 | 0 |
| [`2025-yue-mmmu-pro`](2025-yue-mmmu-pro.yaml) | dataset | Yue et al. | 2025 |  | 22 | 22 | 0 |
| [`2025-zhu-internvl3`](2025-zhu-internvl3.yaml) | method | Zhu et al. | 2025 | InternVL3 | 14 | 14 | 0 |
| [`2026-lin-moe-llava`](2026-lin-moe-llava.yaml) | method | Lin et al. | 2026 | MoE-LLaVA | 30 | 0 | 30 |

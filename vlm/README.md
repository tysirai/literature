# Vision-language models

Papers on vision-language models and the results they report on fixed benchmarks: 28 works (26 method papers, 2 dataset papers) and 201 values. The first benchmark is MMMU (Massive Multi-discipline Multimodal Understanding). The metric is the overall accuracy (`accuracy`, in percent) on the validation set or on the test set; the split is the first words of `protocol_stated` (`Validation set.`, `Test set.` or `Split not stated.`). The scores per discipline, MMMU-Pro and other benchmarks are not recorded. A paper that releases several models gives one value per model, named in `method` of the result. The built table is at [tysirai.com/literature](https://tysirai.com/literature/). The work is tracked in [tysirai/tysirai#462](https://github.com/tysirai/tysirai/issues/462).

Every value was read from the arXiv version named in the notes of its file, and none is checked by a person yet. The values of two papers on one model can differ, since the prompt, the answer format and the evaluation toolkit differ; `protocol_stated` gives what each paper says.

| File | Type | Authors | Year | Method | Values | Validation | Test | Split not stated |
|---|---|---|---|---|---|---|---|---|
| [`2024-abdin-phi-3`](2024-abdin-phi-3.yaml) | method | Abdin et al. | 2024 | Phi-3 | 1 | 1 | 0 | 0 |
| [`2024-agrawal-pixtral-12b`](2024-agrawal-pixtral-12b.yaml) | method | Agrawal et al. | 2024 | Pixtral 12B | 1 | 0 | 0 | 1 |
| [`2024-chen-internvl1.5`](2024-chen-internvl1.5.yaml) | method | Chen et al. | 2024 | InternVL 1.5 | 1 | 1 | 0 | 0 |
| [`2024-chen-internvl2.5`](2024-chen-internvl2.5.yaml) | method | Chen et al. | 2024 | InternVL 2.5 | 14 | 7 | 7 | 0 |
| [`2024-dai-nvlm`](2024-dai-nvlm.yaml) | method | Dai et al. | 2024 | NVLM | 12 | 6 | 6 | 0 |
| [`2024-hong-cogvlm2`](2024-hong-cogvlm2.yaml) | method | Hong et al. | 2024 | CogVLM2 | 3 | 0 | 0 | 3 |
| [`2024-laurencon-idefics2`](2024-laurencon-idefics2.yaml) | method | Laurençon et al. | 2024 | Idefics2 | 4 | 2 | 2 | 0 |
| [`2024-li-aria`](2024-li-aria.yaml) | method | Li et al. | 2024 | Aria | 1 | 1 | 0 | 0 |
| [`2024-li-llava-next-interleave`](2024-li-llava-next-interleave.yaml) | method | Li et al. | 2024 | LLaVA-NeXT-Interleave | 0 | 0 | 0 | 0 |
| [`2024-li-llava-onevision`](2024-li-llava-onevision.yaml) | method | Li et al. | 2024 | LLaVA-OneVision | 6 | 6 | 0 | 0 |
| [`2024-lu-deepseek-vl`](2024-lu-deepseek-vl.yaml) | method | Lu et al. | 2024 | DeepSeek-VL | 2 | 0 | 0 | 2 |
| [`2024-lu-ovis`](2024-lu-ovis.yaml) | method | Lu et al. | 2024 | Ovis | 6 | 3 | 3 | 0 |
| [`2024-mckinzie-mm1`](2024-mckinzie-mm1.yaml) | method | McKinzie et al. | 2024 | MM1 | 10 | 5 | 5 | 0 |
| [`2024-shi-eagle`](2024-shi-eagle.yaml) | method | Shi et al. | 2024 | Eagle | 7 | 7 | 0 | 0 |
| [`2024-tong-cambrian-1`](2024-tong-cambrian-1.yaml) | method | Tong et al. | 2024 | Cambrian-1 | 6 | 6 | 0 | 0 |
| [`2024-wang-qwen2-vl`](2024-wang-qwen2-vl.yaml) | method | Wang et al. | 2024 | Qwen2-VL | 3 | 3 | 0 | 0 |
| [`2024-wu-deepseek-vl2`](2024-wu-deepseek-vl2.yaml) | method | Wu et al. | 2024 | DeepSeek-VL2 | 3 | 3 | 0 | 0 |
| [`2024-yao-minicpm-v`](2024-yao-minicpm-v.yaml) | method | Yao et al. | 2024 | MiniCPM-V | 3 | 3 | 0 | 0 |
| [`2024-yue-mmmu`](2024-yue-mmmu.yaml) | dataset | Yue et al. | 2024 |  | 53 | 28 | 25 | 0 |
| [`2025-bai-qwen2.5-vl`](2025-bai-qwen2.5-vl.yaml) | method | Bai et al. | 2025 | Qwen2.5-VL | 3 | 3 | 0 | 0 |
| [`2025-chen-florence-vl`](2025-chen-florence-vl.yaml) | method | Chen et al. | 2025 | Florence-VL | 2 | 0 | 0 | 2 |
| [`2025-deitke-molmo`](2025-deitke-molmo.yaml) | method | Deitke et al. | 2025 | Molmo | 4 | 4 | 0 | 0 |
| [`2025-gemma-team-gemma-3`](2025-gemma-team-gemma-3.yaml) | method | Gemma Team | 2025 | Gemma 3 | 6 | 6 | 0 | 0 |
| [`2025-kimi-team-kimi-vl`](2025-kimi-team-kimi-vl.yaml) | method | Kimi Team | 2025 | Kimi-VL | 3 | 3 | 0 | 0 |
| [`2025-liu-nvila`](2025-liu-nvila.yaml) | method | Liu et al. | 2025 | NVILA | 8 | 4 | 4 | 0 |
| [`2025-marafioti-smolvlm`](2025-marafioti-smolvlm.yaml) | method | Marafioti et al. | 2025 | SmolVLM | 3 | 0 | 0 | 3 |
| [`2025-yue-mmmu-pro`](2025-yue-mmmu-pro.yaml) | dataset | Yue et al. | 2025 |  | 22 | 22 | 0 | 0 |
| [`2025-zhu-internvl3`](2025-zhu-internvl3.yaml) | method | Zhu et al. | 2025 | InternVL3 | 14 | 0 | 0 | 14 |

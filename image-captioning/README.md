# Image captioning

Papers on vision-language models and the CIDEr scores they report on image captioning benchmarks: 8 works (8 method papers) and 41 values, 19 on COCO-Captions, 14 on NoCaps and 8 on Flickr30k-Captions. A file holds only the results of this task: a paper that also reports another task has a file with the same name in the folder of that task. The candidates so far are the papers of `visual-question-answering/`. No value is checked by a person yet.

1. COCO Captions, captions of COCO images. The metric is the CIDEr score (`cider`, in points as printed, where papers print the score multiplied by 100; a paper that prints 1.433 is recorded as 143.3 with the printed form in `protocol_stated`). `protocol_stated` starts with the split: `Karpathy test.`, `Val.`, `Test.` or `Split not stated.`, and says when the paper states that the model was fine-tuned on the dataset or evaluated zero-shot.
2. NoCaps, captions of images with objects that COCO does not name. The metric is the overall CIDEr score (`cider`). `protocol_stated` starts with the split: `Val.`, `Test.` or `Split not stated.`. The scores of the in-domain, near-domain and out-of-domain parts are not recorded.
3. Flickr30k, captions of Flickr images. The metric is the CIDEr score (`cider`). `protocol_stated` starts with the split: `Karpathy test.`, `Test.` or `Split not stated.`. BLEU, METEOR, ROUGE and SPICE are not recorded for any of the three, and neither are TextCaps, video captioning and image-text retrieval on the same images.

| File | Type | Authors | Year | Method | Values | COCO-Captions | NoCaps | Flickr30k-Captions |
|---|---|---|---|---|---|---|---|---|
| [`2023-bai-qwen-vl`](2023-bai-qwen-vl.yaml) | method | Bai et al. | 2023 | Qwen-VL | 4 | 0 | 2 | 2 |
| [`2023-ye-mplug-owl2`](2023-ye-mplug-owl2.yaml) | method | Ye et al. | 2023 | mPLUG-Owl2 | 2 | 1 | 0 | 1 |
| [`2024-laurencon-idefics2`](2024-laurencon-idefics2.yaml) | method | Laurençon et al. | 2024 | Idefics2 | 1 | 1 | 0 | 0 |
| [`2024-li-monkey`](2024-li-monkey.yaml) | method | Li et al. | 2024 | Monkey | 1 | 0 | 0 | 1 |
| [`2024-mckinzie-mm1`](2024-mckinzie-mm1.yaml) | method | McKinzie et al. | 2024 | MM1 | 14 | 7 | 7 | 0 |
| [`2024-wang-cogvlm`](2024-wang-cogvlm.yaml) | method | Wang et al. | 2024 | CogVLM | 4 | 1 | 2 | 1 |
| [`2025-cho-perceptionlm`](2025-cho-perceptionlm.yaml) | method | Cho et al. | 2025 | PerceptionLM | 9 | 3 | 3 | 3 |
| [`2025-gemma-team-gemma-3`](2025-gemma-team-gemma-3.yaml) | method | Gemma Team | 2025 | Gemma 3 | 6 | 6 | 0 | 0 |

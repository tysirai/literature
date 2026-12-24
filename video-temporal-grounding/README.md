# Video temporal grounding

Papers on vision-language models and the results they report on video temporal grounding, where the model gives the start and the end of the moment that a text describes: 6 works (6 method papers) and 27 values, 27 on Charades-STA. A file holds only the results of this task: a paper that also reports another task has a file with the same name in the folder of that task. The candidates so far are the papers of `visual-question-answering/`. No value is checked by a person yet.

1. Charades-STA, sentences that describe a moment of an indoor video. The metrics are the recall at rank 1 for a threshold on the temporal intersection over union, recorded as `accuracy` in percent (the share of the sentences whose predicted moment has an IoU with the reference of at least the threshold), and the mean IoU (`miou`, in percent). The first words of `protocol_stated` say which: `R@1, IoU 0.3.`, `R@1, IoU 0.5.`, `R@1, IoU 0.7.` or `mIoU.`, and then whether the paper states zero-shot or fine-tuned. Recall at rank 5, other thresholds and other benchmarks (QVHighlights, ActivityNet Captions) are not recorded.

| File | Type | Authors | Year | Method | Values | Charades-STA |
|---|---|---|---|---|---|---|
| [`2024-chen-timemarker`](2024-chen-timemarker.yaml) | method | Chen et al. | 2024 | TimeMarker | 4 | 4 |
| [`2024-li-videochat-flash`](2024-li-videochat-flash.yaml) | method | Li et al. | 2024 | VideoChat-Flash | 3 | 3 |
| [`2025-bai-qwen2.5-vl`](2025-bai-qwen2.5-vl.yaml) | method | Bai et al. | 2025 | Qwen2.5-VL | 3 | 3 |
| [`2025-bai-qwen3-vl`](2025-bai-qwen3-vl.yaml) | method | Bai et al. | 2025 | Qwen3-VL | 12 | 12 |
| [`2025-cho-perceptionlm`](2025-cho-perceptionlm.yaml) | method | Cho et al. | 2025 | PerceptionLM | 3 | 3 |
| [`2025-zhang-videollama3`](2025-zhang-videollama3.yaml) | method | Zhang et al. | 2025 | VideoLLaMA3 | 2 | 2 |

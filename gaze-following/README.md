# Gaze following

Papers on gaze following (gaze target detection), where a model finds the point of the scene that a person in the image looks at, and the results they report: 45 works (40 method papers, 2 comparative studies, 3 dataset papers) and 129 values (45 on GazeFollow, 84 on VideoAttentionTarget). 28 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Two datasets and two metrics are recorded, on the test sets.

1. `GazeFollow`: the AUC of the predicted heatmap against the annotated gaze points (`auroc`).
2. `VideoAttentionTarget`: the AUC of the heatmap for the frames with the target in the frame (`auroc`), and the average precision of the in-frame or out-of-frame decision (`ap`).

`protocol_stated` starts with `Test set.` and the scale of the value as the paper prints it (`Ratio.` or `Percent.`). The words of the paper follow: the backbone, extra inputs (depth, pose), pretraining, whether the head boxes are given or detected. Two values are comparable only when the scale and the source of the head boxes agree.

Not recorded: the distance errors (average, minimum and L2 distance), the angular error, other datasets (ChildPlay, GOO, VideoCoAtt), the measures of joint head and gaze detection. The estimation of the gaze direction without a scene target is the topic `gaze-estimation`. A method paper has the values of its final models only, at most three per dataset; each result names its model in `method` when there are several.

The works are the most cited candidates of two abstract searches on arXiv (2026-12-25, citation counts of Semantic Scholar), and a list of known papers matched by their title on arXiv, so papers without an arXiv copy are missing. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | GazeFollow | VideoAttentionTarget |
|---|---|---|---|---|---|---|---|
| [`2018-chong-generalized-attention`](2018-chong-generalized-attention.yaml) | method | Chong et al. | 2018 | Generalized visual attention estimation | 1 | 1 |  |
| [`2019-lian-gaze-direction-fields`](2019-lian-gaze-direction-fields.yaml) | method | Lian et al. | 2019 | Two-stage solution with multi-scale gaze direction fields | 1 | 1 |  |
| [`2019-masse-extended-gaze-following`](2019-masse-extended-gaze-following.yaml) | method | Masse et al. | 2019 | Extended gaze following with top-view heat-maps | 0 |  |  |
| [`2020-chong-video-attention-target`](2020-chong-video-attention-target.yaml) | method | Chong et al. | 2020 | Spatiotemporal gaze target model | 3 | 1 | 2 |
| [`2020-sumer-attention-flow`](2020-sumer-attention-flow.yaml) | method | Sumer et al. | 2020 | Attention Flow | 0 |  |  |
| [`2021-tomas-goo`](2021-tomas-goo.yaml) | dataset | Tomas et al. | 2021 |  | 3 | 3 |  |
| [`2022-gupta-modular-multimodal`](2022-gupta-modular-multimodal.yaml) | method | Gupta et al. | 2022 | Modular multimodal gaze target prediction architecture | 9 | 3 | 6 |
| [`2022-tonini-multimodal-across-domains`](2022-tonini-multimodal-across-domains.yaml) | method | Tonini et al. | 2022 | Multimodal network across domains | 2 | 1 | 1 |
| [`2022-tu-hgttr`](2022-tu-hgttr.yaml) | method | Tu et al. | 2022 | HGTTR | 6 | 2 | 4 |
| [`2022-wang-gatector`](2022-wang-gatector.yaml) | method | Wang et al. | 2022 | GaTector | 0 |  |  |
| [`2023-miao-pdp`](2023-miao-pdp.yaml) | method | Miao et al. | 2023 | Patch Distribution Prediction (PDP) | 6 | 2 | 4 |
| [`2023-tafasca-childplay`](2023-tafasca-childplay.yaml) | dataset | Tafasca et al. | 2023 |  | 8 | 2 | 6 |
| [`2023-tafasca-sharingan`](2023-tafasca-sharingan.yaml) | method | Tafasca et al. | 2023 | Sharingan | 4 | 1 | 3 |
| [`2023-tonini-object-aware`](2023-tonini-object-aware.yaml) | method | Tonini et al. | 2023 | Object-aware gaze target detector | 6 | 2 | 4 |
| [`2023-tu-gtr`](2023-tu-gtr.yaml) | method | Tu et al. | 2023 | GTR (Gaze following detection TRansformer) | 12 | 4 | 8 |
| [`2024-gupta-mtgs`](2024-gupta-mtgs.yaml) | method | Gupta et al. | 2024 | MTGS | 4 | 1 | 3 |
| [`2024-gupta-vlm-gaze-context`](2024-gupta-vlm-gaze-context.yaml) | method | Gupta et al. | 2024 | Text-Improved Gaze Following | 3 | 3 |  |
| [`2024-hou-mmgaze`](2024-hou-mmgaze.yaml) | method | Hou et al. | 2024 | MMGaze | 0 |  |  |
| [`2024-inadumi-gazevqa`](2024-inadumi-gazevqa.yaml) | dataset | Inadumi et al. | 2024 |  | 0 |  |  |
| [`2024-jin-gaze-object-segmentation`](2024-jin-gaze-object-segmentation.yaml) | method | Jin et al. | 2024 | Gaze object detection and segmentation framework | 0 |  |  |
| [`2024-miao-gcdr`](2024-miao-gcdr.yaml) | method | Miao et al. | 2024 | GCDR | 0 |  |  |
| [`2024-song-vitgaze`](2024-song-vitgaze.yaml) | method | Song et al. | 2024 | ViTGaze | 3 | 1 | 2 |
| [`2024-toaiari-upper-body-pose`](2024-toaiari-upper-body-pose.yaml) | method | Toaiari et al. | 2024 | Upper-body pose-based 3D gaze target detection | 0 |  |  |
| [`2024-tonini-al-gtd`](2024-tonini-al-gtd.yaml) | method | Tonini et al. | 2024 | AL-GTD | 0 |  |  |
| [`2024-wang-transgop`](2024-wang-transgop.yaml) | method | Wang et al. | 2024 | TransGOP | 0 |  |  |
| [`2025-belen-gazedetr`](2025-belen-gazedetr.yaml) | method | Belen et al. | 2025 | GazeDETR | 3 | 1 | 2 |
| [`2025-deng-sacf`](2025-deng-sacf.yaml) | method | Deng et al. | 2025 | SACF | 0 |  |  |
| [`2025-jin-gatector-plus`](2025-jin-gatector-plus.yaml) | method | Jin et al. | 2025 | GaTector+ | 2 | 1 | 1 |
| [`2025-lin-gazehta`](2025-lin-gazehta.yaml) | method | Lin et al. | 2025 | GazeHTA | 3 | 1 | 2 |
| [`2025-mathew-gazevlm`](2025-mathew-gazevlm.yaml) | method | Mathew et al. | 2025 | GazeVLM | 3 | 1 | 2 |
| [`2025-mathew-multi-modal-saliency-fusion`](2025-mathew-multi-modal-saliency-fusion.yaml) | method | Mathew et al. | 2025 | Multi-modal saliency and fusion | 2 | 1 | 1 |
| [`2025-miao-multi-view-gte`](2025-miao-multi-view-gte.yaml) | method | Miao et al. | 2025 | Multi-view GTE | 0 |  |  |
| [`2025-ryan-gaze-lle`](2025-ryan-gaze-lle.yaml) | method | Ryan et al. | 2025 | Gaze-LLE | 6 | 2 | 4 |
| [`2026-cao-gazeanywhere`](2026-cao-gazeanywhere.yaml) | method | Cao et al. | 2026 | GazeAnywhere | 0 |  |  |
| [`2026-chen-operating-room-gaze-following`](2026-chen-operating-room-gaze-following.yaml) | method | Chen et al. | 2026 | Gaze heatmap-based approach with fine-tuned Gaze-LLE | 0 |  |  |
| [`2026-chen-self-mvgte`](2026-chen-self-mvgte.yaml) | method | Chen et al. | 2026 | Self-MVGTE | 0 |  |  |
| [`2026-dai-gazemoe`](2026-dai-gazemoe.yaml) | method | Dai et al. | 2026 | GazeMoE | 3 | 1 | 2 |
| [`2026-mi-multi-scale-object-aware`](2026-mi-multi-scale-object-aware.yaml) | method | Mi et al. | 2026 | multi-scale object-aware framework | 3 | 1 | 2 |
| [`2026-miao-omnigf`](2026-miao-omnigf.yaml) | method | Miao et al. | 2026 | OmniGF | 3 | 1 | 2 |
| [`2026-nasiriboukani-gta`](2026-nasiriboukani-gta.yaml) | method | Nasiriboukani et al. | 2026 | Gaze Target Agent (GTA) | 0 |  |  |
| [`2026-she-textgaze`](2026-she-textgaze.yaml) | method | She et al. | 2026 | TextGaze | 6 | 2 | 4 |
| [`2026-wang-eyevlm`](2026-wang-eyevlm.yaml) | comparative | Wang et al. | 2026 |  | 9 |  | 9 |
| [`2026-wang-hclora`](2026-wang-hclora.yaml) | method | Wang et al. | 2026 | HCLoRA | 6 | 2 | 4 |
| [`2026-ye-page`](2026-ye-page.yaml) | method | Ye et al. | 2026 | PaGE | 9 | 3 | 6 |
| [`2026-zhang-vlm-gaze-inference`](2026-zhang-vlm-gaze-inference.yaml) | comparative | Zhang et al. | 2026 |  | 0 |  |  |

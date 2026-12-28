# Action recognition

Papers that give one action class to a trimmed video clip, and the results they report on Kinetics-400 and Something-Something V2: 162 works (159 method papers, 2 comparative studies, 1 dataset paper) and 670 values (386 on Kinetics-400, 284 on Something-Something-V2). 141 works have values; the other 21 are on the task and report only on other datasets, other measures or other settings, as their notes say. No value is checked by a person yet.

Two datasets and one metric are recorded:

1. `Kinetics-400`: 400 classes. Many papers write only Kinetics; the value is recorded when the paper is older than the later versions or when its text shows that it means the 400 classes. The free words say it then.
2. `Something-Something-V2`: 174 classes, version 2.
3. `accuracy`: the top-1 accuracy, one class for each video, in percent.

`protocol_stated` starts with three sentences:

1. The split: `Validation set.`, `Test set.` or `Split not stated.` The split counts as named when the paper says where it reports, or when it describes a training and a validation set for this dataset and no test set.
2. The input at test time: `RGB only.`, `RGB and optical flow.` or `Other modalities.` `RGB only.` is also used when the paper mentions no other modality. Motion that a network computes from the RGB frames itself is RGB only. A model that takes object boxes besides the frames has `Other modalities.`
3. The pretraining: `Pretrained on <name>.`, `No pretraining.` or `Pretraining not stated.` The data stand in the order of the training. Self-supervised pretraining is named with its data, and the free words say that it is self-supervised.

After these sentences come words of the paper on the backbone, the input frames, the spatial crops and temporal clips of the test, the input resolution, an ensemble and a frozen backbone.

Two values are comparable only when the dataset, the split, the input at test time and the pretraining agree. The number of frames, the crops and clips of the test and the input resolution change the values too, so they must be compared as well. A setting that is not stated can be another one, so it does not show that two values are comparable.

The videos of Kinetics-400 are links to a public site, and some of them disappear with time. Papers of different years can train and test on different numbers of videos.

Not recorded: top-5 accuracy and the cost of a model; Kinetics-600, Kinetics-700, Mini-Kinetics, Something-Something V1, UCF101, HMDB51, Epic-Kitchens, Diving48 and every other dataset; zero-shot, few-shot and semi-supervised results; linear or attentive probing of a frozen backbone; skeleton input; optical flow as the only input. Adapters and prompts that are trained with the full labels on a frozen backbone are recorded, and the free words say it. A method that is applied without training to a released model, for example a token reduction, has no value here; it has values when its authors train a part of it, such as a token selector. A method paper has the values of its final models only, at most four models or settings for each dataset. When there are more, these are the best of the comparison with other methods; when RGB only and two-stream values are both printed, both kinds are kept.

The papers were found in two passes:

1. The first pass (2026-12-27) searched arXiv, Semantic Scholar, OpenAlex and Crossref: 1,536 titles after the removal of duplicates. Its files are the best known methods of the task, then the most cited candidates, then recent ones.
2. The second pass (2026-12-28) searched arXiv and OpenAlex for papers of 2024 to 2026, also for open copies outside arXiv. Of 135 titles that fit the topic, 99 were read. 82 of them have a file here. The other 17 are not on the task; most of them only probe a frozen encoder, or only run released models.

For each paper the arXiv copy was read, or the open copy of the publisher or a preprint server when there is no arXiv copy. It can differ from the published version; the notes name the version. What is missing: 36 titles of the second pass that were not read (the download of 13 was refused, and the text of 23 hardly names the two datasets), and older papers without an arXiv copy. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched.

| File | Type | Authors | Year | Method | Values | Kinetics-400 | Something-Something-V2 |
|---|---|---|---|---|---|---|---|
| [`2017-carreira-i3d`](2017-carreira-i3d.yaml) | method | Carreira and Zisserman | 2017 | I3D | 4 | 4 |  |
| [`2017-kay-kinetics`](2017-kay-kinetics.yaml) | dataset | Kay et al. | 2017 |  | 4 | 4 |  |
| [`2018-chen-a2-nets`](2018-chen-a2-nets.yaml) | method | Chen et al. | 2018 | A2-Net | 1 | 1 |  |
| [`2018-chen-mf-net`](2018-chen-mf-net.yaml) | method | Chen et al. | 2018 | MF-Net | 1 | 1 |  |
| [`2018-hara-3d-resnets`](2018-hara-3d-resnets.yaml) | comparative | Hara et al. | 2018 |  | 9 | 9 |  |
| [`2018-tran-r2plus1d`](2018-tran-r2plus1d.yaml) | method | Tran et al. | 2018 | R(2+1)D | 4 | 4 |  |
| [`2018-wang-artnet`](2018-wang-artnet.yaml) | method | Wang et al. | 2018 | ARTNet | 4 | 4 |  |
| [`2018-wang-non-local`](2018-wang-non-local.yaml) | method | Wang et al. | 2018 | Non-local Neural Networks | 2 | 2 |  |
| [`2018-xie-s3d-g`](2018-xie-s3d-g.yaml) | method | Xie et al. | 2018 | S3D-G | 2 | 2 |  |
| [`2018-zhou-trn`](2018-zhou-trn.yaml) | method | Zhou et al. | 2018 | TRN | 4 |  | 4 |
| [`2018-zolfaghari-eco`](2018-zolfaghari-eco.yaml) | method | Zolfaghari et al. | 2018 | ECO | 1 | 1 |  |
| [`2019-feichtenhofer-slowfast`](2019-feichtenhofer-slowfast.yaml) | method | Feichtenhofer et al. | 2019 | SlowFast | 4 | 4 |  |
| [`2019-ghadiyaram-ig-kinetics-pretraining`](2019-ghadiyaram-ig-kinetics-pretraining.yaml) | method | Ghadiyaram et al. | 2019 | R(2+1)D pre-trained on IG-Kinetics-65M | 4 | 4 |  |
| [`2019-jiang-stm`](2019-jiang-stm.yaml) | method | Jiang et al. | 2019 | STM | 5 | 1 | 4 |
| [`2019-lin-tsm`](2019-lin-tsm.yaml) | method | Lin et al. | 2019 | TSM | 9 | 4 | 5 |
| [`2019-qiu-lgd`](2019-qiu-lgd.yaml) | method | Qiu et al. | 2019 | LGD | 2 | 2 |  |
| [`2019-tran-csn`](2019-tran-csn.yaml) | method | Tran et al. | 2019 | CSN | 4 | 4 |  |
| [`2019-wang-tsn`](2019-wang-tsn.yaml) | method | Wang et al. | 2019 | TSN | 0 |  |  |
| [`2020-duan-omnisource`](2020-duan-omnisource.yaml) | method | Duan et al. | 2020 | OmniSource | 4 | 4 |  |
| [`2020-feichtenhofer-x3d`](2020-feichtenhofer-x3d.yaml) | method | Feichtenhofer | 2020 | X3D | 4 | 4 |  |
| [`2020-kwon-motionsqueeze`](2020-kwon-motionsqueeze.yaml) | method | Kwon et al. | 2020 | MotionSqueeze | 6 | 2 | 4 |
| [`2020-li-tea`](2020-li-tea.yaml) | method | Li et al. | 2020 | TEA | 6 | 4 | 2 |
| [`2020-liu-teinet`](2020-liu-teinet.yaml) | method | Liu et al. | 2020 | TEINet | 9 | 2 | 7 |
| [`2020-wang-corrnet`](2020-wang-corrnet.yaml) | method | Wang et al. | 2020 | CorrNet | 3 | 3 |  |
| [`2020-yang-tpn`](2020-yang-tpn.yaml) | method | Yang et al. | 2020 | TPN | 5 | 3 | 2 |
| [`2021-arnab-vivit`](2021-arnab-vivit.yaml) | method | Arnab et al. | 2021 | ViViT | 5 | 4 | 1 |
| [`2021-bertasius-timesformer`](2021-bertasius-timesformer.yaml) | method | Bertasius et al. | 2021 | TimeSformer | 6 | 3 | 3 |
| [`2021-bulat-x-vit`](2021-bulat-x-vit.yaml) | method | Bulat et al. | 2021 | X-ViT | 6 | 2 | 4 |
| [`2021-chen-deep-analysis`](2021-chen-deep-analysis.yaml) | comparative | Chen et al. | 2021 |  | 12 | 7 | 5 |
| [`2021-fan-mvit`](2021-fan-mvit.yaml) | method | Fan et al. | 2021 | MViT | 8 | 4 | 4 |
| [`2021-kondratyuk-movinet`](2021-kondratyuk-movinet.yaml) | method | Kondratyuk et al. | 2021 | MoViNet | 8 | 4 | 4 |
| [`2021-liu-tanet`](2021-liu-tanet.yaml) | method | Liu et al. | 2021 | TANet | 7 | 4 | 3 |
| [`2021-neimark-vtn`](2021-neimark-vtn.yaml) | method | Neimark et al. | 2021 | VTN | 4 | 4 |  |
| [`2021-patrick-motionformer`](2021-patrick-motionformer.yaml) | method | Patrick et al. | 2021 | Motionformer | 6 | 3 | 3 |
| [`2021-ryoo-tokenlearner`](2021-ryoo-tokenlearner.yaml) | method | Ryoo et al. | 2021 | TokenLearner | 4 | 4 |  |
| [`2021-sharir-stam`](2021-sharir-stam.yaml) | method | Sharir et al. | 2021 | STAM | 2 | 2 |  |
| [`2021-wang-action-net`](2021-wang-action-net.yaml) | method | Wang et al. | 2021 | ACTION-Net | 4 |  | 4 |
| [`2021-wang-actionclip`](2021-wang-actionclip.yaml) | method | Wang et al. | 2021 | ActionCLIP | 2 | 2 |  |
| [`2021-wang-tdn`](2021-wang-tdn.yaml) | method | Wang et al. | 2021 | TDN | 8 | 4 | 4 |
| [`2021-yuan-florence`](2021-yuan-florence.yaml) | method | Yuan et al. | 2021 | Florence | 1 | 1 |  |
| [`2021-zhang-cover`](2021-zhang-cover.yaml) | method | Zhang et al. | 2021 | CoVeR | 7 | 3 | 4 |
| [`2021-zhang-tokshift`](2021-zhang-tokshift.yaml) | method | Zhang et al. | 2021 | TokShift | 4 | 4 |  |
| [`2021-zhang-vidtr`](2021-zhang-vidtr.yaml) | method | Zhang et al. | 2021 | VidTr | 6 | 4 | 2 |
| [`2022-chen-adaptformer`](2022-chen-adaptformer.yaml) | method | Chen et al. | 2022 | AdaptFormer | 4 |  | 4 |
| [`2022-feichtenhofer-mae-st`](2022-feichtenhofer-mae-st.yaml) | method | Feichtenhofer et al. | 2022 | MAE | 8 | 4 | 4 |
| [`2022-herzig-orvit`](2022-herzig-orvit.yaml) | method | Herzig et al. | 2022 | ORViT | 3 |  | 3 |
| [`2022-li-mvitv2`](2022-li-mvitv2.yaml) | method | Li et al. | 2022 | MViTv2 | 7 | 3 | 4 |
| [`2022-li-uniformerv2`](2022-li-uniformerv2.yaml) | method | Li et al. | 2022 | UniFormerV2 | 8 | 4 | 4 |
| [`2022-lin-evl`](2022-lin-evl.yaml) | method | Lin et al. | 2022 | EVL | 8 | 4 | 4 |
| [`2022-liu-swin-transformer-v2`](2022-liu-swin-transformer-v2.yaml) | method | Liu et al. | 2022 | Swin Transformer V2 | 1 | 1 |  |
| [`2022-liu-video-swin-transformer`](2022-liu-video-swin-transformer.yaml) | method | Liu et al. | 2022 | Video Swin Transformer | 5 | 4 | 1 |
| [`2022-ni-x-clip`](2022-ni-x-clip.yaml) | method | Ni et al. | 2022 | X-CLIP | 4 | 4 |  |
| [`2022-pan-st-adapter`](2022-pan-st-adapter.yaml) | method | Pan et al. | 2022 | ST-Adapter | 8 | 4 | 4 |
| [`2022-tong-videomae`](2022-tong-videomae.yaml) | method | Tong et al. | 2022 | VideoMAE | 8 | 4 | 4 |
| [`2022-wang-bevt`](2022-wang-bevt.yaml) | method | Wang et al. | 2022 | BEVT | 4 | 2 | 2 |
| [`2022-wang-internvideo`](2022-wang-internvideo.yaml) | method | Wang et al. | 2022 | InternVideo | 3 | 2 | 1 |
| [`2022-wei-maskfeat`](2022-wei-maskfeat.yaml) | method | Wei et al. | 2022 | MaskFeat | 6 | 4 | 2 |
| [`2022-yan-mtv`](2022-yan-mtv.yaml) | method | Yan et al. | 2022 | MTV | 6 | 4 | 2 |
| [`2023-girdhar-omnimae`](2023-girdhar-omnimae.yaml) | method | Girdhar et al. | 2023 | OmniMAE | 8 | 4 | 4 |
| [`2023-li-umt`](2023-li-umt.yaml) | method | Li et al. | 2023 | UMT | 8 | 4 | 4 |
| [`2023-li-uniformer`](2023-li-uniformer.yaml) | method | Li et al. | 2023 | UniFormer | 8 | 4 | 4 |
| [`2023-liu-stan`](2023-liu-stan.yaml) | method | Liu et al. | 2023 | STAN | 6 | 3 | 3 |
| [`2023-piergiovanni-tubevit`](2023-piergiovanni-tubevit.yaml) | method | Piergiovanni et al. | 2023 | TubeViT | 4 | 3 | 1 |
| [`2023-qing-dist`](2023-qing-dist.yaml) | method | Qing et al. | 2023 | DiST | 8 | 4 | 4 |
| [`2023-ryali-hiera`](2023-ryali-hiera.yaml) | method | Ryali et al. | 2023 | Hiera | 7 | 4 | 3 |
| [`2023-tu-ila`](2023-tu-ila.yaml) | method | Tu et al. | 2023 | ILA | 8 | 4 | 4 |
| [`2023-wang-mvd`](2023-wang-mvd.yaml) | method | Wang et al. | 2023 | MVD | 8 | 4 | 4 |
| [`2023-wang-videomae-v2`](2023-wang-videomae-v2.yaml) | method | Wang et al. | 2023 | VideoMAE V2 | 6 | 4 | 2 |
| [`2023-wasim-vita-clip`](2023-wasim-vita-clip.yaml) | method | Wasim et al. | 2023 | Vita-CLIP | 4 | 3 | 1 |
| [`2023-wu-text4vis`](2023-wu-text4vis.yaml) | method | Wu et al. | 2023 | Text4Vis | 2 | 2 |  |
| [`2023-xu-mplug-2`](2023-xu-mplug-2.yaml) | method | Xu et al. | 2023 | mPLUG-2 | 2 | 2 |  |
| [`2023-yang-aim`](2023-yang-aim.yaml) | method | Yang et al. | 2023 | AIM | 8 | 4 | 4 |
| [`2024-agrawal-am-flow`](2024-agrawal-am-flow.yaml) | method | Agrawal et al. | 2024 | AM Flow | 7 | 3 | 4 |
| [`2024-bandara-attention-prompt-tuning`](2024-bandara-attention-prompt-tuning.yaml) | method | Bandara and Patel | 2024 | Attention Prompt Tuning (APT) | 3 |  | 3 |
| [`2024-bardes-revisiting-feature-prediction`](2024-bardes-revisiting-feature-prediction.yaml) | method | Bardes et al. | 2024 | V-JEPA | 4 | 2 | 2 |
| [`2024-chen-flatten`](2024-chen-flatten.yaml) | method | Chen et al. | 2024 | Flatten | 5 | 4 | 1 |
| [`2024-chen-ls-vit`](2024-chen-ls-vit.yaml) | method | Chen et al. | 2024 | LS-VIT | 1 | 1 |  |
| [`2024-chen-unfolding-dynamics-taylor`](2024-chen-unfolding-dynamics-taylor.yaml) | method | Chen et al. | 2024 | ViDiDi | 0 |  |  |
| [`2024-chen-when-spatial-meets`](2024-chen-when-spatial-meets.yaml) | method | Chen et al. | 2024 | TIME layer | 0 |  |  |
| [`2024-feng-motion-guided-token`](2024-feng-motion-guided-token.yaml) | method | Feng et al. | 2024 | MGTC | 4 | 4 |  |
| [`2024-gu-motion-sensitive-control`](2024-gu-motion-sensitive-control.yaml) | method | Gu et al. | 2024 | MSN | 3 | 1 | 2 |
| [`2024-hao-posmlp-video`](2024-hao-posmlp-video.yaml) | method | Hao et al. | 2024 | PosMLP-Video | 7 | 4 | 3 |
| [`2024-hao-principles-tokens`](2024-hao-principles-tokens.yaml) | method | Hao et al. | 2024 | LITE | 8 | 4 | 4 |
| [`2024-jain-mixture-of-nested-experts`](2024-jain-mixture-of-nested-experts.yaml) | method | Jain et al. | 2024 | MoNE | 1 |  | 1 |
| [`2024-kim-correlation-structures-transfo`](2024-kim-correlation-structures-transfo.yaml) | method | Kim et al. | 2024 | StructViT | 8 | 4 | 4 |
| [`2024-kim-tc-clip`](2024-kim-tc-clip.yaml) | method | Kim et al. | 2024 | TC-CLIP | 1 | 1 |  |
| [`2024-koner-lookupvit`](2024-koner-lookupvit.yaml) | method | Koner et al. | 2024 | LookupViT | 6 | 3 | 3 |
| [`2024-li-videomamba`](2024-li-videomamba.yaml) | method | Li et al. | 2024 | VideoMamba | 8 | 4 | 4 |
| [`2024-liu-omniclip`](2024-liu-omniclip.yaml) | method | Liu et al. | 2024 | OmniCLIP | 3 | 1 | 2 |
| [`2024-liu-storyboard-guided-alignment`](2024-liu-storyboard-guided-alignment.yaml) | method | Liu et al. | 2024 | Storyboard guided Alignment | 1 | 1 |  |
| [`2024-lu-enhancing-transformers-vlm`](2024-lu-enhancing-transformers-vlm.yaml) | method | Lu et al. | 2024 | FTP | 5 | 3 | 2 |
| [`2024-lu-snakes-and-ladders`](2024-lu-snakes-and-ladders.yaml) | method | Lu et al. | 2024 | VideoMambaPro | 7 | 4 | 3 |
| [`2024-nimma-opt-stvit`](2024-nimma-opt-stvit.yaml) | method | Nimma and Uddagiri | 2024 | Opt-STViT | 0 |  |  |
| [`2024-qian-advancing-foundation-models`](2024-qian-advancing-foundation-models.yaml) | method | Qian et al. | 2024 | VideoMAE V2 TikTok | 4 | 2 | 2 |
| [`2024-ren-arvideo`](2024-ren-arvideo.yaml) | method | Ren et al. | 2024 | ARVideo | 4 | 2 | 2 |
| [`2024-salehi-sigma`](2024-salehi-sigma.yaml) | method | Salehi et al. | 2024 | SIGMA | 7 | 3 | 4 |
| [`2024-soltanian-classification-smooth-approxim`](2024-soltanian-classification-smooth-approxim.yaml) | method | Soltanian and Borna | 2024 | THA-VLAD | 0 |  |  |
| [`2024-song-animation-based-augmentation`](2024-song-animation-based-augmentation.yaml) | method | Song et al. | 2024 | 4A | 0 |  |  |
| [`2024-suleman-stablemamba`](2024-suleman-stablemamba.yaml) | method | Suleman et al. | 2024 | StableMamba | 8 | 4 | 4 |
| [`2024-svyezhentsev-pre-training-automatically`](2024-svyezhentsev-pre-training-automatically.yaml) | method | Svyezhentsev et al. | 2024 | Fractal video pre-training | 2 |  | 2 |
| [`2024-ting-long-short-term`](2024-ting-long-short-term.yaml) | method | Ting-Long | 2024 | STASTA | 4 |  | 4 |
| [`2024-wang-internvideo2`](2024-wang-internvideo2.yaml) | method | Wang et al. | 2024 | InternVideo2 | 8 | 4 | 4 |
| [`2024-wang-m2-clip`](2024-wang-m2-clip.yaml) | method | Wang et al. | 2024 | M2-CLIP | 5 | 3 | 2 |
| [`2024-wang-taylor`](2024-wang-taylor.yaml) | method | Wang et al. | 2024 | Taylor videos | 8 | 4 | 4 |
| [`2024-wang-tds-clip`](2024-wang-tds-clip.yaml) | method | Wang et al. | 2024 | TDS-CLIP | 8 | 4 | 4 |
| [`2024-weng-genrec`](2024-weng-genrec.yaml) | method | Weng et al. | 2024 | GenRec | 2 | 1 | 1 |
| [`2024-wu-haltingvt`](2024-wu-haltingvt.yaml) | method | Wu et al. | 2024 | HaltingVT | 0 |  |  |
| [`2024-yin-video-rwkv`](2024-yin-video-rwkv.yaml) | method | Yin et al. | 2024 | LSTM-CrossRWKV | 0 |  |  |
| [`2024-zarichkovyi-attr4vis`](2024-zarichkovyi-attr4vis.yaml) | method | Zarichkovyi and Stetsenko | 2024 | Attr4Vis | 1 | 1 |  |
| [`2024-zhang-collaboratively-self-supervise`](2024-zhang-collaboratively-self-supervise.yaml) | method | Zhang et al. | 2024 | CSVR | 1 |  | 1 |
| [`2024-zhang-dynamic-compressive-adaptation`](2024-zhang-dynamic-compressive-adaptation.yaml) | method | Zhang et al. | 2024 | InTI | 3 | 2 | 1 |
| [`2024-zhang-fine-grained-knowledge`](2024-zhang-fine-grained-knowledge.yaml) | method | Zhang et al. | 2024 | KG-CLIP | 0 |  |  |
| [`2024-zhang-temporal-shift-module`](2024-zhang-temporal-shift-module.yaml) | method | Zhang et al. | 2024 | ViT-Shift | 1 | 1 |  |
| [`2024-zhu-mote`](2024-zhu-mote.yaml) | method | Zhu et al. | 2024 | MoTE | 4 | 4 |  |
| [`2025-asefnejad-hitagu-net`](2025-asefnejad-hitagu-net.yaml) | method | Asefnejad et al. | 2025 | HiTAGU-Net | 1 |  | 1 |
| [`2025-benavent-lledo-enhancing-leveraging-hierarchi`](2025-benavent-lledo-enhancing-leveraging-hierarchi.yaml) | method | Benavent-Lledo et al. | 2025 | Hierarchical vision-language transformer | 0 |  |  |
| [`2025-biswas-scalable-modeling-compressed`](2025-biswas-scalable-modeling-compressed.yaml) | method | Biswas et al. | 2025 | Compressed video framework | 4 | 2 | 2 |
| [`2025-goldman-smooth-regularization`](2025-goldman-smooth-regularization.yaml) | method | Goldman et al. | 2025 | GRW-smoothing | 3 | 3 |  |
| [`2025-hiraoka-attention-mechanism-randomized`](2025-hiraoka-attention-mechanism-randomized.yaml) | method | Hiraoka et al. | 2025 | RTW | 4 |  | 4 |
| [`2025-ho-dejavid`](2025-ho-dejavid.yaml) | method | Ho and Madden | 2025 | DejaVid | 6 | 3 | 3 |
| [`2025-huo-iwin-transformer`](2025-huo-iwin-transformer.yaml) | method | Huo and Li | 2025 | Iwin Transformer | 4 | 4 |  |
| [`2025-kwon-lightweight-structure-aware`](2025-kwon-lightweight-structure-aware.yaml) | method | Kwon et al. | 2025 | LiSA | 2 | 2 |  |
| [`2025-lee-ca-2st`](2025-lee-ca-2st.yaml) | method | Lee et al. | 2025 | CA^2ST | 2 | 1 | 1 |
| [`2025-li-context-aware-based`](2025-li-context-aware-based.yaml) | method | Li et al. | 2025 | CAN | 3 | 1 | 2 |
| [`2025-li-sample-level-adaptive`](2025-li-sample-level-adaptive.yaml) | method | Li et al. | 2025 | SAKD | 4 | 4 |  |
| [`2025-liang-reasoning-centric-temporal`](2025-liang-reasoning-centric-temporal.yaml) | method | Liang et al. | 2025 | ATR | 7 | 3 | 4 |
| [`2025-liu-based-motion-tempo`](2025-liu-based-motion-tempo.yaml) | method | Liu et al. | 2025 | SMEN | 4 | 2 | 2 |
| [`2025-liu-heatmap-pooling-rgb`](2025-liu-heatmap-pooling-rgb.yaml) | method | Liu et al. | 2025 | HP-Net | 0 |  |  |
| [`2025-liu-videomap`](2025-liu-videomap.yaml) | method | Liu et al. | 2025 | VideoMAP | 7 | 4 | 3 |
| [`2025-patraucean-trecvit`](2025-patraucean-trecvit.yaml) | method | Pătrăucean et al. | 2025 | TRecViT | 3 | 1 | 2 |
| [`2025-peng-revisiting-cross-architecture`](2025-peng-revisiting-cross-architecture.yaml) | method | Peng et al. | 2025 | DT-KD | 1 | 1 |  |
| [`2025-rai-reinforcement-meets-masked`](2025-rai-reinforcement-meets-masked.yaml) | method | Rai et al. | 2025 | TATS | 1 |  | 1 |
| [`2025-siddiqui-stretchysnake`](2025-siddiqui-stretchysnake.yaml) | method | Siddiqui et al. | 2025 | StretchySnake | 0 |  |  |
| [`2025-ullah-dvfl-net`](2025-ullah-dvfl-net.yaml) | method | Ullah et al. | 2025 | DVFL-Net | 2 | 1 | 1 |
| [`2025-wang-3d-convolutional-neural`](2025-wang-3d-convolutional-neural.yaml) | method | Wang and Yang | 2025 | SEVNet | 6 | 2 | 4 |
| [`2025-wang-feature-hallucination-self`](2025-wang-feature-hallucination-self.yaml) | method | Wang and Koniusz | 2025 | Feature hallucination | 8 | 4 | 4 |
| [`2025-wang-uni-adafocus`](2025-wang-uni-adafocus.yaml) | method | Wang et al. | 2025 | Uni-AdaFocus | 8 | 4 | 4 |
| [`2025-yang-moma`](2025-yang-moma.yaml) | method | Yang et al. | 2025 | MoMa | 8 | 4 | 4 |
| [`2025-zhu-vtd-clip`](2025-zhu-vtd-clip.yaml) | method | Zhu et al. | 2025 | VTD-CLIP | 1 | 1 |  |
| [`2025-ziaeetabar-leveraging-foundation-models`](2025-ziaeetabar-leveraging-foundation-models.yaml) | method | Ziaeetabar and Wörgötter | 2025 | Multimodal graph-based framework | 0 |  |  |
| [`2026-celik-mamboa`](2026-celik-mamboa.yaml) | method | Çelik | 2026 | MamBOA | 0 |  |  |
| [`2026-fukuzawa-leaps`](2026-fukuzawa-leaps.yaml) | method | Fukuzawa et al. | 2026 | LEAPS | 0 |  |  |
| [`2026-han-sasa-clip`](2026-han-sasa-clip.yaml) | method | Han et al. | 2026 | SASA-CLIP | 2 | 2 |  |
| [`2026-iqbal-classifiers-self-supervised`](2026-iqbal-classifiers-self-supervised.yaml) | method | Iqbal et al. | 2026 | VideoMSN | 8 | 4 | 4 |
| [`2026-li-channel-wise-dynamic`](2026-li-channel-wise-dynamic.yaml) | method | Li et al. | 2026 | ASCD | 6 | 3 | 3 |
| [`2026-li-ctamnet`](2026-li-ctamnet.yaml) | method | Li et al. | 2026 | CTAMNet | 0 |  |  |
| [`2026-meier-traction`](2026-meier-traction.yaml) | method | Meier et al. | 2026 | TrAction | 0 |  |  |
| [`2026-nguetche-spatio-temporal-order`](2026-nguetche-spatio-temporal-order.yaml) | method | Nguetche et al. | 2026 | VideoMogaNet | 4 | 4 |  |
| [`2026-nguetche-videostorm`](2026-nguetche-videostorm.yaml) | method | Nguetche et al. | 2026 | VideoSTORM | 1 | 1 |  |
| [`2026-pizarro-huc-videomae`](2026-pizarro-huc-videomae.yaml) | method | Pizarro et al. | 2026 | HuC-VideoMAE | 0 |  |  |
| [`2026-rahaman-heterogeneous-two-stream`](2026-rahaman-heterogeneous-two-stream.yaml) | method | Rahaman and Rahman | 2026 | DualStreamHybrid | 0 |  |  |
| [`2026-salamatian-lookwhen-fast-when`](2026-salamatian-lookwhen-fast-when.yaml) | method | Salamatian et al. | 2026 | LookWhen | 4 | 2 | 2 |
| [`2026-setyawan-codat`](2026-setyawan-codat.yaml) | method | Setyawan et al. | 2026 | CoDAT | 4 | 4 |  |
| [`2026-tran-videosema`](2026-tran-videosema.yaml) | method | Tran et al. | 2026 | VideoSEMA | 5 | 3 | 2 |
| [`2026-wang-internvideo-next`](2026-wang-internvideo-next.yaml) | method | Wang et al. | 2026 | InternVideo-Next | 0 |  |  |
| [`2026-wanna-tinyact`](2026-wanna-tinyact.yaml) | method | Wanna et al. | 2026 | TinyAct | 0 |  |  |
| [`2026-xing-insights-cognition-dynamics`](2026-xing-insights-cognition-dynamics.yaml) | method | Xing et al. | 2026 | OG-ReG | 7 | 4 | 3 |
| [`2026-yeh-tt-vidt`](2026-yeh-tt-vidt.yaml) | method | Yeh et al. | 2026 | TT-VidT | 1 |  | 1 |
| [`2026-yin-equal-importance-not`](2026-yin-equal-importance-not.yaml) | method | Yin et al. | 2026 | EquiTok | 2 | 1 | 1 |
| [`2026-zhou-octree-based-representation`](2026-zhou-octree-based-representation.yaml) | method | Zhou et al. | 2026 | OctVideo | 1 | 1 |  |
| [`2026-zhu-futureps`](2026-zhu-futureps.yaml) | method | Zhu et al. | 2026 | FuturePS | 7 | 3 | 4 |
| [`2026-zhuang-emim`](2026-zhuang-emim.yaml) | method | Zhuang et al. | 2026 | EMIM | 6 | 3 | 3 |

# Lip reading

Papers on lip reading (visual speech recognition), where a model recognizes the spoken words from the video of the face or the mouth region without the audio, and the results they report: 102 works (92 method papers, 3 comparative studies, 7 dataset papers) and 214 values (33 on LRW, 23 on LRW-1000, 66 on LRS2, 92 on LRS3). 53 works have values; the others are on the task and report only on other datasets or measures, which their notes name. No value is checked by a person yet.

Four datasets and two metrics are recorded, both in percent, with the video as the only input at test time.

1. `LRW` (500 English words) and `LRW-1000` (1,000 Mandarin words): the word accuracy (`accuracy`, higher is better).
2. `LRS2` and `LRS3` (sentences): the word error rate (`wer`, lower is better).

`protocol_stated` starts with `Test set.`, or with `Split not stated.` when the paper gives the value in a comparison with published results and never names the split. On `LRS2` and `LRS3` the next sentence is the amount of labelled or pseudo-labelled video used for the supervised training of the visual model (`Training data: 433 hours.`, another number, or `Training data not stated.`). The words of the paper follow: the training datasets, self-supervised pretraining, labels from an audio speech recognizer, an external language model, the backbone, and on the word datasets whether word boundaries are used. Two values are comparable only when the training data agree; several of the largest training sets are not public.

Not recorded: audio-only and audio-visual results, results with noise, the character error rate, other datasets (GRID, CMLR, LSVSR), the validation sets, and results of models that were never trained on the training set of the dataset (also the models trained only on non-public video). A method paper has the values of its final models only, at most four per dataset; each result names its model in `method` when there are several.

The works are the most cited candidates of an abstract search on arXiv (2026-12-25, citation counts of Semantic Scholar), so papers without an arXiv copy are missing. For a paper with an arXiv id, the arXiv copy was read, which can differ from the published version; the notes of each file name the version.

| File | Type | Authors | Year | Method | Values | LRW | LRW-1000 | LRS2 | LRS3 |
|---|---|---|---|---|---|---|---|---|---|
| [`2011-hassanat-visual-words`](2011-hassanat-visual-words.yaml) | method | Hassanat | 2011 | Visual words | 0 |  |  |  |  |
| [`2013-werda-alife`](2013-werda-alife.yaml) | method | Werda et al. | 2013 | ALiFE | 0 |  |  |  |  |
| [`2015-mroueh-bilinear-dnn`](2015-mroueh-bilinear-dnn.yaml) | method | Mroueh et al. | 2015 | Bilinear bimodal DNN | 0 |  |  |  |  |
| [`2016-assael-lipnet`](2016-assael-lipnet.yaml) | method | Assael et al. | 2016 | LipNet | 0 |  |  |  |  |
| [`2016-bear-weak-viseme-training`](2016-bear-weak-viseme-training.yaml) | method | Bear and Harvey | 2016 | Weak learning of visemes for phoneme classifiers | 0 |  |  |  |  |
| [`2016-wand-lstm`](2016-wand-lstm.yaml) | method | Wand et al. | 2016 | LSTM lipreader | 0 |  |  |  |  |
| [`2017-chung-wlas`](2017-chung-wlas.yaml) | method | Chung et al. | 2017 | Watch, Listen, Attend and Spell | 0 |  |  |  |  |
| [`2017-fernandez-lopez-vlrf`](2017-fernandez-lopez-vlrf.yaml) | dataset | Fernandez-Lopez et al. | 2017 |  | 0 |  |  |  |  |
| [`2017-petridis-multi-view-blstm`](2017-petridis-multi-view-blstm.yaml) | method | Petridis et al. | 2017 | end-to-end multi-view BLSTM | 0 |  |  |  |  |
| [`2017-petridis-two-stream-lstm`](2017-petridis-two-stream-lstm.yaml) | method | Petridis et al. | 2017 | two-stream end-to-end LSTM | 0 |  |  |  |  |
| [`2017-stafylakis-resnet-bilstm`](2017-stafylakis-resnet-bilstm.yaml) | method | Stafylakis and Tzimiropoulos | 2017 | 3D convolution, ResNet and Bi-LSTM | 1 | 1 |  |  |  |
| [`2017-wand-domain-adversarial`](2017-wand-domain-adversarial.yaml) | method | Wand and Schmidhuber | 2017 | domain-adversarial lipreading | 0 |  |  |  |  |
| [`2017-zimmermann-pca-lstm-gmm-hmm`](2017-zimmermann-pca-lstm-gmm-hmm.yaml) | method | Zimmermann et al. | 2017 | PCA network and LSTM tandem GMM-HMM | 0 |  |  |  |  |
| [`2018-afouras-deep-lip-reading`](2018-afouras-deep-lip-reading.yaml) | method | Afouras et al. | 2018 | Deep Lip Reading | 4 |  |  | 4 |  |
| [`2018-afouras-lrs3-ted`](2018-afouras-lrs3-ted.yaml) | dataset | Afouras et al. | 2018 |  | 0 |  |  |  |  |
| [`2018-petridis-hybrid-ctc-attention`](2018-petridis-hybrid-ctc-attention.yaml) | method | Petridis et al. | 2018 | hybrid CTC/attention | 1 |  |  | 1 |  |
| [`2018-shillingford-v2p`](2018-shillingford-v2p.yaml) | method | Shillingford et al. | 2018 | V2P | 0 |  |  |  |  |
| [`2018-stafylakis-joint-g2p`](2018-stafylakis-joint-g2p.yaml) | method | Stafylakis and Tzimiropoulos | 2018 | Joint-G2P | 0 |  |  |  |  |
| [`2018-xu-lcanet`](2018-xu-lcanet.yaml) | method | Xu et al. | 2018 | LCANet | 0 |  |  |  |  |
| [`2018-zhou-modality-attention`](2018-zhou-modality-attention.yaml) | method | Zhou et al. | 2018 | Modality attention | 0 |  |  |  |  |
| [`2019-kumar-lipper`](2019-kumar-lipper.yaml) | method | Kumar et al. | 2019 | Lipper | 0 |  |  |  |  |
| [`2019-makino-rnn-t`](2019-makino-rnn-t.yaml) | method | Makino et al. | 2019 | RNN-T | 0 |  |  |  |  |
| [`2019-petridis-two-stream-blstm`](2019-petridis-two-stream-blstm.yaml) | method | Petridis et al. | 2019 | End-to-end two-stream BLSTM | 0 |  |  |  |  |
| [`2019-wang-multi-grained`](2019-wang-multi-grained.yaml) | method | Wang | 2019 | Multi-grained spatio-temporal network | 2 | 1 | 1 |  |  |
| [`2019-weng-two-stream-i3d`](2019-weng-two-stream-i3d.yaml) | method | Weng and Kitani | 2019 | Two-stream I3D front-end with Bi-LSTM back-end | 1 | 1 |  |  |  |
| [`2019-yang-lrw-1000`](2019-yang-lrw-1000.yaml) | dataset | Yang et al. | 2019 |  | 4 | 1 | 3 |  |  |
| [`2019-zhao-cssmcm`](2019-zhao-cssmcm.yaml) | method | Zhao et al. | 2019 | CSSMCM | 0 |  |  |  |  |
| [`2019-zhao-libs`](2019-zhao-libs.yaml) | method | Zhao et al. | 2019 | LIBS | 1 |  |  | 1 |  |
| [`2020-afouras-cross-modal-distillation`](2020-afouras-cross-modal-distillation.yaml) | method | Afouras et al. | 2020 | Cross-modal distillation (CTC + KD) | 8 |  |  | 4 | 4 |
| [`2020-feng-refined-pipeline`](2020-feng-refined-pipeline.yaml) | method | Feng et al. | 2020 | Refined pipeline (SE-ResNet-18 and BiGRU) | 4 | 2 | 2 |  |  |
| [`2020-luo-pcpg`](2020-luo-pcpg.yaml) | method | Luo et al. | 2020 | PCPG | 4 | 2 | 2 |  |  |
| [`2020-ma-born-again-distillation`](2020-ma-born-again-distillation.yaml) | method | Ma et al. | 2020 | Born-again distillation with MS-TCN and efficient models | 8 | 4 | 4 |  |  |
| [`2020-martinez-ms-tcn`](2020-martinez-ms-tcn.yaml) | method | Martinez et al. | 2020 | Multi-Scale TCN | 2 | 1 | 1 |  |  |
| [`2020-xiao-dftn`](2020-xiao-dftn.yaml) | method | Xiao et al. | 2020 | Deformation Flow Based Two-stream Network (DFTN) | 2 | 1 | 1 |  |  |
| [`2020-yu-lf-mmi-tdnn`](2020-yu-lf-mmi-tdnn.yaml) | method | Yu et al. | 2020 | LF-MMI TDNN | 1 |  |  | 1 |  |
| [`2020-zhang-face-cutout`](2020-zhang-face-cutout.yaml) | method | Zhang et al. | 2020 | Face (Cutout) | 2 | 1 | 1 |  |  |
| [`2020-zhao-glmim`](2020-zhao-glmim.yaml) | method | Zhao et al. | 2020 | GLMIM | 2 | 1 | 1 |  |  |
| [`2021-ma-conformer`](2021-ma-conformer.yaml) | method | Ma et al. | 2021 | Conformer (hybrid CTC/Attention) | 5 |  |  | 2 | 3 |
| [`2021-ma-dc-tcn`](2021-ma-dc-tcn.yaml) | method | Ma et al. | 2021 | Densely Connected Temporal Convolutional Network (DC-TCN) | 4 | 2 | 2 |  |  |
| [`2021-ma-lira`](2021-ma-lira.yaml) | method | Ma et al. | 2021 | LiRA | 3 | 2 |  | 1 |  |
| [`2022-afouras-tm-seq2seq`](2022-afouras-tm-seq2seq.yaml) | method | Afouras et al. | 2022 | TM-seq2seq | 8 |  |  | 4 | 4 |
| [`2022-chen-msrl`](2022-chen-msrl.yaml) | method | Chen et al. | 2022 | MSRL | 0 |  |  |  |  |
| [`2022-haliassos-raven`](2022-haliassos-raven.yaml) | method | Haliassos et al. | 2022 | RAVEn | 8 |  |  | 4 | 4 |
| [`2022-kim-mvm`](2022-kim-mvm.yaml) | method | Kim et al. | 2022 | Multi-head Visual-audio Memory (MVM) | 3 | 1 | 1 | 1 |  |
| [`2022-kim-user-dependent-padding`](2022-kim-user-dependent-padding.yaml) | method | Kim et al. | 2022 | User-dependent Padding | 0 |  |  |  |  |
| [`2022-ma-auxiliary-tasks`](2022-ma-auxiliary-tasks.yaml) | method | Ma et al. | 2022 | VSR model with prediction-based auxiliary tasks | 8 |  |  | 4 | 4 |
| [`2022-ma-training-strategies`](2022-ma-training-strategies.yaml) | method | Ma et al. | 2022 | DC-TCN with combined training strategies | 4 | 4 |  |  |  |
| [`2022-pan-unimodal-self-supervision`](2022-pan-unimodal-self-supervision.yaml) | method | Pan et al. | 2022 | AVSR with unimodal self-supervised front-ends | 1 |  |  | 1 |  |
| [`2022-prajwal-vtp`](2022-prajwal-vtp.yaml) | method | Prajwal et al. | 2022 | VTP | 4 |  |  | 2 | 2 |
| [`2022-schwiebert-glips`](2022-schwiebert-glips.yaml) | dataset | Schwiebert et al. | 2022 |  | 0 |  |  |  |  |
| [`2022-serdyuk-vit-3d`](2022-serdyuk-vit-3d.yaml) | method | Serdyuk et al. | 2022 | ViT 3D | 0 |  |  |  |  |
| [`2022-shi-av-hubert`](2022-shi-av-hubert.yaml) | method | Shi et al. | 2022 | AV-HuBERT | 4 |  |  |  | 4 |
| [`2023-burchi-avec`](2023-burchi-avec.yaml) | method | Burchi and Timofte | 2023 | Audio-Visual Efficient Conformer (AVEC) | 4 |  |  | 2 | 2 |
| [`2023-cheng-mixspeech`](2023-cheng-mixspeech.yaml) | method | Cheng et al. | 2023 | MixSpeech | 4 |  |  | 2 | 2 |
| [`2023-cheng-opensr`](2023-cheng-opensr.yaml) | method | Cheng et al. | 2023 | OpenSR | 5 |  |  | 3 | 2 |
| [`2023-djilali-lip2vec`](2023-djilali-lip2vec.yaml) | method | Djilali et al. | 2023 | Lip2Vec | 4 |  |  |  | 4 |
| [`2023-hu-mir-gan`](2023-hu-mir-gan.yaml) | method | Hu et al. | 2023 | MIR-GAN | 3 |  |  |  | 3 |
| [`2023-hu-univpm`](2023-hu-univpm.yaml) | method | Hu et al. | 2023 | UniVPM | 1 |  |  |  | 1 |
| [`2023-kim-lmdecoder`](2023-kim-lmdecoder.yaml) | method | Kim et al. | 2023 | LMDecoder | 1 |  |  | 1 |  |
| [`2023-lian-av-data2vec`](2023-lian-av-data2vec.yaml) | method | Lian et al. | 2023 | AV-data2vec | 4 |  |  |  | 4 |
| [`2023-liu-synthvsr`](2023-liu-synthvsr.yaml) | method | Liu et al. | 2023 | SynthVSR | 4 |  |  |  | 4 |
| [`2023-ma-auto-avsr`](2023-ma-auto-avsr.yaml) | method | Ma et al. | 2023 | Auto-AVSR | 6 |  |  | 2 | 4 |
| [`2023-xue-lipformer`](2023-xue-lipformer.yaml) | method | Xue et al. | 2023 | LipFormer | 0 |  |  |  |  |
| [`2023-yeo-mtlam`](2023-yeo-mtlam.yaml) | method | Yeo et al. | 2023 | Multi-Temporal Lip-Audio Memory (MTLAM) | 2 | 1 | 1 |  |  |
| [`2024-ahn-syncvsr`](2024-ahn-syncvsr.yaml) | method | Ahn et al. | 2024 | SyncVSR | 13 | 4 | 1 | 4 | 4 |
| [`2024-burchi-fast-conformer`](2024-burchi-fast-conformer.yaml) | method | Burchi et al. | 2024 | Audio-Visual Fast Conformer | 3 |  |  |  | 3 |
| [`2024-daou-cross-attention-fusion`](2024-daou-cross-attention-fusion.yaml) | method | Daou et al. | 2024 | Cross-attention fusion of visual and geometric features | 0 |  |  |  |  |
| [`2024-djilali-wildvsr`](2024-djilali-wildvsr.yaml) | dataset | Djilali et al. | 2024 |  | 0 |  |  |  |  |
| [`2024-gimeno-gomez-tailored-branchformer`](2024-gimeno-gomez-tailored-branchformer.yaml) | method | Gimeno-Gómez and Martínez-Hinarejos | 2024 | Tailored Branchformer | 4 |  |  | 2 | 2 |
| [`2024-kim-temporal-dynamics`](2024-kim-temporal-dynamics.yaml) | method | Kim et al. | 2024 | Video temporal dynamics learning with cross-modal attention | 0 |  |  |  |  |
| [`2024-kim-visual-speech-units`](2024-kim-visual-speech-units.yaml) | method | Kim et al. | 2024 | Multilingual VSR pre-training with visual speech units | 1 |  |  |  | 1 |
| [`2024-qu-lipsound2`](2024-qu-lipsound2.yaml) | method | Qu et al. | 2024 | LipSound2 | 0 |  |  |  |  |
| [`2024-wang-mlca-avsr`](2024-wang-mlca-avsr.yaml) | method | Wang et al. | 2024 | MLCA-AVSR | 0 |  |  |  |  |
| [`2024-wang-multi-scale-multi-encoder`](2024-wang-multi-scale-multi-encoder.yaml) | method | Wang et al. | 2024 | Multi-scale video and multi-encoder lip reading | 0 |  |  |  |  |
| [`2024-wu-landmark-mi-regularization`](2024-wu-landmark-mi-regularization.yaml) | method | Wu et al. | 2024 | Landmark-guided lip reading with mutual information regularization | 0 |  |  |  |  |
| [`2024-yeo-akvsr`](2024-yeo-akvsr.yaml) | method | Yeo et al. | 2024 | AKVSR | 8 |  |  | 4 | 4 |
| [`2024-yeo-vision-language-speaker-adaptation`](2024-yeo-vision-language-speaker-adaptation.yaml) | method | Yeo et al. | 2024 | Vision and language level speaker adaptation | 0 |  |  |  |  |
| [`2024-yeo-whisper-labels`](2024-yeo-whisper-labels.yaml) | method | Yeo et al. | 2024 | VSR with automatic labels from Whisper | 0 |  |  |  |  |
| [`2025-anand-decorrelation-loss`](2025-anand-decorrelation-loss.yaml) | method | Anand et al. | 2025 | Decorrelation loss | 2 |  |  |  | 2 |
| [`2025-cappellazzo-llama-avsr`](2025-cappellazzo-llama-avsr.yaml) | method | Cappellazzo et al. | 2025 | Llama-AVSR | 3 |  |  |  | 3 |
| [`2025-cappellazzo-llama-mtsk`](2025-cappellazzo-llama-mtsk.yaml) | method | Cappellazzo et al. | 2025 | Llama-MTSK | 0 |  |  |  |  |
| [`2025-cappellazzo-mome`](2025-cappellazzo-mome.yaml) | method | Cappellazzo et al. | 2025 | MoME | 0 |  |  |  |  |
| [`2025-cappellazzo-omni-avsr`](2025-cappellazzo-omni-avsr.yaml) | method | Cappellazzo et al. | 2025 | Omni-AVSR | 8 |  |  | 4 | 4 |
| [`2025-gimeno-gomez-spanish-ctc-attention`](2025-gimeno-gomez-spanish-ctc-attention.yaml) | method | Gimeno-Gómez and Martínez-Hinarejos | 2025 | Spanish CTC/Attention VSR | 0 |  |  |  |  |
| [`2025-jain-llm-decoders`](2025-jain-llm-decoders.yaml) | comparative | Jain and Harte | 2025 |  | 19 |  |  | 6 | 13 |
| [`2025-kim-mohave`](2025-kim-mohave.yaml) | method | Kim et al. | 2025 | MoHAVE | 0 |  |  |  |  |
| [`2025-kim-prompt-tuning`](2025-kim-prompt-tuning.yaml) | method | Kim et al. | 2025 | Prompt tuning for speaker-adaptive VSR | 0 |  |  |  |  |
| [`2025-liu-hi-avsnn`](2025-liu-hi-avsnn.yaml) | method | Liu et al. | 2025 | HI-AVSNN | 0 |  |  |  |  |
| [`2025-liu-vsr-llm`](2025-liu-vsr-llm.yaml) | method | Liu et al. | 2025 | VSR-LLM | 0 |  |  |  |  |
| [`2025-nguyen-avcocktail`](2025-nguyen-avcocktail.yaml) | dataset | Nguyen et al. | 2025 |  | 1 |  |  | 1 |  |
| [`2025-park-swinlip`](2025-park-swinlip.yaml) | method | Park et al. | 2025 | SwinLip | 7 | 3 | 2 | 1 | 1 |
| [`2025-teng-pv-asr`](2025-teng-pv-asr.yaml) | method | Teng et al. | 2025 | PV-ASR | 2 |  |  | 1 | 1 |
| [`2025-thomas-vallr`](2025-thomas-vallr.yaml) | method | Thomas et al. | 2025 | VALLR | 2 |  |  | 1 | 1 |
| [`2025-wang-glip`](2025-wang-glip.yaml) | method | Wang et al. | 2025 | GLip | 3 |  |  | 2 | 1 |
| [`2025-wang-pu-net`](2025-wang-pu-net.yaml) | method | Wang et al. | 2025 | P&U net | 0 |  |  |  |  |
| [`2025-yeo-mms-llama`](2025-yeo-mms-llama.yaml) | method | Yeo et al. | 2025 | MMS-LLaMA | 1 |  |  |  | 1 |
| [`2025-zhang-av2vec-speaker-adaptation`](2025-zhang-av2vec-speaker-adaptation.yaml) | method | Zhang et al. | 2025 | AV2vec with cross-lingual transfer learning and speaker adaptation | 0 |  |  |  |  |
| [`2025-zhang-mtga`](2025-zhang-mtga.yaml) | method | Zhang et al. | 2025 | MTGA | 0 |  |  |  |  |
| [`2026-jain-lipreading-gap`](2026-jain-lipreading-gap.yaml) | comparative | Jain and Harte | 2026 |  | 0 |  |  |  |  |
| [`2026-kim-dualhyp`](2026-kim-dualhyp.yaml) | method | Kim et al. | 2026 | DualHyp | 0 |  |  |  |  |
| [`2026-kwak-lrs-voxmm`](2026-kwak-lrs-voxmm.yaml) | dataset | Kwak et al. | 2026 |  | 0 |  |  |  |  |
| [`2026-lin-mv2lrs3`](2026-lin-mv2lrs3.yaml) | comparative | Lin et al. | 2026 |  | 0 |  |  |  |  |

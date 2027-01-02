# Person re-identification

Papers that find the images of the same person across cameras, from the whole body, in ranked order, and the results they report on Market-1501 and MSMT17 with supervised training: 137 works (135 method papers, 1 dataset paper, 1 review) and 774 values (241 on MSMT17, 533 on Market-1501). 125 works have values; the other 12 are on the task and report only on other datasets, other measures or other settings, as their notes say. No value is checked by a person yet.

Two datasets and two metrics are recorded:

1. `Market-1501`: the standard test split, 750 identities in the test set, six cameras.
2. `MSMT17`: the standard test split. Some papers name the version (MSMT17_V1 or MSMT17_V2); it is in the free words then.
3. `map`: the mean average precision of the ranked gallery over the queries, in percent.
4. `accuracy`: the rank-1 accuracy, the share of the queries whose first gallery match is the same person, in percent. Papers also write R1, top-1 or CMC-1.

Each row of a result table gives two values here, one for each metric, with the same `protocol_stated`.

`protocol_stated` starts with three sentences:

1. The query setting: `Single query.` or `Query setting not stated.` Many papers do not write the setting; a sentence that only excludes the fusion of several queries counts as not stated. Values with several query images are not recorded.
2. Re-ranking: `No re-ranking.` (the paper says so, or prints the same model with and without it), `Re-ranking.` or `Re-ranking not stated.` Query expansion counts as re-ranking when the paper calls it so.
3. The pretraining: `Pretrained on ImageNet.`, `Pretrained on LUPerson.`, `Pretrained on <name>.`, `No pretraining.` or `Pretraining not stated.`

After these sentences come words of the paper on the backbone, the input size, the stride of the patches, camera labels or other side information, and the version of MSMT17.

Two values are comparable only when the dataset, the query setting, re-ranking and the pretraining agree. A setting that is not stated can be another one, so it does not show that two values are comparable. In the papers that print a model with and without re-ranking, it raises the mean average precision more than the rank-1 accuracy. The pretraining on person images (LUPerson), the input size and the use of camera labels change the values too, so they must be compared as well.

Not recorded: rank-5, rank-10 and mINP; CUHK03, Occluded-Duke, PRID and every other dataset; DukeMTMC-reID, which its authors withdrew: the notes only say when a paper reports it; multi-query values; values for a gallery that has one mean feature for each person in place of the single images; unsupervised, domain-adaptive, domain-generalized, cross-domain, semi-supervised and lifelong re-identification; video-based, text-based, visible-infrared and cloth-changing re-identification. A method that is applied without training to a released model, for example a re-ranking of its features, has no value here; a re-ranking method has values when its authors trained the model that it is tested on. A method paper has the values of its final models only, at most four models or settings for each dataset. When there are more, these are the best by mean average precision; when values with and without re-ranking, or with different pretraining, are both printed, both kinds are kept.

The papers were found in two passes:

1. The first pass (2026-12-27) searched arXiv, Semantic Scholar, OpenAlex and Crossref: 2,090 titles after the removal of duplicates. Its files are the best known methods of the task, then the most cited candidates, then recent ones.
2. The second pass (2026-12-28) searched arXiv and OpenAlex for papers of 2024 to 2026 and for papers with an open copy outside arXiv. Of 92 titles that fit the topic, 70 were read. 57 of them have a file here, and the other 13 are not on the task.

For each paper the arXiv copy was read, or the open copy of the publisher or a preprint server when there is no arXiv copy. It can differ from the published version; the notes name the version. What is missing: 22 titles of the second pass that were not read (16 of them because the download was refused), and older papers without an arXiv copy. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched; SCSN (CVPR 2020) and the paper of Market-1501 (ICCV 2015) are missing, because no other open copy was found.

| File | Type | Authors | Year | Method | Values | Market-1501 | MSMT17 |
|---|---|---|---|---|---|---|---|
| [`2017-hermans-trinet`](2017-hermans-trinet.yaml) | method | Hermans et al. | 2017 | TriNet | 8 | 8 |  |
| [`2017-liu-can`](2017-liu-can.yaml) | method | Liu et al. | 2017 | CAN | 4 | 4 |  |
| [`2017-su-pdc`](2017-su-pdc.yaml) | method | Su et al. | 2017 | PDC | 2 | 2 |  |
| [`2017-sun-svdnet`](2017-sun-svdnet.yaml) | method | Sun et al. | 2017 | SVDNet | 4 | 4 |  |
| [`2017-zhang-alignedreid`](2017-zhang-alignedreid.yaml) | method | Zhang et al. | 2017 | AlignedReID | 4 | 4 |  |
| [`2017-zhao-part-aligned`](2017-zhao-part-aligned.yaml) | method | Zhao et al. | 2017 | Part-Aligned Representation | 2 | 2 |  |
| [`2017-zheng-lsro`](2017-zheng-lsro.yaml) | method | Zheng et al. | 2017 | LSRO | 0 |  |  |
| [`2017-zhong-k-reciprocal-encoding`](2017-zhong-k-reciprocal-encoding.yaml) | method | Zhong et al. | 2017 | k-reciprocal encoding | 8 | 8 |  |
| [`2018-chang-mlfn`](2018-chang-mlfn.yaml) | method | Chang et al. | 2018 | MLFN | 2 | 2 |  |
| [`2018-ge-fd-gan`](2018-ge-fd-gan.yaml) | method | Ge et al. | 2018 | FD-GAN | 2 | 2 |  |
| [`2018-kalayeh-spreid`](2018-kalayeh-spreid.yaml) | method | Kalayeh et al. | 2018 | SPReID | 6 | 6 |  |
| [`2018-li-ha-cnn`](2018-li-ha-cnn.yaml) | method | Li et al. | 2018 | HA-CNN | 2 | 2 |  |
| [`2018-sarfraz-pse-ecn`](2018-sarfraz-pse-ecn.yaml) | method | Sarfraz et al. | 2018 | PSE | 6 | 6 |  |
| [`2018-si-duatm`](2018-si-duatm.yaml) | method | Si et al. | 2018 | DuATM | 2 | 2 |  |
| [`2018-suh-part-aligned-bilinear`](2018-suh-part-aligned-bilinear.yaml) | method | Suh et al. | 2018 | Part-Aligned Bilinear Representations | 8 | 8 |  |
| [`2018-sun-pcb`](2018-sun-pcb.yaml) | method | Sun et al. | 2018 | PCB | 6 | 6 |  |
| [`2018-wang-mgn`](2018-wang-mgn.yaml) | method | Wang et al. | 2018 | MGN | 4 | 4 |  |
| [`2018-wei-msmt17`](2018-wei-msmt17.yaml) | dataset | Wei et al. | 2018 |  | 6 |  | 6 |
| [`2018-xu-aacn`](2018-xu-aacn.yaml) | method | Xu et al. | 2018 | AACN | 4 | 4 |  |
| [`2018-zheng-identification-verification`](2018-zheng-identification-verification.yaml) | method | Zheng et al. | 2018 | Identification-verification model | 6 | 6 |  |
| [`2018-zhong-camstyle`](2018-zhong-camstyle.yaml) | method | Zhong et al. | 2018 | CamStyle | 4 | 4 |  |
| [`2019-chen-abd-net`](2019-chen-abd-net.yaml) | method | Chen et al. | 2019 | ABD-Net | 4 | 2 | 2 |
| [`2019-chen-mhn`](2019-chen-mhn.yaml) | method | Chen et al. | 2019 | MHN | 4 | 4 |  |
| [`2019-dai-bdb`](2019-dai-bdb.yaml) | method | Dai et al. | 2019 | BDB | 4 | 4 |  |
| [`2019-fan-spherereid`](2019-fan-spherereid.yaml) | method | Fan et al. | 2019 | SphereReID | 2 | 2 |  |
| [`2019-fu-hpm`](2019-fu-hpm.yaml) | method | Fu et al. | 2019 | HPM | 2 | 2 |  |
| [`2019-guo-p2-net`](2019-guo-p2-net.yaml) | method | Guo et al. | 2019 | P2-Net | 4 | 4 |  |
| [`2019-hou-ianet`](2019-hou-ianet.yaml) | method | Hou et al. | 2019 | IANet | 4 | 2 | 2 |
| [`2019-lin-apr`](2019-lin-apr.yaml) | method | Lin et al. | 2019 | APR | 4 | 4 |  |
| [`2019-luo-bag-of-tricks`](2019-luo-bag-of-tricks.yaml) | method | Luo et al. | 2019 | Bag of Tricks | 4 | 4 |  |
| [`2019-quan-auto-reid`](2019-quan-auto-reid.yaml) | method | Quan et al. | 2019 | Auto-ReID | 4 | 4 |  |
| [`2019-sun-vpm`](2019-sun-vpm.yaml) | method | Sun et al. | 2019 | VPM | 2 | 2 |  |
| [`2019-tay-aanet`](2019-tay-aanet.yaml) | method | Tay et al. | 2019 | AANet | 6 | 6 |  |
| [`2019-wang-st-reid`](2019-wang-st-reid.yaml) | method | Wang et al. | 2019 | st-ReID | 6 | 6 |  |
| [`2019-xia-sona-net`](2019-xia-sona-net.yaml) | method | Xia et al. | 2019 | SONA-Net | 6 | 6 |  |
| [`2019-zhang-dsa-reid`](2019-zhang-dsa-reid.yaml) | method | Zhang et al. | 2019 | DSA-reID | 2 | 2 |  |
| [`2019-zheng-casn`](2019-zheng-casn.yaml) | method | Zheng et al. | 2019 | CASN | 4 | 4 |  |
| [`2019-zheng-dg-net`](2019-zheng-dg-net.yaml) | method | Zheng et al. | 2019 | DG-Net | 4 | 2 | 2 |
| [`2019-zheng-pie`](2019-zheng-pie.yaml) | method | Zheng et al. | 2019 | PIE | 6 | 6 |  |
| [`2019-zhou-osnet`](2019-zhou-osnet.yaml) | method | Zhou et al. | 2019 | OSNet | 8 | 4 | 4 |
| [`2020-bai-deep-person`](2020-bai-deep-person.yaml) | method | Bai et al. | 2020 | Deep-Person | 3 | 3 |  |
| [`2020-luo-bnneck`](2020-luo-bnneck.yaml) | method | Luo et al. | 2020 | BNNeck | 8 | 8 |  |
| [`2020-ly-system-at-level`](2020-ly-system-at-level.yaml) | method | Ly et al. | 2020 | Ours, pre-filtering by attribute down black | 2 | 2 |  |
| [`2020-sun-circle-loss`](2020-sun-circle-loss.yaml) | method | Sun et al. | 2020 | Circle Loss | 8 | 4 | 4 |
| [`2020-wang-horeid`](2020-wang-horeid.yaml) | method | Wang et al. | 2020 | HOReID | 2 | 2 |  |
| [`2020-zhang-rga-sc`](2020-zhang-rga-sc.yaml) | method | Zhang et al. | 2020 | RGA-SC | 4 | 2 | 2 |
| [`2017-zhong-random-erasing`](2017-zhong-random-erasing.yaml) | method | Zhong et al. | 2020 | Random Erasing | 8 | 8 |  |
| [`2020-zhu-isp`](2020-zhu-isp.yaml) | method | Zhu et al. | 2020 | ISP | 2 | 2 |  |
| [`2021-fu-luperson`](2021-fu-luperson.yaml) | method | Fu et al. | 2021 | LUPerson | 12 | 6 | 6 |
| [`2021-he-transreid`](2021-he-transreid.yaml) | method | He et al. | 2021 | TransReID | 16 | 8 | 8 |
| [`2021-li-cdnet`](2021-li-cdnet.yaml) | method | Li et al. | 2021 | CDNet | 12 | 6 | 6 |
| [`2021-li-pat`](2021-li-pat.yaml) | method | Li et al. | 2021 | PAT | 2 | 2 |  |
| [`2021-luo-transreid-ssl`](2021-luo-transreid-ssl.yaml) | method | Luo et al. | 2021 | TransReID-SSL | 12 | 6 | 6 |
| [`2021-ni-flipreid`](2021-ni-flipreid.yaml) | method | Ni and Rahtu | 2021 | FlipReID | 16 | 8 | 8 |
| [`2021-rao-cal`](2021-rao-cal.yaml) | method | Rao et al. | 2021 | CAL | 8 | 4 | 4 |
| [`2021-wieczorek-ctl`](2021-wieczorek-ctl.yaml) | method | Wieczorek et al. | 2021 | CTL | 0 |  |  |
| [`2021-zhang-hat`](2021-zhang-hat.yaml) | method | Zhang et al. | 2021 | HAT | 4 | 2 | 2 |
| [`2022-eom-disentangled-representations-s`](2022-eom-disentangled-representations-s.yaml) | method | Eom et al. | 2022 | IS-GAN | 8 | 8 |  |
| [`2022-fu-pnl`](2022-fu-pnl.yaml) | method | Fu et al. | 2022 | PNL | 16 | 8 | 8 |
| [`2022-wang-nformer`](2022-wang-nformer.yaml) | method | Wang et al. | 2022 | NFormer | 12 | 8 | 4 |
| [`2022-wang-pfd`](2022-wang-pfd.yaml) | method | Wang et al. | 2022 | PFD | 8 | 4 | 4 |
| [`2022-ye-agw`](2022-ye-agw.yaml) | method | Ye et al. | 2022 | AGW | 4 | 2 | 2 |
| [`2022-zhou-osnet-ain`](2022-zhou-osnet-ain.yaml) | method | Zhou et al. | 2022 | OSNet | 10 | 6 | 4 |
| [`2022-zhu-dcal`](2022-zhu-dcal.yaml) | method | Zhu et al. | 2022 | DCAL | 16 | 8 | 8 |
| [`2022-zhu-pass`](2022-zhu-pass.yaml) | method | Zhu et al. | 2022 | PASS | 16 | 8 | 8 |
| [`2023-chen-solider`](2023-chen-solider.yaml) | method | Chen et al. | 2023 | SOLIDER | 12 | 6 | 6 |
| [`2023-ci-unihcp`](2023-ci-unihcp.yaml) | method | Ci et al. | 2023 | UniHCP | 4 | 2 | 2 |
| [`2023-he-fastreid`](2023-he-fastreid.yaml) | method | He et al. | 2023 | FastReID | 16 | 8 | 8 |
| [`2023-jia-drl-net`](2023-jia-drl-net.yaml) | method | Jia et al. | 2023 | DRL-Net | 4 | 2 | 2 |
| [`2023-li-clip-reid`](2023-li-clip-reid.yaml) | method | Li et al. | 2023 | CLIP-ReID | 12 | 6 | 6 |
| [`2023-somers-bpbreid`](2023-somers-bpbreid.yaml) | method | Somers et al. | 2023 | BPBreID | 6 | 6 |  |
| [`2024-cui-profd`](2024-cui-profd.yaml) | method | Cui et al. | 2024 | ProFD | 4 | 4 |  |
| [`2024-dong-hierarchical-attentive-feature`](2024-dong-hierarchical-attentive-feature.yaml) | method | Dong and Lu | 2024 | Hi-AFA | 8 | 4 | 4 |
| [`2024-ferdous-robust-ensemble-orthogonal`](2024-ferdous-robust-ensemble-orthogonal.yaml) | method | Ferdous and Li | 2024 | OFOH | 2 | 2 |  |
| [`2024-fu-mutual-distillation`](2024-fu-mutual-distillation.yaml) | method | Fu et al. | 2024 | MDPR | 2 | 2 |  |
| [`2024-han-branch-attention`](2024-han-branch-attention.yaml) | method | Han et al. | 2024 | EMANet | 2 | 2 |  |
| [`2024-he-instruct-reid`](2024-he-instruct-reid.yaml) | method | He et al. | 2024 | IRM++ | 6 | 3 | 3 |
| [`2024-he-irm`](2024-he-irm.yaml) | method | He et al. | 2024 | IRM | 8 | 4 | 4 |
| [`2024-hong-tran-gcn`](2024-hong-tran-gcn.yaml) | method | Hong et al. | 2024 | Tran-GCN | 4 | 2 | 2 |
| [`2024-hu-personmae`](2024-hu-personmae.yaml) | method | Hu et al. | 2024 | PersonMAE | 8 | 4 | 4 |
| [`2024-jiang-data-augmentation-centric`](2024-jiang-data-augmentation-centric.yaml) | review | Jiang et al. | 2024 |  | 0 |  |  |
| [`2024-jin-lightweight-edge-computing`](2024-jin-lightweight-edge-computing.yaml) | method | Jin et al. | 2024 | ADLN | 8 | 8 |  |
| [`2024-jung-paformer`](2024-jung-paformer.yaml) | method | Jung et al. | 2024 | PAFormer | 4 | 4 |  |
| [`2024-kim-spatial-temporal-fusion`](2024-kim-spatial-temporal-fusion.yaml) | method | Kim et al. | 2024 | FusionNet | 4 | 4 |  |
| [`2024-niu-synthesizing-data-diffusion`](2024-niu-synthesizing-data-diffusion.yaml) | method | Niu et al. | 2024 | Diff-Person | 16 | 8 | 8 |
| [`2024-robbins-daliid`](2024-robbins-daliid.yaml) | method | Robbins et al. | 2024 | DaliReID | 8 | 4 | 4 |
| [`2024-singh-facial-body-features`](2024-singh-facial-body-features.yaml) | method | Singh et al. | 2024 | MPRe-ID | 2 | 2 |  |
| [`2024-sun-psf-c-net`](2024-sun-psf-c-net.yaml) | method | Sun et al. | 2024 | PSF-C-Net | 8 | 8 |  |
| [`2024-tan-partformer`](2024-tan-partformer.yaml) | method | Tan et al. | 2024 | PartFormer | 8 | 4 | 4 |
| [`2024-yu-multiple-local-feature`](2024-yu-multiple-local-feature.yaml) | method | Yu et al. | 2024 | MFA | 2 | 2 |  |
| [`2024-zheng-versatile-framework-scene`](2024-zheng-versatile-framework-scene.yaml) | method | Zheng et al. | 2024 | VersReID | 4 | 2 | 2 |
| [`2024-zhou-research-through-local`](2024-zhou-research-through-local.yaml) | method | Zhou et al. | 2024 | MGNACP | 4 | 4 |  |
| [`2024-zhu-aaformer`](2024-zhu-aaformer.yaml) | method | Zhu et al. | 2024 | AAformer | 4 | 2 | 2 |
| [`2024-zuo-cross-video-identity`](2024-zuo-cross-video-identity.yaml) | method | Zuo et al. | 2024 | CION | 16 | 8 | 8 |
| [`2025-al-fusion-attention-graph`](2025-al-fusion-attention-graph.yaml) | method | al. | 2025 | Fusion of Attention and Graph-Based Deep Learning | 0 |  |  |
| [`2025-aufschlager-following-the-clues`](2025-aufschlager-following-the-clues.yaml) | method | Aufschläger et al. | 2025 | cRID | 8 | 8 |  |
| [`2025-che-enhancing-uncertainty-feature`](2025-che-enhancing-uncertainty-feature.yaml) | method | Che et al. | 2025 | UFFM + AMC | 0 |  |  |
| [`2025-che-ranking-method-k`](2025-che-ranking-method-k.yaml) | method | Che et al. | 2025 | KWF | 0 |  |  |
| [`2025-eom-cerberus`](2025-eom-cerberus.yaml) | method | Eom et al. | 2025 | Cerberus | 2 | 2 |  |
| [`2025-he-adept`](2025-he-adept.yaml) | method | He et al. | 2025 | Adept | 6 | 3 | 3 |
| [`2025-hu-personvit`](2025-hu-personvit.yaml) | method | Hu et al. | 2025 | PersonViT | 12 | 6 | 6 |
| [`2025-ji-sssc-transreid`](2025-ji-sssc-transreid.yaml) | method | Ji et al. | 2025 | SSSC-TransReID | 4 | 2 | 2 |
| [`2025-li-transformer-robust-occluded`](2025-li-transformer-robust-occluded.yaml) | method | Li et al. | 2025 | Sh-ViT | 0 |  |  |
| [`2025-liu-enhanced-super-resolution`](2025-liu-enhanced-super-resolution.yaml) | method | Liu et al. | 2025 | SR enhancement + ReID | 8 | 8 |  |
| [`2025-liu-local-global-transformer`](2025-liu-local-global-transformer.yaml) | method | Liu et al. | 2025 | LA Module | 2 | 2 |  |
| [`2025-mamedov-remix`](2025-mamedov-remix.yaml) | method | Mamedov et al. | 2025 | ReMix | 8 | 4 | 4 |
| [`2025-muzaddid-generalized-class-prototypes`](2025-muzaddid-generalized-class-prototypes.yaml) | method | Muzaddid and Beksi | 2025 | GCP | 0 |  |  |
| [`2025-psalta-what-really-matters`](2025-psalta-what-really-matters.yaml) | method | Psalta et al. | 2025 | MoSAIC-ReID | 2 | 2 |  |
| [`2025-pulakurthi-effective-dual-region`](2025-pulakurthi-effective-dual-region.yaml) | method | Pulakurthi et al. | 2025 | Dual-region augmentation | 4 | 4 |  |
| [`2025-somers-promptable`](2025-somers-promptable.yaml) | method | Somers et al. | 2025 | KPR | 8 | 8 |  |
| [`2025-wang-cross-attention-guided`](2025-wang-cross-attention-guided.yaml) | method | Wang and Yang | 2025 | Cross-Attention Guided Local Feature Enhanced Multi-Branch Network | 2 | 2 |  |
| [`2025-wang-dynamic-pattern-alignment`](2025-wang-dynamic-pattern-alignment.yaml) | method | Wang et al. | 2025 | DPAL | 0 |  |  |
| [`2025-wang-fusionreid`](2025-wang-fusionreid.yaml) | method | Wang et al. | 2025 | FusionReID | 16 | 8 | 8 |
| [`2025-wang-informative-attention-weights`](2025-wang-informative-attention-weights.yaml) | method | Wang et al. | 2025 | RIB | 16 | 8 | 8 |
| [`2025-xie-scing`](2025-xie-scing.yaml) | method | Xie et al. | 2025 | SCING | 2 | 2 |  |
| [`2025-yuan-neighbor-based-feature`](2025-yuan-neighbor-based-feature.yaml) | method | Yuan et al. | 2025 | DMON-ARO | 0 |  |  |
| [`2025-yuan-pose2id`](2025-yuan-pose2id.yaml) | method | Yuan et al. | 2025 | Pose2ID | 10 | 8 | 2 |
| [`2025-zhang-dual-path-attention`](2025-zhang-dual-path-attention.yaml) | method | Zhang et al. | 2025 | DPANet | 4 | 2 | 2 |
| [`2025-zhang-foreground-aware-transformer`](2025-zhang-foreground-aware-transformer.yaml) | method | Zhang et al. | 2025 | Foreground-aware transformer network | 4 | 2 | 2 |
| [`2025-zhang-te-transreid`](2025-zhang-te-transreid.yaml) | method | Zhang et al. | 2025 | TE-TransReID | 4 | 2 | 2 |
| [`2025-zhu-deep-algorithm-based`](2025-zhu-deep-algorithm-based.yaml) | method | Zhu et al. | 2025 | SCNet | 6 | 4 | 2 |
| [`2026-alshakree-role-specialized-tri`](2026-alshakree-role-specialized-tri.yaml) | method | Alshakree and Polat | 2026 | TS-FFNet | 2 | 2 |  |
| [`2026-baoues-perdiff`](2026-baoues-perdiff.yaml) | method | Baoues et al. | 2026 | PerDiff | 2 | 2 |  |
| [`2026-fauzan-separating-protocol-effects`](2026-fauzan-separating-protocol-effects.yaml) | method | Fauzan et al. | 2026 | LR prior | 4 | 4 |  |
| [`2026-gu-reidmamba`](2026-gu-reidmamba.yaml) | method | Gu et al. | 2026 | ReIDMamba | 16 | 8 | 8 |
| [`2026-ijaz-visnet`](2026-ijaz-visnet.yaml) | method | Ijaz and Javed | 2026 | VisNet | 2 | 2 |  |
| [`2026-jamal-deeply-supervised-self`](2026-jamal-deeply-supervised-self.yaml) | method | Jamal and Zhao | 2026 | DSA | 4 | 4 |  |
| [`2026-kim-pose-dive`](2026-kim-pose-dive.yaml) | method | Kim et al. | 2026 | Pose-dIVE | 12 | 8 | 4 |
| [`2026-lakshmi-siamese-network`](2026-lakshmi-siamese-network.yaml) | method | Lakshmi et al. | 2026 | Siamese network with uniformity loss | 0 |  |  |
| [`2026-li-anfi`](2026-li-anfi.yaml) | method | Li et al. | 2026 | ANFI | 5 | 2 | 3 |
| [`2026-shu-drformer`](2026-shu-drformer.yaml) | method | Shu et al. | 2026 | DRFormer | 4 | 2 | 2 |
| [`2026-wang-lvlm-reid`](2026-wang-lvlm-reid.yaml) | method | Wang et al. | 2026 | LVLM-ReID | 2 | 2 |  |
| [`2026-xie-wsnet`](2026-xie-wsnet.yaml) | method | Xie et al. | 2026 | WSNet | 4 | 2 | 2 |
| [`2026-zhang-thinking-before-matching`](2026-zhang-thinking-before-matching.yaml) | method | Zhang et al. | 2026 | ReID-R | 0 |  |  |
| [`2026-zheng-from-global-to-local`](2026-zheng-from-global-to-local.yaml) | method | Zheng et al. | 2026 | SAGA-ReID | 8 | 4 | 4 |
| [`2026-zhou-aladin`](2026-zhou-aladin.yaml) | method | Zhou et al. | 2026 | ALADIN | 8 | 4 | 4 |
| [`2026-zhou-intra-class-diversity`](2026-zhou-intra-class-diversity.yaml) | method | Zhou and Chen | 2026 | ICD | 8 | 4 | 4 |

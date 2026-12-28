# Crowd counting

Papers that count the people in an image of a crowd, often with a density map or with one point for each head, and the results they report on ShanghaiTech Part A, ShanghaiTech Part B and UCF-QNRF: 118 works (116 method papers, 2 comparative studies) and 700 values (262 on ShanghaiTech-A, 250 on ShanghaiTech-B, 188 on UCF-QNRF). 100 works have values. The other 18 are on the task and have none, most of them because the paper does not name the evaluated set, as their notes say. No value is checked by a person yet.

Three datasets and two metrics are recorded:

1. `ShanghaiTech-A`: ShanghaiTech Part A, dense crowds from the internet, 182 test images.
2. `ShanghaiTech-B`: ShanghaiTech Part B, streets of Shanghai, 316 test images.
3. `UCF-QNRF`: UCF-QNRF, dense crowds from the internet, 334 test images.
4. `mae`: the mean absolute error of the count of an image, in persons. Lower is better.
5. `rmse`: the root of the mean squared error of the count of an image, in persons. Lower is better.

Most papers of this topic write `MSE` for the root of the mean squared error. Such a value has the metric `rmse` here, and its `protocol_stated` ends with `Printed as MSE.` The metric `mse` is not used in this topic.

`protocol_stated` starts with two sentences:

1. The split, always `Test set.`
2. The pretraining of the network: `Pretrained on ImageNet.`, `Pretrained on <name>.`, `No pretraining.` or `Pretraining not stated.`

After these sentences come words of the paper on the backbone and on extra crowd data.

Two values are comparable only when the dataset and the metric agree. The pretraining, the backbone and extra crowd data change the values too, so they must be compared as well. A setting that is not stated can be another one, so it does not show that two values are comparable.

Not recorded: the normalized error (NAE); the scores of the localization; the quality of the density map (PSNR, SSIM); UCF_CC_50, NWPU-Crowd, JHU-CROWD++, WorldExpo'10, Mall, UCSD and every other dataset; tests on a dataset without training on it; domain adaptation; training with a part of the labels, with the counts only or without labels; video, several cameras, thermal and depth images; the counting of vehicles, cells or other objects. A method paper has the values of its final models only, at most four models or settings for each dataset.

The papers were found in two passes:

1. The first pass (2026-12-27) searched arXiv, Semantic Scholar, OpenAlex and Crossref: 1,527 titles after the removal of duplicates. Its files are the best known methods of the task, then the most cited candidates, then recent ones.
2. The second pass (2026-12-28) searched arXiv and OpenAlex for papers of 2024 to 2026, also for open copies outside arXiv, and looked up well known methods without an arXiv copy. Of 65 titles that fit the topic, 44 were read. 38 of them have a file here. The other 6 are not on the topic: domain generalization, training with counts or rough labels, zero-shot counting and video.

For each paper the arXiv copy was read, or the open copy of the publisher when there is no arXiv copy. It can differ from the published version; the notes name the version. What is missing: 14 titles of the second pass that were not read (the download of 7 was refused, and 7 have no link to an open file), 6 more in which a word search found no table on the three datasets, 1 without a usable record, and older papers without an arXiv copy. The open access site of CVPR, ICCV and WACV refuses automated requests, so it was not searched. Well known methods that are missing for these reasons are MCNN, SANet, ASNet, ChfL, DMCNet and the generalized loss (GLoss).

| File | Type | Authors | Year | Method | Values | ShanghaiTech-A | ShanghaiTech-B | UCF-QNRF |
|---|---|---|---|---|---|---|---|---|
| [`2017-sam-switch-cnn`](2017-sam-switch-cnn.yaml) | method | Sam et al. | 2017 | Switch-CNN | 4 | 2 | 2 |  |
| [`2017-sindagi-cascaded-mtl`](2017-sindagi-cascaded-mtl.yaml) | method | Sindagi and Patel | 2017 | Cascaded Multi-task Learning | 4 | 2 | 2 |  |
| [`2017-sindagi-cp-cnn`](2017-sindagi-cp-cnn.yaml) | method | Sindagi and Patel | 2017 | CP-CNN | 4 | 2 | 2 |  |
| [`2017-zeng-mscnn`](2017-zeng-mscnn.yaml) | method | Zeng et al. | 2017 | MSCNN | 4 | 2 | 2 |  |
| [`2018-idrees-composition-loss`](2018-idrees-composition-loss.yaml) | method | Idrees et al. | 2018 | Composition Loss | 2 |  |  | 2 |
| [`2018-li-csrnet`](2018-li-csrnet.yaml) | method | Li et al. | 2018 | CSRNet | 4 | 2 | 2 |  |
| [`2018-liu-decidenet`](2018-liu-decidenet.yaml) | method | Liu et al. | 2018 | DecideNet | 4 |  | 4 |  |
| [`2018-liu-deep-recurrent-spatial-aware-network`](2018-liu-deep-recurrent-spatial-aware-network.yaml) | method | Liu et al. | 2018 | Deep Recurrent Spatial-Aware Network | 4 | 2 | 2 |  |
| [`2018-liu-learning-to-rank`](2018-liu-learning-to-rank.yaml) | method | Liu et al. | 2018 | Learning to Rank | 8 | 4 | 4 |  |
| [`2018-ranjan-ic-cnn`](2018-ranjan-ic-cnn.yaml) | method | Ranjan et al. | 2018 | ic-CNN | 8 | 4 | 4 |  |
| [`2018-sam-ig-cnn`](2018-sam-ig-cnn.yaml) | method | Sam et al. | 2018 | IG-CNN | 4 | 2 | 2 |  |
| [`2018-sam-tdf-cnn`](2018-sam-tdf-cnn.yaml) | method | Sam and Babu | 2018 | TDF-CNN | 4 | 2 | 2 |  |
| [`2018-zhang-sacnn`](2018-zhang-sacnn.yaml) | method | Zhang et al. | 2018 | SaCNN | 4 | 2 | 2 |  |
| [`2019-cheng-mcml`](2019-cheng-mcml.yaml) | method | Cheng et al. | 2019 | McML | 12 | 6 | 6 |  |
| [`2019-cheng-spanet`](2019-cheng-spanet.yaml) | method | Cheng et al. | 2019 | SPANet | 12 | 6 | 6 |  |
| [`2019-gao-scar`](2019-gao-scar.yaml) | method | Gao et al. | 2019 | SCAR | 4 | 2 | 2 |  |
| [`2019-hossain-scale-aware-attention`](2019-hossain-scale-aware-attention.yaml) | method | Hossain et al. | 2019 | Scale-aware attention network | 2 |  | 2 |  |
| [`2019-jiang-tednet`](2019-jiang-tednet.yaml) | method | Jiang et al. | 2019 | TEDnet | 6 | 2 | 2 | 2 |
| [`2019-liu-adcrowdnet`](2019-liu-adcrowdnet.yaml) | method | Liu et al. | 2019 | ADCrowdNet | 16 | 8 | 8 |  |
| [`2019-liu-can`](2019-liu-can.yaml) | method | Liu et al. | 2019 | CAN | 6 | 2 | 2 | 2 |
| [`2019-liu-dssinet`](2019-liu-dssinet.yaml) | method | Liu et al. | 2019 | DSSINet | 6 | 2 | 2 | 2 |
| [`2019-liu-psddn`](2019-liu-psddn.yaml) | method | Liu et al. | 2019 | PSDDN | 8 | 4 | 4 |  |
| [`2019-ma-bayesian-loss`](2019-ma-bayesian-loss.yaml) | method | Ma et al. | 2019 | Bayesian Loss | 12 | 4 | 4 | 4 |
| [`2019-shi-focus-for-free`](2019-shi-focus-for-free.yaml) | method | Shi et al. | 2019 | Focus for Free | 6 | 2 | 2 | 2 |
| [`2019-shi-pacnn`](2019-shi-pacnn.yaml) | method | Shi et al. | 2019 | PACNN | 8 | 4 | 4 |  |
| [`2019-sindagi-ia-dccn`](2019-sindagi-ia-dccn.yaml) | method | Sindagi and Patel | 2019 | IA-DCCN | 6 | 2 | 2 | 2 |
| [`2019-sindagi-mbttbf-scfb`](2019-sindagi-mbttbf-scfb.yaml) | method | Sindagi and Patel | 2019 | MBTTBF-SCFB | 6 | 2 | 2 | 2 |
| [`2019-wang-sfcn`](2019-wang-sfcn.yaml) | method | Wang et al. | 2019 | SFCN | 0 |  |  |  |
| [`2019-xiong-s-dcnet`](2019-xiong-s-dcnet.yaml) | method | Xiong et al. | 2019 | S-DCNet | 6 | 2 | 2 | 2 |
| [`2019-xu-l2sm`](2019-xu-l2sm.yaml) | method | Xu et al. | 2019 | L2SM | 6 | 2 | 2 | 2 |
| [`2019-yan-pgcnet`](2019-yan-pgcnet.yaml) | method | Yan et al. | 2019 | PGCNet | 4 | 2 | 2 |  |
| [`2019-zhu-sfanet`](2019-zhu-sfanet.yaml) | method | Zhu et al. | 2019 | SFANet | 10 | 4 | 4 | 2 |
| [`2020-gao-pcc-net`](2020-gao-pcc-net.yaml) | method | Gao et al. | 2020 | PCC Net | 6 | 2 | 2 | 2 |
| [`2020-liu-adaptive-mixture-regression`](2020-liu-adaptive-mixture-regression.yaml) | method | Liu et al. | 2020 | Adaptive Mixture Regression Network | 6 | 2 | 2 | 2 |
| [`2020-liu-libranet`](2020-liu-libranet.yaml) | method | Liu et al. | 2020 | LibraNet | 6 | 2 | 2 | 2 |
| [`2020-luo-hygnn`](2020-luo-hygnn.yaml) | method | Luo et al. | 2020 | HyGnn | 6 | 2 | 2 | 2 |
| [`2020-miao-sdanet`](2020-miao-sdanet.yaml) | method | Miao et al. | 2020 | SDANet | 4 | 2 | 2 |  |
| [`2020-oh-dubnet`](2020-oh-dubnet.yaml) | method | Oh et al. | 2020 | DUBNet | 6 | 2 | 2 | 2 |
| [`2020-sajid-zoomcount`](2020-sajid-zoomcount.yaml) | method | Sajid et al. | 2020 | ZoomCount | 8 | 4 |  | 4 |
| [`2020-sam-lsc-cnn`](2020-sam-lsc-cnn.yaml) | method | Sam et al. | 2020 | LSC-CNN | 6 | 2 | 2 | 2 |
| [`2020-sindagi-cg-drcn`](2020-sindagi-cg-drcn.yaml) | method | Sindagi et al. | 2020 | CG-DRCN | 12 | 4 | 4 | 4 |
| [`2020-sindagi-ha-ccn`](2020-sindagi-ha-ccn.yaml) | method | Sindagi and Patel | 2020 | HA-CCN | 6 | 2 | 2 | 2 |
| [`2020-tian-padnet`](2020-tian-padnet.yaml) | method | Tian et al. | 2020 | PaDNet | 6 | 2 | 2 | 2 |
| [`2020-wan-noisycc`](2020-wan-noisycc.yaml) | method | Wan and Chan | 2020 | Noise-modeling loss | 6 |  |  | 6 |
| [`2020-wang-dm-count`](2020-wang-dm-count.yaml) | method | Wang et al. | 2020 | DM-Count | 2 |  |  | 2 |
| [`2021-abousamra-topocount`](2021-abousamra-topocount.yaml) | method | Abousamra et al. | 2021 | TopoCount | 6 |  |  | 6 |
| [`2021-chen-dkpnet`](2021-chen-dkpnet.yaml) | method | Chen et al. | 2021 | DKPNet | 12 | 4 | 4 | 4 |
| [`2021-dai-dsnet`](2021-dai-dsnet.yaml) | method | Dai et al. | 2021 | DSNet | 6 | 2 | 2 | 2 |
| [`2021-lin-s3`](2021-lin-s3.yaml) | method | Lin et al. | 2021 | S3 | 6 | 2 | 2 | 2 |
| [`2021-ma-uot`](2021-ma-uot.yaml) | method | Ma et al. | 2021 | UOT | 6 | 2 | 2 | 2 |
| [`2021-ranjan-ctn`](2021-ranjan-ctn.yaml) | method | Ranjan et al. | 2021 | CTN | 6 | 2 | 2 | 2 |
| [`2021-rong-cfanet`](2021-rong-cfanet.yaml) | method | Rong and Li | 2021 | CFANet | 6 | 2 | 2 | 2 |
| [`2021-song-p2pnet`](2021-song-p2pnet.yaml) | method | Song et al. | 2021 | P2PNet | 6 | 2 | 2 | 2 |
| [`2021-song-sasnet`](2021-song-sasnet.yaml) | method | Song et al. | 2021 | SASNet | 0 |  |  |  |
| [`2021-thanasutives-m-sfanet`](2021-thanasutives-m-sfanet.yaml) | method | Thanasutives et al. | 2021 | M-SFANet | 18 | 6 | 6 | 6 |
| [`2021-tian-cctrans`](2021-tian-cctrans.yaml) | method | Tian et al. | 2021 | CCTrans | 6 | 2 | 2 | 2 |
| [`2021-wang-crowd-sdnet`](2021-wang-crowd-sdnet.yaml) | method | Wang et al. | 2021 | Crowd-SDNet | 4 | 2 | 2 |  |
| [`2021-wang-uepnet`](2021-wang-uepnet.yaml) | method | Wang et al. | 2021 | UEPNet | 6 | 2 | 2 | 2 |
| [`2022-liang-cltr`](2022-liang-cltr.yaml) | method | Liang et al. | 2022 | CLTR | 6 | 2 | 2 | 2 |
| [`2022-lin-man`](2022-lin-man.yaml) | method | Lin et al. | 2022 | MAN | 4 | 2 |  | 2 |
| [`2022-wang-sganet`](2022-wang-sganet.yaml) | method | Wang and Breckon | 2022 | SGANet | 12 | 4 | 4 | 4 |
| [`2022-xu-autoscale`](2022-xu-autoscale.yaml) | method | Xu et al. | 2022 | AutoScale | 12 | 4 | 4 | 4 |
| [`2022-yan-pfdnet`](2022-yan-pfdnet.yaml) | method | Yan et al. | 2022 | PFDNet | 8 | 2 | 2 | 4 |
| [`2022-yang-crowdformer`](2022-yang-crowdformer.yaml) | method | Yang et al. | 2022 | CrowdFormer | 6 | 2 | 2 | 2 |
| [`2023-chen-ctasnet`](2023-chen-ctasnet.yaml) | method | Chen et al. | 2023 | CTASNet | 6 | 2 | 2 | 2 |
| [`2023-du-hmode-rel`](2023-du-hmode-rel.yaml) | method | Du et al. | 2023 | HMoDE+REL | 8 | 4 | 4 |  |
| [`2023-han-steerer`](2023-han-steerer.yaml) | method | Han et al. | 2023 | STEERER | 0 |  |  |  |
| [`2023-liang-fidtm`](2023-liang-fidtm.yaml) | method | Liang et al. | 2023 | FIDTM | 6 | 2 | 2 | 2 |
| [`2023-liu-pet`](2023-liu-pet.yaml) | method | Liu et al. | 2023 | PET | 6 | 2 | 2 | 2 |
| [`2023-wu-crowd-hat`](2023-wu-crowd-hat.yaml) | method | Wu and Yang | 2023 | Crowd Hat | 0 |  |  |  |
| [`2023-xiong-ss-dcnet`](2023-xiong-ss-dcnet.yaml) | method | Xiong et al. | 2023 | SS-DCNet | 12 | 4 | 4 | 4 |
| [`2024-chaudhuri-fga`](2024-chaudhuri-fga.yaml) | method | Chaudhuri et al. | 2024 | FGA | 8 | 4 | 4 |  |
| [`2024-chaudhuri-lightweight-feature-fusion`](2024-chaudhuri-lightweight-feature-fusion.yaml) | method | Chaudhuri et al. | 2024 | ASFNet | 8 | 4 | 4 |  |
| [`2024-chen-apgcc`](2024-chen-apgcc.yaml) | method | Chen et al. | 2024 | APGCC | 6 | 2 | 2 | 2 |
| [`2024-chen-ldfnet`](2024-chen-ldfnet.yaml) | method | Chen et al. | 2024 | LDFNet | 24 | 8 | 8 | 8 |
| [`2024-chhipa-mobius-transform-mitigating`](2024-chhipa-mobius-transform-mitigating.yaml) | method | Chhipa et al. | 2024 | MPD | 0 |  |  |  |
| [`2024-dobryshev-accurate-intelligent-surveilla`](2024-dobryshev-accurate-intelligent-surveilla.yaml) | method | Dobryshev and Maksymov | 2024 | Deep encoder-decoder with hierarchical features and focus blocks based on VGG16 | 0 |  |  |  |
| [`2024-gu-cc-detr`](2024-gu-cc-detr.yaml) | method | Gu et al. | 2024 | CC-DETR | 6 | 2 | 2 | 2 |
| [`2024-guo-mprompt`](2024-guo-mprompt.yaml) | method | Guo et al. | 2024 | mPrompt | 12 | 4 | 4 | 4 |
| [`2024-khan-curriculum-it-worthy`](2024-khan-curriculum-it-worthy.yaml) | comparative | Khan et al. | 2024 |  | 0 |  |  |  |
| [`2024-lin-gramformer`](2024-lin-gramformer.yaml) | method | Lin et al. | 2024 | Gramformer | 4 | 2 |  | 2 |
| [`2024-ma-fgenet`](2024-ma-fgenet.yaml) | method | Ma et al. | 2024 | FGENet | 6 | 2 | 2 | 2 |
| [`2024-ma-vmambacc`](2024-ma-vmambacc.yaml) | method | Ma et al. | 2024 | VMambaCC | 6 | 2 | 2 | 2 |
| [`2024-ranasinghe-crowddiff`](2024-ranasinghe-crowddiff.yaml) | method | Ranasinghe et al. | 2024 | CrowdDiff | 6 | 2 | 2 | 2 |
| [`2024-sun-tam-rtm`](2024-sun-tam-rtm.yaml) | method | Sun et al. | 2024 | TAM and RTM | 0 |  |  |  |
| [`2024-wang-diffusion-data-augmentation`](2024-wang-diffusion-data-augmentation.yaml) | method | Wang et al. | 2024 | Diffusion-based data augmentation | 18 | 6 | 6 | 6 |
| [`2024-wu-bound-tightening-robust`](2024-wu-bound-tightening-robust.yaml) | method | Wu | 2024 | BTN | 6 | 4 | 2 |  |
| [`2024-yan-pml`](2024-yan-pml.yaml) | method | Yan et al. | 2024 | PML | 24 | 8 | 8 | 8 |
| [`2024-zhao-dilated-neural-cross`](2024-zhao-dilated-neural-cross.yaml) | method | Zhao et al. | 2024 | CL-DCNN | 6 | 2 | 2 | 2 |
| [`2025-achmadiah-repsfnet`](2025-achmadiah-repsfnet.yaml) | method | Achmadiah et al. | 2025 | RepSFNet | 6 | 2 | 2 | 2 |
| [`2025-gao-effectiveness-simplified-model`](2025-gao-effectiveness-simplified-model.yaml) | method | Gao et al. | 2025 | FFNet | 6 | 4 | 2 |  |
| [`2025-guo-virtual-classification`](2025-guo-virtual-classification.yaml) | method | Guo et al. | 2025 | MDKNet | 6 | 2 | 2 | 2 |
| [`2025-li-multi-attention-feature-fusion`](2025-li-multi-attention-feature-fusion.yaml) | method | Li et al. | 2025 | DACNet | 6 | 2 | 2 | 2 |
| [`2025-liu-rccformer`](2025-liu-rccformer.yaml) | method | Liu et al. | 2025 | RCCFormer | 6 | 2 | 2 | 2 |
| [`2025-ma-clip-ebc`](2025-ma-clip-ebc.yaml) | method | Ma et al. | 2025 | CLIP-EBC | 0 |  |  |  |
| [`2025-pan-limm`](2025-pan-limm.yaml) | method | Pan and Jia | 2025 | LIMM | 18 | 6 | 6 | 6 |
| [`2025-wang-foggy-crowd-counting`](2025-wang-foggy-crowd-counting.yaml) | method | Wang et al. | 2025 | FCCN | 4 | 2 |  | 2 |
| [`2025-wang-global-vision-local-focus`](2025-wang-global-vision-local-focus.yaml) | method | Wang et al. | 2025 | SET | 4 | 2 | 2 |  |
| [`2025-wu-dsgc-net`](2025-wu-dsgc-net.yaml) | method | Wu et al. | 2025 | DSGC-Net | 0 |  |  |  |
| [`2025-xiong-csfnet`](2025-xiong-csfnet.yaml) | method | Xiong et al. | 2025 | CSFNet | 4 | 2 | 2 |  |
| [`2025-yan-ehnet`](2025-yan-ehnet.yaml) | method | Yan and Wu | 2025 | EHNet | 0 |  |  |  |
| [`2025-zhao-embedded-systems-lightweight`](2025-zhao-embedded-systems-lightweight.yaml) | method | Zhao et al. | 2025 | super real-time stem-encoder-decoder network | 4 | 2 | 2 |  |
| [`2026-chen-dense-point-mask`](2026-chen-dense-point-mask.yaml) | method | Chen et al. | 2026 | DPMO-RPS mask supervision loss | 0 |  |  |  |
| [`2026-chen-fsca-net`](2026-chen-fsca-net.yaml) | method | Chen | 2026 | FSCA-Net | 16 | 8 |  | 8 |
| [`2026-fangjun-scale-attention`](2026-fangjun-scale-attention.yaml) | method | Fangjun et al. | 2026 | MSDA-Net | 6 | 2 | 2 | 2 |
| [`2026-hersi-nrcc-lc`](2026-hersi-nrcc-lc.yaml) | method | Hersi et al. | 2026 | NRCC-LC | 0 |  |  |  |
| [`2026-ma-zip`](2026-ma-zip.yaml) | method | Ma et al. | 2026 | ZIP | 0 |  |  |  |
| [`2026-malipatil-deep-neural-analysis`](2026-malipatil-deep-neural-analysis.yaml) | comparative | Malipatil et al. | 2026 |  | 0 |  |  |  |
| [`2026-pham-xay-dung-mot`](2026-pham-xay-dung-mot.yaml) | method | Phạm | 2026 | VGG-16 encoder with contrast-weighted multi-scale feature fusion and a channel reduction decoder | 2 |  | 2 |  |
| [`2026-raza-lskd`](2026-raza-lskd.yaml) | method | Raza et al. | 2026 | LSKD | 6 | 2 | 2 | 2 |
| [`2026-raza-study-loss-weight`](2026-raza-study-loss-weight.yaml) | method | Raza et al. | 2026 | LSKD | 2 |  | 2 |  |
| [`2026-rostamza-optimising-csrnet-parameter`](2026-rostamza-optimising-csrnet-parameter.yaml) | method | Rostamza et al. | 2026 | PFCASA | 4 | 2 | 2 |  |
| [`2026-shang-2d-gaussians-spatial`](2026-shang-2d-gaussians-spatial.yaml) | method | Shang and Hong | 2026 | GST | 0 |  |  |  |
| [`2026-shang-gaussian-splatting`](2026-shang-gaussian-splatting.yaml) | method | Shang et al. | 2026 | GDSNet | 2 |  |  | 2 |
| [`2026-sharma-hybrid-scale-driven`](2026-sharma-hybrid-scale-driven.yaml) | method | Sharma et al. | 2026 | HSD-CPM | 0 |  |  |  |
| [`2026-singh-scale-residual`](2026-singh-scale-residual.yaml) | method | Singh et al. | 2026 | MSRR | 0 |  |  |  |
| [`2026-wang-dca-moe`](2026-wang-dca-moe.yaml) | method | Wang | 2026 | DCA-MoE | 6 | 2 | 2 | 2 |
| [`2026-wang-huannet`](2026-wang-huannet.yaml) | method | Wang et al. | 2026 | HUANNet | 4 | 2 | 2 |  |

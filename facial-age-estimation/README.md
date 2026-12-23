# Age estimation

Papers on age estimation from face images and the results they report: 122 works (98 method papers, 13 comparative studies, 3 dataset papers, 6 reviews, 2 theses) and 1081 values. The metrics are the mean absolute error (`mae`, in years), the cumulative score (`cs@N` for an error of at most N years, mostly `cs@5`, in percent) the accuracy of age groups (`accuracy`, `accuracy_one_off`, in percent) and the error of the ChaLearn challenges (`epsilon_error`). The built table is at [tysirai.com/literature](https://tysirai.com/literature/). The work is tracked in [tysirai/tysirai#462](https://github.com/tysirai/tysirai/issues/462).

| File | Type | Authors | Year | Method | Values | Datasets |
|---|---|---|---|---|---|---|
| [`2004-lanitis-comparing-classifiers`](2004-lanitis-comparing-classifiers.yaml) | comparative | Lanitis et al. | 2004 |  | 0 | none |
| [`2010-geng-iis-ldl`](2010-geng-iis-ldl.yaml) | method | Geng et al. | 2010 | IIS-LLD | 3 | FG-NET |
| [`2013-chen-ca-svr`](2013-chen-ca-svr.yaml) | method | Chen et al. | 2013 | CA-SVR | 4 | FG-NET, MORPH-II |
| [`2014-bekhouche-bsif-lbp`](2014-bekhouche-bsif-lbp.yaml) | method | Bekhouche et al. | 2014 | BSIF+LBP | 12 | FG-NET, PAL |
| [`2015-bekhouche-ml-lbp`](2015-bekhouche-ml-lbp.yaml) | method | Bekhouche et al. | 2015 | ML-LBP | 2 | Images-of-Groups |
| [`2015-bekhouche-ml-lpq`](2015-bekhouche-ml-lpq.yaml) | method | Bekhouche et al. | 2015 | ML-LPQ | 2 | Images-of-Groups |
| [`2015-escalera-chalearn-looking`](2015-escalera-chalearn-looking.yaml) | dataset | Escalera et al. | 2015 |  | 19 | ChaLearn-LAP-2015 |
| [`2015-levi-cnn-age-gender`](2015-levi-cnn-age-gender.yaml) | method | Levi and Hassner | 2015 | Levi and Hassner | 4 | Adience |
| [`2015-liu-agenet`](2015-liu-agenet.yaml) | method | Liu et al. | 2015 | AgeNet | 6 | ChaLearn-LAP-2015 |
| [`2015-ranjan-unconstrained-cnn`](2015-ranjan-unconstrained-cnn.yaml) | method | Ranjan et al. | 2015 | DCNN-H-3NNR | 3 | ChaLearn-LAP-2015 |
| [`2015-rothe-dex`](2015-rothe-dex.yaml) | method | Rothe et al. | 2015 | DEX (ICCVW 2015) | 3 | ChaLearn-LAP-2015 |
| [`2015-yang-dldl`](2015-yang-dldl.yaml) | method | Yang et al. | 2015 | DLDL (ICCVW 2015) | 4 | ChaLearn-LAP-2015 |
| [`2015-zhu-apparent-study`](2015-zhu-apparent-study.yaml) | method | Zhu et al. | 2015 | Zhu et al. | 2 | ChaLearn-LAP-2015 |
| [`2016-antipov-orangelabs`](2016-antipov-orangelabs.yaml) | method | Antipov et al. | 2016 | OrangeLabs | 2 | ChaLearn-LAP-2016 |
| [`2016-escalera-chalearn-looking`](2016-escalera-chalearn-looking.yaml) | dataset | Escalera et al. | 2016 |  | 8 | ChaLearn-LAP-2016 |
| [`2016-huo-dadl`](2016-huo-dadl.yaml) | method | Huo et al. | 2016 | DADL | 10 | ChaLearn-LAP-2016 |
| [`2016-malli-apparent-ensemble`](2016-malli-apparent-ensemble.yaml) | method | Malli et al. | 2016 | Malli et al. | 2 | ChaLearn-LAP-2016 |
| [`2016-niu-or-cnn`](2016-niu-or-cnn.yaml) | method | Niu et al. | 2016 | OR-CNN | 2 | AFAD, MORPH-II |
| [`2016-uricar-ssvm`](2016-uricar-ssvm.yaml) | method | Uricar et al. | 2016 | Uricar et al. | 4 | ChaLearn-LAP-2016 |
| [`2017-agustsson-arn`](2017-agustsson-arn.yaml) | method | Agustsson et al. | 2017 | ARN | 6 | ChaLearn-LAP-2015, MORPH-II |
| [`2017-bekhouche-pml`](2017-bekhouche-pml.yaml) | method | Bekhouche et al. | 2017 | PML (BSIF+LPQ) | 5 | ChaLearn-LAP-2016, Images-of-Groups, MORPH-II, PAL |
| [`2017-bekhouche-thesis`](2017-bekhouche-thesis.yaml) | thesis | Bekhouche | 2017 |  | 0 | none |
| [`2017-chen-ranking-cnn`](2017-chen-ranking-cnn.yaml) | method | Chen et al. | 2017 | Ranking-CNN | 3 | MORPH-II |
| [`2017-gao-dldl`](2017-gao-dldl.yaml) | method | Gao et al. | 2017 | DLDL | 12 | ChaLearn-LAP-2015, MORPH-II |
| [`2017-hou-ssaldl`](2017-hou-ssaldl.yaml) | method | Hou et al. | 2017 | SALDL | 1 | MORPH-II |
| [`2017-huang-smmr`](2017-huang-smmr.yaml) | method | Huang et al. | 2017 | SMMR | 1 | MORPH-II |
| [`2017-moschoglou-agedb`](2017-moschoglou-agedb.yaml) | dataset | Moschoglou et al. | 2017 |  | 1 | AgeDB |
| [`2017-shen-dldlf`](2017-shen-dldlf.yaml) | method | Shen et al. | 2017 | dLDLF | 7 | MORPH-II |
| [`2017-zhang-ap`](2017-zhang-ap.yaml) | method | Zhang et al. | 2017 | AP | 4 | Adience, MORPH-II |
| [`2017-zhang-group-gender`](2017-zhang-group-gender.yaml) | method | Zhang et al. | 2017 | RoR | 14 | Adience |
| [`2017-zighem-color-ml-lbp`](2017-zighem-color-ml-lbp.yaml) | method | Zighem et al. | 2017 | ML-LBP on the RGB bands | 1 | PAL |
| [`2018-angulu-survey`](2018-angulu-survey.yaml) | review | Angulu et al. | 2018 |  | 0 | none |
| [`2018-gao-dldl-v2`](2018-gao-dldl-v2.yaml) | method | Gao et al. | 2018 | DLDL-v2 | 10 | ChaLearn-LAP-2015, ChaLearn-LAP-2016, MORPH-II |
| [`2018-georgopoulos-aging-kinship-survey`](2018-georgopoulos-aging-kinship-survey.yaml) | review | Georgopoulos et al. | 2018 |  | 0 | none |
| [`2018-han-dmtl`](2018-han-dmtl.yaml) | method | Han et al. | 2018 | DMTL | 5 | ChaLearn-LAP-2015, MORPH-II |
| [`2018-li-costsensitive-orderpreserving`](2018-li-costsensitive-orderpreserving.yaml) | method | Li et al. | 2018 | DCP | 4 | MORPH-II |
| [`2018-li-coupled-evolutionary`](2018-li-coupled-evolutionary.yaml) | method | Li et al. | 2018 | CEN | 6 | ChaLearn-LAP-2015, MORPH-II |
| [`2018-liu-cnnpor`](2018-liu-cnnpor.yaml) | method | Liu et al. | 2018 | CNNPOR | 1 | Adience |
| [`2018-pan-mean-variance-loss`](2018-pan-mean-variance-loss.yaml) | method | Pan et al. | 2018 | Mean-Variance Loss | 9 | ChaLearn-LAP-2016, FG-NET, MORPH-II |
| [`2018-rothe-dex`](2018-rothe-dex.yaml) | method | Rothe et al. | 2018 | DEX | 23 | Adience, ChaLearn-LAP-2015, FG-NET, MORPH-II |
| [`2018-shen-drf`](2018-shen-drf.yaml) | method | Shen et al. | 2018 | DRFs | 9 | CACD, FG-NET, MORPH-II |
| [`2018-smith-transfer-cnns`](2018-smith-transfer-cnns.yaml) | method | Smith and Chen | 2018 | Transfer learning with VGG19 and VGGFace | 3 | MORPH-II |
| [`2018-tian-joint-gender`](2018-tian-joint-gender.yaml) | method | Tian and Chen | 2018 | NOSSpaces | 0 | none |
| [`2018-wang-fusion-network`](2018-wang-fusion-network.yaml) | method | Wang et al. | 2018 | FusionNet | 9 | MORPH-II |
| [`2018-yang-ssr-net`](2018-yang-ssr-net.yaml) | method | Yang et al. | 2018 | SSR-Net | 1 | MORPH-II |
| [`2019-ai-selfpaced-regression`](2019-ai-selfpaced-regression.yaml) | method | Ai et al. | 2019 | SP-DRFs | 8 | FG-NET, MORPH-II |
| [`2019-diaz-sord`](2019-diaz-sord.yaml) | method | Díaz and Marathe | 2019 | SORD | 1 | Adience |
| [`2019-junior-effect-perception`](2019-junior-effect-perception.yaml) | method | Junior et al. | 2019 | Proposed model | 1 | APPA-REAL |
| [`2019-li-bridgenet`](2019-li-bridgenet.yaml) | method | Li et al. | 2019 | BridgeNet | 7 | ChaLearn-LAP-2015, FG-NET, MORPH-II |
| [`2019-li-rndf`](2019-li-rndf.yaml) | method | Li and Cheng | 2019 | RNDF | 5 | CACD, FG-NET, MORPH-II |
| [`2019-liu-gp-dnnor`](2019-liu-gp-dnnor.yaml) | method | Liu et al. | 2019 | GP-DNNOR | 1 | Adience |
| [`2019-savchenko-efficient-representations`](2019-savchenko-efficient-representations.yaml) | method | Savchenko | 2019 | Multi-output MobileNet | 5 | UTKFace |
| [`2019-tan-dhr`](2019-tan-dhr.yaml) | method | Tan et al. | 2019 | DHAA | 9 | CACD, ChaLearn-LAP-2015, FG-NET, MORPH-II |
| [`2019-zhang-c3ae`](2019-zhang-c3ae.yaml) | method | Zhang et al. | 2019 | C3AE | 4 | FG-NET, MORPH-II |
| [`2020-bekhouche-handcrafted-vs-deep`](2020-bekhouche-handcrafted-vs-deep.yaml) | comparative | Bekhouche et al. | 2020 |  | 24 | FACES, FG-NET, PAL |
| [`2020-cao-coral`](2020-cao-coral.yaml) | method | Cao et al. | 2020 | CORAL | 3 | AFAD, CACD, MORPH-II |
| [`2020-carletti-survey`](2020-carletti-survey.yaml) | review | Carletti et al. | 2020 |  | 0 | none |
| [`2020-dornaika-robust-regression`](2020-dornaika-robust-regression.yaml) | comparative | Dornaika et al. | 2020 |  | 36 | FACES, FG-NET, MORPH-II, PAL |
| [`2020-kobs-simloss`](2020-kobs-simloss.yaml) | method | Kobs et al. | 2020 | SimLoss | 2 | AFAD, UTKFace |
| [`2020-othmani-comparative-analysis`](2020-othmani-comparative-analysis.yaml) | comparative | Othmani et al. | 2020 |  | 18 | FACES, FG-NET, MORPH-II |
| [`2020-pan-selfpaced-regression`](2020-pan-selfpaced-regression.yaml) | method | Pan et al. | 2020 | SPUDRFs | 3 | FG-NET, MORPH-II |
| [`2020-wen-avdl`](2020-wen-avdl.yaml) | method | Wen et al. | 2020 | AVDL | 4 | FG-NET, MORPH-II |
| [`2020-zeng-srl`](2020-zeng-srl.yaml) | method | Zeng et al. | 2020 | SRL | 10 | AgeDB, ChaLearn-LAP-2015, ChaLearn-LAP-2016, MORPH-II |
| [`2020-zhang-finegrained-wild`](2020-zhang-finegrained-wild.yaml) | method | Zhang et al. | 2020 | AL-ResNets and AL-RoR | 18 | Adience, ChaLearn-LAP-2015, ChaLearn-LAP-2016, FG-NET, MORPH-II |
| [`2021-agbo-ajala-survey`](2021-agbo-ajala-survey.yaml) | review | Agbo-Ajala and Viriri | 2021 |  | 0 | none |
| [`2021-akbari-sgd`](2021-akbari-sgd.yaml) | method | Akbari et al. | 2021 | SGD | 6 | FACES, FG-NET, MORPH-II |
| [`2021-bekhouche-handcrafted-vs-deep-chapter`](2021-bekhouche-handcrafted-vs-deep-chapter.yaml) | comparative | Bekhouche et al. | 2021 |  | 18 | FACES, FG-NET, PAL |
| [`2021-berg-label-diversity`](2021-berg-label-diversity.yaml) | method | Berg et al. | 2021 | Berg et al. | 2 | UTKFace |
| [`2021-chidlovskii-oruda`](2021-chidlovskii-oruda.yaml) | method | Chidlovskii et al. | 2021 | ORUDA | 6 | AFAD, CACD, UTKFace |
| [`2021-dahlan-survey`](2021-dahlan-survey.yaml) | review | Dahlan | 2021 |  | 0 | none |
| [`2021-deng-pml`](2021-deng-pml.yaml) | method | Deng et al. | 2021 | PML | 7 | ChaLearn-LAP-2015, FG-NET, MORPH-II |
| [`2021-hiba-hierarchical-attentionbased`](2021-hiba-hierarchical-attentionbased.yaml) | method | Hiba and Keller | 2021 | Hierarchical probabilistic age regression with attention-based augmentation aggregation | 4 | CACD, MORPH-II |
| [`2021-li-poe`](2021-li-poe.yaml) | method | Li et al. | 2021 | POE | 6 | Adience, MORPH-II |
| [`2021-shen-differentiable-random`](2021-shen-differentiable-random.yaml) | method | Shen et al. | 2021 | DLDLF and DRF | 20 | CACD, FG-NET, MORPH-II |
| [`2022-akbari-dcl`](2022-akbari-dcl.yaml) | method | Akbari et al. | 2022 | DC loss | 32 | FACES, FG-NET, MORPH-II |
| [`2022-cao-demographic-attribute`](2022-cao-demographic-attribute.yaml) | method | Cao et al. | 2022 | AG-AgeNet | 6 | ChaLearn-LAP-2016, MORPH-II, UTKFace |
| [`2022-lee-gol`](2022-lee-gol.yaml) | method | Lee et al. | 2022 | GOL | 12 | Adience, CACD, MORPH-II, UTKFace |
| [`2022-li-metaage`](2022-li-metaage.yaml) | method | Li et al. | 2022 | MetaAge | 8 | ChaLearn-LAP-2015, ChaLearn-LAP-2016, FG-NET, MORPH-II |
| [`2022-li-ordinalclip`](2022-li-ordinalclip.yaml) | method | Li et al. | 2022 | OrdinalCLIP | 2 | Adience, MORPH-II |
| [`2022-li-unimodal-concentrated-loss`](2022-li-unimodal-concentrated-loss.yaml) | method | Li et al. | 2022 | Unimodal-concentrated loss | 1 | MORPH-II |
| [`2022-shin-mwr`](2022-shin-mwr.yaml) | method | Shin et al. | 2022 | MWR | 18 | Adience, CACD, ChaLearn-LAP-2015, FG-NET, MORPH-II, UTKFace |
| [`2022-wang-adpf`](2022-wang-adpf.yaml) | method | Wang et al. | 2022 | ADPF | 6 | CACD, FG-NET, MORPH-II |
| [`2022-zhang-cdcnn`](2022-zhang-cdcnn.yaml) | method | Zhang and Bao | 2022 | CDCNN | 6 | AFAD, CACD, MORPH-II |
| [`2022-zhao-adaptive-meanresidue`](2022-zhao-adaptive-meanresidue.yaml) | method | Zhao et al. | 2022 | Adaptive mean-residue loss | 4 | ChaLearn-LAP-2016, FG-NET |
| [`2022-zhu-convolutional-ordinal`](2022-zhu-convolutional-ordinal.yaml) | method | Zhu et al. | 2022 | CORF | 8 | CACD, FG-NET, MORPH-II |
| [`2023-bao-general-vs`](2023-bao-general-vs.yaml) | method | Bao et al. | 2023 | GLAE | 11 | CACD, ChaLearn-LAP-2015, MORPH-II |
| [`2023-chen-daa`](2023-chen-daa.yaml) | method | Chen et al. | 2023 | DAA | 5 | FG-NET, IMDB-Clean, MORPH-II |
| [`2023-korban-taa-gcn`](2023-korban-taa-gcn.yaml) | method | Korban et al. | 2023 | TAA-GCN | 6 | CACD, FG-NET, MORPH-II, PAL, UTKFace |
| [`2023-kuprashevich-mivolo`](2023-kuprashevich-mivolo.yaml) | method | Kuprashevich and Tolstykh | 2023 | MiVOLO | 10 | Adience, AgeDB, IMDB-Clean, UTKFace |
| [`2023-shi-corn`](2023-shi-corn.yaml) | method | Shi et al. | 2023 | CORN | 2 | AFAD, MORPH-II |
| [`2023-wang-learning-to-rank-meets-language`](2023-wang-learning-to-rank-meets-language.yaml) | method | Wang et al. | 2023 | L2RCLIP | 5 | Adience, ChaLearn-LAP-2015, MORPH-II |
| [`2023-yang-based-graph`](2023-yang-based-graph.yaml) | method | Yang et al. | 2023 | GCN with Multi-head Attention | 1 | MORPH-II |
| [`2023-zhang-multiview-mask`](2023-zhang-multiview-mask.yaml) | method | Zhang et al. | 2023 | MMCL-GCN | 2 | Adience, MORPH-II |
| [`2024-aldahoul-vlm-facial-attributes`](2024-aldahoul-vlm-facial-attributes.yaml) | comparative | AlDahoul et al. | 2024 |  | 0 | none |
| [`2024-bekhouche-msdnn`](2024-bekhouche-msdnn.yaml) | method | Bekhouche et al. | 2024 | MSDNN | 8 | AFAD, CACD, MORPH-II |
| [`2024-du-teach-clip`](2024-du-teach-clip.yaml) | method | Du et al. | 2024 | NumCLIP | 1 | MORPH-II |
| [`2024-hassanpour-chatgpt-biometrics`](2024-hassanpour-chatgpt-biometrics.yaml) | comparative | Hassanpour et al. | 2024 |  | 0 | none |
| [`2024-kuprashevich-mivolo-v2`](2024-kuprashevich-mivolo-v2.yaml) | method | Kuprashevich et al. | 2024 | MiVOLO384 | 5 | Adience, CACD, IMDB-Clean |
| [`2024-panic-demographic-bias`](2024-panic-demographic-bias.yaml) | comparative | Panić et al. | 2024 |  | 2 | APPA-REAL, UTKFace |
| [`2024-paplham-benchmark`](2024-paplham-benchmark.yaml) | comparative | Paplham and Franc | 2024 |  | 150 | AFAD, AgeDB, CACD, ChaLearn-LAP-2016, MORPH-II, UTKFace |
| [`2024-qin-swinface`](2024-qin-swinface.yaml) | method | Qin et al. | 2024 | SwinFace | 4 | ChaLearn-LAP-2015 |
| [`2024-yu-rankingaware-adapter`](2024-yu-rankingaware-adapter.yaml) | method | Yu et al. | 2024 | Ranking-aware adapter | 2 | Adience, UTKFace |
| [`2025-bekhouche-thesis`](2025-bekhouche-thesis.yaml) | thesis | Bekhouche | 2025 |  | 0 | none |
| [`2025-guest-research-roadmap`](2025-guest-research-roadmap.yaml) | review | Guest et al. | 2025 |  | 0 | none |
| [`2025-jamo-resolution`](2025-jamo-resolution.yaml) | comparative | Jamo | 2025 |  | 14 | IMDB-Clean |
| [`2025-lin-fp-age`](2025-lin-fp-age.yaml) | method | Lin et al. | 2025 | FP-Age | 16 | CACD, FG-NET, IMDB-Clean, MORPH-II |
| [`2025-maroun-convnext-transformer`](2025-maroun-convnext-transformer.yaml) | method | Maroun et al. | 2025 | ConvNeXt-Transformer | 7 | AFAD, CACD, IMDB-Clean, MORPH-II |
| [`2025-qiao-saghdn`](2025-qiao-saghdn.yaml) | method | Qiao et al. | 2025 | SAGHDN | 9 | CACD, MORPH-II |
| [`2025-sajib-vlagebench-benchmarking`](2025-sajib-vlagebench-benchmarking.yaml) | comparative | Sajib et al. | 2025 |  | 12 | FG-NET, UTKFace |
| [`2025-sandhaus-relativeage`](2025-sandhaus-relativeage.yaml) | method | Sandhaus and Keller | 2025 | RelativeAge | 2 | CACD, MORPH-II |
| [`2025-shou-masked-contrastive`](2025-shou-masked-contrastive.yaml) | method | Shou et al. | 2025 | MCGRL | 20 | CACD, FACES, FG-NET, MORPH-II |
| [`2025-wang-ordcon`](2025-wang-ordcon.yaml) | method | Wang et al. | 2025 | OrdCon | 10 | AgeDB, FG-NET, MORPH-II |
| [`2025-wu-stagewise-adaptive`](2025-wu-stagewise-adaptive.yaml) | method | Wu et al. | 2025 | SA-LDL | 4 | CACD, FG-NET, MORPH-II, UTKFace |
| [`2025-zhang-groupface`](2025-zhang-groupface.yaml) | method | Zhang et al. | 2025 | GroupFace | 8 | CACD, ChaLearn-LAP-2015, MORPH-II, UTKFace |
| [`2025-zhang-lra-gnn`](2025-zhang-lra-gnn.yaml) | method | Zhang et al. | 2025 | LRA-GNN | 7 | FG-NET, MORPH-II, UTKFace |
| [`2026-alonso-fernandez-identity-transfer`](2026-alonso-fernandez-identity-transfer.yaml) | method | Alonso-Fernandez et al. | 2026 | Identity-recognition transfer with an ordinal loss | 18 | Adience |
| [`2026-choudhary-sage-net`](2026-choudhary-sage-net.yaml) | method | Choudhary et al. | 2026 | SAGE-Net | 2 | Adience |
| [`2026-go-apparent-challenges`](2026-go-apparent-challenges.yaml) | comparative | Go et al. | 2026 |  | 4 | APPA-REAL |
| [`2026-maroun-convnext-transformer-hybrid`](2026-maroun-convnext-transformer-hybrid.yaml) | method | Maroun et al. | 2026 | ConvNeXt-Transformer | 7 | AFAD, CACD, MORPH-II, UTKFace |
| [`2026-maroun-gc-vit`](2026-maroun-gc-vit.yaml) | method | Maroun et al. | 2026 | GC-ViT | 11 | AFAD, IMDB-Clean, MORPH-II, UTKFace |
| [`2026-ren-out-box`](2026-ren-out-box.yaml) | comparative | Ren et al. | 2026 |  | 152 | AFAD, APPA-REAL, AgeDB, CACD, FG-NET, MORPH-II, UTKFace |
| [`2026-shou-cilf-ciae`](2026-shou-cilf-ciae.yaml) | method | Shou et al. | 2026 | CILF-CIAE | 6 | CACD, FACES, FG-NET, MORPH-II |

## State of the values

1. Every value has `checked: false`: the values were extracted by an AI agent from the full text of each paper, and no person has compared them with the papers yet.
2. For the first papers with a LaTeX source on arXiv, a script found every value in the table row of the source; for the papers added later, a script found every value in the text of the PDF that was read, which does not check its row or column. This is a check of the extraction, not the check by a person that `checked: true` means.
3. The protocols differ between papers (random or subject-exclusive splits, subsets of MORPH II, pretraining data), so the values of different papers are not comparable as they are. `protocol_stated` gives the protocol of each value.
4. A cumulative score is recorded only when the paper gives it as a number with its threshold, not when it is only a curve. Not recorded yet: the MAE over age groups of Adience, and datasets other than MORPH II, PAL, AFAD, Adience, Images of Groups, ChaLearn LAP 2015 and 2016 and the datasets that have a card in the catalog (MegaAge, IMDB-WIKI, AgeDB-DIR and private data, for example). A paper that reports none of these is listed without values.
5. Two reviews (Carletti et al.; Agbo-Ajala and Viriri) are described from their abstracts only, and two (Georgopoulos et al.; Dahlan) from their abstracts and introductions.
6. The two theses are listed with their scope; their values are not recorded yet.

# Sign language translation (SLT)

ROUGE-L and BLEU-4 (%, higher is better). *Gloss* says whether gloss annotations are used.

## PHOENIX-2014T

| Method | Venue | Input | Gloss | Paper | Dev R | Dev B4 | Test R | Test B4 |
|---|---|---|---|---|---|---|---|---|
| Sign2Gloss2Text (NSLT) | CVPR 2018 | RGB | yes |  | 44.1 | 18.4 | 43.8 | 18.1 |
| Sign2Text (NSLT) | CVPR 2018 | RGB | no |  | 31.8 | 9.9 | 31.8 | 9.6 |
| Joint-SLRT (Sign Language Transformers) | CVPR 2020 | RGB | yes | [arXiv](https://arxiv.org/abs/2003.13830) | – | 22.4 | – | 21.3 |
| Joint-SLRT (Sign Language Transformers) | CVPR 2020 | RGB | only to pretrain the visual encoder | [arXiv](https://arxiv.org/abs/2003.13830) | – | 20.7 | – | 20.2 |
| Joint-SLRT (Sign Language Transformers) | CVPR 2020 | RGB | yes | [arXiv](https://arxiv.org/abs/2003.13830) | – | 22.1 | – | 22.4 |
| MCT (Multi-channel Transformer) | ECCV Workshops (ACVR) 2020 | RGB+pose | no | [arXiv](https://arxiv.org/abs/2009.00299) | 45.9 | 19.5 | 43.6 | 18.5 |
| STMC-Transformer | COLING 2020 | RGB | yes | [arXiv](https://arxiv.org/abs/2004.00588) | 46.3 | 22.5 | 46.8 | 24.0 |
| STMC-Transformer | COLING 2020 | RGB | yes | [arXiv](https://arxiv.org/abs/2004.00588) | 48.7 | 24.7 | 48.8 | 25.4 |
| TSPNet | NeurIPS 2020 | RGB | no | [arXiv](https://arxiv.org/abs/2010.05468) | – | – | 35.0 | 13.4 |
| BN-TIN-Transf. (SignBT baseline) | CVPR 2021 | RGB | only to pretrain the visual encoder | [arXiv](https://arxiv.org/abs/2105.12397) | 46.9 | 21.8 | 47.0 | 21.7 |
| SignBT (BN-TIN-Transf.+SignBT) | CVPR 2021 | RGB | yes | [arXiv](https://arxiv.org/abs/2105.12397) | 50.3 | 24.4 | 49.5 | 24.3 |
| SimulSLT | ACM MM 2021 | RGB | yes | [arXiv](https://arxiv.org/abs/2112.04228) | 49.2 | 22.9 | 49.2 | 23.1 |
| SimulSLT | ACM MM 2021 | RGB | no | [arXiv](https://arxiv.org/abs/2112.04228) | 36.0 | 12.4 | 35.1 | 12.3 |
| SimulSLT | ACM MM 2021 | RGB | no | [arXiv](https://arxiv.org/abs/2112.04228) | 36.4 | 13.6 | 35.9 | 14.1 |
| Skeletor | CVPR Workshops (ChaLearn) 2021 | pose | no | [arXiv](https://arxiv.org/abs/2104.11712) | 32.7 | 10.9 | 31.8 | 10.3 |
| MMTLB | CVPR 2022 | RGB | yes | [arXiv](https://arxiv.org/abs/2203.04287) | 53.1 | 27.6 | 52.6 | 28.4 |
| PiSLTRc | IEEE TMM (vol. 24) 2022 | RGB | yes | [arXiv](https://arxiv.org/abs/2107.12600) | 49.9 | 23.2 | 49.7 | 23.4 |
| PiSLTRc | IEEE TMM (vol. 24) 2022 | RGB | only to pretrain the visual encoder | [arXiv](https://arxiv.org/abs/2107.12600) | 47.9 | 21.5 | 48.1 | 21.3 |
| TwoStream-SLT | NeurIPS 2022 | RGB+pose | yes | [arXiv](https://arxiv.org/abs/2211.01367) | 54.1 | 28.7 | 53.5 | 28.9 |
| TwoStream-SLT | NeurIPS 2022 | RGB+pose | yes | [arXiv](https://arxiv.org/abs/2211.01367) | 53.3 | 28.1 | 53.2 | 28.4 |
| ConSLT | ICASSP 2023 | RGB | yes | [arXiv](https://arxiv.org/abs/2204.04916) | 47.5 | 24.3 | 47.6 | 25.5 |
| ConSLT | ICASSP 2023 | RGB | only to pretrain the visual encoder | [arXiv](https://arxiv.org/abs/2204.04916) | 47.7 | 21.1 | 47.7 | 21.6 |
| GASLT | CVPR 2023 | RGB | no | [arXiv](https://arxiv.org/abs/2307.07361) | – | – | 39.9 | 15.7 |
| GFSLT-VLP | ICCV 2023 | RGB | no | [arXiv](https://arxiv.org/abs/2307.14768) | 43.7 | 22.1 | 42.5 | 21.4 |
| IP-SLT | ICCV 2023 | RGB | only to pretrain the visual encoder | [arXiv](https://arxiv.org/abs/2308.12191) | 54.4 | 28.2 | 53.7 | 28.0 |
| SLTUNET | ICLR 2023 | RGB | yes | [arXiv](https://arxiv.org/abs/2305.01778) | 52.2 | 27.9 | 52.1 | 28.5 |
| SignBERT+ | IEEE TPAMI 2023 | RGB+pose | only to pretrain the visual encoder | [arXiv](https://arxiv.org/abs/2305.04868) | 51.1 | 24.9 | 50.6 | 25.7 |
| SignBERT+ | IEEE TPAMI 2023 | pose | no | [arXiv](https://arxiv.org/abs/2305.04868) | 45.5 | 19.9 | 44.9 | 20.4 |
| XmDA | Findings of EMNLP 2023 | RGB | yes | [arXiv](https://arxiv.org/abs/2305.11096) | 52.4 | 25.9 | 49.9 | 25.4 |
| CV-SLT | AAAI 2024 | RGB | only to pretrain the visual encoder | [arXiv](https://arxiv.org/abs/2312.15645) | 54.4 | 29.1 | 54.3 | 29.3 |
| FLa-LLM | LREC-COLING 2024 | RGB | no | [arXiv](https://arxiv.org/abs/2403.12556) | – | – | 45.3 | 23.1 |
| LLaVA-SLT | arXiv preprint (no peer-reviewed venue found) 2024 | RGB | no | [arXiv](https://arxiv.org/abs/2412.16524) | – | – | 50.4 | 23.4 |
| Online SLT (Zuo, Wei & Mak) | EMNLP 2024 | RGB+pose | yes | [arXiv](https://arxiv.org/abs/2401.05336) | – | 23.8 | – | 23.7 |
| Sign2GPT | ICLR 2024 | RGB | no | [arXiv](https://arxiv.org/abs/2405.04164) | – | 23.2 | 48.9 | 22.5 |
| SignCL | NeurIPS 2024 | RGB | no | [arXiv](https://arxiv.org/abs/2405.14312) | – | – | 49.0 | 22.7 |
| SignLLM (Gong et al.) | CVPR 2024 | RGB | no | [arXiv](https://arxiv.org/abs/2404.00925) | 47.2 | 25.2 | 44.5 | 23.4 |
| VAP | ECCV 2024 | pose | no |  | 51.5 | 26.6 | 51.3 | 26.2 |
| BeyondGloss | BMVC 2025 | RGB | no | [arXiv](https://arxiv.org/abs/2507.23575) | – | – | 52.9 | 25.5 |
| C2RL | IEEE TCSVT (vol. 35) 2025 | RGB | no | [arXiv](https://arxiv.org/abs/2408.09949) | – | – | 51.0 | 26.8 |
| MMSLT | ICCV 2025 | RGB | no | [arXiv](https://arxiv.org/abs/2411.16789) | 48.6 | 25.5 | 48.0 | 25.7 |
| MSKA-SLT | Pattern Recognition (vol. 165, 111602) 2025 | pose | yes | [arXiv](https://arxiv.org/abs/2405.05672) | 52.7 | 27.6 | 53.5 | 29.0 |
| PGG-SLT | NeurIPS 2025 | RGB | no | [arXiv](https://arxiv.org/abs/2505.15438) | 52.9 | 27.5 | 52.6 | 27.3 |
| SpaMo | NAACL 2025 | RGB | no | [arXiv](https://arxiv.org/abs/2408.10593) | – | – | 46.6 | 24.3 |
| FEA-SLT | EMNLP 2026 | RGB | no | [arXiv](https://arxiv.org/abs/2601.03549) | – | – | 48.6 | 26.4 |
| SignDINO | CVPR 2026 | RGB | no |  | 53.6 | 27.2 | 53.8 | 27.2 |

## CSL-Daily

| Method | Venue | Input | Gloss | Paper | Dev R | Dev B4 | Test R | Test B4 |
|---|---|---|---|---|---|---|---|---|
| Sign Language Transformers (Camgoz et al.) | CVPR 2020 | RGB | yes | [arXiv](https://arxiv.org/abs/2003.13830) | 37.1 | 11.9 | 36.7 | 11.8 |
| Sign Language Transformers (Camgoz et al.) | CVPR 2020 | RGB | yes | [arXiv](https://arxiv.org/abs/2003.13830) | 44.2 | 15.9 | 44.8 | 16.2 |
| SignBT | CVPR 2021 | RGB | yes (BN-TIN sign embedding pretrained with gloss CTC; back-translation goes text->gloss->sign features) | [arXiv](https://arxiv.org/abs/2105.12397) | 49.5 | 20.8 | 49.3 | 21.3 |
| SignBT | CVPR 2021 | RGB | yes | [arXiv](https://arxiv.org/abs/2105.12397) | 48.4 | 19.5 | 48.2 | 19.7 |
| MMTLB | CVPR 2022 | RGB | yes (Sign2Gloss CTC pretraining + joint CTC; Gloss2Text pretraining of mBART) | [arXiv](https://arxiv.org/abs/2203.04287) | 53.4 | 24.4 | 53.2 | 23.9 |
| MMTLB | CVPR 2022 | RGB | yes | [arXiv](https://arxiv.org/abs/2203.04287) | 51.4 | 21.9 | 51.4 | 21.5 |
| MMTLB | CVPR 2022 | RGB | yes | [arXiv](https://arxiv.org/abs/2203.04287) | 56.1 | 27.5 | 55.8 | 27.5 |
| TwoStream-SLT | NeurIPS 2022 | RGB+pose (HRNet keypoint heatmaps) | yes (CTC; TwoStream-SLR pretraining) | [arXiv](https://arxiv.org/abs/2211.01367) | 55.1 | 25.8 | 55.7 | 25.8 |
| TwoStream-SLT | NeurIPS 2022 | RGB+pose (two-stream encoder; translation from keypoint-head features) | yes | [arXiv](https://arxiv.org/abs/2211.01367) | 54.0 | 25.0 | 55.1 | 25.4 |
| TwoStream-SLT | NeurIPS 2022 | RGB+pose | yes | [arXiv](https://arxiv.org/abs/2211.01367) | 57.8 | 29.2 | 58.6 | 29.6 |
| ConSLT | ICASSP 2023 | RGB (frozen pretrained video features, following SL-Transformers) | encoder pretraining only (frozen pre-trained feature extractor following [Camgoz 2020]; CSL-Daily feature source not stated) | [arXiv](https://arxiv.org/abs/2204.04916) | 41.5 | 14.8 | 41.0 | 14.5 |
| GFSLT-VLP | ICCV 2023 | RGB (ResNet-18) | no | [arXiv](https://arxiv.org/abs/2307.14768) | 36.7 | 11.1 | 36.4 | 11.0 |
| IP-SLT | ICCV 2023 | RGB (BN-TIN-Transf. CSLR features) | encoder pretraining only (features from gloss-supervised CSLR backbone) | [arXiv](https://arxiv.org/abs/2308.12191) | 44.3 | 16.7 | 44.1 | 16.7 |
| XmDA | Findings of EMNLP 2023 | RGB (SMKD visual features) | yes (gloss embeddings for mix-up, CTC gloss aligner, gloss-to-text teachers) | [arXiv](https://arxiv.org/abs/2305.11096) | 49.4 | 21.7 | 49.3 | 21.6 |
| C2RL | arXiv preprint (IEEE-journal template; publication not confirmed) 2024 | RGB (ResNet-18) | no | [arXiv](https://arxiv.org/abs/2408.09949) | – | – | 48.2 | 21.6 |
| CV-SLT | AAAI 2024 | RGB | encoder pretraining only (no gloss supervision during SLT training; visual embedding follows MMTLB, whose encoder is Sign2Gloss-pretrained) | [arXiv](https://arxiv.org/abs/2312.15645) | 56.4 | 28.2 | 57.1 | 28.9 |
| FLa-LLM | LREC-COLING 2024 | RGB (ResNet-18) | no | [arXiv](https://arxiv.org/abs/2403.12556) | – | – | 37.2 | 14.2 |
| LLaVA-SLT | arXiv preprint (no venue found) 2024 | RGB (DINOv2 ViT-B/14, 336 px) | no video gloss; LLM continued pretraining includes ~20k gloss-text pairs (CSL-Corpus) | [arXiv](https://arxiv.org/abs/2412.16524) | – | – | 51.3 | 20.4 |
| LLaVA-SLT | arXiv preprint (no venue found) 2024 | RGB (DINOv2 ViT-B/14, 336 px) | no video gloss; LLM continued pretraining includes gloss-text pairs | [arXiv](https://arxiv.org/abs/2412.16524) | – | – | 56.2 | 25.2 |
| MSKA-SLT | arXiv preprint (no venue found) 2024 | pose (HRNet COCO-WholeBody keypoints) | yes (CTC; MSKA-SLR) | [arXiv](https://arxiv.org/abs/2405.05672) | 53.5 | 25.2 | 54.0 | 25.5 |
| Sign2GPT | ICLR 2024 | RGB (DINOv2 ViT-S/14 with adapters) | no (pseudo-glosses extracted from text with spaCy) | [arXiv](https://arxiv.org/abs/2405.04164) | – | – | 42.4 | 15.4 |
| SignCL | NeurIPS 2024 | RGB | no | [arXiv](https://arxiv.org/abs/2405.14312) | – | – | 48.9 | 16.2 |
| SignLLM (Gong et al.) | CVPR 2024 | RGB (ResNet-18 + Conv3D) | no | [arXiv](https://arxiv.org/abs/2404.00925) | 39.2 | 12.2 | 39.9 | 15.8 |
| VAP | ECCV 2024 | pose (skeleton; CoSign-1s encoder) | no |  | 48.7 | 21.2 | 48.6 | 20.9 |
| VAP | ECCV 2024 | pose (skeleton; CoSign-1s encoder) | no |  | 51.2 | 23.8 | 51.1 | 23.6 |
| Geo-Sign | NeurIPS 2025 | pose (RTMPose-X keypoints from the Uni-Sign framework; four part-specific ST-GCNs) | no | [arXiv](https://arxiv.org/abs/2506.00129) | 57.3 | 27.1 | 58.0 | 27.4 |
| MMSLT | ICCV 2025 | RGB | no | [arXiv](https://arxiv.org/abs/2411.16789) | 48.5 | 20.5 | 48.9 | 21.1 |
| SpaMo | NAACL 2025 | RGB (frozen CLIP ViT-L/14 + VideoMAE-L/16) | no | [arXiv](https://arxiv.org/abs/2408.10593) | – | – | 47.5 | 20.6 |
| Uni-Sign | ICLR 2025 | pose (RTMPose-x, 69 of 133 keypoints) | no | [arXiv](https://arxiv.org/abs/2501.15187) | 54.3 | 25.3 | 54.9 | 25.6 |
| Uni-Sign | ICLR 2025 | RGB+pose (RTMPose-x keypoints + hand crops, EfficientNet-B0) | no | [arXiv](https://arxiv.org/abs/2501.15187) | 56.0 | 26.2 | 56.5 | 26.4 |
| SignDINO | CVPR 2026 | RGB (global frames only; DINOv3-Base ViT with LoRA) | no (backbone pretrained without gloss or text; text only in translation fine-tuning) |  | 52.4 | 25.6 | 52.8 | 25.5 |
| SignDPO | ACM MM (per survey brief; not stated in arXiv v1) 2026 | pose (skeleton; part-specific ST-GCN) | no | [arXiv](https://arxiv.org/abs/2604.18034) | 58.6 | 28.9 | 58.5 | 28.4 |

## Open-domain: How2Sign and OpenASL

| Method | Venue | Input | Gloss | Paper | How2Sign B4 | OpenASL B4 |
|---|---|---|---|---|---|---|
| OpenASL baseline (Shi et al.) | EMNLP 2022 | RGB (global video + hand and mouth ROI features) | no | [arXiv](https://arxiv.org/abs/2205.12870) | – | 6.7 |
| GloFE | ACL 2023 | pose (MMPose keypoints, CTR-GCN) | no | [arXiv](https://arxiv.org/abs/2305.12876) | 2.2 | 7.1 |
| YouTube-ASL baseline (Uthus et al.) | NeurIPS (Datasets & Benchmarks) 2023 | pose (MediaPipe Holistic landmarks) | no | [arXiv](https://arxiv.org/abs/2306.15162) | 12.4 | – |
| YouTube-ASL baseline (Uthus et al.) | NeurIPS (Datasets & Benchmarks) 2023 | pose (MediaPipe Holistic landmarks) | no | [arXiv](https://arxiv.org/abs/2306.15162) | 11.9 | – |
| YouTube-ASL baseline (Uthus et al.) | NeurIPS (Datasets & Benchmarks) 2023 | pose (MediaPipe Holistic landmarks) | no | [arXiv](https://arxiv.org/abs/2306.15162) | 4.0 | – |
| YouTube-ASL baseline (Uthus et al.) | NeurIPS (Datasets & Benchmarks) 2023 | pose (MediaPipe Holistic landmarks) | no | [arXiv](https://arxiv.org/abs/2306.15162) | 1.2 | – |
| YouTube-ASL baseline (Uthus et al.) | NeurIPS (Datasets & Benchmarks) 2023 | pose (MediaPipe Holistic landmarks) | no | [arXiv](https://arxiv.org/abs/2306.15162) | 0.9 | – |
| YouTube-ASL baseline (Uthus et al.) | NeurIPS (Datasets & Benchmarks) 2023 | pose (MediaPipe Holistic landmarks) | no | [arXiv](https://arxiv.org/abs/2306.15162) | 6.3 | – |
| FLa-LLM | LREC-COLING 2024 | RGB (ResNet-18) | no | [arXiv](https://arxiv.org/abs/2403.12556) | 9.7 | – |
| LLaVA-SLT | arXiv preprint (no venue found) 2024 | RGB | no | [arXiv](https://arxiv.org/abs/2412.16524) | – | – |
| SSVP-SLT | ACL 2024 | RGB (SignHiera; faces blurred) | no | [arXiv](https://arxiv.org/abs/2402.09611) | 15.5 | – |
| SSVP-SLT | ACL 2024 | RGB (SignHiera; faces blurred) | no | [arXiv](https://arxiv.org/abs/2402.09611) | 14.7 | – |
| SSVP-SLT | ACL 2024 | RGB (SignHiera; faces blurred) | no | [arXiv](https://arxiv.org/abs/2402.09611) | 7.0 | – |
| Scaling SLT (Zhang, Tanzer, Firat) | NeurIPS 2024 | pose (MediaPipe Holistic landmarks) | no | [arXiv](https://arxiv.org/abs/2407.11855) | 21.1 | – |
| VAP | ECCV 2024 | pose (skeleton; CoSign-1s encoder) | no |  | 12.9 | 21.2 |
| C2RL | IEEE TCSVT (vol. 35) 2025 | RGB (ResNet-18) | no | [arXiv](https://arxiv.org/abs/2408.09949) | 9.4 | 13.2 |
| Geo-Sign | NeurIPS 2025 | pose (RTMPose-X keypoints; four part-specific ST-GCNs) | no | [arXiv](https://arxiv.org/abs/2506.00129) | 15.1 | – |
| SignMusketeers | Findings of ACL 2025 | RGB+pose (face and hand crops via DINOv2, MediaPipe body pose) | no | [arXiv](https://arxiv.org/abs/2406.06907) | 14.3 | – |
| SignMusketeers | Findings of ACL 2025 | RGB+pose (face and hand crops via DINOv2, MediaPipe body pose) | no | [arXiv](https://arxiv.org/abs/2406.06907) | 2.4 | – |
| SpaMo | NAACL 2025 | RGB (frozen CLIP ViT-L/14 + VideoMAE-L/16) | no | [arXiv](https://arxiv.org/abs/2408.10593) | 10.1 | – |
| Uni-Sign | ICLR 2025 | pose (RTMPose-x keypoints) | no | [arXiv](https://arxiv.org/abs/2501.15187) | 14.5 | 22.7 |
| Uni-Sign | ICLR 2025 | RGB+pose | no | [arXiv](https://arxiv.org/abs/2501.15187) | 14.9 | 23.1 |
| YouTube-SL-25 baseline (Tanzer & Zhang) | ICLR 2025 | pose (MediaPipe Holistic landmarks) | no | [arXiv](https://arxiv.org/abs/2407.11144) | 15.4 | – |
| SignBind-LLM | ECCV (per survey brief; LNCS-format arXiv v4) 2026 | RGB (DINOv2-Base full frame + masked-ViT lip-reading on face crops) | no human gloss (GPT-4o pseudo-glosses + CTC experts) | [arXiv](https://arxiv.org/abs/2509.00030) | 23.1 | – |
| SignBind-LLM | ECCV (per survey brief) 2026 | RGB | no human gloss | [arXiv](https://arxiv.org/abs/2509.00030) | 18.6 | – |
| SignBind-LLM | ECCV (per survey brief) 2026 | RGB | no human gloss | [arXiv](https://arxiv.org/abs/2509.00030) | 16.5 | – |
| SignBind-LLM | ECCV (per survey brief) 2026 | RGB | no human gloss | [arXiv](https://arxiv.org/abs/2509.00030) | 13.7 | – |
| SignDINO | CVPR 2026 | RGB (global frames only; How2Sign frontal view) | no |  | 15.5 | 17.5 |
| SignDPO | ACM MM (per survey brief; not stated in arXiv v1) 2026 | pose (skeleton; ST-GCN) | no | [arXiv](https://arxiv.org/abs/2604.18034) | 15.6 | 24.4 |

Numbers are as reported by the cited papers (or by a later paper that re-implemented the method, where noted); protocols differ between rows, so read the *Input* and *Extra data* columns before comparing.

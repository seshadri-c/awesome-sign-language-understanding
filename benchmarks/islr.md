# Isolated sign language recognition (ISLR)

Top-1 per-instance (P-I) and per-class (P-C) accuracy in %. – = not reported.

## WLASL

| Method | Venue | Input | Paper | 100 P-I | 100 P-C | 300 P-I | 300 P-C | 1000 P-I | 1000 P-C | 2000 P-I | 2000 P-C |
|---|---|---|---|---|---|---|---|---|---|---|---|
| I3D (WLASL baseline, Li et al.) | WACV 2020 2020 | RGB | [arXiv](https://arxiv.org/abs/1910.11006) | 65.9 | – | 56.1 | – | 47.3 | – | 32.5 | – |
| I3D pretrained on BSL-1K (Albanie et al.) | ECCV 2020 2020 | RGB | [arXiv](https://arxiv.org/abs/2007.12131) | – | – | – | – | – | – | 46.8 | 44.7 |
| Pose-TGCN (WLASL baseline, Li et al.) | WACV 2020 2020 | pose | [arXiv](https://arxiv.org/abs/1910.11006) | 55.4 | – | 38.3 | – | 34.9 | – | 23.6 | – |
| TCK (Li et al.) | CVPR 2020 2020 | RGB | [arXiv](https://arxiv.org/abs/2003.03703) | 77.5 | 77.5 | 68.6 | 68.8 | – | – | – | – |
| Fusion-3 (Hosain et al.) | WACV 2021 2021 | RGB+pose (OpenPose hand keypoints guide pooling of I3D feature maps) |  | 75.7 | – | 68.3 | – | 56.7 | – | 38.8 | – |
| HMA (Hu et al.) | AAAI 2021 2021 | RGB (hand crops located with OpenPose; MANO hand prior) + full-frame RGB fusion |  | – | – | – | – | – | – | 51.4 | 48.8 |
| PSLR / GCN-BERT (Tunga et al.) | WACV 2021 Workshops (WACVW, HBU) 2021 | pose | [arXiv](https://arxiv.org/abs/2012.00781) | 60.1 | – | 42.2 | – | – | – | – | – |
| SAM-SLR (Jiang et al.) | CVPRW 2021 (ChaLearn LAP challenge) 2021 | RGB+pose (+ RGB optical flow) | [arXiv](https://arxiv.org/abs/2103.08833) | – | – | – | – | – | – | 58.7 | 55.9 |
| SAM-SLR-v2 (Jiang et al.) | arXiv preprint (no peer-reviewed version found) 2021 | RGB+pose (+ RGB optical flow) | [arXiv](https://arxiv.org/abs/2110.06161) | – | – | – | – | – | – | 59.4 | 56.6 |
| ST-GCN (pose baseline reported by HMA and SignBERT) | Numbers from SignBERT (ICCV 2021; WLASL100/300/2000) and HMA (AAAI 2021; WLASL2000 only). ST-GCN method: AAAI 2018 (arXiv 1801.07455) 2021 | pose | [arXiv](https://arxiv.org/abs/2110.05382) | 50.8 | 51.6 | 44.5 | 45.3 | – | – | 34.4 | 32.5 |
| SignBERT (Hu et al.) | ICCV 2021 2021 | pose+RGB | [arXiv](https://arxiv.org/abs/2110.05382) | 82.6 | 83.3 | 74.4 | 75.3 | – | – | 54.7 | 52.1 |
| SignBERT (Hu et al.) | ICCV 2021 2021 | pose | [arXiv](https://arxiv.org/abs/2110.05382) | 76.4 | 77.7 | 62.7 | 63.4 | – | – | 39.4 | 36.7 |
| OpenHands (SL-GCN) | ACL 2022 (long) 2022 | pose | [arXiv](https://arxiv.org/abs/2110.05877) | – | – | – | – | – | – | 30.6 | – |
| ST-GCN (OpenHands implementation) | ACL 2022 (long) 2022 | pose | [arXiv](https://arxiv.org/abs/2110.05877) | – | – | – | – | – | – | 21.4 | – |
| BEST (Zhao et al.) | AAAI 2023 2023 | pose+RGB | [arXiv](https://arxiv.org/abs/2302.05075) | 81.0 | 81.6 | 75.6 | 76.1 | – | – | 54.6 | 52.1 |
| BEST (Zhao et al.) | AAAI 2023 2023 | pose | [arXiv](https://arxiv.org/abs/2302.05075) | 77.9 | 77.8 | 67.7 | 68.3 | – | – | 46.2 | 43.5 |
| NLA-SLR (Zuo et al.) | CVPR 2023 2023 | RGB+pose | [arXiv](https://arxiv.org/abs/2303.12080) | 92.6 | 93.1 | 87.0 | 87.3 | 75.6 | 75.7 | 61.3 | 58.3 |
| SignBERT+ (Hu et al.) | IEEE TPAMI 2023 (vol. 45, no. 9) 2023 | pose+RGB | [arXiv](https://arxiv.org/abs/2305.04868) | 84.1 | 85.0 | 78.4 | 79.1 | – | – | 55.6 | 53.3 |
| SignBERT+ (Hu et al.) | IEEE TPAMI 2023 (vol. 45, no. 9) 2023 | pose | [arXiv](https://arxiv.org/abs/2305.04868) | 79.8 | 80.7 | 73.2 | 73.8 | – | – | 48.9 | 46.4 |
| StepNet (Shen et al.) - R+F | ACM TOMM 2024 (vol. 20, no. 7; DOI 10.1145/3656046) 2024 | RGB + optical flow | [arXiv](https://arxiv.org/abs/2212.12857) | – | – | – | – | – | – | 61.2 | 58.4 |
| StepNet (Shen et al.) - RGB | ACM TOMM 2024 (vol. 20, no. 7; DOI 10.1145/3656046) 2024 | RGB | [arXiv](https://arxiv.org/abs/2212.12857) | 78.3 | 78.8 | 74.7 | 75.3 | 67.9 | 67.8 | 56.9 | 54.5 |
| Geo-Sign (Fish & Bowden) | NeurIPS 2025 2025 | pose | [arXiv](https://arxiv.org/abs/2506.00129) | – | – | – | – | – | – | 63.6 | 61.9 |
| SHuBERT (Gueuwou et al.) | ACL 2025 (long) 2025 | RGB+pose (DINOv2 features of hand and face crops + MediaPipe upper-body pose) | [arXiv](https://arxiv.org/abs/2411.16765) | – | – | – | – | – | – | 60.9 | 58.0 |
| Scaling up Multimodal Pre-training for SLU (Zhou et al.; called 'MSLU' in Uni-Sign/SHuBERT tables) | IEEE TPAMI 2025 (vol. 47, no. 12; DOI 10.1109/TPAMI.2025.3599313) 2025 | pose | [arXiv](https://arxiv.org/abs/2408.08544) | 88.8 | 89.2 | 82.0 | 82.7 | – | – | 56.3 | 53.3 |
| SignRep (Wong et al.) | ICCV 2025 2025 | RGB (keypoints only used as pretraining targets, not at inference) | [arXiv](https://arxiv.org/abs/2503.08529) | – | – | – | – | – | – | 61.0 | 58.9 |
| Uni-Sign (Li et al.) | ICLR 2025 2025 | RGB+pose | [arXiv](https://arxiv.org/abs/2501.15187) | 92.2 | 92.7 | 88.5 | 88.9 | – | – | 63.5 | 61.3 |
| Uni-Sign (Li et al.) | ICLR 2025 2025 | pose | [arXiv](https://arxiv.org/abs/2501.15187) | 92.2 | 92.8 | 88.2 | 88.7 | – | – | 63.1 | 60.9 |

## MS-ASL

| Method | Venue | Input | Paper | 100 P-I | 100 P-C | 200 P-I | 200 P-C | 500 P-I | 500 P-C | 1000 P-I | 1000 P-C |
|---|---|---|---|---|---|---|---|---|---|---|---|
| I3D (MS-ASL baseline, Vaezi Joze & Koller) | BMVC 2019 2019 | RGB | [arXiv](https://arxiv.org/abs/1812.01053) | – | 81.8 | – | 82.0 | – | 72.5 | – | 57.7 |
| I3D pretrained on BSL-1K (Albanie et al.) | ECCV 2020 2020 | RGB | [arXiv](https://arxiv.org/abs/2007.12131) | – | – | – | – | – | – | 64.7 | 61.5 |
| TCK (Li et al.) | CVPR 2020 2020 | RGB | [arXiv](https://arxiv.org/abs/2003.03703) | 83.0 | 83.9 | 80.3 | 81.1 | – | – | – | – |
| HMA (Hu et al.) | AAAI 2021 2021 | RGB (hand crops located with OpenPose; MANO hand prior) + full-frame RGB fusion |  | 87.5 | 88.1 | 85.2 | 86.1 | – | – | 69.4 | 66.5 |
| ST-GCN (pose baseline reported by HMA and SignBERT) | Numbers first in HMA (AAAI 2021), reused in SignBERT (ICCV 2021). ST-GCN method: AAAI 2018 2021 | pose | [arXiv](https://arxiv.org/abs/2110.05382) | 59.8 | 60.8 | 52.9 | 54.2 | – | – | 36.0 | 32.3 |
| SignBERT (Hu et al.) | ICCV 2021 2021 | pose+RGB | [arXiv](https://arxiv.org/abs/2110.05382) | 89.6 | 90.0 | 87.0 | 87.6 | – | – | 71.2 | 68.0 |
| I3D+BLSTM (Adaloglou et al.) | IEEE Transactions on Multimedia, vol. 24 (2022; DOI 10.1109/TMM.2021.3070438) 2022 | RGB | [arXiv](https://arxiv.org/abs/2007.12530) | 72.1 | – | – | – | – | – | 41.0 | – |
| BEST (Zhao et al.) | AAAI 2023 2023 | pose+RGB | [arXiv](https://arxiv.org/abs/2302.05075) | 89.6 | 90.1 | 86.8 | 87.5 | – | – | 71.2 | 68.2 |
| NLA-SLR (Zuo et al.) | CVPR 2023 2023 | RGB+pose | [arXiv](https://arxiv.org/abs/2303.12080) | 91.0 | 91.2 | 89.5 | 89.9 | 82.9 | 83.1 | 73.8 | 71.0 |
| SignBERT+ (Hu et al.) | IEEE TPAMI 2023 (vol. 45, no. 9) 2023 | pose+RGB | [arXiv](https://arxiv.org/abs/2305.04868) | 90.8 | 91.5 | 88.1 | 88.6 | – | – | 73.7 | 70.8 |
| Scaling up Multimodal Pre-training for SLU (Zhou et al.; 'MSLU') | IEEE TPAMI 2025 (vol. 47, no. 12) 2025 | pose | [arXiv](https://arxiv.org/abs/2408.08544) | 91.5 | 91.8 | 87.8 | 88.6 | – | – | 74.1 | 71.8 |
| Uni-Sign (Li et al.) | ICLR 2025 2025 | RGB+pose | [arXiv](https://arxiv.org/abs/2501.15187) | 93.8 | 94.0 | 91.0 | 91.6 | – | – | 78.2 | 77.0 |

Numbers are as reported by the cited papers (or by a later paper that re-implemented the method, where noted); protocols differ between rows, so read the *Input* and *Extra data* columns before comparing.

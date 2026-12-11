# Continuous sign language recognition (CSLR)

Word error rate (WER, %, lower is better) on dev/test.

| Method | Venue | Input | Paper | P14 dev | P14 test | P14T dev | P14T test | CSL-Daily dev | CSL-Daily test |
|---|---|---|---|---|---|---|---|---|---|
| SubUNets | ICCV 2017 | RGB |  | 40.8 | 40.7 | – | – | – | – |
| SubUNets | ICCV 2017 | RGB |  | – | – | – | – | 41.4 | 41.0 |
| Hybrid CNN-HMM (Deep Sign) | IJCV 2018 | RGB |  | 31.6 | 32.5 | – | – | – | – |
| Hybrid CNN-HMM (Deep Sign) | IJCV 2018 | RGB |  | 33.6 | 34.6 | – | – | – | – |
| LS-HAN | AAAI 2018 | RGB | [arXiv](https://arxiv.org/abs/1801.10111) | – | – | – | – | – | – |
| LS-HAN | AAAI 2018 | RGB | [arXiv](https://arxiv.org/abs/1801.10111) | – | – | – | – | 39.0 | 39.4 |
| DNF | IEEE TMM 2019 | RGB |  | 23.8 | 24.4 | – | – | – | – |
| DNF | IEEE TMM 2019 | RGB+flow |  | 23.1 | 22.9 | – | – | – | – |
| DNF | IEEE TMM 2019 | RGB |  | – | – | – | – | 32.8 | 32.4 |
| CNN-LSTM-HMM | IEEE TPAMI 2020 | RGB |  | 26.0 | 26.0 | 22.1 | 24.1 | – | – |
| CNN-LSTM-HMM | IEEE TPAMI 2020 | RGB |  | 27.5 | 28.3 | 24.5 | 26.5 | – | – |
| FCN | ECCV 2020 | RGB | [arXiv](https://arxiv.org/abs/2007.12402) | 23.7 | 23.9 | 23.3 | 25.1 | – | – |
| FCN | ECCV 2020 | RGB | [arXiv](https://arxiv.org/abs/2007.12402) | – | – | – | – | 33.2 | 32.5 |
| FCN | ECCV 2020 | RGB | [arXiv](https://arxiv.org/abs/2007.12402) | 23.9 | 24.2 | 23.0 | 24.5 | – | – |
| Joint-SLRT (Sign Language Transformers) | CVPR 2020 | RGB | [arXiv](https://arxiv.org/abs/2003.13830) | – | – | 24.6 | 24.5 | – | – |
| Joint-SLRT (Sign Language Transformers) | CVPR 2020 | RGB | [arXiv](https://arxiv.org/abs/2003.13830) | – | – | 24.9 | 24.6 | – | – |
| Joint-SLRT (Sign Language Transformers) | CVPR 2020 | RGB | [arXiv](https://arxiv.org/abs/2003.13830) | – | – | – | – | 33.1 | 32.0 |
| STMC | AAAI 2020 | RGB | [arXiv](https://arxiv.org/abs/2002.03187) | 21.1 | 20.7 | 19.6 | 21.0 | – | – |
| SMKD | ICCV 2021 | RGB |  | 20.8 | 21.0 | 20.8 | 22.4 | – | – |
| SignBT | CVPR 2021 | RGB | [arXiv](https://arxiv.org/abs/2105.12397) | – | – | 22.7 | 23.9 | 33.2 | 32.2 |
| SignBT | CVPR 2021 | RGB | [arXiv](https://arxiv.org/abs/2105.12397) | – | – | 23.0 | 24.1 | 33.6 | 33.1 |
| VAC | ICCV 2021 | RGB | [arXiv](https://arxiv.org/abs/2104.02330) | 21.2 | 22.3 | – | – | – | – |
| VAC | ICCV 2021 | RGB | [arXiv](https://arxiv.org/abs/2104.02330) | 21.2 | 22.3 | 21.1 | 22.8 | 32.8 | 32.3 |
| C2SLR | CVPR 2022 | RGB |  | 20.5 | 20.4 | 20.2 | 20.4 | – | – |
| MMTLB | CVPR 2022 | RGB | [arXiv](https://arxiv.org/abs/2203.04287) | – | – | 21.9 | 22.4 | – | – |
| PiSLTRc | IEEE TMM 2022 | RGB | [arXiv](https://arxiv.org/abs/2107.12600) | 23.4 | 23.2 | 21.8 | 22.9 | – | – |
| TLP | ECCV 2022 | RGB | [arXiv](https://arxiv.org/abs/2207.08734) | 19.7 | 20.8 | 19.4 | 21.2 | – | – |
| TwoStream-SLR | NeurIPS 2022 | RGB+pose | [arXiv](https://arxiv.org/abs/2211.01367) | 18.4 | 18.8 | 17.7 | 19.3 | 25.4 | 25.3 |
| TwoStream-SLR | NeurIPS 2022 | pose | [arXiv](https://arxiv.org/abs/2211.01367) | 28.6 | 28.0 | 27.1 | 27.2 | 34.6 | 34.1 |
| TwoStream-SLR | NeurIPS 2022 | RGB | [arXiv](https://arxiv.org/abs/2211.01367) | 22.4 | 23.3 | 21.1 | 22.4 | 28.9 | 28.5 |
| AdaBrowse | ACM MM 2023 | RGB | [arXiv](https://arxiv.org/abs/2308.08327) | 19.6 | 20.8 | 19.4 | 20.6 | 31.3 | 30.6 |
| AdaBrowse+ | ACM MM 2023 | RGB | [arXiv](https://arxiv.org/abs/2308.08327) | 19.6 | 20.7 | 19.5 | 20.6 | 31.2 | 30.7 |
| CTCA | CVPR 2023 | RGB |  | 19.5 | 20.1 | 19.3 | 20.3 | 31.3 | 29.4 |
| CVT-SLR | CVPR 2023 | RGB | [arXiv](https://arxiv.org/abs/2303.05725) | 19.8 | 20.1 | 19.4 | 20.3 | – | – |
| CorrNet | CVPR 2023 | RGB | [arXiv](https://arxiv.org/abs/2303.03202) | 18.8 | 19.4 | 18.9 | 20.5 | 30.6 | 30.1 |
| SEN | AAAI 2023 | RGB | [arXiv](https://arxiv.org/abs/2211.17081) | 19.5 | 21.0 | 19.3 | 20.7 | 31.1 | 30.7 |
| SignBERT+ | IEEE TPAMI 2023 | pose | [arXiv](https://arxiv.org/abs/2305.04868) | 34.0 | 34.1 | 32.9 | 33.6 | – | – |
| SignBERT+ | IEEE TPAMI 2023 | RGB+pose | [arXiv](https://arxiv.org/abs/2305.04868) | 19.9 | 20.0 | 18.8 | 19.9 | – | – |
| C2SLR | ACM TOMM 2024 | RGB | [arXiv](https://arxiv.org/abs/2212.13023) | 20.5 | 20.4 | 20.2 | 20.4 | 31.9 | 31.0 |
| CorrNet+ | arXiv preprint 2024 | RGB | [arXiv](https://arxiv.org/abs/2404.11111) | 18.0 | 18.2 | 17.2 | 19.1 | 28.6 | 28.2 |
| Online CSLR (Zuo, Wei & Mak) | EMNLP 2024 | RGB+pose | [arXiv](https://arxiv.org/abs/2401.05336) | 22.6 | 22.1 | 22.2 | 22.1 | 30.2 | 29.3 |
| Online CSLR (Zuo, Wei & Mak) | EMNLP 2024 | RGB+pose | [arXiv](https://arxiv.org/abs/2401.05336) | 17.9 | 18.0 | 17.2 | 18.6 | 24.8 | 24.4 |
| SignGraph | CVPR 2024 | RGB |  | 18.2 | 19.1 | 17.8 | 19.1 | 27.3 | 26.4 |
| SignGraph | CVPR 2024 | RGB |  | 18.4 | 20.1 | 18.3 | 20.0 | 28.4 | 27.4 |
| SlowFastSign | ICASSP 2024 | RGB | [arXiv](https://arxiv.org/abs/2309.12304) | 18.0 | 18.3 | 17.7 | 18.7 | 25.5 | 24.9 |
| TCNet | AAAI 2024 | RGB | [arXiv](https://arxiv.org/abs/2403.11818) | 18.1 | 18.9 | 18.3 | 19.4 | 29.7 | 29.3 |
| MSKA | Pattern Recognition 2025 | pose | [arXiv](https://arxiv.org/abs/2405.05672) | 21.7 | 22.1 | 20.1 | 20.5 | 28.2 | 27.8 |
| OLMD | AAAI 2025 | RGB | [arXiv](https://arxiv.org/abs/2503.08205) | 17.1 | 17.2 | 17.1 | 18.4 | 25.8 | 24.7 |
| SCOPE | AAAI 2025 | pose | [arXiv](https://arxiv.org/abs/2409.01073) | 18.8 | 19.2 | 17.8 | 19.0 | 22.7 | 23.1 |
| Uni-Sign | ICLR 2025 | RGB+pose | [arXiv](https://arxiv.org/abs/2501.15187) | – | – | – | – | 26.7 | 26.0 |
| Uni-Sign | ICLR 2025 | pose | [arXiv](https://arxiv.org/abs/2501.15187) | – | – | – | – | 28.2 | 27.4 |

Numbers are as reported by the cited papers (or by a later paper that re-implemented the method, where noted); protocols differ between rows, so read the *Input* and *Extra data* columns before comparing.

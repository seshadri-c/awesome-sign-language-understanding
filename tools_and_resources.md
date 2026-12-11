# Tools, shared tasks and annotation resources

“Last push” is the date GitHub reports for the repository; repositories with no push since 2024 are flagged as low activity.

## Open-source tools and libraries

Maintenance column = year of last push to the default branch as reported by the GitHub API when opened on 2026-12-11 (stars in brackets). A last-push year of 2024 or earlier is flagged as low activity.

### Pose extraction / whole-body pose / 3D
| Tool | What it does | Last push | Link |
|---|---|---|---|
| MediaPipe (Holistic and Hand/Pose solutions) | Real-time body/hand/face landmarks; the default pose source for most SLR/SLT work | 2026 (38k) | https://github.com/google-ai-edge/mediapipe |
| MMPose | OpenMMLab pose toolbox (RTMPose, whole-body models) | 2025 (8.1k) | https://github.com/open-mmlab/mmpose |
| rtmlib | Lightweight RTMPose/RTMW/DWPose inference without the MMPose stack | 2026 (717) | https://github.com/Tau-J/rtmlib |
| ViTPose | ViT-based pose estimation | 2025 (2.2k) | https://github.com/ViTAE-Transformer/ViTPose |
| Sapiens (Meta) | High-resolution human-centric models incl. 308-keypoint pose | 2026 (5.5k) | https://github.com/facebookresearch/sapiens |
| DWPose | Whole-body pose via two-stage distillation (ICCV 2023 workshop) | 2023 (2.9k), low activity | https://github.com/IDEA-Research/DWPose |
| OpenPose | Classic body/hand/face keypoint library | 2024 (34.7k), low activity | https://github.com/CMU-Perceptual-Computing-Lab/openpose |
| OSX (One-Stage whole-body mesh recovery) | SMPL-X mesh recovery (CVPR 2023) | 2024 (802), low activity | https://github.com/IDEA-Research/OSX |
| smplx | SMPL-X body model | 2024 (2.8k) | https://github.com/vchoutas/smplx |

### Pose-format, datasets, preprocessing (sign-language-processing organisation)
| Tool | What it does | Last push | Link |
|---|---|---|---|
| pose-format | Library for viewing, augmenting and handling .pose files (MIT) | 2026 (117) | https://github.com/sign-language-processing/pose |
| sign-language-datasets | TFDS loaders for sign language datasets | 2026 (110) | https://github.com/sign-language-processing/datasets |
| sign-language-processing.github.io | Community documentation and background of the field | 2026 (149) | https://github.com/sign-language-processing/sign-language-processing.github.io |
| segmentation | Sentence- and sign-level pose segmentation model | 2026 (19) | https://github.com/sign-language-processing/segmentation |
| pose-anonymization | Removes identifying information from poses | 2026 (5) | https://github.com/sign-language-processing/pose-anonymization |
| sign-vq | Vector quantizer for MediaPipe sign poses | 2026 (22) | https://github.com/sign-language-processing/sign-vq |
| pose-to-video | Renders pose sequences as photorealistic video | 2026 (19) | https://github.com/sign-language-processing/pose-to-video |
| fluent-pose-synthesis | Fluent pose sequences from individual signs | 2026 (14) | https://github.com/sign-language-processing/fluent-pose-synthesis |
| spoken-to-signed-translation | Text-to-gloss-to-pose-to-video pipeline | 2026 (105) | https://github.com/sign-language-processing/spoken-to-signed-translation |
| transcription, recognition (older) | Text-to-pose and lexical recognition prototypes | 2024 (50 / 1), low activity | https://github.com/sign-language-processing/transcription , https://github.com/sign-language-processing/recognition |

### Recognition / translation / production frameworks
| Tool | What it does | Last push | Link |
|---|---|---|---|
| Uni-Sign | Unified SLR/CSLR/SLT (ICLR 2025), CSL-News | 2026 (194) | https://github.com/ZechengLi19/Uni-Sign |
| SLRT (FangyunWei) | Code collection for the group's SLR/SLT papers | 2025 (397) | https://github.com/FangyunWei/SLRT |
| CorrNet | CSLR with correlation network (CVPR 2023) | 2025 (172) | https://github.com/hulianyuyy/CorrNet |
| GFSLT-VLP | Gloss-free SLT with visual-language pretraining (MIT) | 2024 (76), low activity | https://github.com/zhoubenjia/GFSLT-VLP |
| SSVP-SLT | Privacy-aware SLT code and DailyMoth-70h | 2026 (46) | https://github.com/facebookresearch/ssvp_slt |
| OpenHands | Pose-based SLR library, ISL-focused origin; README says no longer actively maintained | 2023 (143), unmaintained | https://github.com/AI4Bharat/OpenHands |
| sign-language-translator | Python framework for text-to-sign and sign-to-text (Apache-2.0) | 2024 (386), low activity | https://github.com/sign-language-translator/sign-language-translator |
| sign/translate (sign.mt) | Real-time browser sign language translation app | 2026 (802) | https://github.com/sign/translate |
| Sign Language Transformers (slt) | Original joint CSLR+SLT code (CVPR 2020) | 2024 (301) | https://github.com/neccam/slt |
| ISLTranslate | ISL translation dataset code | 2024 (25) | https://github.com/Exploration-Lab/ISLTranslate |
| SignAvatars | 3D holistic annotations and benchmarks | 2025 (196) | https://github.com/ZhengdiYu/SignAvatars |
| Prompt2Sign / SignLLM | Multilingual SLP data and code | 2025 (227) | https://github.com/SignLLM/Prompt2Sign |
| Slovo | RSL dataset tools and models | 2024 (98) | https://github.com/ai-forever/slovo |

### Evaluation / metrics
| Tool | What it does | Last push | Link |
|---|---|---|---|
| pose-evaluation | Automatic evaluation for pose files (DTW-style, distance metrics) | 2026 (11) | https://github.com/sign-language-processing/pose-evaluation |
| signwriting-evaluation | Automatic evaluation for SignWriting model outputs | 2026 (5) | https://github.com/sign-language-processing/signwriting-evaluation |
| SignBLEU | Multi-channel SLT metric (Apache-2.0) | 2024 (5), low activity | https://github.com/eq4all-projects/SignBLEU |
| WSLP-2026 baseline repo | Shared-task evaluation scaffolding (Apache-2.0) | 2026 | https://github.com/Exploration-Lab/WSLP-2026 |

### SignWriting / notation tooling
| Tool | What it does | Last push | Link |
|---|---|---|---|
| signwriting | Utilities for SignWriting (FSW, SWU) | 2026 (13) | https://github.com/sign-language-processing/signwriting |
| signwriting-translation | Spoken text to SignWriting | 2026 (16) | https://github.com/sign-language-processing/signwriting-translation |
| signwriting-animation | SignWriting to skeletal pose animation | 2026 (6) | https://github.com/sign-language-processing/signwriting-animation |
| signwriting-illustration | Automatic illustration of SignWriting | 2026 (5) | https://github.com/sign-language-processing/signwriting-illustration |
| signwriting-description | Describe how to perform a sign from SignWriting | 2026 (3) | https://github.com/sign-language-processing/signwriting-description |
| signbank-plus | SignWriting-based translation dataset | 2026 (23) | https://github.com/sign-language-processing/signbank-plus |
| signwriting-transcription | SignWriting transcription from video | 2025 (9) | https://github.com/sign-language-processing/signwriting-transcription |
| Global-signbank | Django sign dictionary / database system for research (BSD-3-Clause), fork of NGT-Signbank | 2026 (24) | https://github.com/Signbank/Global-signbank |

### Annotation tools
| Tool | What it does | Maintenance | Link |
|---|---|---|---|
| ELAN | Multi-tier time-aligned annotation of audio/video; GPL 3; developed by The Language Archive, MPI for Psycholinguistics | Active institution; page names no version number | https://archive.mpi.nl/tla/elan |
| Jumla Sign Language Annotation Tool | Annotation tool (Mada Center) | 2021 (1 star), low activity | https://github.com/madainnovation/Jumla-Sign-Language-Annotation-Tool-By-Mada-Center |
| HamNoSys4TeX | HamNoSys in LaTeX | 2022 (11), low activity | https://github.com/DGS-Korpus/HamNoSys4TeX |
| HamNoSys2SiGML | HamNoSys to SiGML conversion | 2021 (13), low activity | https://github.com/carolNeves/HamNoSys2SiGML |

Maintenance caveat: the GitHub API reports last push, not last release; I did not read commit histories individually.

## Shared tasks, challenges and workshops (2021-2026)

| Event | Year | What | Official link |
|---|---|---|---|
| ChaLearn LAP Large Scale Signer Independent Isolated SLR Challenge (CVPR 2021 workshop) | 2021 | AUTSL: 226 signs, 36,302 samples, 43 signers; RGB and RGB+D tracks on CodaLab; 132 participants (RGB) / 59 (RGB+D); winners >96% | https://chalearnlap.cvc.uab.cat/challenge/43/description/ ; report https://openaccess.thecvf.com/content/CVPR2021W/ChaLearn/html/Sincan_ChaLearn_LAP_Large_Scale_Signer_Independent_Isolated_Sign_Language_Recognition_CVPRW_2021_paper.html |
| WMT-SLT22 (First WMT Shared Task on Sign Language Translation) | 2022 | DSGS<->German; 7 teams, all DSGS-to-German; new corpora, baselines, human eval | https://aclanthology.org/2022.wmt-1.71 |
| SLRTP 2022 workshop (ECCV 2022, virtual, 24 Oct 2022) | 2022 | 2nd SLRTP workshop | https://slrtp-2022.github.io |
| WMT-SLT23 (Second WMT Shared Task on SLT) | 2023 | Four tracks (DSGS, LSF-CH, LIS-CH with German/French/Italian); 4 teams, all DSGS-to-German; no sign-as-target submissions | https://aclanthology.org/2023.wmt-1.4 |
| Google - Isolated Sign Language Recognition (Kaggle) | 2023 | Kaggle competition, Feb-May 2023, $100k prize pool (dates/prizes from TensorFlow/NVIDIA blogs; Kaggle page opened but showed title only) | https://www.kaggle.com/competitions/asl-signs |
| Google - ASL Fingerspelling Recognition (Kaggle) | 2023 | Kaggle, May-Aug 2023, $200k; >3M characters from >100 Deaf signers (FSboard precursor); 1st place C. Henkel / D. Hanley | https://www.kaggle.com/competitions/asl-fingerspelling ; https://blog.tensorflow.org/2023/05/american-sign-language-fingerspelling-recognition.html |
| SLRTP 2025 (3rd workshop, CVPR 2025) with first Sign Language Production Challenge | 2025 | Text-to-pose on PHOENIX-2014T + hidden test set; 33 participants, 231 submissions; dev 13 Jan 2025 to results 13 Mar 2025; winner USTC-MoE (retrieval); Codabench 4854 | https://slrtpworkshop.github.io ; challenge https://slrtpworkshop.github.io/challenge/ ; report https://arxiv.org/abs/2508.06951 |
| WSLP 2025 (Workshop on Sign Language Processing, IJCNLP-AACL 2025, IIT Bombay) shared tasks | 2025 | Three ISL tasks: ISL-to-English translation (iSign; BLEU/ROUGE/chrF), word/gloss recognition (CISLR; accuracy/top-K; 4,398 isolated videos over 4,361 classes per a participant paper), word presence prediction; Codabench; training 15 Aug to 5 Oct 2025 | https://exploration-lab.github.io/WSLP/task ; proceedings https://aclanthology.org/2025.wslp-main |
| sign-lang@LREC 2026 (12th Workshop on the Representation and Processing of Sign Languages: Language in Motion) | 2026 | Full-day LREC satellite, 16 May 2026, Palma de Mallorca; series anthology at https://www.sign-lang.uni-hamburg.de/lrec/ | https://aclanthology.org/2026.signlang-1/ ; https://www.sign-lang.uni-hamburg.de/lrec2026/ |
| MSLR 2026 (2nd Workshop on Multimodal Sign Language Recognition, CVPR 2026) with SignEval Challenge | 2026 | 3 June 2026; SignEval uses updated datasets for isolated LIS and continuous SLR (details n.s. on pages opened); organizers R. Mineo, H. Luqman | https://cvpr.thecvf.com/virtual/2026/workshop/36106 ; https://m-slrt.github.io/MSLR2026/ |
| GenSign (1st Workshop on Generative AI for Sign Language, CVPR 2026) | 2026 | 3 June 2026, Denver; no challenge track listed | https://genai4sl.github.io/ |
| WSLP 2026 (2nd WSLP, EMNLP 2026, Budapest, 29 Oct 2026) shared tasks | 2026 | Same three ISL tasks; 58 registered teams (translation 23 registered/5 submitted, WPP 13/5, ISLR 22/9); findings: systems mostly pose-to-T5 and retrieval; low BLEU/chrF | https://exploration-lab.github.io/WSLP-2026/task/ ; findings https://aclanthology.org/2026.wslp-1.2/ ; proceedings https://aclanthology.org/2026.wslp-1/ |

Earlier context: SLRTP 2020 (ECCV 2020, 23 Aug 2020) https://slrtp.com (1st edition).

Could not verify: any AVSA workshop (searched, no sign-language event under that name was found); an SLRTP 2026 or 2024 edition (none found).

## Annotation conventions and lexical resources

| Resource | What it is | Notes | Link |
|---|---|---|---|
| HamNoSys (Hamburg Notation System) | Phonetic-notation system for signs; University of Hamburg software package v4.1.7 (Dec 2021): Unicode font, macOS keyboard layout, Palette app that can drive an avatar, handshape chart | CC BY 4.0 for the package files; TeX font on CTAN requires XeLaTeX/LuaLaTeX | https://www.fdr.uni-hamburg.de/record/9725 ; https://www.ctan.org/pkg/hamnosys |
| SignWriting | Writing system for sign languages created by Valerie Sutton; ISO 15924 script "Sgnw"; used for 40+ sign languages | Fonts under SIL Open Font License; archive of books/dictionaries; Unicode notes | https://www.signwriting.org/ |
| SignBank (SignWriting) / SignPuddle | SignWriting dictionary database (FileMaker) and SignPuddle Online | Not the same as Global Signbank below | https://signbank.org/ |
| Global Signbank | Research-grade sign dictionary / database system (Django, BSD-3-Clause), fork of Dutch NGT-Signbank | Software; hosts per-language instances | https://github.com/Signbank/Global-signbank |
| ASL Signbank | ID-gloss collection for ASL annotation (SLAAAASh project), tied to ASL-LEX: 3,702 signs, 2,848 publicly browsable | CC BY-NC-SA 4.0; reference: Hochgesang, Crasborn, Lillo-Martin (2018) "Building the ASL Signbank: Lemmatization Principles for ASL"; current host http://aslsignbank.com/ (old Haskins URL fails TLS) | https://www.sign-lang.uni-hamburg.de/lr/compendium/lex/aslsignbank.html |
| ASL-LEX 2.0 | Lexical database, 2,700+ signs, 60+ features (iconicity, frequency) | CC BY-NC 4.0; downloadable | https://asl-lex.org/ |
| Auslan Signbank | Dictionary and language resource site for Auslan; ID-gloss plus annotation-gloss structure described in an LREC 2018 Signbank paper | Entry count and annotation guidelines not on the page opened | https://auslan.org.au/ |
| Spreadthesign | Multilingual online sign dictionary, >400,000 signs, run by the non-profit European Sign Language Centre | Content is personal use only; research/commercial use needs a licence from ESLC | https://www.spreadthesign.com/ |
| ISLRTC ISL Dictionary | Official Indian Sign Language dictionary from the Indian Sign Language Research and Training Centre (est. 28 Sep 2015); ISLRTC page lists a dictionary website, YouTube channel, Drive folder and a data.gov.in dataset | Third edition with 10,000 terms released Feb 2021 per press coverage (PIB); counts not on the ISLRTC page itself | https://islrtc.nic.in/ ; https://divyangjan.depwd.gov.in/islrtc/ ; https://data.gov.in/catalog/indian-sign-language-dictionary |
| DGS-Korpus annotation conventions | Working paper AP03-2018-01 "Annotation conventions" (R. Konrad) | PDF body could not be read by the fetch tool; only title/author metadata confirmed | https://www.sign-lang.uni-hamburg.de/dgs-korpus/arbeitspapiere/DGS-Korpus_AP03-2018-01v02_en.pdf |
| ELAN | Annotation software that these conventions are usually applied in | See section (b) | https://archive.mpi.nl/tla/elan |

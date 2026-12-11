# Recent recognition and translation papers (2024–2026, plus foundations)

Papers not in the benchmark tables ([papers.md](papers.md)). Every arXiv link was checked against the arXiv page title. Where the arXiv page gives no venue, the entry says *arXiv* and the year.

## Pretraining, foundation models and multilingual / multi-sign-language models

- **SignCLIP: Connecting Text and Sign Language by Contrastive Learning** — Zifan Jiang et al., EMNLP 2024. [paper](https://aclanthology.org/2024.emnlp-main.518/) [arXiv](https://arxiv.org/abs/2407.01264) — CLIP-style contrastive model aligning spoken-language text and sign video, pretrained on the multilingual Spreadthesign dictionary.
- **Multilingual Gloss-free Sign Language Translation: Towards Building a Sign Language Foundation Model** — Sihan Tan et al., ACL 2025 (short). [paper](https://arxiv.org/abs/2505.24355) — Gloss-free multilingual SLT with token-level sign-language identification, toward a shared sign foundation model.
- **Lost in Translation, Found in Embeddings: Sign Language Translation and Alignment** — Youngjoon Jang et al., arXiv 2025 (a NeurIPS 2026 poster listing was found but not checked against the arXiv page). [paper](https://arxiv.org/abs/2512.08040) — One model for SLT and sign-subtitle alignment, pretrained on BSL and ASL data (BOBSL, YouTube-SL-25).
- **SONAR-SLT: Multilingual Sign Language Translation via Language-Agnostic Sentence Embedding Supervision** — Yasser Hamidullah et al., WMT 2025. [paper](https://arxiv.org/abs/2510.19398) — Supervises SLT with language-agnostic multilingual sentence embeddings so one model translates into several spoken languages.
- **Sign Language Translation with Sentence Embedding Supervision** — Yasser Hamidullah et al., ACL 2024 (per arXiv journal-ref). [paper](https://arxiv.org/abs/2510.19367) — Uses sentence-embedding targets as supervision for gloss-free SLT.
- **Multilingual Sign Language Translation with Unified Datasets and Pose-Based Transformers** — Pedro Alejandro Dal Bianco et al., WSLP 2025. [paper](https://aclanthology.org/2025.wslp-main.5/) — Single shared pose-based Transformer translating several sign languages, with a study of language-family clustering.
- **SignFLIP: A Unified Model for Sign Language Translation and Generation via Stage-wise Alignment at Scale** — Zhaoyi An et al., Findings of EMNLP 2026. [paper](https://aclanthology.org/2026.findings-emnlp.828/) — Unified SLT and generation model trained with stage-wise alignment on large-scale data.
- **Q-BridgeNet: A Quantization Network for Cross-Lingual Sign Language Translation** — Liqian Feng et al., arXiv 2026 (venue not confirmed on the arXiv page). [paper](https://arxiv.org/abs/2607.11215) — Quantization layer plus multilingual LLM to reduce conflicts between sign languages in multilingual SLT.
- **Logos as a Well-Tempered Pre-train for Sign Language Recognition** — Ilya Ovodov et al., EMNLP 2025. [paper](https://aclanthology.org/2025.emnlp-main.1238/) — Pretraining on the Russian Sign Language Logos dataset transfers to other sign languages, including few-shot settings.
- **Improving Continuous Sign Language Recognition with Cross-Lingual Signs** — Fangyun Wei et al., ICCV 2023. [paper](https://arxiv.org/abs/2308.10809) — Uses isolated-sign data from other sign languages to improve CSLR.
- **SignX: Continuous Sign Recognition in Compact Pose-Rich Latent Space** — Sen Fang et al., arXiv 2025. [paper](https://arxiv.org/abs/2504.16315) — Two-stage foundation-style model fusing pose representations from several estimators for continuous sign recognition.

## Sign tokenizers and discrete representations

- **Unsupervised Discrete Representations of American Sign Language** — Artem Abzaliev et al., EMNLP 2024. [paper](https://aclanthology.org/2024.emnlp-main.1104/) — Adapts audio-compression techniques to learn a discrete tokenizer for ASL.
- **Neural Sign Language Translation by Learning Tokenization** — Alptekin Orbay et al., FG 2020. [paper](https://arxiv.org/abs/2002.00479) — Learns sign tokenization with adversarial, multitask and transfer learning before translation, without gloss labels.
- **Q-BridgeNet** (see multilingual section) — quantization-based bridge between sign languages.

## LLM / MLLM-based and gloss-free translation (2024-2026)

- **Contrastive Pretraining with Dual Visual Encoders for Gloss-Free Sign Language Translation** — Ozge Mercanoglu Sincan et al., SLTAT 2025. [paper](https://arxiv.org/abs/2507.10306) — Aligns two visual backbones with each other and with sentence embeddings through contrastive pretraining.
- **Hierarchical Feature Alignment for Gloss-Free Sign Language Translation** — Sobhan Asasi et al., SLTAT 2025. [paper](https://arxiv.org/abs/2507.06732) — Combines pseudo-gloss pretraining with contrastive video-language alignment at several levels.
- **Gloss-Free Sign Language Translation: An Unbiased Evaluation of Progress in the Field** — Ozge Mercanoglu Sincan et al., CVIU 2025 (per arXiv journal-ref). [paper](https://arxiv.org/abs/2603.13240) — Re-evaluates recent gloss-free methods in one modular codebase.
- **CAPO-SLT: Confidence-Aware Policy Optimization for Stable Sign Language Translation Generation** — Ling Zhou et al., Findings of EMNLP 2026. [paper](https://aclanthology.org/2026.findings-emnlp.850/) — Reinforcement-learning fine-tuning for SLT that weights updates by token confidence.
- **Attention-Steered Vision-Language Models for Sign Language Translation** — Meibo Hu et al., Findings of EMNLP 2026. [paper](https://aclanthology.org/2026.findings-emnlp.1435/) — Steers attention in a vision-language model and refines it with RL after supervised fine-tuning.
- **Diverse Sign Language Translation** — Xin Shen et al., arXiv 2024. [paper](https://arxiv.org/abs/2410.19586) — Argues one sign video has several valid translations and trains with a max-reward RL stage.
- **SignRAG: Unified Retrieval-Augmented Gloss-Free Sign Language Translation** — Zhi Rao et al., arXiv 2026. [paper](https://arxiv.org/abs/2610.11371) — Retrieval-augmented gloss-free SLT on keypoint inputs.
- **Event Stream-based Sign Language Translation: A High-Definition Benchmark Dataset and A Novel Baseline** — Shiao Wang et al., arXiv 2024. [paper](https://arxiv.org/abs/2408.10488) — Event-camera SLT dataset (Event-CSL) and a hybrid CNN-Mamba gloss-free baseline.
- **PoseStitch-SLT: Linguistically Inspired Pose-Stitching for End-to-End Sign Language Translation** — Abhinav Joshi et al., EMNLP 2025 (Main). [paper](https://arxiv.org/abs/2511.00270) — Builds synthetic pose-stitched training sentences from linguistic templates for Indian Sign Language and others.
- **Using Sign Language Production as Data Augmentation to enhance Sign Language Translation** — Harry Walsh et al., arXiv 2025. [paper](https://arxiv.org/abs/2506.09643) — Generates synthetic signing with SLP models to augment SLT training data.
- **Gloss2Text: Sign Language Gloss translation using LLMs and Semantically Aware Label Smoothing** — Pooya Fayyazsanavi et al., arXiv 2024. [paper](https://arxiv.org/abs/2407.01394) — Improves gloss-to-text translation with LLMs, paraphrasing, back-translation and semantic label smoothing.
- **Augmenting Sign Language Translation Datasets with Large Language Models** — Pedro Alejandro Dal Bianco et al., WSLP 2025. [paper](https://aclanthology.org/2025.wslp-main.4/) — LLM paraphrasing of the spoken-language side of SLT training pairs.
- **Target-Side Paraphrase Augmentation for Sign Language Translation with Large Language Models** — Pedro Dal Bianco et al., GenSign @ CVPR 2026 (non-proceedings). [paper](https://arxiv.org/abs/2605.31393) — GPT-4o paraphrases of target text as augmentation, evaluated on PHOENIX14T, GSL and LSA-T.
- **Corpus Augmentation for Sign Language Translation via LLM-Guided Video Stitching** — Zsolt Robotka et al., arXiv 2026. [paper](https://arxiv.org/abs/2606.11925) — Uses an LLM to guide stitching of sign clips into new training pairs.
- **Saudi Sign Language Translation Using T5** — Ali Alhejab et al., SPECOM 2025. [paper](https://arxiv.org/abs/2510.11183) — Tests whether ASL pretraining (YouTube-ASL) helps T5 translate a new Saudi Sign Language dataset.
- **CNSL-bench: Benchmarking the Sign Language Understanding Capabilities of MLLMs on Chinese National Sign Language** — Rui Zhao et al., ACL 2026 (Main). [paper](https://aclanthology.org/2026.acl-long.1896/) [arXiv](https://arxiv.org/abs/2604.22367) — 20,121-question benchmark testing MLLMs on text, image and video sign understanding.
- **Sign Language Recognition in the Age of LLMs** — Vaclav Javorek et al., CVPR Workshops (MSLR) 2026. [paper](https://arxiv.org/abs/2604.11225) — Zero-shot isolated sign recognition with open-source vision-language models.

## Streaming and simultaneous translation

- **From Clips to Streams: A Unified Framework for Streaming Sign Language Translation** — Hoang Quan Dang et al., NeurIPS 2026. [paper](https://arxiv.org/abs/2611.00055) — End-to-end streaming SLT with joint segmentation and translation, evaluated on BOBSL and How2Sign.
- **Simultaneous Translation between Sign Languages** — Zetian Wu et al., arXiv 2026. [paper](https://arxiv.org/abs/2609.35608) — Wait-k simultaneous sign-to-sign system with a computation-aware latency metric.
- **Toward Real-Time Sentence-Level Sign Language Translation** — Thanh-Hoang Nguyen Doan et al., arXiv 2026. [paper](https://arxiv.org/abs/2607.09611) — Deployment-oriented real-time sentence-level SLT system.

## Pose / skeleton methods

- **Siformer: Feature-isolated Transformer for Efficient Skeleton-based Sign Language Recognition** — Muxin Pu et al., ACM Multimedia 2025 (per arXiv comment). [paper](https://arxiv.org/abs/2503.20436) — Feature-isolated Transformer with kinematic hand-pose rectification and input-adaptive inference.
- **LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition** — Muxin Pu et al., arXiv 2026. [paper](https://arxiv.org/abs/2603.29057) — Looped Transformer with geometry-aware alignment, fine-tuned from mT5.
- **SignBart: New approach with the skeleton sequence for Isolated Sign language Recognition** — Tinh Nguyen et al., arXiv 2025. [paper](https://arxiv.org/abs/2506.21592) — BART-style encoder-decoder processing x and y skeleton coordinates separately.
- **Skeleton-based sign language recognition using a dual-stream spatio-temporal dynamic graph convolutional network** — Liangjin Liu et al., arXiv 2025. [paper](https://arxiv.org/abs/2509.08661) — Dual-stream dynamic GCN with Finsler geometry and optimal-transport fusion (DSLNet).
- **Graph Network for Sign Language Tasks** — Shiwei Gan et al., arXiv 2025 (submitted to TPAMI). [paper](https://arxiv.org/abs/2504.12020) — Graph-network family (MixSignGraph line) for CSLR, SLT and ISLR.
- **Training Strategies for Isolated Sign Language Recognition** — Karina Kvanchiani et al., arXiv 2024. [paper](https://arxiv.org/abs/2412.11553) — Training recipe reporting gains on WLASL and Slovo.
- **Isolated Sign Language Recognition with Segmentation and Pose Estimation** — Daniel Perkins et al., arXiv 2025. [paper](https://arxiv.org/abs/2512.14876) — ISLR pipeline combining segmentation with pose estimation.
- **HandCraft: Dynamic Sign Generation for Synthetic Data Augmentation** — Gaston Gustavo Rios et al., arXiv 2025. [paper](https://arxiv.org/abs/2508.14345) — Pretrains Mamba-SL and Transformer-SL recognizers on generated sign data.
- **A Signer-Invariant Conformer and Multi-Scale Fusion Transformer for Continuous Sign Language Recognition** — Md Rezwanul Haque et al., ICCV Workshops (MSLR) 2025. [paper](https://arxiv.org/abs/2508.09372) — Pose-based CSLR targeting inter-signer variability.
- **AutoSign: Direct Pose-to-Text Translation for Continuous Sign Language Recognition** — Samuel Ebimobowei Johnny et al., ICCV Workshops (MSLR) 2025. [paper](https://arxiv.org/abs/2507.19840) — Autoregressive pose-to-text decoding for CSLR.

## Continuous sign language recognition

- **CLIP-SLA: Parameter-Efficient CLIP Adaptation for Continuous Sign Language Recognition** — Sarah Alyami et al., arXiv 2025. [paper](https://arxiv.org/abs/2504.01666) — Adapts a pretrained CLIP visual encoder to CSLR with parameter-efficient fine-tuning.
- **Hierarchical Sub-action Tree for Continuous Sign Language Recognition** — Dejie Yang et al., ICME 2025. [paper](https://arxiv.org/abs/2506.20947) — Uses LLM-generated sub-action descriptions of glosses to improve visual representations.
- **SignVTCL: Multi-Modal Continuous Sign Language Recognition Enhanced by Visual-Textual Contrastive Learning** — Hao Chen et al., arXiv 2024. [paper](https://arxiv.org/abs/2401.11847) — Visual-textual contrastive learning within a multi-modal CSLR framework.
- **USTM: Unified Spatial and Temporal Modeling for Continuous Sign Language Recognition** — Ahmed Abul Hasanaath et al., arXiv 2025. [paper](https://arxiv.org/abs/2512.13415) — RGB-only CSLR combining fine-grained spatial features with short- and long-term temporal context.
- **DESign: Dynamic Context-Aware Convolution and Efficient Subnet Regularization for Continuous Sign Language Recognition** — Sheng Liu et al., arXiv 2025. [paper](https://arxiv.org/abs/2507.03339) — Dynamic context-aware convolution and subnet regularization without extra cues.
- **Improving Continuous Sign Language Recognition with Adapted Image Models** — Lianyu Hu et al., arXiv 2024. [paper](https://arxiv.org/abs/2404.08226) — Adapts large image models to CSLR with lightweight adapters.

## Self-supervised learning

- **MASA: Motion-aware Masked Autoencoder with Semantic Alignment for Sign Language Recognition** — Weichao Zhao et al., IEEE TCSVT 2024 (per arXiv comment). [paper](https://arxiv.org/abs/2405.20666) — Masked autoencoder with motion-aware masking and semantic alignment for pose-based recognition.
- **SignMAE: Segmentation-Driven Self-Supervised Learning for Sign Language Recognition** — Kunyuan Xie et al., ICPR 2026. [paper](https://arxiv.org/abs/2605.02094) — Segmentation-guided masking for masked-autoencoder pretraining on isolated signs.

## Sign spotting, segmentation, alignment and retrieval

- **Hands-On: Segmenting Individual Signs from Continuous Sequences** — JianHe Low et al., IEEE FG 2025. [paper](https://arxiv.org/abs/2504.08593) — Transformer treating sign segmentation as BIO sequence labeling, evaluated on the DGS Corpus.
- **Sign Spotting Disambiguation using Large Language Models** — JianHe Low et al., IVA Adjunct 2025. [paper](https://arxiv.org/abs/2507.03703) — Training-free LLM step that resolves ambiguous detections in a sign spotting pipeline.
- **Pose-Based Sign Language Spotting via an End-to-End Encoder Architecture** — Samuel Ebimobowei Johnny et al., WSLP at AACL-IJCNLP 2025. [paper](https://arxiv.org/abs/2512.08738) — Pose encoder for the WSLP 2025 Word Presence Prediction task.
- **Segment, Embed, and Align: A Universal Recipe for Aligning Subtitles to Signing** — Zifan Jiang et al., ACL 2026 (Main). [paper](https://aclanthology.org/2026.acl-long.1401/) [arXiv](https://arxiv.org/abs/2512.08094) — Segmentation plus embedding-based alignment of subtitles to signing, tested on four sign languages.
- **Deep Understanding of Sign Language for Sign to Subtitle Alignment** — Youngjoon Jang et al., IEEE Transactions on Multimedia (accepted, per arXiv comment). [paper](https://arxiv.org/abs/2503.03287) — BSL sign-to-subtitle alignment model.
- **SignAligner: Dual-Granularity Span Generation for Sign Language Alignment** — Jongbhin Woo et al., arXiv 2026. [paper](https://arxiv.org/abs/2611.22409) — One interval generator over word and subtitle spans, coupling subtitle alignment with sign spotting.
- **Read and Attend: Temporal Localisation in Sign Language Videos** — Gul Varol et al., CVPR 2021. [paper](https://arxiv.org/abs/2103.16481) — Attention-based temporal localisation of signs using subtitle supervision.
- **Sign Segmentation with Changepoint-Modulated Pseudo-Labelling** — Katrin Renz et al., CVPR Workshops 2021. [paper](https://arxiv.org/abs/2104.13817) — Pseudo-labelled sign segmentation with changepoint modulation.
- **Automatic dense annotation of large-vocabulary sign language videos** — Liliane Momeni et al., ECCV 2022. [paper](https://arxiv.org/abs/2208.02802) — Densely annotates BSL videos with sign instances via spotting and pseudo-labelling.
- **CiCo: Domain-Aware Sign Language Retrieval via Cross-Lingual Contrastive Learning** — Yiting Cheng et al., CVPR 2023. [paper](https://arxiv.org/abs/2303.12793) — Frames sign retrieval as cross-lingual contrastive learning for text-to-video and video-to-text.
- **SEDS: Semantically Enhanced Dual-Stream Encoder for Sign Language Retrieval** — Longtao Jiang et al., ACM Multimedia 2024. [paper](https://arxiv.org/abs/2407.16394) — Adds pose to a CLIP-style dual-stream encoder for sign language retrieval.
- **A Video-Based Reverse Dictionary for Sign Language Using Gesture Similarity** — Batyrbek Orazumbekov et al., LREC 2026 SignLang workshop. [paper](https://aclanthology.org/2026.signlang-1.41/) — Video-to-video retrieval of similar isolated signs with pose encoders and metric learning.
- **Scalable Video-Based Search in the VGT Dictionary** — Toon Vandendriessche et al., EAMT 2026. [paper](https://aclanthology.org/2026.eamt-2.15/) — Deployed video-query search over the Flemish Sign Language dictionary.
- **Bootstrapping Sign Language Annotations with Sign Language Models** — Colin Lea et al., CVPR Findings 2026. [paper](https://arxiv.org/abs/2604.07606) — Uses sign language models to bootstrap annotations at scale.

## Fingerspelling

- **FSboard: Over 3 million characters of ASL fingerspelling collected via smartphones** — Manfred Georg et al., arXiv 2024. [paper](https://arxiv.org/abs/2407.15806) — Largest ASL fingerspelling dataset (147 signers) with a landmark-to-ByT5 baseline.
- **OpenFS: Multi-Hand-Capable Fingerspelling Recognition with Implicit Signing-Hand Detection and Frame-Wise Letter-Conditioned Synthesis** — Junuk Cha et al., CVPR 2026. [paper](https://arxiv.org/abs/2602.22949) — Either-hand fingerspelling recognizer with a synthetic benchmark for neologisms.
- **Recognising BSL Fingerspelling in Continuous Signing Sequences** — Alyssa Chan et al., arXiv 2026. [paper](https://arxiv.org/abs/2603.19523) — BSL fingerspelling dataset (FS23K) and recognizer modelling two-handed interaction and mouthing.
- **SpellRing: Recognizing Continuous Fingerspelling in American Sign Language using a Ring** — Hyunchul Lim et al., CHI 2025. [paper](https://arxiv.org/abs/2502.10830) — Wearable-ring continuous fingerspelling recognition trained with CTC.
- **Fingerspelling recognition in the wild with iterative visual attention** — Bowen Shi et al., ICCV 2019. [paper](https://arxiv.org/abs/1908.10546) — Iterative attention recognizer and the ChicagoFSWild-style in-the-wild dataset.
- **Fingerspelling Detection in American Sign Language** — Bowen Shi et al., CVPR 2021. [paper](https://arxiv.org/abs/2104.01291) — Detects fingerspelled spans in continuous signing and measures their effect on recognition.
- **Weakly-supervised Fingerspelling Recognition in British Sign Language Videos** — K R Prajwal et al., BMVC 2022. [paper](https://arxiv.org/abs/2211.08954) — Weakly supervised BSL fingerspelling recognition from subtitles.

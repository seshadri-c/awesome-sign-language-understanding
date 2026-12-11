# Sign Language Production / Generation

Links are arXiv abstract pages unless noted. Venue is taken from the arXiv comment/journal field where present; otherwise "arXiv" is given.

## Surveys and challenges

- **Sign Language Production: A Review** — Razieh Rastgoo et al., arXiv 2021. [paper](https://arxiv.org/abs/2103.15910) — Surveys sign language production approaches, datasets and metrics up to 2021.
- **SLRTP2025 Sign Language Production Challenge: Methodology, Results, and Future Work** — Harry Walsh et al., CVPR 2025 Workshop (SLRTP). [paper](https://arxiv.org/abs/2508.06951) — Reports the first public SLP challenge, its protocol (back-translation based) and participant results.
- **Using Sign Language Production as Data Augmentation to enhance Sign Language Translation** — Harry Walsh et al., arXiv 2025. [paper](https://arxiv.org/abs/2506.09643) — Uses SLP-generated signing to augment low-resource sign language translation training data.

## Gloss-based / early neural production (pose)

- **Progressive Transformers for End-to-End Sign Language Production** — Ben Saunders et al., ECCV 2020. [paper](https://arxiv.org/abs/2004.14874) — First end-to-end text-to-continuous-3D-skeleton transformer with counter-based progressive decoding.
- **Adversarial Training for Multi-Channel Sign Language Production** — Ben Saunders et al., BMVC 2020. [paper](https://arxiv.org/abs/2008.12405) — Adds a conditional adversarial discriminator to a progressive-transformer generator to produce less regressed-to-mean signing.
- **Continuous 3D Multi-Channel Sign Language Production via Progressive Transformers and Mixture Density Networks** — Ben Saunders et al., IJCV 2021. [paper](https://arxiv.org/abs/2103.06982) — Extends progressive transformers with mixture density networks and multi-channel (body, hands, face) modelling.
- **Mixed SIGNals: Sign Language Production via a Mixture of Motion Primitives** — Ben Saunders et al., ICCV 2021. [paper](https://arxiv.org/abs/2107.11317) — Generates sign by chaining learned motion primitives for each gloss rather than regressing whole sequences.
- **Skeletal Graph Self-Attention: Embedding a Skeleton Inductive Bias into Sign Language Production** — Ben Saunders et al., arXiv 2021. [paper](https://arxiv.org/abs/2112.05277) — Injects skeleton-graph structure into self-attention for sign pose generation.
- **Changing the Representation: Examining Language Representation for Neural Sign Language Production** — Harry Walsh et al., SLTAT 2022. [paper](https://arxiv.org/abs/2210.06312) — Compares text, gloss and HamNoSys inputs for neural SLP.
- **Ham2Pose: Animating Sign Language Notation into Pose Sequences** — Rotem Shalev-Arkushin et al., CVPR 2023. [paper](https://arxiv.org/abs/2211.13613) — Transformer that animates HamNoSys notation into pose sequences and proposes a DTW-based pose evaluation metric.
- **Non-Autoregressive Sign Language Production via Knowledge Distillation** — Eui Jun Hwang et al., arXiv 2022. [paper](https://arxiv.org/abs/2208.06183) — Distils an autoregressive SLP teacher into a faster non-autoregressive student.
- **Sign Language Production with Latent Motion Transformer** — Pan Xie et al., WACV 2024. [paper](https://arxiv.org/abs/2312.12917) — Two-stage latent-motion pipeline that learns discrete motion codes before text-conditioned generation.
- **Sign Stitching: A Novel Approach to Sign Language Production** — Harry Walsh et al., BMVC 2024. [paper](https://arxiv.org/abs/2405.07663) — Builds sentences by stitching dictionary sign clips with a learned transition/smoothing model.
- **A Data-Driven Representation for Sign Language Production** — Harry Walsh et al., FG 2024 (IEEE Automatic Face and Gesture Recognition). [paper](https://arxiv.org/abs/2404.11499) — Learns a codebook-based sign representation to ease the pose-space generation problem.
- **Linguistics-Vision Monotonic Consistent Network for Sign Language Production** — Xu Wang et al., ICASSP 2025. [paper](https://arxiv.org/abs/2412.16944) — Enforces monotonic text-to-sign alignment during pose generation.
- **Disentangle and Regularize: Sign Language Production with Articulator-Based Disentanglement and Channel-Aware Regularization** — Sumeyye Meryem Tasyurek et al., arXiv 2025. [paper](https://arxiv.org/abs/2504.06610) — Gloss-free transformer (DARSLP) that treats articulators separately; third in the SLRTP 2025 challenge.

## Gloss-free / discrete-token production

- **Autoregressive Sign Language Production: A Gloss-Free Approach with Discrete Representations** — Eui Jun Hwang et al., arXiv 2023. [paper](https://arxiv.org/abs/2309.12179) — Autoregressive text-to-VQ-token SLP without gloss supervision.
- **A Spatio-Temporal Representation Learning as an Alternative to Traditional Glosses in Sign Language Translation and Production** — Eui Jun Hwang et al., WACV 2025. [paper](https://arxiv.org/abs/2407.02854) — Replaces glosses with learned spatio-temporal sign representations for both SLT and SLP.
- **T2S-GPT: Dynamic Vector Quantization for Autoregressive Sign Language Production from Text** — Aoxiong Yin et al., ACL 2024. [paper](https://arxiv.org/abs/2406.07119) — Dynamic-length vector quantisation with a GPT-style autoregressive text-to-sign model.
- **MS2SL: Multimodal Spoken Data-Driven Continuous Sign Language Production** — Jian Ma et al., ACL 2024 Findings. [paper](https://arxiv.org/abs/2407.12842) [project](https://hechang25.github.io/MS2SL) — Generates sign from text or speech with a shared multimodal conditioning scheme.
- **M3T: Discrete Multi-Modal Motion Tokens for Sign Language Production** — Alexandre Symeonidis-Herzig et al., BMVC 2026. [paper](https://arxiv.org/abs/2603.23617) — Tokenises body, hand and face motion jointly for token-based SLP.
- **SignRR: Retrieve and Refine Real Motion for Sign Language Production** — Fidel Omar Tito Cruz et al., BMVC 2026. [paper](https://arxiv.org/abs/2608.28568) — Retrieves real sign motion and refines it to the target sentence.
- **Teach Me Sign: Stepwise Prompting LLM for Sign Language Production** — Zhaoyi An et al., ICIP 2025. [paper](https://arxiv.org/abs/2507.10972) — Uses stepwise LLM prompting to supply auxiliary linguistic information to an SLP generator.

## Diffusion, flow matching and LLM-based production

- **G2P-DDM: Generating Sign Pose Sequence from Gloss Sequence with Discrete Diffusion Model** — Pan Xie et al., AAAI 2024. [paper](https://arxiv.org/abs/2208.09141) — Discrete diffusion over VQ pose tokens for gloss-to-pose generation.
- **SignDiff: Diffusion Model for American Sign Language Production** — Sen Fang et al., arXiv 2023. [paper](https://arxiv.org/abs/2308.16082) [project](https://signdiff.github.io) — Dual-condition diffusion for skeleton-to-sign pose and video generation.
- **SignLLM: Sign Language Production Large Language Models** — Sen Fang et al., arXiv 2024. [paper](https://arxiv.org/abs/2405.10718) [project](https://signllm.github.io) — Multilingual text-to-sign LLM trained on the Prompt2Sign dataset covering eight sign languages.
- **Sign-IDD: Iconicity Disentangled Diffusion for Sign Language Production** — Shengeng Tang et al., AAAI 2025. [paper](https://arxiv.org/abs/2412.13609) — Diffusion model with iconicity disentanglement of joint features and bone-constraint losses.
- **Text-Driven Diffusion Model for Sign Language Production** — Jiayi He et al., arXiv 2025. [paper](https://arxiv.org/abs/2503.15914) — Text-conditioned diffusion for gloss-free sign pose production.
- **Motion is the Choreographer: Learning Latent Pose Dynamics for Seamless Sign Language Generation** — Jiayi He et al., arXiv 2025. [paper](https://arxiv.org/abs/2508.04049) — Pose-centric pipeline separating motion from signer identity for sign video generation.
- **Text2Sign Diffusion: A Generative Approach for Gloss-Free Sign Language Production** — Liqian Feng et al., arXiv 2025. [paper](https://arxiv.org/abs/2509.10845) — Non-autoregressive latent diffusion from spoken text to sign sequences, evaluated on PHOENIX14T and How2Sign.
- **Hybrid Autoregressive-Diffusion Model for Real-Time Sign Language Production** — Maoxiao Ye et al., ACL 2026. [paper](https://arxiv.org/abs/2507.09105) — Combines causal autoregressive generation with flow-based diffusion refinement for low-latency streaming SLP.
- **Signs as Tokens: A Retrieval-Enhanced Multilingual Sign Language Generator** — Ronglai Zuo et al., ICCV 2025. [paper](https://arxiv.org/abs/2411.17799) — Tokenises sign into a language-model-compatible vocabulary with retrieval-enhanced decoding for multilingual generation.
- **MaDiS: Taming Masked Diffusion Language Models for Sign Language Generation** — Ronglai Zuo et al., arXiv 2026. [paper](https://arxiv.org/abs/2601.19577) — Masked diffusion language model over sign tokens for generation.
- **SEEL: Towards End-to-End 3D Sign Generation with Language Models** — Ronglai Zuo et al., arXiv 2026. [paper](https://arxiv.org/abs/2611.33588) — Language-model-based text-to-3D sign generation.
- **Stable Signer: Hierarchical Sign Language Generative Model** — Sen Fang et al., arXiv 2025. [paper](https://arxiv.org/abs/2512.04048) [project](https://stablesigner.github.io) — Hierarchical text-to-sign-video generative model.
- **SignSparK: Efficient Multilingual Sign Language Production via Sparse Keyframe Learning** — Jianhe Low et al., ECCV 2026. [paper](https://arxiv.org/abs/2603.10446) — Generates sign from sparse keyframes for efficient multilingual production.
- **BLANC: Adaptive Temporal Scheduling for Sign Language Production** — Youngmin Kim et al., arXiv 2026. [paper](https://arxiv.org/abs/2610.24109) — Adaptive temporal scheduling for sign pose generation.
- **SignFML: Gloss-Free Sign Language Production via Multi-Scale Latent Flow Matching** — Kieu T. T. Vo et al., BMVC 2026. [paper](https://arxiv.org/abs/2612.11238) — Flow matching in a multi-scale latent space for gloss-free SLP.
- **MV-Sign: Multi-View 3D Motion Integration and Enhanced Text-to-Motion Conditioning for Sign Language Production** — Singyu Muk et al., WACV 2027. [paper](https://arxiv.org/abs/2611.07811) — Uses multi-view 3D motion integration and stronger text conditioning for SLP.

## 3D avatars, signer appearance and video synthesis

- **Neural Sign Actors: A diffusion model for 3D sign language production from text** — Vasileios Baltatzis et al., CVPR 2024. [paper](https://arxiv.org/abs/2312.02702) [project](https://baltatzisv.github.io/neural-sign-actors/) — Diffusion model producing SMPL-X 3D sign avatars from text.
- **Everybody Sign Now: Translating Spoken Language to Photo Realistic Sign Language Video** — Ben Saunders et al., arXiv 2020. [paper](https://arxiv.org/abs/2011.09846) — First pipeline from spoken text to photo-realistic signer video via skeleton generation and a GAN renderer.
- **Signing at Scale: Learning to Co-Articulate Signs for Large-Scale Photo-Realistic Sign Language Production** — Ben Saunders et al., arXiv 2022. [paper](https://arxiv.org/abs/2203.15354) — Learns continuous co-articulation between sign dictionary entries and renders photo-realistic video.
- **Neural Sign Reenactor: Deep Photorealistic Sign Language Retargeting** — Christina O. Tze et al., CVPR 2023 Workshop (AI4CC). [paper](https://arxiv.org/abs/2209.01470) — Retargets a signer's motion onto another identity with a neural renderer.
- **SignGen: End-to-End Sign Language Video Generation with Latent Diffusion** — Fan Qi et al., ECCV 2024. [paper](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6988_ECCV_2024_paper.php) — Latent diffusion with motion-aware attention that generates sign video end to end from text (ECVA page; no arXiv version found).
- **DiffSign: AI-Assisted Generation of Customizable Sign Language Videos With Enhanced Realism** — Sudha Krishnamurthy et al., ECCV 2024 Workshop (ACVR). [paper](https://arxiv.org/abs/2412.03878) — Diffusion-based generation of customisable signer videos from sign pose sequences.
- **Advanced Sign Language Video Generation with Compressed and Quantized Multi-Condition Tokenization (SignViP)** — Cong Wang et al., arXiv 2025. [paper](https://arxiv.org/abs/2506.15980) [code](https://github.com/umnooob/signvip) — Multi-condition discrete tokens (fine pose, 3D hands) bridging text-to-pose and a sign video diffusion model.
- **Diverse Signer Avatars with Manual and Non-Manual Feature Modelling for Sign Language Production** — Mohamed Ilyes Lakhal et al., arXiv 2025. [paper](https://arxiv.org/abs/2508.15988) — Generates diverse signer avatars with explicit manual and non-manual features.
- **Diversity-Aware Sign Language Production through a Pose Encoding Variational Autoencoder** — Mohamed Ilyes Lakhal et al., arXiv 2024. [paper](https://arxiv.org/abs/2405.10423) — Pose-encoding VAE that adds diversity to generated sign output.
- **LLM Is a Good Conditioner: End-to-End Sign Language Video Generation with VQ-Diffusion** — Xiao Liu et al., NeurIPS 2026. [paper](https://neurips.cc/virtual/2026/poster/148951) — Uses an LLM as conditioner for VQ-diffusion sign video generation (NeurIPS poster page; no arXiv link found).
- **Tamaththul3D: High-Fidelity 3D Saudi Sign Language Avatars from Monocular Video** — Eyad Alghamdi et al., arXiv 2026. [paper](https://arxiv.org/abs/2605.05367) — Builds high-fidelity 3D Saudi Sign Language avatars from monocular video.
- **Evaluation of a Sign Language Avatar on Comprehensibility, User Experience & Acceptability** — Fenya Wasserroth et al., arXiv 2025. [paper](https://arxiv.org/abs/2508.05358) — User study assessing how well Deaf users understand and accept a sign language avatar.

## Evaluation of production

- **SiLVERScore: Semantically-Aware Embeddings for Sign Language Generation Evaluation** — Saki Imai et al., RANLP 2025. [paper](https://arxiv.org/abs/2509.03791) — Embedding-based metric scoring generated sign directly in a joint sign-text space instead of via back-translation.
- **Meaningful Pose-Based Sign Language Evaluation** — Zifan Jiang et al., WMT 2025. [paper](https://arxiv.org/abs/2510.07453) — Compares keypoint, embedding and back-translation metrics for pose-based sign evaluation.
- **BackTranslation2.0 -- A Linguistically Motivated Metric to Assess Sign Language Production** — Oliver Cory et al., ECCV 2026. [paper](https://arxiv.org/abs/2606.28673) — Linguistically grounded alternative to naive back-translation that correlates with human judgements.
- **The Impact of VAE Design on Latent Pose Representations for Diffusion-based Sign Language Production** — Guilhem Fauré et al., CVPR 2026 Workshop (GenSign). [paper](https://arxiv.org/abs/2606.22959) — Studies how VAE design choices affect latent-pose diffusion SLP.
- **Conditional Collapse in Sign Language Production: A Diagnostic and a Coverage Argument** — Rui Hong et al., arXiv 2026. [paper](https://arxiv.org/abs/2606.01643) — Diagnoses conditioning collapse in SLP models and its effect on evaluation.

## Datasets for production

- **How2Sign: A Large-scale Multimodal Dataset for Continuous American Sign Language** — Amanda Duarte et al., CVPR 2021. [paper](https://arxiv.org/abs/2008.08143) — Multimodal ASL dataset (video, depth, pose, speech, translations) widely used for ASL production.
- **SignAvatars: A Large-scale 3D Sign Language Holistic Motion Dataset and Benchmark** — Zhengdi Yu et al., ECCV 2024. [paper](https://arxiv.org/abs/2310.20436) [project](https://signavatars.github.io) — 3D SMPL-X holistic sign motion dataset with a 3D sign production benchmark.
- **SignVerse-2M: A Two-Million-Clip Pose-Native Universe of 55+ Sign Languages** — Sen Fang et al., arXiv 2026. [paper](https://arxiv.org/abs/2605.01720) — Two-million-clip pose dataset across 55+ sign languages for generation.

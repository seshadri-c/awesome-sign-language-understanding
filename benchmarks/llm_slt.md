# Language-model-based SLT systems

Systems that connect a visual encoder to a pretrained language model. BLEU-4 per dataset.

| System | Venue | Paper | Language model | Size | BLEU-4 |
|---|---|---|---|---|---|
| GFSLT-VLP (non-LLM reference) | ICCV 2023 | [arXiv](https://arxiv.org/abs/2307.14768) | None (non-LLM): 3-layer Transformer text decoder (hidden 1024) pretrained by masked-sentence reconstruction during VLP; a 12-layer mBART-initialised text encoder serves only as the VLP text tower | None | PHOENIX-2014T: 21.4, CSL-Daily: 11.0 |
| FLa-LLM | LREC-COLING 2024 | [arXiv](https://arxiv.org/abs/2403.12556) | mBART-large-cc25 (encoder-decoder; vocabulary trimmed to the training corpus) | 680M (as stated in the paper) | PHOENIX-2014T: 23.1, CSL-Daily: 14.2, How2Sign: 9.7 |
| LLaVA-SLT | arXiv 2024 | [arXiv](https://arxiv.org/abs/2412.16524) | Qwen2.5-Instruct for CSL (3B/7B/14B studied); LLaMA-3.1-8B-Instruct for PHOENIX-2014T | 14B (Qwen2.5, CSL-Daily headline; see notes); 8B (LLaMA-3.1, PHOENIX-2014T) | CSL-Daily: 20.4, PHOENIX-2014T: 23.4 |
| Sign2GPT | ICLR 2024 | [arXiv](https://arxiv.org/abs/2405.04164) | XGLM (multilingual GPT-style decoder) | 1.7B | PHOENIX-2014T: 22.5, CSL-Daily: 15.4 |
| SignLLM (Gong et al.) | CVPR 2024 | [arXiv](https://arxiv.org/abs/2404.00925) | LLaMA (LLaMA-7B, 16-bit) | 7B | PHOENIX-2014T: 23.4, CSL-Daily: 15.8 |
| DiffSLT | Pattern Recognition Letters 2025 | [arXiv](https://arxiv.org/abs/2411.17248) | mBART-Large-MMT (frozen encoder-decoder; the encoder embeds targets for the latent autoencoder, the decoder generates text) | 611M (Table E.1) | PHOENIX-2014T: 25.9, CSL-Daily: 21.9 |
| MMSLT | ICCV 2025 | [arXiv](https://arxiv.org/abs/2411.16789) | mBART-large-50-many-to-many-mmt (12-layer encoder used as multimodal encoder + 12-layer decoder) | ~615M (409.84M encoder + 204.71M decoder, supp. Table E.2) | PHOENIX-2014T: 25.7, CSL-Daily: 21.1 |
| SAGE | ICCV Workshops 2025 | [arXiv](https://arxiv.org/abs/2507.09266) | mBART-large-50 (encoder-decoder; vocabulary trimmed) | None | PHOENIX-2014T: 24.1 |
| SCOPE | AAAI 2025 | [arXiv](https://arxiv.org/abs/2409.01073) | Qwen2 | None | PHOENIX-2014T: 32.8, CSL-Daily: 32.1, SCOPE: 38.6 |
| SignAlignLM | Findings of ACL 2025 |  | LLaMA3-8B Chat (text-based); LLaVA1.5-7B (multimodal); LLaMA3-70B 4-bit only prompted for G2T; randomly initialised GPT-2 baseline | 8B (text model); 7B (video model) | PHOENIX-2014T: – |
| SpaMo | NAACL (main) 2025 | [arXiv](https://arxiv.org/abs/2408.10593) | Flan-T5-XL (PHOENIX-2014T, How2Sign); mT0-XL (CSL-Daily) | 3B (Flan-T5-XL); 3.5B (mT0-XL), as listed in Table 4 | PHOENIX-2014T: 24.3, CSL-Daily: 20.6, How2Sign: 10.1 |
| Uni-Sign | ICLR 2025 | [arXiv](https://arxiv.org/abs/2501.15187) | mT5-Base (encoder-decoder) | 582.4M (Table 12) | CSL-Daily: 26.4, How2Sign: 14.9, OpenASL: 23.1 |
| FEA-SLT | EMNLP (main) 2026 | [arXiv](https://arxiv.org/abs/2601.03549) | Flan-T5-XL (PHOENIX-2014T); mT5-XL (CSL-Daily) | 3.0B (Flan-T5-XL); 3.7B (mT5-XL) | PHOENIX-2014T: 26.4, CSL-Daily: 22.9 |
| LSLM (Large Sign Language Models) | WACV 2026 | [arXiv](https://arxiv.org/abs/2511.08535) | Llama-3.2-3B-Instruct (Qwen2.5-3B-Instruct ablation) | 3B | SignAvatars-ASL (How2Sign 3D, custom split): 1.6 |
| RVLF | CVPR Findings 2026 | [arXiv](https://arxiv.org/abs/2512.07273) | Qwen3-8B (decoder-only) | 8B | CSL-Daily: 26.7, PHOENIX-2014T: 27.9, How2Sign: 14.3, OpenASL: 22.8 |
| SignBind-LLM | ECCV 2026 | [arXiv](https://arxiv.org/abs/2509.00030) | Flan-T5-XL (encoder-decoder); Flan-T5-Base and Flan-T5-Large variants also reported | 3.0B (XL); 250M (Base), 780M (Large) | How2Sign: 23.1, BOBSL: 7.0 |
| SignDPO | arXiv 2026 | [arXiv](https://arxiv.org/abs/2604.18034) | mT5-base | None | CSL-Daily: 28.4, How2Sign: 15.6, OpenASL: 24.4 |
| SignThought (Think in Latent Thoughts) | ACL (main) 2026 | [arXiv](https://arxiv.org/abs/2604.15301) | None (no pretrained LM): 2-layer autoregressive Transformer decoder (d=256) trained from scratch | None | PHOENIX-2014T: 27.2, CSL-Daily: 23.9, How2Sign: 13.4, OpenASL: 19.6, LC-HKSLT: 21.1 |
| ViPo-MLLM | arXiv 2026 | [arXiv](https://arxiv.org/abs/2607.03657) | mT0-XL (bigscience) | None | PHOENIX-2014T: 27.1, CSL-Daily: 25.9 |

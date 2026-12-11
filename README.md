# Awesome Sign Language Understanding

A curated, verified list of resources for **sign language recognition, translation and production**: papers, datasets, benchmark numbers, tools and community links.

**Browse it as a searchable page: https://seshadri-c.github.io/awesome-sign-language-understanding/** (filter papers by topic, sort datasets, see leaderboards).

*Last updated: 11 December 2026.*

## What makes this list different

- **Benchmark numbers, not just links.** Leaderboards for isolated recognition (WLASL, MS-ASL), continuous recognition (PHOENIX-2014, 2014T, CSL-Daily), translation (PHOENIX-2014T, CSL-Daily, How2Sign, OpenASL) and language-model-based systems, with the input type and extra data for every row.
- **Checked links.** Every arXiv link was compared against the title on the arXiv page. Entries whose publisher blocked automated access are marked ⚠.
- **Indian Sign Language coverage.** ISL datasets, shared tasks and resources are listed together.
- **Production included.** Text-to-sign generation, avatars and evaluation have their own page.

## Contents

| Page | What is in it |
|---|---|
| [benchmarks/islr.md](benchmarks/islr.md) | WLASL and MS-ASL accuracy |
| [benchmarks/cslr.md](benchmarks/cslr.md) | PHOENIX-2014, 2014T and CSL-Daily word error rate |
| [benchmarks/slt.md](benchmarks/slt.md) | PHOENIX-2014T, CSL-Daily, How2Sign, OpenASL |
| [benchmarks/llm_slt.md](benchmarks/llm_slt.md) | Language-model-based translation systems |
| [papers.md](papers.md) | Every benchmarked method, by year |
| [papers_recent.md](papers_recent.md) | Recent recognition and translation work: pretraining, tokenizers, LLM-based, spotting, fingerspelling |
| [production.md](production.md) | Sign language production and generation |
| [datasets.md](datasets.md) | 41 datasets from the survey table plus 31 newer ones, with Indian Sign Language resources |
| [tools_and_resources.md](tools_and_resources.md) | Pose and sign libraries, metrics, annotation tools, shared tasks, notation systems |
| [community.md](community.md) | Surveys, ethics and Deaf-community-led work, linguistics background, labs, workshops |

![Task distinction](docs/figures/fig01_task_distinction.png)

## Notes on the numbers

Numbers are taken from the cited papers, or from a later paper that re-implemented the method (noted in the data). Training data, pretraining and gloss use differ between rows, so check the *Input* and *Extra data* columns before comparing. Machine-readable versions of the tables are in [data/](data/).

## Contributing

Open an issue or pull request with the title, authors, venue, a link and one factual sentence. For benchmark rows, include the table of the paper the number comes from. After editing `data/*.json`, run `python3 tools/build.py` and `python3 tools/build_site.py`.

## Licence

[CC0 1.0](LICENSE): public domain dedication. Use it however you like.

## Citation

A citation entry will be added when the accompanying survey is published.

**English** | [简体中文](README.zh-CN.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23488465.svg)](https://doi.org/10.5281/zenodo.23488465)

# Fitting the Practice: A Data Methodology for Frontier Model Training

**Yugui Yu** (YYG Strategy Lab)

A paper of the [human-referential fitting theory](https://github.com/yuyuguilab/practice-fitting-theory) program. The stock has a wall; the flow does not — **and the flow requires a stack**: fourteen protocol components across a data stack (collection → cleaning → absorption, with a governance band spanning all stages), organized into three lines, that turn human practice into a trainable data supply.

This is the engineering companion to the **human-referential fitting theory of AGI** (AGI 人本拟合论, [concept DOI 10.5281/zenodo.23391808](https://doi.org/10.5281/zenodo.23391808)). The division of labor: the theory answers *what* is fitted — human practice, not works; this paper answers *how* — the pipeline that turns practice into a trainable data supply.

## The readiness audit in numbers

Eight 2026 flagship pipelines (DeepSeek-V4.1-Flash, MiMo-V2.6, GLM-5, Kimi K3, Qwen3-Coder-Next, GPT-6 Sol/Luna, Claude Opus 5.5, Grok V9-Medium), scored 0–3 on disclosed instantiation of each component, every scored cell carrying a verbatim quote and locator:

- **33 / 112** total (mean level 0.295); 89 cells (79.5%) are zero, 14 are at level 1, 8 at level 2, and one at level 3
- Three lines separate: **production 0.411 > governance 0.292 > distribution 0.094**
- Four components absent from all eight disclosures: typed space (C1), coverage monitor (C2), coverage dashboard (C4), provenance stratification (C10)
- The matrix's only level-3 cell: MiMo-V2.6's pseudo-failure discrimination (C8)
- Closest pipeline to the methodology: DeepSeek-V4.1-Flash (7 points, mean 0.500)

## The fourteen components

**Distribution = typed full-spectrum coverage (C1–C4):** typed space definition · coverage monitor · coverage-driven collection · coverage dashboard.
**Production = perpetual collection (C5–C11):** production telemetry · organized failure submission · three-part failure records · pseudo-failure discrimination · domain-conditioned mixing · provenance stratification · three-tier absorption.
**Governance = pluralistic aggregation (C12–C14):** aggregation mechanisms · verifier institutionalization · consent and the feasible set.

Each component carries an operational definition, a protocol, failure modes for the five components whose failure is least obvious, and an instantiation survey kept explicitly separate from the normative specification.

## Build

```bash
tectonic paper_zh.tex   # Chinese edition
tectonic paper.tex      # English edition
```

Requires [tectonic](https://tectonic-typesetting.dev/). The first run downloads the CTAN bundle over the network; later builds work offline with `tectonic --only-cached`.

## Contents

| Path | Contents |
|---|---|
| `paper.pdf` / `paper_zh.pdf` | English and Chinese manuscripts (LaTeX sources included) |
| `analysis/codebook.md` | The codebook (version 1.1): construct, corpus rules, 0–3 scale, boundary rules, search procedure, the reliability sub-protocol as planned and as executed, the adjudication criteria, and the change log |
| `analysis/matrix_cells.csv` | The full 8×14 audit matrix: 112 cells with level, confidence grade, boundary rule, verbatim quote, locator, source document, and access date (2026-10-16); the 89 zero cells retain their search traces. Levels are the adjudicated ones |
| `analysis/quotes.json` | Verbatim English quotes with locators for all scored cells |
| `analysis/coding_data.py` | Rebuilds the matrix, Tables 1–4, the sensitivity analysis, and both figures |
| `analysis/kappa_recoding_v1.json` | Round 1: the pre-registered blind re-coding of a 20% sample (23 cells), with both codings and the result |
| `analysis/kappa_recoding_v2.json` | Round 2: the supplementary blind re-coding of all 23 scored cells by two further coders, with the design fixed in advance, the adjudication criteria, the adjudication, and the original levels |
| `analysis/kappa_recoding_v2_prompt.txt` | The complete prompt given to the two blind coders of round 2 |
| `analysis/kappa_recode_compute.py` | Recomputes raw agreement, Cohen's kappa, and bootstrap intervals for both rounds |
| `analysis/number_citations.py` | Reference renumbering utilities |
| `figures/` | Fig. 1 (the data stack) and Fig. 2 (the readiness heatmap), as vector PDF and 300 dpi PNG |

## Reproduce

```bash
python3 analysis/coding_data.py            # matrix, tables, figures
python3 -I analysis/kappa_recode_compute.py  # agreement statistics of both rounds
```

The audit was coded by a single coder, an AI coding agent working under the author's supervision, against a frozen codebook. Two blind re-coding rounds followed, each run by newly started AI coding agents.

- **Round 1, pre-registered** (20% sample, 23 cells, 2026-11-06): raw agreement 0.913 (21/23), Cohen's κ = 0.716 (pre-registered threshold 0.70, met), quadratic-weighted κ = 0.882.
- **Round 2, supplementary** (all 23 scored cells, 2026-12-10): neither coder reached the threshold on the 19 cells that are not calibration anchors (κ = 0.120 and 0.329). The ten disputed cells were adjudicated by two further blind readers, who agreed on all ten; five levels were revised and the matrix total rose from 32 to 33.

The levels of 2026-10-16 are kept in `analysis/kappa_recoding_v2.json`. All coded claims trace to verbatim quotes in `matrix_cells.csv`.

## Cite

Yugui Yu. *Fitting the Practice: A Data Methodology for Frontier Model Training*. Zenodo, v1.2.0. doi:[10.5281/zenodo.23488465](https://doi.org/10.5281/zenodo.23488465) (concept DOI; resolves to the latest version).

```bibtex
@article{yu2026methodology,
  author  = {Yugui Yu},
  title   = {Fitting the Practice: A Data Methodology for Frontier Model Training},
  journal = {Zenodo},
  year    = {2026},
  version = {v1.2.0},
  doi     = {10.5281/zenodo.23488465},
  url     = {https://doi.org/10.5281/zenodo.23488465}
}
```

## Related in this program

- **The theory:** *Fitting the Practice, Not the Works: A Human-Referential Theory of AGI* ([10.5281/zenodo.23391808](https://doi.org/10.5281/zenodo.23391808), [GitHub](https://github.com/yuyuguilab/practice-fitting-theory))
- **The failure-data audit:** *Success Provides Direction, Failure Provides Precision* ([10.5281/zenodo.23355929](https://doi.org/10.5281/zenodo.23355929), [GitHub](https://github.com/yuyuguilab/failure-data-audit))

## License

Code in `analysis/` is licensed MIT (see [LICENSE](LICENSE)); the manuscript, figures, and coding data are licensed CC BY 4.0.

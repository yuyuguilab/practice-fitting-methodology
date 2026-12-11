# Disclosure-Instantiation Codebook

Codebook of the readiness audit in *Fitting the Practice: A Data Methodology for Frontier Model
Training*. Version 1.0 was frozen before coding began; the 112 cells were coded on 2026-10-16.
Version 1.1 (2026-12-10) adds the adjudication criteria (Section 9) and the change log (Section 10).
The scale, the boundary rules, and the coding rules are unchanged from version 1.0.

The working protocol was written in Chinese. This file is the English release. The translation that
the blind coders of the supplementary round saw is preserved verbatim in `kappa_recoding_v2_prompt.txt`.

## 1. Construct

The construct is **disclosed instantiation**. It measures what the documents say, not what the
developer does. "Not disclosed" never means "not implemented", and every statement of the audit is
worded as "not disclosed".

## 2. Corpus

Eight pipelines in two disclosure tiers. All documents were accessed on 2026-10-16.

| Tier | Pipeline | First-party document |
|---|---|---|
| A (technical reports) | DeepSeek-V4.1-Flash | technical report, arXiv:2609.19969 |
| A | MiMo-V2.6 | technical report, arXiv:2610.11959 |
| A | GLM-5 | technical report, arXiv:2602.15763 |
| A | Kimi K3 | technical report, arXiv:2607.24653 |
| A | Qwen3-Coder-Next | technical report, arXiv:2603.00729 |
| B (system cards and official announcements) | GPT-6 Sol/Luna | October system card |
| B | Claude Opus 5.5 | constitution and privacy disclosures |
| B | Grok V9-Medium | announcement posts |

Rules:

- **Inclusion.** A pipeline entered the corpus if a first-party technical report, system card,
  constitution, or official announcement could be read in full on the access date.
- **Exclusion.** One candidate pipeline whose relevant practice was known only from secondhand
  retellings was excluded; secondhand evidence supports no level (Section 5).
- **Data freeze.** Pipelines released after 2026-10-29 were not added.
- **Auxiliary documents.** An official document other than the row's main document may enter a cell,
  with the confidence grade of its own type.
- **One case is outside the matrix.** A frontier release that was shelved after internal safety
  tests is cited in the paper as a case outside the audit matrix and is not coded.

## 3. Scale (0–3, ordinal)

- **0 = no disclosure.** The document set was searched with the per-component vocabulary and read
  in full; no statement points to the component.
- **1 = mention.** The document acknowledges the component's phenomenon or importance and describes
  no mechanism. Calibration example: the GPT-6 Sol/Luna system card's "production hard cases and
  user-flagged failure conversations used for the evaluation set" is coded 1 on C5 and C6.
- **2 = component-level practice.** A concrete mechanism is described and can be pointed at with a
  quotation (who submits, how it is cleaned, how it returns to training), whatever its scale.
  Calibration example: section 5.1.1 of the DeepSeek-V4.1-Flash report describes a complete
  mechanism with no case count and is coded 2 on C6.
- **3 = institutionalized practice.** The mechanism plus at least one of the following in writing:
  a quantified scale; a dedicated platform's configuration figure; being written into a governance
  document; corroboration by third-party audit. Calibration candidate, decided at coding time:
  MiMo-V2.6 on C8, a mechanism with a written quantity, coded 3.

## 4. Boundary rules

- **R1a (evaluation only).** Data or mechanisms used only for evaluation, release gating, or
  behavioral disclosure, and not in the training pipeline, count as 1, however much text the
  document devotes to them.
- **R2a (no quantification).** A qualitative mechanism description without any quantification is
  capped at 2.
- **R3a (neighbor construct).** When the disclosure is about a neighbor construct, such as
  output-distribution diversity or evaluation coverage, the component is scored 0. If the document
  explicitly ties it to data practice, it is scored 1 with a note.

The research design states one threshold for a single component. For C7 the threshold of level 2 is
that the document describes how error type, root cause, and correction are recorded together and
return to training.

## 5. Coding rules

- **Quote required.** Every non-zero cell carries at least one verbatim English quote and a locator
  (a section number, or a URL with the access date). A cell without a quote is coded 0. Every zero
  cell keeps its search trace, so that the absence claim can be audited.
- **Confidence grades.** High: a quote from a first-party technical report, system card, or
  constitution. Medium: a quote from a first-party announcement, blog post, post, or web page, or
  from a third-party report. Low: a secondhand retelling.
- **Low evidence supports no level.** A cell with low evidence only is coded 0 with a note and is
  flagged for verification. It is also excluded from the sensitivity analysis, which reports the
  matrix with every medium-confidence cell set to 0 as well.
- **Conflicts.** When several pieces of evidence for one cell fall at different levels, the highest
  verified level is the main coding, the cell is flagged as multi-level, and the note records the
  lower-level evidence and the difference. When an announcement carries the higher level while the
  technical report is silent, the announced level is taken with the confidence grade of the
  announcement.
- **Freeze.** The component list, the scale, and the vocabularies were frozen before coding began.
  Any revision requires a versioned change log.

## 6. Search procedure

- **Group A, two passes.** The first pass searches the full text for a per-component vocabulary.
  The second pass reads every hit section closely, with the component's operational definition at
  hand, and pins the section number.
- **Group B, read in full.** System cards, constitutions, and posts are read in full rather than
  searched.
- **Date anchoring.** Every quote records its access date and the document version (the arXiv
  version number or the page's modification date).

Per-component vocabulary:

| Components | Terms |
|---|---|
| C1–C4 | data distribution, coverage, representativeness, diversity, mixture, stratif-, quota, long-tail, slice |
| C5 | user feedback, production traffic, real-world, implicit signal, telemetry, retry, edit, abandon |
| C6 | failure case, employee, dogfooding, internal, submission, bug bounty, hard case |
| C7 | error type, root cause, correction, revision, reflection, diagnostic, annotation |
| C8 | reward hacking, sanitiz-, decontamination, contamination, leak-, cache, red team, audit |
| C9 | synthetic, mix ratio, real data, collapse, curriculum |
| C10 | watermark, provenance, C2PA, AI-generated, source, origin |
| C11 | continual / continued pre-training, staleness, replay, memory, refresh, update |
| C12 | constitution, persona, aggregation, plural-, social choice, assembly |
| C13 | third-party, external audit, evaluation, regulator, disclosure, summary |
| C14 | consent, opt-out, license, privacy, deletion, forget-, retention |

## 7. Coder

Coding was performed by a single coder, an AI coding agent working under the author's supervision. The `coder` column of `matrix_cells.csv` carries the role label used at coding time, `statistical-analyst`.

## 8. Reliability sub-protocol

### 8.1 Calibration

Planned: five cells chosen for the largest expected variance, coded independently by a second coder
who follows only this codebook; a disagreement would revise the codebook and re-freeze it.

Executed: the single coder checked its own five pilot codings against the codebook's printed anchors.
No second coder took part, and no revision was triggered.

| Cell | Role | Level |
|---|---|---|
| DeepSeek-V4.1-Flash × C6 | anchor for level 2 (a complete mechanism, no quantification) | 2 |
| GPT-6 Sol/Luna × C5 | anchor for the evaluation-only boundary (R1a) | 1 |
| MiMo-V2.6 × C8 | candidate for level 3, confirmed | 3 |
| GLM-5 × C7 | left open in the protocol, resolved at level 1 | 1 |
| Grok V9-Medium × C5 | left open in the protocol, coded 2 at the time, adjudicated to 1 on 2026-12-10 | 1 |

### 8.2 Round 1: the pre-registered sample

Planned: a 20% sample of 23 cells, stratified by disclosure tier and by line; a blind re-coding in
which the second coder receives only cell coordinates and the document set; raw agreement and kappa
(unweighted and quadratic-weighted); target kappa of at least 0.70. If the target were missed, the
disputed cells would be adjudicated and the affected component columns re-checked.

Executed on 2026-11-06, by a newly started blind AI coding agent:

- The sample was stratified by line only (7 distribution, 11 production, 5 governance cells).
- The coder was shown the recorded quotes and, for zero cells, the search traces, instead of
  searching the documents.
- Raw agreement 0.913 (21/23); unweighted kappa 0.716, bootstrap 95% interval [0.465, 1.000];
  quadratic-weighted kappa 0.882. The threshold was met.
- 19 of the 23 sampled cells were zero cells. Agreement on the four scored cells was 2/4, and the
  matrix's only level-3 cell was not in the sample.
- Against the adjudicated matrix of Section 10 the round-1 coder agrees on 22/23. Its dissent on
  MiMo-V2.6 × C7 is the level the adjudication adopted.

Record: `kappa_recoding_v1.json`.

### 8.3 Round 2: every scored cell

Because round 1 covered few scored cells, a supplementary round re-coded all 23 scored cells. Its
design was fixed in writing before execution (`kappa_recoding_v2.json`, `design_fixed_in_advance`):

- **Coders.** Two further blind AI coding agents, each newly started. Each saw only the frozen
  codebook and, per cell, an evidence packet (document type, locator, and the recorded quotes). The
  original level, confidence grade, boundary rule, and coding notes were removed. Both results are
  reported.
- **Limit of the design.** The coders judge the coding decision given the recorded evidence. The
  search of the source documents is not done again.
- **Anchors.** Four cells have their reference levels printed in this codebook: DeepSeek-V4.1-Flash
  × C6, GPT-6 Sol/Luna × C5, GPT-6 Sol/Luna × C6, and MiMo-V2.6 × C8. Every statistic is therefore
  reported on all 23 cells and on the 19 cells that are not anchors.
- **Threshold.** Unweighted kappa of at least 0.70 on the 19 non-anchor cells, for each coder
  against the original coding.
- **Decision rule.** The original codings stand only if both coders reach the threshold. Otherwise
  every disputed cell of a coder below the threshold is adjudicated by re-reading the source
  passage.

Executed on 2026-12-10. Neither coder met the threshold.

| Comparison | Cells | Agreement | Unweighted kappa | 95% interval |
|---|---|---|---|---|
| coder_a against the original | 23 | 13/23 | 0.288 | [−0.042, 0.589] |
| coder_b against the original | 23 | 17/23 | 0.489 | [0.088, 0.811] |
| coder_a against coder_b | 23 | 19/23 | 0.713 | [0.467, 0.924] |
| coder_a against the original | 19 non-anchor | 9/19 | 0.120 | [−0.215, 0.447] |
| coder_b against the original | 19 non-anchor | 13/19 | 0.329 | [−0.118, 0.732] |
| coder_a against coder_b | 19 non-anchor | 15/19 | 0.642 | [0.374, 0.899] |

Intervals are bootstrap percentile intervals of the unweighted kappa (20,000 resamples). All ten
disputed cells were one-step disagreements: seven turned on whether a disclosure that covers part of
a definition is a mention or a mechanism, and three on whether a near-construct mention should be
zero. No level-2 or level-3 cell was read as zero.

## 9. Adjudication (added in version 1.1)

**Procedure.** Each disputed cell was read by two further readers, each newly started and working
without tools. A reader received the criteria below, the codebook, the component's operational
definition and protocol paragraph, and the source passage around the recorded quotes. It was not
told the pipeline's other cells or any previous coding. Where the two readers agree, their level is
the adjudicated level. Had they differed, the lower level would have been adopted and the cell
reported as unresolved. They agreed on all ten cells.

**Origin of the criteria.** The criteria were written after the two blind codings were known, because
the decision rule makes adjudication conditional on them, and before any disputed cell's source
passage was re-read. They restate the frozen text: the scale, the boundary rules of version 1.0, and
the C7 threshold of the research design. This order is a limit of the adjudication, and the paper
states it among its limits.

**Criteria.**

- **A1.** Level 2 requires that a mechanism of the component be described: the passage says how
  something is done (who submits, how it is cleaned, how it returns to training), not merely that the
  component's object is used or matters. A statement that a data source, document, or data type is
  used in training, with no description of its capture, processing, or return path, describes no
  mechanism and is level 1.
- **A2.** Where the design states a threshold for a component, it binds. For C7 the threshold of
  level 2 is that the document describes how error type, root cause, and correction are recorded
  together and return to training; a record missing a named part is level 1.
- **A3.** R2a is a cap, not a ground: it limits a described mechanism to level 2 and cannot by itself
  raise a statement to level 2.
- **A4.** R3a is applied as written: a near-construct scores 0; a near-construct that the document
  explicitly ties to data practice scores 1 with a note.
- **A5.** R1a is applied as written: data or mechanisms used only for evaluation, release gating, or
  behavioral disclosure score 1.
- **A6.** For C13 a third party's own publication is not the developer's disclosure of a mechanism;
  it supports level 2 only when the developer's own arrangement (authorization, incorporation into
  its process) is disclosed.
- **A7.** For an operational definition with several parts and no stated threshold, the disclosed
  part earns 2 when it is the operation the component's name and protocol are about, and 1 when the
  disclosure shows only an adjacent practice.

## 10. Change log

Five cells changed on 2026-12-10. `matrix_cells.csv` holds the adjudicated levels; the levels of
2026-10-16 remain in `kappa_recoding_v2.json` under `levels.original`, and each changed cell's note
records the change and the criterion.

| Cell | Pipeline × component | 2026-10-16 | Adjudicated | Criterion | Reason |
|---|---|---|---|---|---|
| GROKV9-C5 | Grok V9-Medium × C5 | 2 | 1 | A1 | The posts name a data source added in supplementary training and describe no capture, de-identification, composition, or return path. |
| OPUS55-C12 | Claude Opus 5.5 × C12 | 2 | 1 | A1 | The constitution is said to be used in training; no aggregation rule, operator, or connection point is described. |
| KIMIK3-C3 | Kimi K3 × C3 | 1 | 2 | A7, R2a | Concept nodes of a knowledge graph guide the retrieval of source material for underrepresented knowledge, which is coverage-driven acquisition. Nothing is quantified. |
| MIMO26-C7 | MiMo-V2.6 × C7 | 1 | 2 | A2, R2a | Error, reflection on the faulty reasoning, and correction are recorded in one training example that enters mid-training. No case count is given. |
| QWNCN-C9 | Qwen3-Coder-Next × C9 | 1 | 2 | A7, R2a | A written mixing rule states one rate for the whole corpus, which is the injection rate as a design parameter. Per-domain floors are not disclosed. |

Five disputed cells kept their level: GLM-5 × C7 (A2), GPT-6 Sol/Luna × C14 (A1, R3a),
MiMo-V2.6 × C13 (A6), Qwen3-Coder-Next × C3 (A4, R3a), and Qwen3-Coder-Next × C7 (A2).

Consequences for the matrix:

- The total rises from 32 to 33 points (mean level 0.295 on 112 cells).
- The level distribution becomes 89 / 14 / 8 / 1 for levels 0 / 1 / 2 / 3.
- Three-part failure records (C7) reach level 2 at one pipeline; no cell of C7 reaches level 3.
- Against the adjudicated matrix the two blind coders agree on 18/23 and 22/23.

Zero cells were not searched again in the supplementary round. Their status rests on the main pass
and its blind check of the search traces.

## 11. Files

| File | Content |
|---|---|
| `codebook.md` | this file |
| `matrix_cells.csv` | the 112 cells with level, confidence, boundary rule, locator, and notes (adjudicated levels) |
| `quotes.json` | the verbatim quotes of every non-zero cell |
| `kappa_recoding_v1.json` | round 1: sample, coder levels, result |
| `kappa_recoding_v2.json` | round 2: design fixed in advance, evidence order, both coders' levels, results, adjudication criteria and decisions |
| `kappa_recoding_v2_prompt.txt` | the complete prompt given to the two blind coders |
| `kappa_recode_compute.py` | recomputes every agreement statistic of both rounds |
| `coding_data.py` | rebuilds the matrix, the tables, the sensitivity analysis, and the figures |

Reproduce the statistics from the repository root:

```
python3 analysis/coding_data.py
python3 -I analysis/kappa_recode_compute.py
```

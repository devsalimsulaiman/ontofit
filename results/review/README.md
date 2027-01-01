# Reviewer adjudication of the SEPON audit

`SEPON_review_ratings.csv` holds one row for each of the 245 reference concepts (55 Sepsis-3 with SOFA-2, 78 MIMIC-Sepsis, 112 SSC 2026) and the verdicts behind the paper's adjudicated figures. `summary.json` is the output of `python scripts/review_summary.py`, which recomputes coverage and Cohen's kappa from the CSV.

Columns:

| Column | Meaning |
|---|---|
| `tool_tier`, `tool_class` | What ontofit proposed (from `results/SEPON_owl`). Related-tier proposals were shown to reviewers but do not count as lexical coverage. |
| `reviewer_a` | Reviewer A's independent first-pass verdict. |
| `reviewer_b_first_pass` | Reviewer B's independent first-pass verdict as returned. |
| `reviewer_b_protocol` | The same verdict in protocol terms. Where the tool proposed nothing, a free-text "correct" meant "No match, correctly" (rule confirmed by Reviewer B). Blank where the first-pass verdict did not fit the protocol. |
| `reviewer_b_recheck` | Reviewer B's verdict on the 75 rows re-rated after the instructions were clarified. The re-check sheet showed a label-and-synonym search of SEPON but not Reviewer A's verdicts. |
| `consensus` | Verdict agreed by both reviewers for the 56 rows they disagreed on. |
| `final_verdict`, `final_sepon_class`, `covered` | The adjudicated verdict used in the paper. `covered` is true for "Correct" and "Missed: SEPON has it". |
| `notes` | Mapping and later joint settlements (three rows). |

Verdicts: Correct; Broader or narrower; Wrong; No match, correctly; Missed: SEPON has it.

Agreement is computed on first-pass ratings only: kappa 0.25 on the 113 rows where the tool proposed a class (the main, fully independent figure) and 0.50 on 170 first-pass ratings overall. Re-rated rows are excluded from kappa. Reviewers' free-text notes and the working spreadsheets are not included; the reviewers are named in the paper.

## Statistics (`stats.json`)

`python scripts/review_stats.py results/review/stats.json` recomputes, from the ratings table and
`results/editions/edition_mapping.csv`: Cohen's kappa with a bootstrap 95% CI (2,000 resamples,
seed 20261228), PABAK and Gwet's AC1, raw agreement, the Reviewer A by Reviewer B confusion matrices,
coverage with Wilson 95% CIs, a sensitivity analysis that counts "broader or narrower" as covered,
the matcher's precision by tier against the final verdicts, and the earlier-edition (SOFA 1996,
SSC 2021) coverage, with rows still being rated shown as a range.

`round2_ratings.csv`: the nine rows rated separately by both reviewers in round 2 (eight SSC 2021 concepts with no counterpart in the rated sets, and MIMIC-Sepsis total protein). Eight agreed; SSC-41 oxygen therapy was settled jointly as "No match, correctly" (Reviewer A had first chosen "Missed" with the broader class Therapy; both original ratings are kept). Reviewers' free-text notes are not included.

## Subclass-link sample

`isa_sample_ratings.csv` holds 100 SEPON subclass links drawn at random (seed 20261229, `scripts/make_isa_sheets.py`) from the 2,306 links between named classes. `reviewer_a` and `reviewer_b` are the two reviewers' independent verdicts (Valid is a, Not is a, Unsure); `joint_verdict` is the verdict both agreed (equal to the independent verdicts where they matched, settled together where they differed). Free-text notes are not included. `python scripts/isa_stats.py isa_stats.json` recomputes `isa_stats.json`.

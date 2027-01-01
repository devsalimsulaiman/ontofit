# Changelog

## 0.1.2 (2026-12-31)

- Agreement statistics: PABAK and Gwet's AC1 on the tool-proposed matches now use the four categories that can occur when the tool proposed a class (all except "No match, correctly"); first-pass figures keep all five. Each result records its number of categories. Overall PABAK 0.65 -> 0.62, AC1 0.69 -> 0.68; kappa unchanged (0.25).
- `scripts/hermit_check.py` runs HermiT on the OWL/XML file itself after repairing the malformed ":NNNNN" IRIs by text edit, checks with py-horned-owl that the axioms are preserved (12,940 axioms, 1,908 classes, 578 individuals, both Related_Gene_Is assertions), and tests each assertion on its own; the earlier Owlready2/rdflib route is kept as a cross-check. Log: `results/SEPON_owl/hermit_check.txt`.
- Subclass-link sample: `results/review/isa_sample_ratings.csv` (100 links drawn at random, seed 20261229, from the 2,306 subclass links between named classes; both reviewers' independent verdicts and the joint verdicts) and `scripts/isa_stats.py` -> `results/review/isa_stats.json` (share not "is a", Wilson CI, agreement); run by `scripts/reproduce.py`.
- New `scripts/kgx_label_counts.py` and `results/compare/kgx_label_synonym_counts.csv`: labels and synonyms in each KG-BioPortal build used for the peer comparison (none carries synonyms, so the comparison is label-only).

## 0.1.1 (2026-12-30)

- Checksums of reference lists and metadata are computed with line endings normalised, so a Windows checkout records the same values as the release; `.gitattributes` keeps text files LF in every checkout.
- `scripts/reproduce.py` also regenerates `results/review/summary.json` and Fig. 2 (`scripts/make_fig2.py`, optional `matplotlib`), and works with `--out` to a new folder.
- `results/review/summary.json` regenerated after round 2 (MIMIC-Sepsis: 41 of 78 covered after review).
- App: the paper's terms (Present (tool), Suitable after review) and list order; for SEPON V1.0.0, recognised by content, the reviewed figures with 95% CIs; shows whether the OWL file or KGX build was used; "Running the audit" panel; reorganised side menu.
- Citation file points to the all-versions DOI (10.5281/zenodo.25766034).

## 0.1.0 (2026-12-30)

First release, archived at doi:10.5281/zenodo.25766035.

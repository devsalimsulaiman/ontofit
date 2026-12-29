# Changelog

## 0.1.1 (2026-12-30)

- Checksums of reference lists and metadata are computed with line endings normalised, so a Windows checkout records the same values as the release; `.gitattributes` keeps text files LF in every checkout.
- `scripts/reproduce.py` also regenerates `results/review/summary.json` and Fig. 2 (`scripts/make_fig2.py`, optional `matplotlib`), and works with `--out` to a new folder.
- `results/review/summary.json` regenerated after round 2 (MIMIC-Sepsis: 41 of 78 covered after review).
- App: the paper's terms (Present (tool), Suitable after review) and list order; for SEPON V1.0.0, recognised by content, the reviewed figures with 95% CIs; shows whether the OWL file or KGX build was used; "Running the audit" panel; reorganised side menu.
- Citation file points to the all-versions DOI (10.5281/zenodo.25766034).

## 0.1.0 (2026-12-30)

First release, archived at doi:10.5281/zenodo.25766035.

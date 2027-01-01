# ontofit

<img src="src/ontofit/assets/logo.svg" alt="ontofit" width="220">

Fitness-for-use audit of biomedical ontologies. Built for the SEPON (Sepsis Ontology) audit paper, but it works on any ontology in NCBO BioPortal.

Repository: https://github.com/devsalimsulaiman/ontofit

Archived on Zenodo: all versions [doi:10.5281/zenodo.25766034](https://doi.org/10.5281/zenodo.25766034); version 0.1.0 [doi:10.5281/zenodo.25766035](https://doi.org/10.5281/zenodo.25766035)

It reports five things:

1. **Metadata (FAIR- and OBO Foundry-oriented):** license, version, release status, publication, homepage, contact, persistent IRIs, time since last update. Each check says where its value came from (the ontology file header, KG-BioPortal's `onto_stats.yaml`, or a metadata YAML read from the BioPortal page); missing input is "unknown", never "fail".
2. **Structure:** roots, orphans, depth, leaf share, branching, multi-parent classes, cycles, namespace reuse, top-level branches, and *hollow categories* (leaf classes near the top whose sibling categories have content, i.e. declared but never filled).
3. **Labels and annotations:** missing or duplicate labels, style problems, and (for OWL input) the share of classes with definitions, synonyms and cross-references.
4. **Coverage of reference concepts:** how many concepts from a reference list (clinical variables, guideline concepts) have a matching class, and whether those classes have content (children, relations) or are bare leaves.
5. **Logical consistency (OWL input):** a satisfiability check for the axioms many BioPortal ontologies use (named subclass links, disjointness, existential restrictions, class assertions, domain and range). It says when an ontology uses axioms outside that fragment, in which case run a full reasoner. `scripts/owlrl_check.py` gives an independent check with the OWL 2 RL reasoner `owlrl`.

## Install

```bash
pip install -e .            # Python 3.11+; command line only
pip install -e ".[gui]"     # adds the point-and-click app (Streamlit)
pip install -e ".[gui,test]" && pytest
```

On Windows you can skip the commands: after installing Python, double-click `1_install.bat` once, then `2_start_app.bat` to open the app. New to Python? [RUNNING.md](RUNNING.md) walks through every step, from installing Python to opening the app.

## Point-and-click app

```bash
ontofit gui                 # opens http://localhost:8501 in your browser
```

![The ontofit app showing coverage of the three sepsis reference lists](docs/gui.png)

In the sidebar, choose one ontology: type a BioPortal acronym, upload one OWL file, or (advanced) the nodes and edges files of one KGX build. Then pick the reference lists, grouped as in the paper: primary (Sepsis-3 with SOFA 1996, SSC 2021), MIMIC-Sepsis (used in both) and currency (SOFA-2, SSC 2026); you can add your own CSVs. Optionally add a metadata YAML under **Advanced** (an example file can be downloaded there), and press **Run audit**, which is enabled once an ontology is chosen. The app uses the paper's terms: **Present (tool)** for the tool's lexical matches and, for SEPON V1.0.0 with the bundled lists, **Suitable after review** with the paper's two-reviewer figures beside them. The tabs show coverage per list with tier counts and the full match table, structure metrics with top branches and hollow categories, the FAIR metadata checks and the Markdown report. **Download all results** gives the same files the command line writes.

The app runs on your own computer: uploaded files are not sent anywhere. Only the acronym option goes online, to download the public KG-BioPortal build. Run `ontofit gui` from the ontofit folder so it finds `refs/`, or pass `--refs-dir`.

## Command line

```bash
# Audit one ontology. SOURCE is a BioPortal acronym (downloads the KG-BioPortal KGX build),
# a KGX folder, or an OWL file (OWL/XML, functional syntax, RDF/XML or Turtle).
ontofit audit SEPON \
  --refs refs/sepsis3_definition.csv refs/mimic_sepsis_variables.csv refs/ssc2026_concepts.csv \
  --meta meta/SEPON.yaml --out results/SEPON

# Run the same audit on several ontologies and tabulate them.
ontofit compare SEPON PNADO HFO STO-DRAFT CMO IDO \
  --refs refs/*.csv   # top-level lists only; refs/archive is not included --out results/compare
```

Outputs per ontology: `report.md`, `summary.json`, `top_branches.csv`, `hollow_categories.csv`, and one `coverage_<ref>.csv` per reference list.

## Coverage matching

Each reference concept (label plus synonyms) is matched to class labels and synonyms in this order:

| Tier | Rule | Counted as covered |
|---|---|---|
| exact | Same text after lower-casing and removing punctuation | yes |
| core | Same after expanding abbreviations (MAP, GCS, PCT...) and dropping filler words (measurement, serum, test...) | yes |
| fuzzy | Same number of words and token-sort similarity >= 93 (spelling and word-order variants) | yes |
| related | All concept words appear inside a longer class label, e.g. "qSOFA plus PCT" for qSOFA | no |
| none | Nothing above | no |

All matches are **candidates**. When several classes share the matched term, all of them are kept: the primary candidate is a class whose *label* has the term (before one where it is only a synonym), ties broken by class IRI; the others are listed in `other_candidates` and the row is flagged `ambiguous`. Each coverage CSV also has `suggestions`, `verdict` and `reviewer_note` columns for manual adjudication; only adjudicated numbers belong in a paper.

Runs are deterministic: classes and annotations are sorted after loading, the KG-BioPortal release is pinned (`ONTOFIT_KGB_RELEASE`, default `data-2026.12.01-35`), the audit date can be fixed (`ONTOFIT_AS_OF` or `audit_date` in the metadata YAML), and every `summary.json` records the SHA-256 of each input file.

## Reference lists (`refs/`)

| File | Concepts | Source |
|---|---|---|
| `sepsis3_definition.csv` | 55 | Sepsis-3 definition (Singer et al., JAMA 2016) and its operationalisation (Seymour et al., JAMA 2016), with organ dysfunction scored by SOFA-2 (Ranzani et al., JAMA 2025, doi:10.1001/jama.2025.20516; table in Moreno et al., JAMA Netw Open 2025;8(10):e2545040): its six systems (brain, respiratory, cardiovascular, liver, kidney, hemostasis) and their inputs, including delirium treatment, SpO2/FiO2, advanced respiratory support, ECMO, mechanical circulatory support and renal replacement therapy |
| `mimic_sepsis_variables.csv` | 78 | Variable names and categories from MIMIC-Sepsis (Huang et al., IEEE BHI 2025), built with `scripts/build_mimic_sepsis_refs.py`; no MIMIC data or item codes |
| `ssc2026_concepts.csv` | 112 | Clinical concepts named in the 129 statements of the Surviving Sepsis Campaign 2026 adult guidelines (Prescott et al., Crit Care Med 2026, doi:10.1097/CCM.0000000000007075), grouped by guideline section |
| `archive/sepsis3_definition_sofa1996.csv` | 38 | Sepsis-3 list with the original SOFA (Vincent et al., 1996), the edition current when SEPON was released; the paper's primary test (also offered in the app) |
| `archive/ssc2021_concepts.csv` | 68 | Concepts from the SSC 2021 guidelines (Evans et al.), the edition current when SEPON was released; the paper's primary test (also offered in the app) |

## Reviewing the matches

```bash
python scripts/make_review_workbook.py results/SEPON_owl review "Reviewer A" "Reviewer B"
# each reviewer fills the yellow Verdict column independently, then:
python scripts/agreement.py review/SEPON_review_Reviewer_A.xlsx review/SEPON_review_Reviewer_B.xlsx disagreements.csv
```

`agreement.py` reports Cohen's kappa per list and overall, each reviewer's adjudicated coverage, and the rows to settle in a consensus meeting. `scripts/make_blind_sheets.py` builds the round-2 sheets (rows still open, and a stratified 50-row sample for an independent rater) with written decision rules and no verdicts.

## Reproducing the paper

```bash
pip install -r requirements-lock.txt && pip install -e . --no-deps
pip install matplotlib                             # optional, for Fig. 2
python scripts/reproduce.py PATH/TO/SEPON.owx      # V1.0.0 OWL/XML from BioPortal
```

The script checks the OWL file's SHA-256, downloads the pinned KGX builds, and regenerates `results/SEPON_owl`, `results/compare`, `results/review/summary.json`, `results/figures/fig2_mimic_by_area.png` (Fig. 2) and `results/review/stats.json` (agreement with bootstrap 95% CIs, PABAK, Gwet's AC1, confusion matrices, coverage with Wilson 95% CIs, matcher precision by tier, and the earlier-edition comparison). `results/test_log.txt` is a clean-environment test run. Checksums of the reference lists and metadata are computed with line endings normalised, so a Windows checkout gives the same values; `.gitattributes` keeps text files LF in every checkout.

Two optional checks need extra tools:

```bash
pip install owlready2            # bundles HermiT 1.3.8; needs Java
python scripts/hermit_check.py PATH/TO/SEPON.owx results/SEPON_owl          # OWL 2 DL consistency (HermiT), two routes
python scripts/kgx_label_counts.py .cache/kgx results/compare/kgx_label_synonym_counts.csv  # labels/synonyms per peer build
python scripts/competency_questions.py PATH/TO/SEPON.owx results/SEPON_owl/competency_questions.txt
python scripts/make_isa_sheets.py PATH/TO/SEPON.owx review_sheets           # blind sample of 100 subclass links
```

## Results in this repository

- `results/SEPON_owl/`: the main audit, run on the SEPON V1.0.0 OWL file from BioPortal (the file itself is not redistributed, since SEPON declares no license).
- `results/SEPON_kgx/`: the same audit on the KG-BioPortal KGX build, for comparison.
- `results/compare/`: SEPON and 10 peer ontologies, all from KGX builds.
- `results/review/`: the two-reviewer adjudication of every SEPON match (245 concepts), `summary.json` and `stats.json`. Recompute with `python scripts/review_stats.py`. See `results/review/README.md` for what the table holds.
- `results/editions/edition_mapping.csv`: how each concept of the earlier-edition lists (SOFA 1996, SSC 2021) maps to a settled verdict, and which rows are still being rated.

## Known limits

- KGX builds drop most annotations and all individuals, so definitions, synonyms and instance-level relations are only assessed on OWL input.
- Matching is lexical. An embedding or language-model matcher is a planned extension.
- The consistency check covers a fragment of OWL; it reports "not decided" for anything else.
- Hollow-category detection is a heuristic; review the list.

## Acknowledgment

The code was written with help from Claude (Anthropic), an AI assistant. The authors reviewed and tested it.

## License

MIT

# ontofit

<img src="src/ontofit/assets/logo.svg" alt="ontofit" width="220">

Fitness-for-use audit of biomedical ontologies. Built for the SEPON (Sepsis Ontology) audit paper, but it works on any ontology in NCBO BioPortal.

It reports four things:

1. **Metadata (FAIR-oriented):** license, version, release status, publication, homepage, contact, persistent IRIs, time since last update.
2. **Structure:** roots, orphans, depth, leaf share, branching, multi-parent classes, cycles, namespace reuse, top-level branches, and *hollow categories* (leaf classes near the top whose sibling categories have content, i.e. declared but never filled).
3. **Labels and annotations:** missing or duplicate labels, style problems, and (for OWL input) the share of classes with definitions, synonyms and cross-references.
4. **Coverage of reference concepts:** how many concepts from a reference list (clinical variables, guideline concepts) have a matching class, and whether those classes have content (children, relations) or are bare leaves.

## Install

```bash
pip install -e .            # Python 3.10+; command line only
pip install -e ".[gui]"     # adds the point-and-click app (Streamlit)
pip install -e ".[gui,test]" && pytest
```

New to Python, or on Windows? [RUNNING.md](RUNNING.md) walks through every step, from installing Python to opening the app.

## Point-and-click app

```bash
ontofit gui                 # opens http://localhost:8501 in your browser
```

![The ontofit app showing coverage of the three sepsis reference lists](docs/gui.png)

In the sidebar, choose one ontology: upload one OWL file, or the nodes and edges files of one KGX build, or type a BioPortal acronym. Then pick the reference lists (Sepsis-3, MIMIC-Sepsis and SSC 2026 are preselected; you can add your own CSVs), optionally add a metadata YAML, and press **Run audit**. The tabs show coverage per list with tier counts and the full match table, structure metrics with top branches and hollow categories, the FAIR metadata checks and the Markdown report. **Download all results** gives the same files the command line writes.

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

All matches are **candidates**. Each coverage CSV has `suggestions`, `verdict` and `reviewer_note` columns for manual adjudication by two reviewers; only adjudicated numbers belong in a paper.

## Reference lists (`refs/`)

| File | Concepts | Source |
|---|---|---|
| `sepsis3_definition.csv` | 55 | Sepsis-3 definition (Singer et al., JAMA 2016) and its operationalisation (Seymour et al., JAMA 2016), with organ dysfunction scored by SOFA-2 (Ranzani et al., JAMA 2025, doi:10.1001/jama.2025.20516; table in Moreno et al., JAMA Netw Open 2025;8(10):e2545040): its six systems (brain, respiratory, cardiovascular, liver, kidney, hemostasis) and their inputs, including delirium treatment, SpO2/FiO2, advanced respiratory support, ECMO, mechanical circulatory support and renal replacement therapy |
| `mimic_sepsis_variables.csv` | 78 | Variable names and categories from MIMIC-Sepsis (Huang et al., IEEE BHI 2025), built with `scripts/build_mimic_sepsis_refs.py`; no MIMIC data or item codes |
| `ssc2026_concepts.csv` | 112 | Clinical concepts named in the 129 statements of the Surviving Sepsis Campaign 2026 adult guidelines (Prescott et al., Crit Care Med 2026, doi:10.1097/CCM.0000000000007075), grouped by guideline section |
| `archive/sepsis3_definition_sofa1996.csv` | 38 | Earlier Sepsis-3 list with the original SOFA (Vincent et al., 1996), superseded by SOFA-2; kept for comparison only |
| `archive/ssc2021_concepts.csv` | 68 | Earlier list built from the superseded SSC 2021 guidelines (Evans et al.); kept for comparison only |

## Reviewing the matches

```bash
python scripts/make_review_workbook.py results/SEPON_owl review "Reviewer A" "Reviewer B"
# each reviewer fills the yellow Verdict column independently, then:
python scripts/agreement.py review/SEPON_review_Reviewer_A.xlsx review/SEPON_review_Reviewer_B.xlsx disagreements.csv
```

`agreement.py` reports Cohen's kappa per list and overall, each reviewer's adjudicated coverage, and the rows to settle in a consensus meeting.

## Results in this repository

- `results/SEPON_owl/`: the main audit, run on the SEPON V1.0.0 OWL file from BioPortal (the file itself is not redistributed, since SEPON declares no license).
- `results/SEPON_kgx/`: the same audit on the KG-BioPortal KGX build, for comparison.
- `results/compare/`: SEPON and 10 peer ontologies, all from KGX builds.

## Known limits

- KGX builds drop most annotations and all individuals, so definitions, synonyms and instance-level relations are only assessed on OWL input.
- Matching is lexical. An embedding matcher is a planned extension.
- Hollow-category detection is a heuristic; review the list.

## License

MIT

"""Build refs/mimic_sepsis_variables.csv from the MIMIC-Sepsis measurement map.

Usage: python scripts/build_mimic_sepsis_refs.py path/to/measurement_mappings.json refs/mimic_sepsis_variables.csv
Only display names and categories are used (no MIMIC item codes). Unit variants of
the same variable (e.g. height in cm and inches) are merged.
"""
import csv
import json
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
m = json.load(open(src, encoding="utf-8"))
SYN = {"wbc": "WBC|Leukocyte count", "crp": "CRP", "inr": "INR", "pt": "PT", "ptt": "PTT|APTT",
       "gcs": "GCS|Glasgow Coma Scale", "map": "MAP", "spo2": "Oxygen saturation|Pulse oximetry",
       "fio2": "Fraction of inspired oxygen", "peep": "Positive end-expiratory pressure",
       "hco3": "Bicarbonate", "etco2": "End-tidal CO2", "ast": "Aspartate aminotransferase",
       "alt": "Alanine aminotransferase", "arterial_o2_pressure": "PaO2",
       "arterial_co2_pressure": "PaCO2", "richmond_ras": "RASS|Richmond Agitation-Sedation Scale",
       "urea_nitrogen": "BUN|Blood urea nitrogen", "lactic_acid": "Lactate",
       "temp_C": "Temperature", "sbp_arterial": "SBP", "dbp_arterial": "DBP",
       "cardiac_index": "CI", "cvp": "CVP"}
seen = {}
for key, v in m.items():
    label = v["display_name"]
    label = re.sub(r"\s+(inch|cm|kg|lb)$", "", label, flags=re.I)
    if "of na unit" in label:
        continue
    if key.startswith("pap_"):
        label = {"pap_systolic": "Pulmonary artery systolic pressure",
                 "pap_diastolic": "Pulmonary artery diastolic pressure",
                 "pap_mean": "Mean pulmonary artery pressure"}[key]
    if label.lower() in seen:
        continue
    seen[label.lower()] = {"label": label, "synonyms": SYN.get(key, ""), "category": v["category"]}
extra = [
    ("Age", "", "demographic"), ("Sex", "Gender", "demographic"),
    ("Charlson Comorbidity Index", "Charlson index", "demographic"),
    ("Mechanical ventilation", "Invasive ventilation", "treatment"),
    ("Antibiotic", "Antibiotic administration|Antimicrobial therapy", "treatment"),
    ("Intravenous fluid", "IV fluids|Crystalloid", "treatment"),
    ("Vasopressor", "Norepinephrine equivalent dose|Vasopressor therapy", "treatment"),
    ("Urine output", "", "renal"), ("Blood culture", "Microbiology culture", "microbiology"),
    ("Microbiology test", "Microbiological examination", "microbiology"),
    ("In-hospital mortality", "Hospital mortality|Mortality", "outcome"),
    ("Length of stay", "LOS|ICU length of stay", "outcome"),
    ("Septic shock", "", "outcome"), ("SOFA score", "Sequential Organ Failure Assessment", "score"),
]
for label, syn, cat in extra:
    seen.setdefault(label.lower(), {"label": label, "synonyms": syn, "category": cat})
with open(dst, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["concept_id", "label", "synonyms", "category", "role", "source"])
    w.writeheader()
    for i, r in enumerate(seen.values(), 1):
        w.writerow({"concept_id": f"MS-{i:02d}", **r, "role": "ICU variable",
                    "source": "MIMIC-Sepsis (Huang et al. 2025)"})
print(len(seen), "variables")

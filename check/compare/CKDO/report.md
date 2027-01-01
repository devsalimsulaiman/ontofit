# Fitness-for-use audit: CKDO

## Metadata (FAIR- and OBO Foundry-oriented)

| Check | FAIR | OBO Foundry | Result | Value | Source |
|---|---|---|---|---|---|
| Is a usage license declared? | R1.1 | FP 001 Open | fail |  | KG-BioPortal onto_stats.yaml |
| Is a version declared? | F2/R1 | FP 004 Versioning | pass | v1.0 | KG-BioPortal onto_stats.yaml |
| Is the release status production rather than alpha/beta? | R1 |  | unknown |  |  |
| Is there a publication describing the ontology? | R1.2 | FP 008 Documentation | unknown |  |  |
| Is there a homepage or repository? | F2 | FP 008 Documentation | unknown |  |  |
| Is a contact listed? | R1 | FP 011 Locus of authority | unknown |  |  |
| Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)? | F1 | FP 003 URI/Identifier space | fail | http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14# | computed |
| Has it been updated in the last 24 months? |  | FP 016 Maintenance | unknown |  | computed |

Passed 1 of 8 checks (5 could not be assessed from the input).

## Logical consistency (told-axiom check)

Not decided: KGX input does not carry the logical axioms. Use a DL reasoner (HermiT, ELK).

## Structure

- Classes: 279 (0 deprecated); subclass links: 271
- Roots: http://clininf.eu/ckdo#Clinical_examination_findings (5 children); http://clininf.eu/ckdo#Complications_of_care (5 children); http://clininf.eu/ckdo#Diagnoses (2 children); http://clininf.eu/ckdo#Investigations (4 children); http://clininf.eu/ckdo#Medication (4 children); http://clininf.eu/ckdo#Past_medical_history (2 children); http://clininf.eu/ckdo#Procedures (5 children); http://clininf.eu/ckdo#Process_of_care (4 children)
- Orphan classes (no parent, no child): 0
- Depth: max 5, mean 2.64, median 3
- Leaves: 212 (76.0%); mean children of non-leaf classes: 4.04
- Single-child classes: 2; classes with >25 children: 0
- Multi-parent classes: 0; cycles: 0
- Properties: 0; class-to-class relations beyond subclass: 0 (classes involved: 0)

Namespaces of classes:

- `http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#`: 154
- `http://clininf.eu/ckdo#`: 125

### Top-level branches

| Branch | Under | Descendants | Leaf share | Max depth |
|---|---|---|---|---|
| http://clininf.eu/ckdo#Primary_diagnoses | http://clininf.eu/ckdo#Diagnoses | 122 | 79.5% | 5 |
| http://clininf.eu/ckdo#Laboratory_tests | http://clininf.eu/ckdo#Investigations | 19 | 68.4% | 4 |
| http://clininf.eu/ckdo#Dialysis_access | http://clininf.eu/ckdo#Procedures | 17 | 70.6% | 3 |
| http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Complications_associated_with_dialysis_access | http://clininf.eu/ckdo#Complications_of_care | 15 | 100.0% | 2 |
| http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Complications_associated_with_renal_transplant | http://clininf.eu/ckdo#Complications_of_care | 11 | 81.8% | 3 |
| http://clininf.eu/ckdo#Secondary_diagnoses | http://clininf.eu/ckdo#Diagnoses | 9 | 100.0% | 2 |
| http://clininf.eu/ckdo#Dialysis | http://clininf.eu/ckdo#Procedures | 7 | 85.7% | 3 |
| http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Complications_associated_with_haemodialysis | http://clininf.eu/ckdo#Complications_of_care | 7 | 100.0% | 2 |
| http://clininf.eu/ckdo#Phosphate_binders | http://clininf.eu/ckdo#Medication | 5 | 100.0% | 2 |
| http://clininf.eu/ckdo#Renal_transplant_procedure | http://clininf.eu/ckdo#Procedures | 5 | 100.0% | 2 |
| http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Complications_associated_with_peritoneal_dialysis | http://clininf.eu/ckdo#Complications_of_care | 4 | 100.0% | 2 |
| http://clininf.eu/ckdo#Imaging | http://clininf.eu/ckdo#Investigations | 3 | 100.0% | 2 |
| http://clininf.eu/ckdo#Renal_transplantation | http://clininf.eu/ckdo#Procedures | 3 | 100.0% | 2 |
| http://clininf.eu/ckdo#Other_CKD_procedure | http://clininf.eu/ckdo#Procedures | 2 | 100.0% | 2 |
| http://clininf.eu/ckdo#RRT_preparation | http://clininf.eu/ckdo#Process_of_care | 2 | 100.0% | 2 |
| http://clininf.eu/ckdo#Renal_biopsy | http://clininf.eu/ckdo#Investigations | 2 | 100.0% | 2 |
| http://clininf.eu/ckdo#Specialist_care | http://clininf.eu/ckdo#Process_of_care | 2 | 100.0% | 2 |
| http://clininf.eu/ckdo#Urinalysis | http://clininf.eu/ckdo#Investigations | 2 | 100.0% | 2 |
| http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Other_CKD_management_complications | http://clininf.eu/ckdo#Complications_of_care | 2 | 100.0% | 2 |
| http://clininf.eu/ckdo#Management | http://clininf.eu/ckdo#Process_of_care | 1 | 100.0% | 2 |
| http://clininf.eu/ckdo#Dialysis_fistula_or_graft_in_situ | http://clininf.eu/ckdo#Clinical_examination_findings | 0 | n/a | 1 |
| http://clininf.eu/ckdo#Dialysis_tunnelled_venous_catheter_in_situ | http://clininf.eu/ckdo#Clinical_examination_findings | 0 | n/a | 1 |
| http://clininf.eu/ckdo#History_of_CKD | http://clininf.eu/ckdo#Past_medical_history | 0 | n/a | 1 |
| http://clininf.eu/ckdo#History_of_renal_transplantation | http://clininf.eu/ckdo#Past_medical_history | 0 | n/a | 1 |
| http://clininf.eu/ckdo#Monitoring_of_CKD | http://clininf.eu/ckdo#Process_of_care | 0 | n/a | 1 |
| http://clininf.eu/ckdo#Peritoneal_dialysis_catheter_(Tenchkoff_catheter)_in_situ | http://clininf.eu/ckdo#Clinical_examination_findings | 0 | n/a | 1 |
| http://clininf.eu/ckdo#Persistant_proteinuria | http://clininf.eu/ckdo#Clinical_examination_findings | 0 | n/a | 1 |
| http://clininf.eu/ckdo#Renal_transplant_graft_in_situ | http://clininf.eu/ckdo#Clinical_examination_findings | 0 | n/a | 1 |
| http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#1α-Hydroxycholecalciferol | http://clininf.eu/ckdo#Medication | 0 | n/a | 1 |
| http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Erythropoeitin_therapy | http://clininf.eu/ckdo#Medication | 0 | n/a | 1 |
| http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Sodium_bicarbonate | http://clininf.eu/ckdo#Medication | 0 | n/a | 1 |

### Hollow categories (leaf classes near the top whose sibling categories have content): 27

- depth 1: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#1α-Hydroxycholecalciferol** (under http://clininf.eu/ckdo#Medication)
- depth 1: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Erythropoeitin_therapy** (under http://clininf.eu/ckdo#Medication)
- depth 1: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Sodium_bicarbonate** (under http://clininf.eu/ckdo#Medication)
- depth 1: **http://clininf.eu/ckdo#Monitoring_of_CKD** (under http://clininf.eu/ckdo#Process_of_care)
- depth 2: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Haemodiafiltration** (under http://clininf.eu/ckdo#Dialysis)
- depth 2: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Haemodialysis** (under http://clininf.eu/ckdo#Dialysis)
- depth 2: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Home_dialysis** (under http://clininf.eu/ckdo#Dialysis)
- depth 2: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Obstruction_or_hydronephrosis_of_renal_transplant** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Complications_associated_with_renal_transplant)
- depth 2: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Other_complication_associated_with_renal_transplant** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Complications_associated_with_renal_transplant)
- depth 2: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Renal_transplant_artery_stenosis** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Complications_associated_with_renal_transplant)
- depth 3: **http://clininf.eu/ckdo#Creatinine_clearance** (under http://clininf.eu/ckdo#Estimations_of_renal_function)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#CKD_in_association_with_neoplastic_disease** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#CKD_in_association_with_other_conditions)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#CKD_in_pregnancy** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#CKD_in_association_with_other_conditions)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Hypertensive_nephropathy** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#CKD_in_association_with_other_conditions)
- depth 3: **http://clininf.eu/ckdo#Unspecified_glomerulopathy** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#CKD_of_unspecified_aetiology)
- depth 3: **http://clininf.eu/ckdo#Unspecified_nephritis** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#CKD_of_unspecified_aetiology)
- depth 3: **http://clininf.eu/ckdo#Unspecified_nephropathy** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#CKD_of_unspecified_aetiology)
- depth 3: **http://clininf.eu/ckdo#Unspecified_renal_disease** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#CKD_of_unspecified_aetiology)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Chronic_obstructive_and_reflux_nephropathy** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Chronic_tubulo-intersitial_diseases)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Chronic_pyelonephritis_or_pyelitis** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Chronic_tubulo-intersitial_diseases)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Dense_deposit_disease** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Glomerular_disease)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Diffuse_crescentic_glomerulonephritis** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Glomerular_disease)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Diffuse_endocapillary_proliferative_glomerulonephritis** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Glomerular_disease)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Diffuse_membranous_glomerulonephritis** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Glomerular_disease)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Diffuse_mesangiocapillary_glomerulonephritis** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Glomerular_disease)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Other_specified_glomerulonephritis** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Glomerular_disease)
- depth 3: **http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Unspecified_glomerulonephritis** (under http://www.semanticweb.org/nic/ontologies/2017/0/untitled-ontology-14#Glomerular_disease)

## Labels

- Missing labels: 279; duplicate labels: 0
- Casing: {}

## Annotations

Not assessed: the input format (KGX) does not carry definitions or synonyms reliably. Run on the OWL file.

## Coverage: sepsis3_definition

Candidate coverage 0/55 (0.0%) before manual adjudication. Tiers: {'exact': 0, 'core': 0, 'fuzzy': 0, 'related': 0, 'none': 55}.
Of the covered concepts, 0 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 0 | 10 | 0.0% |
| coagulation | 0 | 1 | 0.0% |
| condition | 0 | 2 | 0.0% |
| infection | 0 | 3 | 0.0% |
| liver | 0 | 1 | 0.0% |
| metabolic | 0 | 3 | 0.0% |
| neurological | 0 | 3 | 0.0% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 0 | 6 | 0.0% |
| respiratory | 0 | 11 | 0.0% |
| score | 0 | 10 | 0.0% |
| temporal | 0 | 1 | 0.0% |
| treatment | 0 | 1 | 0.0% |
| vital | 0 | 2 | 0.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis | none |  |  |
| Septic shock | none |  |  |
| Suspected infection | none |  |  |
| Antibiotic | none |  |  |
| Blood culture | none |  |  |
| Organ dysfunction | none |  |  |
| SOFA score | none |  |  |
| Baseline SOFA score | none |  |  |
| Increase in SOFA score of 2 points or more | none |  |  |
| Brain SOFA subscore | none |  |  |
| Glasgow Coma Scale | none |  |  |
| Delirium | none |  |  |
| Respiratory SOFA subscore | none |  |  |
| PaO2/FiO2 ratio | none |  |  |
| Arterial partial pressure of oxygen | none |  |  |
| Fraction of inspired oxygen | none |  |  |
| SpO2/FiO2 ratio | none |  |  |
| Peripheral oxygen saturation | none |  |  |
| Advanced respiratory support | none |  |  |
| Mechanical ventilation | none |  |  |
| Non-invasive ventilation | none |  |  |
| Continuous positive airway pressure | none |  |  |
| High-flow nasal cannula | none |  |  |
| Extracorporeal membrane oxygenation | none |  |  |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | none |  |  |
| Norepinephrine | none |  |  |
| Epinephrine | none |  |  |
| Dopamine | none |  |  |
| Vasopressor | none |  |  |
| Inotrope | none |  |  |
| Mechanical circulatory support | none |  |  |
| Intra-aortic balloon pump | none |  |  |
| Left ventricular assist device | none |  |  |
| Liver SOFA subscore | none |  |  |
| Total bilirubin | none |  |  |
| Kidney SOFA subscore | none |  |  |
| Serum creatinine | none |  |  |
| Urine output | none |  |  |
| Oliguria | none |  |  |
| Anuria | none |  |  |
| Renal replacement therapy | none |  |  |
| Serum potassium | none |  |  |
| Arterial pH | none |  |  |
| Serum bicarbonate | none |  |  |
| Hemostasis SOFA subscore | none |  |  |
| Platelet count | none |  |  |
| qSOFA score | none |  |  |
| Respiratory rate | none |  |  |
| Altered mentation | none |  |  |
| Systolic blood pressure | none |  |  |
| Serum lactate | none |  |  |
| Hypotension | none |  |  |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: mimic_sepsis_variables

Candidate coverage 0/78 (0.0%) before manual adjudication. Tiers: {'exact': 0, 'core': 0, 'fuzzy': 0, 'related': 0, 'none': 78}.
Of the covered concepts, 0 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| blood_gas | 0 | 8 | 0.0% |
| demographic | 0 | 5 | 0.0% |
| hemodynamic | 0 | 5 | 0.0% |
| laboratory | 0 | 29 | 0.0% |
| microbiology | 0 | 2 | 0.0% |
| neurological | 0 | 2 | 0.0% |
| outcome | 0 | 3 | 0.0% |
| renal | 0 | 1 | 0.0% |
| respiratory | 0 | 11 | 0.0% |
| score | 0 | 1 | 0.0% |
| treatment | 0 | 4 | 0.0% |
| vital | 0 | 7 | 0.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Oxygen Flow Device | none |  |  |
| Oxygen Flow | none |  |  |
| Oxygen Flow Rate (Additional Cannula) | none |  |  |
| Oxygen Flow Rate | none |  |  |
| Height | none |  |  |
| Weight | none |  |  |
| Richmond-RAS Scale | none |  |  |
| Heart Rate | none |  |  |
| Systolic Blood Pressure | none |  |  |
| Diastolic Blood Pressure | none |  |  |
| Mean Arterial Pressure | none |  |  |
| Respiratory Rate | none |  |  |
| SpO2 | none |  |  |
| Body Temperature | none |  |  |
| Central Venous Pressure | none |  |  |
| Pulmonary artery systolic pressure | none |  |  |
| Pulmonary artery diastolic pressure | none |  |  |
| Mean pulmonary artery pressure | none |  |  |
| Cardiac Index | none |  |  |
| FiO2 | none |  |  |
| PEEP | none |  |  |
| Tidal Volume | none |  |  |
| Minute Volume | none |  |  |
| Mean Airway Pressure | none |  |  |
| Peak Inspiratory Pressure | none |  |  |
| Plateau Pressure | none |  |  |
| Potassium | none |  |  |
| Sodium | none |  |  |
| Chloride | none |  |  |
| Glucose | none |  |  |
| Creatinine | none |  |  |
| Magnesium | none |  |  |
| Calcium Non-Ionized | none |  |  |
| Calcium Ionized | none |  |  |
| Calcium Total | none |  |  |
| Total CO2 | none |  |  |
| AST | none |  |  |
| ALT | none |  |  |
| Total Bilirubin | none |  |  |
| Direct Bilirubin | none |  |  |
| Total Protein | none |  |  |
| Albumin | none |  |  |
| Troponin | none |  |  |
| C-Reactive Protein | none |  |  |
| Hemoglobin | none |  |  |
| Hematocrit | none |  |  |
| White Blood Cells | none |  |  |
| Red Blood Cells | none |  |  |
| Platelet Count | none |  |  |
| Prothrombin Time | none |  |  |
| Partial Thromboplastin Time | none |  |  |
| Activated Clotting Time | none |  |  |
| International Normalized Ratio | none |  |  |
| Arterial O2 Pressure | none |  |  |
| Arterial CO2 Pressure | none |  |  |
| Arterial Base Excess | none |  |  |
| Lactic Acid | none |  |  |
| HCO3 | none |  |  |
| ETCO2 | none |  |  |
| Central Venous O2 Saturation | none |  |  |
| Arterial pH | none |  |  |
| Lactate | none |  |  |
| Urea Nitrogen | none |  |  |
| Glasgow Coma Score | none |  |  |
| Age | none |  |  |
| Sex | none |  |  |
| Charlson Comorbidity Index | none |  |  |
| Mechanical ventilation | none |  |  |
| Antibiotic | none |  |  |
| Intravenous fluid | none |  |  |
| Vasopressor | none |  |  |
| Urine output | none |  |  |
| Blood culture | none |  |  |
| Microbiology test | none |  |  |
| In-hospital mortality | none |  |  |
| Length of stay | none |  |  |
| Septic shock | none |  |  |
| SOFA score | none |  |  |

## Coverage: ssc2026_concepts

Candidate coverage 0/112 (0.0%) before manual adjudication. Tiers: {'exact': 0, 'core': 0, 'fuzzy': 0, 'related': 0, 'none': 112}.
Of the covered concepts, 0 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| VTE prophylaxis | 0 | 4 | 0.0% |
| adjunctive therapies | 0 | 20 | 0.0% |
| antimicrobials | 0 | 16 | 0.0% |
| diagnostics | 0 | 7 | 0.0% |
| fluids | 0 | 7 | 0.0% |
| goals of care | 0 | 4 | 0.0% |
| hemodynamic management | 0 | 3 | 0.0% |
| initial resuscitation | 0 | 4 | 0.0% |
| inotropes | 0 | 2 | 0.0% |
| recovery | 0 | 10 | 0.0% |
| screening | 0 | 8 | 0.0% |
| site of care | 0 | 1 | 0.0% |
| source control | 0 | 1 | 0.0% |
| vasopressors | 0 | 10 | 0.0% |
| ventilation | 0 | 15 | 0.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis performance improvement program | none |  |  |
| Code sepsis | none |  |  |
| Sepsis screening | none |  |  |
| Prehospital sepsis screening | none |  |  |
| National Early Warning Score | none |  |  |
| Modified Early Warning Score | none |  |  |
| SIRS criteria | none |  |  |
| qSOFA score | none |  |  |
| Host response diagnostic test | none |  |  |
| Blood culture | none |  |  |
| Blood lactate | none |  |  |
| Serial lactate measurement | none |  |  |
| Capillary refill time | none |  |  |
| Crystalloid | none |  |  |
| Mean arterial pressure | none |  |  |
| Intensive care unit admission | none |  |  |
| Antimicrobial therapy | none |  |  |
| Time to antimicrobials | none |  |  |
| Prehospital antimicrobial administration | none |  |  |
| Procalcitonin | none |  |  |
| Source control | none |  |  |
| Multidrug-resistant organism | none |  |  |
| Methicillin-resistant Staphylococcus aureus | none |  |  |
| Empiric antimicrobial coverage | none |  |  |
| Combination antimicrobial therapy | none |  |  |
| Anaerobic coverage | none |  |  |
| Antifungal therapy | none |  |  |
| Candida biomarker | none |  |  |
| Antiviral therapy | none |  |  |
| Rapid pathogen diagnostic test | none |  |  |
| Upper respiratory tract surveillance | none |  |  |
| Prolonged beta-lactam infusion | none |  |  |
| Therapeutic drug monitoring | none |  |  |
| Pharmacokinetics | none |  |  |
| Antimicrobial de-escalation | none |  |  |
| Antimicrobial duration | none |  |  |
| Selective digestive decontamination | none |  |  |
| Balanced crystalloid | none |  |  |
| Normal saline | none |  |  |
| Albumin | none |  |  |
| Hydroxyethyl starch | none |  |  |
| Gelatin | none |  |  |
| Fluid responsiveness | none |  |  |
| Fluid resuscitation | none |  |  |
| Cardiac output monitoring | none |  |  |
| Invasive blood pressure monitoring | none |  |  |
| Norepinephrine | none |  |  |
| Dopamine | none |  |  |
| Vasopressin | none |  |  |
| Selepressin | none |  |  |
| Angiotensin II | none |  |  |
| Epinephrine | none |  |  |
| Terlipressin | none |  |  |
| Methylene blue | none |  |  |
| Peripheral vasopressor administration | none |  |  |
| Dobutamine | none |  |  |
| Levosimendan | none |  |  |
| Midodrine | none |  |  |
| Beta-blocker | none |  |  |
| Oxygen saturation | none |  |  |
| Arterial blood gas | none |  |  |
| Fraction of inspired oxygen | none |  |  |
| High-flow nasal cannula | none |  |  |
| Noninvasive ventilation | none |  |  |
| Awake prone positioning | none |  |  |
| Acute respiratory distress syndrome | none |  |  |
| Low tidal volume ventilation | none |  |  |
| Plateau pressure | none |  |  |
| Positive end-expiratory pressure | none |  |  |
| Recruitment manoeuvre | none |  |  |
| Prone ventilation | none |  |  |
| Neuromuscular blocking agent | none |  |  |
| Venovenous ECMO | none |  |  |
| Mechanical ventilation | none |  |  |
| Corticosteroid | none |  |  |
| Antipyretic therapy | none |  |  |
| Surface cooling | none |  |  |
| Vitamin C | none |  |  |
| Vitamin D | none |  |  |
| Thiamine | none |  |  |
| Intravenous immunoglobulin | none |  |  |
| Blood purification | none |  |  |
| Polymyxin B hemoperfusion | none |  |  |
| XueBiJing | none |  |  |
| Stress ulcer prophylaxis | none |  |  |
| Probiotics | none |  |  |
| Red blood cell transfusion | none |  |  |
| Erythropoietin | none |  |  |
| Enteral nutrition | none |  |  |
| Insulin therapy | none |  |  |
| Sodium bicarbonate | none |  |  |
| Acute kidney injury | none |  |  |
| Renal replacement therapy | none |  |  |
| Active fluid removal | none |  |  |
| Venous thromboembolism prophylaxis | none |  |  |
| Low molecular weight heparin | none |  |  |
| Unfractionated heparin | none |  |  |
| Mechanical thromboprophylaxis | none |  |  |
| Goals of care discussion | none |  |  |
| Advance directive | none |  |  |
| Time-limited trial | none |  |  |
| Palliative care | none |  |  |
| ICU transition program | none |  |  |
| Structured handoff | none |  |  |
| Medication reconciliation | none |  |  |
| Social needs screening | none |  |  |
| Sepsis education | none |  |  |
| Post-sepsis follow-up | none |  |  |
| Post-intensive care syndrome | none |  |  |
| Rehabilitation | none |  |  |
| Mental health support | none |  |  |
| Cognitive therapy | none |  |  |

## Coverage: sepsis3_definition_sofa1996

Candidate coverage 0/38 (0.0%) before manual adjudication. Tiers: {'exact': 0, 'core': 0, 'fuzzy': 0, 'related': 0, 'none': 38}.
Of the covered concepts, 0 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 0 | 7 | 0.0% |
| coagulation | 0 | 1 | 0.0% |
| condition | 0 | 2 | 0.0% |
| infection | 0 | 3 | 0.0% |
| liver | 0 | 1 | 0.0% |
| metabolic | 0 | 1 | 0.0% |
| neurological | 0 | 2 | 0.0% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 0 | 2 | 0.0% |
| respiratory | 0 | 4 | 0.0% |
| score | 0 | 10 | 0.0% |
| temporal | 0 | 1 | 0.0% |
| treatment | 0 | 1 | 0.0% |
| vital | 0 | 2 | 0.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis | none |  |  |
| Septic shock | none |  |  |
| Suspected infection | none |  |  |
| Antibiotic | none |  |  |
| Blood culture | none |  |  |
| Organ dysfunction | none |  |  |
| SOFA score | none |  |  |
| Baseline SOFA score | none |  |  |
| Increase in SOFA score of 2 points or more | none |  |  |
| Respiratory SOFA subscore | none |  |  |
| Arterial partial pressure of oxygen | none |  |  |
| Fraction of inspired oxygen | none |  |  |
| PaO2/FiO2 ratio | none |  |  |
| Mechanical ventilation | none |  |  |
| Coagulation SOFA subscore | none |  |  |
| Platelet count | none |  |  |
| Liver SOFA subscore | none |  |  |
| Total bilirubin | none |  |  |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | none |  |  |
| Dopamine | none |  |  |
| Dobutamine | none |  |  |
| Epinephrine | none |  |  |
| Norepinephrine | none |  |  |
| Vasopressor | none |  |  |
| Central nervous system SOFA subscore | none |  |  |
| Glasgow Coma Scale | none |  |  |
| Renal SOFA subscore | none |  |  |
| Serum creatinine | none |  |  |
| Urine output | none |  |  |
| qSOFA score | none |  |  |
| Respiratory rate | none |  |  |
| Altered mentation | none |  |  |
| Systolic blood pressure | none |  |  |
| Serum lactate | none |  |  |
| Hypotension | none |  |  |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: ssc2021_concepts

Candidate coverage 0/68 (0.0%) before manual adjudication. Tiers: {'exact': 0, 'core': 0, 'fuzzy': 0, 'related': 0, 'none': 68}.
Of the covered concepts, 0 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| additional therapies | 0 | 15 | 0.0% |
| hemodynamic management | 0 | 13 | 0.0% |
| infection | 0 | 13 | 0.0% |
| initial resuscitation | 0 | 9 | 0.0% |
| long-term outcomes | 0 | 3 | 0.0% |
| screening | 0 | 5 | 0.0% |
| ventilation | 0 | 10 | 0.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis screening | none |  |  |
| qSOFA score | none |  |  |
| SIRS criteria | none |  |  |
| National Early Warning Score | none |  |  |
| Modified Early Warning Score | none |  |  |
| Blood lactate | none |  |  |
| Crystalloid | none |  |  |
| Passive leg raising | none |  |  |
| Stroke volume variation | none |  |  |
| Pulse pressure variation | none |  |  |
| Echocardiography | none |  |  |
| Capillary refill time | none |  |  |
| Mean arterial pressure | none |  |  |
| ICU admission | none |  |  |
| Antimicrobial therapy | none |  |  |
| Procalcitonin | none |  |  |
| Methicillin-resistant Staphylococcus aureus | none |  |  |
| Multidrug resistance | none |  |  |
| Antifungal agent | none |  |  |
| Antiviral agent | none |  |  |
| Beta-lactam antibiotic | none |  |  |
| Prolonged infusion | none |  |  |
| Pharmacokinetics | none |  |  |
| Source control | none |  |  |
| Intravascular device removal | none |  |  |
| Antimicrobial de-escalation | none |  |  |
| Antimicrobial duration | none |  |  |
| Balanced crystalloid | none |  |  |
| Normal saline | none |  |  |
| Albumin | none |  |  |
| Hydroxyethyl starch | none |  |  |
| Gelatin | none |  |  |
| Norepinephrine | none |  |  |
| Vasopressin | none |  |  |
| Epinephrine | none |  |  |
| Terlipressin | none |  |  |
| Dobutamine | none |  |  |
| Levosimendan | none |  |  |
| Invasive arterial blood pressure monitoring | none |  |  |
| Peripheral vasopressor administration | none |  |  |
| Oxygen therapy | none |  |  |
| High-flow nasal oxygen | none |  |  |
| Non-invasive ventilation | none |  |  |
| Acute respiratory distress syndrome | none |  |  |
| Low tidal volume ventilation | none |  |  |
| Plateau pressure | none |  |  |
| Positive end-expiratory pressure | none |  |  |
| Prone positioning | none |  |  |
| Neuromuscular blocking agent | none |  |  |
| Extracorporeal membrane oxygenation | none |  |  |
| Corticosteroid | none |  |  |
| Blood purification | none |  |  |
| Red blood cell transfusion | none |  |  |
| Intravenous immunoglobulin | none |  |  |
| Stress ulcer prophylaxis | none |  |  |
| Venous thromboembolism prophylaxis | none |  |  |
| Low molecular weight heparin | none |  |  |
| Unfractionated heparin | none |  |  |
| Renal replacement therapy | none |  |  |
| Acute kidney injury | none |  |  |
| Insulin therapy | none |  |  |
| Vitamin C | none |  |  |
| Sodium bicarbonate | none |  |  |
| Metabolic acidosis | none |  |  |
| Enteral nutrition | none |  |  |
| Goals of care | none |  |  |
| Palliative care | none |  |  |
| Post-sepsis follow-up | none |  |  |

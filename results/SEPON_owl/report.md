# Fitness-for-use audit: cadbbc2b-SEPON

## Metadata (FAIR- and OBO Foundry-oriented)

| Check | FAIR | OBO Foundry | Result | Value | Source |
|---|---|---|---|---|---|
| Is a usage license declared? | R1.1 | FP 001 Open | fail |  | ontology file header |
| Is a version declared? | F2/R1 | FP 004 Versioning | pass | V1.0.0 | ontology file header |
| Is the release status production rather than alpha/beta? | R1 |  | fail | alpha | SEPON.yaml (BioPortal page) |
| Is there a publication describing the ontology? | R1.2 | FP 008 Documentation | fail |  | SEPON.yaml (BioPortal page) |
| Is there a homepage or repository? | F2 | FP 008 Documentation | fail |  | SEPON.yaml (BioPortal page) |
| Is a contact listed? | R1 | FP 011 Locus of authority | pass | Zhang Chi (West China Hospital, Sichuan University) | SEPON.yaml (BioPortal page) |
| Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)? | F1 | FP 003 URI/Identifier space | fail | http://www.semanticweb.org/zchero/ontologies/2023/11/SepsisOntology# | computed |
| Has it been updated in the last 24 months? |  | FP 016 Maintenance | fail | 2024-05-14 (31 months ago) | computed |

Passed 2 of 8 checks (0 could not be assessed from the input).

## Logical consistency (told-axiom check)

- Disjointness axioms: 14; class assertions: 580
- Unsatisfiable classes: 0
- Individuals typed under disjoint classes (ontology inconsistent): 2
  - `http://www.semanticweb.org/zchero/ontologies/2023/11/SepsisOntology#IL6_Gene`: Gene / Gene Product
  - `http://www.semanticweb.org/zchero/ontologies/2023/11/SepsisOntology#Interleukin-6`: Gene / Gene Product

## Structure

- Classes: 1908 (0 deprecated); subclass links: 2306
- Roots: Sepsis (5 children)
- Orphan classes (no parent, no child): 0
- Depth: max 21, mean 6.51, median 7.0
- Leaves: 1473 (77.2%); mean children of non-leaf classes: 5.3
- Single-child classes: 109; classes with >25 children: 10
- Multi-parent classes: 303; cycles: 0
- Properties: 16; class-to-class relations beyond subclass: 2 (classes involved: 2)

Namespaces of classes:

- `http://www.semanticweb.org/zchero/ontologies/2023/11/SepsisOntology#`: 1339
- `http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#`: 532
- `http://www.semanticweb.org/zchero/ontologies/2023/11/SepsisOntology/`: 36
- `http://purl.bioontology.org/ontology/ICD9CM/`: 1

### Top-level branches

| Branch | Under | Descendants | Leaf share | Max depth |
|---|---|---|---|---|
| Etiology | Sepsis | 1205 | 75.6% | 21 |
| Diagnostic Procedure | Sepsis | 449 | 90.2% | 12 |
| Therapeutic Procedure | Sepsis | 252 | 77.0% | 9 |
| Prognostic Procedure | Sepsis | 190 | 96.8% | 10 |
| Public Health Practice | Sepsis | 157 | 64.3% | 21 |

### Hollow categories (leaf classes near the top whose sibling categories have content): 28

- depth 2: **Prediction of Response to Therapy** (under Prognostic Procedure)
- depth 2: **Prognostic Prediction** (under Prognostic Procedure)
- depth 2: **Contact Tracing** (under Public Health Practice)
- depth 2: **Disease Notification** (under Public Health Practice)
- depth 2: **Fumigation** (under Public Health Practice)
- depth 2: **Mandatory Testing** (under Public Health Practice)
- depth 2: **Pest Control** (under Public Health Practice)
- depth 2: **Physical Distancing** (under Public Health Practice)
- depth 2: **Quarantine** (under Public Health Practice)
- depth 2: **Sanitation** (under Public Health Practice)
- depth 2: **Medical Costs** (under Therapeutic Procedure)
- depth 3: **Adult Sepsis** (under Age Subtype)
- depth 3: **Pediatric Sepsis** (under Age Subtype)
- depth 3: **Diagnostic Factor** (under Clinical Assessment Indicator)
- depth 3: **Global Burden of Disease** (under Epidemiology)
- depth 3: **Trauma** (under Exogenous Etiology)
- depth 3: **Blood Safety** (under Infection Control)
- depth 3: **Infection Control, Dental** (under Infection Control)
- depth 3: **Patient Isolation** (under Infection Control)
- depth 3: **Cell Culture Procedure** (under Laboratory Test)
- depth 3: **Immunology Test** (under Laboratory Test)
- depth 3: **Microbiology Test** (under Laboratory Test)
- depth 3: **Immunophenotype** (under Phenotype)
- depth 3: **Inflammatory Phenotype** (under Phenotype)
- depth 3: **Leukocyte Phenotyping** (under Phenotype)
- depth 3: **First Aid** (under Therapy)
- depth 3: **Management of Body Temperature** (under Therapy)
- depth 3: **Water-Electrolyte Balance** (under Therapy)

## Labels

- Missing labels: 0; duplicate labels: 0
- Casing: {'Title Case': 1096, 'mixed': 5, 'Sentence case': 41}
- non ascii punct: 1 (e.g. Surviving Sepsis Campaign：International Guidelines for Management of Sepsis and Septic Shock 2021)

## Annotations

- Classes: 1908; named individuals: 578 (578 reuse a class IRI)
- With definition: 85.1%
- With synonym: 98.2% (with a synonym that differs from the label: 73.0%)
- With standard cross-reference (hasDbXref, SKOS match): 0.2%
- With a source reference in a custom annotation: 93.8%
- Source reference targets: {'http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#': 1572, 'http://purl.obolibrary.org/obo/': 78, 'http://purl.bioontology.org/ontology/MESH/': 59, 'http://purl.bioontology.org/ontology/SNOMEDCT/': 28, 'free text': 17, 'http://identifiers.org/hgnc/': 11, 'http://purl.bioontology.org/ontology/OMIM/': 7, 'http://purl.jp/bio/4/id/': 6}

## Coverage: sepsis3_definition

Candidate coverage 24/55 (43.6%) before manual adjudication. Tiers: {'exact': 21, 'core': 1, 'fuzzy': 2, 'related': 7, 'none': 24}.
Of the covered concepts, 21 map to leaf classes and 0 take part in a class relation; 2 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 5 | 10 | 50.0% |
| coagulation | 1 | 1 | 100.0% |
| condition | 2 | 2 | 100.0% |
| infection | 1 | 3 | 33.3% |
| liver | 1 | 1 | 100.0% |
| metabolic | 2 | 3 | 66.7% |
| neurological | 1 | 3 | 33.3% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 2 | 6 | 33.3% |
| respiratory | 5 | 11 | 45.5% |
| score | 2 | 10 | 20.0% |
| temporal | 0 | 1 | 0.0% |
| treatment | 0 | 1 | 0.0% |
| vital | 2 | 2 | 100.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis | exact | Sepsis | no |
| Septic shock | exact | Septic Shock | yes |
| Suspected infection | none |  |  |
| Antibiotic | exact | Antibiotic | no |
| Blood culture | related | Cell Culture Procedure | yes |
| Organ dysfunction | related | Multiple Organ Dysfunction Syndrome | yes |
| SOFA score | exact | Sequential Organ Failure Assessment | yes |
| Baseline SOFA score | none |  |  |
| Increase in SOFA score of 2 points or more | none |  |  |
| Brain SOFA subscore | none |  |  |
| Glasgow Coma Scale | exact | Glasgow Coma Scale | yes |
| Delirium | related | Delirium Assessment | no |
| Respiratory SOFA subscore | none |  |  |
| PaO2/FiO2 ratio | fuzzy | Partial Pressure Arterial Oxygen to Fraction Inspired Oxygen Ratio Measurement | yes |
| Arterial partial pressure of oxygen | exact | Partial Pressure of Oxygen Measurement | yes |
| Fraction of inspired oxygen | related | Partial Pressure Arterial Oxygen to Fraction Inspired Oxygen Ratio Measurement | yes |
| SpO2/FiO2 ratio | none |  |  |
| Peripheral oxygen saturation | exact | Oxygen Saturation | yes |
| Advanced respiratory support | none |  |  |
| Mechanical ventilation | fuzzy | Invasive Mechanical Ventilator | yes |
| Non-invasive ventilation | none |  |  |
| Continuous positive airway pressure | none |  |  |
| High-flow nasal cannula | related | High Flow Oxygen Nnasal Cannula | yes |
| Extracorporeal membrane oxygenation | exact | Extracorporeal Membrane Oxygenation | yes |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | exact | Mean Arterial Pressure | yes |
| Norepinephrine | exact | Norepinephrine, DL- | yes |
| Epinephrine | exact | Epinephrine | yes |
| Dopamine | exact | Dopamin, DL- | yes |
| Vasopressor | exact | Vasopressor | no |
| Inotrope | none |  |  |
| Mechanical circulatory support | none |  |  |
| Intra-aortic balloon pump | none |  |  |
| Left ventricular assist device | none |  |  |
| Liver SOFA subscore | none |  |  |
| Total bilirubin | exact | Total Bilirubin Measurement | yes |
| Kidney SOFA subscore | none |  |  |
| Serum creatinine | core | Serum Creatinine Measurement | yes |
| Urine output | none |  |  |
| Oliguria | none |  |  |
| Anuria | none |  |  |
| Renal replacement therapy | related | Hemodialysis Clearance | yes |
| Serum potassium | exact | Potassium Measurement | yes |
| Arterial pH | none |  |  |
| Serum bicarbonate | exact | Serum Bicarbonate | yes |
| Hemostasis SOFA subscore | none |  |  |
| Platelet count | exact | Platelet Count | yes |
| qSOFA score | exact | Quick Sequential Organ Failure Assessment | yes |
| Respiratory rate | exact | Respiratory Rate | yes |
| Altered mentation | none |  |  |
| Systolic blood pressure | exact | Systolic Blood Pressure | yes |
| Serum lactate | exact | Lactate | yes |
| Hypotension | none |  |  |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | related | Neonatal Sepsis, Early-Onset | yes |

## Coverage: mimic_sepsis_variables

Candidate coverage 45/78 (57.7%) before manual adjudication. Tiers: {'exact': 39, 'core': 6, 'fuzzy': 0, 'related': 6, 'none': 27}.
Of the covered concepts, 37 map to leaf classes and 0 take part in a class relation; 7 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| blood_gas | 3 | 8 | 37.5% |
| demographic | 4 | 5 | 80.0% |
| hemodynamic | 0 | 5 | 0.0% |
| laboratory | 24 | 29 | 82.8% |
| microbiology | 1 | 2 | 50.0% |
| neurological | 2 | 2 | 100.0% |
| outcome | 2 | 3 | 66.7% |
| renal | 0 | 1 | 0.0% |
| respiratory | 0 | 11 | 0.0% |
| score | 1 | 1 | 100.0% |
| treatment | 2 | 4 | 50.0% |
| vital | 6 | 7 | 85.7% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Oxygen Flow Device | none |  |  |
| Oxygen Flow | related | High Flow Oxygen Nnasal Cannula | yes |
| Oxygen Flow Rate (Additional Cannula) | none |  |  |
| Oxygen Flow Rate | none |  |  |
| Height | none |  |  |
| Weight | exact | Body Weight | yes |
| Richmond-RAS Scale | exact | Richmond Agitation-Sedation Scale | yes |
| Heart Rate | exact | Heart Rate | yes |
| Systolic Blood Pressure | exact | Systolic Blood Pressure | yes |
| Diastolic Blood Pressure | exact | Diastolic Blood Pressure | yes |
| Mean Arterial Pressure | exact | Mean Arterial Pressure | yes |
| Respiratory Rate | exact | Respiratory Rate | yes |
| SpO2 | exact | Oxygen Saturation | yes |
| Body Temperature | related | Management of Body Temperature | yes |
| Central Venous Pressure | none |  |  |
| Pulmonary artery systolic pressure | none |  |  |
| Pulmonary artery diastolic pressure | none |  |  |
| Mean pulmonary artery pressure | none |  |  |
| Cardiac Index | none |  |  |
| FiO2 | related | Partial Pressure Arterial Oxygen to Fraction Inspired Oxygen Ratio Measurement | yes |
| PEEP | none |  |  |
| Tidal Volume | none |  |  |
| Minute Volume | none |  |  |
| Mean Airway Pressure | none |  |  |
| Peak Inspiratory Pressure | none |  |  |
| Plateau Pressure | none |  |  |
| Potassium | exact | Potassium Measurement | yes |
| Sodium | exact | Sodium Measurement | yes |
| Chloride | exact | Chloride Measurement | yes |
| Glucose | core | Blood Glucose | yes |
| Creatinine | core | Serum Creatinine Measurement | yes |
| Magnesium | exact | Magnesium Measurement | yes |
| Calcium Non-Ionized | none |  |  |
| Calcium Ionized | exact | Ionized Calcium Measurement | yes |
| Calcium Total | core | Calcium Measurement | no |
| Total CO2 | core | Carbon Dioxide Measurement | yes |
| AST | exact | Aspartate Aminotransferase Measurement | yes |
| ALT | exact | Alanine Aminotransferase Measurement | yes |
| Total Bilirubin | exact | Total Bilirubin Measurement | yes |
| Direct Bilirubin | exact | Direct Bilirubin Measurement | yes |
| Total Protein | core | Protein | no |
| Albumin | exact | Albumin Measurement | yes |
| Troponin | related | TNNI3 Gene | yes |
| C-Reactive Protein | exact | C-Reactive Protein | yes |
| Hemoglobin | exact | Hemoglobin Measurement | yes |
| Hematocrit | none |  |  |
| White Blood Cells | exact | Leukocyte Count | no |
| Red Blood Cells | exact | Red Blood Cells Product | no |
| Platelet Count | exact | Platelet Count | yes |
| Prothrombin Time | exact | Prothrombin Time | yes |
| Partial Thromboplastin Time | none |  |  |
| Activated Clotting Time | none |  |  |
| International Normalized Ratio | exact | International Normalized Ratio | yes |
| Arterial O2 Pressure | exact | Partial Pressure of Oxygen Measurement | yes |
| Arterial CO2 Pressure | related | PpvCO2 and PaCO2 Difference | yes |
| Arterial Base Excess | none |  |  |
| Lactic Acid | exact | Lactate | yes |
| HCO3 | core | Serum Bicarbonate | yes |
| ETCO2 | none |  |  |
| Central Venous O2 Saturation | none |  |  |
| Arterial pH | none |  |  |
| Lactate | exact | Lactate | yes |
| Urea Nitrogen | exact | Blood Urea Nitrogen Measurement | yes |
| Glasgow Coma Score | exact | Glasgow Coma Scale | yes |
| Age | exact | Age | no |
| Sex | exact | Gender | no |
| Charlson Comorbidity Index | exact | Charlson Comorbidity Index | yes |
| Mechanical ventilation | none |  |  |
| Antibiotic | exact | Antibiotic | no |
| Intravenous fluid | none |  |  |
| Vasopressor | exact | Vasopressor | no |
| Urine output | none |  |  |
| Blood culture | related | Cell Culture Procedure | yes |
| Microbiology test | exact | Microbiology Test | yes |
| In-hospital mortality | exact | Mortality Rate | yes |
| Length of stay | none |  |  |
| Septic shock | exact | Septic Shock | yes |
| SOFA score | exact | Sequential Organ Failure Assessment | yes |

## Coverage: ssc2026_concepts

Candidate coverage 21/112 (18.8%) before manual adjudication. Tiers: {'exact': 20, 'core': 0, 'fuzzy': 1, 'related': 10, 'none': 81}.
Of the covered concepts, 18 map to leaf classes and 0 take part in a class relation; 2 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| VTE prophylaxis | 2 | 4 | 50.0% |
| adjunctive therapies | 1 | 20 | 5.0% |
| antimicrobials | 3 | 16 | 18.8% |
| diagnostics | 2 | 7 | 28.6% |
| fluids | 1 | 7 | 14.3% |
| goals of care | 0 | 4 | 0.0% |
| hemodynamic management | 0 | 3 | 0.0% |
| initial resuscitation | 1 | 4 | 25.0% |
| inotropes | 1 | 2 | 50.0% |
| recovery | 0 | 10 | 0.0% |
| screening | 2 | 8 | 25.0% |
| site of care | 0 | 1 | 0.0% |
| source control | 0 | 1 | 0.0% |
| vasopressors | 4 | 10 | 40.0% |
| ventilation | 4 | 15 | 26.7% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis performance improvement program | none |  |  |
| Code sepsis | none |  |  |
| Sepsis screening | none |  |  |
| Prehospital sepsis screening | none |  |  |
| National Early Warning Score | none |  |  |
| Modified Early Warning Score | none |  |  |
| SIRS criteria | exact | Systemic Inflammatory Response Syndrome | yes |
| qSOFA score | exact | Quick Sequential Organ Failure Assessment | yes |
| Host response diagnostic test | none |  |  |
| Blood culture | related | Cell Culture Procedure | yes |
| Blood lactate | exact | Lactate | yes |
| Serial lactate measurement | none |  |  |
| Capillary refill time | related | Delayed Capillary Refill Time | yes |
| Crystalloid | none |  |  |
| Mean arterial pressure | exact | Mean Arterial Pressure | yes |
| Intensive care unit admission | related | Intensive Care Unit Admission Status | yes |
| Antimicrobial therapy | exact | Antibiotic | no |
| Time to antimicrobials | none |  |  |
| Prehospital antimicrobial administration | none |  |  |
| Procalcitonin | exact | Procalcitonin | yes |
| Source control | none |  |  |
| Multidrug-resistant organism | none |  |  |
| Methicillin-resistant Staphylococcus aureus | none |  |  |
| Empiric antimicrobial coverage | none |  |  |
| Combination antimicrobial therapy | none |  |  |
| Anaerobic coverage | none |  |  |
| Antifungal therapy | none |  |  |
| Candida biomarker | none |  |  |
| Antiviral therapy | exact | Antiviral Agent | no |
| Rapid pathogen diagnostic test | none |  |  |
| Upper respiratory tract surveillance | none |  |  |
| Prolonged beta-lactam infusion | none |  |  |
| Therapeutic drug monitoring | none |  |  |
| Pharmacokinetics | exact | Pharmacokinetics | yes |
| Antimicrobial de-escalation | none |  |  |
| Antimicrobial duration | none |  |  |
| Selective digestive decontamination | none |  |  |
| Balanced crystalloid | none |  |  |
| Normal saline | none |  |  |
| Albumin | exact | Albumin Measurement | yes |
| Hydroxyethyl starch | none |  |  |
| Gelatin | none |  |  |
| Fluid responsiveness | none |  |  |
| Fluid resuscitation | none |  |  |
| Cardiac output monitoring | none |  |  |
| Invasive blood pressure monitoring | none |  |  |
| Norepinephrine | exact | Norepinephrine, DL- | yes |
| Dopamine | exact | Dopamin, DL- | yes |
| Vasopressin | exact | Arginine-Vasopressin | yes |
| Selepressin | none |  |  |
| Angiotensin II | none |  |  |
| Epinephrine | exact | Epinephrine | yes |
| Terlipressin | none |  |  |
| Methylene blue | none |  |  |
| Peripheral vasopressor administration | none |  |  |
| Dobutamine | exact | Dobutamine | yes |
| Levosimendan | none |  |  |
| Midodrine | none |  |  |
| Beta-blocker | none |  |  |
| Oxygen saturation | exact | Oxygen Saturation | yes |
| Arterial blood gas | exact | Arterial Blood Gas Measurement | yes |
| Fraction of inspired oxygen | related | Partial Pressure Arterial Oxygen to Fraction Inspired Oxygen Ratio Measurement | yes |
| High-flow nasal cannula | related | High Flow Oxygen Nnasal Cannula | yes |
| Noninvasive ventilation | none |  |  |
| Awake prone positioning | none |  |  |
| Acute respiratory distress syndrome | none |  |  |
| Low tidal volume ventilation | none |  |  |
| Plateau pressure | none |  |  |
| Positive end-expiratory pressure | none |  |  |
| Recruitment manoeuvre | none |  |  |
| Prone ventilation | none |  |  |
| Neuromuscular blocking agent | none |  |  |
| Venovenous ECMO | exact | Extracorporeal Membrane Oxygenation | yes |
| Mechanical ventilation | fuzzy | Invasive Mechanical Ventilator | yes |
| Corticosteroid | related | Dexamethasone | yes |
| Antipyretic therapy | none |  |  |
| Surface cooling | none |  |  |
| Vitamin C | related | Vitamin K-Dependent Protein C | yes |
| Vitamin D | related | GC Gene | yes |
| Thiamine | none |  |  |
| Intravenous immunoglobulin | none |  |  |
| Blood purification | none |  |  |
| Polymyxin B hemoperfusion | none |  |  |
| XueBiJing | none |  |  |
| Stress ulcer prophylaxis | related | Ceftaroline Fosamil | yes |
| Probiotics | none |  |  |
| Red blood cell transfusion | none |  |  |
| Erythropoietin | exact | Erythropoietin | yes |
| Enteral nutrition | none |  |  |
| Insulin therapy | none |  |  |
| Sodium bicarbonate | none |  |  |
| Acute kidney injury | none |  |  |
| Renal replacement therapy | none |  |  |
| Active fluid removal | none |  |  |
| Venous thromboembolism prophylaxis | related | Anticoagulant Agent | no |
| Low molecular weight heparin | exact | Low Molecular Weight Heparin | no |
| Unfractionated heparin | exact | Heparin | yes |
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

Candidate coverage 21/38 (55.3%) before manual adjudication. Tiers: {'exact': 18, 'core': 1, 'fuzzy': 2, 'related': 4, 'none': 13}.
Of the covered concepts, 18 map to leaf classes and 0 take part in a class relation; 2 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 6 | 7 | 85.7% |
| coagulation | 1 | 1 | 100.0% |
| condition | 2 | 2 | 100.0% |
| infection | 1 | 3 | 33.3% |
| liver | 1 | 1 | 100.0% |
| metabolic | 1 | 1 | 100.0% |
| neurological | 1 | 2 | 50.0% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 1 | 2 | 50.0% |
| respiratory | 3 | 4 | 75.0% |
| score | 2 | 10 | 20.0% |
| temporal | 0 | 1 | 0.0% |
| treatment | 0 | 1 | 0.0% |
| vital | 2 | 2 | 100.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis | exact | Sepsis | no |
| Septic shock | exact | Septic Shock | yes |
| Suspected infection | none |  |  |
| Antibiotic | exact | Antibiotic | no |
| Blood culture | related | Cell Culture Procedure | yes |
| Organ dysfunction | related | Multiple Organ Dysfunction Syndrome | yes |
| SOFA score | exact | Sequential Organ Failure Assessment | yes |
| Baseline SOFA score | none |  |  |
| Increase in SOFA score of 2 points or more | none |  |  |
| Respiratory SOFA subscore | none |  |  |
| Arterial partial pressure of oxygen | exact | Partial Pressure of Oxygen Measurement | yes |
| Fraction of inspired oxygen | related | Partial Pressure Arterial Oxygen to Fraction Inspired Oxygen Ratio Measurement | yes |
| PaO2/FiO2 ratio | fuzzy | Partial Pressure Arterial Oxygen to Fraction Inspired Oxygen Ratio Measurement | yes |
| Mechanical ventilation | fuzzy | Invasive Mechanical Ventilator | yes |
| Coagulation SOFA subscore | none |  |  |
| Platelet count | exact | Platelet Count | yes |
| Liver SOFA subscore | none |  |  |
| Total bilirubin | exact | Total Bilirubin Measurement | yes |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | exact | Mean Arterial Pressure | yes |
| Dopamine | exact | Dopamin, DL- | yes |
| Dobutamine | exact | Dobutamine | yes |
| Epinephrine | exact | Epinephrine | yes |
| Norepinephrine | exact | Norepinephrine, DL- | yes |
| Vasopressor | exact | Vasopressor | no |
| Central nervous system SOFA subscore | none |  |  |
| Glasgow Coma Scale | exact | Glasgow Coma Scale | yes |
| Renal SOFA subscore | none |  |  |
| Serum creatinine | core | Serum Creatinine Measurement | yes |
| Urine output | none |  |  |
| qSOFA score | exact | Quick Sequential Organ Failure Assessment | yes |
| Respiratory rate | exact | Respiratory Rate | yes |
| Altered mentation | none |  |  |
| Systolic blood pressure | exact | Systolic Blood Pressure | yes |
| Serum lactate | exact | Lactate | yes |
| Hypotension | none |  |  |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | related | Neonatal Sepsis, Early-Onset | yes |

## Coverage: ssc2021_concepts

Candidate coverage 18/68 (26.5%) before manual adjudication. Tiers: {'exact': 17, 'core': 1, 'fuzzy': 0, 'related': 8, 'none': 42}.
Of the covered concepts, 13 map to leaf classes and 0 take part in a class relation; 2 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| additional therapies | 2 | 15 | 13.3% |
| hemodynamic management | 5 | 13 | 38.5% |
| infection | 6 | 13 | 46.2% |
| initial resuscitation | 2 | 9 | 22.2% |
| long-term outcomes | 0 | 3 | 0.0% |
| screening | 2 | 5 | 40.0% |
| ventilation | 1 | 10 | 10.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis screening | none |  |  |
| qSOFA score | core | Quick Sequential Organ Failure Assessment | yes |
| SIRS criteria | exact | Systemic Inflammatory Response Syndrome | yes |
| National Early Warning Score | none |  |  |
| Modified Early Warning Score | none |  |  |
| Blood lactate | exact | Lactate | yes |
| Crystalloid | none |  |  |
| Passive leg raising | none |  |  |
| Stroke volume variation | none |  |  |
| Pulse pressure variation | related | PpvCO2 and PaCO2 Difference | yes |
| Echocardiography | none |  |  |
| Capillary refill time | related | Delayed Capillary Refill Time | yes |
| Mean arterial pressure | exact | Mean Arterial Pressure | yes |
| ICU admission | related | Intensive Care Unit Admission Status | yes |
| Antimicrobial therapy | exact | Antibiotic | no |
| Procalcitonin | exact | Procalcitonin | yes |
| Methicillin-resistant Staphylococcus aureus | none |  |  |
| Multidrug resistance | none |  |  |
| Antifungal agent | exact | Antifungal Agent | no |
| Antiviral agent | exact | Antiviral Agent | no |
| Beta-lactam antibiotic | exact | Beta-Lactam Antibiotic | no |
| Prolonged infusion | none |  |  |
| Pharmacokinetics | exact | Pharmacokinetics | yes |
| Source control | none |  |  |
| Intravascular device removal | none |  |  |
| Antimicrobial de-escalation | none |  |  |
| Antimicrobial duration | none |  |  |
| Balanced crystalloid | none |  |  |
| Normal saline | none |  |  |
| Albumin | exact | Albumin Measurement | yes |
| Hydroxyethyl starch | none |  |  |
| Gelatin | none |  |  |
| Norepinephrine | exact | Norepinephrine, DL- | yes |
| Vasopressin | exact | Arginine-Vasopressin | yes |
| Epinephrine | exact | Epinephrine | yes |
| Terlipressin | none |  |  |
| Dobutamine | exact | Dobutamine | yes |
| Levosimendan | none |  |  |
| Invasive arterial blood pressure monitoring | none |  |  |
| Peripheral vasopressor administration | none |  |  |
| Oxygen therapy | none |  |  |
| High-flow nasal oxygen | related | High Flow Oxygen Nnasal Cannula | yes |
| Non-invasive ventilation | none |  |  |
| Acute respiratory distress syndrome | none |  |  |
| Low tidal volume ventilation | none |  |  |
| Plateau pressure | none |  |  |
| Positive end-expiratory pressure | none |  |  |
| Prone positioning | none |  |  |
| Neuromuscular blocking agent | none |  |  |
| Extracorporeal membrane oxygenation | exact | Extracorporeal Membrane Oxygenation | yes |
| Corticosteroid | related | Dexamethasone | yes |
| Blood purification | none |  |  |
| Red blood cell transfusion | none |  |  |
| Intravenous immunoglobulin | related | B-Cell Antigen Receptor Complex-Associated Protein Alpha Chain | yes |
| Stress ulcer prophylaxis | none |  |  |
| Venous thromboembolism prophylaxis | related | Anticoagulant Agent | no |
| Low molecular weight heparin | exact | Low Molecular Weight Heparin | no |
| Unfractionated heparin | exact | Heparin | yes |
| Renal replacement therapy | none |  |  |
| Acute kidney injury | none |  |  |
| Insulin therapy | none |  |  |
| Vitamin C | related | Vitamin K-Dependent Protein C | yes |
| Sodium bicarbonate | none |  |  |
| Metabolic acidosis | none |  |  |
| Enteral nutrition | none |  |  |
| Goals of care | none |  |  |
| Palliative care | none |  |  |
| Post-sepsis follow-up | none |  |  |

# Fitness-for-use audit: STO-DRAFT

## Metadata (FAIR- and OBO Foundry-oriented)

| Check | FAIR | OBO Foundry | Result | Value | Source |
|---|---|---|---|---|---|
| Is a usage license declared? | R1.1 | FP 001 Open | pass | CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) | KG-BioPortal onto_stats.yaml |
| Is a version declared? | F2/R1 | FP 004 Versioning | pass | 2017-11-01 | KG-BioPortal onto_stats.yaml |
| Is the release status production rather than alpha/beta? | R1 |  | unknown |  |  |
| Is there a publication describing the ontology? | R1.2 | FP 008 Documentation | unknown |  |  |
| Is there a homepage or repository? | F2 | FP 008 Documentation | unknown |  |  |
| Is a contact listed? | R1 | FP 011 Locus of authority | unknown |  |  |
| Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)? | F1 | FP 003 URI/Identifier space | fail | http://www.semanticweb.org/ontologies/STO.owl# | computed |
| Has it been updated in the last 24 months? |  | FP 016 Maintenance | unknown |  | computed |

Passed 2 of 8 checks (5 could not be assessed from the input).

## Logical consistency (told-axiom check)

Not decided: KGX input does not carry the logical axioms. Use a DL reasoner (HermiT, ELK).

## Structure

- Classes: 1735 (0 deprecated); subclass links: 1959
- Roots: Stroke (8 children)
- Orphan classes (no parent, no child): 24
- Depth: max 12, mean 5.27, median 5
- Leaves: 1328 (77.6%); mean children of non-leaf classes: 5.11
- Single-child classes: 78; classes with >25 children: 3
- Multi-parent classes: 157; cycles: 0
- Properties: 24; class-to-class relations beyond subclass: 2006 (classes involved: 1712)

Namespaces of classes:

- `http://www.semanticweb.org/ontologies/STO.owl#`: 1706
- `http://mre.zcu.cz/ontology/nihss.owl#`: 18
- `http://www.semanticweb.org/ontologies/2015/11/CVAO#`: 9
- `HP:`: 1
- `http://webprotege.stanford.edu/`: 1

### Top-level branches

| Branch | Under | Descendants | Leaf share | Max depth |
|---|---|---|---|---|
| Stroke type | Stroke | 736 | 76.2% | 12 |
| Diagnosis | Stroke | 472 | 84.7% | 10 |
| Treatment | Stroke | 219 | 71.7% | 8 |
| Risk factor | Stroke | 170 | 78.8% | 9 |
| Stroke prevention | Stroke | 118 | 78.8% | 8 |
| Model of stroke | Stroke | 71 | 76.1% | 6 |
| Comorbidity | Stroke | 65 | 73.8% | 9 |
| Complication | Stroke | 13 | 84.6% | 11 |

### Hollow categories (leaf classes near the top whose sibling categories have content): 91

- depth 2: **Dehydration** (under Complication)
- depth 2: **Gastrointestinal bleeding** (under Complication)
- depth 2: **Oxygen desaturation** (under Complication)
- depth 2: **Pneumonia** (under Complication)
- depth 2: **Urinary tract infection** (under Complication)
- depth 2: **Computer model of stroke** (under Model of stroke)
- depth 2: **In silico model of stroke** (under Model of stroke)
- depth 2: **In vitro model of stroke** (under Model of stroke)
- depth 2: **In vivo model of stroke** (under Model of stroke)
- depth 2: **Mathematical model of stroke** (under Model of stroke)
- depth 2: **Model of stroke care** (under Model of stroke)
- depth 2: **Network model of stroke** (under Model of stroke)
- depth 2: **Porcine ischemic stroke model** (under Model of stroke)
- depth 2: **Semantic model of stroke** (under Model of stroke)
- depth 3: **Cardiac imaging biomarkers of stroke** (under Biomarkers in the diagnosis of stroke)
- depth 3: **Electrophysiological biomarkers of stroke** (under Biomarkers in the diagnosis of stroke)
- depth 3: **Histological biomarkers of stroke** (under Biomarkers in the diagnosis of stroke)
- depth 3: **Physical biomarkers of stroke** (under Biomarkers in the diagnosis of stroke)
- depth 3: **Human adipose stromal cell** (under Cell culture model of stroke)
- depth 3: **Human neural stem cell** (under Cell culture model of stroke)
- depth 3: **Induced pluripotent stem cell derived neural stem cell** (under Cell culture model of stroke)
- depth 3: **glial cell line derived neurotrophic factor** (under Cell culture model of stroke)
- depth 3: **Electrocardiographic abnormality** (under Complication, Prestroke comorbidity)
- depth 3: **Stroke team** (under Evaluation of stroke)
- depth 3: **Telemedicine** (under Evaluation of stroke)
- depth 3: **Telestroke** (under Evaluation of stroke)
- depth 3: **Airway breathing circulation control** (under General treatment of stroke)
- depth 3: **Cardiac Monitoring** (under General treatment of stroke)
- depth 3: **Temperature control** (under General treatment of stroke)
- depth 3: **Treatment of pain and anxiety** (under General treatment of stroke)
- depth 3: **Pediatric hemorrhagic stroke** (under Intracranial hemorrhage)
- depth 3: **Subarachnoid hemorrhage** (under Intracranial hemorrhage)
- depth 3: **Cryptogenic stroke** (under Ischemic stroke)
- depth 3: **Pediatric ischemic stroke** (under Ischemic stroke)
- depth 3: **Binge alcohol drinking** (under Modifiable risk factors)
- depth 3: **Carotid artery stenosis** (under Modifiable risk factors)
- depth 3: **Endothelial dysfunction** (under Modifiable risk factors)
- depth 3: **Estrogen replacement therapy** (under Modifiable risk factors)
- depth 3: **History of Transient ischemic attack** (under Modifiable risk factors)
- depth 3: **Hyperuricemia** (under Modifiable risk factors)
- depth 3: **Hypoxemia** (under Modifiable risk factors)
- depth 3: **Obstructive sleep apnea** (under Modifiable risk factors)
- depth 3: **Oral contraceptive pill** (under Modifiable risk factors)
- depth 3: **Sedentary lifestyle** (under Modifiable risk factors)
- depth 3: **Smoking** (under Modifiable risk factors)
- depth 3: **Snoring** (under Modifiable risk factors)
- depth 3: **Tobacco use** (under Modifiable risk factors)
- depth 3: **chronic kidney insufficiency** (under Modifiable risk factors)
- depth 3: **Age factor** (under Nonmodifiable risk factors)
- depth 3: **Family history of stroke** (under Nonmodifiable risk factors)
- depth 3: **Gender** (under Nonmodifiable risk factors)
- depth 3: **Geographic area** (under Nonmodifiable risk factors)
- depth 3: **Low birth weight** (under Nonmodifiable risk factors)
- depth 3: **Race** (under Nonmodifiable risk factors)
- depth 3: **Jak-Stat signaling pathway** (under Pathway)
- depth 3: **Mitogen-Activated Protein Kinase Signaling Pathway** (under Pathway)
- depth 3: **Notch signaling pathway** (under Pathway)
- depth 3: **Toll-like receptor signaling pathway** (under Pathway)
- depth 3: **angiopoietin signaling pathway** (under Pathway)
- depth 3: **brain-derived neurotrophic factor signaling pathway** (under Pathway)
- depth 3: **c-Jun N-terminal kinases MAPK signaling pathway** (under Pathway)
- depth 3: **chemokine (C-C motif) ligand 2 signaling pathway** (under Pathway)
- depth 3: **endoplasmic reticulum stress - the unfolded protein response pathway** (under Pathway)
- depth 3: **homocysteine metabolic pathway** (under Pathway)
- depth 3: **immune response pathway** (under Pathway)
- depth 3: **inflammatory response pathway** (under Pathway)
- depth 3: **lipid metabolic pathway** (under Pathway)
- depth 3: **mTOR signaling pathway** (under Pathway)
- depth 3: **necrosis pathway** (under Pathway)
- depth 3: **nuclear factor kappa B signaling pathway** (under Pathway)
- depth 3: **nuclear factor, erythroid 2 like 2 signaling pathway** (under Pathway)
- depth 3: **oxidative stress response pathway** (under Pathway)
- depth 3: **p38 MAPK signaling pathway** (under Pathway)
- depth 3: **phosphatidylinositol 3-kinase-Akt signaling pathway** (under Pathway)
- depth 3: **retinoic acid signaling pathway** (under Pathway)
- depth 3: **Low hemoglobin level** (under Prestroke comorbidity)
- depth 3: **Poor nutritional status** (under Prestroke comorbidity)
- depth 3: **Prior stroke** (under Prestroke comorbidity)
- depth 3: **Renal dysfunction** (under Prestroke comorbidity)
- depth 3: **Risk factor reduction** (under Primary prevention of stroke)
- depth 3: **Screening for sleep apnea** (under Primary prevention of stroke)
- depth 3: **Self monitoring of blood pressure** (under Primary prevention of stroke)
- depth 3: **Carotid revascularization** (under Secondary prevention of stroke)
- depth 3: **Chronic blood transfusion** (under Secondary prevention of stroke)
- depth 3: **Measurement of body mass index** (under Secondary prevention of stroke)
- depth 3: **Nutritional counseling** (under Secondary prevention of stroke)
- depth 3: **Carotid endarterectomy** (under Secondary prevention of stroke, Treatment of ischemic stroke)
- depth 3: **Procoagulant medications** (under Treatment of hemorrhagic stroke)
- depth 3: **Recombinant Activated Factor VII** (under Treatment of hemorrhagic stroke)
- depth 3: **Treatment of fibrinolize** (under Treatment of hemorrhagic stroke)
- depth 3: **Bone marrow stromal cell therapy** (under Treatment of ischemic stroke)

## Labels

- Missing labels: 1; duplicate labels: 7
- Casing: {'Title Case': 120, 'Sentence case': 1103, 'mixed': 37}
- underscore: 9 (e.g. result_from, preceded_by, part_of, result_in)
- double space: 4 (e.g. Deficiency of  protein C, Ipsilateral third cranial nerve  palsy, Deficiency of  protein S, Injection of tPA  using catheter)
- Duplicate examples: [['Interleukin 6', 'interleukin 6'], ['Phenylpropanolamine', 'Phenylpropanolamine'], ['Barbiturate', 'Barbiturate'], ['Heroin', 'Heroin'], ['Heart failure', 'Heart failure']]

## Annotations

Not assessed: the input format (KGX) does not carry definitions or synonyms reliably. Run on the OWL file.

## Coverage: sepsis3_definition

Candidate coverage 7/55 (12.7%) before manual adjudication. Tiers: {'exact': 7, 'core': 0, 'fuzzy': 0, 'related': 2, 'none': 46}.
Of the covered concepts, 7 map to leaf classes and 7 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 1 | 10 | 10.0% |
| coagulation | 1 | 1 | 100.0% |
| condition | 0 | 2 | 0.0% |
| infection | 0 | 3 | 0.0% |
| liver | 1 | 1 | 100.0% |
| metabolic | 0 | 3 | 0.0% |
| neurological | 2 | 3 | 66.7% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 0 | 6 | 0.0% |
| respiratory | 1 | 11 | 9.1% |
| score | 0 | 10 | 0.0% |
| temporal | 0 | 1 | 0.0% |
| treatment | 0 | 1 | 0.0% |
| vital | 1 | 2 | 50.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis | none |  |  |
| Septic shock | none |  |  |
| Suspected infection | none |  |  |
| Antibiotic | none |  |  |
| Blood culture | related | Cell culture model of stroke | no |
| Organ dysfunction | none |  |  |
| SOFA score | none |  |  |
| Baseline SOFA score | none |  |  |
| Increase in SOFA score of 2 points or more | none |  |  |
| Brain SOFA subscore | none |  |  |
| Glasgow Coma Scale | exact | Glasgow Coma Scale | yes |
| Delirium | exact | Delirium | yes |
| Respiratory SOFA subscore | none |  |  |
| PaO2/FiO2 ratio | none |  |  |
| Arterial partial pressure of oxygen | none |  |  |
| Fraction of inspired oxygen | none |  |  |
| SpO2/FiO2 ratio | none |  |  |
| Peripheral oxygen saturation | exact | Oxygen saturation | yes |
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
| Total bilirubin | exact | Serum bilirubin | yes |
| Kidney SOFA subscore | none |  |  |
| Serum creatinine | none |  |  |
| Urine output | none |  |  |
| Oliguria | none |  |  |
| Anuria | none |  |  |
| Renal replacement therapy | none |  |  |
| Serum potassium | related | High potassium intake | yes |
| Arterial pH | none |  |  |
| Serum bicarbonate | none |  |  |
| Hemostasis SOFA subscore | none |  |  |
| Platelet count | exact | Platelet count | yes |
| qSOFA score | none |  |  |
| Respiratory rate | exact | Respiratory rate | yes |
| Altered mentation | none |  |  |
| Systolic blood pressure | none |  |  |
| Serum lactate | none |  |  |
| Hypotension | exact | Hypotension | yes |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: mimic_sepsis_variables

Candidate coverage 18/78 (23.1%) before manual adjudication. Tiers: {'exact': 14, 'core': 4, 'fuzzy': 0, 'related': 8, 'none': 52}.
Of the covered concepts, 18 map to leaf classes and 17 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| blood_gas | 0 | 8 | 0.0% |
| demographic | 3 | 5 | 60.0% |
| hemodynamic | 0 | 5 | 0.0% |
| laboratory | 11 | 29 | 37.9% |
| microbiology | 0 | 2 | 0.0% |
| neurological | 1 | 2 | 50.0% |
| outcome | 0 | 3 | 0.0% |
| renal | 0 | 1 | 0.0% |
| respiratory | 0 | 11 | 0.0% |
| score | 0 | 1 | 0.0% |
| treatment | 0 | 4 | 0.0% |
| vital | 3 | 7 | 42.9% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Oxygen Flow Device | none |  |  |
| Oxygen Flow | none |  |  |
| Oxygen Flow Rate (Additional Cannula) | none |  |  |
| Oxygen Flow Rate | none |  |  |
| Height | none |  |  |
| Weight | related | Low molecular weight heparins | yes |
| Richmond-RAS Scale | none |  |  |
| Heart Rate | none |  |  |
| Systolic Blood Pressure | none |  |  |
| Diastolic Blood Pressure | none |  |  |
| Mean Arterial Pressure | none |  |  |
| Respiratory Rate | exact | Respiratory rate | yes |
| SpO2 | exact | Oxygen saturation | yes |
| Body Temperature | exact | Body temperature | yes |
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
| Potassium | related | High potassium intake | yes |
| Sodium | related | Sodium intake | yes |
| Chloride | none |  |  |
| Glucose | core | blood glucose test | yes |
| Creatinine | none |  |  |
| Magnesium | exact | Magnesium | yes |
| Calcium Non-Ionized | none |  |  |
| Calcium Ionized | none |  |  |
| Calcium Total | related | calcium channel blockers | yes |
| Total CO2 | none |  |  |
| AST | none |  |  |
| ALT | none |  |  |
| Total Bilirubin | core | Serum bilirubin | yes |
| Direct Bilirubin | none |  |  |
| Total Protein | related | Deficiency of  protein C | yes |
| Albumin | core | Serum albumin | yes |
| Troponin | related | Elevated cardiac troponin | yes |
| C-Reactive Protein | exact | C reactive protein | yes |
| Hemoglobin | exact | Hemoglobin | yes |
| Hematocrit | related | Elevated hematocrit | yes |
| White Blood Cells | core | White blood cell | yes |
| Red Blood Cells | none |  |  |
| Platelet Count | exact | Platelet count | yes |
| Prothrombin Time | exact | Prothrombin time | yes |
| Partial Thromboplastin Time | exact | Partial thromboplastin time | yes |
| Activated Clotting Time | none |  |  |
| International Normalized Ratio | exact | International normalized ratio | yes |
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
| Glasgow Coma Score | exact | Glasgow Coma Scale | yes |
| Age | exact | Age | yes |
| Sex | exact | Gender | yes |
| Charlson Comorbidity Index | exact | Charlson Comorbidity Index | yes |
| Mechanical ventilation | none |  |  |
| Antibiotic | none |  |  |
| Intravenous fluid | none |  |  |
| Vasopressor | none |  |  |
| Urine output | none |  |  |
| Blood culture | related | Cell culture model of stroke | no |
| Microbiology test | none |  |  |
| In-hospital mortality | none |  |  |
| Length of stay | none |  |  |
| Septic shock | none |  |  |
| SOFA score | none |  |  |

## Coverage: ssc2026_concepts

Candidate coverage 8/112 (7.1%) before manual adjudication. Tiers: {'exact': 5, 'core': 1, 'fuzzy': 2, 'related': 4, 'none': 100}.
Of the covered concepts, 7 map to leaf classes and 8 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| VTE prophylaxis | 1 | 4 | 25.0% |
| adjunctive therapies | 2 | 20 | 10.0% |
| antimicrobials | 0 | 16 | 0.0% |
| diagnostics | 0 | 7 | 0.0% |
| fluids | 1 | 7 | 14.3% |
| goals of care | 0 | 4 | 0.0% |
| hemodynamic management | 1 | 3 | 33.3% |
| initial resuscitation | 0 | 4 | 0.0% |
| inotropes | 0 | 2 | 0.0% |
| recovery | 1 | 10 | 10.0% |
| screening | 0 | 8 | 0.0% |
| site of care | 0 | 1 | 0.0% |
| source control | 0 | 1 | 0.0% |
| vasopressors | 0 | 10 | 0.0% |
| ventilation | 2 | 15 | 13.3% |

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
| Blood culture | related | Cell culture model of stroke | no |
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
| Normal saline | related | Hypertonic Saline | yes |
| Albumin | core | Serum albumin | yes |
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
| Beta-blocker | exact | Esmolol | yes |
| Oxygen saturation | exact | Oxygen saturation | yes |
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
| Neuromuscular blocking agent | exact | Neuromuscular Blockade | yes |
| Venovenous ECMO | none |  |  |
| Mechanical ventilation | none |  |  |
| Corticosteroid | none |  |  |
| Antipyretic therapy | none |  |  |
| Surface cooling | none |  |  |
| Vitamin C | exact | Ascorbic acid | yes |
| Vitamin D | related | Vitamin D intake | yes |
| Thiamine | none |  |  |
| Intravenous immunoglobulin | none |  |  |
| Blood purification | none |  |  |
| Polymyxin B hemoperfusion | none |  |  |
| XueBiJing | none |  |  |
| Stress ulcer prophylaxis | none |  |  |
| Probiotics | none |  |  |
| Red blood cell transfusion | related | Chronic blood transfusion | yes |
| Erythropoietin | none |  |  |
| Enteral nutrition | none |  |  |
| Insulin therapy | fuzzy | Glycemic control | yes |
| Sodium bicarbonate | none |  |  |
| Acute kidney injury | none |  |  |
| Renal replacement therapy | none |  |  |
| Active fluid removal | none |  |  |
| Venous thromboembolism prophylaxis | none |  |  |
| Low molecular weight heparin | fuzzy | Low molecular weight heparins | yes |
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
| Rehabilitation | exact | Rehabilitation | no |
| Mental health support | none |  |  |
| Cognitive therapy | none |  |  |

## Coverage: sepsis3_definition_sofa1996

Candidate coverage 5/38 (13.2%) before manual adjudication. Tiers: {'exact': 5, 'core': 0, 'fuzzy': 0, 'related': 1, 'none': 32}.
Of the covered concepts, 5 map to leaf classes and 5 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 1 | 7 | 14.3% |
| coagulation | 1 | 1 | 100.0% |
| condition | 0 | 2 | 0.0% |
| infection | 0 | 3 | 0.0% |
| liver | 1 | 1 | 100.0% |
| metabolic | 0 | 1 | 0.0% |
| neurological | 1 | 2 | 50.0% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 0 | 2 | 0.0% |
| respiratory | 0 | 4 | 0.0% |
| score | 0 | 10 | 0.0% |
| temporal | 0 | 1 | 0.0% |
| treatment | 0 | 1 | 0.0% |
| vital | 1 | 2 | 50.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis | none |  |  |
| Septic shock | none |  |  |
| Suspected infection | none |  |  |
| Antibiotic | none |  |  |
| Blood culture | related | Cell culture model of stroke | no |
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
| Platelet count | exact | Platelet count | yes |
| Liver SOFA subscore | none |  |  |
| Total bilirubin | exact | Serum bilirubin | yes |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | none |  |  |
| Dopamine | none |  |  |
| Dobutamine | none |  |  |
| Epinephrine | none |  |  |
| Norepinephrine | none |  |  |
| Vasopressor | none |  |  |
| Central nervous system SOFA subscore | none |  |  |
| Glasgow Coma Scale | exact | Glasgow Coma Scale | yes |
| Renal SOFA subscore | none |  |  |
| Serum creatinine | none |  |  |
| Urine output | none |  |  |
| qSOFA score | none |  |  |
| Respiratory rate | exact | Respiratory rate | yes |
| Altered mentation | none |  |  |
| Systolic blood pressure | none |  |  |
| Serum lactate | none |  |  |
| Hypotension | exact | Hypotension | yes |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: ssc2021_concepts

Candidate coverage 6/68 (8.8%) before manual adjudication. Tiers: {'exact': 4, 'core': 1, 'fuzzy': 1, 'related': 3, 'none': 59}.
Of the covered concepts, 6 map to leaf classes and 6 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| additional therapies | 3 | 15 | 20.0% |
| hemodynamic management | 1 | 13 | 7.7% |
| infection | 0 | 13 | 0.0% |
| initial resuscitation | 1 | 9 | 11.1% |
| long-term outcomes | 0 | 3 | 0.0% |
| screening | 0 | 5 | 0.0% |
| ventilation | 1 | 10 | 10.0% |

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
| Echocardiography | exact | Echocardiogram | yes |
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
| Normal saline | related | Hypertonic Saline | yes |
| Albumin | core | Serum albumin | yes |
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
| Neuromuscular blocking agent | exact | Neuromuscular Blockade | yes |
| Extracorporeal membrane oxygenation | none |  |  |
| Corticosteroid | none |  |  |
| Blood purification | none |  |  |
| Red blood cell transfusion | related | Chronic blood transfusion | yes |
| Intravenous immunoglobulin | none |  |  |
| Stress ulcer prophylaxis | none |  |  |
| Venous thromboembolism prophylaxis | none |  |  |
| Low molecular weight heparin | fuzzy | Low molecular weight heparins | yes |
| Unfractionated heparin | none |  |  |
| Renal replacement therapy | none |  |  |
| Acute kidney injury | none |  |  |
| Insulin therapy | exact | Glycemic control | yes |
| Vitamin C | exact | Ascorbic acid | yes |
| Sodium bicarbonate | none |  |  |
| Metabolic acidosis | related | Mitochondrial myopathy, encephalopathy lactic acidosis and stroke like episodes | yes |
| Enteral nutrition | none |  |  |
| Goals of care | none |  |  |
| Palliative care | none |  |  |
| Post-sepsis follow-up | none |  |  |

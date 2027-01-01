# Fitness-for-use audit: CMO

## Metadata (FAIR- and OBO Foundry-oriented)

| Check | FAIR | OBO Foundry | Result | Value | Source |
|---|---|---|---|---|---|
| Is a usage license declared? | R1.1 | FP 001 Open | pass | https://creativecommons.org/licenses/by/4.0/ | KG-BioPortal onto_stats.yaml |
| Is a version declared? | F2/R1 | FP 004 Versioning | pass | 2026-11-28 | KG-BioPortal onto_stats.yaml |
| Is the release status production rather than alpha/beta? | R1 |  | unknown |  |  |
| Is there a publication describing the ontology? | R1.2 | FP 008 Documentation | unknown |  |  |
| Is there a homepage or repository? | F2 | FP 008 Documentation | unknown |  |  |
| Is a contact listed? | R1 | FP 011 Locus of authority | unknown |  |  |
| Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)? | F1 | FP 003 URI/Identifier space | fail | CMO: | computed |
| Has it been updated in the last 24 months? |  | FP 016 Maintenance | unknown |  | computed |

Passed 2 of 8 checks (5 could not be assessed from the input).

## Logical consistency (told-axiom check)

Not decided: KGX input does not carry the logical axioms. Use a DL reasoner (HermiT, ELK).

## Structure

- Classes: 4201 (0 deprecated); subclass links: 4875
- Roots: clinical measurement (27 children); blood vessel distensibility (1 children); calculated weight of islet beta cells in duodenal region of pancreas (1 children); calculated weight of islet beta cells in splenic region of pancreas (1 children); calculated voluntary body movement measurement (1 children); retinal outer layer thickness (1 children); retinal inner layer thickness (1 children); hippocampal formation ribonucleic acid level (1 children); medulla oblongata ribonucleic acid level (1 children); hippocampus proper ribonucleic acid level (2 children); telencephalon ribonucleic acid level (1 children); forebrain ribonucleic acid level (2 children); frontal cortex ribonucleic acid level (2 children); blood asymmetric dimethylarginine level (1 children); blood symmetric dimethylarginine level (1 children); midbrain ribonucleic acid level (3 children)
- Orphan classes (no parent, no child): 118
- Depth: max 13, mean 5.62, median 6
- Leaves: 2116 (51.8%); mean children of non-leaf classes: 2.48
- Single-child classes: 803; classes with >25 children: 4
- Multi-parent classes: 760; cycles: 0
- Properties: 1; class-to-class relations beyond subclass: 134 (classes involved: 215)

Namespaces of classes:

- `CMO:`: 4200
- `OBO:cmo#`: 1

### Top-level branches

| Branch | Under | Descendants | Leaf share | Max depth |
|---|---|---|---|---|
| organ measurement | clinical measurement | 1288 | 50.9% | 11 |
| body morphological measurement | clinical measurement | 1047 | 53.2% | 11 |
| blood measurement | clinical measurement | 906 | 52.4% | 13 |
| cardiovascular measurement | clinical measurement | 564 | 52.1% | 10 |
| tissue composition measurement | clinical measurement | 430 | 59.5% | 11 |
| renal/urinary measurement | clinical measurement | 356 | 59.3% | 11 |
| immune system measurement | clinical measurement | 280 | 43.2% | 13 |
| nervous system measurement | clinical measurement | 261 | 46.0% | 11 |
| disease population measurement | clinical measurement | 230 | 51.3% | 10 |
| musculoskeletal system measurement | clinical measurement | 228 | 53.1% | 10 |
| cell measurement | clinical measurement | 219 | 50.2% | 12 |
| endocrine/exocrine system measurement | clinical measurement | 171 | 58.5% | 10 |
| tumor measurement | clinical measurement | 157 | 50.3% | 9 |
| liver/biliary measurement | clinical measurement | 152 | 48.0% | 9 |
| body movement/balance measurement | clinical measurement | 147 | 53.7% | 10 |
| reproduction measurement | clinical measurement | 125 | 57.6% | 8 |
| disease process measurement | clinical measurement | 94 | 43.6% | 9 |
| consumption measurement | clinical measurement | 92 | 48.9% | 6 |
| respiratory system measurement | clinical measurement | 76 | 57.9% | 8 |
| alimentary/gastrointestinal measurement | clinical measurement | 48 | 60.4% | 7 |
| chemical response/sensitivity measurement | clinical measurement | 39 | 64.1% | 8 |
| skin measurement | clinical measurement | 32 | 59.4% | 7 |
| mortality/survival measurement | clinical measurement | 31 | 64.5% | 6 |
| exudate measurement | clinical measurement | 19 | 52.6% | 6 |
| whole body physiology measurement | clinical measurement | 5 | 60.0% | 4 |
| body temperature | clinical measurement | 4 | 100.0% | 2 |
| CA1 field of hippocampus ribonucleic acid level | hippocampus proper ribonucleic acid level | 2 | 100.0% | 2 |
| plasma asymmetric dimethylarginine level | blood asymmetric dimethylarginine level | 2 | 50.0% | 7 |
| striatum ribonucleic acid level | telencephalon ribonucleic acid level | 2 | 100.0% | 2 |
| vocalization measurement | clinical measurement | 2 | 50.0% | 3 |
| calculated blood vessel distensibility | blood vessel distensibility | 1 | 100.0% | 2 |
| CA3 field of hippocampus ribonucleic acid level | hippocampus proper ribonucleic acid level | 0 | n/a | 1 |
| central gray substance of midbrain ribonucleic acid level | midbrain ribonucleic acid level | 0 | n/a | 1 |
| dentate gyrus of hippocampal formation ribonucleic acid level | hippocampal formation ribonucleic acid level | 0 | n/a | 1 |
| diencephalon ribonucleic acid level | forebrain ribonucleic acid level | 0 | n/a | 1 |
| duodenal region pancreatic beta cell weight calculated as the product of pancreas duodenal region weight and corresponding beta cell fractional area | calculated weight of islet beta cells in duodenal region of pancreas | 0 | n/a | 1 |
| hypothalamus ribonucleic acid level | forebrain ribonucleic acid level | 0 | n/a | 1 |
| photoreceptor inner segment layer thickness | retinal outer layer thickness | 0 | n/a | 1 |
| plasma symmetric dimethylarginine level | blood symmetric dimethylarginine level | 0 | n/a | 1 |
| prefrontal cortex ribonucleic acid level | frontal cortex ribonucleic acid level | 0 | n/a | 1 |
| primary motor cortex ribonucleic acid level | frontal cortex ribonucleic acid level | 0 | n/a | 1 |
| retinal inner nuclear layer thickness | retinal inner layer thickness | 0 | n/a | 1 |
| splenic region pancreatic beta cell weight calculated as the product of pancreas splenic region weight and corresponding beta cell fractional area | calculated weight of islet beta cells in splenic region of pancreas | 0 | n/a | 1 |
| substantia nigra ribonucleic acid level | midbrain ribonucleic acid level | 0 | n/a | 1 |
| tameness/aggressiveness composite score | calculated voluntary body movement measurement | 0 | n/a | 3 |
| ventral cochlear nucleus ribonucleic acid level | medulla oblongata ribonucleic acid level | 0 | n/a | 1 |
| ventral tegmental area ribonucleic acid level | midbrain ribonucleic acid level | 0 | n/a | 1 |

### Hollow categories (leaf classes near the top whose sibling categories have content): 93

- depth 1: **CA3 field of hippocampus ribonucleic acid level** (under hippocampus proper ribonucleic acid level)
- depth 2: **blood viscoelasticity** (under blood measurement)
- depth 2: **complete blood count and differential** (under blood measurement, cell measurement)
- depth 2: **arm span** (under body morphological measurement)
- depth 2: **chest circumference** (under body morphological measurement)
- depth 2: **hip circumference** (under body morphological measurement)
- depth 2: **horn number** (under body morphological measurement)
- depth 2: **pulse** (under cardiovascular measurement)
- depth 2: **Purkinje cell count** (under cell measurement)
- depth 2: **Schwann cell count** (under cell measurement)
- depth 2: **bronchial epithelial cell count** (under cell measurement)
- depth 2: **hepatocyte count** (under cell measurement)
- depth 2: **oocyte count** (under cell measurement)
- depth 2: **osteoblast cell count** (under cell measurement)
- depth 2: **osteoclast cell count** (under cell measurement)
- depth 2: **osteoclast surface area to total bone area ratio** (under cell measurement)
- depth 2: **pancreatic beta cell count** (under cell measurement)
- depth 2: **vascular endothelial cell measurement** (under cell measurement)
- depth 2: **urination frequency** (under renal/urinary measurement)
- depth 2: **age of puberty** (under reproduction measurement)
- depth 2: **copulation duration** (under reproduction measurement)
- depth 2: **gestation period length** (under reproduction measurement)
- depth 2: **maternal age at birth of first offspring** (under reproduction measurement)
- depth 2: **maternal age at birth of last offspring** (under reproduction measurement)
- depth 2: **maternal age at first egg production** (under reproduction measurement)
- depth 2: **number of blastocysts implanted per litter** (under reproduction measurement)
- depth 2: **time interval between offspring** (under reproduction measurement)
- depth 2: **end-tidal partial pressure of carbon dioxide (PETCO2)** (under respiratory system measurement)
- depth 2: **forced expiratory volume** (under respiratory system measurement)
- depth 2: **forced expiratory volume to forced vital capacity ratio** (under respiratory system measurement)
- depth 2: **forced vital capacity (FVC)** (under respiratory system measurement)
- depth 2: **maximal carbon dioxide production (VCO2)** (under respiratory system measurement)
- depth 2: **maximum inspiratory flow (PIF)** (under respiratory system measurement)
- depth 2: **maximum mid-expiratory flow (MMEF)** (under respiratory system measurement)
- depth 2: **bioimpedance** (under tissue composition measurement)
- depth 3: **adipocyte count** (under adipocyte measurement)
- depth 3: **anogenital distance to cube root of body weight ratio** (under anogenital distance, calculated body morphological measurement)
- depth 3: **post insult time to regain baseline tilted plane angle at loss of balance/traction** (under balance measurement)
- depth 3: **tilted plane angle at loss of balance/traction** (under balance measurement)
- depth 3: **plasma osmolality** (under blood chemistry measurement)
- depth 3: **central venous pressure** (under blood pressure measurement)
- depth 3: **body density** (under body fat morphological measurement)
- depth 3: **stress-related movement measurement** (under body movement measurement)
- depth 3: **waist to hip ratio (WHR)** (under calculated body morphological measurement)
- depth 3: **total calorie intake level** (under calorie intake measurement)
- depth 3: **total calorie intake rate** (under calorie intake measurement)
- depth 3: **carcass circumference, butt** (under carcass morphological measurement)
- depth 3: **carcass weight** (under carcass morphological measurement)
- depth 3: **carcass width** (under carcass morphological measurement)
- depth 3: **dry feces weight** (under defecation measurement)
- depth 3: **fecal calorie level** (under defecation measurement)
- depth 3: **number of fecal boluses** (under defecation measurement)
- depth 3: **percentage of study population developing ascites during a period of time** (under disease incidence/prevalence measurement)
- depth 3: **percentage of study population developing extra-hepatic metastases during a period of time** (under disease incidence/prevalence measurement)
- depth 3: **percentage of study population developing peritoneal carcinomatosis during a period of time** (under disease incidence/prevalence measurement)
- depth 3: **percentage of study population developing radiation pneumonitis during a period of time** (under disease incidence/prevalence measurement, lung measurement)
- depth 3: **dose of whole thorax lung irradiation that causes 50% of the total study population to have lung dysfunction** (under disease population measurement, lung measurement)
- depth 3: **drink intake duration** (under drink intake measurement)
- depth 3: **egg length, fowl** (under egg measurement, fowl)
- depth 3: **egg specific gravity, fowl** (under egg measurement, fowl)
- depth 3: **egg weight, fowl** (under egg measurement, fowl)
- depth 3: **egg width, fowl** (under egg measurement, fowl)
- depth 3: **exocrine pancreas measurement** (under exocrine gland measurement, pancreas measurement)
- depth 3: **dry matter intake** (under food intake measurement)
- depth 3: **food intake duration** (under food intake measurement)
- depth 3: **residual feed intake** (under food intake measurement)
- depth 3: **head circumference** (under head morphological measurement)
- depth 3: **inflammatory exudate nitric oxide level** (under inflammatory exudate measurement)
- depth 3: **inflammatory exudate volume** (under inflammatory exudate measurement)
- depth 3: **ileocecal immunocytoma latency period** (under intestine tumor measurement)
- depth 3: **joint mobility measurement** (under joint measurement)
- depth 3: **total body lean mass** (under lean tissue morphological measurement)
- depth 3: **residual lung volume** (under lung measurement)
- depth 3: **total lung capacity** (under lung measurement)
- depth 3: **ANCOVA-adjusted average metabolic rate** (under metabolic rate)
- depth 3: **basal metabolic rate** (under metabolic rate)
- depth 3: **dose of irradiation that is fatal to 50% of the total study population** (under mortality measurement)
- depth 3: **urinary bladder morphological measurement** (under organ morphological measurement, urinary bladder measurement)
- depth 3: **phenylephrine-induced blood vessel contractile force expressed as percent of contractile force generated by potassium chloride** (under phenylephrine response/sensitivity measurement)
- depth 3: **abnormal sperm count to total sperm count ratio** (under sperm measurement)
- depth 3: **motile sperm count to total sperm count ratio** (under sperm measurement)
- depth 3: **normal sperm count to total sperm count ratio** (under sperm measurement)
- depth 3: **viable sperm count to total sperm count ratio** (under sperm measurement)
- depth 3: **urine 8-hydroxy-2'-deoxyguanosine level** (under urine measurement)
- depth 3: **urine bilirubin level** (under urine measurement)
- depth 3: **urine color** (under urine measurement)
- depth 3: **urine glucose level** (under urine measurement)
- depth 3: **urine osmolality** (under urine measurement)
- depth 3: **urine pH** (under urine measurement)
- depth 3: **urine specific gravity** (under urine measurement)
- depth 3: **maximal volume ventilation** (under ventilation measurement)
- depth 3: **minute ventilation** (under ventilation measurement)
- depth 3: **percent change in ventilation** (under ventilation measurement)

## Labels

- Missing labels: 0; duplicate labels: 1
- Casing: {'Sentence case': 4077, 'mixed': 76, 'Title Case': 1}
- underscore: 1 (e.g. part_of)
- double space: 24 (e.g. acetylcholine-induced blood vessel dilation expressed as percent reduction of  the force generated in a pre-constricted blood vessel, heart left ventricle end-diastolic  posterior wall thickness, total horizontal distance covered resulting from voluntary locomotion in proximity to the target  in an experimental apparatus, heart interventricular end-diastolic septal wall  thickness)
- Duplicate examples: [['heart left ventricle infarction area to total heart left ventricle area  ratio', 'heart left ventricle infarction area to total heart left ventricle area ratio']]

## Annotations

Not assessed: the input format (KGX) does not carry definitions or synonyms reliably. Run on the OWL file.

## Coverage: sepsis3_definition

Candidate coverage 16/55 (29.1%) before manual adjudication. Tiers: {'exact': 6, 'core': 10, 'fuzzy': 0, 'related': 0, 'none': 39}.
Of the covered concepts, 5 map to leaf classes and 0 take part in a class relation; 8 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 4 | 10 | 40.0% |
| coagulation | 1 | 1 | 100.0% |
| condition | 0 | 2 | 0.0% |
| infection | 0 | 3 | 0.0% |
| liver | 1 | 1 | 100.0% |
| metabolic | 3 | 3 | 100.0% |
| neurological | 0 | 3 | 0.0% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 3 | 6 | 50.0% |
| respiratory | 2 | 11 | 18.2% |
| score | 0 | 10 | 0.0% |
| temporal | 0 | 1 | 0.0% |
| treatment | 0 | 1 | 0.0% |
| vital | 2 | 2 | 100.0% |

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
| Arterial partial pressure of oxygen | core | partial pressure of blood oxygen | yes |
| Fraction of inspired oxygen | none |  |  |
| SpO2/FiO2 ratio | none |  |  |
| Peripheral oxygen saturation | exact | oxygen saturation | yes |
| Advanced respiratory support | none |  |  |
| Mechanical ventilation | none |  |  |
| Non-invasive ventilation | none |  |  |
| Continuous positive airway pressure | none |  |  |
| High-flow nasal cannula | none |  |  |
| Extracorporeal membrane oxygenation | none |  |  |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | core | mean arterial blood pressure | no |
| Norepinephrine | core | blood norepinephrine level | no |
| Epinephrine | core | blood epinephrine level | no |
| Dopamine | core | blood dopamine level | no |
| Vasopressor | none |  |  |
| Inotrope | none |  |  |
| Mechanical circulatory support | none |  |  |
| Intra-aortic balloon pump | none |  |  |
| Left ventricular assist device | none |  |  |
| Liver SOFA subscore | none |  |  |
| Total bilirubin | core | blood bilirubin level | no |
| Kidney SOFA subscore | none |  |  |
| Serum creatinine | core | serum creatinine level | yes |
| Urine output | exact | urine volume | no |
| Oliguria | none |  |  |
| Anuria | none |  |  |
| Renal replacement therapy | none |  |  |
| Serum potassium | core | plasma potassium level | yes |
| Arterial pH | exact | blood pH | no |
| Serum bicarbonate | core | plasma bicarbonate level | yes |
| Hemostasis SOFA subscore | none |  |  |
| Platelet count | exact | platelet count | no |
| qSOFA score | none |  |  |
| Respiratory rate | exact | respiration rate | no |
| Altered mentation | none |  |  |
| Systolic blood pressure | exact | systolic blood pressure | no |
| Serum lactate | core | blood lactate level | no |
| Hypotension | none |  |  |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: mimic_sepsis_variables

Candidate coverage 37/78 (47.4%) before manual adjudication. Tiers: {'exact': 11, 'core': 21, 'fuzzy': 5, 'related': 9, 'none': 32}.
Of the covered concepts, 15 map to leaf classes and 3 take part in a class relation; 18 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| blood_gas | 2 | 8 | 25.0% |
| demographic | 0 | 5 | 0.0% |
| hemodynamic | 5 | 5 | 100.0% |
| laboratory | 22 | 29 | 75.9% |
| microbiology | 0 | 2 | 0.0% |
| neurological | 0 | 2 | 0.0% |
| outcome | 1 | 3 | 33.3% |
| renal | 0 | 1 | 0.0% |
| respiratory | 1 | 11 | 9.1% |
| score | 0 | 1 | 0.0% |
| treatment | 0 | 4 | 0.0% |
| vital | 6 | 7 | 85.7% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Oxygen Flow Device | none |  |  |
| Oxygen Flow | none |  |  |
| Oxygen Flow Rate (Additional Cannula) | none |  |  |
| Oxygen Flow Rate | none |  |  |
| Height | related | body height | no |
| Weight | related | body weight | no |
| Richmond-RAS Scale | none |  |  |
| Heart Rate | exact | heart rate | no |
| Systolic Blood Pressure | exact | systolic blood pressure | no |
| Diastolic Blood Pressure | exact | diastolic blood pressure | no |
| Mean Arterial Pressure | core | mean arterial blood pressure | no |
| Respiratory Rate | related | RR interval | yes |
| SpO2 | exact | oxygen saturation | yes |
| Body Temperature | exact | body temperature | no |
| Central Venous Pressure | exact | central venous pressure | yes |
| Pulmonary artery systolic pressure | fuzzy | pulmonary arterial systolic blood pressure | yes |
| Pulmonary artery diastolic pressure | fuzzy | pulmonary arterial diastolic blood pressure | yes |
| Mean pulmonary artery pressure | fuzzy | mean pulmonary arterial blood pressure | yes |
| Cardiac Index | exact | cardiac index | yes |
| FiO2 | none |  |  |
| PEEP | none |  |  |
| Tidal Volume | exact | tidal volume | no |
| Minute Volume | none |  |  |
| Mean Airway Pressure | none |  |  |
| Peak Inspiratory Pressure | none |  |  |
| Plateau Pressure | none |  |  |
| Potassium | core | plasma potassium level | yes |
| Sodium | core | plasma sodium level | yes |
| Chloride | core | plasma chloride level | yes |
| Glucose | core | plasma glucose level | no |
| Creatinine | core | serum creatinine level | yes |
| Magnesium | core | plasma magnesium level | yes |
| Calcium Non-Ionized | none |  |  |
| Calcium Ionized | fuzzy | plasma ionized calcium level | yes |
| Calcium Total | core | plasma calcium level | no |
| Total CO2 | none |  |  |
| AST | related | plasma aspartate aminotransferase activity level | yes |
| ALT | related | plasma alanine aminotransferase activity level | yes |
| Total Bilirubin | core | blood bilirubin level | no |
| Direct Bilirubin | core | plasma direct bilirubin level | yes |
| Total Protein | core | blood protein measurement | no |
| Albumin | core | plasma albumin level | no |
| Troponin | core | blood troponin level | no |
| C-Reactive Protein | core | blood C-reactive protein level | no |
| Hemoglobin | core | blood hemoglobin level | no |
| Hematocrit | exact | hematocrit | no |
| White Blood Cells | core | white blood cell count | no |
| Red Blood Cells | fuzzy | red blood cell count | no |
| Platelet Count | exact | platelet count | no |
| Prothrombin Time | exact | prothrombin time | yes |
| Partial Thromboplastin Time | related | activated partial thromboplastin time | yes |
| Activated Clotting Time | related | activated clotting time (ACT) | yes |
| International Normalized Ratio | none |  |  |
| Arterial O2 Pressure | none |  |  |
| Arterial CO2 Pressure | none |  |  |
| Arterial Base Excess | none |  |  |
| Lactic Acid | core | blood lactate level | no |
| HCO3 | core | plasma bicarbonate level | yes |
| ETCO2 | none |  |  |
| Central Venous O2 Saturation | none |  |  |
| Arterial pH | none |  |  |
| Lactate | core | blood lactate level | no |
| Urea Nitrogen | core | blood urea nitrogen level | no |
| Glasgow Coma Score | none |  |  |
| Age | related | maternal age at first egg production | yes |
| Sex | related | blood sex steroid level | no |
| Charlson Comorbidity Index | none |  |  |
| Mechanical ventilation | none |  |  |
| Antibiotic | none |  |  |
| Intravenous fluid | none |  |  |
| Vasopressor | none |  |  |
| Urine output | none |  |  |
| Blood culture | none |  |  |
| Microbiology test | none |  |  |
| In-hospital mortality | core | mortality measurement | no |
| Length of stay | none |  |  |
| Septic shock | none |  |  |
| SOFA score | none |  |  |

## Coverage: ssc2026_concepts

Candidate coverage 13/112 (11.6%) before manual adjudication. Tiers: {'exact': 3, 'core': 10, 'fuzzy': 0, 'related': 2, 'none': 97}.
Of the covered concepts, 1 map to leaf classes and 0 take part in a class relation; 8 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| VTE prophylaxis | 0 | 4 | 0.0% |
| adjunctive therapies | 1 | 20 | 5.0% |
| antimicrobials | 0 | 16 | 0.0% |
| diagnostics | 1 | 7 | 14.3% |
| fluids | 1 | 7 | 14.3% |
| goals of care | 0 | 4 | 0.0% |
| hemodynamic management | 1 | 3 | 33.3% |
| initial resuscitation | 1 | 4 | 25.0% |
| inotropes | 0 | 2 | 0.0% |
| recovery | 0 | 10 | 0.0% |
| screening | 0 | 8 | 0.0% |
| site of care | 0 | 1 | 0.0% |
| source control | 0 | 1 | 0.0% |
| vasopressors | 5 | 10 | 50.0% |
| ventilation | 3 | 15 | 20.0% |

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
| Blood lactate | core | blood lactate level | no |
| Serial lactate measurement | none |  |  |
| Capillary refill time | none |  |  |
| Crystalloid | none |  |  |
| Mean arterial pressure | core | mean arterial blood pressure | no |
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
| Normal saline | related | resting inner diameter of middle cerebral artery perfused in bicarbonate-buffered, normal saline | yes |
| Albumin | core | plasma albumin level | no |
| Hydroxyethyl starch | none |  |  |
| Gelatin | none |  |  |
| Fluid responsiveness | none |  |  |
| Fluid resuscitation | none |  |  |
| Cardiac output monitoring | exact | cardiac output | no |
| Invasive blood pressure monitoring | none |  |  |
| Norepinephrine | core | blood norepinephrine level | no |
| Dopamine | core | blood dopamine level | no |
| Vasopressin | core | blood vasopressin level | no |
| Selepressin | none |  |  |
| Angiotensin II | core | blood angiotensin II level | no |
| Epinephrine | core | blood epinephrine level | no |
| Terlipressin | none |  |  |
| Methylene blue | related | methylene blue metabolism-surface area product without auto-oxidation | yes |
| Peripheral vasopressor administration | none |  |  |
| Dobutamine | none |  |  |
| Levosimendan | none |  |  |
| Midodrine | none |  |  |
| Beta-blocker | none |  |  |
| Oxygen saturation | exact | oxygen saturation | yes |
| Arterial blood gas | core | arterial blood gas measurement | no |
| Fraction of inspired oxygen | none |  |  |
| High-flow nasal cannula | none |  |  |
| Noninvasive ventilation | none |  |  |
| Awake prone positioning | none |  |  |
| Acute respiratory distress syndrome | none |  |  |
| Low tidal volume ventilation | exact | tidal volume | no |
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
| Insulin therapy | core | plasma insulin level | no |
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

Candidate coverage 12/38 (31.6%) before manual adjudication. Tiers: {'exact': 4, 'core': 8, 'fuzzy': 0, 'related': 0, 'none': 26}.
Of the covered concepts, 2 map to leaf classes and 0 take part in a class relation; 6 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 4 | 7 | 57.1% |
| coagulation | 1 | 1 | 100.0% |
| condition | 0 | 2 | 0.0% |
| infection | 0 | 3 | 0.0% |
| liver | 1 | 1 | 100.0% |
| metabolic | 1 | 1 | 100.0% |
| neurological | 0 | 2 | 0.0% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 2 | 2 | 100.0% |
| respiratory | 1 | 4 | 25.0% |
| score | 0 | 10 | 0.0% |
| temporal | 0 | 1 | 0.0% |
| treatment | 0 | 1 | 0.0% |
| vital | 2 | 2 | 100.0% |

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
| Arterial partial pressure of oxygen | core | partial pressure of blood oxygen | yes |
| Fraction of inspired oxygen | none |  |  |
| PaO2/FiO2 ratio | none |  |  |
| Mechanical ventilation | none |  |  |
| Coagulation SOFA subscore | none |  |  |
| Platelet count | exact | platelet count | no |
| Liver SOFA subscore | none |  |  |
| Total bilirubin | core | blood bilirubin level | no |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | core | mean arterial blood pressure | no |
| Dopamine | core | blood dopamine level | no |
| Dobutamine | none |  |  |
| Epinephrine | core | blood epinephrine level | no |
| Norepinephrine | core | blood norepinephrine level | no |
| Vasopressor | none |  |  |
| Central nervous system SOFA subscore | none |  |  |
| Glasgow Coma Scale | none |  |  |
| Renal SOFA subscore | none |  |  |
| Serum creatinine | core | serum creatinine level | yes |
| Urine output | exact | urine volume | no |
| qSOFA score | none |  |  |
| Respiratory rate | exact | respiration rate | no |
| Altered mentation | none |  |  |
| Systolic blood pressure | exact | systolic blood pressure | no |
| Serum lactate | core | blood lactate level | no |
| Hypotension | none |  |  |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: ssc2021_concepts

Candidate coverage 10/68 (14.7%) before manual adjudication. Tiers: {'exact': 2, 'core': 8, 'fuzzy': 0, 'related': 1, 'none': 57}.
Of the covered concepts, 0 map to leaf classes and 0 take part in a class relation; 7 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| additional therapies | 2 | 15 | 13.3% |
| hemodynamic management | 4 | 13 | 30.8% |
| infection | 0 | 13 | 0.0% |
| initial resuscitation | 3 | 9 | 33.3% |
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
| Blood lactate | core | blood lactate level | no |
| Crystalloid | none |  |  |
| Passive leg raising | none |  |  |
| Stroke volume variation | exact | stroke volume | no |
| Pulse pressure variation | none |  |  |
| Echocardiography | none |  |  |
| Capillary refill time | none |  |  |
| Mean arterial pressure | core | mean arterial blood pressure | no |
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
| Normal saline | related | resting inner diameter of middle cerebral artery perfused in bicarbonate-buffered, normal saline | yes |
| Albumin | core | plasma albumin level | no |
| Hydroxyethyl starch | none |  |  |
| Gelatin | none |  |  |
| Norepinephrine | core | blood norepinephrine level | no |
| Vasopressin | core | blood vasopressin level | no |
| Epinephrine | core | blood epinephrine level | no |
| Terlipressin | none |  |  |
| Dobutamine | none |  |  |
| Levosimendan | none |  |  |
| Invasive arterial blood pressure monitoring | none |  |  |
| Peripheral vasopressor administration | none |  |  |
| Oxygen therapy | none |  |  |
| High-flow nasal oxygen | none |  |  |
| Non-invasive ventilation | none |  |  |
| Acute respiratory distress syndrome | none |  |  |
| Low tidal volume ventilation | exact | tidal volume | no |
| Plateau pressure | none |  |  |
| Positive end-expiratory pressure | none |  |  |
| Prone positioning | none |  |  |
| Neuromuscular blocking agent | none |  |  |
| Extracorporeal membrane oxygenation | none |  |  |
| Corticosteroid | none |  |  |
| Blood purification | none |  |  |
| Red blood cell transfusion | none |  |  |
| Intravenous immunoglobulin | core | plasma immunoglobulin measurement | no |
| Stress ulcer prophylaxis | none |  |  |
| Venous thromboembolism prophylaxis | none |  |  |
| Low molecular weight heparin | none |  |  |
| Unfractionated heparin | none |  |  |
| Renal replacement therapy | none |  |  |
| Acute kidney injury | none |  |  |
| Insulin therapy | core | plasma insulin level | no |
| Vitamin C | none |  |  |
| Sodium bicarbonate | none |  |  |
| Metabolic acidosis | none |  |  |
| Enteral nutrition | none |  |  |
| Goals of care | none |  |  |
| Palliative care | none |  |  |
| Post-sepsis follow-up | none |  |  |

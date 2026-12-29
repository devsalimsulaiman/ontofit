# Fitness-for-use audit: HFO

## Metadata (FAIR- and OBO Foundry-oriented)

| Check | FAIR | OBO Foundry | Result | Value | Source |
|---|---|---|---|---|---|
| Is a usage license declared? | R1.1 | FP 001 Open | fail |  | KG-BioPortal onto_stats.yaml |
| Is a version declared? | F2/R1 | FP 004 Versioning | pass | version 1.0 | KG-BioPortal onto_stats.yaml |
| Is the release status production rather than alpha/beta? | R1 |  | unknown |  |  |
| Is there a publication describing the ontology? | R1.2 | FP 008 Documentation | unknown |  |  |
| Is there a homepage or repository? | F2 | FP 008 Documentation | unknown |  |  |
| Is a contact listed? | R1 | FP 011 Locus of authority | unknown |  |  |
| Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)? | F1 | FP 003 URI/Identifier space | fail | http://bmi.utah.edu/ontologies/hfontology/ | computed |
| Has it been updated in the last 24 months? |  | FP 016 Maintenance | unknown |  | computed |

Passed 1 of 8 checks (5 could not be assessed from the input).

## Logical consistency (told-axiom check)

Not decided: KGX input does not carry the logical axioms. Use a DL reasoner (HermiT, ELK).

## Structure

- Classes: 1652 (0 deprecated); subclass links: 2064
- Roots: http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors (263 children); http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results (467 children); http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms (170 children); http://bmi.utah.edu/ontologies/hfontology/Treatment (318 children)
- Orphan classes (no parent, no child): 0
- Depth: max 8, mean 1.68, median 1.0
- Leaves: 1320 (79.9%); mean children of non-leaf classes: 6.22
- Single-child classes: 183; classes with >25 children: 7
- Multi-parent classes: 307; cycles: 0
- Properties: 0; class-to-class relations beyond subclass: 0 (classes involved: 0)

Namespaces of classes:

- `http://bmi.utah.edu/ontologies/hfontology/`: 1652

### Top-level branches

| Branch | Under | Descendants | Leaf share | Max depth |
|---|---|---|---|---|
| Antihypertensive Agents | http://bmi.utah.edu/ontologies/hfontology/Treatment | 81 | 69.1% | 6 |
| Neuromuscular Diseases | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 58 | 67.2% | 7 |
| Conduction disorder of the heart | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 53 | 62.3% | 8 |
| Cardiac Arrhythmia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 52 | 63.5% | 8 |
| Cardiac Arrhythmia | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 52 | 63.5% | 8 |
| Myocardial disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 49 | 69.4% | 7 |
| vasoactive agent | http://bmi.utah.edu/ontologies/hfontology/Treatment | 47 | 68.1% | 6 |
| Diuretics | http://bmi.utah.edu/ontologies/hfontology/Treatment | 28 | 64.3% | 6 |
| Anti-Arrhythmia Agents | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 21 | 81.0% | 5 |
| Anti-Arrhythmia Agents | http://bmi.utah.edu/ontologies/hfontology/Treatment | 21 | 81.0% | 5 |
| Connective tissue disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 18 | 61.1% | 5 |
| Hypoxemia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 16 | 62.5% | 7 |
| Antineoplastic Agents | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 14 | 78.6% | 4 |
| Pain | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 12 | 75.0% | 6 |
| Heart valve disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 11 | 81.8% | 5 |
| Shock | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 11 | 45.5% | 6 |
| Adrenergic beta-Antagonists | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 10 | 70.0% | 5 |
| Fluid overload | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 10 | 60.0% | 5 |
| Swelling | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 10 | 50.0% | 5 |
| hypertension | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 10 | 70.0% | 3 |
| hypertension | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 10 | 70.0% | 3 |
| hypertension | http://bmi.utah.edu/ontologies/hfontology/Treatment | 10 | 70.0% | 3 |
| Anticoagulants | http://bmi.utah.edu/ontologies/hfontology/Treatment | 9 | 66.7% | 4 |
| Blood Tests | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 9 | 55.6% | 4 |
| Electrocardiography | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 9 | 55.6% | 4 |
| Infectious Diseases | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 9 | 44.4% | 6 |
| Dyspnea | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 8 | 75.0% | 3 |
| Echocardiography | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 8 | 87.5% | 3 |
| Anti-Inflammatory Agents | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 7 | 57.1% | 4 |
| Arteriosclerosis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 7 | 71.4% | 7 |
| Cardiac Catheterization Procedures | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 7 | 85.7% | 3 |
| Cardiac Catheterization Procedures | http://bmi.utah.edu/ontologies/hfontology/Treatment | 7 | 85.7% | 3 |
| Ventricular Function | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 7 | 57.1% | 4 |
| angiogram | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 7 | 42.9% | 4 |
| Calcium Channel Blockers | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 6 | 83.3% | 5 |
| Renal Insufficiency | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 6 | 66.7% | 4 |
| Renal Insufficiency | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 6 | 66.7% | 4 |
| collagen vascular disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 6 | 66.7% | 4 |
| tachyarrhythmia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 6 | 66.7% | 6 |
| Angiotensin Receptor Antagonists | http://bmi.utah.edu/ontologies/hfontology/Treatment | 5 | 80.0% | 3 |
| Anthracyclines | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 5 | 60.0% | 4 |
| Cardiomegaly | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 5 | 60.0% | 6 |
| Cardiomegaly | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 5 | 60.0% | 6 |
| Chronic myocardial ischemia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 5 | 80.0% | 7 |
| Electrolytes abnormal | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 5 | 100.0% | 2 |
| Magnetic Resonance Imaging | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 5 | 80.0% | 3 |
| Phosphodiesterase Inhibitors | http://bmi.utah.edu/ontologies/hfontology/Treatment | 5 | 80.0% | 3 |
| X-Ray Computed Tomography | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 5 | 60.0% | 3 |
| Added heart sounds | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 4 | 50.0% | 4 |
| Cardiac ventriculography | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 4 | 75.0% | 4 |
| Congenital heart disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 4 | 75.0% | 4 |
| Congenital heart disease | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 4 | 75.0% | 4 |
| Digitalis | http://bmi.utah.edu/ontologies/hfontology/Treatment | 4 | 75.0% | 3 |
| Intraventricular conduction defect | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 4 | 50.0% | 8 |
| Isosorbide Dinitrate | http://bmi.utah.edu/ontologies/hfontology/Treatment | 4 | 75.0% | 6 |
| Kidney Function Tests | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 4 | 100.0% | 2 |
| Left ventricular failure | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 4 | 50.0% | 4 |
| Mineralocorticoid Receptor Antagonists | http://bmi.utah.edu/ontologies/hfontology/Treatment | 4 | 50.0% | 6 |
| Operative Surgical Procedures | http://bmi.utah.edu/ontologies/hfontology/Treatment | 4 | 50.0% | 4 |
| Repair of heart valve | http://bmi.utah.edu/ontologies/hfontology/Treatment | 4 | 50.0% | 3 |
| Revascularization - action | http://bmi.utah.edu/ontologies/hfontology/Treatment | 4 | 75.0% | 3 |
| Sleep disturbances | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 4 | 75.0% | 3 |
| Thyroid Diseases | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 4 | 50.0% | 4 |
| heart valve replacement | http://bmi.utah.edu/ontologies/hfontology/Treatment | 4 | 100.0% | 2 |
| Abnormal renal function | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 3 | 100.0% | 3 |
| Antilipemic agent | http://bmi.utah.edu/ontologies/hfontology/Treatment | 3 | 66.7% | 3 |
| Biopsy of heart | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 3 | 66.7% | 3 |
| Cardiac implant device | http://bmi.utah.edu/ontologies/hfontology/Treatment | 3 | 66.7% | 3 |
| Cardiovascular monitoring | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 3 | 100.0% | 2 |
| Dihydropyridine Calcium Channel Blocker | http://bmi.utah.edu/ontologies/hfontology/Treatment | 3 | 100.0% | 5 |
| Disorder of pericardium | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 3 | 66.7% | 3 |
| Hypotension | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 3 | 66.7% | 4 |
| Implantation of ventricular assist device | http://bmi.utah.edu/ontologies/hfontology/Treatment | 3 | 100.0% | 2 |
| Inotropic agent | http://bmi.utah.edu/ontologies/hfontology/Treatment | 3 | 100.0% | 3 |
| Lipid Metabolism Disorders | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 3 | 33.3% | 4 |
| Liver Function Tests | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 3 | 100.0% | 2 |
| Monoclonal Antibodies | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 3 | 66.7% | 3 |
| Pulmonary Edema | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 3 | 66.7% | 4 |
| Pulmonary Edema | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 3 | 66.7% | 4 |
| Renal vascular disorder | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 3 | 66.7% | 3 |
| Respiratory Infections | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 3 | 66.7% | 3 |
| Sleep Disorders | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 3 | 66.7% | 3 |
| Steroids | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 3 | 66.7% | 3 |
| Ventricular Septal Defects | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 3 | 100.0% | 2 |
| vital signs | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 3 | 66.7% | 3 |
| vital signs | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 3 | 66.7% | 3 |
| Antiplatelet Agents | http://bmi.utah.edu/ontologies/hfontology/Treatment | 2 | 100.0% | 2 |
| Arginine vasopressin antagonist | http://bmi.utah.edu/ontologies/hfontology/Treatment | 2 | 100.0% | 3 |
| Blood glucose measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 2 | 100.0% | 2 |
| Brain natriuretic peptide measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 2 | 100.0% | 2 |
| Breath Holding | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 2 | 50.0% | 3 |
| Cor pulmonale | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 50.0% | 3 |
| Depressive disorder | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 50.0% | 3 |
| Depressive disorder | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 2 | 50.0% | 3 |
| Diabetes Mellitus | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 100.0% | 2 |
| Elevated blood pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 2 | 100.0% | 2 |
| FISH OIL | http://bmi.utah.edu/ontologies/hfontology/Treatment | 2 | 50.0% | 3 |
| Hypertrophy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 50.0% | 3 |
| Iron Overload | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 50.0% | 3 |
| Left Ventricular Hypertrophy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 50.0% | 6 |
| New York Heart Classification finding | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 2 | 100.0% | 2 |
| Opiates | http://bmi.utah.edu/ontologies/hfontology/Treatment | 2 | 50.0% | 3 |
| Oxygen saturation measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 2 | 100.0% | 2 |
| Oxygen saturation measurement | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 2 | 100.0% | 2 |
| Polyunsaturated Fatty Acids | http://bmi.utah.edu/ontologies/hfontology/Treatment | 2 | 50.0% | 3 |
| Pulmonary vascular disorder | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 50.0% | 3 |
| Stroke Volume | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 2 | 100.0% | 4 |
| Substance Abuse | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 50.0% | 3 |
| Tachycardia, Ventricular | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 100.0% | 6 |
| Trypanosomiasis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 50.0% | 3 |
| Tumor Necrosis Factor (TNF) Inhibitors | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 100.0% | 3 |
| Valvular regurgitation | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 2 | 50.0% | 4 |
| chronic kidney diseases | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 2 | 50.0% | 4 |
| mTOR Inhibitor | http://bmi.utah.edu/ontologies/hfontology/Treatment | 2 | 100.0% | 2 |
| Abdomen distended | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Ablation of atrioventricular node | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Acidosis, Respiratory | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Acromegaly | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Acute myocarditis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 6 |
| Adrenal Cortex Hormones | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 3 |
| Adrenergic beta-Agonists | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Androgens | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Anemia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Anemia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Angioplasty | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Anomalous origin of coronary artery | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Anticoagulant prophylaxis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Anticoagulant prophylaxis | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Antidepressants, Tricyclic | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Antidepressive Agents | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Apex beat displaced | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Arginine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 3 |
| Atrioseptoplasty | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Bilirubin Measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Blacks | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Blood pressure determination | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Blood pressure determination | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Body Weight | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Body Weight | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Cachexia | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Carbamazepine | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Cardiac Resynchronization Therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Cardiac ejection fraction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 3 |
| Cardiac pacing | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Cardiac rhythm type | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 3 |
| Cardiac support procedure | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Chronic Obstructive Airway Disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Confusion | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Coughing | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Cyanosis | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Cyclooxygenase 2 Inhibitors | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 4 |
| Defibrillation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Endocarditis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Epinephrine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 4 |
| Family Planning | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Family history | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Fatigue | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Glucohemoglobin measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 4 |
| Glucose measurement, fasting | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Heart Transplantation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 4 |
| Heart murmur | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Heart valve stenosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Insulin Resistance | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Intubation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Left ventricular pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Low density lipoprotein cholesterol measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Monitoring of cardiac output/cardiac index | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Muscular Dystrophy, Duchenne | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 5 |
| Natriuretic Peptides | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 3 |
| Non-Invasive Ventilation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Oral hypoglycemic | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Palliative Care | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Perfusion Imaging | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Pericardiocentesis | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Pleural effusion disorder | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Pleural effusion disorder | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Positive End-Expiratory Pressure | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Proteinuria | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Pulmonary Artery Wedge Pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Pulmonary Embolism | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Pulmonary Hypertension | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 3 |
| Pulmonary artery pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Pulmonary function tests | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Q wave - finding | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 4 |
| Radionuclide Ventriculography | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 4 |
| Rales | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Renal Replacement Therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Resection of left ventricle of heart | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Sarcoidosis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Selective factor Xa inhibitor | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Self-Management | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Sirolimus | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Storage disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Syncope | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 4 |
| Systolic Murmurs | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 1 | 100.0% | 2 |
| Thiamine Deficiency | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Thiazolidinediones | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 2 |
| Troponin measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Ultrafiltration | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| Uric acid measurement (procedure) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Urinalysis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| Ventricular Dysfunction, Left | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 4 |
| Ventricular Dysfunction, Left | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 4 |
| Vitamins | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| acute myocardial infarction | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 7 |
| echocardiography: chamber volume of left ventricle | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 1 | 100.0% | 2 |
| metoprolol succinate | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 5 |
| nutritional supplements | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| peripheral vascular disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 1 | 100.0% | 7 |
| terminal patient care | http://bmi.utah.edu/ontologies/hfontology/Treatment | 1 | 100.0% | 2 |
| (a pulm-a mitral) duration | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| 3-Iodobenzylguanidine | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| 6-minute walk test | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| 99mtc-dpd scan | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| A wave | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| AORTIC REGURGITATION ACUTE | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Ablation therapy for atrial fibrillation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Abnormal | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Abruptio Placentae | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Activity level | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Actual Non Adherence To Dietary Regime | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Acute mitral regurgitation | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 4 |
| Adenosine A1 Receptor Antagonists | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Administer oxygen at high flow rate (10-15 L/min) | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Admission to intensive care unit | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Adrenergic beta-2 Receptor Agonists | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 2 |
| Adriamycin | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 4 |
| Aging | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Air hunger | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Alcohol Abstinence | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Alcohol consumption | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Alcohol septal ablation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Aldactone | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 5 |
| Aldosterone measurement, serum | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Alveolar edema | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ambulatory continuous electrocardiography [ECG] | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ammonia N-13 | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Amphetamine Abuse | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Amphotericin B | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Aneurysmectomy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Angiotensin II | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Anorexia | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Anorexia Nervosa | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Anterior | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Anterior Q wave | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Antiplatelet therapy  EXCEPT Aspirin | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Anxiety | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Apex beat sustained | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Argipressin | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 3 |
| Argipressin | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 3 |
| Arterial Lines | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Arteriovenous fistula | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Artificial Ventricle | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Ascending aortic dissection | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Ascites | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Aspartate Transaminase | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Atrial Ablation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Atrial Flutter | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 5 |
| Atrial Septal Defects | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Atrial inversion operation using atrial wall | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Atrial natriuretic peptide increased | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Azathioprine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Azotemia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 3 |
| Basilar Rales | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Beam Radiation of Chest using Electrons | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Beau's lines | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Bedridden | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Bicarbonate measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Bilateral renal artery stenosis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 3 |
| Bile-acid Binding Resin [EPC] | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Biventricular Pacemakers | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Biventricular defibrillator | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Bland White Garland Syndrome | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Bloated feeling | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Blood Circulation Time | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Blood Transfusion | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Blood pressure systolic and diastolic | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Body Height | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Body Surface Area | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Body Weight decreased | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Body mass index procedure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Body mass index procedure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Body weight:Cmplx:Enctr^frst:^Patient:Set | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Bypass Surgery | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| C-reactive protein | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| C-reactive protein measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| CHEST XRAY PULMONARY VASCULAR REDISTRIBUTION | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| COPD exacerbation | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Caloric supplementation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Cancer Diagnosis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Cardiac Output, High | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Cardiac Resynchronization Therapy Pacemaker (CRT-P) Systems | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Cardiac Tamponade | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Cardiac asthma | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 3 |
| Cardiac biomarkers | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Cardiac blood pool imaging | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Cardiac end-diastolic volume | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Cardiac index | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Cardiac rehabilitation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Cardiac troponin T measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Cardiomyopathy, Familial Idiopathic | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 6 |
| Cardiomyopathy, Familial Idiopathic | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 6 |
| Cardiopulmonary Bypass | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Cardiopulmonary Exercise Test | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Cardiotoxicity | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Cardiotoxins | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Cardiovascular stress test using bicycle ergometer | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 4 |
| Cardiovascular stress test using treadmill | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 4 |
| Care plan | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Carnitine | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Carnitine deficiency | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Catecholamines | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Catheter Ablation, Electric | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 3 |
| Catheters, Cardiac, Laser Percutaneous Myocardial Revascularization | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Cell Therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Cerebrovascular accident | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Cessation of smoking | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Chelation Therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Chemotherapy Regimen | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Chest X-ray | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Chest dull to percussion | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Cheyne-Stokes Respiration | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 3 |
| Chlorides | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Chloroquine | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Chronic Chagas' disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 3 |
| Chronic lung disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Clenbuterol | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| CoQ10 | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Cobalt | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Cocaine Abuse | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Cocaine Cardiomyopathy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Cold extremities | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Color doppler ultrasound | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Congenital muscular dystrophy (disorder) | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 3 |
| Congestion | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Congestive heart failure due to valvular disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Continuous Sphygmomanometers | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Continuous wave ultrasonic Doppler | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Contraction alkalosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Contrast neuroradiography | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Controls alcohol intake | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Coreg | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Coronary Arteriosclerosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 7 |
| Coronary Artery Bypass Surgery | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 3 |
| Coronary artery calcification | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Creatine kinase MB measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Cyclosporine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Cystatin C increased | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| DIGOXIN LEVEL ELEVATED | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| DIRECT RENIN INHIBITOR | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Deceleration time | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Decreased albumin | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Decreased breath sounds | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Decreased cardiac ejection fraction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Decreased systolic arterial pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Deep Vein Thrombosis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Deferoxamine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Demeclocycline | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Dexfenfluramine | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Dexrazoxane | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Diabetic - good control | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Diabetic Cardiomyopathy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Diaphoresis | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Diaphoretic | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Diastolic blood pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Diastolic dysfunction | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Diastolic dysfunction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Dietary Supplementation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Dietary indiscretion | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Dietary sodium - average | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Dietary sodium - high | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Dietary sodium intake | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Dietary sodium intake | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Differential white blood cell count procedure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Digoxin measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Dilated cardiomyopathy secondary to familial storage disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 6 |
| Dilated cardiomyopathy secondary to toxic reaction | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Dilated left ventricle | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Dilation of left atrial chamber | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Dilation of left ventricular chamber | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Directional atherectomy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Discharge Planning | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Disease Management | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Disease management program (regime/therapy) | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Dissection of aorta | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Disturbance in mood | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Diuresis | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Dizziness | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Do-Not-Resuscitate Orders | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Dobutamine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Dopamine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Doppler Ultrasound Imaging | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Doppler continuous wave | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Doppler echocardiography: abnormal diastolic relaxation | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Doppler echocardiography: extracardiac shunt | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Dor procedure | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Dual pressure spontaneous ventilation support | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Dysglycemia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Dysglycemia | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| E wave.max/A wave.max:VelRto:Pt:Mitral valve:Qn:US.doppler | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| ECG: atrial fibrillation | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| ECG: atrial flutter | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Early satiety | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Echocardiography, Stress, Dobutamine | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Echocardiography, Three-Dimensional, | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 2 |
| Effective regurgitant orifice | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Egg intake | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Eicosapentaenoic Acid | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 3 |
| Ejection fraction (finding) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ejection fraction normal | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Elderly (population group) | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Electrocardiogram P wave biphasic | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Electrocardiogram poor R-wave progression | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Electrocardiogram: P-R interval | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Electrocardiogram: left ventricle hypertrophy (finding) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Electrolytes measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Electrolytes measurement, serum | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Electrophysiology ablation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Elevated serum creatine kinase | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Emotional Stress | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Emphysema | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Endothelin measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Entire inferior vena cava | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Environmental Exposure | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Environmental Stress | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Enzyme-Linked Immunosorbent Assay | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ephedra | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Ephedrine | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Epidermal Growth Factor Receptor | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Epirubicin | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 4 |
| Ergot Alkaloids | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Erythropoietin | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Estrogens | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Etomidate | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Exacerbation of asthma | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Excessive alcohol consumption | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Excessive sodium intake | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Exercise Tolerance | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Exercise capacity decreased | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Exercise education | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Exercise, Aerobic | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Exertional angina | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 6 |
| Exposure to cardiotoxins | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Exposure to toxin | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Extracorporeal Membrane Oxygenation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Extremity skin temperature | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| FH: Cardiomyopathy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| FH: Muscular dystrophy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| FH: Sudden infant death | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Fabry Disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Family counseling | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Family education | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Family history of conduction disorder of the heart | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Family history of heart failure | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Fasting hyperglycaemia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Fasting lipid profile | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Fatty acids.omega 3:SCnc:Pt:Ser/Plas:Qn | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Feeling hopeless | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Female | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Fenfluramine | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Ferritin | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Fever | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Fibrates | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Finding of liver enzyme levels | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Flash pulmonary oedema | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Fluid intake | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Fluid restriction | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Fontan Procedure | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Fractional shortening.minor axis:LenFr:Pt:Heart.ventricle.left:Qn:US | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Galectin 3 | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Gaucher Disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Genetic screening method | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Giant cell myocarditis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 5 |
| Glomerular filtration rate decreased | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Glomerular filtration rate decreased | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Glucagon-Like Peptide 1 | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Glycosylated hemoglobin A | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Gradient.mean | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Gradient.systole.max:Pres:Pt:Tricuspid valve.regurgitant jet:Qn:US.doppler | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| H/O: alcoholism | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| H/O: angina pectoris | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| H/O: asthma | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| H/O: diabetes mellitus | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| H/O: heart failure | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| H/O: thyroid disorder | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| HEART SIZE | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| HIV Seropositivity | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 5 |
| HYPONATREMIA EUVOLEMIC | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Hawthorn preparation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Heart failure education | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Heart failure follow-up | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Heart sounds abnormal | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Hematocrit level | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Hemodynamic resistance:Resistance:Point in time:Systemic vasculature:Quantitative | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Hemoglobin low | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Hemosiderin-laden macrophage | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Hepatic congestion | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Hepatojugular reflux | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Hepatomegaly | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| High Density Lipoprotein Cholesterol | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| High density lipoprotein deficiency | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| High dose | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| High dose | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| History of cardiac arrest | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| History of myocardial infarction | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Home exercise program | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Hormone replacement therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Hospitalization | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Hydrogen Carbonate | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Hyperglycemia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 2 |
| Hyperkalemia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 2 |
| Hypertensive crisis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Hypertensive heart failure | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 3 |
| Hyperuricemia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Hypocalcemia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Hypokinesia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Hypomagnesemia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Hypotension symptomatic | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Hypotension, Orthostatic | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 3 |
| Hypothermia, natural | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Hypovolemia | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Hypoxia | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| INTERSTITIAL MARKING INCREASED | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Icterus | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Idiopathic | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Idiopathic Hypereosinophilic Syndrome | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Idioventricular rhythm | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 4 |
| Ileus | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Illicit drug use | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Impaired exercise tolerance | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Implantation of CRT-D | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Implantation of artificial heart | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Implantation of cardiac support device (CSD) | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Implantation of permanent intravenous cardiac pacemaker | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Implantation of rechargeable cardiac contractility modulation [CCM], total system | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Increased abdominal girth | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Increased albumin | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Increased body mass index | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Increased central venous pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 2 |
| Increased protein diet | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Increased pulmonary arterial wedge pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Increased venous pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Infarction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Infectious disease of lung | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Infiltrative disorder | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Influenza vaccination | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Influenza-like illness | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Inhaled bronchodilator therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Insertion of dual chamber pacemaker | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Inspra | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 6 |
| Intermittent pneumatic compression device | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| International Normalized Ratio | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Intra-Aortic Balloon Pumping | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Intra-aortic balloon pump device | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Intracardiac mass | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Intracardiac pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Intracardiac thrombus | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Intracoronary brachytherapy using fluoroscopic guidance | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Intravascular US scan | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Invasive mechanical ventilation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Iodine 123 meta-iodobenzylguanidine study | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Iron deficiency | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Iron sucrose | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Iron supplement therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Irritable Mood | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Ischemic Cerebrovascular Accident | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Isotonic exercise | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Isovolumic relaxation Time | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Istaroxime | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Itraconazole | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Jugular vein distension | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Jugular venous engorgement | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Jugular venous pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Jugular venous pulse | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| LDL Cholesterol Lipoproteins | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left Atrium Dimension | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left atrial hypertrophy | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left atrial pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left atrium cavity size | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular aneurysm | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Left ventricular assist device | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Left ventricular diastolic dysfunction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular dilatation | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular ejection fraction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular ejection fraction decreased | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular ejection fraction decreased | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Left ventricular end-diastolic cavity size | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular end-diastolic dimension | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular end-systolic cavity size | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular end-systolic dimension | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular isovolumic relaxation | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular mass | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular size | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular systolic dysfunction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular wall motion | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular wall motion abnormality | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Left ventricular wall thickness | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Leukocytes | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Licorice | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Ligation of patent ductus arteriosus | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Limits sodium intake | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Lipid-lowering therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Livedo Reticularis | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Liver Dysfunction | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Lobar Pneumonia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 3 |
| Loeffler Syndrome | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Lorazepam | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Low Cardiac Output | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Low Cardiac Output | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Low QRS voltages | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Low sodium diet | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Low ventricular voltage by EKG | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 4 |
| Lytic | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| MCHC - low | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| MITRAL LEAFLET FLAIL | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| MITRAL REGURGITATION MURMUR | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| MYOCARDIAL INFARCTION RIGHT VENTRICULAR | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Magnesium supplement | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Magnetic Resonance Angiography | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Magnetic resonance imaging of heart for assessment of myocardial viability | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 3 |
| Maintaining Intravenous Access | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Malnutrition | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Maximum oxygen uptake | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Maze procedure for atrial arrhythmia | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Mean Arterial Pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Measurement of cardiac output | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Measurement of central venous pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Measurement of gas exchange | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Measurement of urine output | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Mechanical ventilation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Medication Nonadherence | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Metabolic acidosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Metformin | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Metformin | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Methamphetamine | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Methyldopa | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Methylphenidate | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Midazolam | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Mitral chordae rupture | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Monitor fluid intake and output | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Mottled skin | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Multiple gated acquisition scanning | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Multiple intracardiac shunts | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Multisite ventricular pacing | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Multisite ventricular pacing | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Muscle Weakness | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Muscle strain | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Muscular Atrophy | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Muscular Dystrophies, Limb-Girdle | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 4 |
| Mustard procedure for transposition repair | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Myocardial fibrosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Myocardial imaging for infarct, planar technique | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Myocardial perfusion | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Myocardial perfusion stress imaging using Thallium 201 | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Myocardial perfusion stress imaging using technetium 99m metaiodobenzylguanidine tetrofosmin | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Myopericarditis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| N-terminal pro-B-type natriuretic peptide | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Narrow pulse pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Natural immunosuppression | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Nausea | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Neuromuscular Electrical Stimulation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Neutrophilia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Nicotinic Acids | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Nitrates | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Nitroglycerin Transdermal Patch | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 5 |
| Nocturia | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Nocturnal awakening | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Nonischemic congestive cardiomyopathy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Nonrebreather oxygen mask | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Nonspecific Intraventricular Conduction Delay | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Nonsustained ventricular tachycardia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 6 |
| Norepinephrine measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Nuclear Stress Test | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Obesity cardiomyopathy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Oral Glucose Tolerance Test | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Orthostatic blood pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Orthostatic blood pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Oxygen Consumption | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Oxygen saturation test result | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| P wave duration (observable entity) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| PACEMAKER DDD | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| PACEMAKER VVI PLACEMENT | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| PARASTERNAL LIFT | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| PERIHILAR PULMONARY INFILTRATE | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| PULMONARY EDEMA INTERSTITIAL | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| PULMONARY EDEMA INTERSTITIAL | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Paget's Disease of Bone | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Pain or discomfort caused by edema | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Pallor | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Paroxysmal supraventricular tachycardia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 6 |
| Patent ductus arteriosus | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Patient Care Team | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Patient education (procedure) | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Peak velocity of tricuspid regurgitation | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Penicillins | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Percutaneous Coronary Intervention | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Percutaneous Coronary Intervention | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Perfusion | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pergolide | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Pericardiectomy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Pericarditis, Constrictive | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Peripheral Stem Cell Transplantation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Peripheral arterial embolism | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Peripheral oxygen saturation | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Peripheral perfusion | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Permanent atrial fibrillation | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 6 |
| Pharmacologic and exercise stress test | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Phentermine | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Phenylephrine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 3 |
| Physical activity decreased | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Placement of stent | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Placental infarct | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Plasma Uric Acid Test | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Plasma creatinine level | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Plasma pro-brain natriuretic peptide level | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Platelet Count measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 4 |
| Pleural Rub | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Pleural fluid examination | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pneumococcal vaccination | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Pneumococcal vaccine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Polydipsia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Polysomnography | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Positive inotropic drug | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Post-discharge follow-up | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Postcardiotomy syndrome | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Postmyocardial infarction syndrome | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 5 |
| Potassium electrolyte | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Potassium supplement | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Potassium:SCnc:Pt:Ser/Plas:Qn | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pregnancy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Presence of Q wave | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Private home-based care | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Prolonged QRS duration | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Prophylactic diuretic therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Prosthetic valve | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Prothrombin time increased | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Provider orders for life-sustaining treatment | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Proximal Left Anterior Descending Coronary Artery Stenosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pseudoephedrine | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Psychosocial assessment (procedure) | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Pulmonary Artery Catheterization | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Pulmonary Vascular Resistance | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pulmonary Venous Wedge Pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pulmonary arterial hypertension | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 3 |
| Pulmonary arterial systolic pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pulmonary artery diastolic pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pulmonary artery pressure monitoring | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Pulmonary venous congestion | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pulse Pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pulse Pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Pulse irregular | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Pulse oximeter | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pulse rhythm | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pulsed wave ultrasonic Doppler | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Pulsus alternans | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| QRS complex duration (observable entity) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| QRS duration:Time:Point in time:Heart:Quantitative:EKG | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Radionuclide imaging of myocardial perfusion with ejection fraction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Raised jugular venous pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Referral to cardiac surgery service | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Relaxin | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Renin measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Repair of tricuspid valve | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Reperfusion Therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Resistance Training | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Resting Dyspnea | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Restrictive cardiomyopathy secondary to familial storage disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Restrictive cardiomyopathy secondary to infiltrations | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Retinopathy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Rhonchi | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Right atrial enlargement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Right atrial pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Right sided infective endocarditis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Right ventricular assist device | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Right ventricular cavity size | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Right ventricular dilatation | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Right ventricular heave | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Right ventricular systolic dysfunction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Right ventricular systolic pressure increased | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Right ventricular systolic pressure level | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ring annuloplasty (procedure) | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Rotational Atherectomy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Rubidium | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| ST segment depression (finding) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 4 |
| ST segment elevation (finding) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 4 |
| ST segment elevation myocardial infarction | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Selenium | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Serum albumin measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Serum creatinine level | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Serum creatinine raised | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Serum cystatin C measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Serum digoxin measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Serum fasting glucose measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Serum magnesium measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Serum potassium measurement | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Serum potassium measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Serum sodium measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Serum total cholesterol measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Sheng-Mai San | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Shunt left-right intracardiac | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Sinus Tachycardia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 4 |
| Sinus Tachycardia | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 4 |
| Sitting position | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Social support | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Sodium electrolyte | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Sodium intake | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Somatotropin deficiency | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Somatotropin-Releasing Hormone | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Streptomycin | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Structure of jugular vein | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Sudden unexpected nocturnal death syndrome | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 5 |
| Sulfonamides | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Supine hypotension | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Supraventricular tachyarrhythmia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 4 |
| Surgical reverse remodeling | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Surgical ventricular restoration procedure | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Sustained ventricular tachycardia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 6 |
| Systemic infection | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Systolic Pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Systolic Pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Systolic dysfunction | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Systolic dysfunction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| T wave alternans | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| T' wave amplitude.lead V1:Elpot:Pt:Heart:Qn:EKG | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| TRICUSPID REGURGITATION MURMUR | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Tachycardia, Atrioventricular Nodal Reentry | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Tachypnea | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Tai Chi | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Taurine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Taxoids | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Telephone follow-up | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Testosterone | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Testosterone Transdermal Patch | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Testosterone patch | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Tetanus Vaccine | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Therapeutic immunosuppression | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Thiamine | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Thoracentesis | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Thoracic impedance | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Thromboembolism | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Thyroid function tests abnormal | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Thyrotropin | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Tissue velocity | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Tobacco | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Tobacco smoking behavior | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Tobacco use | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Total Peripheral Resistance | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Transaminase raised | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Transcatheter mitral valve repair | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Transfusion Of Blood Products | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Transmyocardial revascularization by laser technique | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 3 |
| Transvenous insertion of pacing electrode for left ventricular pacing | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Triglycerides | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Trimetazidine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 3 |
| Troponin increased | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| UCN2 protein, human | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| UCN3 protein, human | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| US scan of thoracic aorta | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Unable to walk | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Uncontrolled hypertension | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Uncontrolled hypertension | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Urinary Catheterization | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Urine albumin measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Urine volume finding | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| VENOUS STASIS CHRONIC CHANGE | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Valsalva Maneuver | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Valsalva Maneuver | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Valvular disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Valvular disease | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Valvular function features | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Vasopressin Antagonist | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Velocity-time integral | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Venous blood sampling | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Ventricular Heart Rate | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ventricular Remodeling | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 2 |
| Ventricular Remodeling | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 2 |
| Ventricular dyssynchrony | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ventricular enlargement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ventricular enlargement | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Ventricular filling pressure increased | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ventricular filling pressure increased | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ventricular filling pressure increased | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Ventricular muscle ablation for arrhythmia | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Ventricular pacing at high rates | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Ventricular segment | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ventricular volume | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Ventriculomyotomy for idiopathic hypertrophic subaortic stenosis | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Viral myocarditis | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| Vital capacity | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Volume status | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Vomiting | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| WATER, O-15, | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Waist Circumference | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Wedge Pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| Weight Gain | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Weight reduction regimen | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| Wheezing | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Xerostomia | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| Yoga | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| abnormal myocardial texture | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| abnormalities of lv diastolic filling | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| acute | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| acute dyspnea | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| acute valvular insufficiency | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| adaptive servo-ventilation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| adequacy of perfusion | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| adiponectin | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| aldosterone | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| alpha-Atrial Natriuretic Peptide | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| alveolar fluid | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| ambulatory | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| anagrelide | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| aortic valve replacement transcatheter | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| aortic valve surgery | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| apical biplane method of discs | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| assisted ventilation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| atrial fibrillation surgery | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| atrial heart rate and rhythm | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| atrial size and dimensions | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| atrial tachycardia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 6 |
| av plane systolic excursion | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| avp antagonists | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| beta Thalassemia | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| biatrial enlargement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| biomarkers of myocardial injury or fibrosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| blood pressure response to valsalva maneuver | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| bridge to candidacy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| bridge to decision | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| bridge to recovery | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| bridge to transplantation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| bridge-to-recovery, btr | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| butterfly pattern of alveolar opacities | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| cancer radiation therapy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| cardiac chamber size and function | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| cardiac electrophysiology | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| cardiac evaluation of right heart pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| cardiac myosin activators | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| cardiac valve area | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| carvedilol-cr | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| catheterization with infusion of dobutamine | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| cd-np | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| cha2ds2-vasc | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| chamber sizes | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| change in diameter on inspiration | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| chimeric natriuretic peptide | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| cilostazol | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| concomitant anthracycline therapy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| continuous inotropic infusions | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| continuous intravenous infusion of a positive inotropic agent | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| control hypertension | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| controlling the ventricular rate | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| cool, mottled extremities | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| coordination of care services | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| coronary revascularisation | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| creatine analogs | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| creatinine concentration (serum or plasma) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| cumulative anthracycline dose | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| cyclic respiration | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| daily sodium intake | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| decreased fractional shortening at midwall | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| deformation imaging | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| delayed enhancement from t1-weighted images | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| destination therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| dialysis | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| diffuse hypokinesis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| diffusely distended veins of neck | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| diminished airflow | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| diminished mental acuity | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| diminished volume or low-amplitude central arterial (i.e., femoral or carotid) pulses | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| discharge education | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| disease (or disorder); valve, valvular (obstructive) (regurgitation) | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| disease-modifying neurohumoral antagonists | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| displaced, diffuse heave | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| docosahexaenoic acid | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| docosapentaenoic acid | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| doppler assessment | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| doppler systolic and diastolic indices | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| dyskinetic area over the precordium | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| e' | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| e/a ratio | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| e/e' ratio | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| e/ea | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| early (e) and atrial (a) waveforms | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| early diastolic myocardial velocities (e') | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| echocardiography: diastolic regurgitant velocity | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| echocardiography: enlarged left atrium | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| echocardiography: fractional shortening of left ventricle | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| echocardiography: internal diameter of inferior vena cava | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| echocardiography: left atrial volume | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| echocardiography: systolic deceleration time of mitral valve | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| echocardiography: thickness of ventricular septum | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| echocardiography: valvular mitral stenosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| edpvr | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| electrocardiogram: axis QRST angle | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| electrocardiogram: intraventricular conduction delay (IVCD) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| elevated neck veins | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| elevated plasma natriuretic peptide concentration | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| elevations in bilirubin | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| end-diastolic pressure (edp) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| end-diastolic pressure-volume relationship | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| end-diastolic regurgitant jet velocity | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| end-systolic diameter | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| engorged hilar pulmonary arteries | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| environmental or medical exposure to cardiotoxic substances | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| esmolol | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 3 |
| examination of apical impulse | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| exercise capacity | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| eye-balling | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| fasting lipid panel | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| ferric carboxymaltose | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| flow redistribution | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| follow-up | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| gene therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| ghrelin | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| giant v waves | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| growth hormone treatment | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| guideline-directed medical therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| has-bled score | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| heart rate variability | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| height of rales | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| hemorrhagic stroke | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| high-fat dairy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| history of mi or acs | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| holistic management | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| hrv | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| hydralazine-nitrate combination | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| hypertensive emergency | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| iatrogenic causes | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| idarubicin | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 3 |
| implantable monitors | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| improved access to care | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| improved exercise duration | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| improvement in exercise capacity | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| increased p wave amplitude in lead ii | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| increased peak doppler peak e | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| increased salivary endothelin levels | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| increased time to recover after exercise | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| infusion of autologous bone marrow-derived cells (bmcs) | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| inspiratory collapse of at least 50% | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| insulin | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| interventricular conduction delay | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| intracardiac filling pressures | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| intracoronary autologous bone-marrow cell transfer | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| intravascular volume | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| intravenous inotropic support | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| isoniazid | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| jugular venous pulsations | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| left atrial appendage closure | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| left atrial volume index | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| left main coronary artery stenosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| left ventricular filling pressure | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| left ventricular outflow tract reconstruction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| left ventricular volumes | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| liver edge moderate pulsatile enlargement | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| lixivaptan | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| loss of mental acuity | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| lv diastolic function | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| lv diastolic stiffness | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| lv end-systolic diameter | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| lv end-systolic volume index | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| lv outflow tract velocity time integral | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| lv reconstruction | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| lv regional function | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| lv sphericity index | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| lv wall motion score index | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| magnetic resonance imaging of heart for morphology | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| maintenance of sinus rhythm | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| managed at tertiary heart failure centres | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| managed in an intensive or coronary care unit | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| mass | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| maternal placental syndrome | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| maximum velocities | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| mean gradient | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| measurement of the rate during moderate exercise | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| mechanical dyssynchrony | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| mediastinum | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| memorial symptom assessment scale | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| midregional fragment of proadrenomedullin | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| midregional pro-atrial natriuretic peptide, human | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| mitral and tricuspid insufficiency murmurs | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| mitral annular velocity | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| mitral inflow during valsalva manoeuvre | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| mitral inflow e/a ratio | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| mitral inflow pattern | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| mitral regurgitant blood flow | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| mitral valve inflow pattern | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| mitral valve papillary muscle rupture | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| mobility requires assistance | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| modest exercise | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| modified simpson's rule | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| multidisciplinary care conference | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| muscle transfer | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| mycophenolate mofetil | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| myocardial mass | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| myomectomy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| myoplasty | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| myosin light chain kinase i | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| neurohumoral antagonists | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| noninvasive cardiac imaging | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| noninvasive evaluation of lv function | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| noninvasive imaging | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| nuclear imaging | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| nurse-based case management | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| obstructive valvular disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| omecamtiv mecarbil | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| orthostatic testing | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| overall blood pressure | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| overnight sleep study | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| palliative care service | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| palpable filling waves | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| palpable pulmonary artery pulsations | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| passive ventricular constraint | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| patient monitoring: daily weights | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| peak gradient | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| peak mitral inflow e wave velocity | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| peep | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| percutaneous edge-to-edge repair | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| percutaneous partial pumps | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| peribronchial cuffing | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| peripheral coolness | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| peripheral eosinophilia | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| pet baseline perfusion deficits | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| pet metabolic deficits | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| pet metabolic/perfusion mismatch | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| pheochromocytoma | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| pickering syndrome | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| positive abdominojugular reflux | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| precordial thrill | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| presacral edema | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| preserved ef | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| previous history of smoking | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| progenitor cell-based myocardial repair | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| prominence of the right ventricle | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| prominent upper lobe vasculature | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| proximal left anterior descending coronary artery stenosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| proximal left anterior descending stenosis | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| pseudoinfarct pattern | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| pulmonary arterial vasodilator therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| pulmonary rales | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| pulmonary vasodilators | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 3 |
| pulmonary vein flows | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| pulmonary venous inflow pattern | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| pulmonary venous inflow velocities | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| pulse-wave and tissue doppler | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| purple-blue nail bed | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| qrs non-dipolar voltage | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| qrs width | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| regional cardiac wall motion dysfunction | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| regional myocardial thinning | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| regular physical activity | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| regurgitant valvular disease | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| remote telemonitoring programs | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| repair of heart valve | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| replacement; valve | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| repolarization changes | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| respiratory gaseous exchange | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| right upper quadrant discomfort | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| right ventricular pacing | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| rosuvastatin | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 3 |
| rv size | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| satavaptan | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| sequential nephron blockade | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| serum BUN/creatinine ratio | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| serum Calcium measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| serum biomarkers | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| serum hemoglobin | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| severe hypertension | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| signs of peripheral hypoperfusion | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| skeletal myopathy | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| sodium excretion | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| soluble st2 | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| sparkling pattern | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| specialized hf clinics | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| sphericity index | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| st2 | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| strain rate | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| stress test resting diastolic BP | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| structured telephone support | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| stv5 depression | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| supplemental oxygen therapy | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| surgical ventricular reconstruction | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| symptoms related to hypoxemia | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| systolic hypotension | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| systolic lv function | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| systolic tissue doppler velocities | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| tapse | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| technetium tc 99 | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| teichholz | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| telephonic case management | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| terry nails | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| thallium activity score | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| the ratio of early to late diastolic filling (e/a | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| thyroid-stimulating hormone measurement | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| tissue doppler e' wave velocity | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| tissue doppler imaging | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| tissue wasting | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| transitional care planning | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| transmural extent of scar | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| tricuspid or mitral regurgitant murmur | http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms | 0 | n/a | 1 |
| valve function | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| valvular gradients | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| valvular structure and function | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| valvuloplasty | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| vaptans | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| vasopressin v2 receptor antagonists | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| velocity of early diastolic filling (evel | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| velocity of filling with atrial contraction (avel | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| ventricular reconstruction | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| ventricular systolic and diastolic function | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| ventricular systolic and diastolic function | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| viability | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| viable lv myocardium | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| visual assessment of ef | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| wearable defibrillator vest | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| worsening hypertension | http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors | 0 | n/a | 1 |
| written discharge instructions | http://bmi.utah.edu/ontologies/hfontology/Treatment | 0 | n/a | 1 |
| x-ray of chest: mass of heart | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |
| x-ray of chest: pulmonary veins Kerley's B lines (linear + pleura) | http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results | 0 | n/a | 1 |

### Hollow categories (leaf classes near the top whose sibling categories have content): 1089

- depth 1: **AORTIC REGURGITATION ACUTE** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Abruptio Placentae** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Actual Non Adherence To Dietary Regime** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Aging** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Alcohol consumption** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Amphetamine Abuse** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Amphotericin B** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Anorexia Nervosa** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Arteriovenous fistula** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Ascending aortic dissection** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Atrial Septal Defects** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Atrial natriuretic peptide increased** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Beam Radiation of Chest using Electrons** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Bland White Garland Syndrome** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Blood Transfusion** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **COPD exacerbation** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Cancer Diagnosis** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Cardiac Output, High** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Cardiac Tamponade** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Cardiotoxicity** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Cardiotoxins** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Carnitine deficiency** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Catecholamines** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Cerebrovascular accident** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Chemotherapy Regimen** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Chloroquine** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Chronic lung disease** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Cobalt** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Cocaine Abuse** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Cocaine Cardiomyopathy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Congestive heart failure due to valvular disease** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Deep Vein Thrombosis** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Dexfenfluramine** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Diabetic Cardiomyopathy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Dietary indiscretion** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Dietary sodium - high** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Dilated cardiomyopathy secondary to toxic reaction** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Dissection of aorta** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Doppler echocardiography: extracardiac shunt** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Egg intake** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Elderly (population group)** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Emotional Stress** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Emphysema** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Environmental Exposure** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Environmental Stress** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Ephedra** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Ephedrine** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Ergot Alkaloids** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Estrogens** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Exacerbation of asthma** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Excessive alcohol consumption** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Excessive sodium intake** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Exposure to cardiotoxins** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Exposure to toxin** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **FH: Cardiomyopathy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **FH: Muscular dystrophy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **FH: Sudden infant death** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Fabry Disease** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Family history of conduction disorder of the heart** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Family history of heart failure** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Fasting hyperglycaemia** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Female** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Fenfluramine** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Fever** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Gaucher Disease** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **H/O: alcoholism** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **H/O: angina pectoris** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **H/O: asthma** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **H/O: diabetes mellitus** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **H/O: heart failure** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **H/O: thyroid disorder** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **High density lipoprotein deficiency** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **History of cardiac arrest** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **History of myocardial infarction** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Hypertensive crisis** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Hypocalcemia** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Idiopathic** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Idiopathic Hypereosinophilic Syndrome** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Illicit drug use** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Increased body mass index** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Infectious disease of lung** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Infiltrative disorder** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Influenza-like illness** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Iron deficiency** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Ischemic Cerebrovascular Accident** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Itraconazole** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Licorice** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Liver Dysfunction** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Loeffler Syndrome** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **MITRAL LEAFLET FLAIL** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **MYOCARDIAL INFARCTION RIGHT VENTRICULAR** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Malnutrition** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Medication Nonadherence** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Methamphetamine** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Methyldopa** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Methylphenidate** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Mitral chordae rupture** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Multiple gated acquisition scanning** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Multiple intracardiac shunts** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Myopericarditis** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Nonischemic congestive cardiomyopathy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Obesity cardiomyopathy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Paget's Disease of Bone** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Patent ductus arteriosus** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Penicillins** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Pergolide** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Pericarditis, Constrictive** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Peripheral arterial embolism** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Phentermine** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Placental infarct** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Polydipsia** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Postcardiotomy syndrome** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Pregnancy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Pseudoephedrine** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Restrictive cardiomyopathy secondary to familial storage disease** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Restrictive cardiomyopathy secondary to infiltrations** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Retinopathy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Right sided infective endocarditis** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **ST segment elevation myocardial infarction** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Shunt left-right intracardiac** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Somatotropin deficiency** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Streptomycin** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Sulfonamides** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Systemic infection** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Tachycardia, Atrioventricular Nodal Reentry** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Taxoids** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Tetanus Vaccine** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Thromboembolism** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Tobacco** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Tobacco smoking behavior** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Tobacco use** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Transfusion Of Blood Products** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Ventricular pacing at high rates** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Viral myocarditis** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **acute** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **acute valvular insufficiency** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **anagrelide** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **beta Thalassemia** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **cancer radiation therapy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **cilostazol** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **concomitant anthracycline therapy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **cumulative anthracycline dose** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **disease (or disorder); valve, valvular (obstructive) (regurgitation)** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **environmental or medical exposure to cardiotoxic substances** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **hemorrhagic stroke** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **high-fat dairy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **history of mi or acs** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **hypertensive emergency** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **iatrogenic causes** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **isoniazid** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **maternal placental syndrome** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **mediastinum** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **mitral valve papillary muscle rupture** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **obstructive valvular disease** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **pheochromocytoma** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **pickering syndrome** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **previous history of smoking** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **regurgitant valvular disease** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **severe hypertension** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **skeletal myopathy** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **worsening hypertension** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 1: **Diastolic dysfunction** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Dietary sodium intake** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Glomerular filtration rate decreased** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Serum potassium measurement** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Systolic dysfunction** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Valvular disease** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Dysglycemia** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Uncontrolled hypertension** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **High dose** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Metformin** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Multisite ventricular pacing** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Percutaneous Coronary Intervention** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **(a pulm-a mitral) duration** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **3-Iodobenzylguanidine** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **6-minute walk test** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **99mtc-dpd scan** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **A wave** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Abnormal** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Activity level** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Aldosterone measurement, serum** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Alveolar edema** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Ambulatory continuous electrocardiography [ECG]** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Ammonia N-13** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Angiotensin II** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Anterior Q wave** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Arterial Lines** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Aspartate Transaminase** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Bicarbonate measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Blood Circulation Time** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Body Surface Area** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **C-reactive protein** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **C-reactive protein measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **CHEST XRAY PULMONARY VASCULAR REDISTRIBUTION** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Cardiac biomarkers** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Cardiac blood pool imaging** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Cardiac end-diastolic volume** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Cardiac index** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Cardiac troponin T measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Cardiopulmonary Exercise Test** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Carnitine** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Chest X-ray** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Chlorides** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Color doppler ultrasound** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Continuous Sphygmomanometers** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Continuous wave ultrasonic Doppler** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Contraction alkalosis** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Contrast neuroradiography** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Coronary artery calcification** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Creatine kinase MB measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Cystatin C increased** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **DIGOXIN LEVEL ELEVATED** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Deceleration time** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Decreased albumin** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Decreased cardiac ejection fraction** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Differential white blood cell count procedure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Digoxin measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Dilated left ventricle** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Dilation of left atrial chamber** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Dilation of left ventricular chamber** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Doppler Ultrasound Imaging** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Doppler continuous wave** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Doppler echocardiography: abnormal diastolic relaxation** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **E wave.max/A wave.max:VelRto:Pt:Mitral valve:Qn:US.doppler** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **ECG: atrial fibrillation** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **ECG: atrial flutter** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Echocardiography, Stress, Dobutamine** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Effective regurgitant orifice** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Ejection fraction (finding)** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Ejection fraction normal** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Electrocardiogram P wave biphasic** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Electrocardiogram poor R-wave progression** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Electrocardiogram: P-R interval** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Electrocardiogram: left ventricle hypertrophy (finding)** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Electrolytes measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Electrolytes measurement, serum** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Elevated serum creatine kinase** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Endothelin measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Entire inferior vena cava** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Enzyme-Linked Immunosorbent Assay** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Epidermal Growth Factor Receptor** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Fasting lipid profile** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Fatty acids.omega 3:SCnc:Pt:Ser/Plas:Qn** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Ferritin** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Finding of liver enzyme levels** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Fluid intake** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Fractional shortening.minor axis:LenFr:Pt:Heart.ventricle.left:Qn:US** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Galectin 3** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Genetic screening method** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Glycosylated hemoglobin A** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Gradient.mean** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Gradient.systole.max:Pres:Pt:Tricuspid valve.regurgitant jet:Qn:US.doppler** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **HEART SIZE** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **HYPONATREMIA EUVOLEMIC** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Heart sounds abnormal** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Hematocrit level** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Hemodynamic resistance:Resistance:Point in time:Systemic vasculature:Quantitative** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Hemoglobin low** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Hemosiderin-laden macrophage** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **High Density Lipoprotein Cholesterol** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Hydrogen Carbonate** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Hyperuricemia** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Hypokinesia** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Hypomagnesemia** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **INTERSTITIAL MARKING INCREASED** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Increased albumin** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Increased pulmonary arterial wedge pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Infarction** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **International Normalized Ratio** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Intracardiac mass** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Intracardiac pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Intracardiac thrombus** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Intravascular US scan** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Iodine 123 meta-iodobenzylguanidine study** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Isovolumic relaxation Time** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **LDL Cholesterol Lipoproteins** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left Atrium Dimension** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left atrial hypertrophy** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left atrial pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left atrium cavity size** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular diastolic dysfunction** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular dilatation** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular ejection fraction** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular end-diastolic cavity size** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular end-diastolic dimension** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular end-systolic cavity size** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular end-systolic dimension** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular isovolumic relaxation** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular mass** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular size** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular systolic dysfunction** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular wall motion** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular wall motion abnormality** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Left ventricular wall thickness** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Leukocytes** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Low QRS voltages** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **MCHC - low** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Maximum oxygen uptake** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Measurement of cardiac output** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Measurement of central venous pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Measurement of gas exchange** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Measurement of urine output** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Metabolic acidosis** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Monitor fluid intake and output** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Muscle strain** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Myocardial fibrosis** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Myocardial imaging for infarct, planar technique** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Myocardial perfusion** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Myocardial perfusion stress imaging using Thallium 201** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Myocardial perfusion stress imaging using technetium 99m metaiodobenzylguanidine tetrofosmin** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **N-terminal pro-B-type natriuretic peptide** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Neutrophilia** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Nonspecific Intraventricular Conduction Delay** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Norepinephrine measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Nuclear Stress Test** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Oral Glucose Tolerance Test** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Oxygen Consumption** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Oxygen saturation test result** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **P wave duration (observable entity)** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **PERIHILAR PULMONARY INFILTRATE** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Peak velocity of tricuspid regurgitation** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Perfusion** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Peripheral oxygen saturation** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Pharmacologic and exercise stress test** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Plasma Uric Acid Test** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Plasma creatinine level** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Plasma pro-brain natriuretic peptide level** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Pleural fluid examination** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Polysomnography** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Potassium electrolyte** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Potassium:SCnc:Pt:Ser/Plas:Qn** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Presence of Q wave** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Prolonged QRS duration** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Prothrombin time increased** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Proximal Left Anterior Descending Coronary Artery Stenosis** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Pulmonary Vascular Resistance** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Pulmonary Venous Wedge Pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Pulmonary arterial systolic pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Pulmonary artery diastolic pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Pulmonary venous congestion** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Pulse oximeter** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Pulse rhythm** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Pulsed wave ultrasonic Doppler** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **QRS complex duration (observable entity)** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **QRS duration:Time:Point in time:Heart:Quantitative:EKG** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Radionuclide imaging of myocardial perfusion with ejection fraction** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Renin measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Right atrial enlargement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Right atrial pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Right ventricular cavity size** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Right ventricular dilatation** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Right ventricular systolic dysfunction** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Right ventricular systolic pressure increased** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Right ventricular systolic pressure level** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Rubidium** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Selenium** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Serum albumin measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Serum creatinine level** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Serum creatinine raised** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Serum cystatin C measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Serum digoxin measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Serum fasting glucose measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Serum magnesium measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Serum sodium measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Serum total cholesterol measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Sodium electrolyte** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Sodium intake** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **T wave alternans** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **T' wave amplitude.lead V1:Elpot:Pt:Heart:Qn:EKG** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Thiamine** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Thyroid function tests abnormal** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Thyrotropin** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Tissue velocity** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Total Peripheral Resistance** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Transaminase raised** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Triglycerides** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Troponin increased** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **US scan of thoracic aorta** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Urine albumin measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Urine volume finding** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Valvular function features** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Velocity-time integral** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Ventricular Heart Rate** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Ventricular dyssynchrony** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Ventricular filling pressure increased** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Ventricular segment** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Ventricular volume** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Vital capacity** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Volume status** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **WATER, O-15,** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Wedge Pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **abnormal myocardial texture** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **abnormalities of lv diastolic filling** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **adiponectin** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **alpha-Atrial Natriuretic Peptide** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **alveolar fluid** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **apical biplane method of discs** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **atrial heart rate and rhythm** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **atrial size and dimensions** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **av plane systolic excursion** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **biatrial enlargement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **biomarkers of myocardial injury or fibrosis** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **butterfly pattern of alveolar opacities** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **cardiac chamber size and function** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **cardiac electrophysiology** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **cardiac evaluation of right heart pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **cardiac valve area** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **chamber sizes** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **change in diameter on inspiration** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **creatinine concentration (serum or plasma)** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **daily sodium intake** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **decreased fractional shortening at midwall** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **deformation imaging** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **delayed enhancement from t1-weighted images** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **diffuse hypokinesis** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **docosahexaenoic acid** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **docosapentaenoic acid** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **doppler assessment** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **doppler systolic and diastolic indices** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **e'** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **e/a ratio** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **e/e' ratio** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **e/ea** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **early (e) and atrial (a) waveforms** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **early diastolic myocardial velocities (e')** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **echocardiography: diastolic regurgitant velocity** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **echocardiography: enlarged left atrium** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **echocardiography: fractional shortening of left ventricle** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **echocardiography: internal diameter of inferior vena cava** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **echocardiography: left atrial volume** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **echocardiography: systolic deceleration time of mitral valve** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **echocardiography: thickness of ventricular septum** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **echocardiography: valvular mitral stenosis** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **edpvr** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **electrocardiogram: axis QRST angle** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **electrocardiogram: intraventricular conduction delay (IVCD)** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **elevated plasma natriuretic peptide concentration** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **elevations in bilirubin** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **end-diastolic pressure (edp)** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **end-diastolic pressure-volume relationship** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **end-diastolic regurgitant jet velocity** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **end-systolic diameter** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **engorged hilar pulmonary arteries** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **eye-balling** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **fasting lipid panel** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **flow redistribution** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **heart rate variability** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **hrv** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **increased p wave amplitude in lead ii** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **increased peak doppler peak e** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **increased salivary endothelin levels** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **inspiratory collapse of at least 50%** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **interventricular conduction delay** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **intracardiac filling pressures** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **intravascular volume** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **left atrial volume index** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **left main coronary artery stenosis** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **left ventricular filling pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **left ventricular outflow tract reconstruction** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **left ventricular volumes** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **lv diastolic function** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **lv diastolic stiffness** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **lv end-systolic diameter** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **lv end-systolic volume index** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **lv outflow tract velocity time integral** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **lv regional function** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **lv sphericity index** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **lv wall motion score index** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **magnetic resonance imaging of heart for morphology** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **mass** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **maximum velocities** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **mean gradient** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **measurement of the rate during moderate exercise** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **mechanical dyssynchrony** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **memorial symptom assessment scale** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **midregional fragment of proadrenomedullin** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **midregional pro-atrial natriuretic peptide, human** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **mitral annular velocity** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **mitral inflow during valsalva manoeuvre** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **mitral inflow e/a ratio** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **mitral inflow pattern** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **mitral regurgitant blood flow** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **mitral valve inflow pattern** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **modified simpson's rule** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **myocardial mass** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **myosin light chain kinase i** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **noninvasive cardiac imaging** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **noninvasive evaluation of lv function** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **noninvasive imaging** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **nuclear imaging** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **orthostatic testing** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **overnight sleep study** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **peak gradient** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **peak mitral inflow e wave velocity** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **peribronchial cuffing** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **peripheral eosinophilia** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **pet baseline perfusion deficits** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **pet metabolic deficits** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **pet metabolic/perfusion mismatch** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **preserved ef** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **prominence of the right ventricle** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **prominent upper lobe vasculature** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **proximal left anterior descending coronary artery stenosis** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **proximal left anterior descending stenosis** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **pseudoinfarct pattern** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **pulmonary vein flows** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **pulmonary venous inflow pattern** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **pulmonary venous inflow velocities** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **pulse-wave and tissue doppler** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **qrs non-dipolar voltage** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **qrs width** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **regional cardiac wall motion dysfunction** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **regional myocardial thinning** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **repolarization changes** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **respiratory gaseous exchange** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **rv size** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **serum BUN/creatinine ratio** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **serum Calcium measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **serum biomarkers** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **serum hemoglobin** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **sodium excretion** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **soluble st2** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **sparkling pattern** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **sphericity index** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **st2** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **strain rate** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **stress test resting diastolic BP** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **stv5 depression** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **systolic lv function** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **systolic tissue doppler velocities** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **tapse** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **technetium tc 99** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **teichholz** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **thallium activity score** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **the ratio of early to late diastolic filling (e/a** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **thyroid-stimulating hormone measurement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **tissue doppler e' wave velocity** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **tissue doppler imaging** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **transmural extent of scar** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **valve function** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **valvular gradients** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **valvular structure and function** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **velocity of early diastolic filling (evel** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **velocity of filling with atrial contraction (avel** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **ventricular systolic and diastolic function** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **ventricular systolic and diastolic function** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **viability** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **viable lv myocardium** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **visual assessment of ef** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **x-ray of chest: mass of heart** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **x-ray of chest: pulmonary veins Kerley's B lines (linear + pleura)** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 1: **Body mass index procedure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Left ventricular ejection fraction decreased** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Low Cardiac Output** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Orthostatic blood pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **PULMONARY EDEMA INTERSTITIAL** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Pulse Pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Systolic Pressure** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Valsalva Maneuver** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Ventricular enlargement** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Ventricular filling pressure increased** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Air hunger** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Anorexia** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Anxiety** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Apex beat sustained** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Ascites** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Basilar Rales** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Beau's lines** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Bedridden** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Bloated feeling** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Blood pressure systolic and diastolic** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Body Height** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Body Weight decreased** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Body weight:Cmplx:Enctr^frst:^Patient:Set** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Chest dull to percussion** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Cold extremities** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Congestion** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Decreased breath sounds** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Decreased systolic arterial pressure** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Diaphoresis** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Diaphoretic** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Diastolic blood pressure** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Disturbance in mood** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Dizziness** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Early satiety** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Exercise Tolerance** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Exercise capacity decreased** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Extremity skin temperature** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Feeling hopeless** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Flash pulmonary oedema** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Hepatic congestion** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Hepatojugular reflux** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Hepatomegaly** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Hypotension symptomatic** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Hypothermia, natural** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Hypovolemia** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Hypoxia** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Icterus** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Ileus** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Impaired exercise tolerance** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Increased abdominal girth** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Increased venous pressure** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Irritable Mood** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Jugular vein distension** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Jugular venous engorgement** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Jugular venous pressure** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Jugular venous pulse** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Livedo Reticularis** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **MITRAL REGURGITATION MURMUR** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Mean Arterial Pressure** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Mottled skin** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Muscle Weakness** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Muscular Atrophy** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Narrow pulse pressure** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Nausea** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Nocturia** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Nocturnal awakening** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **PARASTERNAL LIFT** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Pain or discomfort caused by edema** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Pallor** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Peripheral perfusion** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Physical activity decreased** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Pleural Rub** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Pulse irregular** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Pulsus alternans** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Raised jugular venous pressure** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Resting Dyspnea** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Rhonchi** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Right ventricular heave** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Structure of jugular vein** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Supine hypotension** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **TRICUSPID REGURGITATION MURMUR** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Tachypnea** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Unable to walk** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **VENOUS STASIS CHRONIC CHANGE** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Vomiting** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Waist Circumference** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Weight Gain** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Wheezing** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Xerostomia** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **acute dyspnea** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **adequacy of perfusion** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **ambulatory** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **blood pressure response to valsalva maneuver** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **cha2ds2-vasc** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **cool, mottled extremities** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **cyclic respiration** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **diffusely distended veins of neck** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **diminished airflow** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **diminished mental acuity** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **diminished volume or low-amplitude central arterial (i.e., femoral or carotid) pulses** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **displaced, diffuse heave** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **dyskinetic area over the precordium** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **elevated neck veins** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **examination of apical impulse** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **exercise capacity** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **giant v waves** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **has-bled score** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **height of rales** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **improved exercise duration** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **improvement in exercise capacity** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **increased time to recover after exercise** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **jugular venous pulsations** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **liver edge moderate pulsatile enlargement** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **loss of mental acuity** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **mitral and tricuspid insufficiency murmurs** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **mobility requires assistance** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **overall blood pressure** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **palpable filling waves** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **palpable pulmonary artery pulsations** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **peripheral coolness** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **positive abdominojugular reflux** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **precordial thrill** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **presacral edema** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **pulmonary rales** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **purple-blue nail bed** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **right upper quadrant discomfort** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **signs of peripheral hypoperfusion** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **symptoms related to hypoxemia** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **systolic hypotension** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **terry nails** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **tissue wasting** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **tricuspid or mitral regurgitant murmur** (under http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 1: **Ablation therapy for atrial fibrillation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Adenosine A1 Receptor Antagonists** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Administer oxygen at high flow rate (10-15 L/min)** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Admission to intensive care unit** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Alcohol Abstinence** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Alcohol septal ablation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Aneurysmectomy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Anterior** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Antiplatelet therapy  EXCEPT Aspirin** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Artificial Ventricle** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Atrial Ablation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Atrial inversion operation using atrial wall** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Azathioprine** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Bile-acid Binding Resin [EPC]** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Biventricular Pacemakers** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Biventricular defibrillator** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Bypass Surgery** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Caloric supplementation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Cardiac Resynchronization Therapy Pacemaker (CRT-P) Systems** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Cardiac rehabilitation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Cardiopulmonary Bypass** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Care plan** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Catheters, Cardiac, Laser Percutaneous Myocardial Revascularization** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Cell Therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Cessation of smoking** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Chelation Therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Clenbuterol** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **CoQ10** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Controls alcohol intake** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Coreg** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Cyclosporine** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **DIRECT RENIN INHIBITOR** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Deferoxamine** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Demeclocycline** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Dexrazoxane** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Diabetic - good control** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Dietary Supplementation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Dietary sodium - average** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Directional atherectomy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Discharge Planning** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Disease Management** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Disease management program (regime/therapy)** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Diuresis** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Do-Not-Resuscitate Orders** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Dobutamine** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Dopamine** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Dor procedure** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Dual pressure spontaneous ventilation support** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Electrophysiology ablation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Erythropoietin** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Etomidate** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Exercise education** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Exercise, Aerobic** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Extracorporeal Membrane Oxygenation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Family counseling** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Family education** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Fibrates** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Fluid restriction** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Fontan Procedure** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Glucagon-Like Peptide 1** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Hawthorn preparation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Heart failure education** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Heart failure follow-up** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Home exercise program** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Hormone replacement therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Hospitalization** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Implantation of CRT-D** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Implantation of artificial heart** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Implantation of cardiac support device (CSD)** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Implantation of permanent intravenous cardiac pacemaker** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Implantation of rechargeable cardiac contractility modulation [CCM], total system** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Increased protein diet** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Influenza vaccination** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Inhaled bronchodilator therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Insertion of dual chamber pacemaker** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Intermittent pneumatic compression device** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Intra-Aortic Balloon Pumping** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Intra-aortic balloon pump device** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Intracoronary brachytherapy using fluoroscopic guidance** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Invasive mechanical ventilation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Iron sucrose** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Iron supplement therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Isotonic exercise** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Istaroxime** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Left ventricular aneurysm** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Left ventricular assist device** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Ligation of patent ductus arteriosus** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Limits sodium intake** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Lipid-lowering therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Lorazepam** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Low sodium diet** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Lytic** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Magnesium supplement** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Magnetic Resonance Angiography** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Maintaining Intravenous Access** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Maze procedure for atrial arrhythmia** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Mechanical ventilation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Midazolam** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Mustard procedure for transposition repair** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Natural immunosuppression** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Neuromuscular Electrical Stimulation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Nicotinic Acids** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Nitrates** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Nonrebreather oxygen mask** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **PACEMAKER DDD** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **PACEMAKER VVI PLACEMENT** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Patient Care Team** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Patient education (procedure)** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Pericardiectomy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Peripheral Stem Cell Transplantation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Placement of stent** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Pneumococcal vaccination** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Pneumococcal vaccine** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Positive inotropic drug** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Post-discharge follow-up** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Potassium supplement** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Private home-based care** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Prophylactic diuretic therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Prosthetic valve** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Provider orders for life-sustaining treatment** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Psychosocial assessment (procedure)** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Pulmonary Artery Catheterization** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Pulmonary artery pressure monitoring** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Referral to cardiac surgery service** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Relaxin** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Repair of tricuspid valve** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Reperfusion Therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Resistance Training** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Right ventricular assist device** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Ring annuloplasty (procedure)** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Rotational Atherectomy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Sheng-Mai San** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Sitting position** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Social support** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Somatotropin-Releasing Hormone** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Surgical reverse remodeling** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Surgical ventricular restoration procedure** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Tai Chi** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Taurine** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Telephone follow-up** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Testosterone** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Testosterone Transdermal Patch** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Testosterone patch** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Therapeutic immunosuppression** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Thoracentesis** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Thoracic impedance** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Transcatheter mitral valve repair** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Transvenous insertion of pacing electrode for left ventricular pacing** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **UCN2 protein, human** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **UCN3 protein, human** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Urinary Catheterization** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Vasopressin Antagonist** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Venous blood sampling** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Ventricular muscle ablation for arrhythmia** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Ventriculomyotomy for idiopathic hypertrophic subaortic stenosis** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Weight reduction regimen** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **Yoga** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **adaptive servo-ventilation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **aldosterone** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **aortic valve replacement transcatheter** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **aortic valve surgery** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **assisted ventilation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **atrial fibrillation surgery** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **avp antagonists** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **bridge to candidacy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **bridge to decision** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **bridge to recovery** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **bridge to transplantation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **bridge-to-recovery, btr** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **cardiac myosin activators** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **carvedilol-cr** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **catheterization with infusion of dobutamine** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **cd-np** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **chimeric natriuretic peptide** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **continuous inotropic infusions** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **continuous intravenous infusion of a positive inotropic agent** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **control hypertension** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **controlling the ventricular rate** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **coordination of care services** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **coronary revascularisation** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **creatine analogs** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **destination therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **dialysis** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **discharge education** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **disease-modifying neurohumoral antagonists** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **ferric carboxymaltose** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **follow-up** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **gene therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **ghrelin** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **growth hormone treatment** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **guideline-directed medical therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **holistic management** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **hydralazine-nitrate combination** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **implantable monitors** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **improved access to care** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **infusion of autologous bone marrow-derived cells (bmcs)** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **insulin** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **intracoronary autologous bone-marrow cell transfer** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **intravenous inotropic support** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **left atrial appendage closure** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **lixivaptan** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **lv reconstruction** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **maintenance of sinus rhythm** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **managed at tertiary heart failure centres** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **managed in an intensive or coronary care unit** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **modest exercise** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **multidisciplinary care conference** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **muscle transfer** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **mycophenolate mofetil** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **myomectomy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **myoplasty** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **neurohumoral antagonists** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **nurse-based case management** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **omecamtiv mecarbil** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **palliative care service** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **passive ventricular constraint** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **patient monitoring: daily weights** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **peep** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **percutaneous edge-to-edge repair** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **percutaneous partial pumps** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **progenitor cell-based myocardial repair** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **pulmonary arterial vasodilator therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **regular physical activity** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **remote telemonitoring programs** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **repair of heart valve** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **replacement; valve** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **right ventricular pacing** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **satavaptan** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **sequential nephron blockade** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **specialized hf clinics** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **structured telephone support** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **supplemental oxygen therapy** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **surgical ventricular reconstruction** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **telephonic case management** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **transitional care planning** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **valvuloplasty** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **vaptans** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **vasopressin v2 receptor antagonists** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **ventricular reconstruction** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **wearable defibrillator vest** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 1: **written discharge instructions** (under http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 2: **Atrial sound** (under Added heart sounds)
- depth 2: **Adrenergic beta-2 Receptor Agonists** (under Adrenergic beta-Agonists, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 2: **Anabolic steroids** (under Androgens, Steroids)
- depth 2: **Class I antiarrhythmic drug** (under Anti-Arrhythmia Agents)
- depth 2: **Class III antiarrhythmic drug** (under Anti-Arrhythmia Agents)
- depth 2: **Digitoxin** (under Anti-Arrhythmia Agents)
- depth 2: **Disopyramide** (under Anti-Arrhythmia Agents)
- depth 2: **Flecainide** (under Anti-Arrhythmia Agents)
- depth 2: **Phenytoin** (under Anti-Arrhythmia Agents)
- depth 2: **dofetilide** (under Anti-Arrhythmia Agents)
- depth 2: **ivabradine** (under Anti-Arrhythmia Agents)
- depth 2: **apixaban** (under Anticoagulants)
- depth 2: **dabigatran** (under Anticoagulants)
- depth 2: **rivaroxaban** (under Anticoagulants)
- depth 2: **fondaparinux** (under Anticoagulants, Selective factor Xa inhibitor)
- depth 2: **aldosterone receptor blockers** (under Antihypertensive Agents)
- depth 2: **Cyclophosphamide** (under Antineoplastic Agents)
- depth 2: **Cytotoxic agent** (under Antineoplastic Agents)
- depth 2: **Fluorouracil** (under Antineoplastic Agents)
- depth 2: **Interferons** (under Antineoplastic Agents)
- depth 2: **Mitomycin** (under Antineoplastic Agents)
- depth 2: **Mitoxantrone** (under Antineoplastic Agents)
- depth 2: **imatinib** (under Antineoplastic Agents)
- depth 2: **Open right ventricular biopsy** (under Biopsy of heart)
- depth 2: **Hematocrit procedure** (under Blood Tests)
- depth 2: **Radioallergosorbent Test** (under Blood Tests)
- depth 2: **lipid profile test** (under Blood Tests)
- depth 2: **Catheterization of left heart** (under Cardiac Catheterization Procedures)
- depth 2: **Catheterization of right heart** (under Cardiac Catheterization Procedures)
- depth 2: **Swan-Ganz Catheterization** (under Cardiac Catheterization Procedures)
- depth 2: **Intraventricular pacing** (under Cardiac Catheterization Procedures, Cardiac pacing)
- depth 2: **Artificial cardiac pacemaker** (under Cardiac implant device)
- depth 2: **Left ventriculogram** (under Cardiac ventriculography)
- depth 2: **Tetralogy of Fallot** (under Congenital heart disease, Ventricular Septal Defects)
- depth 2: **Systemic Scleroderma** (under Connective tissue disease)
- depth 2: **Hyperglycemia** (under Diabetes Mellitus, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 2: **Calcification of pericardium** (under Disorder of pericardium)
- depth 2: **1,3-dipropyl-8-(3-noradamantyl)xanthine** (under Diuretics)
- depth 2: **Ularitide** (under Diuretics)
- depth 2: **Dyspnea on exertion** (under Dyspnea)
- depth 2: **Labored breathing** (under Dyspnea)
- depth 2: **Orthopnea** (under Dyspnea)
- depth 2: **Respiratory distress** (under Dyspnea)
- depth 2: **2D Echocardiography** (under Echocardiography)
- depth 2: **Doppler color flow velocity mapping** (under Echocardiography)
- depth 2: **Echocardiography, Transesophageal,** (under Echocardiography)
- depth 2: **Phonocardiography** (under Echocardiography)
- depth 2: **Transthoracic echocardiography** (under Echocardiography)
- depth 2: **Echocardiography, Three-Dimensional,** (under Echocardiography, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 2: **12 lead ECG** (under Electrocardiography)
- depth 2: **Signal-averaged electrocardiography** (under Electrocardiography)
- depth 2: **Hyperkalemia** (under Electrolytes abnormal, http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 2: **Increased central venous pressure** (under Elevated blood pressure, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 2: **Bacterial Endocarditis** (under Endocarditis, Heart valve disease)
- depth 2: **Body fluid retention** (under Fluid overload)
- depth 2: **Aortic Regurgitation** (under Heart valve disease)
- depth 2: **Rupture of papillary muscle** (under Heart valve disease)
- depth 2: **Tricuspid Regurgitation** (under Heart valve disease)
- depth 2: **primary valvular heart disease** (under Heart valve disease)
- depth 2: **Aortic Valve Stenosis** (under Heart valve disease, Heart valve stenosis)
- depth 2: **Magnetic Resonance Imaging, Cine** (under Magnetic Resonance Imaging)
- depth 2: **Glycogen Storage Disease** (under Neuromuscular Diseases, Storage disease)
- depth 2: **Stenting** (under Operative Surgical Procedures)
- depth 2: **Musculoskeletal Pain** (under Pain)
- depth 2: **arm pain** (under Pain)
- depth 2: **jaw pain** (under Pain)
- depth 2: **vesnarinone** (under Phosphodiesterase Inhibitors)
- depth 2: **Renal arteriovenous malformation** (under Renal vascular disorder)
- depth 2: **Sleeplessness** (under Sleep disturbances)
- depth 2: **Ventricular Remodeling** (under Ventricular Function, http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 2: **Tomography, Emission-Computed, Single-Photon** (under X-Ray Computed Tomography)
- depth 2: **Diastolic hypertension** (under hypertension)
- depth 2: **Hypertension, Renovascular** (under hypertension)
- depth 2: **Malignant Hypertension** (under hypertension)
- depth 2: **Systolic hypertension** (under hypertension)
- depth 2: **Respiratory rate** (under vital signs)
- depth 3: **Kidney Failure, Acute** (under Abnormal renal function, Kidney Failure)
- depth 3: **acute renal insufficiency** (under Abnormal renal function, Kidney Failure, Renal Insufficiency)
- depth 3: **Glucocorticoids** (under Adrenal Cortex Hormones, Anti-Inflammatory Agents)
- depth 3: **Atenolol** (under Adrenergic beta-Antagonists, Anti-Arrhythmia Agents, Antihypertensive Agents)
- depth 3: **Carvedilol** (under Adrenergic beta-Antagonists, Antihypertensive Agents, Vasodilator Agents)
- depth 3: **nebivolol** (under Adrenergic beta-Antagonists, Antihypertensive Agents, Vasodilator Agents)
- depth 3: **bucindolol** (under Adrenergic beta-Antagonists, Vasodilator Agents)
- depth 3: **esmolol** (under Adrenergic beta-Antagonists, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 3: **Alcoholic Intoxication, Chronic** (under Alcohol abuse, Substance Abuse)
- depth 3: **Hemodialysis-associated amyloidosis** (under Amyloidosis)
- depth 3: **Primary amyloidosis** (under Amyloidosis, Connective tissue disease)
- depth 3: **Losartan** (under Angiotensin II receptor antagonist, Angiotensin Receptor Antagonists, Anti-Arrhythmia Agents, Antihypertensive Agents)
- depth 3: **candesartan** (under Angiotensin II receptor antagonist, Antihypertensive Agents)
- depth 3: **irbesartan** (under Angiotensin II receptor antagonist, Antihypertensive Agents)
- depth 3: **valsartan** (under Angiotensin II receptor antagonist, Antihypertensive Agents)
- depth 3: **Enalapril** (under Angiotensin-Converting Enzyme Inhibitors, Antihypertensive Agents)
- depth 3: **Fosinopril** (under Angiotensin-Converting Enzyme Inhibitors, Antihypertensive Agents)
- depth 3: **Lisinopril** (under Angiotensin-Converting Enzyme Inhibitors, Antihypertensive Agents)
- depth 3: **Perindopril** (under Angiotensin-Converting Enzyme Inhibitors, Antihypertensive Agents)
- depth 3: **Ramipril** (under Angiotensin-Converting Enzyme Inhibitors, Antihypertensive Agents)
- depth 3: **omapatrilat** (under Angiotensin-Converting Enzyme Inhibitors, Antihypertensive Agents)
- depth 3: **quinapril** (under Angiotensin-Converting Enzyme Inhibitors, Antihypertensive Agents)
- depth 3: **trandolapril** (under Angiotensin-Converting Enzyme Inhibitors, Antihypertensive Agents)
- depth 3: **Captopril** (under Angiotensin-Converting Enzyme Inhibitors, Antihypertensive Agents, Arginine)
- depth 3: **infliximab** (under Anti-Inflammatory Agents, Anti-tumor necrosis factor alpha drug, Monoclonal Antibodies, Tumor Necrosis Factor (TNF) Inhibitors)
- depth 3: **Warfarin** (under Anticoagulants, Anticoagulants, Oral)
- depth 3: **torsemide** (under Antihypertensive Agents, Diuretics, Loop Diuretics)
- depth 3: **Bendroflumethiazide** (under Antihypertensive Agents, Diuretics, Thiazide Diuretics)
- depth 3: **Metolazone** (under Antihypertensive Agents, Diuretics, Thiazide Diuretics)
- depth 3: **chlorthalidone** (under Antihypertensive Agents, Diuretics, Thiazide Diuretics)
- depth 3: **indapamide** (under Antihypertensive Agents, Diuretics, Thiazide Diuretics)
- depth 3: **aliskiren** (under Antihypertensive Agents, Renin inhibitor)
- depth 3: **Epoprostenol** (under Antihypertensive Agents, Vasodilator Agents)
- depth 3: **Prazosin** (under Antihypertensive Agents, Vasodilator Agents)
- depth 3: **Endomyocardial biopsy (procedure)** (under Biopsy of heart, Cardiac Catheterization Procedures, Myocardial biopsy)
- depth 3: **Acetazolamide** (under Carbonic Anhydrase Inhibitors, Diuretics)
- depth 3: **Catheter Ablation, Electric** (under Cardiac ablation, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 3: **heart rate** (under Cardiac rhythm type, Pulse Rate, vital signs)
- depth 3: **Magnetic resonance imaging of cardiac ventricles (procedure)** (under Cardiac ventriculography, Magnetic Resonance Imaging (MRI) of Heart)
- depth 3: **Chronic Chagas' disease** (under Chagas Disease, http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 3: **chest pressure** (under Chest Pain)
- depth 3: **Mixed Connective Tissue Disease** (under Collagen Diseases, Connective tissue disease)
- depth 3: **Dermatomyositis** (under Collagen Diseases, Connective tissue disease, collagen vascular disease)
- depth 3: **Rheumatoid Arthritis** (under Collagen Diseases, collagen vascular disease, rheumatism)
- depth 3: **idarubicin** (under Daunorubicin, http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 3: **Hemopericardium** (under Disorder of pericardium, Pericardial effusion)
- depth 3: **Bumetanide** (under Diuretics, Loop Diuretics)
- depth 3: **Ethacrynic Acid** (under Diuretics, Loop Diuretics)
- depth 3: **Furosemide** (under Diuretics, Loop Diuretics)
- depth 3: **Amiloride** (under Diuretics, Potassium Sparing Diuretics)
- depth 3: **triamterene** (under Diuretics, Potassium Sparing Diuretics)
- depth 3: **Paroxysmal nocturnal dyspnea** (under Dyspnea, Dyspnea, Paroxysmal, Nocturnal dyspnea)
- depth 3: **Cardiac asthma** (under Dyspnea, Paroxysmal, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 3: **Elephantiasis Nostras Verrucosa** (under Edema)
- depth 3: **Edema of scrotum** (under Edema, Swelling)
- depth 3: **Mitral Valve Stenosis** (under Heart valve disease, mitral valvular disease)
- depth 3: **Hereditary hemochromatosis** (under Hemochromatosis, Iron Overload)
- depth 3: **rosuvastatin** (under Hydroxymethylglutaryl-CoA Reductase Inhibitors, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 3: **Pre-Eclampsia** (under Hypertension induced by pregnancy, hypertension)
- depth 3: **Hypertensive heart failure** (under Hypertensive cardiovascular disease, http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 3: **Hypotension, Orthostatic** (under Hypotension, http://bmi.utah.edu/ontologies/hfontology/Signs_symptoms)
- depth 3: **Enoximone** (under Inotropic agent, Phosphodiesterase Inhibitors, Vasodilator Agents)
- depth 3: **Levosimendan** (under Inotropic agent, Vasodilator Agents)
- depth 3: **Azotemia** (under Kidney Failure, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 3: **Magnetic resonance imaging of heart for assessment of myocardial viability** (under Magnetic Resonance Imaging (MRI) of Heart, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 3: **Coronary Artery Bypass Surgery** (under Myocardial Revascularization, Revascularization - action, http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 3: **Transmyocardial revascularization by laser technique** (under Myocardial Revascularization, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 3: **Nesiritide** (under Natriuretic Peptides, Vasodilator Agents)
- depth 3: **Myasthenia Gravis** (under Neuromuscular Diseases, myopathy)
- depth 3: **Eicosapentaenoic Acid** (under Omega-3 Fatty Acids, http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results)
- depth 3: **sildenafil** (under Phosphodiesterase 5 inhibitor, Phosphodiesterase Inhibitors, Vasodilator Agents)
- depth 3: **Milrinone** (under Phosphodiesterase Inhibitors, Vasodilator Agents)
- depth 3: **Pulmonary congestion** (under Pulmonary Edema)
- depth 3: **Pulmonary arterial hypertension** (under Pulmonary Hypertension, http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 3: **Bilateral renal artery stenosis** (under Renal Artery Stenosis, http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 3: **Cheyne-Stokes Respiration** (under Respiration intermittent, http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors)
- depth 3: **Influenza** (under Respiratory Infections, Viral infection)
- depth 3: **hypothyroidism** (under Thyroid Diseases, Thyroid dysfunction)
- depth 3: **Intra-arterial vasodilator** (under Vasodilator Agents)
- depth 3: **Intravenous vasodilator** (under Vasodilator Agents)
- depth 3: **cinaciguat** (under Vasodilator Agents)
- depth 3: **ranolazine** (under Vasodilator Agents)
- depth 3: **tezosentan** (under Vasodilator Agents)
- depth 3: **Trimetazidine** (under Vasodilator Agents, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 3: **pulmonary vasodilators** (under Vasodilator Agents, http://bmi.utah.edu/ontologies/hfontology/Treatment)
- depth 3: **Congenital muscular dystrophy (disorder)** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, myopathy)
- depth 3: **Lobar Pneumonia** (under http://bmi.utah.edu/ontologies/hfontology/Causes_risk_factors, pneumonia)
- depth 3: **Argipressin** (under http://bmi.utah.edu/ontologies/hfontology/Diagnostic_test_results, http://bmi.utah.edu/ontologies/hfontology/Treatment, vasopressor)
- depth 3: **Phenylephrine** (under http://bmi.utah.edu/ontologies/hfontology/Treatment, vasopressor)

## Labels

- Missing labels: 4; duplicate labels: 4
- Casing: {'Title Case': 288, 'Sentence case': 868, 'mixed': 13}
- double space: 1 (e.g. Antiplatelet therapy  EXCEPT Aspirin)
- Duplicate examples: [['Repair of heart valve', 'repair of heart valve'], ['Ventricular filling pressure increased', 'Ventricular filling pressure increased'], ['Proximal Left Anterior Descending Coronary Artery Stenosis', 'proximal left anterior descending coronary artery stenosis'], ['ventricular systolic and diastolic function', 'ventricular systolic and diastolic function']]

## Annotations

Not assessed: the input format (KGX) does not carry definitions or synonyms reliably. Run on the OWL file.

## Coverage: sepsis3_definition

Candidate coverage 23/55 (41.8%) before manual adjudication. Tiers: {'exact': 16, 'core': 6, 'fuzzy': 1, 'related': 0, 'none': 32}.
Of the covered concepts, 16 map to leaf classes and 0 take part in a class relation; 1 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 9 | 10 | 90.0% |
| coagulation | 1 | 1 | 100.0% |
| condition | 0 | 2 | 0.0% |
| infection | 0 | 3 | 0.0% |
| liver | 1 | 1 | 100.0% |
| metabolic | 1 | 3 | 33.3% |
| neurological | 0 | 3 | 0.0% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 4 | 6 | 66.7% |
| respiratory | 5 | 11 | 45.5% |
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
| Arterial partial pressure of oxygen | none |  |  |
| Fraction of inspired oxygen | none |  |  |
| SpO2/FiO2 ratio | none |  |  |
| Peripheral oxygen saturation | exact | Peripheral oxygen saturation | yes |
| Advanced respiratory support | none |  |  |
| Mechanical ventilation | exact | Mechanical ventilation | yes |
| Non-invasive ventilation | exact | Non-Invasive Ventilation | no |
| Continuous positive airway pressure | exact | Continuous Positive Airway Pressure | yes |
| High-flow nasal cannula | none |  |  |
| Extracorporeal membrane oxygenation | exact | Extracorporeal Membrane Oxygenation | yes |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | exact | Mean Arterial Pressure | yes |
| Norepinephrine | exact | Norepinephrine | yes |
| Epinephrine | exact | Epinephrine | no |
| Dopamine | exact | Dopamine | yes |
| Vasopressor | exact | vasopressor | no |
| Inotrope | exact | Inotropic agent | no |
| Mechanical circulatory support | none |  |  |
| Intra-aortic balloon pump | fuzzy | Intra-Aortic Balloon Pumping | yes |
| Left ventricular assist device | exact | Left ventricular assist device | yes |
| Liver SOFA subscore | none |  |  |
| Total bilirubin | core | Bilirubin Measurement | no |
| Kidney SOFA subscore | none |  |  |
| Serum creatinine | core | Creatinine measurement, serum (procedure) | yes |
| Urine output | exact | Diuresis | yes |
| Oliguria | none |  |  |
| Anuria | none |  |  |
| Renal replacement therapy | exact | Renal Replacement Therapy | no |
| Serum potassium | core | Serum potassium measurement | yes |
| Arterial pH | none |  |  |
| Serum bicarbonate | core | Bicarbonate measurement | yes |
| Hemostasis SOFA subscore | none |  |  |
| Platelet count | core | Platelet Count measurement | yes |
| qSOFA score | none |  |  |
| Respiratory rate | exact | Respiratory rate | yes |
| Altered mentation | none |  |  |
| Systolic blood pressure | core | Systolic Pressure | yes |
| Serum lactate | none |  |  |
| Hypotension | exact | Hypotension | no |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: mimic_sepsis_variables

Candidate coverage 34/78 (43.6%) before manual adjudication. Tiers: {'exact': 12, 'core': 19, 'fuzzy': 3, 'related': 7, 'none': 37}.
Of the covered concepts, 28 map to leaf classes and 0 take part in a class relation; 3 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| blood_gas | 1 | 8 | 12.5% |
| demographic | 0 | 5 | 0.0% |
| hemodynamic | 4 | 5 | 80.0% |
| laboratory | 19 | 29 | 65.5% |
| microbiology | 0 | 2 | 0.0% |
| neurological | 0 | 2 | 0.0% |
| outcome | 0 | 3 | 0.0% |
| renal | 1 | 1 | 100.0% |
| respiratory | 1 | 11 | 9.1% |
| score | 0 | 1 | 0.0% |
| treatment | 2 | 4 | 50.0% |
| vital | 6 | 7 | 85.7% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Oxygen Flow Device | none |  |  |
| Oxygen Flow | related | Administer oxygen at high flow rate (10-15 L/min) | yes |
| Oxygen Flow Rate (Additional Cannula) | none |  |  |
| Oxygen Flow Rate | related | Administer oxygen at high flow rate (10-15 L/min) | yes |
| Height | related | Body Height | yes |
| Weight | related | Body Weight | no |
| Richmond-RAS Scale | none |  |  |
| Heart Rate | exact | heart rate | yes |
| Systolic Blood Pressure | core | Systolic Pressure | yes |
| Diastolic Blood Pressure | exact | Diastolic blood pressure | yes |
| Mean Arterial Pressure | exact | Mean Arterial Pressure | yes |
| Respiratory Rate | exact | Respiratory rate | yes |
| SpO2 | core | Oxygen saturation measurement | no |
| Body Temperature | related | Extremity skin temperature | yes |
| Central Venous Pressure | core | Measurement of central venous pressure | yes |
| Pulmonary artery systolic pressure | exact | Pulmonary artery systolic pressure | yes |
| Pulmonary artery diastolic pressure | exact | Pulmonary artery diastolic pressure | yes |
| Mean pulmonary artery pressure | none |  |  |
| Cardiac Index | exact | Cardiac index | yes |
| FiO2 | none |  |  |
| PEEP | exact | peep | yes |
| Tidal Volume | none |  |  |
| Minute Volume | none |  |  |
| Mean Airway Pressure | none |  |  |
| Peak Inspiratory Pressure | none |  |  |
| Plateau Pressure | none |  |  |
| Potassium | core | Serum potassium measurement | yes |
| Sodium | core | Serum sodium measurement | yes |
| Chloride | fuzzy | Chlorides | yes |
| Glucose | core | Blood glucose measurement | no |
| Creatinine | core | Creatinine measurement, serum (procedure) | yes |
| Magnesium | core | Serum magnesium measurement | yes |
| Calcium Non-Ionized | none |  |  |
| Calcium Ionized | none |  |  |
| Calcium Total | core | serum Calcium measurement | yes |
| Total CO2 | none |  |  |
| AST | none |  |  |
| ALT | core | Alanine aminotransferase measurement | yes |
| Total Bilirubin | core | Bilirubin Measurement | no |
| Direct Bilirubin | fuzzy | Bilirubin, direct measurement | yes |
| Total Protein | related | C-reactive protein | yes |
| Albumin | core | Serum albumin measurement | yes |
| Troponin | core | Troponin measurement | no |
| C-Reactive Protein | exact | C-reactive protein | yes |
| Hemoglobin | core | Hemoglobin measurement | no |
| Hematocrit | core | Hematocrit procedure | yes |
| White Blood Cells | fuzzy | Leukocytes | yes |
| Red Blood Cells | none |  |  |
| Platelet Count | core | Platelet Count measurement | yes |
| Prothrombin Time | related | Prothrombin time increased | yes |
| Partial Thromboplastin Time | none |  |  |
| Activated Clotting Time | none |  |  |
| International Normalized Ratio | exact | International Normalized Ratio | yes |
| Arterial O2 Pressure | none |  |  |
| Arterial CO2 Pressure | none |  |  |
| Arterial Base Excess | none |  |  |
| Lactic Acid | none |  |  |
| HCO3 | core | Bicarbonate measurement | yes |
| ETCO2 | none |  |  |
| Central Venous O2 Saturation | none |  |  |
| Arterial pH | none |  |  |
| Lactate | none |  |  |
| Urea Nitrogen | core | Blood urea nitrogen measurement | yes |
| Glasgow Coma Score | none |  |  |
| Age | none |  |  |
| Sex | none |  |  |
| Charlson Comorbidity Index | none |  |  |
| Mechanical ventilation | exact | Mechanical ventilation | yes |
| Antibiotic | none |  |  |
| Intravenous fluid | none |  |  |
| Vasopressor | exact | vasopressor | no |
| Urine output | core | Measurement of urine output | yes |
| Blood culture | none |  |  |
| Microbiology test | none |  |  |
| In-hospital mortality | none |  |  |
| Length of stay | none |  |  |
| Septic shock | none |  |  |
| SOFA score | none |  |  |

## Coverage: ssc2026_concepts

Candidate coverage 24/112 (21.4%) before manual adjudication. Tiers: {'exact': 19, 'core': 3, 'fuzzy': 2, 'related': 7, 'none': 81}.
Of the covered concepts, 19 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| VTE prophylaxis | 1 | 4 | 25.0% |
| adjunctive therapies | 5 | 20 | 25.0% |
| antimicrobials | 0 | 16 | 0.0% |
| diagnostics | 0 | 7 | 0.0% |
| fluids | 1 | 7 | 14.3% |
| goals of care | 1 | 4 | 25.0% |
| hemodynamic management | 3 | 3 | 100.0% |
| initial resuscitation | 1 | 4 | 25.0% |
| inotropes | 2 | 2 | 100.0% |
| recovery | 1 | 10 | 10.0% |
| screening | 0 | 8 | 0.0% |
| site of care | 0 | 1 | 0.0% |
| source control | 0 | 1 | 0.0% |
| vasopressors | 4 | 10 | 40.0% |
| ventilation | 5 | 15 | 33.3% |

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
| Capillary refill time | related | Implantation of CRT-D | yes |
| Crystalloid | none |  |  |
| Mean arterial pressure | exact | Mean Arterial Pressure | yes |
| Intensive care unit admission | related | Admission to intensive care unit | yes |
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
| Albumin | core | Serum albumin measurement | yes |
| Hydroxyethyl starch | none |  |  |
| Gelatin | none |  |  |
| Fluid responsiveness | none |  |  |
| Fluid resuscitation | none |  |  |
| Cardiac output monitoring | core | Measurement of cardiac output | yes |
| Invasive blood pressure monitoring | fuzzy | Arterial Lines | yes |
| Norepinephrine | exact | Norepinephrine | yes |
| Dopamine | exact | Dopamine | yes |
| Vasopressin | related | Arginine vasopressin antagonist | no |
| Selepressin | none |  |  |
| Angiotensin II | exact | Angiotensin II | yes |
| Epinephrine | exact | Epinephrine | no |
| Terlipressin | none |  |  |
| Methylene blue | none |  |  |
| Peripheral vasopressor administration | none |  |  |
| Dobutamine | exact | Dobutamine | yes |
| Levosimendan | exact | Levosimendan | yes |
| Midodrine | none |  |  |
| Beta-blocker | exact | esmolol | yes |
| Oxygen saturation | core | Oxygen saturation measurement | no |
| Arterial blood gas | exact | arterial blood gas | yes |
| Fraction of inspired oxygen | none |  |  |
| High-flow nasal cannula | none |  |  |
| Noninvasive ventilation | related | Noninvasive positive pressure ventilation | yes |
| Awake prone positioning | none |  |  |
| Acute respiratory distress syndrome | none |  |  |
| Low tidal volume ventilation | none |  |  |
| Plateau pressure | none |  |  |
| Positive end-expiratory pressure | exact | Positive End-Expiratory Pressure | no |
| Recruitment manoeuvre | none |  |  |
| Prone ventilation | none |  |  |
| Neuromuscular blocking agent | none |  |  |
| Venovenous ECMO | exact | Extracorporeal Membrane Oxygenation | yes |
| Mechanical ventilation | exact | Mechanical ventilation | yes |
| Corticosteroid | none |  |  |
| Antipyretic therapy | none |  |  |
| Surface cooling | none |  |  |
| Vitamin C | none |  |  |
| Vitamin D | none |  |  |
| Thiamine | exact | Thiamine | yes |
| Intravenous immunoglobulin | none |  |  |
| Blood purification | none |  |  |
| Polymyxin B hemoperfusion | none |  |  |
| XueBiJing | none |  |  |
| Stress ulcer prophylaxis | none |  |  |
| Probiotics | none |  |  |
| Red blood cell transfusion | exact | Blood Transfusion | yes |
| Erythropoietin | exact | Erythropoietin | yes |
| Enteral nutrition | none |  |  |
| Insulin therapy | exact | insulin | yes |
| Sodium bicarbonate | none |  |  |
| Acute kidney injury | none |  |  |
| Renal replacement therapy | exact | Renal Replacement Therapy | no |
| Active fluid removal | related | Prophylactic diuretic therapy | yes |
| Venous thromboembolism prophylaxis | none |  |  |
| Low molecular weight heparin | fuzzy | Heparin, Low-Molecular-Weight | yes |
| Unfractionated heparin | none |  |  |
| Mechanical thromboprophylaxis | related | Intermittent pneumatic compression device | yes |
| Goals of care discussion | none |  |  |
| Advance directive | none |  |  |
| Time-limited trial | none |  |  |
| Palliative care | exact | Palliative Care | no |
| ICU transition program | none |  |  |
| Structured handoff | none |  |  |
| Medication reconciliation | none |  |  |
| Social needs screening | none |  |  |
| Sepsis education | none |  |  |
| Post-sepsis follow-up | exact | Post-discharge follow-up | yes |
| Post-intensive care syndrome | none |  |  |
| Rehabilitation | related | Cardiac rehabilitation | yes |
| Mental health support | none |  |  |
| Cognitive therapy | none |  |  |

## Coverage: sepsis3_definition_sofa1996

Candidate coverage 14/38 (36.8%) before manual adjudication. Tiers: {'exact': 10, 'core': 4, 'fuzzy': 0, 'related': 0, 'none': 24}.
Of the covered concepts, 10 map to leaf classes and 0 take part in a class relation; 1 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 7 | 7 | 100.0% |
| coagulation | 1 | 1 | 100.0% |
| condition | 0 | 2 | 0.0% |
| infection | 0 | 3 | 0.0% |
| liver | 1 | 1 | 100.0% |
| metabolic | 0 | 1 | 0.0% |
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
| Arterial partial pressure of oxygen | none |  |  |
| Fraction of inspired oxygen | none |  |  |
| PaO2/FiO2 ratio | none |  |  |
| Mechanical ventilation | exact | Mechanical ventilation | yes |
| Coagulation SOFA subscore | none |  |  |
| Platelet count | core | Platelet Count measurement | yes |
| Liver SOFA subscore | none |  |  |
| Total bilirubin | core | Bilirubin Measurement | no |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | exact | Mean Arterial Pressure | yes |
| Dopamine | exact | Dopamine | yes |
| Dobutamine | exact | Dobutamine | yes |
| Epinephrine | exact | Epinephrine | no |
| Norepinephrine | exact | Norepinephrine | yes |
| Vasopressor | exact | vasopressor | no |
| Central nervous system SOFA subscore | none |  |  |
| Glasgow Coma Scale | none |  |  |
| Renal SOFA subscore | none |  |  |
| Serum creatinine | core | Creatinine measurement, serum (procedure) | yes |
| Urine output | exact | Diuresis | yes |
| qSOFA score | none |  |  |
| Respiratory rate | exact | Respiratory rate | yes |
| Altered mentation | none |  |  |
| Systolic blood pressure | core | Systolic Pressure | yes |
| Serum lactate | none |  |  |
| Hypotension | exact | Hypotension | no |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: ssc2021_concepts

Candidate coverage 19/68 (27.9%) before manual adjudication. Tiers: {'exact': 16, 'core': 1, 'fuzzy': 2, 'related': 3, 'none': 46}.
Of the covered concepts, 12 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| additional therapies | 5 | 15 | 33.3% |
| hemodynamic management | 6 | 13 | 46.2% |
| infection | 0 | 13 | 0.0% |
| initial resuscitation | 4 | 9 | 44.4% |
| long-term outcomes | 1 | 3 | 33.3% |
| screening | 0 | 5 | 0.0% |
| ventilation | 3 | 10 | 30.0% |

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
| Stroke volume variation | exact | Stroke Volume | no |
| Pulse pressure variation | none |  |  |
| Echocardiography | exact | Echocardiography | no |
| Capillary refill time | none |  |  |
| Mean arterial pressure | exact | Mean Arterial Pressure | yes |
| ICU admission | exact | Admission to intensive care unit | yes |
| Antimicrobial therapy | none |  |  |
| Procalcitonin | none |  |  |
| Methicillin-resistant Staphylococcus aureus | none |  |  |
| Multidrug resistance | none |  |  |
| Antifungal agent | none |  |  |
| Antiviral agent | none |  |  |
| Beta-lactam antibiotic | none |  |  |
| Prolonged infusion | related | continuous intravenous infusion of a positive inotropic agent | yes |
| Pharmacokinetics | none |  |  |
| Source control | none |  |  |
| Intravascular device removal | none |  |  |
| Antimicrobial de-escalation | none |  |  |
| Antimicrobial duration | none |  |  |
| Balanced crystalloid | none |  |  |
| Normal saline | none |  |  |
| Albumin | core | Serum albumin measurement | yes |
| Hydroxyethyl starch | none |  |  |
| Gelatin | none |  |  |
| Norepinephrine | exact | Norepinephrine | yes |
| Vasopressin | related | Arginine vasopressin antagonist | no |
| Epinephrine | exact | Epinephrine | no |
| Terlipressin | none |  |  |
| Dobutamine | exact | Dobutamine | yes |
| Levosimendan | exact | Levosimendan | yes |
| Invasive arterial blood pressure monitoring | fuzzy | Arterial Lines | yes |
| Peripheral vasopressor administration | none |  |  |
| Oxygen therapy | related | supplemental oxygen therapy | yes |
| High-flow nasal oxygen | none |  |  |
| Non-invasive ventilation | exact | Non-Invasive Ventilation | no |
| Acute respiratory distress syndrome | none |  |  |
| Low tidal volume ventilation | none |  |  |
| Plateau pressure | none |  |  |
| Positive end-expiratory pressure | exact | Positive End-Expiratory Pressure | no |
| Prone positioning | none |  |  |
| Neuromuscular blocking agent | none |  |  |
| Extracorporeal membrane oxygenation | exact | Extracorporeal Membrane Oxygenation | yes |
| Corticosteroid | none |  |  |
| Blood purification | none |  |  |
| Red blood cell transfusion | exact | Blood Transfusion | yes |
| Intravenous immunoglobulin | none |  |  |
| Stress ulcer prophylaxis | none |  |  |
| Venous thromboembolism prophylaxis | none |  |  |
| Low molecular weight heparin | fuzzy | Heparin, Low-Molecular-Weight | yes |
| Unfractionated heparin | none |  |  |
| Renal replacement therapy | exact | Renal Replacement Therapy | no |
| Acute kidney injury | none |  |  |
| Insulin therapy | exact | insulin | yes |
| Vitamin C | none |  |  |
| Sodium bicarbonate | none |  |  |
| Metabolic acidosis | exact | Metabolic acidosis | yes |
| Enteral nutrition | none |  |  |
| Goals of care | none |  |  |
| Palliative care | exact | Palliative Care | no |
| Post-sepsis follow-up | none |  |  |

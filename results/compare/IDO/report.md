# Fitness-for-use audit: IDO

## Metadata (FAIR- and OBO Foundry-oriented)

| Check | FAIR | OBO Foundry | Result | Value | Source |
|---|---|---|---|---|---|
| Is a usage license declared? | R1.1 | FP 001 Open | fail |  | KG-BioPortal onto_stats.yaml |
| Is a version declared? | F2/R1 | FP 004 Versioning | pass | 8-3-20 | KG-BioPortal onto_stats.yaml |
| Is the release status production rather than alpha/beta? | R1 |  | unknown |  |  |
| Is there a publication describing the ontology? | R1.2 | FP 008 Documentation | unknown |  |  |
| Is there a homepage or repository? | F2 | FP 008 Documentation | unknown |  |  |
| Is a contact listed? | R1 | FP 011 Locus of authority | unknown |  |  |
| Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)? | F1 | FP 003 URI/Identifier space | fail | IDO: | computed |
| Has it been updated in the last 24 months? |  | FP 016 Maintenance | unknown |  | computed |

Passed 1 of 8 checks (5 could not be assessed from the input).

## Logical consistency (told-axiom check)

Not decided: KGX input does not carry the logical axioms. Use a DL reasoner (HermiT, ELK).

## Structure

- Classes: 412 (0 deprecated); subclass links: 326
- Roots: entity (2 children); has part (1 children); symbiont host role (3 children); toxin disposition (4 children); protective resistance (2 children); collective disposition (2 children); results in (1 children); infectious disease control strategy (5 children)
- Orphan classes (no parent, no child): 78
- Depth: max 8, mean 4.54, median 5.0
- Leaves: 226 (67.7%); mean children of non-leaf classes: 3.02
- Single-child classes: 34; classes with >25 children: 0
- Multi-parent classes: 0; cycles: 0
- Properties: 32; class-to-class relations beyond subclass: 334 (classes involved: 278)

Namespaces of classes:

- `IDO:`: 240
- `OBO:`: 47
- `BFO:`: 33
- `GO:`: 21
- `RO:`: 10
- `http://www.ontologyrepository.com/CommonCoreOntologies/`: 8
- `CHEBI:`: 7
- `OBI:`: 7
- `OGMS:`: 5
- `NCBITaxon:`: 3
- `UBERON:`: 2
- `CL:`: 1
- `N0d757154bea74736bd54137285c0cde0:`: 1
- `N0f1cd11f761641e4ab68b002ec920b1c:`: 1
- `N167b9f4659d842b7b607f23bb7ac4cb9:`: 1
- `N1c77ed7ad7ce40d08b95fe2c155648f8:`: 1
- `N21d97f0b062d4a45a7657e56f5335b4d:`: 1
- `N2f8f9a6a01974ae08f0f38a2b1aa3e60:`: 1
- `N341a52d218e74e83bbdd5eb4c4e2d9c5:`: 1
- `N4624369e06de44fb945ad66ae98d3876:`: 1
- `N527d1ff473e548b6bdda60731fb7e190:`: 1
- `N52b7807b42cd492992b7493bf617311e:`: 1
- `N59044b1cbd304d58af873ec56996bd14:`: 1
- `N59264b8a108c4d009cc123096e8206e9:`: 1
- `N5f7a4051398d4c18abb2e6a297a199bb:`: 1
- `N79276f888042481ebe275279bf265833:`: 1
- `N7b4680e730b6488cbbe62db2b2660c81:`: 1
- `N938817940238483facd47dfe85764606:`: 1
- `N978405621fbb456eab60880677cb3801:`: 1
- `N98a46c3cc1e04d17b74c0c18f84953f9:`: 1
- `Na6b2047f93354bb89801ed817cbd4c69:`: 1
- `Naac78cfc472f441a86b7a0dfd1298ab4:`: 1
- `Nadaff704eaee45c6a7d83aa487b853dd:`: 1
- `Nba0044e69bb74e7484dffd3f64e06799:`: 1
- `Nd4f94e85ef004aacb736f0f8cfac8942:`: 1
- `Ne3e1a5c08c0a4eb19a6ee7f3bf4b417d:`: 1
- `Ne74dbfd292e14c7e94ea63db4541834b:`: 1
- `Ne96e14f237324449a54b75a0c3e4dbf4:`: 1
- `Nffa82746bf5247818b7275343aa50228:`: 1
- `http://www.informatics.jax.org/vocab/gene_ontology/`: 1

### Top-level branches

| Branch | Under | Descendants | Leaf share | Max depth |
|---|---|---|---|---|
| continuant | entity | 210 | 69.0% | 8 |
| occurrent | entity | 87 | 67.8% | 7 |
| resistance to pathogen | protective resistance | 6 | 83.3% | 3 |
| collective resistance disposition | collective disposition | 1 | 100.0% | 2 |
| exotoxin disposition | toxin disposition | 1 | 100.0% | 2 |
| resistance to drug | protective resistance | 1 | 100.0% | 2 |
| case isolation control strategy | infectious disease control strategy | 0 | n/a | 1 |
| collective pathogenic disposition | collective disposition | 0 | n/a | 1 |
| contact tracing | infectious disease control strategy | 0 | n/a | 1 |
| cytotoxin disposition | toxin disposition | 0 | n/a | 1 |
| dead-end host role | symbiont host role | 0 | n/a | 1 |
| definitive host role | symbiont host role | 0 | n/a | 1 |
| endotoxin disposition | toxin disposition | 0 | n/a | 1 |
| has member | has part | 0 | n/a | 1 |
| intermediate host role | symbiont host role | 0 | n/a | 1 |
| neurotoxin disposition | toxin disposition | 0 | n/a | 1 |
| place closure control strategy | infectious disease control strategy | 0 | n/a | 1 |
| quarantine control strategy | infectious disease control strategy | 0 | n/a | 1 |
| results in formation of | results in | 0 | n/a | 1 |
| vector control strategy | infectious disease control strategy | 0 | n/a | 1 |

### Hollow categories (leaf classes near the top whose sibling categories have content): 15

- depth 1: **collective pathogenic disposition** (under collective disposition)
- depth 1: **cytotoxin disposition** (under toxin disposition)
- depth 1: **endotoxin disposition** (under toxin disposition)
- depth 1: **neurotoxin disposition** (under toxin disposition)
- depth 2: **generically dependent continuant** (under continuant)
- depth 2: **spatiotemporal region** (under occurrent)
- depth 2: **symptom** (under occurrent)
- depth 2: **genetic resistance to pathogen** (under resistance to pathogen)
- depth 3: **appearance of disorder** (under process)
- depth 3: **history** (under process)
- depth 3: **infectious disease epidemic** (under process)
- depth 3: **infectious disease pandemic** (under process)
- depth 3: **pathogenesis** (under process)
- depth 3: **process of establishing an infection** (under process)
- depth 3: **process that results in death** (under process)

## Labels

- Missing labels: 37; duplicate labels: 0
- Casing: {'Sentence case': 305, 'Title Case': 1}

## Annotations

Not assessed: the input format (KGX) does not carry definitions or synonyms reliably. Run on the OWL file.

## Coverage: sepsis3_definition

Candidate coverage 0/55 (0.0%) before manual adjudication. Tiers: {'exact': 0, 'core': 0, 'fuzzy': 0, 'related': 1, 'none': 54}.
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
| Antibiotic | related | antibiotic resistance | yes |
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

Candidate coverage 1/78 (1.3%) before manual adjudication. Tiers: {'exact': 0, 'core': 1, 'fuzzy': 0, 'related': 3, 'none': 74}.
Of the covered concepts, 1 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| blood_gas | 0 | 8 | 0.0% |
| demographic | 0 | 5 | 0.0% |
| hemodynamic | 0 | 5 | 0.0% |
| laboratory | 1 | 29 | 3.4% |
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
| Total Protein | core | protein | yes |
| Albumin | none |  |  |
| Troponin | none |  |  |
| C-Reactive Protein | none |  |  |
| Hemoglobin | none |  |  |
| Hematocrit | none |  |  |
| White Blood Cells | related | leukocyte mediated immunity | yes |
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
| Antibiotic | related | antibiotic resistance | yes |
| Intravenous fluid | none |  |  |
| Vasopressor | none |  |  |
| Urine output | none |  |  |
| Blood culture | none |  |  |
| Microbiology test | none |  |  |
| In-hospital mortality | related | infectious disease mortality rate | yes |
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

Candidate coverage 0/38 (0.0%) before manual adjudication. Tiers: {'exact': 0, 'core': 0, 'fuzzy': 0, 'related': 1, 'none': 37}.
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
| Antibiotic | related | antibiotic resistance | yes |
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

Candidate coverage 0/68 (0.0%) before manual adjudication. Tiers: {'exact': 0, 'core': 0, 'fuzzy': 0, 'related': 2, 'none': 66}.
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
| Antimicrobial therapy | related | antibiotic resistance | yes |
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
| Intravenous immunoglobulin | related | immunoglobulin complex | yes |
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

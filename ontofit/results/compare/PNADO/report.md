# Fitness-for-use audit: PNADO

## Metadata (FAIR- and OBO Foundry-oriented)

| Check | FAIR | OBO Foundry | Result | Value | Source |
|---|---|---|---|---|---|
| Is a usage license declared? | R1.1 | FP 001 Open | pass | http://creativecommons.org/licenses/by/4.0/ | KG-BioPortal onto_stats.yaml |
| Is a version declared? | F2/R1 | FP 004 Versioning | pass | Version 2.0, 2024/07/10 | KG-BioPortal onto_stats.yaml |
| Is the release status production rather than alpha/beta? | R1 |  | unknown |  |  |
| Is there a publication describing the ontology? | R1.2 | FP 008 Documentation | unknown |  |  |
| Is there a homepage or repository? | F2 | FP 008 Documentation | unknown |  |  |
| Is a contact listed? | R1 | FP 011 Locus of authority | unknown |  |  |
| Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)? | F1 | FP 003 URI/Identifier space | pass | http://purl.bioontology.org/ontology/SNOMEDCT/ | computed |
| Has it been updated in the last 24 months? |  | FP 016 Maintenance | unknown |  | computed |

Passed 3 of 8 checks (5 could not be assessed from the input).

## Logical consistency (told-axiom check)

Not decided: KGX input does not carry the logical axioms. Use a DL reasoner (HermiT, ELK).

## Structure

- Classes: 1470 (0 deprecated); subclass links: 1467
- Roots: BFO:0000016 (1 children); BFO:0000023 (3 children); BFO:0000040 (2 children); Patient infection exposure (10 children); OGMS:0000014 (1 children); OGMS:0000017 (8 children); OGMS:0000018 (9 children); OGMS:0000020 (9 children); OGMS:0000029 (5 children); OGMS:0000031 (12 children); OGMS:0000034 (1 children); OGMS:0000037 (1 children); OGMS:0000056 (4 children); OGMS:0000083 (2 children); OGMS:0000085 (5 children); OGMS:0000093 (1 children); OGMS:0000108 (2 children); ends during (1 children); mereotopologically related to (1 children); causally related to (1 children); depends on (1 children); RO:0002580 (1 children)
- Orphan classes (no parent, no child): 25
- Depth: max 14, mean 4.26, median 4
- Leaves: 1045 (72.3%); mean children of non-leaf classes: 3.67
- Single-child classes: 194; classes with >25 children: 6
- Multi-parent classes: 44; cycles: 0
- Properties: 28; class-to-class relations beyond subclass: 32 (classes involved: 35)

Namespaces of classes:

- `http://purl.bioontology.org/ontology/SNOMEDCT/`: 796
- `OBO:`: 210
- `http://purl.bioontology.org/ontology/NCBITAXON/`: 184
- `HP:`: 96
- `http://radlex.org/RID/`: 55
- `DOID:`: 35
- `http://purl.bioontology.org/ontology/LNC/`: 26
- `OGMS:`: 19
- `RO:`: 18
- `BFO:`: 12
- `IDO:`: 11
- `http://purl.org/cpr/`: 4
- `Nb9ebb3a7152e4db98d30545141f4c57c:`: 1
- `OBO:ro/subsets#`: 1
- `PMID:`: 1
- `https://github.com/oborel/obo-relations/wiki/ROGuide#`: 1

### Top-level branches

| Branch | Under | Descendants | Leaf share | Max depth |
|---|---|---|---|---|
| Organism | BFO:0000040 | 312 | 62.8% | 14 |
| lung disease | OGMS:0000031 | 233 | 77.3% | 8 |
| neurological and physiological symptom | OGMS:0000020 | 144 | 73.6% | 9 |
| respiratory system and chest symptom | OGMS:0000020 | 72 | 84.7% | 4 |
| head and neck symptom | OGMS:0000020 | 68 | 82.4% | 7 |
| General symptom | OGMS:0000020 | 53 | 86.8% | 4 |
| digestive system symptom | OGMS:0000020 | 47 | 85.1% | 4 |
| Abnormal pulmonary examination | OGMS:0000083 | 40 | 72.5% | 5 |
| Chest pain | OGMS:0000085 | 32 | 100.0% | 2 |
| Blood pressure | OGMS:0000029 | 28 | 78.6% | 5 |
| Medical imaging | OGMS:0000108 | 26 | 80.8% | 5 |
| Blood pressure finding | OGMS:0000083 | 24 | 95.8% | 3 |
| Procedure | OGMS:0000108 | 24 | 75.0% | 4 |
| skin and integumentary tissue symptom | OGMS:0000020 | 24 | 79.2% | 4 |
| Heart rate | OGMS:0000029 | 21 | 95.2% | 3 |
| Cardiovascular disease | OGMS:0000031 | 17 | 76.5% | 4 |
| fistula | OGMS:0000017 | 16 | 93.8% | 3 |
| consolidation | OGMS:0000017 | 14 | 85.7% | 3 |
| Blood examination | OGMS:0000056 | 11 | 63.6% | 4 |
| General clinical finding | OGMS:0000014 | 11 | 90.9% | 3 |
| opacity | OGMS:0000017 | 11 | 90.9% | 3 |
| Severity | OGMS:0000093 | 9 | 88.9% | 3 |
| infectious disease | OGMS:0000031 | 9 | 55.6% | 4 |
| nutrition, metabolism, and development symptom | OGMS:0000020 | 7 | 71.4% | 4 |
| Abscess of lung | OGMS:0000017 | 6 | 100.0% | 2 |
| Pleural fluid examination | OGMS:0000056 | 6 | 66.7% | 3 |
| pathogenic disposition | BFO:0000016 | 6 | 66.7% | 4 |
| Antigen test | OGMS:0000056 | 5 | 60.0% | 4 |
| Drug dependence | OGMS:0000031 | 5 | 40.0% | 4 |
| abscess | OGMS:0000017 | 5 | 100.0% | 2 |
| Respiratory tract specimen examination | OGMS:0000056 | 4 | 50.0% | 4 |
| Seasons | Patient infection exposure | 4 | 100.0% | 2 |
| Tracheal aspiration finding | OGMS:0000018 | 4 | 100.0% | 2 |
| Metabolic disease | OGMS:0000031 | 3 | 33.3% | 4 |
| Respiratory lab test finding | OGMS:0000018 | 3 | 100.0% | 2 |
| overlaps | mereotopologically related to | 3 | 66.7% | 3 |
| urinary system disease | OGMS:0000031 | 3 | 100.0% | 2 |
| Albumin | OGMS:0000018 | 2 | 100.0% | 2 |
| Disorder of lymphoid system | OGMS:0000031 | 2 | 50.0% | 3 |
| History of recent travel | Patient infection exposure | 2 | 100.0% | 2 |
| Pulmonary artery pressure | OGMS:0000029 | 2 | 100.0% | 2 |
| Respiratory rate | OGMS:0000029 | 2 | 100.0% | 2 |
| atelectasis | OGMS:0000017 | 2 | 100.0% | 2 |
| effusion | OGMS:0000017 | 2 | 100.0% | 2 |
| healthcare professional role | BFO:0000023 | 2 | 50.0% | 3 |
| urinary system symptom | OGMS:0000020 | 2 | 100.0% | 2 |
| Body temperature | OGMS:0000029 | 1 | 100.0% | 2 |
| Inflammatory disorder | OGMS:0000031 | 1 | 100.0% | 2 |
| Leukopenia | OGMS:0000018 | 1 | 100.0% | 2 |
| Mild pain | OGMS:0000085 | 1 | 100.0% | 2 |
| Myalgia | OGMS:0000085 | 1 | 100.0% | 2 |
| Pathogen | BFO:0000040 | 1 | 100.0% | 2 |
| Severe pain | OGMS:0000085 | 1 | 100.0% | 2 |
| Urea nitrogen | OGMS:0000018 | 1 | 100.0% | 2 |
| bone inflammation disease | OGMS:0000031 | 1 | 100.0% | 2 |
| cardiovascular system symptom | OGMS:0000020 | 1 | 100.0% | 2 |
| causes or contributes to condition | causally related to | 1 | 100.0% | 2 |
| disease of cellular proliferation | OGMS:0000031 | 1 | 100.0% | 2 |
| gastrointestinal system disease | OGMS:0000031 | 1 | 100.0% | 2 |
| human immunodeficiency virus infectious disease | OGMS:0000031 | 1 | 100.0% | 2 |
| is a defining property chain axiom | RO:0002580 | 1 | 100.0% | 2 |
| pH | OGMS:0000018 | 1 | 100.0% | 2 |
| pathogen role | BFO:0000023 | 1 | 100.0% | 2 |
| Cystic fibrosis | OGMS:0000034 | 0 | n/a | 1 |
| Edema | OGMS:0000037 | 0 | n/a | 1 |
| Elevation of hemidiaphragm | OGMS:0000017 | 0 | n/a | 1 |
| History of exposure to bat or bird dropping | Patient infection exposure | 0 | n/a | 1 |
| History of exposure to birds | Patient infection exposure | 0 | n/a | 1 |
| History of exposure to rabbits | Patient infection exposure | 0 | n/a | 1 |
| History of hotel stay | Patient infection exposure | 0 | n/a | 1 |
| Household contact | Patient infection exposure | 0 | n/a | 1 |
| Infectious contact | Patient infection exposure | 0 | n/a | 1 |
| Invasive mechanical ventilation | Patient infection exposure | 0 | n/a | 1 |
| Lactic acidosis in blood | OGMS:0000018 | 0 | n/a | 1 |
| Leukocytosis | OGMS:0000018 | 0 | n/a | 1 |
| Moderate pain | OGMS:0000085 | 0 | n/a | 1 |
| Thrombocytopenia | OGMS:0000018 | 0 | n/a | 1 |
| Workplace contact | Patient infection exposure | 0 | n/a | 1 |
| happens during | ends during | 0 | n/a | 1 |
| inheres in part of | depends on | 0 | n/a | 1 |
| patient role | BFO:0000023 | 0 | n/a | 1 |

### Hollow categories (leaf classes near the top whose sibling categories have content): 270

- depth 1: **patient role** (under BFO:0000023)
- depth 1: **Elevation of hemidiaphragm** (under OGMS:0000017)
- depth 1: **Lactic acidosis in blood** (under OGMS:0000018)
- depth 1: **Leukocytosis** (under OGMS:0000018)
- depth 1: **Thrombocytopenia** (under OGMS:0000018)
- depth 1: **Moderate pain** (under OGMS:0000085)
- depth 1: **History of exposure to bat or bird dropping** (under Patient infection exposure)
- depth 1: **History of exposure to birds** (under Patient infection exposure)
- depth 1: **History of exposure to rabbits** (under Patient infection exposure)
- depth 1: **History of hotel stay** (under Patient infection exposure)
- depth 1: **Household contact** (under Patient infection exposure)
- depth 1: **Infectious contact** (under Patient infection exposure)
- depth 1: **Invasive mechanical ventilation** (under Patient infection exposure)
- depth 1: **Workplace contact** (under Patient infection exposure)
- depth 2: **Bradypnea** (under Abnormal pulmonary examination)
- depth 2: **Increased work of breathing** (under Abnormal pulmonary examination)
- depth 2: **Panting respiration** (under Abnormal pulmonary examination)
- depth 2: **Central venous pressure** (under Blood pressure)
- depth 2: **Blood pressure alteration** (under Blood pressure finding)
- depth 2: **Decreased blood pressure, not hypotension** (under Blood pressure finding)
- depth 2: **Decreased pulmonary arterial wedge pressure** (under Blood pressure finding)
- depth 2: **Elevated blood pressure** (under Blood pressure finding)
- depth 2: **Finding of arterial pulse pressure** (under Blood pressure finding)
- depth 2: **Finding of pulmonary arterial pressure** (under Blood pressure finding)
- depth 2: **Finding of systemic arterial pressure** (under Blood pressure finding)
- depth 2: **Normal pulmonary arterial wedge pressure** (under Blood pressure finding)
- depth 2: **O/E - blood pressure reading** (under Blood pressure finding)
- depth 2: **Post exercise systolic blood pressure response normal** (under Blood pressure finding)
- depth 2: **Prehypertension** (under Blood pressure finding)
- depth 2: **Unequal blood pressure in arms** (under Blood pressure finding)
- depth 2: **Venous pressure - finding** (under Blood pressure finding)
- depth 2: **Atrial fibrillation** (under Cardiovascular disease)
- depth 2: **Congestive heart failure** (under Cardiovascular disease)
- depth 2: **Endocarditis** (under Cardiovascular disease)
- depth 2: **Pericarditis** (under Cardiovascular disease)
- depth 2: **Sepsis** (under Cardiovascular disease)
- depth 2: **Septic arthritis** (under Cardiovascular disease)
- depth 2: **coronary artery disease** (under Cardiovascular disease)
- depth 2: **Cardiopulmonary** (under Cardiovascular disease, lung disease)
- depth 2: **Age** (under General clinical finding)
- depth 2: **Body mass index** (under General clinical finding)
- depth 2: **Date of birth** (under General clinical finding)
- depth 2: **Gender finding** (under General clinical finding)
- depth 2: **Height finding** (under General clinical finding)
- depth 2: **Race and ethnicity information** (under General clinical finding)
- depth 2: **Vaccination status** (under General clinical finding)
- depth 2: **Weight finding** (under General clinical finding)
- depth 2: **Blue face** (under General symptom)
- depth 2: **Blue lips** (under General symptom)
- depth 2: **Chills** (under General symptom)
- depth 2: **Feeling cold** (under General symptom)
- depth 2: **Heart rate on admission** (under Heart rate)
- depth 2: **Heart rate | Arterial system | General heart rate** (under Heart rate)
- depth 2: **Heart rate | Arterial system | Heart rate taken in specific position** (under Heart rate)
- depth 2: **Heart rate | Arterial system | Specific heart rate** (under Heart rate)
- depth 2: **Heart rate | Blood Postductal | Cardiopulmonary** (under Heart rate)
- depth 2: **Heart rate | Blood Preductal | Cardiopulmonary** (under Heart rate)
- depth 2: **Heart rate | Capillary bed | Specific heart rate** (under Heart rate)
- depth 2: **Heart rate | Cardiac apex | Specific heart rate** (under Heart rate)
- depth 2: **Heart rate | Fetus | Specific heart rate** (under Heart rate)
- depth 2: **Heart rate | Heart | Specific heart rate** (under Heart rate)
- depth 2: **Heart rate | Intra arterial line | Specific heart rate** (under Heart rate)
- depth 2: **Heart rate | Peripheral artery | Specific heart rate** (under Heart rate)
- depth 2: **Heart rate | XXX | General heart rate** (under Heart rate)
- depth 2: **Heart rate | XXX | Heart rate taken in specific position** (under Heart rate)
- depth 2: **Heart rate | XXX | Specific heart rate** (under Heart rate)
- depth 2: **Heart rate | XXX | Timed specific heart rate** (under Heart rate)
- depth 2: **Resting heart rate** (under Heart rate)
- depth 2: **Infectious agent** (under Organism, Pathogen)
- depth 2: **Biopsy of lung** (under Procedure)
- depth 2: **Pulse oximetry** (under Procedure)
- depth 2: **Thoracentesis** (under Procedure)
- depth 2: **Polymerase chain reaction** (under Respiratory tract specimen examination)
- depth 2: **Borderline** (under Severity)
- depth 2: **Mild** (under Severity)
- depth 2: **Moderate** (under Severity)
- depth 2: **Profound** (under Severity)
- depth 2: **Severe** (under Severity)
- depth 2: **Acinar** (under consolidation)
- depth 2: **Air alveologram** (under consolidation)
- depth 2: **Air bronchogram** (under consolidation)
- depth 2: **Airspace nodule** (under consolidation)
- depth 2: **Fluffy opacity** (under consolidation)
- depth 2: **Homogeneous opacity obscuring vessel** (under consolidation)
- depth 2: **Ill-defined** (under consolidation)
- depth 2: **Patchy opacity** (under consolidation)
- depth 2: **arteriovenous fistula** (under fistula)
- depth 2: **bronchoesophageal fistula** (under fistula)
- depth 2: **colovesical fistula** (under fistula)
- depth 2: **enterocutaneous fistula** (under fistula)
- depth 2: **enteroenteric fistula** (under fistula)
- depth 2: **enterovesical fistula** (under fistula)
- depth 2: **perianal fistula** (under fistula)
- depth 2: **perilymphatic fistula** (under fistula)
- depth 2: **rectovaginal fistula** (under fistula)
- depth 2: **rectovesical fistula** (under fistula)
- depth 2: **tracheoesophageal fistula** (under fistula)
- depth 2: **Asthma** (under lung disease)
- depth 2: **Lower respiratory tract infection** (under lung disease)
- depth 2: **Multilobar disease** (under lung disease)
- depth 2: **Pulmonary edema** (under lung disease)
- depth 2: **Severe acute respiratory syndrome** (under lung disease)
- depth 2: **Severe structural lung disease** (under lung disease)
- depth 2: **pulmonary fibrosis** (under lung disease)
- depth 2: **Collapse** (under neurological and physiological symptom)
- depth 2: **Falls** (under neurological and physiological symptom)
- depth 2: **Loss of sense of smell** (under neurological and physiological symptom)
- depth 2: **Unconsciousness state** (under neurological and physiological symptom)
- depth 2: **delirium** (under neurological and physiological symptom)
- depth 2: **difficult to rouse** (under neurological and physiological symptom)
- depth 2: **Failure to thrive** (under nutrition, metabolism, and development symptom)
- depth 2: **Hyponatremia** (under nutrition, metabolism, and development symptom)
- depth 2: **Inability to drink** (under nutrition, metabolism, and development symptom)
- depth 2: **Inability to take oral medication** (under nutrition, metabolism, and development symptom)
- depth 2: **ground-glass opacity** (under opacity)
- depth 2: **juxtaphrenic peak** (under opacity)
- depth 2: **parenchymal band** (under opacity)
- depth 2: **parenchymal opacification** (under opacity)
- depth 2: **pseudoplaque** (under opacity)
- depth 2: **semi-consolidation** (under opacity)
- depth 2: **subpleural curvilinear line** (under opacity)
- depth 2: **Chest discomfort** (under respiratory system and chest symptom)
- depth 2: **Focal chest signs** (under respiratory system and chest symptom)
- depth 2: **Grunting respiration** (under respiratory system and chest symptom)
- depth 2: **Respiratory secretion** (under respiratory system and chest symptom)
- depth 2: **hemoptysis** (under respiratory system and chest symptom)
- depth 2: **Mottling of skin** (under skin and integumentary tissue symptom)
- depth 2: **Pallor of skin** (under skin and integumentary tissue symptom)
- depth 2: **cold clammy skin** (under skin and integumentary tissue symptom)
- depth 3: **Breath sounds diffusely** (under Abnormal breath sound)
- depth 3: **Decreased breath sounds** (under Abnormal breath sound)
- depth 3: **Rhonchi** (under Abnormal breath sound)
- depth 3: **Bronchoalveolar lavage** (under Bronchoscopy)
- depth 3: **Bronchoscopic irrigation** (under Bronchoscopy)
- depth 3: **Bronchoscopy with biopsy** (under Bronchoscopy)
- depth 3: **Fiberoptic endoscopic aspiration of trachea** (under Bronchoscopy, Procedure on trachea)
- depth 3: **Clubbing of fingers** (under Clubbing)
- depth 3: **Clubbing of toes** (under Clubbing)
- depth 3: **Allergic cough** (under Cough)
- depth 3: **Barking cough** (under Cough)
- depth 3: **Bovine cough** (under Cough)
- depth 3: **Brassy cough** (under Cough)
- depth 3: **C/O - cough** (under Cough)
- depth 3: **Chronic cough** (under Cough)
- depth 3: **Clearing throat - hawking** (under Cough)
- depth 3: **Cough after eating** (under Cough)
- depth 3: **Cough at rest** (under Cough)
- depth 3: **Cough on exercise** (under Cough)
- depth 3: **Cough reflex absent** (under Cough)
- depth 3: **Cough suppression** (under Cough)
- depth 3: **Cough when swallowing** (under Cough)
- depth 3: **Coughing ineffective** (under Cough)
- depth 3: **Croupy cough** (under Cough)
- depth 3: **Decreased coughing** (under Cough)
- depth 3: **Early morning cough** (under Cough)
- depth 3: **Effective cough** (under Cough)
- depth 3: **Evening cough** (under Cough)
- depth 3: **Finding related to ability to cough** (under Cough)
- depth 3: **Increasing frequency of cough** (under Cough)
- depth 3: **Morning cough** (under Cough)
- depth 3: **No cough strength** (under Cough)
- depth 3: **Occasional cough** (under Cough)
- depth 3: **Painful cough** (under Cough)
- depth 3: **Paroxysmal cough** (under Cough)
- depth 3: **Postural cough** (under Cough)
- depth 3: **Recurrent cough** (under Cough)
- depth 3: **Respiratory tract congestion and cough** (under Cough)
- depth 3: **Smokers' cough** (under Cough)
- depth 3: **Spasmodic cough** (under Cough)
- depth 3: **Tracheal esophageal fistula cough** (under Cough)
- depth 3: **Unexplained cough** (under Cough)
- depth 3: **Pulmonary embolism** (under Differential diagnosis for pneumonia, lung disease)
- depth 3: **lung cancer** (under Differential diagnosis for pneumonia, lung disease)
- depth 3: **Asthenia** (under Fatigue)
- depth 3: **Cancer-related fatigue** (under Fatigue)
- depth 3: **Chronic fatigue** (under Fatigue)
- depth 3: **Cognitive fatigue** (under Fatigue)
- depth 3: **Episodic fatigue** (under Fatigue)
- depth 3: **Fatigue associated with AIDS** (under Fatigue)
- depth 3: **Fatigue due to chemotherapy** (under Fatigue)
- depth 3: **Fatigue due to radiation therapy** (under Fatigue)
- depth 3: **Fatigue due to treatment** (under Fatigue)
- depth 3: **Heavy feeling** (under Fatigue)
- depth 3: **Postexertional fatigue** (under Fatigue)
- depth 3: **Psychogenic fatigue** (under Fatigue)
- depth 3: **extreme fatigue** (under Fatigue)
- depth 3: **lethargy** (under Fatigue)
- depth 3: **Hypothermia caused by anesthetic** (under Hypothermia)
- depth 3: **Hypothermia not associated with low environmental temperature** (under Hypothermia)
- depth 3: **Induced hypothermia** (under Hypothermia)
- depth 3: **Intermittent hypothermia** (under Hypothermia)
- depth 3: **Aspiration of trachea with lavage** (under Procedure on trachea)
- depth 3: **Aspiration of trachea, percutaneous** (under Procedure on trachea)
- depth 3: **Endotracheal tube suction** (under Procedure on trachea)
- depth 3: **Nasotracheal aspiration** (under Procedure on trachea)
- depth 3: **Orotracheal suction** (under Procedure on trachea)
- depth 3: **Episodic respiratory distress** (under Respiratory distress)
- depth 3: **Intercostal retractions** (under Respiratory distress)
- depth 3: **Mild respiratory distress** (under Respiratory distress)
- depth 3: **Nasal flaring** (under Respiratory distress)
- depth 3: **Progressive respiratory distress** (under Respiratory distress)
- depth 3: **Severe respiratory distress** (under Respiratory distress)
- depth 3: **Bull's eye rash** (under Skin rash)
- depth 3: **Discoid lupus rash** (under Skin rash)
- depth 3: **Maculopapular exanthema** (under Skin rash)
- depth 3: **Malar rash** (under Skin rash)
- depth 3: **Morbilliform rash** (under Skin rash)
- depth 3: **Purulent sputum** (under Sputum production)
- depth 3: **Episodic tachypnea** (under Tachypnea)
- depth 3: **Streptococcus pneumoniae urinary antigen** (under Urine examination)
- depth 3: **Urinary pneumococcal antigen test** (under Urine examination)
- depth 3: **Acute vomiting** (under Vomiting)
- depth 3: **Chronic vomiting** (under Vomiting)
- depth 3: **Concealed vomiting** (under Vomiting)
- depth 3: **Cyclical vomiting syndrome** (under Vomiting)
- depth 3: **Episodic vomiting** (under Vomiting)
- depth 3: **Erotic vomiting** (under Vomiting)
- depth 3: **Feculent vomiting** (under Vomiting)
- depth 3: **Habit vomiting** (under Vomiting)
- depth 3: **Intermittent vomiting** (under Vomiting)
- depth 3: **Nausea and vomiting** (under Vomiting)
- depth 3: **Post-tussive vomiting** (under Vomiting)
- depth 3: **Postoperative vomiting** (under Vomiting)
- depth 3: **Projectile vomiting** (under Vomiting)
- depth 3: **Psychogenic vomiting** (under Vomiting)
- depth 3: **Self-induced vomiting** (under Vomiting)
- depth 3: **Uncontrollable vomiting** (under Vomiting)
- depth 3: **Vomiting co-occurrent and due to infectious disease** (under Vomiting)
- depth 3: **Vomiting everything** (under Vomiting)
- depth 3: **Vomiting fecal matter** (under Vomiting)
- depth 3: **Vomiting food** (under Vomiting)
- depth 3: **Vomiting in infants AND/OR children** (under Vomiting)
- depth 3: **Vomiting of pregnancy** (under Vomiting)
- depth 3: **Vomiting without nausea** (under Vomiting)
- depth 3: **Pel-Epstein fever** (under fever)
- depth 3: **afebrile** (under fever)
- depth 3: **continuous fever** (under fever)
- depth 3: **cyclic fever** (under fever)
- depth 3: **prolonged fever** (under fever)
- depth 3: **relapsing fever** (under fever)
- depth 3: **remittent fever** (under fever)
- depth 3: **sudden onset of fever** (under fever)
- depth 3: **transient fever** (under fever)
- depth 3: **communicability** (under infectious disposition)
- depth 3: **opportunistic infectious disposition** (under infectious disposition)
- depth 3: **primary infectious disposition** (under infectious disposition)
- depth 3: **Choking** (under nervous system symptom)
- depth 3: **Severe obstructive lung disease** (under obstructive lung disease)
- depth 3: **Catarrhal pneumonia** (under pneumonia)
- depth 3: **Cavitary pneumonia** (under pneumonia)
- depth 3: **Chronic pneumonia** (under pneumonia)
- depth 3: **Confluent pneumonia** (under pneumonia)
- depth 3: **Congenital pneumonia** (under pneumonia)
- depth 3: **Focal pneumonia** (under pneumonia)
- depth 3: **Gangrenous pneumonia** (under pneumonia)
- depth 3: **Granulomatous pneumonia** (under pneumonia)
- depth 3: **Healthcare associated pneumonia** (under pneumonia)
- depth 3: **Hemorrhagic pneumonia** (under pneumonia)
- depth 3: **Multifocal pneumonia** (under pneumonia)
- depth 3: **Multilobar pneumonia** (under pneumonia)
- depth 3: **Organized pneumonia** (under pneumonia)
- depth 3: **Peribronchial pneumonia** (under pneumonia)
- depth 3: **Pneumonia associated with AIDS** (under pneumonia)
- depth 3: **Polymicrobial pneumonia** (under pneumonia)
- depth 3: **Postobstructive pneumonia** (under pneumonia)
- depth 3: **Recurrent pneumonia** (under pneumonia)
- depth 3: **Slowly resolving pneumonia** (under pneumonia)
- depth 3: **Ventilator associated pneumonia** (under pneumonia)
- depth 3: **pleuropneumonia** (under pneumonia)
- depth 3: **toxic pneumonitis** (under pneumonia)

## Labels

- Missing labels: 39; duplicate labels: 0
- Casing: {'Sentence case': 1011, 'mixed': 86, 'Title Case': 12}
- double space: 1 (e.g. Pleural fluid cell count  differential)

## Annotations

Not assessed: the input format (KGX) does not carry definitions or synonyms reliably. Run on the OWL file.

## Coverage: sepsis3_definition

Candidate coverage 8/55 (14.5%) before manual adjudication. Tiers: {'exact': 8, 'core': 0, 'fuzzy': 0, 'related': 5, 'none': 42}.
Of the covered concepts, 4 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 0 | 10 | 0.0% |
| coagulation | 0 | 1 | 0.0% |
| condition | 2 | 2 | 100.0% |
| infection | 1 | 3 | 33.3% |
| liver | 0 | 1 | 0.0% |
| metabolic | 1 | 3 | 33.3% |
| neurological | 1 | 3 | 33.3% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 0 | 6 | 0.0% |
| respiratory | 1 | 11 | 9.1% |
| score | 0 | 10 | 0.0% |
| temporal | 0 | 1 | 0.0% |
| treatment | 0 | 1 | 0.0% |
| vital | 2 | 2 | 100.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis | exact | Sepsis | yes |
| Septic shock | exact | Septic shock | yes |
| Suspected infection | none |  |  |
| Antibiotic | none |  |  |
| Blood culture | exact | Blood culture | no |
| Organ dysfunction | none |  |  |
| SOFA score | none |  |  |
| Baseline SOFA score | none |  |  |
| Increase in SOFA score of 2 points or more | none |  |  |
| Brain SOFA subscore | none |  |  |
| Glasgow Coma Scale | none |  |  |
| Delirium | exact | delirium | yes |
| Respiratory SOFA subscore | none |  |  |
| PaO2/FiO2 ratio | none |  |  |
| Arterial partial pressure of oxygen | related | PaO2/FiO2 | yes |
| Fraction of inspired oxygen | related | PaO2/FiO2 | yes |
| SpO2/FiO2 ratio | none |  |  |
| Peripheral oxygen saturation | none |  |  |
| Advanced respiratory support | none |  |  |
| Mechanical ventilation | exact | Invasive mechanical ventilation | yes |
| Non-invasive ventilation | none |  |  |
| Continuous positive airway pressure | none |  |  |
| High-flow nasal cannula | none |  |  |
| Extracorporeal membrane oxygenation | none |  |  |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | related | Increased mean arterial pressure | yes |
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
| Urine output | related | Little urine output | yes |
| Oliguria | none |  |  |
| Anuria | none |  |  |
| Renal replacement therapy | none |  |  |
| Serum potassium | none |  |  |
| Arterial pH | exact | pH | no |
| Serum bicarbonate | none |  |  |
| Hemostasis SOFA subscore | none |  |  |
| Platelet count | none |  |  |
| qSOFA score | none |  |  |
| Respiratory rate | exact | Respiratory rate | no |
| Altered mentation | none |  |  |
| Systolic blood pressure | exact | Systolic blood pressure | no |
| Serum lactate | none |  |  |
| Hypotension | related | Decreased blood pressure, not hypotension | yes |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: mimic_sepsis_variables

Candidate coverage 16/78 (20.5%) before manual adjudication. Tiers: {'exact': 15, 'core': 1, 'fuzzy': 0, 'related': 10, 'none': 52}.
Of the covered concepts, 7 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| blood_gas | 0 | 8 | 0.0% |
| demographic | 1 | 5 | 20.0% |
| hemodynamic | 3 | 5 | 60.0% |
| laboratory | 3 | 29 | 10.3% |
| microbiology | 2 | 2 | 100.0% |
| neurological | 0 | 2 | 0.0% |
| outcome | 1 | 3 | 33.3% |
| renal | 0 | 1 | 0.0% |
| respiratory | 0 | 11 | 0.0% |
| score | 0 | 1 | 0.0% |
| treatment | 0 | 4 | 0.0% |
| vital | 6 | 7 | 85.7% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Oxygen Flow Device | none |  |  |
| Oxygen Flow | none |  |  |
| Oxygen Flow Rate (Additional Cannula) | none |  |  |
| Oxygen Flow Rate | none |  |  |
| Height | related | Height finding | yes |
| Weight | related | Weight finding | yes |
| Richmond-RAS Scale | none |  |  |
| Heart Rate | exact | Heart rate | no |
| Systolic Blood Pressure | exact | Systolic blood pressure | no |
| Diastolic Blood Pressure | exact | Diastolic blood pressure | no |
| Mean Arterial Pressure | related | Increased mean arterial pressure | yes |
| Respiratory Rate | exact | Respiratory rate | no |
| SpO2 | exact | Pulse oximetry | yes |
| Body Temperature | exact | Body temperature | no |
| Central Venous Pressure | exact | Central venous pressure | yes |
| Pulmonary artery systolic pressure | exact | Pulmonary artery systolic pressure | yes |
| Pulmonary artery diastolic pressure | exact | Pulmonary artery diastolic pressure | yes |
| Mean pulmonary artery pressure | none |  |  |
| Cardiac Index | none |  |  |
| FiO2 | related | PaO2/FiO2 | yes |
| PEEP | none |  |  |
| Tidal Volume | none |  |  |
| Minute Volume | none |  |  |
| Mean Airway Pressure | none |  |  |
| Peak Inspiratory Pressure | none |  |  |
| Plateau Pressure | none |  |  |
| Potassium | none |  |  |
| Sodium | none |  |  |
| Chloride | none |  |  |
| Glucose | related | Disorder of glucose metabolism | no |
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
| Total Protein | related | C-reactive protein | yes |
| Albumin | exact | Albumin | no |
| Troponin | none |  |  |
| C-Reactive Protein | exact | C-reactive protein | yes |
| Hemoglobin | none |  |  |
| Hematocrit | none |  |  |
| White Blood Cells | none |  |  |
| Red Blood Cells | none |  |  |
| Platelet Count | none |  |  |
| Prothrombin Time | none |  |  |
| Partial Thromboplastin Time | none |  |  |
| Activated Clotting Time | none |  |  |
| International Normalized Ratio | none |  |  |
| Arterial O2 Pressure | related | PaO2/FiO2 | yes |
| Arterial CO2 Pressure | none |  |  |
| Arterial Base Excess | none |  |  |
| Lactic Acid | none |  |  |
| HCO3 | none |  |  |
| ETCO2 | none |  |  |
| Central Venous O2 Saturation | none |  |  |
| Arterial pH | none |  |  |
| Lactate | none |  |  |
| Urea Nitrogen | exact | Urea nitrogen | no |
| Glasgow Coma Score | none |  |  |
| Age | exact | Age | yes |
| Sex | related | Gender finding | yes |
| Charlson Comorbidity Index | none |  |  |
| Mechanical ventilation | related | Invasive mechanical ventilation | yes |
| Antibiotic | none |  |  |
| Intravenous fluid | none |  |  |
| Vasopressor | none |  |  |
| Urine output | related | Little urine output | yes |
| Blood culture | exact | Blood culture | no |
| Microbiology test | core | Microbiological test for blood examination | no |
| In-hospital mortality | none |  |  |
| Length of stay | none |  |  |
| Septic shock | exact | Septic shock | yes |
| SOFA score | none |  |  |

## Coverage: ssc2026_concepts

Candidate coverage 8/112 (7.1%) before manual adjudication. Tiers: {'exact': 8, 'core': 0, 'fuzzy': 0, 'related': 4, 'none': 100}.
Of the covered concepts, 4 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| VTE prophylaxis | 0 | 4 | 0.0% |
| adjunctive therapies | 0 | 20 | 0.0% |
| antimicrobials | 0 | 16 | 0.0% |
| diagnostics | 2 | 7 | 28.6% |
| fluids | 1 | 7 | 14.3% |
| goals of care | 0 | 4 | 0.0% |
| hemodynamic management | 0 | 3 | 0.0% |
| initial resuscitation | 0 | 4 | 0.0% |
| inotropes | 0 | 2 | 0.0% |
| recovery | 0 | 10 | 0.0% |
| screening | 1 | 8 | 12.5% |
| site of care | 0 | 1 | 0.0% |
| source control | 0 | 1 | 0.0% |
| vasopressors | 0 | 10 | 0.0% |
| ventilation | 4 | 15 | 26.7% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis performance improvement program | none |  |  |
| Code sepsis | none |  |  |
| Sepsis screening | none |  |  |
| Prehospital sepsis screening | none |  |  |
| National Early Warning Score | none |  |  |
| Modified Early Warning Score | none |  |  |
| SIRS criteria | exact | Systemic inflammatory response syndrome | yes |
| qSOFA score | none |  |  |
| Host response diagnostic test | none |  |  |
| Blood culture | exact | Blood culture | no |
| Blood lactate | none |  |  |
| Serial lactate measurement | none |  |  |
| Capillary refill time | none |  |  |
| Crystalloid | none |  |  |
| Mean arterial pressure | related | Increased mean arterial pressure | yes |
| Intensive care unit admission | none |  |  |
| Antimicrobial therapy | none |  |  |
| Time to antimicrobials | none |  |  |
| Prehospital antimicrobial administration | none |  |  |
| Procalcitonin | exact | Procalcitonin | yes |
| Source control | none |  |  |
| Multidrug-resistant organism | none |  |  |
| Methicillin-resistant Staphylococcus aureus | related | Bronchopneumonia due to methicillin resistant Staphylococcus aureus | yes |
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
| Albumin | exact | Albumin | no |
| Hydroxyethyl starch | none |  |  |
| Gelatin | none |  |  |
| Fluid responsiveness | none |  |  |
| Fluid resuscitation | none |  |  |
| Cardiac output monitoring | none |  |  |
| Invasive blood pressure monitoring | related | Heart rate | Intra arterial line | Specific heart rate | yes |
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
| Oxygen saturation | exact | Pulse oximetry | yes |
| Arterial blood gas | exact | Arterial blood gas | no |
| Fraction of inspired oxygen | related | PaO2/FiO2 | yes |
| High-flow nasal cannula | none |  |  |
| Noninvasive ventilation | none |  |  |
| Awake prone positioning | none |  |  |
| Acute respiratory distress syndrome | exact | Acute respiratory distress syndrome | no |
| Low tidal volume ventilation | none |  |  |
| Plateau pressure | none |  |  |
| Positive end-expiratory pressure | none |  |  |
| Recruitment manoeuvre | none |  |  |
| Prone ventilation | none |  |  |
| Neuromuscular blocking agent | none |  |  |
| Venovenous ECMO | none |  |  |
| Mechanical ventilation | exact | Invasive mechanical ventilation | yes |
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

Candidate coverage 6/38 (15.8%) before manual adjudication. Tiers: {'exact': 6, 'core': 0, 'fuzzy': 0, 'related': 5, 'none': 27}.
Of the covered concepts, 3 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 0 | 7 | 0.0% |
| coagulation | 0 | 1 | 0.0% |
| condition | 2 | 2 | 100.0% |
| infection | 1 | 3 | 33.3% |
| liver | 0 | 1 | 0.0% |
| metabolic | 0 | 1 | 0.0% |
| neurological | 0 | 2 | 0.0% |
| organ dysfunction | 0 | 1 | 0.0% |
| renal | 0 | 2 | 0.0% |
| respiratory | 1 | 4 | 25.0% |
| score | 0 | 10 | 0.0% |
| temporal | 0 | 1 | 0.0% |
| treatment | 0 | 1 | 0.0% |
| vital | 2 | 2 | 100.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis | exact | Sepsis | yes |
| Septic shock | exact | Septic shock | yes |
| Suspected infection | none |  |  |
| Antibiotic | none |  |  |
| Blood culture | exact | Blood culture | no |
| Organ dysfunction | none |  |  |
| SOFA score | none |  |  |
| Baseline SOFA score | none |  |  |
| Increase in SOFA score of 2 points or more | none |  |  |
| Respiratory SOFA subscore | none |  |  |
| Arterial partial pressure of oxygen | related | PaO2/FiO2 | yes |
| Fraction of inspired oxygen | related | PaO2/FiO2 | yes |
| PaO2/FiO2 ratio | none |  |  |
| Mechanical ventilation | exact | Invasive mechanical ventilation | yes |
| Coagulation SOFA subscore | none |  |  |
| Platelet count | none |  |  |
| Liver SOFA subscore | none |  |  |
| Total bilirubin | none |  |  |
| Cardiovascular SOFA subscore | none |  |  |
| Mean arterial pressure | related | Increased mean arterial pressure | yes |
| Dopamine | none |  |  |
| Dobutamine | none |  |  |
| Epinephrine | none |  |  |
| Norepinephrine | none |  |  |
| Vasopressor | none |  |  |
| Central nervous system SOFA subscore | none |  |  |
| Glasgow Coma Scale | none |  |  |
| Renal SOFA subscore | none |  |  |
| Serum creatinine | none |  |  |
| Urine output | related | Little urine output | yes |
| qSOFA score | none |  |  |
| Respiratory rate | exact | Respiratory rate | no |
| Altered mentation | none |  |  |
| Systolic blood pressure | exact | Systolic blood pressure | no |
| Serum lactate | none |  |  |
| Hypotension | related | Decreased blood pressure, not hypotension | yes |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: ssc2021_concepts

Candidate coverage 5/68 (7.4%) before manual adjudication. Tiers: {'exact': 4, 'core': 1, 'fuzzy': 0, 'related': 3, 'none': 60}.
Of the covered concepts, 3 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| additional therapies | 1 | 15 | 6.7% |
| hemodynamic management | 1 | 13 | 7.7% |
| infection | 1 | 13 | 7.7% |
| initial resuscitation | 0 | 9 | 0.0% |
| long-term outcomes | 0 | 3 | 0.0% |
| screening | 1 | 5 | 20.0% |
| ventilation | 1 | 10 | 10.0% |

| Concept | Tier | Matched class | Leaf |
|---|---|---|---|
| Sepsis screening | none |  |  |
| qSOFA score | none |  |  |
| SIRS criteria | exact | Systemic inflammatory response syndrome | yes |
| National Early Warning Score | none |  |  |
| Modified Early Warning Score | none |  |  |
| Blood lactate | none |  |  |
| Crystalloid | none |  |  |
| Passive leg raising | none |  |  |
| Stroke volume variation | none |  |  |
| Pulse pressure variation | none |  |  |
| Echocardiography | none |  |  |
| Capillary refill time | none |  |  |
| Mean arterial pressure | related | Increased mean arterial pressure | yes |
| ICU admission | none |  |  |
| Antimicrobial therapy | none |  |  |
| Procalcitonin | exact | Procalcitonin | yes |
| Methicillin-resistant Staphylococcus aureus | related | Bronchopneumonia due to methicillin resistant Staphylococcus aureus | yes |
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
| Albumin | exact | Albumin | no |
| Hydroxyethyl starch | none |  |  |
| Gelatin | none |  |  |
| Norepinephrine | none |  |  |
| Vasopressin | none |  |  |
| Epinephrine | none |  |  |
| Terlipressin | none |  |  |
| Dobutamine | none |  |  |
| Levosimendan | none |  |  |
| Invasive arterial blood pressure monitoring | related | Heart rate | Intra arterial line | Specific heart rate | yes |
| Peripheral vasopressor administration | none |  |  |
| Oxygen therapy | none |  |  |
| High-flow nasal oxygen | none |  |  |
| Non-invasive ventilation | none |  |  |
| Acute respiratory distress syndrome | exact | Acute respiratory distress syndrome | no |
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
| Metabolic acidosis | core | Lactic acidosis in blood | yes |
| Enteral nutrition | none |  |  |
| Goals of care | none |  |  |
| Palliative care | none |  |  |
| Post-sepsis follow-up | none |  |  |

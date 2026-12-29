# Fitness-for-use audit: ID-AMR

## Metadata (FAIR- and OBO Foundry-oriented)

| Check | FAIR | OBO Foundry | Result | Value | Source |
|---|---|---|---|---|---|
| Is a usage license declared? | R1.1 | FP 001 Open | fail |  | KG-BioPortal onto_stats.yaml |
| Is a version declared? | F2/R1 | FP 004 Versioning | pass | 1.2.1 | KG-BioPortal onto_stats.yaml |
| Is the release status production rather than alpha/beta? | R1 |  | unknown |  |  |
| Is there a publication describing the ontology? | R1.2 | FP 008 Documentation | unknown |  |  |
| Is there a homepage or repository? | F2 | FP 008 Documentation | unknown |  |  |
| Is a contact listed? | R1 | FP 011 Locus of authority | unknown |  |  |
| Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)? | F1 | FP 003 URI/Identifier space | pass | http://purl.org/zonmw/id-amr/ | computed |
| Has it been updated in the last 24 months? |  | FP 016 Maintenance | unknown |  | computed |

Passed 2 of 8 checks (5 could not be assessed from the input).

## Logical consistency (told-axiom check)

Not decided: KGX input does not carry the logical axioms. Use a DL reasoner (HermiT, ELK).

## Structure

- Classes: 325 (0 deprecated); subclass links: 265
- Roots: http://purl.org/zonmw/covid19/10154 (3 children); http://purl.org/zonmw/covid19/10157 (2 children); http://purl.org/zonmw/covid19/10158 (1 children); http://purl.org/zonmw/covid19/10159 (1 children); http://purl.org/zonmw/covid19/10160 (1 children); http://purl.org/zonmw/covid19/10162 (1 children); http://purl.org/zonmw/covid19/10163 (1 children); http://purl.org/zonmw/covid19/10165 (4 children); focus area (14 children); temporal scope (6 children); population group (14 children); data (11 children); organism (3 children); specimen (12 children); macromolecule (2 children); http://purl.org/zonmw/generic/10013 (10 children); animal disease (7 children); plant disease (8 children); environment (5 children); domain (3 children); detailed type of specimen (47 children); isolation source (7 children); quality control of biomaterials (4 children); quality management of pre-analytical data (2 children); quality control of microbiological material (3 children); organisation level (7 children); collection status (3 children); consent restriction (7 children); access condition (7 children); time frame (4 children); data quality (3 children); funding type (3 children); storage information (3 children); centrifugation information (3 children); viability frequency (4 children)
- Orphan classes (no parent, no child): 46
- Depth: max 3, mean 1.11, median 1
- Leaves: 233 (83.5%); mean children of non-leaf classes: 5.76
- Single-child classes: 9; classes with >25 children: 1
- Multi-parent classes: 21; cycles: 0
- Properties: 0; class-to-class relations beyond subclass: 46 (classes involved: 87)

Namespaces of classes:

- `http://purl.org/zonmw/id-amr/`: 245
- `http://purl.bioontology.org/ontology/SNOMEDCT/`: 36
- `http://purl.org/zonmw/covid19/`: 23
- `http://purl.org/zonmw/generic/`: 13
- `https://ncithesaurus.nci.nih.gov/ncitbrowser/`: 3
- `NCIT:`: 1
- `OBO:`: 1
- `STY:`: 1
- `http://purl.bioontology.org/ontology/LNC/`: 1
- `http://purl.jp/bio/4/id/`: 1

### Top-level branches

| Branch | Under | Descendants | Leaf share | Max depth |
|---|---|---|---|---|
| animal | organism | 18 | 94.4% | 3 |
| health data | data | 15 | 80.0% | 3 |
| plant | organism | 7 | 100.0% | 2 |
| microorganism | organism | 4 | 100.0% | 2 |
| personal information data | data | 4 | 75.0% | 3 |
| audiovisual data | data | 1 | 100.0% | 2 |
| FAIRification service | http://purl.org/zonmw/generic/10013 | 0 | n/a | 1 |
| access restricted at present | access condition | 0 | n/a | 1 |
| aftercare phase | temporal scope | 0 | n/a | 1 |
| air | environment | 0 | n/a | 1 |
| amniotic fluid | detailed type of specimen | 0 | n/a | 1 |
| amplifiablility of nucleic acids | quality control of biomaterials | 0 | n/a | 1 |
| animal domain | domain | 0 | n/a | 1 |
| animal material | isolation source | 0 | n/a | 1 |
| antibody | macromolecule | 0 | n/a | 1 |
| ascites fluid | detailed type of specimen | 0 | n/a | 1 |
| authenticity of microbiological material | quality control of microbiological material | 0 | n/a | 1 |
| bacterial disease | animal disease | 0 | n/a | 1 |
| bacterial disease | plant disease | 0 | n/a | 1 |
| biomedical device | isolation source | 0 | n/a | 1 |
| biopsy sample | specimen | 0 | n/a | 1 |
| biospecimen processing | http://purl.org/zonmw/generic/10013 | 0 | n/a | 1 |
| blood (whole) | detailed type of specimen | 0 | n/a | 1 |
| blood (whole) | http://purl.org/zonmw/covid19/10154 | 0 | n/a | 1 |
| blood specimen | specimen | 0 | n/a | 1 |
| body fluid sample | specimen | 0 | n/a | 1 |
| bone | detailed type of specimen | 0 | n/a | 1 |
| bone marrow aspirate | detailed type of specimen | 0 | n/a | 1 |
| breast milk | detailed type of specimen | 0 | n/a | 1 |
| bronchoalveolar lavage | detailed type of specimen | 0 | n/a | 1 |
| bronchoalveolar lavage fluid sample | specimen | 0 | n/a | 1 |
| buccal cells | detailed type of specimen | 0 | n/a | 1 |
| cells from fine needle aspirate | detailed type of specimen | 0 | n/a | 1 |
| cells from laser capture microdissected tissue | detailed type of specimen | 0 | n/a | 1 |
| cells from non blood specimen type (e.g. ascites, amniotic), non-viable | detailed type of specimen | 0 | n/a | 1 |
| cells from non blood specimen type (e.g. ascites, amniotic), viable | detailed type of specimen | 0 | n/a | 1 |
| cells from non-blood specimen type (e.g. dissociated tissue), non-viable | detailed type of specimen | 0 | n/a | 1 |
| cells from non-blood specimen type (e.g. dissociated tissue), viable | detailed type of specimen | 0 | n/a | 1 |
| centrifugation | quality management of pre-analytical data | 0 | n/a | 1 |
| centrifugation conditions | centrifugation information | 0 | n/a | 1 |
| cerebrospinal fluid | detailed type of specimen | 0 | n/a | 1 |
| cerebrospinal fluid sample | specimen | 0 | n/a | 1 |
| charity of philanthropic funding | funding type | 0 | n/a | 1 |
| closed to access | access condition | 0 | n/a | 1 |
| commerial resctriction | consent restriction | 0 | n/a | 1 |
| communication | http://purl.org/zonmw/generic/10013 | 0 | n/a | 1 |
| company department | organisation level | 0 | n/a | 1 |
| completed | collection status | 0 | n/a | 1 |
| concentration of molecular or cellular derivatives | quality control of biomaterials | 0 | n/a | 1 |
| cord blood | detailed type of specimen | 0 | n/a | 1 |
| cord blood | http://purl.org/zonmw/covid19/10154 | 0 | n/a | 1 |
| data access only | access condition | 0 | n/a | 1 |
| data accuracy | data quality | 0 | n/a | 1 |
| data analysis | http://purl.org/zonmw/generic/10013 | 0 | n/a | 1 |
| data completeness | data quality | 0 | n/a | 1 |
| data integration | http://purl.org/zonmw/generic/10013 | 0 | n/a | 1 |
| data plausibility | data quality | 0 | n/a | 1 |
| density-gradient-centrifugation-separated mononuclear cells, non viable | detailed type of specimen | 0 | n/a | 1 |
| density-gradient-centrifugation-separated mononuclear cells, viable | detailed type of specimen | 0 | n/a | 1 |
| dental pulp | detailed type of specimen | 0 | n/a | 1 |
| diagnostic phase | temporal scope | 0 | n/a | 1 |
| diagnostics | focus area | 0 | n/a | 1 |
| digital imaging | http://purl.org/zonmw/generic/10013 | 0 | n/a | 1 |
| disease area restriction | consent restriction | 0 | n/a | 1 |
| disease caused by insects | animal disease | 0 | n/a | 1 |
| disease caused by insects | plant disease | 0 | n/a | 1 |
| disease phase | temporal scope | 0 | n/a | 1 |
| disrupted tissue, non-viable | detailed type of specimen | 0 | n/a | 1 |
| dried whole blood (e.g. guthrie cards) | detailed type of specimen | 0 | n/a | 1 |
| dried whole blood (e.g. guthrie cards) | http://purl.org/zonmw/covid19/10154 | 0 | n/a | 1 |
| economic data | data | 0 | n/a | 1 |
| enriched (physicochemically) circulating tumor cells | detailed type of specimen | 0 | n/a | 1 |
| environmental data | data | 0 | n/a | 1 |
| environmental domain | domain | 0 | n/a | 1 |
| every five years | viability frequency | 0 | n/a | 1 |
| every two years | viability frequency | 0 | n/a | 1 |
| experimental data | data | 0 | n/a | 1 |
| export restriction | consent restriction | 0 | n/a | 1 |
| food specimen | isolation source | 0 | n/a | 1 |
| free-from-disease phase | temporal scope | 0 | n/a | 1 |
| fresh cells from non-blood specimen type | detailed type of specimen | 0 | n/a | 1 |
| fresh cells from non-blood specimen type (e.g. biopsy) | detailed type of specimen | 0 | n/a | 1 |
| fungal disease | animal disease | 0 | n/a | 1 |
| fungal disease | plant disease | 0 | n/a | 1 |
| genetic analysis restriction | consent restriction | 0 | n/a | 1 |
| hair | detailed type of specimen | 0 | n/a | 1 |
| human domain | domain | 0 | n/a | 1 |
| human genetic analysis restriction | consent restriction | 0 | n/a | 1 |
| human material | isolation source | 0 | n/a | 1 |
| in progress | collection status | 0 | n/a | 1 |
| infection prevention | focus area | 0 | n/a | 1 |
| infectious agent | population group | 0 | n/a | 1 |
| infectious agent having antimicrobial resistance | population group | 0 | n/a | 1 |
| integrity of nucleic acids | quality control of biomaterials | 0 | n/a | 1 |
| intervention | focus area | 0 | n/a | 1 |
| intervention phase | temporal scope | 0 | n/a | 1 |
| laboratory | organisation level | 0 | n/a | 1 |
| less frequently | viability frequency | 0 | n/a | 1 |
| microbiome | focus area | 0 | n/a | 1 |
| nails | detailed type of specimen | 0 | n/a | 1 |
| nasal washing | detailed type of specimen | 0 | n/a | 1 |
| national registries data | data | 0 | n/a | 1 |
| nematode disease | animal disease | 0 | n/a | 1 |
| nematode disease | plant disease | 0 | n/a | 1 |
| non-density-gradient-centrifugation-separated buffy coat, non-viable | detailed type of specimen | 0 | n/a | 1 |
| non-density-gradient-centrifugation-separated buffy coat, viable | detailed type of specimen | 0 | n/a | 1 |
| non-infectious disease | animal disease | 0 | n/a | 1 |
| non-infectious disease | plant disease | 0 | n/a | 1 |
| not started | collection status | 0 | n/a | 1 |
| once every year | viability frequency | 0 | n/a | 1 |
| open in response to specific calls | access condition | 0 | n/a | 1 |
| open only through collaboration | access condition | 0 | n/a | 1 |
| open to applicants | access condition | 0 | n/a | 1 |
| open to everyone | access condition | 0 | n/a | 1 |
| outbreak | focus area | 0 | n/a | 1 |
| parasite disease | animal disease | 0 | n/a | 1 |
| parasite disease | plant disease | 0 | n/a | 1 |
| phytoplasma disease | plant disease | 0 | n/a | 1 |
| placenta | detailed type of specimen | 0 | n/a | 1 |
| plant specimen | isolation source | 0 | n/a | 1 |
| plasma, double spun | detailed type of specimen | 0 | n/a | 1 |
| plasma, double spun | http://purl.org/zonmw/covid19/10157 | 0 | n/a | 1 |
| plasma, single spun | detailed type of specimen | 0 | n/a | 1 |
| plasma, single spun | http://purl.org/zonmw/covid19/10157 | 0 | n/a | 1 |
| pleural fluid | detailed type of specimen | 0 | n/a | 1 |
| post-centrifugation conditions | centrifugation information | 0 | n/a | 1 |
| pre-analytical data | data | 0 | n/a | 1 |
| pre-centrifugation conditions | centrifugation information | 0 | n/a | 1 |
| preparedness and response | focus area | 0 | n/a | 1 |
| prion disease | focus area | 0 | n/a | 1 |
| private funding | funding type | 0 | n/a | 1 |
| project specific restriction | consent restriction | 0 | n/a | 1 |
| protein | macromolecule | 0 | n/a | 1 |
| providing reference materials | http://purl.org/zonmw/generic/10013 | 0 | n/a | 1 |
| prudent use | focus area | 0 | n/a | 1 |
| public funding | funding type | 0 | n/a | 1 |
| purity of microbiological material | quality control of microbiological material | 0 | n/a | 1 |
| purity of nucleic acids | quality control of biomaterials | 0 | n/a | 1 |
| quality control | http://purl.org/zonmw/generic/10013 | 0 | n/a | 1 |
| quality data | data | 0 | n/a | 1 |
| red blood cells | detailed type of specimen | 0 | n/a | 1 |
| reference centre | organisation level | 0 | n/a | 1 |
| regulatory | http://purl.org/zonmw/generic/10013 | 0 | n/a | 1 |
| research group | organisation level | 0 | n/a | 1 |
| respiratory sample | specimen | 0 | n/a | 1 |
| saliva | detailed type of specimen | 0 | n/a | 1 |
| saliva | http://purl.org/zonmw/covid19/10158 | 0 | n/a | 1 |
| scope of use restriction | consent restriction | 0 | n/a | 1 |
| screening phase | temporal scope | 0 | n/a | 1 |
| semen | detailed type of specimen | 0 | n/a | 1 |
| semen | http://purl.org/zonmw/covid19/10159 | 0 | n/a | 1 |
| serum | detailed type of specimen | 0 | n/a | 1 |
| serum | http://purl.org/zonmw/covid19/10160 | 0 | n/a | 1 |
| skin swab | specimen | 0 | n/a | 1 |
| soil | environment | 0 | n/a | 1 |
| soil-waste | environment | 0 | n/a | 1 |
| solid tissue | detailed type of specimen | 0 | n/a | 1 |
| solution | isolation source | 0 | n/a | 1 |
| specific research project | organisation level | 0 | n/a | 1 |
| specimen from environment | isolation source | 0 | n/a | 1 |
| specimen from geinital system | specimen | 0 | n/a | 1 |
| specimen of unknown material | specimen | 0 | n/a | 1 |
| sputum | detailed type of specimen | 0 | n/a | 1 |
| sputum | http://purl.org/zonmw/covid19/10162 | 0 | n/a | 1 |
| stewardship | focus area | 0 | n/a | 1 |
| stool | detailed type of specimen | 0 | n/a | 1 |
| stool specimen | specimen | 0 | n/a | 1 |
| storage | quality management of pre-analytical data | 0 | n/a | 1 |
| storage format for long-term preservation | storage information | 0 | n/a | 1 |
| storage temperature for long-term preservation | storage information | 0 | n/a | 1 |
| subject by age | population group | 0 | n/a | 1 |
| subject by sex | population group | 0 | n/a | 1 |
| subject having antimicrobial treatment | population group | 0 | n/a | 1 |
| subject having other treatments | population group | 0 | n/a | 1 |
| subject having vaccination | population group | 0 | n/a | 1 |
| subject with a bacterial infection | population group | 0 | n/a | 1 |
| subject with a viral infection | population group | 0 | n/a | 1 |
| subject with an infection | population group | 0 | n/a | 1 |
| subject with an unknown infection | population group | 0 | n/a | 1 |
| subject with risk of bacterial infection | population group | 0 | n/a | 1 |
| subject with risk of infection | population group | 0 | n/a | 1 |
| subject with risk of viral infection | population group | 0 | n/a | 1 |
| surveillance | focus area | 0 | n/a | 1 |
| survey data | data | 0 | n/a | 1 |
| synovial fluid | detailed type of specimen | 0 | n/a | 1 |
| synovial fluid specimen | specimen | 0 | n/a | 1 |
| taxonomical data | data | 0 | n/a | 1 |
| tears | detailed type of specimen | 0 | n/a | 1 |
| tears | http://purl.org/zonmw/covid19/10163 | 0 | n/a | 1 |
| teeth | detailed type of specimen | 0 | n/a | 1 |
| therapeutics | focus area | 0 | n/a | 1 |
| three years or longer | time frame | 0 | n/a | 1 |
| training | http://purl.org/zonmw/generic/10013 | 0 | n/a | 1 |
| transmission | focus area | 0 | n/a | 1 |
| type of primary container | storage information | 0 | n/a | 1 |
| university faculty | organisation level | 0 | n/a | 1 |
| university hospital | organisation level | 0 | n/a | 1 |
| up to one month | time frame | 0 | n/a | 1 |
| up to one year | time frame | 0 | n/a | 1 |
| up to three years | time frame | 0 | n/a | 1 |
| urine specimen | specimen | 0 | n/a | 1 |
| urine, 24 h | detailed type of specimen | 0 | n/a | 1 |
| urine, 24 h | http://purl.org/zonmw/covid19/10165 | 0 | n/a | 1 |
| urine, first morning | detailed type of specimen | 0 | n/a | 1 |
| urine, first morning | http://purl.org/zonmw/covid19/10165 | 0 | n/a | 1 |
| urine, random | detailed type of specimen | 0 | n/a | 1 |
| urine, random | http://purl.org/zonmw/covid19/10165 | 0 | n/a | 1 |
| urine, timed | detailed type of specimen | 0 | n/a | 1 |
| urine, timed | http://purl.org/zonmw/covid19/10165 | 0 | n/a | 1 |
| vector-borne disease | focus area | 0 | n/a | 1 |
| viability of microbiological material | quality control of microbiological material | 0 | n/a | 1 |
| viral disease | animal disease | 0 | n/a | 1 |
| viral disease | plant disease | 0 | n/a | 1 |
| wastewater | environment | 0 | n/a | 1 |
| water | environment | 0 | n/a | 1 |
| zoonotic disease | focus area | 0 | n/a | 1 |

### Hollow categories (leaf classes near the top whose sibling categories have content): 23

- depth 1: **economic data** (under data)
- depth 1: **environmental data** (under data)
- depth 1: **experimental data** (under data)
- depth 1: **national registries data** (under data)
- depth 1: **pre-analytical data** (under data)
- depth 1: **quality data** (under data)
- depth 1: **survey data** (under data)
- depth 1: **taxonomical data** (under data)
- depth 2: **aquaculture** (under animal)
- depth 2: **companion animal** (under animal)
- depth 2: **insect** (under animal)
- depth 2: **poultry** (under animal)
- depth 2: **wildlife** (under animal)
- depth 2: **clinical records** (under health data)
- depth 2: **complete medical records** (under health data)
- depth 2: **data regarding antimicrobial resistance** (under health data)
- depth 2: **diagnostics usage data** (under health data)
- depth 2: **epidemiological data** (under health data)
- depth 2: **follow-up records** (under health data)
- depth 2: **monitoring data** (under health data)
- depth 2: **surveillance data** (under health data)
- depth 2: **treatment data** (under health data)
- depth 2: **patient ethnicity data** (under personal information data)

## Labels

- Missing labels: 53; duplicate labels: 0
- Casing: {'Sentence case': 183, 'Title Case': 1}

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
| Antibiotic | related | infectious agent having antimicrobial resistance | yes |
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

Candidate coverage 2/78 (2.6%) before manual adjudication. Tiers: {'exact': 1, 'core': 1, 'fuzzy': 0, 'related': 3, 'none': 73}.
Of the covered concepts, 2 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| blood_gas | 0 | 8 | 0.0% |
| demographic | 0 | 5 | 0.0% |
| hemodynamic | 0 | 5 | 0.0% |
| laboratory | 2 | 29 | 6.9% |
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
| Body Temperature | related | storage temperature for long-term preservation | yes |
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
| White Blood Cells | none |  |  |
| Red Blood Cells | exact | red blood cells | yes |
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
| Age | related | subject by age | yes |
| Sex | related | subject by sex | yes |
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

Candidate coverage 0/112 (0.0%) before manual adjudication. Tiers: {'exact': 0, 'core': 0, 'fuzzy': 0, 'related': 1, 'none': 111}.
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
| Antimicrobial therapy | related | subject having antimicrobial treatment | yes |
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
| Antibiotic | related | infectious agent having antimicrobial resistance | yes |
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

Candidate coverage 0/68 (0.0%) before manual adjudication. Tiers: {'exact': 0, 'core': 0, 'fuzzy': 0, 'related': 1, 'none': 67}.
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
| Antimicrobial therapy | related | subject having antimicrobial treatment | yes |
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

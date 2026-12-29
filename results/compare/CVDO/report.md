# Fitness-for-use audit: CVDO

## Metadata (FAIR- and OBO Foundry-oriented)

| Check | FAIR | OBO Foundry | Result | Value | Source |
|---|---|---|---|---|---|
| Is a usage license declared? | R1.1 | FP 001 Open | pass | http://creativecommons.org/licenses/by/4.0/ | KG-BioPortal onto_stats.yaml |
| Is a version declared? | F2/R1 | FP 004 Versioning | pass | 2024-05-17 | KG-BioPortal onto_stats.yaml |
| Is the release status production rather than alpha/beta? | R1 |  | unknown |  |  |
| Is there a publication describing the ontology? | R1.2 | FP 008 Documentation | unknown |  |  |
| Is there a homepage or repository? | F2 | FP 008 Documentation | unknown |  |  |
| Is a contact listed? | R1 | FP 011 Locus of authority | unknown |  |  |
| Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)? | F1 | FP 003 URI/Identifier space | fail | OBO: | computed |
| Has it been updated in the last 24 months? |  | FP 016 Maintenance | unknown |  | computed |

Passed 2 of 8 checks (5 could not be assessed from the input).

## Logical consistency (told-axiom check)

Not decided: KGX input does not carry the logical axioms. Use a DL reasoner (HermiT, ELK).

## Structure

- Classes: 905 (0 deprecated); subclass links: 740
- Roots: entity (2 children); has proper continuant part at all times (1 children); proper part of continuant at all times (1 children); specifically depends on at some time (1 children)
- Orphan classes (no parent, no child): 179
- Depth: max 16, mean 7.16, median 7.0
- Leaves: 491 (67.6%); mean children of non-leaf classes: 3.15
- Single-child classes: 99; classes with >25 children: 4
- Multi-parent classes: 18; cycles: 0
- Properties: 66; class-to-class relations beyond subclass: 805 (classes involved: 779)

Namespaces of classes:

- `OBO:`: 295
- `DOID:`: 293
- `FMA:`: 90
- `BFO:`: 50
- `OGMS:`: 12
- `N00bd1e4a221644819e3aeb0e6253fa46:`: 1
- `N021b88a23eb142ad9d3e38e7b21b7538:`: 1
- `N05673d9578644fe3b77c8c6c9dc2abf5:`: 1
- `N06a896fa2622447a98af6b7ac0ecd00c:`: 1
- `N07392f8e56754a4087a91d1b41db43e1:`: 1
- `N0c8bec5035244634b789e77798d13f4c:`: 1
- `N0efd407550f449b6865abaa9a7cf323c:`: 1
- `N1212ab013a67413e8dfe0360ca07bfc3:`: 1
- `N122c94d68e794f139786645bac233edd:`: 1
- `N142688ff10524ee8aeb46b2c8d0a3d6a:`: 1
- `N14aef20279024e519e72885a49ef69fc:`: 1
- `N16cc2f9c258b4a9eacb49f8af614f9f9:`: 1
- `N1851c39d12684b9695b4788c989b1e61:`: 1
- `N18cfbf99902b4482a273ed7893520ac9:`: 1
- `N1a0d9b25cd554df0ad443c9180224250:`: 1
- `N1ad9370f1602494e99fa082ff8b109b1:`: 1
- `N1ae8e7baea2d459a931d79d7deb6ee08:`: 1
- `N1b99abd16a78476f8b693c8ea3c345f1:`: 1
- `N1d8fc08dbc3d4ddbbe0cb6b8f5b5a58b:`: 1
- `N1e723c2dcd1645ad9219fd45c06e8238:`: 1
- `N1f4dcd44e6e04de3a49c35c58f8097b3:`: 1
- `N1fbd120462524cfca8c23e9079a58b9a:`: 1
- `N202daeb9bea74f86ac3dfd275e1190e9:`: 1
- `N2043079efea349a68be0048c645aae07:`: 1
- `N21650f3a64954cf597ed32c66d75b6e2:`: 1
- `N2353bac4cdbb48b3acd0779db42f2690:`: 1
- `N2d5f75f4e893480aafef6c296c70dfbf:`: 1
- `N2da376b5289f46ea80c259d507cb9083:`: 1
- `N2dea7cfe44894033b1c80fc8fd57e9b8:`: 1
- `N2ea49c83a16b486bb869d50e8554e4da:`: 1
- `N343d2cedd5924b298eda07c4060b90cd:`: 1
- `N35093995515d423eb3f5eb7b9e7cdcf9:`: 1
- `N36d475ccb0b74f9ea78351747a68a2a8:`: 1
- `N374bce8b32164599acbdb638f298e8e2:`: 1
- `N3756ea50c394472fbb83daed198aa7c3:`: 1
- `N383593592f8f47b4b04c5208ec9addb9:`: 1
- `N39bdce8a01d74c6485cc1cd3c12bbd7e:`: 1
- `N3a4930a19e6f4e5ab60cff3d5f8605e3:`: 1
- `N3b54a5bfa48d45a88e149b13cda83e09:`: 1
- `N3c950bba65f64e8889b594beea3d4f2c:`: 1
- `N3e4a804eb00244fba8f7033f61154a20:`: 1
- `N3ed49bf57f3a4a019b6344faf24ac0f3:`: 1
- `N3fbe9cd38a2a47b48eb5e40e07e52f50:`: 1
- `N47548e4eb7bc4d6f90af30c385b4a70e:`: 1
- `N4784bba1d81340448a344c491abe81d3:`: 1
- `N48b6ebf4a98f4ac7a55bd765a185bbc2:`: 1
- `N48c83968abf54111a9f17bad350dfe01:`: 1
- `N4aacb548c7a74f1b96e11cce89a73234:`: 1
- `N4ab92aa69c204b43a6f33625d244f675:`: 1
- `N4b7c7cb5e93c431d9fcdd540e7f45cc9:`: 1
- `N4fd67983344f4c1aa8709853f526ea90:`: 1
- `N5005036aae334860bf4fbe674cbb27b3:`: 1
- `N5098d173be724f3588da9a295b8421bd:`: 1
- `N54bf9d317fde4599b17bdc221ac409b8:`: 1
- `N56dbfc8a0efe49e7a7772ccbab4d6864:`: 1
- `N581800e398494e14b4cd754abe22e472:`: 1
- `N581ab5f1ab794cc7827a843418239a8d:`: 1
- `N58b7c311f0ca43d4bacafe6b1141e590:`: 1
- `N5adf1ccefa794b078fd93eaf3b2dd859:`: 1
- `N5b404755932144908e368ede574f7c66:`: 1
- `N5c52627836ba4b3d8f002066f5a9b3f2:`: 1
- `N5c68a20de80348839106a661547bd176:`: 1
- `N5c8951ae8c024aaf8eeb0da77293a773:`: 1
- `N5e435ff3e3c043d4af01e6c92b9b3768:`: 1
- `N5e560d9e84414879b38711cb68dbb77e:`: 1
- `N5e79392e408f4bf880822de79edd82f7:`: 1
- `N5edba3a53f364ef4883333413c48584e:`: 1
- `N5ee00f67fb5c45b2b847364ab79aa126:`: 1
- `N5ee66bc7bf6c408591ab20fd57275394:`: 1
- `N5ff759d6d3a24123b28f6c52915f565c:`: 1
- `N60caff236ed64655937c429fa76bf9c6:`: 1
- `N61e4ab97830b4c7b9e44a7722177a81d:`: 1
- `N62717c44f17e4dffa9371a17b7e768ff:`: 1
- `N689f56009e7a4d3f8d6310331ad5666d:`: 1
- `N6bf22f0fac894afb871b32f6a25e57b4:`: 1
- `N6c0142c62d284a279e4c60f014b96c6c:`: 1
- `N6d38b977b09a479fb817504193b5d77c:`: 1
- `N6d7842cbe56a4d1c8a204b5e88d5ddff:`: 1
- `N714e3b5ff1144d6dbdb381ea1d69e957:`: 1
- `N7276b205259b4d0fbdf38455fa2da725:`: 1
- `N72baff26c09045308f9098c814455158:`: 1
- `N73db73c234e6460995c8b73910631b21:`: 1
- `N76b59cd02ebe483097f1b391c1a6c980:`: 1
- `N76f7d1383a1947d2b4cf30c7dc3d7f58:`: 1
- `N7a53a4aa55524ec681e8e36559eb10ef:`: 1
- `N7a92bf1d3af5470bb787f88f91788202:`: 1
- `N7bfb17ce29774096ac1188b02d7d2c41:`: 1
- `N7c31c846e60b4a0eb79f64b79ff8ed64:`: 1
- `N7d1fd488baa543c8a5df980fe86a5ba2:`: 1
- `N7d886c311ca34c3ba4d7a2ca0ecd16ed:`: 1
- `N7e85aa381af04e8a986b0d8b1187cd6a:`: 1
- `N80d57b3ae9224d0dbcb2496c1cbd75b9:`: 1
- `N813ceae9508f4254a3623ce3de1ce30f:`: 1
- `N82792ac21ae0440281db00db39a09ce2:`: 1
- `N82c5e1f7a1784922915baf1d0ce7f1c4:`: 1
- `N851aa3bd12c64bf98d64d735dba2a66f:`: 1
- `N85af9e965eee466b95883c9a913f49d4:`: 1
- `N872c58e8511a44b491e5c80a2e82a77d:`: 1
- `N87699f23051f4806b43d37e2bef36202:`: 1
- `N88a9f8dd0ba141c884a0636aeb5bfc60:`: 1
- `N88d0b8829eb844858866bcc596aa9cc4:`: 1
- `N8d4b15ee4b164c97b1b3b9f127314994:`: 1
- `N8dd5e62bf9734ce883900df21691655b:`: 1
- `N8f12e5e785f94787b54860ad053db16e:`: 1
- `N8f57c11d89f142a499c8899967c001ab:`: 1
- `N951e01826bcb4b7782c640188f09ba5e:`: 1
- `N97beb80e0cd04e85bd45449f014458ff:`: 1
- `N97c438830b21406c9606ef7eabf32fc8:`: 1
- `N989fb18b22e04a6fad8060f802f84825:`: 1
- `N98ebcb9f24574f63a3feb77aaffaae12:`: 1
- `N9a240bd6a0014e198c4a95a91bc97cf1:`: 1
- `N9bc0e08edbe6463b9d4d00a88dfd9587:`: 1
- `N9c9db02fd8c24eeb97ef6b2e3eec6506:`: 1
- `Na07b06276e334500b972940649c0a6b7:`: 1
- `Na1edc35cab8c479d9dd438ea21d98ce4:`: 1
- `Na2597b762ac7443a9fd38ef89fdd2e09:`: 1
- `Na5b09208c6494f2884eb5733fb4f7bae:`: 1
- `Na6171f9a6a964bb2b72d512a98ffcd9c:`: 1
- `Na8a6e0f6ad2544a893612e539c6427bd:`: 1
- `Naabdc0a5d952484b896ead21b11c7741:`: 1
- `Nab2979df02a543e58c5ff3694cefc79e:`: 1
- `Naeadfb2bbf594a70b3b1242b01f3d88f:`: 1
- `Nb32f45ebc922470eba61952e061316d8:`: 1
- `Nb33076936c5c409f99679b587755b63b:`: 1
- `Nb4b644b8d26744768c9ed982a4dcc4e7:`: 1
- `Nb590d3d08afa4a1fb1522a00f3020eb0:`: 1
- `Nb59a94658bdf4826988532e8fb486588:`: 1
- `Nb756df18bf4c498099ea64484fe6c27c:`: 1
- `Nb82ba4fe82bd4ca4b2713bbb0e874a82:`: 1
- `Nb8ac25f8d8cf41c6952b8b96528ca6fd:`: 1
- `Nba0a8d199ede4d059a318346abdaa53a:`: 1
- `Nbaf27791110645e5a22c8bd434353188:`: 1
- `Nbc2fac5bea194f04947ef1a772fdbb02:`: 1
- `Nbcf86ed8832a47bba6a520e1b8ac70ed:`: 1
- `Nbf3385f28b99439d8427b06e61a56011:`: 1
- `Nbf455876b14d461aae0c8702d8365c25:`: 1
- `Nc3848ea42bd344d6901801b4a8f1f4a6:`: 1
- `Nc6ff8ba6837c439abf25e2d9f6ef5b49:`: 1
- `Ncefba13761bf4ad596fa0270373bab2a:`: 1
- `Ncfdaaa941e854410a71cc56d4f39c628:`: 1
- `Nd0b6769a725244ff975788c6b4af173c:`: 1
- `Nd57faf0f45a64cd8865a2992bde079b8:`: 1
- `Nd714d5de9704494b850f684736fc2633:`: 1
- `Nda6f48b704cf46d7a0495a4773930f86:`: 1
- `Ndbf4dacc8a6c4d0e914cc713ed8f6ed4:`: 1
- `Ndd2f5660116249fc9cee1bdad3061383:`: 1
- `Ndd981c2a97df476ab646308603eb5b31:`: 1
- `Ne052bced27ad479dbb5a35dbdfb94467:`: 1
- `Ne128dbf97a6e4c2697220b4462f22328:`: 1
- `Ned05553ca68349f981b6e69c3d32488f:`: 1
- `Nf2a38f8c3f0145e3b234f703e945f593:`: 1
- `Nf2d7db008d194ea58a3fe22a3259c851:`: 1
- `Nf3877af067364d8da4f8e450da9feaa3:`: 1
- `Nf47056c545934464a509d9094472411f:`: 1
- `Nf476064f963d47b8a836aaa7ae04794b:`: 1
- `Nf4867b623e934c4ea1c01aa6f10697c1:`: 1
- `Nf593c8c346ac4921b9b61c7694bbe668:`: 1
- `Nf5f27c619e144d4b8b400171ccdc6030:`: 1
- `Nf978b767d9684e7383d575d7b7617617:`: 1
- `Nfc8519d2f37541b8b384733505ab09ed:`: 1
- `Nfd16a086129a4735be16f1057c3904a3:`: 1
- `Nfd36bfd72b62425fa28cd8147293e7d1:`: 1
- `Nfe2451b9384347738409972ddc5891fb:`: 1
- `Nfffecc8424f543c5aa6be7b08695d9f6:`: 1
- `OBO:doid#`: 1

### Top-level branches

| Branch | Under | Descendants | Leaf share | Max depth |
|---|---|---|---|---|
| continuant | entity | 497 | 65.6% | 16 |
| occurrent | entity | 220 | 73.6% | 11 |
| has member part at all times | has proper continuant part at all times | 0 | n/a | 1 |
| member part of at all times | proper part of continuant at all times | 0 | n/a | 1 |
| specifically depends on at all times | specifically depends on at some time | 0 | n/a | 1 |

### Hollow categories (leaf classes near the top whose sibling categories have content): 6

- depth 2: **generically dependent continuant** (under continuant)
- depth 2: **process boundary** (under occurrent)
- depth 2: **spatiotemporal region** (under occurrent)
- depth 3: **etiological process** (under process)
- depth 3: **history** (under process)
- depth 3: **process profile** (under process)

## Labels

- Missing labels: 168; duplicate labels: 1
- Casing: {'Sentence case': 656, 'mixed': 3}
- Duplicate examples: [['left bundle branch block (process)', 'left bundle branch block (process)']]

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
| Cardiac output monitoring | related | impaired cardiac output | yes |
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

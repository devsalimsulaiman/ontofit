# Fitness-for-use audit: ACVD_ONTOLOGY

## Metadata (FAIR- and OBO Foundry-oriented)

| Check | FAIR | OBO Foundry | Result | Value | Source |
|---|---|---|---|---|---|
| Is a usage license declared? | R1.1 | FP 001 Open | fail |  | KG-BioPortal onto_stats.yaml |
| Is a version declared? | F2/R1 | FP 004 Versioning | pass | 2.0 | KG-BioPortal onto_stats.yaml |
| Is the release status production rather than alpha/beta? | R1 |  | unknown |  |  |
| Is there a publication describing the ontology? | R1.2 | FP 008 Documentation | unknown |  |  |
| Is there a homepage or repository? | F2 | FP 008 Documentation | unknown |  |  |
| Is a contact listed? | R1 | FP 011 Locus of authority | unknown |  |  |
| Do native IRIs use a persistent resolvable namespace (e.g. PURL/w3id)? | F1 | FP 003 URI/Identifier space | fail | http://www.ustb.edu.cn/thesauri/tocr/v1/data# | computed |
| Has it been updated in the last 24 months? |  | FP 016 Maintenance | unknown |  | computed |

Passed 1 of 8 checks (5 could not be assessed from the input).

## Logical consistency (told-axiom check)

Not decided: KGX input does not carry the logical axioms. Use a DL reasoner (HermiT, ELK).

## Structure

- Classes: 1736 (0 deprecated); subclass links: 1911
- Roots: 合并症 (3 children); Treatment (2 children); 诊断 (5 children); Complication (13 children); 危险因素 (2 children); 预防 (2 children); 发病机制 (2 children); Classification of atherosclerotic cerebrovascular diseases (4 children); 临床表现 (13 children); Rehabilitation (4 children)
- Orphan classes (no parent, no child): 17
- Depth: max 10, mean 3.77, median 4
- Leaves: 1341 (78.0%); mean children of non-leaf classes: 5.06
- Single-child classes: 81; classes with >25 children: 3
- Multi-parent classes: 130; cycles: 0
- Properties: 0; class-to-class relations beyond subclass: 0 (classes involved: 0)

Namespaces of classes:

- `http://www.ustb.edu.cn/thesauri/tocr/v1/data#`: 1736

### Top-level branches

| Branch | Under | Descendants | Leaf share | Max depth |
|---|---|---|---|---|
| Biomarkers in the diagnosis of Atherosclerotic Cerebrovascular Disease | 诊断 | 202 | 82.7% | 6 |
| Evaluation of Atherosclerotic Cerebrovascular Disease | 诊断 | 198 | 91.4% | 7 |
| Thalamic infarction syndrome | 临床表现 | 163 | 74.2% | 8 |
| 动脉粥样硬化性脑血管病的治疗 | Treatment | 126 | 71.4% | 7 |
| 脑干梗死综合征 | 临床表现 | 125 | 64.8% | 7 |
| Mechanisms of atherosclerotic cerebrovascular disease | 发病机制 | 117 | 68.4% | 10 |
| 动脉粥样硬化性脑血管病的病理生理学 | 发病机制 | 100 | 72.0% | 7 |
| 小脑梗死综合征 | 临床表现 | 91 | 69.2% | 7 |
| 康复类型 | Rehabilitation | 88 | 85.2% | 5 |
| 大脑后动脉梗死综合征 | 临床表现 | 86 | 77.9% | 7 |
| Primary prevention of atherosclerotic cerebrovascular disease | 预防 | 79 | 78.5% | 7 |
| rehabilitation assessment | Rehabilitation | 74 | 83.8% | 5 |
| Vertebrobasilar infarction syndrome | 临床表现 | 72 | 75.0% | 7 |
| 可改变的风险因素 | 危险因素 | 70 | 77.1% | 8 |
| Basilar artery infarction syndrome | 临床表现 | 66 | 72.7% | 6 |
| 大脑中动脉梗死综合征 | 临床表现 | 58 | 81.0% | 7 |
| 不可改变的风险因素 | 危险因素 | 53 | 83.0% | 7 |
| 康复管理 | Rehabilitation | 49 | 89.8% | 4 |
| 动脉粥样硬化性脑血管病二级预防 | 预防 | 47 | 78.7% | 5 |
| Lacunar stroke syndrome | 临床表现 | 41 | 75.6% | 7 |
| Neuroanatomy | 诊断 | 34 | 76.5% | 6 |
| Hemispheric infarction syndrome | 临床表现 | 32 | 87.5% | 4 |
| 卒中前合并症 | 合并症 | 32 | 65.6% | 8 |
| 鉴别诊断 | 诊断 | 28 | 82.1% | 5 |
| Nerve pathway | 诊断 | 24 | 95.8% | 3 |
| 一般疗法 | Treatment | 21 | 71.4% | 4 |
| Internal carotid artery infarction syndrome | 临床表现 | 18 | 77.8% | 5 |
| 大脑前动脉梗死综合征 | 临床表现 | 15 | 100.0% | 4 |
| 脉络膜前动脉梗死综合征 | 临床表现 | 9 | 88.9% | 6 |
| rehabilitation equipment | Rehabilitation | 8 | 75.0% | 3 |
| 共病措施 | 合并症 | 8 | 100.0% | 3 |
| 卒中后合并症 | 合并症 | 7 | 100.0% | 2 |
| Dysphagia | Complication | 4 | 100.0% | 5 |
| Watershed infarction syndrome | 临床表现 | 4 | 100.0% | 2 |
| Cerebral hernia | Complication | 0 | n/a | 1 |
| Chinese Ischemic Stroke Subclassification | Classification of atherosclerotic cerebrovascular diseases | 0 | n/a | 1 |
| Decubitus | Complication | 0 | n/a | 1 |
| Epileptic seizure | Complication | 0 | n/a | 3 |
| Hemorrhagic transformation | Complication | 0 | n/a | 1 |
| Pulmonary embolism | Complication | 0 | n/a | 1 |
| Subtypes of Ischemic Stroke Classification System | Classification of atherosclerotic cerebrovascular diseases | 0 | n/a | 1 |
| Trial of ORG 10172 in acute stroke treatment | Classification of atherosclerotic cerebrovascular diseases | 0 | n/a | 3 |
| 出血性卒中 | Complication | 0 | n/a | 1 |
| 心肌梗死 | Complication | 0 | n/a | 1 |
| 心脏骤停 | Complication | 0 | n/a | 3 |
| 泌尿系感染 | Complication | 0 | n/a | 1 |
| 消化道出血 | Complication | 0 | n/a | 1 |
| 深静脉血栓形成 | Complication | 0 | n/a | 9 |
| 缺血性卒中病因分类系统 | Classification of atherosclerotic cerebrovascular diseases | 0 | n/a | 3 |
| 肺炎 | Complication | 0 | n/a | 1 |

### Hollow categories (leaf classes near the top whose sibling categories have content): 432

- depth 1: **Cerebral hernia** (under Complication)
- depth 1: **Decubitus** (under Complication)
- depth 1: **Hemorrhagic transformation** (under Complication)
- depth 1: **Pulmonary embolism** (under Complication)
- depth 1: **出血性卒中** (under Complication)
- depth 1: **心肌梗死** (under Complication)
- depth 1: **泌尿系感染** (under Complication)
- depth 1: **消化道出血** (under Complication)
- depth 1: **肺炎** (under Complication)
- depth 2: **Collier's sign** (under Basilar artery infarction syndrome)
- depth 2: **假性发作伴强直性痉挛** (under Basilar artery infarction syndrome)
- depth 2: **反向偏斜** (under Basilar artery infarction syndrome)
- depth 2: **偏身感觉减退** (under Basilar artery infarction syndrome, 大脑中动脉梗死综合征)
- depth 2: **Electrophysiological biomarkers of stroke** (under Biomarkers in the diagnosis of Atherosclerotic Cerebrovascular Disease)
- depth 2: **Histological biomarkers of stroke** (under Biomarkers in the diagnosis of Atherosclerotic Cerebrovascular Disease)
- depth 2: **Physical biomarkers of stroke** (under Biomarkers in the diagnosis of Atherosclerotic Cerebrovascular Disease)
- depth 2: **Telemedicine** (under Evaluation of Atherosclerotic Cerebrovascular Disease)
- depth 2: **动脉粥样硬化性脑血管病小组** (under Evaluation of Atherosclerotic Cerebrovascular Disease)
- depth 2: **远程卒中医疗** (under Evaluation of Atherosclerotic Cerebrovascular Disease)
- depth 2: **Bilateral weakness** (under Hemispheric infarction syndrome)
- depth 2: **Cortical blindness syndrome** (under Hemispheric infarction syndrome)
- depth 2: **Cortical deafness** (under Hemispheric infarction syndrome)
- depth 2: **Epilepsy** (under Hemispheric infarction syndrome)
- depth 2: **Hemianacusia** (under Hemispheric infarction syndrome)
- depth 2: **Post stroke depression** (under Hemispheric infarction syndrome)
- depth 2: **听觉失认** (under Hemispheric infarction syndrome)
- depth 2: **少动症** (under Hemispheric infarction syndrome)
- depth 2: **震颤性轻偏瘫** (under Hemispheric infarction syndrome, Lacunar stroke syndrome)
- depth 2: **Post stroke dementia** (under Hemispheric infarction syndrome, Lacunar stroke syndrome, 大脑后动脉梗死综合征)
- depth 2: **Alexia without agraphia syndrome** (under Hemispheric infarction syndrome, 大脑后动脉梗死综合征)
- depth 2: **Cheyne-Stokes respiration** (under Hemispheric infarction syndrome, 脉络膜前动脉梗死综合征)
- depth 2: **Amaurosis fugax** (under Internal carotid artery infarction syndrome)
- depth 2: **下肢无力** (under Internal carotid artery infarction syndrome)
- depth 2: **肢体抖动性短暂性脑缺血发作** (under Internal carotid artery infarction syndrome)
- depth 2: **Capsular warning syndrome** (under Lacunar stroke syndrome)
- depth 2: **Dysarthria clumsy hand syndrome** (under Lacunar stroke syndrome)
- depth 2: **Homolateral ataxia** (under Lacunar stroke syndrome)
- depth 2: **Isolated monoparesis** (under Lacunar stroke syndrome)
- depth 2: **孤立性共济失调** (under Lacunar stroke syndrome)
- depth 2: **孤立性构音障碍** (under Lacunar stroke syndrome)
- depth 2: **纯运动性轻偏瘫** (under Lacunar stroke syndrome, 大脑中动脉梗死综合征, 脉络膜前动脉梗死综合征)
- depth 2: **Notch信号通路** (under Nerve pathway)
- depth 2: **Toll样受体信号通路** (under Nerve pathway)
- depth 2: **brain-derived neurotrophic factor signaling pathway** (under Nerve pathway)
- depth 2: **c-jun N端激酶MAPK信号通路** (under Nerve pathway)
- depth 2: **endoplasmic reticulum stress - the unfolded protein response pathway** (under Nerve pathway)
- depth 2: **homocysteine metabolic pathway** (under Nerve pathway)
- depth 2: **immune response pathway** (under Nerve pathway)
- depth 2: **inflammatory response pathway** (under Nerve pathway)
- depth 2: **lipid metabolic pathway** (under Nerve pathway)
- depth 2: **mTOR signaling pathway** (under Nerve pathway)
- depth 2: **nuclear factor kappa B signaling pathway** (under Nerve pathway)
- depth 2: **nuclear factor, erythroid 2 like 2 signaling pathway** (under Nerve pathway)
- depth 2: **p38MAPK信号通路** (under Nerve pathway)
- depth 2: **retinoic acid signaling pathway** (under Nerve pathway)
- depth 2: **丝裂原活化蛋白激酶信号通路** (under Nerve pathway)
- depth 2: **坏死途径** (under Nerve pathway)
- depth 2: **氧化应激通路** (under Nerve pathway)
- depth 2: **磷脂酰肌醇3-激酶-蛋白激酶B信号通路** (under Nerve pathway)
- depth 2: **血管生成素信号通路** (under Nerve pathway)
- depth 2: **趋化因子( C-C基序)配体2信号通路** (under Nerve pathway)
- depth 2: **酪氨酸蛋白激酶/信号转导子和转录激活子信号通路** (under Nerve pathway)
- depth 2: **Risk factor reduction** (under Primary prevention of atherosclerotic cerebrovascular disease)
- depth 2: **Self monitoring of blood pressure** (under Primary prevention of atherosclerotic cerebrovascular disease)
- depth 2: **睡眠呼吸暂停筛查** (under Primary prevention of atherosclerotic cerebrovascular disease)
- depth 2: **过度警觉** (under Thalamic infarction syndrome)
- depth 2: **Acute unilateral deafness** (under Vertebrobasilar infarction syndrome)
- depth 2: **Anisocoria** (under Vertebrobasilar infarction syndrome)
- depth 2: **Confusion** (under Vertebrobasilar infarction syndrome)
- depth 2: **Somnolence** (under Vertebrobasilar infarction syndrome)
- depth 2: **共轭凝视轻瘫** (under Vertebrobasilar infarction syndrome)
- depth 2: **眼倾斜反应** (under Vertebrobasilar infarction syndrome)
- depth 2: **Evaluation of complications** (under rehabilitation assessment)
- depth 2: **动脉粥样硬化性脑血管病危险因素评价** (under rehabilitation assessment)
- depth 2: **深静脉血栓形成风险评价** (under rehabilitation assessment)
- depth 2: **Durable Medical Devices** (under rehabilitation equipment)
- depth 2: **Robotic and Electromechanics-Assisted Training Devices** (under rehabilitation equipment)
- depth 2: **Wheelchairs** (under rehabilitation equipment)
- depth 2: **ABCs** (under 一般疗法)
- depth 2: **Cardiac Monitoring** (under 一般疗法)
- depth 2: **Treatment of pain and anxiety** (under 一般疗法)
- depth 2: **温度控制** (under 一般疗法)
- depth 2: **Age factor** (under 不可改变的风险因素)
- depth 2: **Gender** (under 不可改变的风险因素)
- depth 2: **Geographic area** (under 不可改变的风险因素)
- depth 2: **低体重儿** (under 不可改变的风险因素)
- depth 2: **卒中家族史** (under 不可改变的风险因素)
- depth 2: **种族** (under 不可改变的风险因素)
- depth 2: **Measurement of body mass index** (under 动脉粥样硬化性脑血管病二级预防)
- depth 2: **Nutritional counseling** (under 动脉粥样硬化性脑血管病二级预防)
- depth 2: **颈内血管重建术** (under 动脉粥样硬化性脑血管病二级预防)
- depth 2: **颈动脉内膜剥脱术** (under 动脉粥样硬化性脑血管病二级预防, 动脉粥样硬化性脑血管病的治疗)
- depth 2: **Angiogenesis** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **Elevation of intracellular Ca 2 pluse level** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **Gene expression** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **Glutamate excitotoxicity** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **Mitochondrial cytopathy** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **disruption of Brain blood barrier** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **σ受体激活** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **离子梯度损失** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **细胞毒性水肿** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **血管源性水肿** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **谷氨酸与N-甲基-D-天冬氨酸受体结合** (under 动脉粥样硬化性脑血管病的病理生理学)
- depth 2: **Low hemoglobin level** (under 卒中前合并症)
- depth 2: **malnutrition** (under 卒中前合并症)
- depth 2: **既往卒中** (under 卒中前合并症)
- depth 2: **Endothelial dysfunction** (under 可改变的风险因素)
- depth 2: **Estrogen replacement therapy** (under 可改变的风险因素)
- depth 2: **Hyperuricemia** (under 可改变的风险因素)
- depth 2: **Hypoxemia** (under 可改变的风险因素)
- depth 2: **Obstructive sleep apnea** (under 可改变的风险因素)
- depth 2: **Oral contraceptive pill** (under 可改变的风险因素)
- depth 2: **Sedentary lifestyle** (under 可改变的风险因素)
- depth 2: **heavy drinking** (under 可改变的风险因素)
- depth 2: **吸烟** (under 可改变的风险因素)
- depth 2: **慢性肾病** (under 可改变的风险因素)
- depth 2: **短暂性脑缺血发作史** (under 可改变的风险因素)
- depth 2: **颈动脉狭窄** (under 可改变的风险因素)
- depth 2: **鼾症** (under 可改变的风险因素)
- depth 2: **Anosodiaphoria** (under 大脑中动脉梗死综合征)
- depth 2: **Asomatognosia** (under 大脑中动脉梗死综合征)
- depth 2: **Broca失语** (under 大脑中动脉梗死综合征)
- depth 2: **Ipsilateral conjugate gaze palsy** (under 大脑中动脉梗死综合征)
- depth 2: **Wernicke失语** (under 大脑中动脉梗死综合征)
- depth 2: **单侧肢体无力** (under 大脑中动脉梗死综合征)
- depth 2: **失用** (under 大脑中动脉梗死综合征)
- depth 2: **失读症伴失写** (under 大脑中动脉梗死综合征)
- depth 2: **疾病失认症** (under 大脑中动脉梗死综合征)
- depth 2: **观念运动性失用** (under 大脑中动脉梗死综合征)
- depth 2: **面臂轻瘫** (under 大脑中动脉梗死综合征)
- depth 2: **Head deviation** (under 大脑中动脉梗死综合征, 大脑前动脉梗死综合征)
- depth 2: **眼球同向偏视** (under 大脑中动脉梗死综合征, 大脑前动脉梗死综合征)
- depth 2: **失音症** (under 大脑中动脉梗死综合征, 大脑后动脉梗死综合征)
- depth 2: **急性躁狂性谵妄** (under 大脑中动脉梗死综合征, 大脑后动脉梗死综合征)
- depth 2: **Hemineglect** (under 大脑中动脉梗死综合征, 脉络膜前动脉梗死综合征)
- depth 2: **Contralateral visual field neglect** (under 大脑后动脉梗死综合征)
- depth 2: **Palinopsia** (under 大脑后动脉梗死综合征)
- depth 2: **Spatial disorientation** (under 大脑后动脉梗死综合征)
- depth 2: **Visual agnosia** (under 大脑后动脉梗死综合征)
- depth 2: **健忘症** (under 大脑后动脉梗死综合征)
- depth 2: **同侧动眼神经麻痹** (under 大脑后动脉梗死综合征)
- depth 2: **视物变形** (under 大脑后动脉梗死综合征)
- depth 2: **面容失认** (under 大脑后动脉梗死综合征)
- depth 2: **麻木** (under 大脑后动脉梗死综合征)
- depth 2: **Asterixis** (under 小脑梗死综合征)
- depth 2: **公共健康教育** (under 康复管理)
- depth 2: **Rehabilitation of dysuria** (under 康复类型)
- depth 2: **Rehabilitation of emotional disorders** (under 康复类型)
- depth 2: **Upper quadrantanopsia without cognitive impairment** (under 脉络膜前动脉梗死综合征)
- depth 2: **hemihypoesthesia without cognitive impairment** (under 脉络膜前动脉梗死综合征)
- depth 2: **结构性失用** (under 脉络膜前动脉梗死综合征)
- depth 3: **decompressive craniectomy** (under Antiedema Therapy)
- depth 3: **Hypothermia** (under Antiedema Therapy, 神经保护治疗)
- depth 3: **Niacin** (under Antihyperlipidemic agents)
- depth 3: **依替米贝** (under Antihyperlipidemic agents)
- depth 3: **beta blockers** (under Antihypertensive drugs therapy)
- depth 3: **α受体阻滞剂** (under Antihypertensive drugs therapy)
- depth 3: **噻嗪类利尿药** (under Antihypertensive drugs therapy)
- depth 3: **钙离子拮抗剂** (under Antihypertensive drugs therapy)
- depth 3: **意识清晰** (under Basilar artery infarction syndrome, Internal carotid artery infarction syndrome, Vertebrobasilar infarction syndrome, 大脑后动脉梗死综合征, 旁动脉梗死症状)
- depth 3: **视觉障碍** (under Basilar artery infarction syndrome, Tuberothalamic artery infarction symptom)
- depth 3: **Unilateral deafness** (under Basilar artery infarction syndrome, 小脑前下动脉梗死症状)
- depth 3: **Trial of ORG 10172 in acute stroke treatment** (under Classification of atherosclerotic cerebrovascular diseases, Scales)
- depth 3: **缺血性卒中病因分类系统** (under Classification of atherosclerotic cerebrovascular diseases, Scales)
- depth 3: **Epileptic seizure** (under Complication, Hemispheric infarction syndrome, Internal carotid artery infarction syndrome, mimics)
- depth 3: **心脏骤停** (under Complication, 低灌注/栓子清除率下降)
- depth 3: **Aerodynamics check** (under Diagnostic evaluation)
- depth 3: **Cold massage induced swallowing test** (under Diagnostic evaluation)
- depth 3: **Fiber optic endoscopy swallowing assessment** (under Diagnostic evaluation)
- depth 3: **Hyperviscosity** (under Diagnostic evaluation)
- depth 3: **Neurological tests** (under Diagnostic evaluation)
- depth 3: **Water swallow Test** (under Diagnostic evaluation)
- depth 3: **electromyogram** (under Diagnostic evaluation)
- depth 3: **swallowing examination** (under Diagnostic evaluation)
- depth 3: **光纤维腭咽喉内镜** (under Diagnostic evaluation)
- depth 3: **反复唾液吞咽检查** (under Diagnostic evaluation)
- depth 3: **数字成像检查** (under Diagnostic evaluation)
- depth 3: **查体** (under Diagnostic evaluation)
- depth 3: **电视透视下吞咽能力检查** (under Diagnostic evaluation)
- depth 3: **等速拍击试验** (under Diagnostic evaluation)
- depth 3: **进食试验** (under Diagnostic evaluation)
- depth 3: **颈动脉内膜增厚** (under Diagnostic evaluation)
- depth 3: **频谱分析** (under Diagnostic evaluation)
- depth 3: **骨密度测定** (under Diagnostic evaluation)
- depth 3: **血管成形术** (under Endovascular Interventions, 动脉粥样硬化性脑血管病二级预防)
- depth 3: **一氧化氮合成** (under Free radical synthesis)
- depth 3: **Akathisia** (under Lacunar stroke syndrome, Midbrain infarction symptom, Subthalamus nucleus infarction symptom)
- depth 3: **单侧抽搐** (under Lacunar stroke syndrome, Subthalamus nucleus infarction symptom, 大脑后动脉梗死综合征)
- depth 3: **Pure sensory stroke** (under Lacunar stroke syndrome, Thalamogeniculate artery infarction symptom)
- depth 3: **Sensorimotor stroke** (under Lacunar stroke syndrome, Thalamogeniculate artery infarction symptom)
- depth 3: **面瘫** (under Lacunar stroke syndrome, 小脑前下动脉梗死症状, 运动障碍)
- depth 3: **Microalbuminuria** (under Metabolic disease)
- depth 3: **代谢综合征** (under Metabolic disease)
- depth 3: **糖尿病前期** (under Metabolic disease)
- depth 3: **糖耐量异常** (under Metabolic disease)
- depth 3: **胰岛素抵抗** (under Metabolic disease)
- depth 3: **高胰岛素血症** (under Metabolic disease)
- depth 3: **高血糖** (under Metabolic disease, 卒中前合并症)
- depth 3: **血管性帕金森综合征** (under Midbrain infarction symptom)
- depth 3: **Perfusion weighted magnetic resonance imaging** (under Neuroimaging biomarkers of stroke)
- depth 3: **常规磁共振成像** (under Neuroimaging biomarkers of stroke)
- depth 3: **质子磁共振波谱图像** (under Neuroimaging biomarkers of stroke)
- depth 3: **Optokinetic nystagmus** (under Posterior Choroidal artery infarction symptom)
- depth 3: **复杂运动过度** (under Posterior Choroidal artery infarction symptom)
- depth 3: **对侧偏侧感觉障碍伴轻偏瘫** (under Posterior Choroidal artery infarction symptom)
- depth 3: **水平扇形偏盲** (under Posterior Choroidal artery infarction symptom)
- depth 3: **经皮质性失语** (under Posterior Choroidal artery infarction symptom)
- depth 3: **Homonymous quadrantanopsia** (under Posterior Choroidal artery infarction symptom, 大脑中动脉梗死综合征, 大脑后动脉梗死综合征)
- depth 3: **Ipsilateral facial pain** (under Posterior inferior cerebellar artery infarction symptom)
- depth 3: **Ipsilateral lateropulsion** (under Posterior inferior cerebellar artery infarction symptom)
- depth 3: **Palatal weakness** (under Posterior inferior cerebellar artery infarction symptom)
- depth 3: **四肢和躯干的热性痛觉缺失** (under Posterior inferior cerebellar artery infarction symptom)
- depth 3: **枕颈性头痛** (under Posterior inferior cerebellar artery infarction symptom)
- depth 3: **同侧步态共济失调** (under Posterior inferior cerebellar artery infarction symptom, Superior cerebellar artery infarction symptom, Vertebrobasilar infarction syndrome, 小脑前下动脉梗死症状)
- depth 3: **闭合性共济失调** (under Posterior inferior cerebellar artery infarction symptom, Vertebrobasilar infarction syndrome)
- depth 3: **Speech therapy** (under Rehabilitation of language and communication disorders)
- depth 3: **Acupuncture** (under Rehabilitation of motor dysfunction)
- depth 3: **Bobath神经发育疗法** (under Rehabilitation of motor dysfunction)
- depth 3: **Brunnstrom movement therapy** (under Rehabilitation of motor dysfunction)
- depth 3: **Continuous shoulder joint activity training** (under Rehabilitation of motor dysfunction)
- depth 3: **Occupational therapy** (under Rehabilitation of motor dysfunction)
- depth 3: **Rood sensorimotor apporoach** (under Rehabilitation of motor dysfunction)
- depth 3: **Traditional Physiotherapeutic Approaches** (under Rehabilitation of motor dysfunction)
- depth 3: **Virtual Reality** (under Rehabilitation of motor dysfunction)
- depth 3: **joint activity training** (under Rehabilitation of motor dysfunction)
- depth 3: **proprioceptive neuromuscular facilitaion** (under Rehabilitation of motor dysfunction)
- depth 3: **下肢增强训练** (under Rehabilitation of motor dysfunction)
- depth 3: **主动性(操作性)肌电生物反馈疗法** (under Rehabilitation of motor dysfunction)
- depth 3: **主动运动** (under Rehabilitation of motor dysfunction)
- depth 3: **增强肌力训练** (under Rehabilitation of motor dysfunction)
- depth 3: **强制性诱导运动治疗** (under Rehabilitation of motor dysfunction)
- depth 3: **按摩** (under Rehabilitation of motor dysfunction)
- depth 3: **水上锻炼** (under Rehabilitation of motor dysfunction)
- depth 3: **经皮电神经刺激** (under Rehabilitation of motor dysfunction)
- depth 3: **肌电生物反馈** (under Rehabilitation of motor dysfunction)
- depth 3: **肩胛骨松动术** (under Rehabilitation of motor dysfunction)
- depth 3: **运动再学习法** (under Rehabilitation of motor dysfunction)
- depth 3: **运动恢复药物治疗** (under Rehabilitation of motor dysfunction)
- depth 3: **运动想象疗法** (under Rehabilitation of motor dysfunction)
- depth 3: **ASCO Phenotypic System** (under Scales)
- depth 3: **Amsterdam Nijmegen Everyday Language Test** (under Scales)
- depth 3: **Arnadottir OT ADL神经行为评估** (under Scales)
- depth 3: **Assessment of Motor and Process Skills** (under Scales)
- depth 3: **Barthel Index** (under Scales)
- depth 3: **Berg balance scale** (under Scales)
- depth 3: **Bobath evaluation method** (under Scales)
- depth 3: **Boston命名测验** (under Scales)
- depth 3: **Box and Block Test** (under Scales)
- depth 3: **Canadian neurological scale** (under Scales)
- depth 3: **Catherine Bergego Scale** (under Scales)
- depth 3: **Chedoke Arm and Hand Activity Inventory** (under Scales)
- depth 3: **Clinical Memory Test** (under Scales)
- depth 3: **Composite Spasticity Index** (under Scales)
- depth 3: **Disability Assessment Scale** (under Scales)
- depth 3: **Evaluation table of clinical neurological deficit in stroke patients** (under Scales)
- depth 3: **Frenchay Aphasia Screening Test** (under Scales)
- depth 3: **Frenchay活动指数** (under Scales)
- depth 3: **Frenchay活动量表** (under Scales)
- depth 3: **Fugl-Meyer评定法** (under Scales)
- depth 3: **Functional Ambulation Category** (under Scales)
- depth 3: **Functional Indenpendence Measure** (under Scales)
- depth 3: **Glasgow Coma Scale** (under Scales)
- depth 3: **Hamilton Depression Scale** (under Scales)
- depth 3: **Hamrin活动指数** (under Scales)
- depth 3: **Hemispheric Stroke Scale** (under Scales)
- depth 3: **Hunt and hess scale** (under Scales)
- depth 3: **Japan stroke scale** (under Scales)
- depth 3: **Katz index** (under Scales)
- depth 3: **MRC法** (under Scales)
- depth 3: **Modified Rankin Scale** (under Scales)
- depth 3: **Motor Assessment Scale** (under Scales)
- depth 3: **Motor Evaluation Scale for Upper Extremity in Stroke Patients** (under Scales)
- depth 3: **Motor-Free Visual Perception Test** (under Scales)
- depth 3: **Oxfordshire Community Stroke Project** (under Scales)
- depth 3: **Rivermead ADL  assessment** (under Scales)
- depth 3: **Rivermead Behavioral Inattention Test** (under Scales)
- depth 3: **Rivermead Motor Assessment** (under Scales)
- depth 3: **Rivermead活动指数** (under Scales)
- depth 3: **SATIS Stroke** (under Scales)
- depth 3: **Scandinavian stroke scale** (under Scales)
- depth 3: **Six Minute Walk Test** (under Scales)
- depth 3: **Stroke Adapted Sickness Impact Profile** (under Scales)
- depth 3: **Stroke Specific Quality Of Life scale** (under Scales)
- depth 3: **Tinet平衡量表** (under Scales)
- depth 3: **Trail Making Tests (A and B)** (under Scales)
- depth 3: **Western Aphasia Battery** (under Scales)
- depth 3: **Wolf Motor Function Test** (under Scales)
- depth 3: **World federation of neurological surgeons scale** (under Scales)
- depth 3: **brunnstrom** (under Scales)
- depth 3: **functional communication profile** (under Scales)
- depth 3: **manual function score** (under Scales)
- depth 3: **trunk control test** (under Scales)
- depth 3: **切多克·麦克马斯特中风评估** (under Scales)
- depth 3: **功能性及物试验** (under Scales)
- depth 3: **卒中臂梯** (under Scales)
- depth 3: **国际功能、残疾和健康分类** (under Scales)
- depth 3: **多伦多中风量表** (under Scales)
- depth 3: **失语抑郁量表** (under Scales)
- depth 3: **奥戈佐卒中量表** (under Scales)
- depth 3: **安大略职业治疗师学会感性评估** (under Scales)
- depth 3: **微型精神状态检查** (under Scales)
- depth 3: **改良Ashworth量表** (under Scales)
- depth 3: **改良TOAST分型** (under Scales)
- depth 3: **日常生活交往活动检查** (under Scales)
- depth 3: **格拉斯哥结局量表** (under Scales)
- depth 3: **每日交往需求评价** (under Scales)
- depth 3: **波士顿诊断性失语症检查** (under Scales)
- depth 3: **简易精神状态检查量表** (under Scales)
- depth 3: **线段等分试验** (under Scales)
- depth 3: **线路删除测试** (under Scales)
- depth 3: **美国言语与听力学会交流能力功能性评价** (under Scales)
- depth 3: **职业治疗成人知觉筛查试验** (under Scales)
- depth 3: **肌张力评测量表** (under Scales)
- depth 3: **脑卒中双相抑郁问卷** (under Scales)
- depth 3: **脑卒中后自我用药安全量表筛查** (under Scales)
- depth 3: **脑卒中影响量表** (under Scales)
- depth 3: **脑卒中患者体位评估量表** (under Scales)
- depth 3: **脑卒中活动量表** (under Scales)
- depth 3: **脑梗死时溶栓** (under Scales)
- depth 3: **艾伯塔中风计划早期CT评分** (under Scales)
- depth 3: **艾伯特测试** (under Scales)
- depth 3: **行为学忽略测试** (under Scales)
- depth 3: **诺丁汉感官评定** (under Scales)
- depth 3: **贝克抑郁量表II** (under Scales)
- depth 3: **运动力指数** (under Scales)
- depth 3: **韦氏记忆量表** (under Scales)
- depth 3: **马修卒中量表** (under Scales)
- depth 3: **Charlson Comorbidity Index** (under Scales, 共病措施)
- depth 3: **Orpington Prognostic Scale** (under Scales, 共病措施)
- depth 3: **Graphomania** (under Subthalamus nucleus infarction symptom)
- depth 3: **Logorrhea** (under Subthalamus nucleus infarction symptom)
- depth 3: **强迫书写** (under Subthalamus nucleus infarction symptom)
- depth 3: **对侧第四颅神经麻痹** (under Superior cerebellar artery infarction symptom)
- depth 3: **舞蹈样运动障碍** (under Superior cerebellar artery infarction symptom)
- depth 3: **Contralateral Thermoalgesic sensory deficit** (under Superior cerebellar artery infarction symptom, 小脑前下动脉梗死症状)
- depth 3: **Antiphospholipid syndrome** (under Thrombosis)
- depth 3: **Automatic voluntary dissociation with facial paresis** (under Tuberothalamic artery infarction symptom)
- depth 3: **Buccofacial apraxia** (under Tuberothalamic artery infarction symptom)
- depth 3: **性格改变** (under Tuberothalamic artery infarction symptom)
- depth 3: **轻度对侧偏瘫** (under Tuberothalamic artery infarction symptom)
- depth 3: **顺行性遗忘** (under Tuberothalamic artery infarction symptom, 大脑前动脉梗死综合征)
- depth 3: **肢体失用** (under Tuberothalamic artery infarction symptom, 失用症)
- depth 3: **丘脑性失语** (under Tuberothalamic artery infarction symptom, 脉络膜前动脉梗死综合征)
- depth 3: **Brain abscess** (under mimics)
- depth 3: **Epidural bleeding** (under mimics)
- depth 3: **Familial hemiplegic migraine** (under mimics)
- depth 3: **Osmotic demyelination** (under mimics)
- depth 3: **Todds paralysis** (under mimics)
- depth 3: **低血糖** (under mimics)
- depth 3: **多发性硬化** (under mimics)
- depth 3: **急性意识模糊状态** (under mimics)
- depth 3: **癫痫发作后乏力** (under mimics)
- depth 3: **短暂性脑缺血发作** (under mimics)
- depth 3: **硬膜下出血** (under mimics)
- depth 3: **脑肿瘤** (under mimics)
- depth 3: **认知障碍** (under mimics)
- depth 3: **Long-term Acute Care Hospitals** (under organization)
- depth 3: **Neurology Department** (under organization)
- depth 3: **Professional nursing institutions** (under organization)
- depth 3: **emergency department** (under organization)
- depth 3: **住院康复机构** (under organization)
- depth 3: **卒中单元** (under organization)
- depth 3: **家庭健康护理机构** (under organization)
- depth 3: **康复中心** (under organization)
- depth 3: **疗养院** (under organization)
- depth 3: **社区康复机构** (under organization)
- depth 3: **门诊** (under organization)
- depth 3: **Heart failure** (under 低灌注/栓子清除率下降)
- depth 3: **系统性低血压** (under 低灌注/栓子清除率下降)
- depth 3: **二甲双胍** (under 共存危险因素药物)
- depth 3: **Hufschmidt therapy** (under 其他康复)
- depth 3: **cryotherapy** (under 其他康复)
- depth 3: **functional electrical stimulation therapy** (under 其他康复)
- depth 3: **neuromuscular electrical stimulation** (under 其他康复)
- depth 3: **体位摆放** (under 其他康复)
- depth 3: **冷热交替浴** (under 其他康复)
- depth 3: **局部经皮电刺激** (under 其他康复)
- depth 3: **心理治疗** (under 其他康复)
- depth 3: **热疗法** (under 其他康复)
- depth 3: **肩关节支撑** (under 其他康复)
- depth 3: **Oral function evaluation** (under 功能评价)
- depth 3: **balance function** (under 功能评价)
- depth 3: **psychological assessment** (under 功能评价)
- depth 3: **吞咽功能评价** (under 功能评价)
- depth 3: **Headache (with pheochromocytoma)** (under 头痛)
- depth 3: **Tension-type headache** (under 头痛)
- depth 3: **丛集性头痛** (under 头痛)
- depth 3: **枕神经痛** (under 头痛)
- depth 3: **睡眠性头痛** (under 头痛)
- depth 3: **霹雳样头痛** (under 头痛)
- depth 3: **Thermoanesthesia** (under 小脑前下动脉梗死症状)
- depth 3: **同侧面部感觉减退** (under 小脑前下动脉梗死症状)
- depth 3: **听觉减退** (under 小脑前下动脉梗死症状)
- depth 3: **多模式面部感觉减退** (under 小脑前下动脉梗死症状)
- depth 3: **水平同侧注视麻痹** (under 小脑前下动脉梗死症状)
- depth 3: **角膜感觉减退** (under 小脑前下动脉梗死症状)
- depth 3: **丧动力性失语** (under 旁动脉梗死症状)
- depth 3: **发音过弱** (under 旁动脉梗死症状)
- depth 3: **记忆丧失** (under 旁动脉梗死症状)
- depth 3: **Weight loss** (under 生活方式改变)
- depth 3: **passive smoking** (under 生活方式改变)
- depth 3: **戒烟** (under 生活方式改变)
- depth 3: **Cerovive** (under 神经保护治疗)
- depth 3: **Edaravon** (under 神经保护治疗)
- depth 3: **PARP inhibitors** (under 神经保护治疗)
- depth 3: **α苯基2吡啶乙胺二盐酸盐** (under 神经保护治疗)
- depth 3: **吡拉西坦** (under 神经保护治疗)
- depth 3: **尼莫地平** (under 神经保护治疗)
- depth 3: **活化蛋白C** (under 神经保护治疗)
- depth 3: **Favorable outcome** (under 结局)
- depth 3: **Collagen type IV A1 associated vasculopathy** (under 遗传因素)
- depth 3: **Eales disease** (under 遗传因素)
- depth 3: **Hereditary cardiac conduction disorder** (under 遗传因素)
- depth 3: **Sneddon综合征** (under 遗传因素)
- depth 3: **Susac syndrome** (under 遗传因素)
- depth 3: **家族性低α脂蛋白血病** (under 遗传因素)
- depth 3: **家族性心房黏液瘤** (under 遗传因素)
- depth 3: **家族性高胆固醇血症** (under 遗传因素)
- depth 3: **血管性血友病因子升高** (under 遗传因素)
- depth 3: **载脂蛋白Eε2等位基因** (under 遗传因素)
- depth 3: **遗传性心肌病** (under 遗传因素)
- depth 3: **遗传性脂蛋白血症** (under 遗传因素)
- depth 3: **Creamed products** (under 饮食因素)
- depth 3: **Dietary cholesterol** (under 饮食因素)
- depth 3: **Fatty meats** (under 饮食因素)
- depth 3: **Fried food intake** (under 饮食因素)
- depth 3: **Magnesium deficiency** (under 饮食因素)
- depth 3: **人造奶油摄入量** (under 饮食因素)
- depth 3: **反式脂肪摄入** (under 饮食因素)
- depth 3: **含糖饮料** (under 饮食因素)
- depth 3: **食盐** (under 饮食因素)
- depth 3: **黄油摄入量** (under 饮食因素)

## Labels

- Missing labels: 0; duplicate labels: 4
- Casing: {'Sentence case': 530, 'Title Case': 72, 'mixed': 24}
- non ascii punct: 3 (e.g. 清道夫受体，A类, 丙二醛（MDA）, 国际功能、残疾和健康分类)
- double space: 2 (e.g. Ipsilateral third cranial nerve  palsy, Rivermead ADL  assessment)
- Duplicate examples: [['家族性高胆固醇血症', '家族性高胆固醇血症'], ['对侧偏瘫', '对侧偏瘫'], ['视觉障碍', '视觉障碍'], ['头部震颤', '头部震颤']]

## Annotations

Not assessed: the input format (KGX) does not carry definitions or synonyms reliably. Run on the OWL file.

## Coverage: sepsis3_definition

Candidate coverage 3/55 (5.5%) before manual adjudication. Tiers: {'exact': 3, 'core': 0, 'fuzzy': 0, 'related': 1, 'none': 51}.
Of the covered concepts, 2 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 1 | 10 | 10.0% |
| coagulation | 0 | 1 | 0.0% |
| condition | 0 | 2 | 0.0% |
| infection | 0 | 3 | 0.0% |
| liver | 1 | 1 | 100.0% |
| metabolic | 0 | 3 | 0.0% |
| neurological | 1 | 3 | 33.3% |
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
| Glasgow Coma Scale | exact | Glasgow Coma Scale | yes |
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
| Total bilirubin | exact | Serum bilirubin | yes |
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
| Platelet count | related | Platelet activating factor | yes |
| qSOFA score | none |  |  |
| Respiratory rate | none |  |  |
| Altered mentation | none |  |  |
| Systolic blood pressure | none |  |  |
| Serum lactate | none |  |  |
| Hypotension | exact | Hypotension | no |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: mimic_sepsis_variables

Candidate coverage 10/78 (12.8%) before manual adjudication. Tiers: {'exact': 7, 'core': 3, 'fuzzy': 0, 'related': 8, 'none': 60}.
Of the covered concepts, 10 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| blood_gas | 0 | 8 | 0.0% |
| demographic | 2 | 5 | 40.0% |
| hemodynamic | 0 | 5 | 0.0% |
| laboratory | 7 | 29 | 24.1% |
| microbiology | 0 | 2 | 0.0% |
| neurological | 1 | 2 | 50.0% |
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
| Weight | related | Low molecular weight heparins | yes |
| Richmond-RAS Scale | none |  |  |
| Heart Rate | related | heart rate bio-feedback therapy | yes |
| Systolic Blood Pressure | none |  |  |
| Diastolic Blood Pressure | none |  |  |
| Mean Arterial Pressure | none |  |  |
| Respiratory Rate | none |  |  |
| SpO2 | none |  |  |
| Body Temperature | related | finger skin temperature biofeedback therapy | yes |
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
| Glucose | related | glucose control | no |
| Creatinine | none |  |  |
| Magnesium | exact | Magnesium | yes |
| Calcium Non-Ionized | none |  |  |
| Calcium Ionized | none |  |  |
| Calcium Total | related | S100 calcium binding protein A12 | yes |
| Total CO2 | none |  |  |
| AST | none |  |  |
| ALT | none |  |  |
| Total Bilirubin | core | Serum bilirubin | yes |
| Direct Bilirubin | none |  |  |
| Total Protein | related | Mitogen activated protein kinase | yes |
| Albumin | none |  |  |
| Troponin | none |  |  |
| C-Reactive Protein | exact | C reactive protein | yes |
| Hemoglobin | core | Hemoglobin concentration | yes |
| Hematocrit | none |  |  |
| White Blood Cells | core | White blood cell | yes |
| Red Blood Cells | none |  |  |
| Platelet Count | related | Platelet activating factor | yes |
| Prothrombin Time | none |  |  |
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
| Age | related | Age factor | yes |
| Sex | exact | Gender | yes |
| Charlson Comorbidity Index | exact | Charlson Comorbidity Index | yes |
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

Candidate coverage 4/112 (3.6%) before manual adjudication. Tiers: {'exact': 2, 'core': 0, 'fuzzy': 2, 'related': 2, 'none': 106}.
Of the covered concepts, 3 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| VTE prophylaxis | 1 | 4 | 25.0% |
| adjunctive therapies | 1 | 20 | 5.0% |
| antimicrobials | 0 | 16 | 0.0% |
| diagnostics | 0 | 7 | 0.0% |
| fluids | 0 | 7 | 0.0% |
| goals of care | 0 | 4 | 0.0% |
| hemodynamic management | 1 | 3 | 33.3% |
| initial resuscitation | 0 | 4 | 0.0% |
| inotropes | 0 | 2 | 0.0% |
| recovery | 1 | 10 | 10.0% |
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
| Normal saline | related | Hypertonic Saline | yes |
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
| Beta-blocker | fuzzy | beta blockers | yes |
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
| Vitamin C | exact | Ascorbic acid | yes |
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
| Cognitive therapy | related | Cognitive ability to participate in rehabilitation treatment | yes |

## Coverage: sepsis3_definition_sofa1996

Candidate coverage 3/38 (7.9%) before manual adjudication. Tiers: {'exact': 3, 'core': 0, 'fuzzy': 0, 'related': 1, 'none': 34}.
Of the covered concepts, 2 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| cardiovascular | 1 | 7 | 14.3% |
| coagulation | 0 | 1 | 0.0% |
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
| Platelet count | related | Platelet activating factor | yes |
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
| Respiratory rate | none |  |  |
| Altered mentation | none |  |  |
| Systolic blood pressure | none |  |  |
| Serum lactate | none |  |  |
| Hypotension | exact | Hypotension | no |
| Fluid resuscitation | none |  |  |
| Sepsis onset time | none |  |  |

## Coverage: ssc2021_concepts

Candidate coverage 2/68 (2.9%) before manual adjudication. Tiers: {'exact': 1, 'core': 0, 'fuzzy': 1, 'related': 1, 'none': 65}.
Of the covered concepts, 2 map to leaf classes and 0 take part in a class relation; 0 had more than one candidate class (see other_candidates in the CSV).

| Category | Covered | Total | Coverage |
|---|---|---|---|
| additional therapies | 2 | 15 | 13.3% |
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
| Normal saline | related | Hypertonic Saline | yes |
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
| Low molecular weight heparin | fuzzy | Low molecular weight heparins | yes |
| Unfractionated heparin | none |  |  |
| Renal replacement therapy | none |  |  |
| Acute kidney injury | none |  |  |
| Insulin therapy | none |  |  |
| Vitamin C | exact | Ascorbic acid | yes |
| Sodium bicarbonate | none |  |  |
| Metabolic acidosis | none |  |  |
| Enteral nutrition | none |  |  |
| Goals of care | none |  |  |
| Palliative care | none |  |  |
| Post-sepsis follow-up | none |  |  |

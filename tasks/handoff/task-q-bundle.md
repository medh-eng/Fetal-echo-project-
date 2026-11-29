# Task Q bundle: close out round 6

Reviewer must not be Claude.

## Instructions

Four parts. Use nothing from memory.
Q1. Five AIUM claims (AI20-006, 014, 016, 048, 062) were found DISTORTED in task N. Claude reworded them to your findings WITHOUT the PDF. Check each new statement against the printed E-page. Verdict per claim: CONFIRMED, CORRECT LOCATOR, DISTORTED, NOT FOUND, as in prompts/02-crosscheck.md. Output a CSV: claim_id,verdict,detail.
Q2. Task O left XC7 and XC8 partly fixed. Confirm: (a) XC7's learner-facing fields (missing_claims, checklist) no longer name the disputed Class III item; (b) XC7 checklist item 1 now says gestational diabetes with HbA1c below 6% and keeps the separate first-trimester entry; (c) XC8-Q02's stem names the AHA 2014 series and keeps the upper-end qualifier; (d) XC8-Q03 explanation and checklist item 2 cite AH14-116 and call the survey recommended. Verdict per item: fixed / not fixed.
Q3. Audit the new "AIUM 2020" sections in units XA5 and F1, and drills XA5-Q13, XA5-Q14, F1-Q16, F1-Q17, against their cited claims (prompts/04-audit.md): added facts, lost qualifiers, a statement stronger than its claim, more than one defensible answer.
Q4. From the AIUM PDF, extract as new claims (prompt 02 format, ids AI20-063 onward, status ai-extracted, extracted_by your model): probe orientation for the apex vs the septum and walls (E7); archiving the report, images and clips with follow-up recommendations (E13); total scan duration under ALARA (E13); transducer cleaning and disinfection (E14). Paraphrase; give the E-page.
Output: tasks/results/task-q.csv (Q1), tasks/results/task-q.md (Q2, Q3), tasks/results/task-q-claims.yaml (Q4).

---
## Q1. Five reworded AIUM claims

### AI20-006

Statement: Physicians who perform or interpret the examination should meet the AIUM training guidelines, and sonographers should be appropriately credentialed, as set out in AIUM accreditation policies. The parameter notes that personnel recommendations may vary between the sponsoring organisations.

Locator: p. E6, Qualifications and Responsibilities of Personnel

History: DISPUTE (ChatGPT (GPT-6, 2026-11-28, tasks M and N)): DISTORTED. E6, personnel, uses should for physician training and sonographer credentials under AIUM accreditation policies. E5 says personnel recommendations may vary between organisations. Calling these a US accreditation requirement without specifying AIUM overstates their force and scope. REWORDED 29 Nov 2026 by Claude (Sonnet 5.5) to the finding above. The PDF was not available in this session, so the new wording follows the checker's description of the page, not a fresh reading. Still ai-extracted: needs a re-check against E-pages by a non-Claude model (task Q).

### AI20-014

Statement: Fetal factors for which fetal echocardiography may be considered: a systemic venous anomaly (for example a persistent right umbilical vein, left superior vena cava or absent ductus venosus), and a nuchal translucency that is above normal and between 3.0 and 3.4 mm.

Locator: p. E6, Fetal Factors

History: DISPUTE (ChatGPT (GPT-6, 2026-11-28, tasks M and N)): DISTORTED. E6, fetal factors, discretionary list. The venous examples and 3.0–3.4 mm interval match. For NT the source specifies an above-normal measurement in this range. Retain that qualifier and the may-be-considered category. REWORDED 29 Nov 2026 by Claude (Sonnet 5.5) to the finding above. The PDF was not available in this session, so the new wording follows the checker's description of the page, not a fresh reading. Still ai-extracted: needs a re-check against E-pages by a non-Claude model (task Q).

### AI20-016

Statement: Maternal or familial factors for which fetal echocardiography may be considered: selected teratogen exposure (for example paroxetine, carbamazepine or lithium); antihypertensive medication limited to angiotensin-converting enzyme inhibitors; maternal autoimmune disease with anti-SSA positivity and no previously affected fetus; a second-degree relative with congenital heart disease.

Locator: p. E7, Maternal or Familial Disease or Maternal Environmental Exposure

History: DISPUTE (ChatGPT (GPT-6, 2026-11-28, tasks M and N)): DISTORTED. E7, maternal or familial factors. The discretionary category, selected agents, ACE-inhibitor restriction and second-degree history match. The antibody entry specifies maternal autoimmune disease with anti-SSA positivity and no previously affected fetus. The claim extends it to antibody positivity alone. REWORDED 29 Nov 2026 by Claude (Sonnet 5.5) to the finding above. The PDF was not available in this session, so the new wording follows the checker's description of the page, not a fresh reading. Still ai-extracted: needs a re-check against E-pages by a non-Claude model (task Q).

### AI20-048

Statement: When clinically relevant, right and left heart function should be assessed qualitatively. Cardiomegaly, atrioventricular valve regurgitation and hydrops can suggest cardiac dysfunction. If function is thought to be compromised, quantitative measures may be used, including fractional shortening, ventricular strain and the myocardial performance index.

Locator: p. E12, Cardiac Function Assessment

History: DISPUTE (ChatGPT (GPT-6, 2026-11-28, tasks M and N)): DISTORTED. E12, cardiac function assessment. The section is conditional on clinical relevance. The three findings can suggest dysfunction. The unqualified opening and description as signs of dysfunction lose that scope and uncertainty. The conditional quantitative methods agree. REWORDED 29 Nov 2026 by Claude (Sonnet 5.5) to the finding above. The PDF was not available in this session, so the new wording follows the checker's description of the page, not a fresh reading. Still ai-extracted: needs a re-check against E-pages by a non-Claude model (task Q).

### AI20-062

Statement: The on-screen thermal and mechanical indices should be monitored and dwell time kept to a minimum. The soft-tissue thermal index is used before 10 weeks; the bone thermal index is used at or after 10 weeks when bone ossification is evident. Spectral pulsed Doppler has higher energy output and should be used judiciously.

Locator: pp. E13-E14, Fetal Safety

History: DISPUTE (ChatGPT (GPT-6, 2026-11-28, tasks M and N)): DISTORTED. E13–E14, fetal safety. Monitoring, short dwell, the 10-week boundary and prudent spectral Doppler use agree. E14 qualifies the bone index at or after 10 weeks by evident ossification. The ledger makes gestational age alone sufficient. REWORDED 29 Nov 2026 by Claude (Sonnet 5.5) to the finding above. The PDF was not available in this session, so the new wording follows the checker's description of the page, not a fresh reading. Still ai-extracted: needs a re-check against E-pages by a non-Claude model (task Q).

---
## Q2. Units XC7 and XC8 (full files)

### XC7

```yaml
# Unit XC7. Every text block and drill lists the claim IDs it rests on.
# Built only from ai-cross-checked claims (AHA 2014 recommendations 1 to 5, extracted by Claude,
# cross-checked by ChatGPT on 19 Nov 2026). AHA 2014 is a US statement from twelve years ago.
# This unit says who to refer. It gives no drug doses and no advice on stopping or changing a medicine.

id: XC7
title: "Maternal disease, drugs and exposures: who needs referral"
tier: Diagnose
version: 0.1
summary: "Which maternal conditions, drugs and infections call for fetal cardiac evaluation, ranked by the strength of the AHA 2014 recommendation."
drafted_by: "Claude (Sonnet 5.5, 22 Nov 2026)"
audited_by: null
signed_by: null

objectives:
  - "Name the maternal conditions, drugs and infections for which referral for fetal cardiac evaluation is indicated."
  - "Tell apart indicated, reasonable, may-be-considered and not-indicated referrals."
  - "Take a maternal history that picks up the exposures that matter."

sections:

  - heading: "How to read the recommendations"
    blocks:
      - text: "This unit follows the AHA 2014 recommendations on who should be referred. It tells you who to refer. It does not say whether to stop or change any medicine."
        kind: framing

  - heading: "Referral indicated (Class I)"
    blocks:
      - text: "Referral for fetal cardiac evaluation is indicated for: pregestational diabetes or diabetes diagnosed in the first trimester; uncontrolled phenylketonuria; SSA/SSB autoantibodies with a previously affected child; retinoic acid; NSAIDs in the third trimester; first-trimester rubella; and infection with suspected fetal myocarditis."
        claims: [AH14-001]

  - heading: "Referral reasonable, may be considered, or not indicated"
    blocks:
      - text: "Reasonable (Class IIa): SSA/SSB autoantibodies without a previously affected child; ACE inhibitors; pregnancy by assisted reproduction."
        claims: [AH14-003]
      - text: "May be considered (Class IIb): anticonvulsants; lithium; vitamin A; the SSRI paroxetine only; NSAIDs in the first or second trimester."
        claims: [AH14-004]
      - text: "Not indicated (Class III): gestational diabetes with HbA1c below 6%; SSRIs other than paroxetine; infection other than rubella with seroconversion only. The same recommendation lists one further item whose wording is disputed within the statement itself; it is held back from this unit until the editor has settled it (see the editor decisions below)."
        claims: [AH14-005]
      - text: "Summary table. AHA 2014 U.S. referral categories, a historical statement, not current Indian guidance. Each row gives the class and the level of evidence (LOE) printed for it. Two rows concern diabetes and are not settled by the statement: diabetes diagnosed in the first trimester is Class I, while gestational diabetes with HbA1c below 6% is Class III. The statement does not say how to read a case that fits both."
        claims: [AH14-001, AH14-003, AH14-004, AH14-005]
        table:
          columns: ["Exposure", "Referral", "Level of evidence"]
          rows:
            - ["Pregestational diabetes, or diabetes diagnosed in the first trimester", "Indicated (Class I)", "A"]
            - ["Gestational diabetes with HbA1c below 6%", "Not indicated (Class III)", "B"]
            - ["SSA/SSB autoantibodies, previously affected child", "Indicated (Class I)", "B"]
            - ["SSA/SSB autoantibodies, no previously affected child", "Reasonable (Class IIa)", "B"]
            - ["NSAIDs in the third trimester", "Indicated (Class I)", "A"]
            - ["NSAIDs in the first or second trimester", "May be considered (Class IIb)", "B"]
            - ["Paroxetine", "May be considered (Class IIb)", "A"]
            - ["SSRIs other than paroxetine", "Not indicated (Class III)", "A"]
            - ["First-trimester rubella", "Indicated (Class I)", "C"]
            - ["Other infection, seroconversion only", "Not indicated (Class III)", "C"]

missing_claims:
  - "Editor decisions open (see the editor pack): how to teach the diabetes overlap; one Class III item withheld from this unit; how to compare AHA 2014 with AIUM 2020 indications."
  - "Everything outside referral: the size of the risk from each exposure, advice on stopping or changing a medicine, and any dose. Needs a source and a clinician who prescribes."
  - "Anything newer than 2014, including current practice in India - needs a newer source and the editor's input."
  - "Other referral indications in the same recommendations (family history, nuchal translucency, twins, abnormal rhythm, cord and placental abnormalities) - belong in a unit on indications."

drills:
  - id: XC7-Q01
    question: "The mother has pregestational diabetes. What does AHA 2014 say about referral for fetal cardiac evaluation?"
    options:
      - "Indicated (Class I)"
      - "Reasonable only (Class IIa)"
      - "May be considered only (Class IIb)"
      - "Not indicated (Class III)"
    answer: 0
    explanation: "Pregestational diabetes, or diabetes diagnosed in the first trimester, is a Class I indication."
    claims: [AH14-001]

  - id: XC7-Q02
    question: "Under AHA 2014 recommendation 5, how is gestational diabetes with HbA1c below 6% listed for referral?"
    options:
      - "Not indicated (Class III)"
      - "Indicated (Class I)"
      - "Reasonable (Class IIa)"
      - "May be considered (Class IIb)"
    answer: 0
    explanation: "Recommendation 5 lists gestational diabetes with HbA1c below 6% as not indicated. Recommendation 1 separately lists diabetes diagnosed in the first trimester as Class I, and the statement does not say how to read a case that fits both. This question tests only what recommendation 5 says; it is not advice about a patient. The editor is asked to settle the overlap."
    claims: [AH14-001, AH14-005]

  - id: XC7-Q03
    question: "The mother has SSA/SSB autoantibodies and no previously affected child. What does AHA 2014 say about referral?"
    options:
      - "Reasonable (Class IIa)"
      - "Indicated (Class I)"
      - "May be considered (Class IIb)"
      - "Not indicated (Class III)"
    answer: 0
    explanation: "With a previously affected child referral is indicated (Class I). Without one it is reasonable (Class IIa)."
    claims: [AH14-001, AH14-003]

  - id: XC7-Q04
    question: "The mother took NSAIDs in the third trimester. What does AHA 2014 say about referral?"
    options:
      - "Indicated (Class I)"
      - "May be considered (Class IIb)"
      - "Not indicated (Class III)"
      - "Reasonable (Class IIa)"
    answer: 0
    explanation: "NSAIDs in the third trimester are a Class I indication. NSAIDs in the first or second trimester are Class IIb."
    claims: [AH14-001, AH14-004]

  - id: XC7-Q05
    question: "Which SSRI is listed as a referral that may be considered?"
    options:
      - "Paroxetine only"
      - "All SSRIs"
      - "Every SSRI except paroxetine"
      - "None of them"
    answer: 0
    explanation: "Paroxetine is Class IIb. SSRIs other than paroxetine are listed as not indicated."
    claims: [AH14-004, AH14-005]

  - id: XC7-Q06
    question: "A mother had an infection other than rubella, with seroconversion only. What does AHA 2014 say about referral?"
    options:
      - "Not indicated (Class III)"
      - "Indicated (Class I)"
      - "Reasonable (Class IIa)"
      - "May be considered (Class IIb)"
    answer: 0
    explanation: "First-trimester rubella and infection with suspected fetal myocarditis are indications. Other infection with seroconversion only is not."
    claims: [AH14-001, AH14-005]

checklist:
  title: "Maternal history for referral"
  items:
    - text: "Diabetes: pregestational, or diagnosed in the first trimester (Class I); gestational diabetes with HbA1c below 6% (Class III). The statement does not say how to read a case that fits both"
      claims: [AH14-001, AH14-005]
    - text: "SSA/SSB autoantibodies, and whether a previous child was affected"
      claims: [AH14-001, AH14-003]
    - text: "Drug and exposure history, with the trimester for NSAIDs"
      claims: [AH14-001, AH14-003, AH14-004, AH14-005]
    - text: "Infection: first-trimester rubella, or suspected fetal myocarditis"
      claims: [AH14-001, AH14-005]

# Video outline: every beat cites only claims already used in the sections above.
# Shots marked "Archive clip" need an anonymised clip chosen and approved by the editor.
video:
  title: 'Mother''s health and medicines: who to refer'
  target_minutes: 4
  drafted_by: Claude (Sonnet 5.5, 28 Nov 2026), from this unit's own text and claims
  audited_by: ChatGPT (GPT-6, 28 Nov 2026, task P), findings applied by Claude (Sonnet 5.5, 29 Nov 2026)
  beats:
  - shot: Presenter to camera
    narration: This video follows the AHA 2014 US recommendations on who to refer. It does not tell you whether to stop or change any medicine.
    claims: []
  - shot: 'Text card: ''Referral indicated (Class I)'', items appearing one by one'
    narration: Referral is indicated for pregestational diabetes or diabetes diagnosed in the first trimester, uncontrolled phenylketonuria, SSA or SSB antibodies with a previously affected child, retinoic acid, non-steroidal anti-inflammatory drugs (NSAIDs) in the third trimester, first-trimester rubella, and infection with suspected fetal myocarditis.
    claims: [AH14-001]
  - shot: 'Text card: ''Reasonable (Class IIa)'''
    narration: Referral is reasonable for SSA or SSB antibodies without an affected child, ACE inhibitors, and pregnancy by assisted reproduction.
    claims: [AH14-003]
  - shot: 'Text card: ''May be considered (Class IIb)'''
    narration: It may be considered for anticonvulsants, lithium, vitamin A, paroxetine alone among the SSRIs, and NSAIDs in the first or second trimester.
    claims: [AH14-004]
  - shot: 'Text card: ''Not indicated (Class III)'''
    narration: It is not indicated for gestational diabetes with HbA1c below 6%, SSRIs other than paroxetine, or infection other than rubella with seroconversion only.
    claims: [AH14-005]
  - shot: 'Text card: the two diabetes rows side by side'
    narration: 'Note the overlap: diabetes diagnosed in the first trimester is Class I, while gestational diabetes with HbA1c below 6% is Class III. The statement does not say how to read a case that fits both.'
    claims: [AH14-001, AH14-005]
```

### XC8

```yaml
# Unit XC8. Every text block and drill lists the claim IDs it rests on.
# Built only from ai-cross-checked claims (AHA 2014 extracardiac assessment, extracted by Claude,
# cross-checked by ChatGPT on 19 Nov 2026). Thin first version: three claims. AHA 2014 is twelve years old.

id: XC8
title: "The heart and the rest of the fetus: extracardiac anomalies"
tier: Diagnose
version: 0.1
summary: "How often heart disease comes with other anomalies, which lesions travel with them, and why every fetus with heart disease needs a full anatomy survey."
drafted_by: "Claude (Sonnet 5.5, 22 Nov 2026)"
audited_by: null
signed_by: null

objectives:
  - "Report the figures AHA 2014 gives for extracardiac anomalies with congenital heart disease, and say why they are not a typical rate."
  - "Name lesions that are often, and less often, accompanied by other anomalies."
  - "State what survey a fetus with heart disease should have."

sections:

  - heading: "How often"
    blocks:
      - text: "These are figures from series summarised in AHA 2014. Extracardiac anomalies occur in up to 20% of infants with congenital heart disease, which is an upper figure. The proportion is higher in fetuses, with figures as high as 50% to 70% reported. The 50% to 70% is an upper-end observation, not a rate to expect in any one fetus; population-specific estimates are needed before counselling."
        claims: [AH14-114]

  - heading: "Which lesions"
    blocks:
      - text: "Ventricular septal defect and tricuspid atresia are often associated with other anomalies. D-transposition and pulmonary atresia with intact septum are more often isolated, which is a comparison between lesions. It does not mean that other anomalies can be excluded."
        claims: [AH14-115]

  - heading: "What to do"
    blocks:
      - text: "A detailed survey of all fetal anatomy, by an expert operator, is recommended for every fetus diagnosed with heart disease. Some anomalies may only be detectable later, so repeat assessment may be appropriate."
        claims: [AH14-116]

missing_claims:
  - "Which extracardiac anomalies go with which cardiac lesions, organ by organ - no claim held."
  - "Fetal MRI and other extra tests, and how extracardiac findings change prognosis and counselling - partly in unit XA2; needs more claims."
  - "Anything newer than 2014, and Indian practice - needs a newer source."

drills:
  - id: XC8-Q01
    question: "According to series summarised in AHA 2014, about how often are extracardiac anomalies found in infants with congenital heart disease?"
    options:
      - "Up to 20%"
      - "Almost never"
      - "In every infant"
      - "Only in infants with a chromosomal abnormality"
    answer: 0
    explanation: "Up to 20% of infants have an extracardiac anomaly, an upper figure from the series AHA 2014 summarises. The proportion is higher in fetuses."
    claims: [AH14-114]

  - id: XC8-Q02
    question: "In the series summarised by AHA 2014, is the proportion with extracardiac anomalies higher in fetuses or in infants?"
    options:
      - "Higher in fetuses, with upper-end figures of 50% to 70% reported"
      - "Higher in infants"
      - "The same in both"
      - "Not known in either"
    answer: 0
    explanation: "Fetal series report higher proportions, up to 50% to 70%. That is an upper-end observation from series AHA 2014 summarises, not a universal fetal rate."
    claims: [AH14-114]

  - id: XC8-Q03
    question: "Which pair of lesions is more often isolated?"
    options:
      - "D-transposition and pulmonary atresia with intact septum"
      - "Ventricular septal defect and tricuspid atresia"
      - "Ventricular septal defect and D-transposition"
      - "Tricuspid atresia and pulmonary atresia with intact septum"
    answer: 0
    explanation: "Ventricular septal defect and tricuspid atresia are often associated with other anomalies. D-transposition and pulmonary atresia with intact septum are more often isolated. 'More often isolated' is a comparison and never excludes associated anomalies. A detailed survey by an expert operator is recommended for every fetus with heart disease."
    claims: [AH14-115, AH14-116]

  - id: XC8-Q04
    question: "A fetus is diagnosed with heart disease. What survey is recommended?"
    options:
      - "A detailed survey of all fetal anatomy by an expert operator"
      - "A survey only if the heart disease is complex"
      - "No survey, because the heart explains the findings"
      - "A survey only at birth"
    answer: 0
    explanation: "A detailed anatomy survey is recommended for every fetus with heart disease, and repeat assessment may be appropriate."
    claims: [AH14-116]

  - id: XC8-Q05
    question: "The first detailed survey of a fetus with heart disease is normal outside the heart. What follows?"
    options:
      - "Repeat assessment may be appropriate, because some anomalies are only detectable later"
      - "The survey never needs repeating"
      - "Extracardiac anomalies can be excluded for good"
      - "Only a postnatal check is allowed"
    answer: 0
    explanation: "Some anomalies may only be detectable later, so repeat assessment may be appropriate."
    claims: [AH14-116]

checklist:
  title: "Fetus with heart disease: the rest of the fetus"
  items:
    - text: "Detailed survey of all fetal anatomy done by an expert operator"
      claims: [AH14-116]
    - text: "Lesion noted: is it one that more often comes with other anomalies, or one more often reported as isolated? Either way, a detailed survey is recommended for every fetus with heart disease"
      claims: [AH14-115, AH14-116]
    - text: "Repeat assessment considered, since some anomalies appear later"
      claims: [AH14-116]

# Video outline: every beat cites only claims already used in the sections above.
# Shots marked "Archive clip" need an anonymised clip chosen and approved by the editor.
video:
  title: The heart and the rest of the fetus
  target_minutes: 3
  drafted_by: Claude (Sonnet 5.5, 28 Nov 2026), from this unit's own text and claims
  audited_by: ChatGPT (GPT-6, 28 Nov 2026, task P), findings applied by Claude (Sonnet 5.5, 29 Nov 2026)
  beats:
  - shot: Text card labelled 'Series summarised in AHA 2014'
    narration: In the series summarised by AHA 2014, extracardiac anomalies occur in up to 20% of infants with heart disease, and figures as high as 50% to 70% are reported in fetuses. These are upper-end figures, not a rate for any one fetus.
    claims: [AH14-114]
  - shot: 'Two columns: ''often with other anomalies'' / ''more often isolated'''
    narration: Ventricular septal defect and tricuspid atresia often come with other anomalies. D-transposition and pulmonary atresia with intact septum are more often isolated, but associated anomalies remain possible.
    claims: [AH14-115]
  - shot: Labelled anatomy diagram of the fetal survey (no scan footage)
    narration: A detailed survey of all fetal anatomy by an expert operator is recommended for every fetus with heart disease. Repeat assessment may be appropriate, because some anomalies may only become detectable later.
    claims: [AH14-116]
```

---
## Q3. New AIUM sections and drills in XA5 and F1

### XA5: A second statement: the AIUM 2020 practice parameter

- Everything above follows ASE 2023. AIUM 2020 is a US practice parameter for the same examination. This section sets out what it says, labelled by source, so the two can be compared. Where they differ, the editor decides what the course teaches.  [framing]
- AIUM 2020 describes the fetal echocardiogram as a sequential segmental analysis of four areas: the situs, the atria, the ventricles, and the great arteries with their connections. It begins by establishing the fetal right and left.  [AI20-030]
- Situs: the position of the stomach, portal vein, descending aorta and inferior vena cava on the axial abdominal view, and the apex position and cardiac axis on the axial chest view. Atria: the situs, systemic and pulmonary venous connections, at least one right and one left pulmonary vein connecting normally, and the atrial septum, foramen ovale and septum primum.  [AI20-031, AI20-032]
- Ventricles: position, atrioventricular connections including the offset of the mitral and tricuspid valves, the anatomy of both ventricles and the septum, their relative and absolute sizes, systolic function and the pericardium. Great arteries: their ventricular connections, size, patency and flow, the isthmus and ductus, the pulmonary bifurcation, and where the transverse arch and duct lie relative to the trachea. Both valve junctions are also evaluated.  [AI20-033, AI20-034, AI20-035]
- AIUM 2020 required greyscale views: four-chamber view including the pulmonary veins; both outflow tracts; the branch pulmonary artery bifurcation; the three-vessel view at two levels; low and high short-axis views; a long-axis view if clinically relevant; the aortic and ductal arches; and the superior and inferior venae cavae. Not every view may come from one sweep; small changes of probe position may be needed.  [AI20-040, AI20-041]
- AIUM 2020 requires colour Doppler of the systemic veins, at least one right and one left pulmonary vein, the atrial septum and foramen ovale, both sets of valves, the ventricular septum and both arches. It requires pulsed-wave Doppler of both atrioventricular and both semilunar valves, the pulmonary veins, the ductus venosus, and anything abnormal on colour. Other sites, including the isthmus and umbilical vessels, may be relevant.  [AI20-042, AI20-043, AI20-044]
- AIUM 2020 asks for rate and rhythm documented by cycle-length measurement with Doppler or M-mode, and gives 120 to 180 beats per minute as normal at mid-gestation; an abnormal rate or rhythm leads to a detailed assessment of atrial and ventricular contractions.  [AI20-045]
- AIUM 2020 required biometry: the aortic and pulmonary annuli in systole and the tricuspid and mitral annuli in diastole, on two-dimensional images, as absolute sizes and left against right. Normal ranges are published as percentiles and Z-scores. On annulus timing, ASE 2023 is internally inconsistent (see Measurements above); the course will not set a rule until the editor decides.  [AI20-046]
- AIUM 2020 required motion clips, besides the still images: an axial sweep from the stomach to the upper mediastinum, and two-dimensional and colour clips of the four-chamber, left and right outflow, three-vessel-and-trachea, and sagittal arch views. Clips together with stills are a standard part of every fetal echocardiogram; more clips should be considered when an anomaly is suspected.  [AI20-050, AI20-051]
- AIUM 2020 on timing: the examination is commonly done at 18 to 22 weeks, though some structures may be seen better before or after, and some heart disease can be recognised early, including at the nuchal translucency scan. If the heart is poorly seen for technical reasons, re-examination later may be needed.  [AI20-020, AI20-024]

**XA5-Q13** AIUM 2020 describes the fetal echocardiogram as a sequential segmental analysis. Which four areas does it list?

* Situs, atria, ventricles, and the great arteries with their connections
- Four-chamber view, outflows, three-vessel view and arches
- Rate, rhythm, function and fluid
- Veins, valves, septa and coronary arteries

Explanation: AIUM 2020 lists situs, atria, ventricles, and great arteries with their connections, starting from the fetal right and left.  [AI20-030]

**XA5-Q14** According to AIUM 2020, which is true of motion clips in a fetal echocardiogram?

* Clips with stills are a standard part of every study, and more clips should be considered when an anomaly is suspected
- Clips are needed only when the heart is abnormal
- Stills are enough if every view is recorded
- One sweep clip replaces all other clips

Explanation: AIUM 2020 says a complete evaluation cannot be achieved without motion clips together with still images, and lists a required set.  [AI20-050, AI20-051]

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AI20-030 | ai-cross-checked | The fetal echocardiogram is a detailed evaluation of cardiac structure and function done as a sequential segmental analysis of four areas: the situs, the atria, the ventricles, and the great arteries with their connections. It begins by assessing the fetal right/left orientation. | p. E8, Cardiac Imaging Guidelines: Basic Approach |
| AI20-031 | ai-cross-checked | Situs assessment covers the position of the stomach, portal vein, descending aorta and inferior vena cava in the axial view of the abdomen, and the cardiac apex position and cardiac axis in the axial view of the chest. | p. E8, Cardiac Imaging Guidelines: Basic Approach |
| AI20-032 | ai-cross-checked | Atrial assessment covers the situs, systemic and pulmonary venous connections (including normal and abnormal variations such as the ductus venosus), normal connection of at least one right and one left pulmonary vein, and the atrial septum, foramen ovale and septum primum. | p. E8, Cardiac Imaging Guidelines: Basic Approach |
| AI20-033 | ai-cross-checked | Ventricular assessment covers position, atrioventricular connections including offsetting of the mitral and tricuspid valves, right and left ventricular anatomy including the septum, relative and absolute sizes, systolic function and the pericardium. | p. E8, Cardiac Imaging Guidelines: Basic Approach |
| AI20-034 | ai-cross-checked | Great artery assessment covers ventricular connections; vessel size, patency and flow (velocity and direction); relative and absolute sizes of the aortic isthmus and ductus arteriosus; the pulmonary artery bifurcation; and the position of the transverse aortic arch and ductus arteriosus relative to the trachea. | p. E8, Cardiac Imaging Guidelines: Basic Approach |
| AI20-035 | ai-cross-checked | The atrioventricular junction (valve anatomy, size and function, including stenosis or regurgitation) and the ventriculoarterial junction (semilunar valve anatomy, size and function, including the subpulmonary and subaortic regions) should also be evaluated. | p. E8, Cardiac Imaging Guidelines: Basic Approach |
| AI20-040 | ai-cross-checked | Required grayscale views: four-chamber view including the pulmonary veins; left ventricular outflow tract; right ventricular outflow tract; branch pulmonary artery bifurcation; three-vessel view (including a view with the pulmonary artery bifurcation and a more superior view with the ductal arch); short-axis views (low for the ventricles, high for the outflow tracts); long-axis view if clinically relevant; aortic arch; ductal arch; superior and inferior venae cavae. | p. E8, Grayscale Imaging (Required) |
| AI20-041 | ai-cross-checked | Not every view may be seen from a single cephalic sweep of the transducer; minor adjustments of transducer position and orientation may be needed because of anatomic variation and fetal lie. | p. E9, Figure 1 legend |
| AI20-042 | ai-cross-checked | Colour Doppler is required to look for flow disturbance in the systemic veins (superior and inferior venae cavae and ductus venosus), pulmonary veins (at least two: one right and one left), atrial septum and foramen ovale, atrioventricular valves, ventricular septum, semilunar valves, ductal arch and aortic arch. | pp. E8, E12, Color Doppler Ultrasound (Required) |
| AI20-043 | ai-cross-checked | Pulsed-wave Doppler is required for the right and left atrioventricular valves, the right and left semilunar valves, the pulmonary veins (at least two: one right and one left), the ductus venosus, and any structural or flow abnormality suspected on colour Doppler. | p. E12, Pulsed Doppler Ultrasound (Required) |
| AI20-044 | ai-cross-checked | Pulsed-wave Doppler may also be relevant for the ductus arteriosus, systemic veins, the aortic arch at the isthmus, branch pulmonary arteries, the middle cerebral artery and the umbilical artery or vein. | p. E12, Pulsed Doppler Ultrasound (Required) |
| AI20-045 | ai-cross-checked | Heart rate and rhythm should be documented by cardiac cycle length measurements using Doppler or M-mode. A normal fetal heart rate at mid-gestation is 120 to 180 beats per minute. If bradycardia, tachycardia or an irregular rhythm is found, a detailed assessment of atrial and ventricular contractions should follow. | p. E12, Heart Rate and Rhythm Assessment (Required) |
| AI20-046 | ai-cross-checked | Normal ranges for fetal cardiac measurements are published as percentiles and Z scores based on gestational age or fetal biometry. Required measurements, taken on two-dimensional images, are the aortic and pulmonary valve annuli in systole and the tricuspid and mitral valve annuli in diastole, each as absolute size and compared left with right. | p. E12, Cardiac Biometry (Required) |
| AI20-050 | ai-cross-checked | Besides still images of the grayscale, colour and pulsed Doppler views, these motion clips are required for routine documentation: an axial sweep from the stomach to the upper mediastinum (including the four-chamber view, outflow tracts and three-vessel and trachea view); the four-chamber view, 2D and colour Doppler; the left ventricular outflow tract view, 2D and colour Doppler; the right ventricular outflow tract view, 2D and colour Doppler; the three-vessel and trachea view, 2D and colour Doppler; the sagittal view of the aortic and ductal arches, 2D and colour Doppler. | p. E13, Specific Documentation of Heart Views |
| AI20-051 | ai-cross-checked | Additional motion clips should be considered when a structural or functional anomaly is suspected. Motion clips together with still images are a standard part of every fetal echocardiogram; a complete evaluation cannot be achieved otherwise. | p. E13, Specific Documentation of Heart Views; Documentation |
| AI20-020 | ai-cross-checked | Fetal echocardiography is commonly performed between 18 and 22 weeks of gestation, although some cardiac structures may be better seen before or after that period. Various forms of congenital heart disease may be recognised early in pregnancy, including at the nuchal translucency scan. | p. E7, Technical Considerations |
| AI20-024 | ai-cross-checked | If the heart is poorly seen for technical reasons, it may be necessary to re-examine at a different time in gestation. | p. E8, Technical Considerations |

### F1: A second statement: AIUM 2020 on equipment and settings

- Everything above follows ASE 2023 and the ISUOG screening guideline. AIUM 2020 is a US practice parameter for the same examination; this section sets out what it says on equipment and settings, labelled by source.  [framing]
- AIUM 2020: the system should provide M-mode, pulsed Doppler, and power or colour Doppler. Sector, curvilinear and endovaginal probes are used. Three- and four-dimensional imaging and continuous-wave Doppler are optional, where clinically relevant.  [AI20-060]
- AIUM 2020: use the highest clinically appropriate frequency within ALARA; resolution trades against penetration. From the abdomen, 1 to 9 MHz are usable depending on maternal habitus; endovaginal scans should use 5 MHz or higher.  [AI20-061]
- AIUM 2020: favour a high frame rate - a narrow field, small depth, a single focus and a narrow colour box - within ALARA, and magnify so that the heart fills about one third of the sector.  [AI20-023]
- AIUM 2020 calls three- and four-dimensional imaging, tissue Doppler and continuous-wave Doppler adjunctive. Tricuspid annular plane systolic excursion and the sphericity index have been reported, but their clinical role should be considered investigational.  [AI20-049]
- AIUM 2020: maternal obesity, fetal position and advanced gestation can limit the examination, especially in the third trimester. Probe placement, adequate pressure and a change in the mother's position may improve the image.  [AI20-021, AI20-022]

**F1-Q16** According to AIUM 2020, about how much of the sector display should the heart fill?

* About one third
- All of it
- About one tenth
- It does not matter

Explanation: AIUM 2020 advises magnifying so the heart fills about one third of the sector, with settings that favour a high frame rate.  [AI20-023]

**F1-Q17** How does AIUM 2020 describe tricuspid annular plane systolic excursion and the sphericity index?

* Reported, but their clinical role should be considered investigational
- Required in every study
- Replacements for qualitative function assessment
- Not mentioned

Explanation: AIUM 2020 says both have been reported but their role in clinical care should be considered investigational.  [AI20-049]

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AI20-060 | ai-cross-checked | The ultrasound system should provide M-mode, pulsed Doppler and power or colour Doppler. Sector, curvilinear and endovaginal transducers are used; three- and four-dimensional technology and continuous-wave Doppler are optional if clinically relevant. | p. E13, Equipment Specifications |
| AI20-061 | ai-cross-checked | The transducer should operate at the highest clinically appropriate frequency within ALARA. Resolution trades off against penetration: from the anterior abdominal wall frequencies of 1 to 9 MHz are usable depending on maternal habitus, and endovaginal scans should use 5 MHz or higher. | p. E13, Equipment Specifications |
| AI20-023 | ai-cross-checked | System settings should favour a high frame rate (for example a narrow field of view, small imaging depth, single focus and a narrow colour Doppler region of interest) within the ALARA principle. Magnification should be adjusted so that the heart fills about one third of the sector display. | pp. E7-E8, Technical Considerations |
| AI20-049 | ai-cross-checked | Three- and four-dimensional ultrasound, tissue Doppler and continuous-wave Doppler are adjunctive. Tricuspid annular plane systolic excursion and the sphericity index have been reported, but their role in clinical care should be considered investigational. | p. E12, Complementary Imaging Strategies |
| AI20-021 | ai-cross-checked | Maternal obesity, fetal position and advanced gestation can limit a detailed examination through poor penetration and posterior acoustic shadowing, especially in the third trimester. | p. E7, Technical Considerations |
| AI20-022 | ai-cross-checked | Image quality and fetal position may be improved by optimising transducer placement on the maternal abdomen, applying adequate transducer pressure and changing the mother's position. | p. E7, Technical Considerations |

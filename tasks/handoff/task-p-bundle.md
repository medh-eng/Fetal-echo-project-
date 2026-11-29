# Task P bundle: audit seventeen video outlines

Auditor must not be Claude.

## Instructions

Claude wrote video outlines (shot list and narration) for 17 units: XA2, XA6, XB1, XB2, XB3, XB4, XB5, XB8, XB9, XC1, XC5, XC7, XC8, Z1, Z2, Z3, Z5.
Each beat must say nothing that its cited claims do not support. Narration is spoken and short, so check hardest for lost qualifiers.
For every beat, check:
1. Added fact, number, direction or strength not in the cited claims (a build script already checks numbers; check meaning).
2. A lost qualifier: "may", "reported", "suggested", "historical", "AHA 2014", "one series", "not a rule-out", "the teams decide".
3. A recommendation that sounds stronger spoken than written (for example "should consider" becoming "do").
4. XC7: nothing about stopping or changing a medicine; the disputed AH14-005 item absent; the diabetes overlap stated, not resolved.
5. Any shot that could show fetal sex, a patient, or identifying detail.
Output: a table (unit, beat, finding, suggested fix), then per unit "Nothing left to fix" or the list. Use nothing from memory.

---
## XA2 Genetics of congenital heart disease and the work-up after diagnosis

Video: "An abnormal heart: look at the genes, then the whole fetus", 6 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Text card: 'AHA 2014: about 15% of infants with heart disease have a chromosomal abnormality' | In the AHA 2014 figures, about 15% of infants with heart disease have a recognisable chromosomal abnormality. Most of these are aneuploidies, such as trisomies 21, 13 and 18, and monosomy X. | AH14-100 |
| 2 | Diagram: two bars, infants and fetuses, labelled 'AHA 2014, series of that period' | AHA 2014 also summarised fetal series. Abnormal karyotypes were found in 30% to 40% of fetuses with heart disease in most series, probably because affected fetuses die more often before birth. For heart disease that looks isolated on ultrasound, it gave a risk of at least 15% to 30%. | AH14-101, AH14-102 |
| 3 | Archive clip (to be chosen, anonymised): four-chamber view of an atrioventricular septal defect | Ventricular and atrioventricular septal defects are the lesions most often associated with an abnormal karyotype. AHA 2014 reported trisomy 21 in 50% to 70% of fetuses with atrioventricular septal defect and normal situs. | AH14-108, AH14-109 |
| 4 | Archive clip: three-vessel-and-trachea view with a right aortic arch; then the thymus outlined | Conotruncal lesions and a right aortic arch are associated with 22q11 deletion. Image the arch and the thymus. ASE 2023 puts the risk above 50% in common arterial trunk with a right aortic arch. | AH14-110, AS23-313, AS23-350 |
| 5 | Text card: 'Rarely aneuploid is not never' | AHA 2014 says heterotaxy, D-transposition, corrected transposition and pulmonary atresia with intact septum are rarely aneuploid, and parents should still be offered testing. Its table lists 0% for transposition and for heterotaxy: none reported in those series, not proof of zero risk and not a rule-out. | AH14-107, AH14-112 |
| 6 | Presenter to camera | So recommend genetic testing and counselling for every fetus with a heart malformation. Before microarray, explain that it may find variants of unknown significance, and that it cannot detect balanced rearrangements. | AH14-103, AH14-105, AH14-106 |
| 7 | Labelled anatomy diagram of the fetal survey (no scan footage) | A detailed survey of all fetal anatomy by an expert operator is recommended for every fetus with heart disease. Repeat assessment may be appropriate, because some anomalies may only become detectable later. | AH14-116 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AH14-100 | ai-cross-checked | About 15% of infants with heart disease have a recognisable chromosomal abnormality, mostly aneuploidies such as trisomies 21, 13 and 18 and monosomy X. | Extracardiac Assessment of the Fetus With CHD, Genetic Abnormalities and CHD, p. 2206 |
| AH14-101 | ai-cross-checked | Fetuses with heart disease have abnormal karyotypes in 30% to 40% in most series, more than infants, likely because of higher mortality in utero. | Extracardiac Assessment of the Fetus With CHD, p. 2206 |
| AH14-102 | ai-cross-checked | Isolated heart disease diagnosed by ultrasound carries a risk of chromosomal abnormality of at least 15% to 30%. | Extracardiac Assessment of the Fetus With CHD, Genetic Testing of Fetuses With CHD, p. 2207 |
| AH14-108 | ai-cross-checked | Ventricular and atrioventricular septal defects are the lesions most often associated with an abnormal karyotype. | Extracardiac Assessment of the Fetus With CHD, p. 2207 |
| AH14-109 | ai-cross-checked | Of fetuses with atrioventricular septal defect and normal situs, 50% to 70% have trisomy 21. | Extracardiac Assessment of the Fetus With CHD, p. 2207 |
| AH14-110 | ai-cross-checked | Conotruncal lesions and right aortic arch are associated with 22q11 deletion. | Extracardiac Assessment of the Fetus With CHD, p. 2207 |
| AS23-313 | ai-cross-checked | Imaging the arch and the thymus allows counselling tailored to the risk of 22q11 deletion. | IV.C.iii Lesions with a VSD and Overriding Great Vessel, p. 714 |
| AS23-350 | ai-cross-checked | In common arterial trunk, a right aortic arch is associated with a risk of 22q11 deletion above 50%. | Table 13 (lesion-specific evaluation), p. 707 |
| AH14-107 | ai-cross-checked | Heterotaxy, D-transposition, congenitally corrected transposition and pulmonary atresia with intact septum are rarely aneuploid, but parents should still be offered testing. | Extracardiac Assessment of the Fetus With CHD, Genetic Abnormalities Associated With CHD, p. 2207 |
| AH14-112 | ai-cross-checked | Table 10 gives a risk of aneuploidy of 46-73% with atrioventricular septal defect, 7-39% with tetralogy of Fallot, 19-78% with common arterial trunk, 4-9% with hypoplastic left heart, and 0% with transposition and with heterotaxy. | Table 10, p. 2207 |
| AH14-103 | ai-cross-checked | Genetic testing and counselling should be recommended for all fetuses with a cardiac malformation, with or without other anomalies. | Extracardiac Assessment of the Fetus With CHD, Genetic Testing of Fetuses With CHD, p. 2207 |
| AH14-105 | ai-cross-checked | Microarray testing may reveal variants of unknown significance, and this should be disclosed before testing; it cannot detect balanced rearrangements. | Extracardiac Assessment of the Fetus With CHD, Available Genetic Testing, pp. 2206-2207 |
| AH14-106 | ai-cross-checked | Whether microarray should replace routine cytogenetic testing was debated at the time of writing. | Extracardiac Assessment of the Fetus With CHD, p. 2206 |
| AH14-116 | ai-cross-checked | A detailed survey of all fetal anatomy, by an expert operator, is recommended for every fetus diagnosed with heart disease; some anomalies may only be detectable later, so repeat assessment may be appropriate. | Extracardiac Assessment of the Fetus With CHD, Fetal Survey, p. 2208 |

---
## XA6 Biometry and Z-scores

Video: "Measure, then compare", 5 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Archive clip: four-chamber view with a clean heart-rate overlay only (machine header removed) | Heart rate and rhythm should be documented in every fetal echocardiogram, alongside the valve annulus measurements. | AS23-150 |
| 2 | Still: transverse chest, cardiac and thoracic areas traced | A complete study needs a measured cardiothoracic area ratio. The guideline lists it as prognostic in twin-twin transfusion, anaemia and several chest and tumour conditions. | AS23-044, AS23-167 |
| 3 | Still: four-chamber view with the cardiac axis line drawn | Assess the cardiac axis in two dimensions. Measuring the angle is optional. | AS23-043 |
| 4 | Still: semilunar valve annulus with the cardiac phase labelled (no caliper placement taught) | The aortic and pulmonary annuli are listed as measured at end-diastole or early systole. | AS23-168 |
| 5 | Diagram: a bell curve with the mean and standard deviations marked | Compare the measurements made in every study with published or internal normal values. Fetal cardiac measurements are typically converted to Z-scores: the deviation from the mean in standard deviations, adjusted for gestational age. | AS23-155, AS23-152 |
| 6 | Text card: 'Several equations, each with limits' | Several Z-score equations are published. Some use biparietal diameter and femur length instead of gestational age. The guideline sets out the strengths and weaknesses of each. | AS23-153, AS23-154 |
| 7 | Presenter to camera | For specific structural defects, make the additional measurements suited to that defect. Optional measurements, especially when something is abnormal, are not limited to the standard list. | AS23-151, AS23-156 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AS23-150 | ai-cross-checked | Fetal heart rate and rhythm should be documented in every fetal echocardiogram, alongside the valve annulus measurements. | III.F Cardiac Biometry and Measurement Data, p. 689 |
| AS23-044 | expert-verified | A complete study requires a measured cardiac-to-thoracic area ratio. | III.E. Standard Views and Imaging Planes, Table 3, cardiac size row, p. 686; III.F, Table 4, p. 690 |
| AS23-167 | ai-cross-checked | The cardiothoracic ratio is a required measurement; it is also prognostic in twin-twin transfusion, anaemia, sacrococcygeal teratoma, CPAM and congenital high airway obstruction. | Table 4, p. 690 |
| AS23-043 | expert-verified | The cardiac axis must be assessed in two dimensions. Measuring the angle is optional. | III.E. Standard Views and Imaging Planes, Table 3, cardiac axis row, p. 686 |
| AS23-168 | ai-cross-checked | Aortic and pulmonary annuli are listed as measured at end-diastole or early systole, with the valve open or closed. | Table 4, semilunar valve row, p. 691 |
| AS23-155 | ai-cross-checked | Measurements made in every study should be compared with published or internal normal values. | Table 4 (measurements), footnote, p. 692 |
| AS23-152 | ai-cross-checked | Fetal cardiac measurements are typically converted to Z-scores, which express the deviation from the mean in standard deviations, adjusted for gestational age. | III.F Cardiac Biometry and Measurement Data, p. 689 |
| AS23-153 | ai-cross-checked | Several published Z-score equations exist; some alternative formulas use biparietal diameter and femur length instead of gestational age. | III.F Cardiac Biometry and Measurement Data, p. 689 |
| AS23-154 | ai-cross-checked | Table 5 lists the published fetal cardiac Z-score equations with their strengths and weaknesses. | Table 5, p. 693; referred to in III.F, p. 689 |
| AS23-151 | ai-cross-checked | Additional cardiac and vessel measurements should be made for specific structural defects; Table 4 lists them. | III.F Cardiac Biometry and Measurement Data, p. 689 |
| AS23-156 | ai-cross-checked | Optional measurements, especially when abnormalities are found, are not limited to those listed in Table 4. | Table 4 (measurements), footnote, p. 692 |

---
## XB1 Lesion atlas: septal and atrioventricular lesions (AVSD, common valve, straddling, VSD)

Video: "The crux: septal and atrioventricular valve lesions", 7 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Archive clip: normal four-chamber view, septum perpendicular to the beam, the offset at the crux marked | Start with the four-chamber view, the atrioventricular septum at right angles to the beam. At the crux, look for two separate valves with offset. | AS23-240, AS23-273 |
| 2 | Archive clip: atrioventricular septal defect, valves at one level | Absent offset, or valves at the same level, with a large atrial or ventricular septal defect, is a clue to a common atrioventricular valve. | AS23-258 |
| 3 | Archive clip: left atrioventricular valve en face; then atrial and ventricular septa | Look at the left valve en face for a cleft or a common orifice. Check the atrial septum for a primum defect, and the ventricular septum for an inlet defect. | AS23-251, AS23-252 |
| 4 | Archive clip: colour Doppler of a regurgitant common valve | Use colour Doppler for regurgitation. In an unbalanced defect it may progress. | AS23-256, AS23-236 |
| 5 | Diagram, two labelled panels: valve area over each ventricle in diastole (parasagittal view); right-to-left inflow angle (apical four-chamber view) | Balance can be measured. The valve area over each ventricle can be measured in diastole from a parasagittal view. On the apical four-chamber view, a smaller right-to-left inflow angle means greater imbalance. With features of an unbalanced defect, consider atrial isomerism. | AS23-253, AS23-254, AS23-235 |
| 6 | Archive clip: straddling valve, chordae crossing the defect | In a straddling valve, chordae pass through the septal defect into the other ventricle. Clips and live scanning show this better than stills. It may make closing the defect impossible. | AS23-270, AS23-278, AS23-277 |
| 7 | Presenter to camera | Atrioventricular junction lesions may be isolated, often with aneuploidy such as trisomy 21, or complex. Evaluate every cardiac structure. With a common valve, look on purpose for additional septal defects. | AS23-249, AS23-239, AS23-260 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AS23-240 | ai-cross-checked | The four-chamber view is the starting point, with the atrioventricular septum aligned perpendicular to the beam to define valve morphology. | IV.C.ii AV valve abnormalities, General Imaging Approach, p. 712 |
| AS23-273 | ai-cross-checked | A complex atrioventricular junction is suspected when the four-chamber view does not show two separate atrioventricular valves with offset at the crux. | Table 13 (lesion-specific evaluation), p. 706 |
| AS23-258 | ai-cross-checked | A common atrioventricular valve is suspected when the crux lacks offset or the atrioventricular valves appear at the same level, with large atrial or ventricular septal defects. | Table 13 (lesion-specific evaluation), p. 706 |
| AS23-251 | ai-cross-checked | In suspected atrioventricular septal defect, the left atrioventricular valve should be examined en face for a cleft or common orifice. | IV.C.ii AV Septal Defects, p. 712 |
| AS23-252 | ai-cross-checked | In suspected atrioventricular septal defect, the atrial septum should be checked for a primum defect and the ventricular septum for an inlet defect. | IV.C.ii AV Septal Defects, p. 712 |
| AS23-256 | ai-cross-checked | In atrioventricular septal defect, valve regurgitation should be assessed with colour Doppler. | IV.C.ii General Imaging Approach, p. 712; Table 13, common AV valve, p. 706 |
| AS23-236 | ai-cross-checked | In unbalanced atrioventricular septal defect, regurgitation of the common valve may be progressive. | Table 13 (lesion-specific evaluation), p. 705 |
| AS23-253 | ai-cross-checked | The valve area over each ventricle can be measured in diastole from a parasagittal view to derive an atrioventricular valve index. | IV.C.ii AV Septal Defects, p. 712; Figure 23 |
| AS23-254 | ai-cross-checked | The right-to-left ventricular inflow angle can be measured from an apical four-chamber view; a smaller angle indicates greater imbalance. | IV.C.ii AV Septal Defects, p. 712; Figure 24, pp. 712-713 |
| AS23-235 | ai-cross-checked | With features of an unbalanced atrioventricular septal defect, right or left atrial isomerism (heterotaxy) should be considered. | Table 13 (lesion-specific evaluation), p. 705 |
| AS23-270 | ai-cross-checked | In a straddling atrioventricular valve, chordae pass through a ventricular septal defect and attach in the opposite ventricle. | IV.C.ii Straddling/Overriding AV Valves and Crisscross Heart, pp. 712-713 |
| AS23-278 | ai-cross-checked | The anatomy of straddling valves is shown better with video clips and live scanning than with still images. | Figure 25 caption, p. 714 |
| AS23-277 | ai-cross-checked | A straddling or overriding atrioventricular valve may make closure of the ventricular septal defect impossible and may require a single-ventricle approach. | IV.C.ii Straddling/Overriding AV Valves and Crisscross Heart, pp. 712-713 |
| AS23-249 | ai-cross-checked | Lesions of the atrioventricular junction may be isolated (often with aneuploidy, including trisomy 21) or complex, with multiple associated defects. | IV.C.ii opening, p. 704 |
| AS23-239 | ai-cross-checked | With an atrioventricular valve abnormality, all cardiac structures, including ventricular size and function and the balance of the atrioventricular junction over the ventricles, should be evaluated. | IV.C.ii Key Points, p. 713 |
| AS23-260 | ai-cross-checked | With a common atrioventricular valve, additional ventricular septal defects may be missed unless specifically looked for. | Table 13 (lesion-specific evaluation), p. 706 |

---
## XB2 Lesion atlas: left heart (aortic stenosis, HLHS, mitral, coarctation)

Video: "Left heart obstruction: the signs that it is critical", 7 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Archive clip: asymmetric four-chamber view, then an abnormal three-vessel view | Progressive obstruction of a semilunar valve is suspected when the four chambers are asymmetric or the three-vessel view is abnormal. | AS23-356 |
| 2 | Archive clip: colour Doppler of the transverse arch with reversed flow | In aortic stenosis, reversed flow in the transverse aortic arch predicts severe obstruction. Retrograde flow in the arch on the side of the obstructed valve heralds critical obstruction at any gestation. If it is absent at first, look again through the pregnancy. | AS23-405, AS23-413 |
| 3 | Archive clip: left ventricle with bright endocardium; end-diastolic diameter and length labelled separately | Assess the left ventricle: its size, whether it forms the apex, hypertrophy, fibroelastosis and function. With severe dysfunction, aortic Doppler may not show how severe the stenosis is. | AS23-407, AS23-413 |
| 4 | Archive clip: hypoplastic left heart on the four-chamber view; then the ascending aorta | Hypoplastic left heart: a small left ventricle with mitral and aortic stenosis or atresia. Check aortic valve patency, the size of the ascending aorta, and the direction of flow in the distal transverse arch. | AS23-231, AS23-232 |
| 5 | Archive clip: pulsed-wave Doppler of a pulmonary vein, forward and reverse velocity-time integrals shaded and labelled | In hypoplastic left heart, measure the pulmonary venous forward-to-reverse velocity-time integral ratio at every study, the last near term. A ratio below 3 predicts inadequate left atrial egress. | AS23-221, AS23-220, AS23-222 |
| 6 | Archive clip: colour Doppler of mitral regurgitation | Any degree of mitral regurgitation in the fetus is abnormal. When it is present, consider left ventricular outflow obstruction. | AS23-264, AS23-265 |
| 7 | Archive clip: three-vessel-and-trachea view with a small transverse aorta beside the ductal arch | Coarctation is suspected with a right ventricle larger than the left, an ascending aorta smaller than the superior vena cava, and a small transverse arch and isthmus; isolated coarctation when the transverse aorta is smaller than the ductal arch. Prenatal diagnosis has substantial false positives and false negatives. | AS23-443, AS23-446, AS23-444 |
| 8 | Text card: 'Stenosis suspected: serial studies. Semilunar stenosis present: ductal arch, aortic arch and atrial flow at every study' | From the time stenosis is suspected, follow serially. Once semilunar stenosis is present, document flow direction in the ductal and aortic arches and at the atrial septum at every study. | AS23-408, AS23-409, AS23-410 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AS23-356 | ai-cross-checked | Progressive semilunar valve obstruction is suspected when the three-vessel view is abnormal or the four chambers are asymmetric. | Table 13, category heading, p. 708 |
| AS23-405 | ai-cross-checked | Retrograde flow in the arch on the same side as the obstructed valve heralds critical obstruction at any gestational age; if absent at first, it should be looked for repeatedly through the pregnancy. | IV.C.iv Semilunar Valve Obstruction with an Intact Ventricular Septum, pp. 715-716; Figure 28 |
| AS23-413 | ai-cross-checked | In aortic stenosis, aortic valve Doppler may not reflect severity when left ventricular dysfunction is severe; reversed flow in the transverse arch predicts severe obstruction. | Table 13 (lesion-specific evaluation), p. 708 |
| AS23-407 | ai-cross-checked | Ventricular size (end-diastolic diameter and length), whether the ventricle forms the apex, hypertrophy, endocardial fibroelastosis and systolic and diastolic function help judge severity and suitability for prenatal intervention. | IV.C.iv Semilunar Valve Obstruction with an Intact Ventricular Septum, pp. 715-716 |
| AS23-231 | ai-cross-checked | Hypoplastic left heart syndrome shows a small left ventricle on the four-chamber view with mitral and aortic stenosis or atresia. | Table 13 (lesion-specific evaluation), p. 705 |
| AS23-232 | ai-cross-checked | In hypoplastic left heart syndrome, aortic valve patency, ascending aorta size, the transverse arch and the direction of flow in the distal transverse arch should be assessed. | Table 13 (lesion-specific evaluation), p. 705 |
| AS23-221 | ai-cross-checked | The pulmonary venous forward-to-reverse velocity-time integral ratio is used to detect left atrial hypertension. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 |
| AS23-220 | ai-cross-checked | In hypoplastic left heart syndrome, the pulmonary venous forward-to-reverse velocity-time integral ratio should be measured at every fetal echocardiogram, the last measurement near term. | IV.C.i Key Points, p. 704 |
| AS23-222 | ai-cross-checked | In hypoplastic left heart syndrome, a pulmonary venous forward-to-reverse velocity-time integral ratio below 3 predicts inadequate left atrial egress and a greater likelihood of emergency atrial septoplasty in the newborn. | Table 13 (lesion-specific evaluation), HLHS row, p. 705 |
| AS23-264 | ai-cross-checked | Isolated mitral dysplasia and mitral arcade cause significant mitral regurgitation; any degree of mitral regurgitation in the fetus is abnormal. | IV.C.ii Congenital Mitral Valve Abnormalities, p. 712 |
| AS23-265 | ai-cross-checked | When mitral regurgitation is present, associated left ventricular outflow obstruction should be considered. | IV.C.ii Congenital Mitral Valve Abnormalities, p. 712 |
| AS23-443 | ai-cross-checked | Coarctation is suggested by a right ventricle larger than the left, an ascending aorta smaller than the superior vena cava, and a small transverse arch and isthmus. | Table 13 (lesion-specific evaluation), p. 709 |
| AS23-446 | ai-cross-checked | Isolated coarctation is suspected when the transverse aorta is smaller than the ductal arch. | Figure 30D caption, p. 718 |
| AS23-444 | ai-cross-checked | Prenatal diagnosis of coarctation has substantial false-positive and false-negative rates. | Table 13 (lesion-specific evaluation), p. 709 |
| AS23-408 | ai-cross-checked | Serial evaluation should be performed when valve stenosis is suspected, including ventricular size and function and endocardial fibroelastosis. | IV.C.iv Key Points (semilunar obstruction), p. 716 |
| AS23-409 | ai-cross-checked | Ductal and aortic arch flow direction must be documented at every examination; abnormal direction heralds critical obstruction after birth. | IV.C.iv Key Points (semilunar obstruction), p. 716 |
| AS23-410 | ai-cross-checked | Atrial septal flow direction must be documented at every examination when semilunar valve stenosis is present. | IV.C.iv Key Points (semilunar obstruction), p. 716 |

---
## XB3 Lesion atlas: right heart (pulmonary stenosis and atresia, Ebstein anomaly, tricuspid dysplasia)

Video: "The right heart: obstruction and regurgitation", 6 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Archive clip: four-chamber view with a large right atrium and a small, thick right ventricle | In pulmonary stenosis, the right atrium may be enlarged and the right ventricle smaller than the left, hypertrophied, with reduced function. Or the four-chamber view may look normal, and reversed colour flow may be seen in the ductus or main pulmonary artery on the three-vessel view. | AS23-418 |
| 2 | Archive clip: reversed colour flow in the ductus | Reversed ductal flow suggests the circulation depends on the duct. | AS23-420 |
| 3 | Archive clip: low-velocity colour of the right ventricular wall, to-and-fro flow | With atresia or near-atresia and a small right ventricle, look for coronary fistulae: to-and-fro flow in the wall or septum on low-velocity colour. | AS23-421 |
| 4 | Archive clip: Ebstein anomaly, displaced tricuspid valve on four-chamber and short-axis views | Ebstein anomaly or tricuspid dysplasia: the first clue is a large right atrium. Valve anatomy on the four-chamber and short-axis views clarifies it. | AS23-424, AS23-425 |
| 5 | Archive clips: pulsed-wave and continuous-wave Doppler of the tricuspid jet, each labelled; then the ductus | Use pulsed- and continuous-wave Doppler of the regurgitant jet to exclude primary pulmonary obstruction and gauge right ventricular systolic pressure. In severe tricuspid disease the ventricle may be unable to open the pulmonary valve. Structural or functional pulmonary atresia here always comes with retrograde ductal flow, which can appear at any point, so record ductal flow serially. | AS23-427, AS23-428, AS23-429 |
| 6 | Diagram: a heart growing larger across three scans | Severe regurgitation is a volume load the fetus tolerates poorly. Cardiomegaly can progress to heart failure and hydrops. It may worsen with time, so follow it. | AS23-438, AS23-437, AS23-440 |
| 7 | M-mode strip with an atrial ectopic beat marked | And check the rhythm. Atrial ectopy and supraventricular tachyarrhythmias are common. | AS23-434 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AS23-418 | ai-cross-checked | Pulmonary stenosis may show right atrial enlargement and a right ventricle smaller than the left, hypertrophied and with reduced function, but the four-chamber view may look normal; reversed colour flow in the ductus or main pulmonary artery may be seen on the three-vessel view. | Table 13 (lesion-specific evaluation), p. 708 |
| AS23-420 | ai-cross-checked | Reversed ductal flow suggests ductal dependence. | Table 13 (lesion-specific evaluation), pulmonary stenosis row, p. 708 |
| AS23-421 | ai-cross-checked | Pulmonary valve atresia or near-atresia with a small right ventricle can be associated with coronary artery fistulae, suspected when to-and-fro flow is seen in the right ventricular free wall or septum with low-velocity colour Doppler. | IV.C.iv Semilunar Valve Obstruction with an Intact Ventricular Septum, p. 716; Table 13, pulmonary stenosis, other key points, p. 708 |
| AS23-424 | ai-cross-checked | Significant right atrial dilatation, with or without right ventricular dilatation, is the first clue to Ebstein anomaly or tricuspid valve dysplasia. | IV.C.iv Severe Atrioventricular and Semilunar Valve Regurgitation, pp. 716-717 |
| AS23-425 | ai-cross-checked | Tricuspid valve anatomy on the four-chamber and short-axis views clarifies the diagnosis of Ebstein anomaly or tricuspid dysplasia. | IV.C.iv Severe Atrioventricular and Semilunar Valve Regurgitation, pp. 716-717 |
| AS23-427 | ai-cross-checked | Pulsed- and continuous-wave Doppler of the tricuspid regurgitant jet is critical to exclude primary pulmonary obstruction and to gauge right ventricular systolic pressure. | IV.C.iv Severe Atrioventricular and Semilunar Valve Regurgitation, pp. 716-717 |
| AS23-428 | ai-cross-checked | In severe tricuspid disease, the right ventricle may be unable to exceed systemic pressure and open the pulmonary valve (functional pulmonary atresia). | IV.C.iv Severe Atrioventricular and Semilunar Valve Regurgitation, pp. 716-717 |
| AS23-429 | ai-cross-checked | Structural or functional pulmonary atresia in severe tricuspid disease is always associated with retrograde ductal flow, which can develop at any point and must be documented serially. | IV.C.iv Severe Atrioventricular and Semilunar Valve Regurgitation, pp. 716-717 |
| AS23-438 | ai-cross-checked | Significant atrioventricular or semilunar regurgitation imposes a volume load that the fetal circulation tolerates poorly, causing progressive cardiomegaly. | IV.C.iv Severe Atrioventricular and Semilunar Valve Regurgitation, pp. 716-717 |
| AS23-437 | ai-cross-checked | Severe tricuspid regurgitation with progressive cardiomegaly can evolve into heart failure and hydrops. | Figure 29 caption, p. 718 |
| AS23-440 | ai-cross-checked | Valve regurgitation should be followed serially, because it may worsen with advancing gestation. | IV.C.iv Key Points (regurgitation), p. 717 |
| AS23-434 | ai-cross-checked | Rhythm should be assessed in Ebstein anomaly and tricuspid dysplasia, because atrial ectopy and supraventricular tachyarrhythmias are common. | IV.C.iv Severe Atrioventricular and Semilunar Valve Regurgitation, pp. 716-717 |

---
## XB4 Lesion atlas: conotruncal lesions (tetralogy, transposition, DORV, common trunk)

Video: "Conotruncal lesions: when the four chambers look normal", 8 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Split screen: normal four-chamber view / abnormal outflow view of the same case | Outflow lesions often leave the four-chamber view almost normal. Find them on the outflow, three-vessel and three-vessel-and-trachea views. | AS23-300 |
| 2 | Diagram: cardiac axis with 30 and 60 degree lines | With normal four chambers, any one of three clues can raise suspicion: an axis below 30 or above 60 degrees, a left outflow view that is abnormal or cannot be obtained, or an abnormal three-vessel view. | AS23-352 |
| 3 | Archive clip: ventricular septal defect with an overriding vessel | A ventricular septal defect with an overriding great vessel has a differential diagnosis, including tetralogy, pulmonary atresia with septal defect, double-outlet right ventricle and common arterial trunk. | AS23-304 |
| 4 | Archive clip: tetralogy, branch pulmonary arteries traced to their origins; then their size measured | In tetralogy, the branch pulmonary arteries must be identified at their origins. Measure the branch arteries, the pulmonary annulus serially, and the infundibulum. Ductal flow direction at 28 weeks predicts the need for neonatal intervention. | AS23-311, AS23-315, AS23-316 |
| 5 | Archive clip: posterior great artery arising from the left ventricle, its ventricular origin labelled | A posterior pulmonary artery from the left ventricle is seen in both D-transposition and corrected transposition. | AS23-328 |
| 6 | Archive clip: sagittal view of the foramen ovale | In every fetus with D-transposition, assess the patency of the foramen ovale late in gestation. Plan delivery where the atrial communication can be enlarged if shunting is inadequate. | AS23-330, AS23-329 |
| 7 | Archive clip: corrected transposition with tricuspid regurgitation; then an M-mode strip | In corrected transposition, watch the tricuspid valve and the rhythm. Heart block can arise before birth. Offer serial studies. | AS23-354, AS23-338, AS23-339 |
| 8 | Archive clip: common arterial trunk with truncal regurgitation; then the arch and thymus | In common arterial trunk, significant truncal valve regurgitation can affect survival in utero. ASE 2023 puts the risk of 22q11 deletion above 50% with a right arch, so image the arch and the thymus. | AS23-347, AS23-350, AS23-313 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AS23-300 | ai-cross-checked | Outflow tract lesions are found at screening with the outflow, three-vessel and three-vessel-and-trachea views, and often show little abnormality on the four-chamber view. | IV.C.iii Look-Alike Outflow Tract Lesions, p. 713 |
| AS23-352 | ai-cross-checked | Outflow tract lesions with a normal four-chamber view are suspected when the cardiac axis is abnormal (below 30° or above 60°), the left ventricular outflow view is abnormal or not obtainable, or the three-vessel view is abnormal. | Table 13, outflow tract category heading, p. 707 |
| AS23-304 | ai-cross-checked | A ventricular septal defect with an overriding great vessel has a differential diagnosis that includes tetralogy of Fallot, pulmonary atresia with ventricular septal defect, double-outlet right ventricle and common arterial trunk. | IV.C.iii Lesions with a VSD and Overriding Great Vessel, p. 714; Figure 26 |
| AS23-311 | ai-cross-checked | In tetralogy of Fallot the branch pulmonary arteries must be identified at their origins, because discontinuity, segmental stenosis and major aortopulmonary collaterals can coexist with an outflow or ductus that looks patent. | IV.C.iii Lesions with a VSD and Overriding Great Vessel, p. 714 |
| AS23-315 | ai-cross-checked | Additional measurements listed for tetralogy of Fallot are the branch pulmonary arteries, serial pulmonary valve annulus and the infundibulum. | Table 13 (lesion-specific evaluation), p. 707 |
| AS23-316 | ai-cross-checked | In tetralogy of Fallot, ductal direction at 28 weeks predicts the need for neonatal intervention. | Table 13 (lesion-specific evaluation), p. 707 |
| AS23-328 | ai-cross-checked | Both D-transposition and congenitally corrected transposition show a posterior pulmonary artery arising from the left ventricular outflow. | IV.C.iii Lesions with LV Outflow Giving Rise to a Posterior Pulmonary Artery, pp. 714-715; Figure 26 |
| AS23-330 | ai-cross-checked | Any fetus with D-transposition should have the patency of the foramen ovale assessed late in gestation. | IV.C.iii Key Points, p. 715 |
| AS23-329 | ai-cross-checked | A diagnosis of D-transposition should prompt imaging of the atrial septum late in gestation, and delivery where the atrial communication can be enlarged if shunting is inadequate. | IV.C.iii Lesions with LV Outflow Giving Rise to a Posterior Pulmonary Artery, pp. 714-715 |
| AS23-354 | ai-cross-checked | In congenitally corrected transposition, tricuspid displacement and regurgitation are common and affect prognosis; atrioventricular intervals and ventricular septal defect are measured, and serial monitoring for heart block is listed. | Table 13, l-TGA row, p. 708 |
| AS23-338 | ai-cross-checked | In congenitally corrected transposition, rhythm abnormalities including congenital heart block can arise in fetal life and affect survival. | IV.C.iii Lesions with LV Outflow Giving Rise to a Posterior Pulmonary Artery, pp. 714-715 |
| AS23-339 | ai-cross-checked | Serial fetal echocardiography should be offered in congenitally corrected transposition to identify progressive atrioventricular valve regurgitation and rhythm abnormalities, including complete heart block. | IV.C.iii Key Points, p. 715 |
| AS23-347 | ai-cross-checked | Function of the truncal valve, especially significant regurgitation, can affect survival in utero. | IV.C.iii Lesions with a VSD and Overriding Great Vessel, p. 714 |
| AS23-350 | ai-cross-checked | In common arterial trunk, a right aortic arch is associated with a risk of 22q11 deletion above 50%. | Table 13 (lesion-specific evaluation), p. 707 |
| AS23-313 | ai-cross-checked | Imaging the arch and the thymus allows counselling tailored to the risk of 22q11 deletion. | IV.C.iii Lesions with a VSD and Overriding Great Vessel, p. 714 |

---
## XB5 Lesion atlas: arch and vessels (right arch, double arch, aberrant subclavian, ductus)

Video: "Arches and the duct: V, U and the four warning signs", 5 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Archive clip: normal three-vessel-and-trachea view, the V outlined | Normally two arches of similar size form a V to the left of the trachea. | AS23-500 |
| 2 | Diagram: four small panels, one per warning sign | Four signs need a closer look: a size mismatch between the arches, abnormal flow, a U shape, or the superior vena cava separated from the trachea. | AS23-502 |
| 3 | Archive clip: U shape around trachea and oesophagus; colour showing two arches | A U around the trachea and oesophagus raises suspicion of a vascular ring. Exclude aberrant subclavian arteries and a double arch, in which colour shows two arches encircling them. | AS23-503, AS23-504, AS23-508 |
| 4 | Text card: 'Ring: think of the airway' | A vascular ring raises the risk of tracheal anomalies, including complete tracheal rings. | AS23-505 |
| 5 | Archive clip: colour Doppler of an aberrant right subclavian artery behind the oesophagus | An aberrant right subclavian artery runs behind the oesophagus and shows more clearly with colour. Look for it, especially when the side of the arch is abnormal. | AS23-509, AS23-511 |
| 6 | Archive clip: tortuous, pulsatile duct late in pregnancy, measured at its widest | Late in pregnancy, a pulsatile, tortuous duct is a feature of ductal aneurysm. ASE 2023 reports it at 35-40 weeks in 1%-2% of fetuses. It mostly closes spontaneously and is generally a normal variant, but it is associated with connective tissue disorders. | AS23-512, AS23-514, AS23-513 |
| 7 | Presenter to camera | Ductal constriction is associated with non-steroidal anti-inflammatory drugs and certain foods or herbal teas. Isolated constriction can lead to right heart failure and hydrops. | AS23-515, AS23-516 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AS23-500 | ai-cross-checked | On the normal three-vessel-and-trachea view, two arches of similar size form a V to the left of the trachea. | IV.C.v Isolated Arch Abnormalities, p. 717; Figure 30A |
| AS23-502 | ai-cross-checked | A size mismatch between arches, abnormal flow, a U shape, or separation of the superior vena cava from the trachea should prompt evaluation for coarctation, ductal aneurysm, right aortic arch or vascular ring. | IV.C.v Isolated Arch Abnormalities, p. 717 |
| AS23-503 | ai-cross-checked | On the three-vessel-and-trachea view, a U shape around the trachea and oesophagus, instead of a V, is the key sign of a vascular ring. | Table 13 (lesion-specific evaluation), p. 709 |
| AS23-504 | ai-cross-checked | With a suspected vascular ring, aberrant subclavian arteries and a double aortic arch should be excluded. | Table 13 (lesion-specific evaluation), p. 709 |
| AS23-508 | ai-cross-checked | In double aortic arch, colour Doppler shows two arches encircling the trachea and oesophagus, with the innominate vein passing in front of both. | Figure 30G caption, p. 718 |
| AS23-505 | ai-cross-checked | A vascular ring carries an increased risk of tracheal anomalies, including complete tracheal rings. | Table 13 (lesion-specific evaluation), p. 709 |
| AS23-509 | ai-cross-checked | An isolated aberrant right subclavian artery running behind the oesophagus is seen more clearly with colour Doppler. | Figure 30C caption, p. 718 |
| AS23-511 | ai-cross-checked | Attempts should be made to diagnose an aberrant subclavian artery, especially when an abnormality of arch sidedness is suspected. | IV.C.v Isolated Arch Abnormalities, Key Points, p. 718 |
| AS23-512 | ai-cross-checked | A ductal aneurysm appears late in gestation as a pulsatile, tortuous duct on the three-vessel, three-vessel-and-trachea or sagittal arch views. | Table 13 (lesion-specific evaluation), p. 709 |
| AS23-514 | ai-cross-checked | Ductal aneurysm occurs at 35-40 weeks in 1%-2% of fetuses, mostly closes spontaneously with a low risk of rupture or compression, and is associated with connective tissue disorders. | Table 14 (mechanisms and patterns of progression), pp. 710-711 |
| AS23-513 | ai-cross-checked | A ductal aneurysm should be measured at its widest; it is generally a normal variant with no clinical consequence in the newborn. | Table 13 (lesion-specific evaluation), p. 709 |
| AS23-515 | ai-cross-checked | Ductal constriction occurs in isolation and is associated with cyclo-oxygenase inhibitors (non-steroidal anti-inflammatory drugs) and certain foods or herbal teas; it rarely occurs with structural heart disease. | Table 14 (mechanisms and patterns of progression), pp. 710-711 |
| AS23-516 | ai-cross-checked | Isolated ductal constriction can lead to right heart failure, hydrops and persistent pulmonary hypertension after birth. | Table 14 (mechanisms and patterns of progression), pp. 710-711 |

---
## XB8 Lesion atlas: univentricular hearts

Video: "One ventricle: the complete examination", 6 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Archive clip: axial chest view without two symmetric ventricles | Single ventricle is often detected at routine screening because the four-chamber view is abnormal, and most cases are diagnosed before birth. Suspect single ventricle or ventricular disproportion when the axial chest view clearly lacks two symmetric ventricles. | AS23-200, AS23-225 |
| 2 | Text card labelled 'ASE 2023' with the two incidence figures | ASE 2023 gives hypoplastic left heart, the most common form, at 0.26 per 1,000 live births, and hypoplastic right heart at 0.22 per 1,000 live births. | AS23-203, AS23-204 |
| 3 | Diagram: staged operations, unnumbered, ending in a Fontan connection | Treatment is a series of palliative operations ending in a Fontan connection. Before any prognosis, do a complete, segmental echocardiogram. | AS23-202, AS23-216, AS23-206 |
| 4 | Archive clips: bilateral superior venae cavae; pulmonary veins in colour | Look at the veins: an interrupted inferior vena cava and bilateral superior venae cavae. Assess the pulmonary venous connections, because anomalous drainage affects the surgical approach and outcome. | AS23-207, AS23-208 |
| 5 | Archive clip: colour Doppler of atrioventricular valve regurgitation | Measure the valves and look for regurgitation. Significant regurgitation can affect fetal well-being and the outcome of surgery. | AS23-209, AS23-219, AS23-210 |
| 6 | Archive clip: retrograde flow in the arch | Retrograde flow in the aortic or ductal arch is perhaps the most powerful sign that prostaglandin will be needed after birth. | AS23-213 |
| 7 | M-mode strip of a slow ventricular rate labelled 'rhythm component', beside a text card: left atrial isomerism and atrioventricular discordance | Bradyarrhythmia together with left atrial isomerism and discordant atrioventricular connections carries a poor prognosis and a high risk of death in utero. | AS23-214 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AS23-200 | ai-cross-checked | Single-ventricle heart disease is often detected at routine screening because of an abnormal four-chamber view, and most cases are diagnosed before birth. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 |
| AS23-225 | ai-cross-checked | Ventricular disproportion or single ventricle is suspected when the axial chest view clearly lacks two symmetric ventricles. | Table 13 (lesion-specific evaluation), category 'SV and ventricular disproportion', p. 705 |
| AS23-203 | ai-cross-checked | Hypoplastic left heart syndrome is the most common form of single ventricle, with an incidence of 0.26 per 1,000 live births. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 |
| AS23-204 | ai-cross-checked | Hypoplastic right heart syndrome has an incidence of 0.22 per 1,000 live births. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 |
| AS23-202 | ai-cross-checked | Single-ventricle heart disease needs a series of palliative operations ending in a total cavopulmonary (Fontan) connection. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 |
| AS23-216 | ai-cross-checked | A complete fetal echocardiogram must be performed for a suspected single ventricle before a reasonable prognosis can be given. | IV.C.i Key Points, p. 704 |
| AS23-206 | ai-cross-checked | A segmental approach to imaging is recommended in single ventricle to identify important associated findings. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 |
| AS23-207 | ai-cross-checked | In single ventricle, the inferior vena cava should be evaluated for interruption and bilateral superior venae cavae should be looked for. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 (Venous Connections) |
| AS23-208 | ai-cross-checked | In single ventricle, pulmonary venous connections should be assessed, because anomalous drainage affects the surgical approach and outcome. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 (Venous Connections) |
| AS23-209 | ai-cross-checked | In single ventricle the tricuspid or mitral valve may be hypoplastic or atretic, or a common atrioventricular valve may be unbalanced. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 (AV Junctions) |
| AS23-219 | ai-cross-checked | In single ventricle, atrioventricular valve diameter or area should be measured and regurgitation assessed with colour Doppler. | IV.C.i Key Points, p. 704 |
| AS23-210 | ai-cross-checked | Significant atrioventricular valve regurgitation in single ventricle can affect fetal well-being and postnatal surgical outcome. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 (AV Junctions) |
| AS23-213 | ai-cross-checked | Retrograde flow in the aortic or ductal arch is described as perhaps the single most powerful indicator that prostaglandin will be needed after birth. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 (Ventriculoarterial Junction) |
| AS23-214 | ai-cross-checked | Bradyarrhythmias are associated with left atrial isomerism and discordant atrioventricular connections; the combination carries a poor prognosis and a high risk of death in utero. | IV.C.i Single Ventricles and Assessment for Ductal Dependence, p. 704 (Rhythm, Function, and Morphology) |

---
## XB9 Cardiac tumours, ventricular dysfunction and heart failure

Video: "Tumours, a weak ventricle and heart failure", 4 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Archive clip: one example of a cardiac mass, labelled 'one example' | The effect of a cardiac tumour depends on its type, and on how it affects filling, function and rhythm. | AS23-521 |
| 2 | Text card: 'A usual pattern, not a promise' | ASE 2023 describes rhabdomyomas evolving in the mid-trimester and regressing after 32 weeks. That is a usual pattern, not a promise for one fetus. | AS23-522 |
| 3 | Text card labelled 'AHA 2014' | AHA 2014 advises genetic testing when a tumour is found in mid or late gestation, and reported tuberous sclerosis in over 60%. That is a 2014 figure, not a probability for every tumour. | AH14-111 |
| 4 | Diagram: four routes to a weak ventricle | A weak ventricle can come from myocardial disease, structural disease with volume load, obstruction of both outflows, or arrhythmia. | AS23-523 |
| 5 | Diagram: separate possible routes to heart failure, not joined to the previous panel | Heart failure can come by several routes: ventricular dysfunction with inadequate preload redistribution, volume or pressure overload, arrhythmia, or compression of the heart. | AS23-524 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AS23-521 | ai-cross-checked | The effect of a cardiac tumour depends on its type and on how it affects filling, function and rhythm. | Table 14 (mechanisms and patterns of progression), pp. 710-711 |
| AS23-522 | ai-cross-checked | Rhabdomyomas evolve in the mid-trimester but regress after 32 weeks. | Table 14 (mechanisms and patterns of progression), pp. 710-711 |
| AH14-111 | ai-cross-checked | A cardiac tumour found in mid or late gestation should prompt genetic testing; over 60% of such fetuses have tuberous sclerosis. | Extracardiac Assessment of the Fetus With CHD, p. 2207 |
| AS23-523 | ai-cross-checked | Fetal ventricular dysfunction can result from primary myocardial disease, structural heart disease with volume load, outflow obstruction on both sides, and arrhythmias. | Table 14 (mechanisms and patterns of progression), pp. 710-711 |
| AS23-524 | ai-cross-checked | Fetal heart failure can result from ventricular dysfunction with inadequate preload redistribution, volume or pressure overload, arrhythmia, or compression of the heart. | Table 14 (mechanisms and patterns of progression), pp. 710-711 |

---
## XC1 Assessing cardiac function: the first steps

Video: "Function: the first look", 4 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Presenter to camera | Every fetal echocardiogram includes a qualitative look at systolic and diastolic function. Quantify it when there is concern. | AS23-087, AS23-088 |
| 2 | Separate cropped views: heart, chest, upper abdomen (ending above the pelvis) | First, look for fluid around the heart, in the pleural spaces and in the abdomen. In the second and third trimesters, a small rim of pericardial fluid, 2 mm or less at end-systole, is common and normal. | AS23-118, IS23-027 |
| 3 | Archive clip: colour Doppler with atrioventricular valve regurgitation | Regurgitation through an atrioventricular valve may point to systolic dysfunction. | AS23-090 |
| 4 | Pulsed-wave inflow: two waves, then a single inflow wave (no mechanism labelled) | As diastolic function worsens, the part of the cycle spent filling may shorten, until only a single inflow wave is seen. | AS23-091 |
| 5 | Archive clips: umbilical artery and middle cerebral artery Doppler | A comprehensive assessment of a compromised fetus includes pulsed-wave Doppler of the umbilical and middle cerebral arteries, at the obstetric or the cardiac study. | AS23-095 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AS23-087 | expert-verified | Every fetal echocardiogram must include a qualitative assessment of systolic and diastolic function. | IV.B. Assessment of Fetal Cardiac Functional Abnormalities, Key Points, p. 704 |
| AS23-088 | expert-verified | When findings raise concern about cardiac function or output, quantitative assessment should be performed. | IV.B. Assessment of Fetal Cardiac Functional Abnormalities, Key Points, p. 704 |
| AS23-118 | expert-verified | In the initial survey of a fetal echocardiogram, the examiner looks for fluid around the heart, in the pleural spaces and in the abdomen, and records whether it is present. | III.C Examination Technique, p. 684 |
| IS23-027 | expert-verified | A small amount of pericardial fluid (2 mm or less in thickness at end-systole) is common in the second and third trimesters and is normal; a small hypoechogenic rim around the heart should not be mistaken for an effusion. | Four-chamber view, p. 791 |
| AS23-090 | expert-verified | Atrioventricular valve regurgitation on Doppler may indicate systolic dysfunction. | IV.B. Assessment of Fetal Cardiac Functional Abnormalities, Imaging Tools for Assessing Fetal Cardiac Function, p. 703 |
| AS23-091 | expert-verified | As diastolic function worsens, the fraction of the cardiac cycle spent filling may shorten until only one inflow wave is seen. | IV.B. Assessment of Fetal Cardiac Functional Abnormalities, Figure 19C, p. 702 |
| AS23-095 | expert-verified | A comprehensive assessment of a compromised fetus should include pulsed-wave Doppler of the umbilical and middle cerebral arteries, obtained at either the obstetric or cardiac study. | IV.B. Assessment of Fetal Cardiac Functional Abnormalities, Additional Imaging, p. 703 |

---
## XC5 The heart in twins: twin-twin transfusion

Video: "Twin-twin transfusion: the heart", 4 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Text card labelled 'AHA 2014, historical estimates' | AHA 2014 reported twin-twin transfusion in about 10% to 20% of monochorionic twin pregnancies, and untreated fetal mortality approaching 90% to 100%. These are historical figures, not today's counselling figures. | AH14-215 |
| 2 | Archive clip: recipient twin heart, enlarged with regurgitation | The recipient's heart often shows dysfunction, enlarged chambers, hypertrophy and atrioventricular valve regurgitation. Right outflow problems can develop and may persist after laser. | AH14-216 |
| 3 | Text card with names only: Quintero, Cincinnati, CHOP; 'Quintero: no cardiac findings' | Quintero staging, the system most used, has no cardiac findings. Cardiac scores have been proposed, but whether cardiac findings predict outcome is controversial. | AH14-217, AH14-219 |
| 4 | Presenter to camera | So fetal echocardiography belongs in the assessment. AHA 2014 suggested considering a study 24 to 48 hours after laser for surviving twins. Confirm that against the current fetal therapy protocol. | AH14-218, AH14-220 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AH14-215 | ai-cross-checked | Twin-twin transfusion syndrome occurs in about 10% to 20% of monochorionic twin pregnancies and, untreated, fetal mortality approaches 90% to 100%. | Twin-Twin Transfusion Syndrome, Pathophysiology, p. 2219 |
| AH14-216 | ai-cross-checked | The recipient twin often shows ventricular dysfunction, chamber enlargement, hypertrophy and atrioventricular valve regurgitation; right ventricular outflow abnormalities can develop and may persist after laser therapy. | Twin-Twin Transfusion Syndrome, Cardiac Effects, p. 2219 |
| AH14-217 | ai-cross-checked | Quintero staging is most used clinically but does not include cardiac findings; cardiac scoring systems (Cincinnati, CHOP) have been proposed. | Twin-Twin Transfusion Syndrome, Diagnosis and Hemodynamic Assessment, p. 2219; Tables 17-18 |
| AH14-219 | ai-cross-checked | Whether cardiac findings predict outcome in twin-twin transfusion is controversial. | Twin-Twin Transfusion Syndrome, pp. 2219-2220 |
| AH14-218 | ai-cross-checked | A fetal echocardiogram should be part of the diagnostic assessment and initial management of twin-twin transfusion syndrome. | Twin-Twin Transfusion Syndrome, p. 2220 |
| AH14-220 | ai-cross-checked | A fetal echocardiogram 24 to 48 hours after laser treatment should be considered for surviving twins. | Twin-Twin Transfusion Syndrome, p. 2220 |

---
## XC7 Maternal disease, drugs and exposures: who needs referral

Video: "Mother's health and medicines: who to refer", 4 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Presenter to camera | This video follows the AHA 2014 US recommendations on who to refer. It does not tell you whether to stop or change any medicine. | framing |
| 2 | Text card: 'Referral indicated (Class I)', items appearing one by one | Referral is indicated for pregestational diabetes or diabetes diagnosed in the first trimester, uncontrolled phenylketonuria, SSA or SSB antibodies with a previously affected child, retinoic acid, non-steroidal anti-inflammatory drugs (NSAIDs) in the third trimester, first-trimester rubella, and infection with suspected fetal myocarditis. | AH14-001 |
| 3 | Text card: 'Reasonable (Class IIa)' | Referral is reasonable for SSA or SSB antibodies without an affected child, ACE inhibitors, and pregnancy by assisted reproduction. | AH14-003 |
| 4 | Text card: 'May be considered (Class IIb)' | It may be considered for anticonvulsants, lithium, vitamin A, paroxetine alone among the SSRIs, and NSAIDs in the first or second trimester. | AH14-004 |
| 5 | Text card: 'Not indicated (Class III)' | It is not indicated for gestational diabetes with HbA1c below 6%, SSRIs other than paroxetine, or infection other than rubella with seroconversion only. | AH14-005 |
| 6 | Text card: the two diabetes rows side by side | Note the overlap: diabetes diagnosed in the first trimester is Class I, while gestational diabetes with HbA1c below 6% is Class III. The statement does not say how to read a case that fits both. | AH14-001, AH14-005 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AH14-001 | ai-cross-checked | Referral for fetal cardiac evaluation is indicated for: pregestational diabetes or diabetes diagnosed in the first trimester (Class I, LOE A); uncontrolled phenylketonuria (I, A); SSA/SSB autoantibodies with a previously affected child (I, B); retinoic acid (I, B) or NSAIDs in the third trimester (I, A); first-trimester rubella (I, C); infection with suspected fetal myocarditis (I, C). | Recommendations, Fetal Cardiac Evaluation, p. 2226, recommendation 1 |
| AH14-003 | ai-cross-checked | Referral is reasonable for: SSA/SSB autoantibodies without a previously affected child (Class IIa, LOE B); ACE inhibitors (IIa, B); pregnancy by assisted reproduction (IIa, A); nuchal translucency above the 95th centile (3.0 mm or more) (IIa, A). | Recommendations, Fetal Cardiac Evaluation, p. 2226, recommendation 3 |
| AH14-004 | ai-cross-checked | Referral may be considered for: anticonvulsants (Class IIb, LOE A); lithium (IIb, B); vitamin A (IIb, B); SSRIs, paroxetine only (IIb, A); NSAIDs in the first or second trimester (IIb, B); CHD in a second-degree relative (IIb, B); abnormality of the umbilical cord, placenta or intra-abdominal veins (IIb, C). | Recommendations, Fetal Cardiac Evaluation, p. 2226, recommendation 4 |
| AH14-005 | ai-cross-checked | Referral is not indicated for: gestational diabetes with HbA1c below 6% (Class III, LOE B); SSRIs other than paroxetine (III, A); vitamin K agonists, as printed, although a fetal survey is recommended (III, B); infection other than rubella with seroconversion only (III, C); isolated CHD in a relative beyond the second degree (III, B). | Recommendations, Fetal Cardiac Evaluation, p. 2226, recommendation 5 |

---
## XC8 The heart and the rest of the fetus: extracardiac anomalies

Video: "The heart and the rest of the fetus", 3 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Text card labelled 'Series summarised in AHA 2014' | In the series summarised by AHA 2014, extracardiac anomalies occur in up to 20% of infants with heart disease, and figures as high as 50% to 70% are reported in fetuses. These are upper-end figures, not a rate for any one fetus. | AH14-114 |
| 2 | Two columns: 'often with other anomalies' / 'more often isolated' | Ventricular septal defect and tricuspid atresia often come with other anomalies. D-transposition and pulmonary atresia with intact septum are more often isolated, but associated anomalies remain possible. | AH14-115 |
| 3 | Labelled anatomy diagram of the fetal survey (no scan footage) | A detailed survey of all fetal anatomy by an expert operator is recommended for every fetus with heart disease. Repeat assessment may be appropriate, because some anomalies may only become detectable later. | AH14-116 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AH14-114 | ai-cross-checked | Extracardiac anomalies occur in up to 20% of infants with congenital heart disease; the proportion is higher in fetuses, with figures as high as 50% to 70% reported. | Extracardiac Assessment of the Fetus With CHD, Extracardiac Abnormalities, p. 2208 |
| AH14-115 | ai-cross-checked | Ventricular septal defect and tricuspid atresia are often associated with other anomalies; D-transposition and pulmonary atresia with intact septum are more often isolated. | Extracardiac Assessment of the Fetus With CHD, p. 2208 |
| AH14-116 | ai-cross-checked | A detailed survey of all fetal anatomy, by an expert operator, is recommended for every fetus diagnosed with heart disease; some anomalies may only be detectable later, so repeat assessment may be appropriate. | Extracardiac Assessment of the Fetus With CHD, Fetal Survey, p. 2208 |

---
## Z1 Counselling in depth

Video: "Counselling after a heart diagnosis", 5 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Presenter to camera (no patient, no role play) | Referral for fetal echocardiography is associated with higher maternal anxiety, which rises further when heart disease is found. Distress is greater after a prenatal diagnosis than after a postnatal one. | AH14-130 |
| 2 | Text card: 'Limits of the scan' | Explain the limits of the examination: maternal habitus, fetal position and gestational age. | AH14-123 |
| 3 | Text card: 'Natural history, prognosis, genes' | Cover the natural history, the prognosis and the genetic associations, and help relieve parental guilt. | AH14-124 |
| 4 | Text card: 'Current, with caveats' | On long-term outcome, give current information, and say plainly what is not known. | AH14-125 |
| 5 | Presenter to camera | Genetic results can inform recurrence risk and decisions. Before microarray, explain that it may find variants of unknown significance. | AH14-104, AH14-105 |
| 6 | Presenter to camera | Discuss the option of termination, including the time limits set by the law that applies. | AH14-128 |
| 7 | Presenter to camera | Avoid personal bias, and support whatever decision the parents make. | AH14-129 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AH14-130 | ai-cross-checked | Referral for fetal echocardiography is associated with increased maternal anxiety, which rises further when heart disease is found; distress is greater after prenatal than postnatal diagnosis. | Prenatal Counseling and Parental Stress, Parental Stress, p. 2210 |
| AH14-123 | ai-cross-checked | Counselling should discuss the limitations of the examination, such as maternal habitus, fetal position and gestational age. | Prenatal Counseling and Parental Stress, Essential Elements, p. 2209 |
| AH14-124 | ai-cross-checked | Counselling should cover natural history, prognosis and genetic associations, and help relieve parental guilt. | Prenatal Counseling and Parental Stress, Essential Elements, p. 2209 |
| AH14-125 | ai-cross-checked | Long-term outcome information given in counselling should be current, and what is unknown should be stated with caveats. | Prenatal Counseling and Parental Stress, Essential Elements, pp. 2209-2210 |
| AH14-104 | ai-cross-checked | Genetic results may prompt a further search for anomalies, inform recurrence risk, and influence decisions on termination or palliative care. | Extracardiac Assessment of the Fetus With CHD, p. 2207 |
| AH14-105 | ai-cross-checked | Microarray testing may reveal variants of unknown significance, and this should be disclosed before testing; it cannot detect balanced rearrangements. | Extracardiac Assessment of the Fetus With CHD, Available Genetic Testing, pp. 2206-2207 |
| AH14-128 | ai-cross-checked | The option of termination should be discussed, including the time limits set by the applicable law. | Prenatal Counseling and Parental Stress, Techniques, p. 2210 |
| AH14-129 | ai-cross-checked | Counsellors should avoid personal bias and support whatever decision the parents make. | Prenatal Counseling and Parental Stress, Decision Making, p. 2210 |

---
## Z2 Surveillance plans by lesion

Video: "Planning the next scan", 5 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Timeline graphic from the first study to term | An abnormal fetal heart is usually reassessed every 2-8 weeks until about 34-36 weeks. The interval is guided by the lesion and the clinical concerns. | AS23-035 |
| 2 | Timeline graphic, the near-term scan highlighted | Near term, aim at the findings that could change care immediately after birth. | AS23-036 |
| 3 | Presenter to camera | A normal mid-trimester study generally needs no follow-up. If a progressive lesion is still a concern, repeat at intervals of up to 2-4 weeks. | AS23-037, AS23-038 |
| 4 | Text card: 'Suggested intervals; the cardiology and obstetric teams decide' | The guideline's follow-up table gives suggested intervals. They are suggestions; the cardiology and obstetric providers decide. | AS23-605 |
| 5 | Archive clips: arch colour flow, then atrial septum colour flow | With semilunar valve stenosis, record flow direction in the ductal and aortic arches and at the atrial septum at every study. | AS23-409, AS23-410 |
| 6 | Three text cards in turn: HLHS, D-transposition, tetralogy | Hypoplastic left heart: the pulmonary venous forward-to-reverse velocity-time integral ratio at every study, the last near term. D-transposition: the patency of the foramen ovale assessed late in gestation. Tetralogy: ductal flow direction at 28 weeks predicts the need for neonatal intervention. | AS23-220, AS23-330, AS23-316 |
| 7 | Presenter to camera | Then maternal, fetal and neonatal teams plan together. A coordinated perinatal plan has the greatest potential to influence outcome. | AS23-600, AS23-604 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AS23-035 | expert-verified | An abnormal fetal heart is usually reassessed every 2–8 weeks until about 34–36 weeks, with the interval guided by the lesion and clinical concerns. | III.A. Timing of Examination, Equipment, and Image Storage, Timing, p. 682 |
| AS23-036 | expert-verified | Near-term reassessment is targeted to findings that could change care immediately after birth. | III.A. Timing of Examination, Equipment, and Image Storage, Timing, p. 682 |
| AS23-037 | expert-verified | A normal midtrimester fetal echocardiogram generally needs no follow-up unless there is concern for a progressive lesion. | III.A. Timing of Examination, Equipment, and Image Storage, Timing, p. 682 |
| AS23-038 | expert-verified | When a progressive lesion is suspected despite a normal midtrimester echocardiogram, repeat assessment is recommended at intervals of up to 2–4 weeks. | III.A. Timing of Examination, Equipment, and Image Storage, Timing, p. 682 |
| AS23-605 | ai-cross-checked | Follow-up intervals in Table 15 are suggestions, at the discretion of the cardiology and obstetric providers. | Table 15 (follow-up imaging for specific CHD diagnoses), p. 719 (column header) |
| AS23-409 | ai-cross-checked | Ductal and aortic arch flow direction must be documented at every examination; abnormal direction heralds critical obstruction after birth. | IV.C.iv Key Points (semilunar obstruction), p. 716 |
| AS23-410 | ai-cross-checked | Atrial septal flow direction must be documented at every examination when semilunar valve stenosis is present. | IV.C.iv Key Points (semilunar obstruction), p. 716 |
| AS23-220 | ai-cross-checked | In hypoplastic left heart syndrome, the pulmonary venous forward-to-reverse velocity-time integral ratio should be measured at every fetal echocardiogram, the last measurement near term. | IV.C.i Key Points, p. 704 |
| AS23-330 | ai-cross-checked | Any fetus with D-transposition should have the patency of the foramen ovale assessed late in gestation. | IV.C.iii Key Points, p. 715 |
| AS23-316 | ai-cross-checked | In tetralogy of Fallot, ductal direction at 28 weeks predicts the need for neonatal intervention. | Table 13 (lesion-specific evaluation), p. 707 |
| AS23-600 | ai-cross-checked | Once fetal heart disease is diagnosed, maternal, fetal and neonatal providers must work together on its implications, follow-up visits and the expected level of neonatal care. | IV.D Key Points, p. 718; IV.D Imaging-Based Risk Assessment and Delivery Planning, p. 718 |
| AS23-604 | ai-cross-checked | A coordinated perinatal plan of care has the greatest potential to influence outcome. | IV.D Imaging-Based Risk Assessment and Delivery Planning, p. 718 |

---
## Z3 Planning delivery: place, timing, mode, first-hour needs

Video: "Planning the delivery", 7 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Presenter to camera | Prenatal diagnosis of critical heart disease affects illness in the newborn, and survival to a lesser extent; studies showing improved survival are sparse. A coordinated perinatal plan has the greatest potential to influence outcome. | AH14-300, AS23-604 |
| 2 | Text card labelled 'AHA 2014: a historical US framework' | AHA 2014 set out levels of care. It is a historical US framework, to be reviewed against newer evidence and Indian services. Many newborns with heart disease need no specialised delivery room care. | AH14-307, AH14-317 |
| 3 | Text card: 'Where (AHA 2014)' | What the 2014 US statement recommended: ductal-dependent lesions need a prostaglandin infusion soon after birth, so delivery at a centre with a neonatologist and access to paediatric cardiology. | AH14-310 |
| 4 | Text card: 'When (AHA 2014)' | AHA 2014 did not recommend elective induction before 39 weeks, unless there are obstetric, logistic or fetal well-being reasons. | AH14-304 |
| 5 | Text card: 'AHA 2014, Class I: specialised delivery room care' | AHA 2014 recommended planning specialised delivery room care for D-transposition, and for sustained or uncontrolled tachyarrhythmia with heart failure or hydrops. | AH14-024 |
| 6 | Archive clip: atrial septum in D-transposition | In D-transposition, foramen ovale findings reported to predict restriction call for planned urgent balloon atrial septostomy, on site if possible, and prostaglandin E1. | AH14-325, AH14-313 |
| 7 | Archive clip: pulmonary vein Doppler in hypoplastic left heart | AHA 2014: in hypoplastic left heart with a restrictive or intact atrial septum, a pulmonary venous forward-to-reverse velocity-time integral ratio below 3, or no change in branch pulmonary artery pulsatility with third-trimester maternal hyperoxygenation, should lead to a plan for possible urgent decompression of the left atrium. | AH14-312 |
| 8 | Presenter to camera | Class III for most ductal-dependent lesions is about a specialist team in the delivery room. It does not mean no plan. | AH14-027, AH14-319 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AH14-300 | ai-cross-checked | Prenatal diagnosis of critical heart disease affects neonatal morbidity, and mortality to a lesser extent; studies showing improved survival are sparse. | Perinatal Management and Outcome of Fetuses With CHD, Impact on Morbidity / Survival, pp. 2221-2222 |
| AS23-604 | ai-cross-checked | A coordinated perinatal plan of care has the greatest potential to influence outcome. | IV.D Imaging-Based Risk Assessment and Delivery Planning, p. 718 |
| AH14-307 | ai-cross-checked | Many newborns with heart disease need no specialised delivery room care. | Perinatal Management and Outcome of Fetuses With CHD, Delivery Room and Neonatal Care Planning, p. 2223 |
| AH14-317 | ai-cross-checked | Level of care P: heart disease with palliative care planned (with a severe or fatal chromosomal or multisystem disease); arrange family support and palliative care; normal delivery at the local hospital. | Table 19 (level of care assignment), p. 2223 |
| AH14-310 | ai-cross-checked | Ductal-dependent lesions need prostaglandin infusion soon after birth; delivery at a centre with a neonatologist and access to paediatric cardiology is recommended. | Perinatal Management and Outcome of Fetuses With CHD, Ductal-Dependent Lesions, p. 2224 |
| AH14-304 | ai-cross-checked | Elective induction before 39 weeks is not recommended unless there are obstetric, logistic or fetal well-being reasons. | Perinatal Management and Outcome of Fetuses With CHD, Delivery Planning, p. 2222 |
| AH14-024 | ai-cross-checked | Specialised delivery room care should be planned for d-TGA, and for sustained or uncontrolled tachyarrhythmia with heart failure or hydrops (Class I, LOE B/C). | Recommendations, Specialized Delivery Room Care, p. 2227, recommendation 24 |
| AH14-325 | ai-cross-checked | In d-TGA, foramen ovale findings reported to predict restriction are: septum primum angle below 30° to the atrial septum, bowing of septum primum more than 50% into the left atrium, loss of normal swinging motion, and a hypermobile septum primum; these call for planned urgent balloon atrial septostomy, on site if possible (Class I, LOE B), and prostaglandin E1 (I, B). | Table 20 (fetal predictors for delivery planning), p. 2225 |
| AH14-313 | ai-cross-checked | In D-transposition, a small or abnormal ductus with concerns about the foramen ovale indicates high risk of compromise and need for urgent balloon septostomy; such fetuses should be delivered where hypoxia and pulmonary hypertension can be managed. | Perinatal Management and Outcome of Fetuses With CHD, Foramen Ovale-Dependent Lesions, p. 2225 |
| AH14-312 | ai-cross-checked | In HLHS with restrictive or intact atrial septum, a pulmonary vein forward-to-reverse velocity-time integral ratio below 3, or no change in branch pulmonary artery pulsatility with third-trimester maternal hyperoxygenation, should lead to a plan for possible urgent decompression of the left atrium (Class IIa, LOE B). | Table 20 (fetal predictors for delivery planning), p. 2225 |
| AH14-027 | ai-cross-checked | Specialised delivery room care is not needed for shunt lesions, most ductal-dependent lesions, or controlled arrhythmias (Class III, LOE B/C). | Recommendations, Specialized Delivery Room Care, p. 2227, recommendation 27 |
| AH14-319 | ai-cross-checked | Level of care 2: minimal risk of instability in the delivery room but needing catheterisation or surgery after birth (ductal-dependent lesions such as HLHS, critical coarctation, severe aortic stenosis, interrupted arch, PA/IVS, severe tetralogy); consider planned induction near term, delivery at a hospital with a neonatologist and accessible cardiology, start prostaglandin if indicated, then transfer. | Table 19 (level of care assignment), p. 2223 |

---
## Z5 Fetal cardiac intervention

Video: "Fetal cardiac intervention: the idea and its limits", 5 min

| # | Shot | Narration | Claims |
|---|---|---|---|
| 1 | Diagram: a lesion worsening along a pregnancy timeline, with a shaded window | Some lesions progress before birth, and there may be a limited window when their effects on growth and function can still be reversed. | AH14-201 |
| 2 | Text card: 'Technical success is not clinical success' | Technical success does not always mean clinical success after birth. In 2014 there were no randomised trials of fetal cardiac therapy. | AH14-202, AH14-131 |
| 3 | Archive clips: retrograde arch flow; short single mitral inflow | Signs that aortic stenosis is evolving into hypoplastic left heart include retrograde transverse arch flow, severe left ventricular dysfunction, a short monophasic mitral inflow, and left-to-right flow at the foramen ovale. | AH14-204 |
| 4 | Checklist graphic: 'AHA 2014 criteria for fetal aortic valvuloplasty' | Candidates for aortic valvuloplasty need stenosis, not atresia, with forward flow; little or no obstruction below the valve; and strong evidence of evolving hypoplastic left heart. | AH14-205 |
| 5 | Text card labelled 'One series, AHA 2014' | In one series of 70 fetuses, valvuloplasty was technically successful in 52, or 74%. That is one historical series, not a current success rate. | AH14-206 |
| 6 | Archive clip: pulmonary vein Doppler with marked reversal | In hypoplastic left heart with a restrictive septum, greater reversal of pulmonary venous flow during atrial contraction, and reduced pulmonary vasoreactivity to maternal hyperoxygenation, indicate important atrial restriction. In 2014 the best procedure and timing were unresolved. | AH14-210, AH14-211 |
| 7 | Presenter to camera | In pulmonary atresia with intact septum, AHA 2014 called fetal intervention controversial, to be considered only in a small subset. | AH14-213 |
| 8 | Presenter to camera | Families considering fetal aortic valvuloplasty need extensive counselling on the risks to mother and fetus and the expected course compared with standard care. AHA 2014 noted the lack of long-term outcome data. | AH14-207 |

Claims cited:

| id | status | statement | locator |
|---|---|---|---|
| AH14-201 | ai-cross-checked | Fetal cardiac intervention rests on the idea that some lesions progress in utero, and that there may be a limited window when their effects on growth and function can still be reversed. | Fetal Cardiac Catheter Intervention / Cardiac Lesions Amenable to Fetal Intervention, Overview, p. 2217 |
| AH14-202 | ai-cross-checked | Technical success of a fetal procedure does not always translate into clinical success after birth. | Fetal Cardiac Catheter Intervention / Cardiac Lesions Amenable to Fetal Intervention, Overview, p. 2217 |
| AH14-131 | ai-cross-checked | Fetal therapy must be weighed against the risk to the mother and the potential for successful treatment after birth; at the time of writing no randomised trials of fetal cardiac therapy existed. | Fetal Therapy for Cardiovascular Conditions Before Birth, p. 2211 |
| AH14-204 | ai-cross-checked | Signs of evolving hypoplastic left heart in aortic stenosis include retrograde transverse arch flow, severe left ventricular dysfunction, monophasic short mitral inflow and left-to-right flow at the foramen ovale. | Fetal Cardiac Catheter Intervention / Cardiac Lesions Amenable to Fetal Intervention, Table 16, p. 2217 |
| AH14-205 | ai-cross-checked | Candidates for aortic valvuloplasty need stenosis, not atresia, with antegrade flow, little or no subvalvar obstruction, and strong evidence of evolving hypoplastic left heart. | Fetal Cardiac Catheter Intervention / Cardiac Lesions Amenable to Fetal Intervention, AS With Evolving HLHS, p. 2218 |
| AH14-206 | ai-cross-checked | In one reported series of 70 fetuses, aortic balloon valvuloplasty was technically successful in 52 (74%). | Fetal Cardiac Catheter Intervention / Cardiac Lesions Amenable to Fetal Intervention, AS With Evolving HLHS, p. 2218 |
| AH14-210 | ai-cross-checked | Greater reversal of pulmonary venous flow during atrial contraction, and reduced pulmonary vasoreactivity to maternal hyperoxygenation, indicate clinically important atrial restriction. | Fetal Cardiac Catheter Intervention / Cardiac Lesions Amenable to Fetal Intervention, HLHS With Restrictive or Intact Atrial Septum, p. 2218 |
| AH14-211 | ai-cross-checked | Whether balloon septoplasty or stent is better, and the best timing to prevent pulmonary vascular damage, were unresolved. | Fetal Cardiac Catheter Intervention / Cardiac Lesions Amenable to Fetal Intervention, HLHS With Restrictive or Intact Atrial Septum, p. 2218 |
| AH14-213 | ai-cross-checked | Fetal intervention in pulmonary atresia with intact septum is controversial; only a small subset should be considered, and it may be lifesaving with severe tricuspid regurgitation and hydrops. | Fetal Cardiac Catheter Intervention / Cardiac Lesions Amenable to Fetal Intervention, Pulmonary Atresia With Intact Ventricular Septum, p. 2219 |
| AH14-207 | ai-cross-checked | Families considering aortic valvuloplasty should receive extensive counselling on the risks to mother and fetus and the expected course compared with standard care, including the lack of long-term outcome data. | Fetal Cardiac Catheter Intervention / Cardiac Lesions Amenable to Fetal Intervention, AS With Evolving HLHS, p. 2218 |

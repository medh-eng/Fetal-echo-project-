# Tasks for ChatGPT or Gemini, round 6 (22 Nov 2026)

Both jobs need a model that is **not Claude**.

## Task L. Audit four new units

About 25 minutes. Attach: `content/ledger/AHA-2014-FETALCARDIAC.yaml`, `content/ledger/ASE-2023-FETALECHO.yaml`, `prompts/04-audit.md`, and from `content/units/`: XC7, XC5, XC8, XB9.

```
Four short units were drafted by Claude on 22 Nov 2026 only from claims marked ai-cross-checked.
Audit each against the claims it cites, using prompts/04-audit.md.
For every text block, table row, drill and checklist item:
1. Does each sentence rest on the claims it cites? Flag any added fact, number, direction or strength.
2. Has a qualifier been lost (Class and level of evidence, "may", "in selected cases")?
3. Drills: is exactly one option correct according to the cited claims? Is any wrong option defensible?
4. XC7 lists referral by recommendation class. Check every class against AH14-001, 003, 004, 005.
   AH14-005 prints "vitamin K agonists" as not indicated; the unit says "as printed". Is that fair?
5. Are the missing_claims lists honest about what was left out?
Output: one short list per unit, then "Units with nothing to fix: ...". Use nothing from memory.
```

Save as `tasks/results/task-l.md`. Claude applies the findings and sets `audited_by`.

## Task M. Re-check one claim

Attach the ASE 2023 PDF. Claim **AS23-412** (Table 13, aortic stenosis, key observations) was reworded on 22 Nov after task J found the earlier wording DISTORTED. Check the new wording against the printed table on p. 708: thickened valve in systole on the LV outflow view; a possibly dilated ascending aorta on the three-vessel view (plus/minus entry); LV hypertrophy or dilation/dysfunction on the four-chamber view, with no statement that dilation and dysfunction occur together. Verdict: CONFIRMED, CORRECT LOCATOR, DISTORTED or NOT FOUND, with the reason. Save as `tasks/results/task-m.csv` (header `claim_id,verdict,detail`).

## Still open

- **Task H** (14 claims Claude reworded, same-model rule): the project owner decides whether a check by the original extractor counts. If not, Gemini does it. It unblocks the 14 held-back claims and so the remaining Detect units.
- **H2 arrhythmia claims** (`tasks/results/task-h2.yaml`, 112 claims, ChatGPT-extracted): not in the ledger. They need a second model with the AHA 2024 source, which has no open copy; Dr Kunda or the owner to supply the paper.

## Task N. Cross-check the AIUM claims

About 30 minutes. Attach the AIUM Practice Parameter PDF, `content/ledger/AIUM-2020-FETALECHO.yaml` and `prompts/02-crosscheck.md`. Claude extracted all 41 claims (AI20-001 to AI20-062) on 23 Nov. Check each against the printed page: statement, every number, the class of each indication list (indicated, may be considered, limited data, only if the detailed scan is abnormal), and the E-page locator. Verdicts: CONFIRMED, CORRECT LOCATOR, DISTORTED, NOT FOUND. Save as `tasks/results/task-n.csv`. A claim not checked by a different model stays ai-extracted, so no unit can use it.

## Task O. Re-audit the four units after the task L fixes (25 Nov 2026)

About 20 minutes. Needs a model that is **not Claude**. Attach `content/ledger/AHA-2014-FETALCARDIAC.yaml`, `content/ledger/ASE-2023-FETALECHO.yaml`, `prompts/04-audit.md`, `tasks/results/task-l.md`, and from `content/units/`: XC7, XC5, XC8, XB9 (the corrected versions).

```
Claude corrected four units after your task L audit. For each finding in task-l.md say: fixed, partly fixed, or not fixed, and why.
Then re-audit the changed sentences only, using prompts/04-audit.md. Flag any added fact, number, direction or strength, and any lost qualifier.
Specific checks:
1. XC7: does the table block now cite AH14-001, 003, 004 and 005? Does every class and level of evidence in the table match those claims?
2. XC7: is 'vitamin K' absent from learner-facing text, and is nothing substituted for it?
3. XC7-Q02: is the question now answerable from AH14-005 alone, with the overlap stated and not resolved?
4. XC5, XC8, XB9: is every historical figure labelled with its source and year at the point of use?
Output: a table of findings with verdicts, then "Nothing left to fix: ...". Use nothing from memory.
```

Save as `tasks/results/task-o.md`. Claude then sets `audited_by` on units with nothing left to fix. Signing stays with Dr Kunda.

## Task P. Audit seventeen video outlines (28 Nov 2026)

About 40 minutes. Needs a model that is **not Claude**. Attach only `tasks/handoff/task-p-bundle.md` (made by `python tools/make_handoff_p.py`; it holds each outline and every claim it cites, with statement, status and locator).

```
Claude wrote video outlines (shot list and narration) for 17 units: XA2, XA6, XB1, XB2, XB3, XB4, XB5, XB8, XB9, XC1, XC5, XC7, XC8, Z1, Z2, Z3, Z5.
Each beat must say nothing that its cited claims do not support. Narration is spoken and short, so check hardest for lost qualifiers.
For every beat, check:
1. Added fact, number, direction or strength not in the cited claims (a build script already checks numbers; check meaning).
2. A lost qualifier: "may", "reported", "suggested", "historical", "AHA 2014", "one series", "not a rule-out", "the teams decide".
3. A recommendation that sounds stronger spoken than written (for example "should consider" becoming "do").
4. XC7: nothing about stopping or changing a medicine; the disputed AH14-005 item absent; the diabetes overlap stated, not resolved.
5. Any shot that could show fetal sex, a patient, or identifying detail.
Output: a table (unit, beat, finding, suggested fix), then per unit "Nothing left to fix" or the list. Use nothing from memory.
```

Save as `tasks/results/task-p.md`. Claude then applies the fixes and sets `video.audited_by`. Dr Kunda approves the outline and picks the clips before anything is recorded.

## Task Q. Close out round 6 (29 Nov 2026)

About 30 minutes. Needs a model that is **not Claude**. Attach `tasks/handoff/task-q-bundle.md` (made by `python tools/make_handoff_q.py`) and the AIUM 2020 PDF (J Ultrasound Med 2020;39:E5-E16, DOI 10.1002/jum.15188).

```
Four parts. Use nothing from memory.
Q1. Five AIUM claims (AI20-006, 014, 016, 048, 062) were found DISTORTED in task N. Claude reworded them to your findings WITHOUT the PDF. Check each new statement against the printed E-page. Verdict per claim: CONFIRMED, CORRECT LOCATOR, DISTORTED, NOT FOUND, as in prompts/02-crosscheck.md. Output a CSV: claim_id,verdict,detail.
Q2. Task O left XC7 and XC8 partly fixed. Confirm: (a) XC7's learner-facing fields (missing_claims, checklist) no longer name the disputed Class III item; (b) XC7 checklist item 1 now says gestational diabetes with HbA1c below 6% and keeps the separate first-trimester entry; (c) XC8-Q02's stem names the AHA 2014 series and keeps the upper-end qualifier; (d) XC8-Q03 explanation and checklist item 2 cite AH14-116 and call the survey recommended. Verdict per item: fixed / not fixed.
Q3. Audit the new "AIUM 2020" sections in units XA5 and F1, and drills XA5-Q13, XA5-Q14, F1-Q16, F1-Q17, against their cited claims (prompts/04-audit.md): added facts, lost qualifiers, a statement stronger than its claim, more than one defensible answer.
Q4. From the AIUM PDF, extract as new claims (prompt 02 format, ids AI20-063 onward, status ai-extracted, extracted_by your model): probe orientation for the apex vs the septum and walls (E7); archiving the report, images and clips with follow-up recommendations (E13); total scan duration under ALARA (E13); transducer cleaning and disinfection (E14). Paraphrase; give the E-page.
Output: tasks/results/task-q.csv (Q1), tasks/results/task-q.md (Q2, Q3), tasks/results/task-q-claims.yaml (Q4).
```

Claude then applies Q1, sets `audited_by` on XC7, XC8, and on the XA5/F1 AIUM sections once clear, and cross-checks the Q4 claims (a different model from the extractor). Signing stays with Dr Kunda.

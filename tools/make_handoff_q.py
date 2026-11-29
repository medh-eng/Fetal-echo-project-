#!/usr/bin/env python3
"""Write one file for task Q (close out round 6) for a non-Claude model.

    python tools/make_handoff_q.py

Output: tasks/handoff/task-q-bundle.md = the task text; the five reworded AIUM claims
with their dispute notes; units XC7 and XC8 in full; the AIUM sections and new drills
of XA5 and F1 with every claim they cite.
"""
import glob
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
claims = {}
for f in glob.glob(str(ROOT / "content/ledger/*.yaml")):
    for c in yaml.safe_load(open(f, encoding="utf-8"))["claims"]:
        claims[c["id"]] = c


def row(cid):
    c = claims[cid]
    s = c["statement"].replace("|", "/").replace("\n", " ")
    return f"| {cid} | {c['status']} | {s} | {c['locator']} |"


task = (ROOT / "tasks/chatgpt-tasks-round6.md").read_text(encoding="utf-8")
m = re.search(r"## Task Q.*?```\n(.*?)```", task, re.S)
out = ["# Task Q bundle: close out round 6", "", "Reviewer must not be Claude.", "",
       "## Instructions", "", m.group(1).strip(), "", "---", "## Q1. Five reworded AIUM claims", ""]
for cid in ["AI20-006", "AI20-014", "AI20-016", "AI20-048", "AI20-062"]:
    c = claims[cid]
    out += [f"### {cid}", "", f"Statement: {c['statement']}", "", f"Locator: {c['locator']}", "",
            f"History: {c.get('note')}", ""]
out += ["---", "## Q2. Units XC7 and XC8 (full files)", ""]
for uid in ["XC7", "XC8"]:
    p = glob.glob(str(ROOT / f"content/units/{uid}-*.yaml"))[0]
    out += [f"### {uid}", "", "```yaml", Path(p).read_text(encoding="utf-8").strip(), "```", ""]
out += ["---", "## Q3. New AIUM sections and drills in XA5 and F1", ""]
for uid, drills in [("XA5", ["XA5-Q13", "XA5-Q14"]), ("F1", ["F1-Q16", "F1-Q17"])]:
    u = yaml.safe_load(open(glob.glob(str(ROOT / f"content/units/{uid}-*.yaml"))[0], encoding="utf-8"))
    sec = [s for s in u["sections"] if "AIUM 2020" in s["heading"]][0]
    ids = []
    out += [f"### {uid}: {sec['heading']}", ""]
    for b in sec["blocks"]:
        out.append(f"- {b['text']}  [{', '.join(b.get('claims') or []) or 'framing'}]")
        ids += [c for c in b.get("claims") or [] if c not in ids]
    out.append("")
    for d in u["drills"]:
        if d["id"] in drills:
            out += [f"**{d['id']}** {d['question']}", ""] + [f"{'*' if i == d['answer'] else '-'} {o}" for i, o in enumerate(d["options"])]
            out += ["", f"Explanation: {d['explanation']}  [{', '.join(d['claims'])}]", ""]
            ids += [c for c in d["claims"] if c not in ids]
    out += ["Claims cited:", "", "| id | status | statement | locator |", "|---|---|---|---|"] + [row(c) for c in ids] + [""]
dest = ROOT / "tasks/handoff/task-q-bundle.md"
dest.write_text("\n".join(out), encoding="utf-8")
print(f"wrote {dest.relative_to(ROOT)}")

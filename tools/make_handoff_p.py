#!/usr/bin/env python3
"""Write one file for task P (audit of the 28 Nov video outlines) for a non-Claude model.

    python tools/make_handoff_p.py

Output: tasks/handoff/task-p-bundle.md = the task instructions, then for each unit its
video outline and every claim the outline cites (statement, status, locator).
"""
import glob
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
UNITS = ["XA2", "XA6", "XB1", "XB2", "XB3", "XB4", "XB5", "XB8", "XB9",
         "XC1", "XC5", "XC7", "XC8", "Z1", "Z2", "Z3", "Z5"]

claims = {}
for f in glob.glob(str(ROOT / "content/ledger/*.yaml")):
    for c in yaml.safe_load(open(f, encoding="utf-8"))["claims"]:
        claims[c["id"]] = c

task = (ROOT / "tasks/chatgpt-tasks-round6.md").read_text(encoding="utf-8")
m = re.search(r"## Task P.*?```\n(.*?)```", task, re.S)
out = ["# Task P bundle: audit seventeen video outlines", "", "Auditor must not be Claude.", "",
       "## Instructions", "", m.group(1).strip(), ""]
for uid in UNITS:
    p = glob.glob(str(ROOT / f"content/units/{uid}-*.yaml"))[0]
    u = yaml.safe_load(open(p, encoding="utf-8"))
    v = u["video"]
    out += ["---", f"## {uid} {u['title']}", "", f"Video: \"{v['title']}\", {v['target_minutes']} min", "",
            "| # | Shot | Narration | Claims |", "|---|---|---|---|"]
    ids = []
    for i, b in enumerate(v["beats"], 1):
        cs = b.get("claims") or []
        ids += [c for c in cs if c not in ids]
        out.append(f"| {i} | {b['shot']} | {b['narration']} | {', '.join(cs) or 'framing'} |")
    out += ["", "Claims cited:", "", "| id | status | statement | locator |", "|---|---|---|---|"]
    for i in ids:
        c = claims[i]
        s = c["statement"].replace("|", "/").replace("\n", " ")
        out.append(f"| {i} | {c['status']} | {s} | {c['locator']} |")
    out.append("")
dest = ROOT / "tasks/handoff/task-p-bundle.md"
dest.write_text("\n".join(out), encoding="utf-8")
print(f"wrote {dest.relative_to(ROOT)}")

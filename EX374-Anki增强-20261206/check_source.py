# -*- coding: utf-8 -*-
import json
import re

d = json.load(open("notes_dump.json", encoding="utf-8"))
pat = re.compile(r"来源：`([^`]+)`")
miss = []
odd = []
for n in d:
    m = pat.search(n["extra"])
    if not m:
        miss.append(n["id"])
    else:
        p = m.group(1)
        if not (p.startswith("02-") or p.startswith("EX374-")):
            odd.append((n["id"], p))
print("no-source:", miss)
print("odd:", odd)
print("already-linked:", sum(1 for n in d if "obsidian://" in n["extra"]))
print("sample:", repr(pat.search(d[0]["extra"]).group(1)) if pat.search(d[0]["extra"]) else None)

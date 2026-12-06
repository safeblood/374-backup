# -*- coding: utf-8 -*-
import importlib.util
import json

spec = importlib.util.spec_from_file_location("aml", "apply_media_links.py")
aml = importlib.util.module_from_spec(spec)
spec.loader.exec_module(aml)
SHOTS = aml.SHOTS

d = json.load(open("notes_dump.json", encoding="utf-8"))
have = {n["id"]: ("网页实跑截图" in n["extra"]) for n in d}
missing = [i for i in SHOTS if not have.get(i, False)]
print("shots_total:", len(SHOTS), "missing_block:", missing)
for n in d:
    if n["id"] in missing:
        print(n["id"], repr(n["extra"][:80]))

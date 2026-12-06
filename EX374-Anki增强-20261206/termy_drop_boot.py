# -*- coding: utf-8 -*-
import json
from pathlib import Path

DATA = Path(r"D:\C_Moved\Users\83773\Standard\Downloads\Compressed\闲鱼在售-个人RHCA笔记-20261007\374\.obsidian\plugins\termy\data.json")
data = json.loads(DATA.read_text(encoding="utf-8"))
drop = {"preset-ex374-boot", "preset-ex374-shutdown"}
presets = data["presets"] if "presets" in data else None
if presets is None:
    for v in data.values():
        if isinstance(v, list) and v and isinstance(v[0], dict) and "id" in v[0]:
            presets = v
            break
before = len(presets)
presets[:] = [p for p in presets if p.get("id") not in drop]
DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"removed {before - len(presets)}, total {len(presets)}")

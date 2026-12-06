# -*- coding: utf-8 -*-
"""把 termy EX374 预设从 root@ 改为 kiosk@（用户确认 kiosk/redhat）。"""
import json
from pathlib import Path

DATA = Path(r"D:\C_Moved\Users\83773\Standard\Downloads\Compressed\闲鱼在售-个人RHCA笔记-20261007\374\.obsidian\plugins\termy\data.json")
data = json.loads(DATA.read_text(encoding="utf-8"))


def walk(obj):
    if isinstance(obj, dict):
        if str(obj.get("id", "")).startswith("preset-ex374-"):
            yield obj
        for v in obj.values():
            yield from walk(v)
    elif isinstance(obj, list):
        for item in obj:
            yield from walk(item)


n = 0
for p in walk(data):
    for a in p.get("actions", []):
        v = a.get("value", "")
        nv = v.replace("root@172.25.254.250", "kiosk@172.25.254.250")
        if nv != v:
            a["value"] = nv
            n += 1
        note = a.get("note", "")
        a["note"] = note.replace("会提示输入 foundation root 密码", "密码 redhat").replace(
            "foundation 宿主；会提示输入 root 密码", "foundation 宿主；密码 redhat")
DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"updated {n} commands")

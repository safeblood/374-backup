# -*- coding: utf-8 -*-
"""扫描 Back 行文里（代码块外）疑似 YAML 片段的卡。"""
import json
import re
import urllib.request

AC = "http://127.0.0.1:8765"
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def ac(action, **params):
    req = urllib.request.Request(
        AC,
        data=json.dumps({"action": action, "version": 6, "params": params}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with opener.open(req, timeout=60) as r:
        out = json.loads(r.read().decode("utf-8"))
    if out.get("error"):
        raise RuntimeError(f"{action}: {out['error']}")
    return out["result"]


ids = ac("findNotes", query="deck:RHCA::EX374")
notes = ac("notesInfo", notes=ids)
yaml_key = re.compile(r"[a-zA-Z_]{2,}:\s")
results = []
for n in notes:
    back = n["fields"]["Back"]["value"]
    stripped = re.sub(r"```.*?```", "", back, flags=re.S)
    hits = []
    for ln in stripped.splitlines():
        keys = yaml_key.findall(ln)
        # 一行里出现 >=2 个 key:，或出现典型 YAML 结构词
        if len(keys) >= 2 or re.search(r"-\s*(name|src|dest|path|user|group):|collections:|dependencies:", ln):
            hits.append(ln.strip()[:90])
    if hits:
        results.append((n["noteId"], n["fields"]["Front"]["value"][:45], hits[:3]))

with open("yaml_scan.txt", "w", encoding="utf-8") as f:
    for nid, front, hits in results:
        f.write(f"{nid} | {front}\n")
        for h in hits:
            f.write(f"    {h}\n")
print(f"candidates: {len(results)}")

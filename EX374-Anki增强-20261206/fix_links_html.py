# -*- coding: utf-8 -*-
"""把 69 张卡的 markdown 形式 obsidian 链接批量换成原生 HTML 锚点（渲染器只放行后者）。幂等。"""
import json
import re
import urllib.request
from pathlib import Path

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


MD_LINK = re.compile(r"\[`([^`]+)`\]\((obsidian://[^)]+)\)")

ids = ac("findNotes", query="deck:RHCA::EX374")
notes = ac("notesInfo", notes=ids)
updated = unchanged = 0
for n in notes:
    extra = n["fields"]["Extra"]["value"]
    new = MD_LINK.sub(lambda m: f'<a href="{m.group(2)}"><code>{m.group(1)}</code></a>', extra)
    if new == extra:
        unchanged += 1
        continue
    ac("updateNoteFields", note={"id": n["noteId"], "fields": {"Extra": new}})
    updated += 1
print(f"updated={updated} unchanged={unchanged}")

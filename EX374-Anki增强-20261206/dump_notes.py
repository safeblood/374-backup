# -*- coding: utf-8 -*-
"""Dump all RHCA::EX374 notes (id/tags/front/extra) to JSON for mapping."""
import json
import urllib.request

AC = "http://127.0.0.1:8765"
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def ac(action, **params):
    req = urllib.request.Request(
        AC,
        data=json.dumps({"action": action, "version": 6, "params": params}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with opener.open(req, timeout=30) as r:
        out = json.loads(r.read().decode("utf-8"))
    if out.get("error"):
        raise RuntimeError(f"{action}: {out['error']}")
    return out["result"]


ids = ac("findNotes", query="deck:RHCA::EX374")
notes = ac("notesInfo", notes=ids)
dump = []
for n in notes:
    f = n["fields"]
    dump.append({
        "id": n["noteId"],
        "tags": n["tags"],
        "front": f.get("Front", {}).get("value", ""),
        "extra": f.get("Extra", {}).get("value", ""),
    })
dump.sort(key=lambda x: x["id"])
with open("notes_dump.json", "w", encoding="utf-8") as fh:
    json.dump(dump, fh, ensure_ascii=False, indent=1)
print(f"dumped {len(dump)} notes")

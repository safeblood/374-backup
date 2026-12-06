# -*- coding: utf-8 -*-
import json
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
    with opener.open(req, timeout=30) as r:
        out = json.loads(r.read().decode("utf-8"))
    if out.get("error"):
        raise RuntimeError(out["error"])
    return out["result"]


models = [m for m in ac("modelNames") if "markdown" in m.lower() or "Better" in m]
print("models:", models)
for m in models:
    t = ac("modelTemplates", modelName=m)
    for card, tpl in t.items():
        af = tpl.get("Answer", "")
        Path(f"template_{m.replace(' ', '_').replace(':', '')}_{card}.html".replace("/", "_")).write_text(af, encoding="utf-8")
        print(m, card, "answer_len:", len(af))

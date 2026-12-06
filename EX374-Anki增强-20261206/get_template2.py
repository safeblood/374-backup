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


t = ac("modelTemplates", modelName="Better Markdown : Basic")
for card, tpl in t.items():
    print("card:", card, "keys:", list(tpl.keys()))
    for k, v in tpl.items():
        Path(f"tpl_{k}.html").write_text(v, encoding="utf-8")
        print(k, "len:", len(v))

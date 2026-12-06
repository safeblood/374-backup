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


n = ac("notesInfo", notes=[1796541675917])[0]
extra = n["fields"]["Extra"]["value"]
Path("check_extra.txt").write_text(extra, encoding="utf-8")
print("extra_len:", len(extra), "has_ex374:", "ex374-" in extra)

media = Path(r"C:\Users\83773\AppData\Roaming\Anki2\837731400@qq.com\collection.media")
files = [p.name for p in media.glob("ex374-*")]
print("media_count:", len(files))
print("media_dir_exists:", media.exists())

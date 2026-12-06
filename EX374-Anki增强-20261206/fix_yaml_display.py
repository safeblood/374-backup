# -*- coding: utf-8 -*-
"""题09卡 Back 改为规范 YAML 代码块；并扫描全部卡找同类“行内 YAML”问题。"""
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


NOTE = 1796542464857
new_back = """`requirements.yml` 写：

```yaml
collections:
  - name: /build/rhel-user-1.0.0.tar.gz
```

EE 定义设：

```yaml
dependencies:
  galaxy: requirements.yml
```

先 `ansible-builder create`，再把 tarball 复制到 `context/_build/`。容器内 `/build` 对应构建上下文的 `_build`。"""

ac("updateNoteFields", note={"id": NOTE, "fields": {"Back": new_back}})
print("题09 Back updated")

# 扫描：Back 里无围栏代码块、但行文里有 YAML 味儿的行内容量
ids = ac("findNotes", query="deck:RHCA::EX374")
notes = ac("notesInfo", notes=ids)
pat = re.compile(r"(?<![`\w])[a-z_]+:\s+\S")
for n in notes:
    back = n["fields"]["Back"]["value"]
    stripped = re.sub(r"```.*?```", "", back, flags=re.S)  # 去掉已有代码块
    hits = [ln.strip()[:70] for ln in stripped.splitlines() if pat.search(ln) and "-" in ln or "collections:" in ln or "galaxy:" in ln]
    if hits:
        front = n["fields"]["Front"]["value"][:40]
        print(f"{n['noteId']} | {front}")
        for h in hits[:2]:
            print(f"    {h}")

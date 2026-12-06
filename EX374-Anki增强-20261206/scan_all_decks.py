# -*- coding: utf-8 -*-
"""全库扫描行内 YAML 显示问题：RHCA 全树 + 小牌组逐卡扫，PTE 用词组检索确认。"""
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
    with opener.open(req, timeout=120) as r:
        out = json.loads(r.read().decode("utf-8"))
    if out.get("error"):
        raise RuntimeError(f"{action}: {out['error']}")
    return out["result"]


yaml_key = re.compile(r"[a-zA-Z_]{2,}:\s")
FIELDS = ["Back", "Extra", "Text", "Back Extra"]


def scan_query(query, label, out):
    ids = ac("findNotes", query=query)
    if not ids:
        out.write(f"[{label}] 0 notes\n")
        return 0
    found = 0
    for i in range(0, len(ids), 500):
        notes = ac("notesInfo", notes=ids[i:i + 500])
        for n in notes:
            hits = []
            for fname in FIELDS:
                val = n["fields"].get(fname, {}).get("value", "")
                if not val:
                    continue
                stripped = re.sub(r"```.*?```", "", val, flags=re.S)
                for ln in stripped.splitlines():
                    if len(yaml_key.findall(ln)) >= 3 or re.search(
                            r"-\s*(name|src|dest|path):\s|collections:\s*-|dependencies:\s*galaxy", ln):
                        hits.append(f"{fname}: {ln.strip()[:90]}")
            if hits:
                found += 1
                front = next((n["fields"][k]["value"][:45] for k in ("Front", "Text") if k in n["fields"]), "?")
                deck_hint = ",".join(n["tags"][:3])
                out.write(f"{n['noteId']} | {label} | {front} | {deck_hint}\n")
                for h in hits[:3]:
                    out.write(f"    {h}\n")
    out.write(f"[{label}] scanned={len(ids)} candidates={found}\n\n")
    return found


with open("yaml_scan_all.txt", "w", encoding="utf-8") as f:
    scan_query('deck:RHCA -deck:RHCA::EX374', "RHCA其他", f)
    scan_query('deck:"系统默认" OR deck:"自定义学习的进程" OR deck:"自定义学习进程" OR deck:"Qian-精简二合一10.0模板"', "小牌组", f)
    # PTE 只查技术关键词，确认无 YAML 场景
    pte_hits = ac("findNotes", query='deck:PTE ("collections:" OR "become:" OR "ansible" OR "requirements.yml")')
    f.write(f"[PTE关键词检索] 命中 {len(pte_hits)} 张: {pte_hits[:10]}\n")
print("done")

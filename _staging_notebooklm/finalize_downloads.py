# -*- coding: utf-8 -*-
"""兜底：轮询所有 10 域，凡 completed 的 video/audio 都下载到本地；输出最终清单。"""
import json, subprocess, time
from pathlib import Path

NB = r"C:/Users/83773/AppData/Local/Programs/Python/Python314/Scripts/notebooklm.exe"
STAGE = Path(r"D:/dive-into-kubernetes-and-cloud-native-associate-kcna-practice-exams/_staging_notebooklm")
MEDIA = Path(r"D:/dive-into-kubernetes-and-cloud-native-associate-kcna-practice-exams/KCNA 视频音频")
MEDIA.mkdir(exist_ok=True)
ZH = {"01":"容器化","02":"核心概念","03":"调度","04":"K8s 网络","05":"K8s 存储","06":"K8s 安全",
      "07":"运维管理","08":"应用交付","09":"云原生生态","10":"可观测性"}

def run(args, timeout=600):
    p = subprocess.run([NB] + args, capture_output=True, text=True, encoding="utf-8", timeout=timeout)
    return (p.stdout or "").strip(), (p.stderr or "").strip()

def pj(s):
    import re
    m = re.search(r"[\{\[].*[\}\]]", re.sub(r"^Matched:.*\n", "", s), re.S)
    if not m: return None
    try: return json.loads(m.group(0))
    except Exception: return None

nbs = json.loads((STAGE / "notebooks.json").read_text(encoding="utf-8"))
final = {}
for nb in nbs:
    num, nid = nb["num"], nb["id"]
    out, _ = run(["artifact", "list", "-n", nid, "--json"])
    data = pj(out) or {}
    arts = data.get("artifacts", [])
    d = MEDIA / f"{num}-{ZH[num]}"; d.mkdir(exist_ok=True)
    row = {"zh": ZH[num], "id": nid, "video": None, "audio": None}
    for kind, ext in [("video", "mp4"), ("audio", "m4a")]:
        cand = [a for a in arts if (a.get("type_id") or "") == kind and
                str(a.get("status","")).lower() in ("completed","complete","ready")]
        if not cand: continue
        a = cand[0]; aid = a["id"]
        target = d / f"KCNA-{num}-{ZH[num]}.{ext}"
        if not target.exists() or target.stat().st_size < 100000:
            run(["download", kind, str(target), "-n", nid, "-a", aid, "--force", "--json"])
        row[kind] = {"id": aid, "title": a.get("title"),
                     "file": str(target), "kb": target.stat().st_size // 1024 if target.exists() else 0}
    final[num] = row
    print(f"[{num}] {ZH[num]}: video={row['video']['kb'] if row['video'] else 0}KB "
          f"audio={row['audio']['kb'] if row['audio'] else 0}KB", flush=True)

(STAGE / "final_manifest.json").write_text(json.dumps(final, ensure_ascii=False, indent=2), encoding="utf-8")
print("SAVED final_manifest.json")

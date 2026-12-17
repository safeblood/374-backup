# -*- coding: utf-8 -*-
"""批量创建 10 个 KCNA 域 notebook 并上传素材（域01已建，跳过）。"""
import json, subprocess
from pathlib import Path

NB = r"C:/Users/83773/AppData/Local/Programs/Python/Python314/Scripts/notebooklm.exe"
STAGE = Path(r"D:/dive-into-kubernetes-and-cloud-native-associate-kcna-practice-exams/_staging_notebooklm")

DOMAINS = [
    ("01", "Containerization", "容器化", "a449df10"),
    ("02", "Core Concepts", "核心概念", None),
    ("03", "Scheduling", "调度", None),
    ("04", "K8s Networking", "K8s 网络", None),
    ("05", "K8s Storage", "K8s 存储", None),
    ("06", "K8s Security", "K8s 安全", None),
    ("07", "Administration", "运维管理", None),
    ("08", "App Delivery", "应用交付", None),
    ("09", "Cloud Native Ecosystem", "云原生生态", None),
    ("10", "Observability", "可观测性", None),
]

def run(args):
    p = subprocess.run([NB] + args, capture_output=True, text=True, encoding="utf-8")
    return p.stdout.strip(), p.stderr.strip(), p.returncode

results = []
for num, en, zh, known_id in DOMAINS:
    title = f"KCNA {num} {zh} · 分域视频音频 20261217"
    if known_id:
        nb_id = known_id
    else:
        out, err, rc = run(["create", title, "--json"])
        nb_id = json.loads(out)["notebook"]["id"][:8]
        print(f"[{num}] created {nb_id} {title}", flush=True)
    src = STAGE / f"KCNA-{num}-{en.replace(' ', '-')}.md"
    out, err, rc = run(["source", "add", str(src), "--type", "file",
                        "--title", f"{num}-{zh}", "-n", nb_id, "--json"])
    ok = '"source"' in out
    print(f"[{num}] upload {'OK' if ok else 'FAIL'} :: {err[:150]}", flush=True)
    results.append({"num": num, "en": en, "zh": zh, "id": nb_id, "upload": ok})

(STAGE / "notebooks.json").write_text(
    json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print("SAVED notebooks.json")

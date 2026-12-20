#!/usr/bin/env python3
"""为 24 个「试卷 × 章节」题组创建 NotebookLM 笔记本并提交中文讲解视频生成任务。
可重复运行：已拿到 video_task 的组跳过，只补缺。
"""
import json, os, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(BASE, "nlm-media", "chapter")
NLM = r"C:\Users\83773\AppData\Local\Programs\Python\Python314\Scripts\notebooklm.exe"
STATE = os.path.join(CH, "state.json")
manifest = json.load(open(os.path.join(CH, "manifest.json"), encoding="utf-8"))
state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}

def save():
    json.dump(state, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

def run(args, timeout=600):
    try:
        r = subprocess.run([NLM] + args, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        print("TIMEOUT", args[:3], flush=True)
        return None
    out = r.stdout or ""
    if r.returncode != 0:
        print("ERR", args[:3], (r.stderr or out)[-300:], flush=True)
        return None
    i = out.find("{")
    if i < 0:
        print("NOJSON", args[:3], out[-300:], flush=True)
        return None
    try:
        return json.loads(out[i:])
    except Exception:
        print("BADJSON", args[:3], out[-300:], flush=True)
        return None

for m in manifest:
    gid = m["gid"]
    if state.get(gid, {}).get("video_task"):
        print(f"SKIP {gid}", flush=True)
        continue
    tlabel = f"Practice Test {m['test']}" if m["test"] else "跨卷"
    prompt = (
        f"面向 KCSA 备考的中文题目讲解视频：{tlabel} · {m['sec_zh']}，共 {m['questions']} 道题。"
        "请只依据本笔记本的来源：先用半分钟交代本章节的考察重点，然后逐题讲解——"
        "读题干点出考点、逐项辨析每个选项为什么对或错、指出正确答案并给一句话记忆点；"
        "同类考点可合并串讲，但不要漏掉任何一道题。用图示呈现关键概念，节奏紧凑，"
        "面向已经刷过题、想弄懂错因的考生。"
    )
    title = f"KCSA {gid} {tlabel} {m['sec_zh']} · 题目讲解 20261220"
    c = run(["create", title, "--json"])
    if not c:
        print(f"[{gid}] create failed", flush=True)
        continue
    nb = c["notebook"]["id"]
    print(f"[{gid}] notebook {nb}", flush=True)
    a = run(["source", "add", m["file"], "-n", nb, "--json"])
    if not a:
        state[gid] = {"notebook": nb, "title": title, "source": None, "video_task": None,
                      "zh": m["zh"], "file": m["file"], "questions": m["questions"]}
        save()
        continue
    sid = a["source"]["id"]
    run(["source", "wait", sid, "-n", nb, "--json"], timeout=900)
    v = run(["generate", "video", prompt, "--format", "explainer", "--style", "classic",
             "--language", "zh_Hans", "-n", nb, "--json"], timeout=300)
    vt = (v or {}).get("task_id")
    state[gid] = {"notebook": nb, "title": title, "source": sid, "video_task": vt,
                  "zh": m["zh"], "file": m["file"], "questions": m["questions"]}
    save()
    print(f"[{gid}] video_task={vt}", flush=True)

pending = [g for g in state if not state[g].get("video_task")]
print(f"SUBMITTED {len(state)-len(pending)}/{len(state)}; pending={pending}", flush=True)

#!/usr/bin/env python3
"""轮询章节题组讲解视频任务，完成后下载到 nlm-media/chapter/video/。
用法：python download_chapter_videos.py [--wait seconds] [--only gid]
"""
import json, os, subprocess, sys, time, shutil, glob

BASE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(BASE, "nlm-media", "chapter")
NLM = r"C:\Users\83773\AppData\Local\Programs\Python\Python314\Scripts\notebooklm.exe"
STATE = os.path.join(CH, "state.json")
VID = os.path.join(CH, "video")
os.makedirs(VID, exist_ok=True)

def run(args, timeout=300, want_json=False):
    try:
        r = subprocess.run([NLM] + args, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        return None
    out = r.stdout or ""
    if not want_json:
        return out
    i = out.find("{")
    if i < 0:
        return None
    try:
        return json.loads(out[i:])
    except Exception:
        return None

state = json.load(open(STATE, encoding="utf-8"))
only = None
if "--only" in sys.argv:
    only = sys.argv[sys.argv.index("--only") + 1]
deadline = time.time() + (int(sys.argv[sys.argv.index("--wait") + 1]) if "--wait" in sys.argv else 0)

while True:
    pending = 0
    for gid in sorted(state):
        if only and gid != only:
            continue
        st = state[gid]
        task = st.get("video_task")
        if not task:
            pending += 1
            continue
        safe = f"{gid}-{st['zh'].replace(' ', '_')}.mp4"
        dest = os.path.join(VID, safe)
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            continue
        p = run(["artifact", "poll", task, "-n", st["notebook"], "--json"], want_json=True)
        status = (p or {}).get("status", "?")
        print(f"[{gid}] {status}", flush=True)
        if status == "failed":
            st["video_status"] = "failed"
            json.dump(state, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            continue
        if status != "completed":
            pending += 1
            continue
        before = set(glob.glob("*.mp4"))
        out = run(["download", "video", dest, "-a", task, "-n", st["notebook"], "--force"], timeout=600)
        ok = os.path.exists(dest) and os.path.getsize(dest) > 0
        if not ok:
            # CLI 可能按标题落盘在当前目录，取新增/最新的 mp4 改名
            after = [f for f in glob.glob("*.mp4") if f not in before]
            if after:
                newest = max(after, key=os.path.getmtime)
                shutil.move(newest, dest)
                ok = True
        if ok:
            st["video_file"] = dest
            st["video_bytes"] = os.path.getsize(dest)
            print(f"[{gid}] downloaded {os.path.getsize(dest)/1048576:.1f} MB -> {os.path.basename(dest)}", flush=True)
        else:
            print(f"[{gid}] download FAIL; stdout={out[-300:] if out else ''}", flush=True)
        json.dump(state, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    if pending == 0 or time.time() >= deadline:
        print(f"DONE pending={pending}", flush=True)
        break
    time.sleep(30)

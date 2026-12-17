#!/usr/bin/env python3
"""第 7 域视频延迟生成任务：轮询完成状态并下载。配额恢复后可重复运行。"""
import json, os, subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'nlm-media')
NLM = r'C:\Users\83773\AppData\Local\Programs\Python\Python314\Scripts\notebooklm.exe'
STATE = os.path.join(OUT, 'state.json')
state = json.load(open(STATE, encoding='utf-8'))
st = state['07']
task = st['video_task']
nb = st['notebook']
dest = os.path.join(OUT, 'video', f"07-{st['zh']}.mp4")

r = subprocess.run([NLM, 'artifact', 'poll', task, '-n', nb, '--json'],
                   capture_output=True, text=True, encoding='utf-8')
print(r.stdout.strip())
try:
    status = json.loads(r.stdout[r.stdout.find('{'):]).get('status')
except Exception:
    status = None

if status == 'completed':
    dl = subprocess.run([NLM, 'download', 'video', dest, '-a', task, '-n', nb, '--force'],
                        capture_output=True, text=True, encoding='utf-8')
    print(dl.stdout[-500:], dl.stderr[-300:])
    ok = os.path.exists(dest) and os.path.getsize(dest) > 0
    print(f'DOWNLOAD {"OK" if ok else "FAIL"}: {dest}')
    if ok:
        st['video_status'] = 'completed'
        json.dump(state, open(STATE, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
else:
    print(f'NOT READY (status={status}). Re-run later.')

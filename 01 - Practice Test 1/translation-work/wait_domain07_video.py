#!/usr/bin/env python3
"""轮询域 07 视频 artifact 直到完成并下载；带超时保护。"""
import json, os, subprocess, sys, time

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'nlm-media')
NLM = r'C:\Users\83773\AppData\Local\Programs\Python\Python314\Scripts\notebooklm.exe'
STATE = os.path.join(OUT, 'state.json')
VIDEO_DIR = os.path.join(OUT, 'video')

state = json.load(open(STATE, encoding='utf-8'))
st = state['07']
nb = st['notebook']
task = st['video_task']
dest = os.path.join(VIDEO_DIR, "07-供应链安全与审计监控.mp4")

def run(args, timeout=300):
    r = subprocess.run([NLM] + args, capture_output=True, text=True,
                       encoding='utf-8', errors='replace', timeout=timeout)
    out = r.stdout or ''
    i = out.find('{')
    if i < 0:
        return None
    try:
        return json.loads(out[i:])
    except Exception:
        return None

deadline = time.time() + 1800  # 30 min
poll_n = 0
while time.time() < deadline:
    poll_n += 1
    p = run(['artifact', 'poll', task, '-n', nb, '--json'])
    status = (p or {}).get('status', '?')
    print(f'poll#{poll_n} status={status}', flush=True)
    if status == 'completed':
        r = subprocess.run([NLM, 'download', 'video', dest, '-a', task, '-n', nb, '--force'],
                           capture_output=True, text=True, encoding='utf-8',
                           errors='replace', timeout=300)
        ok = os.path.exists(dest) and os.path.getsize(dest) > 0
        print(f'DOWNLOAD {"OK" if ok else "FAIL"} {dest} '
              f'{os.path.getsize(dest) if ok else 0} bytes', flush=True)
        if not ok:
            print('stdout:', r.stdout[-500:], 'stderr:', r.stderr[-500:], flush=True)
        st['video_status'] = 'completed' if ok else 'download_failed'
        json.dump(state, open(STATE, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        sys.exit(0 if ok else 2)
    if status in ('failed', 'cancelled', 'error'):
        print(f'TERMINAL status={status} error={(p or {}).get("error")}', flush=True)
        st['video_status'] = status
        json.dump(state, open(STATE, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        sys.exit(3)
    time.sleep(30)

print('TIMEOUT waiting for domain 07 video', flush=True)
sys.exit(4)

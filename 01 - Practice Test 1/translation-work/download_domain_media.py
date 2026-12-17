#!/usr/bin/env python3
"""等待 7 域音视频生成完成并下载到 nlm-media/{video,audio}/。"""
import json, os, subprocess, sys, time

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'nlm-media')
NLM = r'C:\Users\83773\AppData\Local\Programs\Python\Python314\Scripts\notebooklm.exe'
STATE = os.path.join(OUT, 'state.json')
VIDEO_DIR = os.path.join(OUT, 'video')
AUDIO_DIR = os.path.join(OUT, 'audio')
os.makedirs(VIDEO_DIR, exist_ok=True)
os.makedirs(AUDIO_DIR, exist_ok=True)

def run(args, timeout=300):
    r = subprocess.run([NLM] + args, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
    out = r.stdout or ''
    i = out.find('{')
    if i < 0:
        return None
    try:
        return json.loads(out[i:])
    except Exception:
        return None

state = json.load(open(STATE, encoding='utf-8'))
for num in sorted(state):
    st = state[num]
    nb = st['notebook']
    for kind, key, task in [('video', 'video_task', st.get('video_task')),
                            ('audio', 'audio_task', st.get('audio_task'))]:
        if not task:
            print(f'[{num}] {kind}: no task', flush=True)
            continue
        p = run(['artifact', 'poll', task, '-n', nb, '--json'])
        status = (p or {}).get('status', '?')
        print(f'[{num}] {kind} status={status}', flush=True)
        if status != 'completed':
            continue
        target_dir = VIDEO_DIR if kind == 'video' else AUDIO_DIR
        ext = '.mp4' if kind == 'video' else '.m4a'
        dest = os.path.join(target_dir, f"{num}-{st['zh']}{ext}")
        r = subprocess.run([NLM, 'download', kind, dest, '-a', task, '-n', nb, '--force'],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300)
        ok = os.path.exists(dest) and os.path.getsize(dest) > 0
        print(f'[{num}] {kind} download={"OK" if ok else "FAIL"} {dest} '
              f'{os.path.getsize(dest) if ok else 0} bytes', flush=True)
        if not ok:
            print('  stdout:', r.stdout[-400:], 'stderr:', r.stderr[-400:], flush=True)

print('DONE')

#!/usr/bin/env bash
set -u
export CODEBUDDY_SAFE_DELETE_ENABLED=0
cd /c/Users/83773/ft || exit 1
LOG=/d/kcsa-practice-exam/istio-lab/batch_render2.log
: > "$LOG"
ORDER="kcsa-p3-06-threat-model kcsa-p3-02-cluster-components kcsa-p1-05-compliance-frameworks kcsa-p2-05-compliance-frameworks kcsa-p4-04-platform-security kcsa-p4-02-cluster-components kcsa-p3-01-overview kcsa-x-00-mixed-practice kcsa-p2-02-cluster-components kcsa-p1-04-platform-security kcsa-p2-04-platform-security kcsa-p3-04-platform-security kcsa-p1-02-cluster-components kcsa-p3-05-compliance-frameworks kcsa-p4-05-compliance-frameworks kcsa-p3-03-security-fundamentals kcsa-p1-03-security-fundamentals kcsa-p4-03-security-fundamentals kcsa-p2-03-security-fundamentals"
for s in $ORDER; do
  d="videos/standalone/$s"
  final="$d/out/$s-zh-1080p60.mp4"
  if [ -s "$final" ]; then echo "SKIP_DONE $s" >> "$LOG"; continue; fi
  if [ -s "$d/out/zh/video.mp4" ] && [ -s "$d/out/zh/video.json" ]; then
    echo "=== $s finish-only $(date '+%H:%M:%S')" >> "$LOG"
  else
    rm -f "$d/.ft-work.lock"
    echo "=== $s render $(date '+%H:%M:%S')" >> "$LOG"
    node kit/tools/render.js "$d" --lang zh >> "$LOG" 2>&1
    rc=$?
    echo "RENDER_RC=$rc" >> "$LOG"
    if [ $rc -ne 0 ]; then echo "FAIL_RENDER $s" >> "$LOG"; continue; fi
    echo "=== $s finish $(date '+%H:%M:%S')" >> "$LOG"
  fi
  node kit/tools/finish.js "$d" --lang zh >> "$LOG" 2>&1
  rc=$?
  echo "FINISH_RC=$rc" >> "$LOG"
  if [ $rc -ne 0 ]; then echo "FAIL_FINISH $s" >> "$LOG"; fi
done
echo "BATCH_RENDER2_DONE $(date '+%H:%M:%S')" >> "$LOG"

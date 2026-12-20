#!/usr/bin/env bash
set -u
cd /c/Users/83773/ft || exit 1
LOG=/d/kcsa-practice-exam/istio-lab/batch_render.log
: > "$LOG"
ORDER="kcsa-p2-06-threat-model kcsa-p1-06-threat-model kcsa-p4-06-threat-model kcsa-p2-01-overview kcsa-p3-06-threat-model kcsa-p3-02-cluster-components kcsa-p1-05-compliance-frameworks kcsa-p2-05-compliance-frameworks kcsa-p4-04-platform-security kcsa-p4-02-cluster-components kcsa-p3-01-overview kcsa-x-00-mixed-practice kcsa-p2-02-cluster-components kcsa-p1-04-platform-security kcsa-p2-04-platform-security kcsa-p3-04-platform-security kcsa-p1-02-cluster-components kcsa-p3-05-compliance-frameworks kcsa-p4-05-compliance-frameworks kcsa-p3-03-security-fundamentals kcsa-p1-03-security-fundamentals kcsa-p4-03-security-fundamentals kcsa-p2-03-security-fundamentals"
for s in $ORDER; do
  d="videos/standalone/$s"
  echo "=== $s render $(date '+%H:%M:%S')" >> "$LOG"
  node kit/tools/render.js "$d" --lang zh >> "$LOG" 2>&1
  rc=$?
  echo "RENDER_RC=$rc" >> "$LOG"
  if [ $rc -ne 0 ]; then echo "FAIL_RENDER $s" >> "$LOG"; continue; fi
  echo "=== $s finish $(date '+%H:%M:%S')" >> "$LOG"
  node kit/tools/finish.js "$d" --lang zh >> "$LOG" 2>&1
  rc=$?
  echo "FINISH_RC=$rc" >> "$LOG"
  if [ $rc -ne 0 ]; then echo "FAIL_FINISH $s" >> "$LOG"; fi
done
echo "BATCH_RENDER_DONE $(date '+%H:%M:%S')" >> "$LOG"

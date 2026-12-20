#!/usr/bin/env bash
set -u
cd /c/Users/83773/ft || exit 1
LOG=/d/kcsa-practice-exam/istio-lab/batch_voice_rest.log
: > "$LOG"
for d in videos/standalone/kcsa-*; do
  s=$(basename "$d")
  [ "$s" = "kcsa-p1-01-overview" ] && continue
  [ "$s" = "kcsa-p4-03-security-fundamentals" ] && continue
  echo "=== $s tts" >> "$LOG"
  node kit/tools/tts.js "$d" --lang zh >> "$LOG" 2>&1
  rc=$?
  echo "TTS_RC=$rc" >> "$LOG"
  if [ $rc -ne 0 ]; then echo "FAIL_TTS $s" >> "$LOG"; continue; fi
  echo "=== $s audio" >> "$LOG"
  node kit/tools/audio.js "$d" --lang zh >> "$LOG" 2>&1
  rc=$?
  echo "AUDIO_RC=$rc" >> "$LOG"
  if [ $rc -ne 0 ]; then echo "FAIL_AUDIO $s" >> "$LOG"; fi
done
echo "BATCH_VOICE_REST_DONE" >> "$LOG"

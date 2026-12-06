#!/bin/bash
set -euo pipefail
set -x
START=$(date +%s)
printf 'RERUN_TASK17_REMOTE_START=%s\n' "$(date --iso-8601=seconds)"

printf '\n===== TASK 17 remote assertions =====\n'
static=$(ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@servera 'cat /etc/motd.d/todays_message')
printf 'STATIC_CONTENT=%s\n' "$static"
test "$static" = 'The sun goes down, and then the moon comes  up'

dynamic=$(ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@serverf 'cat /etc/issue.d/todays_issue')
printf 'DYNAMIC_CONTENT=%s\n' "$dynamic"
test "$dynamic" = 'After the moon goes down, the sun comes up'

accounts=$(ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@servera 'getent passwd jeff; getent passwd jane; getent passwd jack')
printf 'USER_ACCOUNTS\n%s\n' "$accounts"
test "$(printf '%s\n' "$accounts" | awk -F: '$1=="jeff"{print $3}')" = 1234
test "$(printf '%s\n' "$accounts" | awk -F: '$1=="jane"{print $3}')" = 3456
test "$(printf '%s\n' "$accounts" | awk -F: '$1=="jack"{print $3}')" = 7890

printf 'RERUN_TASK17_REMOTE_VERIFIED\nTOTAL_ELAPSED_SECONDS=%s\n' "$(( $(date +%s) - START ))"

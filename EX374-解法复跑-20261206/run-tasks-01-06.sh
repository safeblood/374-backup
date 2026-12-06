#!/bin/bash
set -euo pipefail
set -x
START=$(date +%s)
printf 'RERUN_TASKS_1_6_START=%s\n' "$(date --iso-8601=seconds)"

printf '\n===== TASK 1: Git configuration =====\n'
cd /home/student
git --version
test "$(git config --global user.name)" = student
test "$(git config --global user.email)" = student@lab.example.com
test "$(git config --global push.default)" = simple
git config --global --get-regexp '^(user\.name|user\.email|push\.default)$'

printf '\n===== TASK 2: create_users =====\n'
cd /home/student/create_users
/usr/bin/time -f 'TASK2_ELAPSED=%E' ansible-navigator run -m stdout create_users.yml
ansible all -i inventory -a 'id greg'
ansible all -i inventory -a 'id david'
git diff --check
test -z "$(git status --porcelain --untracked-files=no)"
git log -1 --oneline

printf '\n===== TASK 3: httpd_alias =====\n'
cd /home/student/httpd_alias
/usr/bin/time -f 'TASK3_ELAPSED=%E' ansible-navigator run -m stdout install_httpd_alias.yml
ansible dev -i inventory -a 'test -f /etc/httpd/conf.d/alias.conf'
ansible dev -i inventory -a 'systemctl is-active httpd'
git diff --check
test -z "$(git status --porcelain --untracked-files=no)"
git log -1 --oneline

printf '\n===== TASK 4: manage_content =====\n'
cd /home/student/manage_content
/usr/bin/time -f 'TASK4_UNTAGGED_ELAPSED=%E' ansible-navigator run -m stdout manage_content.yml
/usr/bin/time -f 'TASK4_ALPHA_ELAPSED=%E' ansible-navigator run -m stdout manage_content.yml -t alpha
test "$(curl -fsS --max-time 15 http://servera)" = 'Que Sera, Sera'
printf 'ALPHA_CONTENT='; curl -fsS --max-time 15 http://servera; printf '\n'
/usr/bin/time -f 'TASK4_BETA_ELAPSED=%E' ansible-navigator run -m stdout manage_content.yml -t beta
test "$(curl -fsS --max-time 15 http://servera)" = 'Whatever will be, will be'
printf 'BETA_CONTENT='; curl -fsS --max-time 15 http://servera; printf '\n'
git diff --check
test -z "$(git status --porcelain --untracked-files=no)"
git log -1 --oneline

printf '\n===== TASK 5: tune_ansible =====\n'
cd /home/student/tune_ansible
test "$(git config --get remote.origin.url)" = 'https://git.lab.example.com/student/tune_ansible.git'
grep -E '^(forks|gathering)[[:space:]]*=' ansible.cfg
ansible-config dump | grep -E '^(DEFAULT_FORKS|DEFAULT_GATHERING)\('
git diff --check
test -z "$(git status --porcelain --untracked-files=no)"
git log -1 --oneline

printf '\n===== TASK 6: create_users_complex =====\n'
cd /home/student/create_users_complex
/usr/bin/time -f 'TASK6_ELAPSED=%E' ansible-navigator run -m stdout manage_accounts.yml
ansible all -i inventory -a 'getent passwd bach'
ansible all -i inventory -a 'getent passwd handel'
ansible all -i inventory -a 'getent passwd mozart'
for f in password-bach password-handel password-mozart; do
  test -s "$f"
  stat -c '%n mode=%a bytes=%s' "$f"
done
git diff --check
test -z "$(git status --porcelain --untracked-files=no)"
git log -1 --oneline

printf '\n===== TRACKED GIT STATE =====\n'
for repo in create_users httpd_alias manage_content tune_ansible create_users_complex; do
  printf '%s ' "$repo"
  git -C "/home/student/$repo" log -1 --format='%h %s'
  test -z "$(git -C "/home/student/$repo" status --porcelain --untracked-files=no)"
done
printf 'RERUN_TASKS_1_6_VERIFIED\nTOTAL_ELAPSED_SECONDS=%s\n' "$(( $(date +%s) - START ))"

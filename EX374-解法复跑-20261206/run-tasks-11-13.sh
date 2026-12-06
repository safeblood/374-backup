#!/bin/bash
set -euo pipefail
set -x
START=$(date +%s)
printf 'RERUN_TASKS_11_13_START=%s\n' "$(date --iso-8601=seconds)"

printf '\n===== TASK 11: dynamic inventory and execution environment =====\n'
cd /home/student/dynamic_inventory
test -x main.sh
test -x ldap-freeipa.py
/usr/bin/time -f 'TASK11_ELAPSED=%E' ./main.sh
cat > /tmp/ex374-verify-task11.yml <<'YAML'
---
- hosts: testing:apps:web
  gather_facts: false
  become: true
  tasks:
    - ansible.builtin.stat:
        path: /etc/motd.d/banner
      register: banner
    - ansible.builtin.assert:
        that:
          - banner.stat.exists
      when: inventory_hostname in groups['testing']
    - ansible.builtin.assert:
        that:
          - not banner.stat.exists
      when: inventory_hostname not in groups['testing']
    - ansible.builtin.slurp:
        src: /etc/motd.d/banner
      register: banner_body
      when: inventory_hostname in groups['testing']
    - ansible.builtin.assert:
        that:
          - (banner_body.content | b64decode | string) == 'The Sun comes up and then it goes down'
      when: inventory_hostname in groups['testing']
YAML
ansible-navigator run /tmp/ex374-verify-task11.yml -i ldap-freeipa.py --eei hub.lab.example.com/ee-dyninventory:1.0
rm -f /tmp/ex374-verify-task11.yml
git diff --check
test -z "$(git status --porcelain --untracked-files=no)"
git log -1 --oneline

printf '\n===== TASK 12: pass content, directory and file variables =====\n'
cd /home/student/master_playbook
test -x inventory.py
/usr/bin/time -f 'TASK12_ELAPSED=%E' ansible-navigator run master_playbook.yml -i inventory.py -e directory=/tmp/wjj -e content=nr -e file=wj --eei hub.lab.example.com/ee-dyninventory:1.0
cat > /tmp/ex374-verify-task12.yml <<'YAML'
---
- hosts: testing:apps:web
  gather_facts: false
  become: true
  tasks:
    - ansible.builtin.stat:
        path: /tmp/wjj/wj
      register: result
    - ansible.builtin.assert:
        that:
          - result.stat.exists
      when: inventory_hostname in groups['testing']
    - ansible.builtin.assert:
        that:
          - not result.stat.exists
      when: inventory_hostname not in groups['testing']
    - ansible.builtin.slurp:
        src: /tmp/wjj/wj
      register: body
      when: inventory_hostname in groups['testing']
    - ansible.builtin.assert:
        that:
          - (body.content | b64decode | string) == 'nr'
      when: inventory_hostname in groups['testing']
YAML
ansible-navigator run /tmp/ex374-verify-task12.yml -i inventory.py --eei hub.lab.example.com/ee-dyninventory:1.0
rm -f /tmp/ex374-verify-task12.yml
git diff --check
test -z "$(git status --porcelain --untracked-files=no)"
git log -1 --oneline

printf '\n===== TASK 13: run rhel.user.newuser only on testing =====\n'
cd /home/student/master_user
ansible-galaxy collection list -p /home/student/mycollections | grep -E 'rhel\.user[[:space:]]+1\.0\.0'
grep -F -- '- rhel.user.newuser' main.yml
/usr/bin/time -f 'TASK13_ELAPSED=%E' ansible-navigator run main.yml --ee false
cat > /tmp/ex374-task13-inventory <<'INI'
[testing]
servera
[other]
serverb
serverc
serverf
INI
cat > /tmp/ex374-verify-task13.yml <<'YAML'
---
- hosts: testing:other
  gather_facts: false
  tasks:
    - ansible.builtin.command: getent passwd {{ item.name }}
      loop: "{{ users_to_check }}"
      register: accounts
      changed_when: false
      failed_when: false
    - ansible.builtin.assert:
        that:
          - item.rc == 0
          - item.stdout.split(':')[2] == (item.item.uid | string)
      loop: "{{ accounts.results }}"
      loop_control:
        label: "{{ item.item.name }}"
      when: inventory_hostname == 'servera'
    - ansible.builtin.assert:
        that:
          - item.rc != 0
      loop: "{{ accounts.results }}"
      loop_control:
        label: "{{ item.item.name }}"
      when: inventory_hostname != 'servera'
  vars:
    users_to_check:
      - { name: jeff, uid: 1234 }
      - { name: jane, uid: 3456 }
      - { name: jack, uid: 7890 }
YAML
ansible-navigator run /tmp/ex374-verify-task13.yml -i /tmp/ex374-task13-inventory --ee false
rm -f /tmp/ex374-task13-inventory /tmp/ex374-verify-task13.yml
git diff --check
test -z "$(git status --porcelain --untracked-files=no)"
git log -1 --oneline

printf 'RERUN_TASKS_11_13_VERIFIED\nTOTAL_ELAPSED_SECONDS=%s\n' "$(( $(date +%s) - START ))"

#!/bin/bash

function pad {
  echo -e " $(date +%H:%M) [\e[1;36m${1}\e[0;39m]\t\e[1;32m${2}\e[0;39m"
}
function LINE {
  STTY_SIZE=$(stty size)
  STTY_COLUMNS=$(echo $STTY_SIZE | cut -f2 -d" ")
  yes = 2>/dev/null | sed $STTY_COLUMNS'q' | tr -d '\n'
  printf "\n"
}

function check_tcp_port {
  # for wait_online
  if [[ ${#1} -gt 0 && ${#2} -gt 0 ]]; then
    # Sending it to the log always returns 0
    ($(echo "sven" >/dev/tcp/$1/$2)) && return 0
  fi
  return 1
}
function wait_online {
  # for available
  local TARGET=$1
  while ! ping -c1 -w1 ${TARGET} &> /dev/null
  do
    sleep 1s
  done
  while ! check_tcp_port ${TARGET} 22 2>/dev/null
  do
    sleep 1s
  done
}
function check_env {
  if [[ "$(id -u)" -ne "1000" ]]; then
    echo -e '\e[1;31mError:\e[0;39m this script must be run as \e[1;36mkiosk\e[0;39m!'
    exit
  fi
  if [[ "$(hostname -s)" -ne "foundation0" ]]; then
    echo -e '\e[1;31mError:\e[0;39m this script must be run on \e[1;33mfoundation0\e[0;39m!'
    exit
  fi
  # AMD-msrs
  ssh root@localhost '
  echo "options kvm ignore_msrs=1" > /etc/modprobe.d/kvm-ignore-msrs.conf
  echo 1 > /sys/module/kvm/parameters/ignore_msrs'
}

function serverab_setup {
  for i in server{a,b}; do
    pad $i "configure httpd" | tee -a ${LOG_FILE}
    ssh root@$i '
      dnf -y install httpd && \
      echo Welcome to the example.com intranet! > /var/www/html/index.html && \
      firewall-cmd --permanent --add-service=http && \
      firewall-cmd --add-service=http && \
      systemctl enable --now httpd
    ' >&4 2>&1
  done
}

function workstation_setup {
  pad workstation "create ~student/.ansible-navigator.yml" | tee -a ${LOG_FILE}
  ssh student@workstation 'dnf -y remove ansible-navigator' >&4 2>&1
  ssh student@workstation '
  cat <<EOF> ~student/.ansible-navigator.yml  
ansible-navigator:
  execution-environment:
    image: ee-supported-rhel8:latest
    pull:
      policy: missing
EOF
  ' >&4 2>&1
}

function classroom_setup {
  # for 9,10
  pad classroom "kvm is connected to internat" | tee -a ${LOG_FILE}
  ssh root@classroom 'rht-setup-ifcfg && rht-config-nat' >&4 2>&1
}

function foundation_setup {
  ## 0 git
  cd
  git config --global user.name student
  git config --global user.email student@lab.example.com
  git config --global push.default simple
  git config --global http.sslVerify false
  ssh root@localhost cp /home/kiosk/ex374/index.html /content/slides/ >&4 2>&1
  ssh root@localhost cp /home/kiosk/ex374/exam-grade.sh /usr/local/bin/ >&4 2>&1
  ssh root@localhost cp /home/kiosk/ex374/exam-grade.sh /usr/local/bin/exam-grade >&4 2>&1
  ssh root@localhost chmod +x /usr/local/bin/* >&4 2>&1
  ## 2 create_users project
  FOLDER=create_users
  mkdir ${FOLDER}
  cd ${FOLDER}
  cat > ansible.cfg <<EOC
[defaults]
collections_paths = /home/student/mycollections 
inventory = ./inventory
remote_user = devops
ask_pass = false

[privilege_escalation]
become = false
become_method = sudo
become_user = root
become_ask_pass = false
EOC
  cat > inventory <<EOI
[dev]
servera
[prod]
serverb
EOI
  cat > user_list.yml <<EOL
users:
  - name: david
    group: developer
  - name: fred
    group: manager
  - name: sally
    group: developer
EOL
  cat > create_users.yml <<EOY
---
- name: add groups
  hosts: dev prod
  become: yes

  vars_files:
    - user_list.yml

  tasks:
    - name: add developer accounts
      group:
        name: "{{ item.group }}"
        state: present
      with_items: "{{ users }}"

- name: create user accounts 
  hosts: dev prod
  become: yes

  vars_files:
    - user_list.yml

  tasks:
    - name: add user accounts
      user:
        name: "{{ item.name }}"
        password: "{{ 'flectrag' | password_hash('sha512') }}"
        groups: "{{ item.group }}"
        append: yes
      with_items: "{{ users }}"
EOY
  git init
  git add .
  git commit -m 1
  git remote add origin https://student:Student"%40"123@git.lab.example.com/student/create_users.git
  git push origin master
  cd ..
  rm -rf ${FOLDER}

  ## 3 httpd_alias project
  FOLDER=httpd_alias
  mkdir ${FOLDER}
  cd ${FOLDER}
  cat > ansible.cfg <<EOC
[defaults]
inventory = ./inventory
remote_user = devops
ask_pass = false

[privilege_escalation]
become = false
become_method = sudo
become_user = root
become_ask_pass = false
EOC
  cat > inventory <<EOI
[dev]
servera
[prod]
serverb
EOI
  cat > install_httpd_alias.yml <<EOY
---
- name: Add Apache alias
  hosts: prod
  become: yes

  tasks:
    - name: copy alias file
      copy:
        src: alias.conf
        dest: /etc/httpd/conf.d
EOY
  cat > alias.conf <<EOA
Alias /alias /var/run/httpd 
<Directory "/var/run/httpd/">
Options Indexes FollowSymLinks
Require all granted
#This line intentionally left blank
</Directory>
EOA
  git init
  git add .
  git commit -m 1
  git remote add origin https://student:Student"%40"123@git.lab.example.com/student/httpd_alias.git
  git push origin master
  cd ..
  rm -rf ${FOLDER}

  ## 4 manage_content project
  FOLDER=manage_content
  mkdir ${FOLDER}
  cd ${FOLDER}
  cat > ansible.cfg <<EOC
[defaults]
collections_paths = /home/student/mycollections
inventory = ./inventory
remote_user = devops
ask_pass = false

[privilege_escalation]
become = false
become_method = sudo
become_user = root
become_ask_pass = false
EOC
  cat > inventory <<EOI
[dev]
servera
[prod]
serverb
EOI
  cat > manage_content.yml <<EOY
---
- name: Deploy content
  hosts: dev
  become: yes
EOY
  git init
  git add .
  git commit -m 1
  git remote add origin https://student:Student"%40"123@git.lab.example.com/student/manage_content.git
  git push origin master
  cd ..
  rm -rf ${FOLDER}

  ## 5 tune_ansible project
  FOLDER=tune_ansible
  mkdir ${FOLDER}
  cd ${FOLDER}
  cat > ansible.cfg <<EOC
[defaults]
collections_paths = /home/student/mycollections
inventory = ./inventory
remote_user = devops
ask_pass = false

[privilege_escalation]
become = false
become_method = sudo
become_user = root
become_ask_pass = false
EOC
  cat > inventory <<EOI
[dev]
servera
[prod]
serverc
EOI
  git init
  git add .
  git commit -m 1
  git remote add origin https://student:Student"%40"123@git.lab.example.com/student/tune_ansible.git
  git push origin master
  cd ..
  rm -rf ${FOLDER}

  ## 6 create_users_complex project
  FOLDER=create_users_complex
  mkdir ${FOLDER}
  cd ${FOLDER}
  cat > ansible.cfg <<EOC
[defaults]
collections_paths = /home/student/mycollections 
inventory = ./inventory
remote_user = devops
ask_pass = false

[privilege_escalation]
become = false
become_method = sudo
become_user = root
become_ask_pass = false
EOC
  cat > inventory <<EOI
[dev]
servera
serverc
[prod]
serverb
EOI
  cat > user_information.yml <<EOY
users:
  - name:   bach
    first:  johann
    middle: sebastian
    last:   bach
    uid:    2000
  - name:   handel
    first:  george
    middle: frideric
    last:   handel
    uid:    2001
  - name:   mozart
    first:  wolfgang
    middle: amadeus
    last:   mozart
    uid:    2002
EOY
  git init
  git add .
  git commit -m 1
  git remote add origin https://student:Student"%40"123@git.lab.example.com/student/create_users_complex.git
  git push origin master
  cd ..
  rm -rf ${FOLDER}

  ## 8 custom_collection project
  FOLDER=custom_collection
  mkdir ${FOLDER}
  cd ${FOLDER}
  cat > users.conf <<EOU
jeff:present:1234
jane:present:3456
jack:present:7890
EOU
  cat > tasks_main.yml <<EOY
---
# tasks file for newuser
- name: Create User accounts
  user:
    name: "{{ item.split(':').0 }}"
    state: "{{ item.split(':').1 }}"
    uid: "{{ item.split(':').2 }}"
  loop: "{{ lookup('file', 'users.conf').splitlines() }}"
EOY
  git init
  git add .
  git commit -m 1
  git remote add origin https://student:Student"%40"123@git.lab.example.com/student/custom_collection.git
  git push origin master
  cd ..
  rm -rf ${FOLDER}

  ## 11 dynamic_inventory project
  FOLDER=dynamic_inventory
  mkdir ${FOLDER}
  cd ${FOLDER}
  cat > ansible.cfg <<EOC
[defaults]
collections_paths = /home/student/mycollections
inventory = ./inventory
remote_user = devops
ask_pass = false

[privilege_escalation]
become = false
become_method = sudo
become_user = root
become_ask_pass = false
EOC
  cat > ldap-freeipa.py <<EOP
#!/usr/bin/python3

from subprocess import Popen,PIPE
import sys
import json

result = {}
result['testing'] = {}
result['testing']['hosts'] = ['serverf']
result['testing']['vars'] = {}
result['development'] = {}
result['development']['hosts'] = ['serverd']
result['development']['vars'] = {}
result['apps'] = {}
result['apps']['hosts'] = ['servera']
result['apps']['vars'] = {}
result['web'] = {}
result['web']['hosts'] = ['serverc']
result['web']['vars'] = {}


pipe = Popen(['getent', 'hosts'], stdout=PIPE, universal_newlines=True)

for line in pipe.stdout.readlines():
   s = line.split()
   if s[1].startswith('serverf'):
      result['testing']['hosts'].append(s[1])
   if s[1].startswith('serverd'):
      result['development']['hosts'].append(s[1])
   if s[1].startswith('servera'):
      result['apps']['hosts'].append(s[1])
   if s[1].startswith('serverc'):
      result['web']['hosts'].append(s[1])


if len(sys.argv) == 2 and sys.argv[1] == '--list':
    print(json.dumps(result))
elif len(sys.argv) == 3 and sys.argv[1] == '--host':
    print(json.dumps({}))
else:
    print("Requires an argument, please use --list or --host <host>")
EOP
  git init
  git add .
  git commit -m 1
  git remote add origin https://student:Student"%40"123@git.lab.example.com/student/dynamic_inventory.git
  git push origin master
  cd ..
  rm -rf ${FOLDER}

  ## 14 master_playbook project
  FOLDER=master_playbook
  mkdir ${FOLDER}
  cd ${FOLDER}
  cat > ansible.cfg <<EOC
[defaults]
collections_paths = /home/student/mycollections 
inventory = ./inventory
remote_user = devops
ask_pass = false

[privilege_escalation]
become = false
become_method = sudo
become_user = root
become_ask_pass = false
EOC
  cat > inventory.py <<EOI
#!/usr/bin/python3

from subprocess import Popen,PIPE
import sys
import json

result = {}
result['testing'] = {}
result['testing']['hosts'] = ['serverf.lab.example.com']
result['testing']['vars'] = {}
result['development'] = {}
result['development']['hosts'] = ['serverd.lab.example.com']
result['development']['vars'] = {}
result['apps'] = {}
result['apps']['hosts'] = ['servera.lab.example.com']
result['apps']['vars'] = {}
result['web'] = {}
result['web']['hosts'] = ['serverc.lab.example.com']
result['web']['vars'] = {}


pipe = Popen(['getent', 'hosts'], stdout=PIPE, universal_newlines=True)

for line in pipe.stdout.readlines():
   s = line.split()
   if s[1].startswith('serverf'):
      result['testing']['hosts'].append(s[1])
   if s[1].startswith('serverd'):
      result['development']['hosts'].append(s[1])
   if s[1].startswith('servera'):
      result['apps']['hosts'].append(s[1])
   if s[1].startswith('serverc'):
      result['web']['hosts'].append(s[1])


if len(sys.argv) == 2 and sys.argv[1] == '--list':
    print(json.dumps(result))
elif len(sys.argv) == 3 and sys.argv[1] == '--host':
    print(json.dumps({}))
else:
    print("Requires an argument, please use --list or --host <host>")
EOI
  git init
  git add .
  git commit -m 1
  git remote add origin https://student:Student"%40"123@git.lab.example.com/student/master_playbook.git
  git push origin master
  cd ..
  rm -rf ${FOLDER}

  ## 14 master_user project
  FOLDER=master_user
  mkdir ${FOLDER}
  cd ${FOLDER}
  cat > ansible.cfg <<EOC
[defaults]
collections_paths = /home/student/mycollections 
inventory = ./inventory
remote_user = devops
ask_pass = false

[privilege_escalation]
become = false
become_method = sudo
become_user = root
become_ask_pass = false
EOC
  git init
  git add .
  git commit -m 1
  git remote add origin https://student:Student"%40"123@git.lab.example.com/student/master_user.git
  git push origin master
  cd ..
  rm -rf ${FOLDER}
}

# Main
LOG_FILE=/tmp/$(basename $0).log
exec 4>${LOG_FILE}
echo $(date "+%b %d %T") foundation ============================================ >&4 2>&1
check_env
LINE
echo -e "Please wait a moment, about \e[1;37m15\e[0m minutes. 
If you see more details, please open a new terminal, and type 
    \e[1;32mtail -f ${LOG_FILE}\e[0;39m"
LINE

source /etc/rht
for i in ${RHT_VM0} ${RHT_VMS}; do
  pad foundation "$i is starting" | tee -a ${LOG_FILE}
  rht-vmctl -y reset $i >&4 2>&1
  wait_online $i
done

SPATH=$(dirname $0)

pad foundation "prepare resource for git server" | tee -a ${LOG_FILE}
foundation_setup >&4 2>&1
classroom_setup
workstation_setup
serverab_setup
echo $(date "+%b %d %T") foundation ============================================ >&4 2>&1

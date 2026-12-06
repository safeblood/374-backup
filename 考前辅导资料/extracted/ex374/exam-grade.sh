#!/bin/bash
SCORE=0
SCORE_COUNT=0
LOG_FACILITY=local0
LOG_PRIORITY=info
LOG_TAG="${0##*/}"
DEBUG=true
LOGGER='/usr/bin/logger'

function LINE {
  # 获取屏幕宽度
  screen_width=$(tput cols)
  for ((i=1; i<=screen_width; i++)); do
              echo -n "="
      done
    echo   # 换行
}

function pad {
  local text="$1"
  local dots='...............................................................'
  printf '%s%s  ' "${text}" "${dots:${#text}}"
}

function print_SUCCESS() {
  echo -ne ' \033[1;36mSUCCESS\033[0;39m\t'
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
    sleep 2s
  done
  while ! check_tcp_port ${TARGET} 22 2>/dev/null
  do
    sleep 1s
  done
  print_SUCCESS; echo "${TARGET}已重置并启动"

}

function padm {
    echo -e "\033[36m INFO:\t\033[39m\033[31m[$1]\033[39m\033[36m - $2 \033[39m"
}
function print_PASS() {
  echo -ne ' \033[1;32mPASS\033[0;39m\t'
}
function print_FAIL() {
  echo -ne ' \033[1;31mFAIL\033[0;39m\t'
}

function pads {
  echo -e "\nThe setup process completed successfully.\n"
}

function sshp {
  sshpass -p$3 ssh $1@$2 $4
}

function remote_CMD() {
  sshpass -pflectrag ssh root@$1 $2
}

function w_cmd () {
 ssh student@workstation $1
}
function a_cmd () {
 ssh root@servera $1
}
function b_cmd () {
 ssh root@serverb $1
}
function c_cmd () {
 ssh root@serverc $1
}
function d_cmd () {
 ssh root@serverd $1
}
function e_cmd () {
 ssh root@servere $1
}
function f_cmd () {
 ssh root@serverf $1
}

function LCOURSE() {
  echo -n " The results of your EX374: "
  LAST_COURSE=$(expr ${SCORE} \* 300 / ${SCORE_COUNT})
  if [ $LAST_COURSE -ge 210 ]; then
    print_PASS ; echo -e " Your score: \033[1;32m${LAST_COURSE}\033[0;39m"
  else
    print_FAIL ; echo -e " Your score: \033[1;31m${LAST_COURSE}\033[0;39m"
  fi
}

#### GRADE ####
function grade_git {
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if w_cmd  "git config --global -l | grep 'user.name=student' &>/dev/null"; then
    SCORE=$(expr $SCORE + 1 ) 
    print_PASS ; echo "Git user name: student"
  else
    print_FAIL ; echo "Git user name: student"
  fi
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 ) 
  if w_cmd "git config --global -l | grep 'user.email=student@lab.example.com' &>/dev/null"; then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "Git 用户电子邮箱: student@lab.example.com"
  else
    print_FAIL ; echo "Git 用户电子邮箱: student@lab.example.com"
  fi
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 ) 
  if w_cmd "git config --global -l | grep 'push.default=simple' &>/dev/null"; then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "Default push method: simple"
  else
    print_FAIL ; echo "Default push method: simple"
  fi
}
function grade_user {
  w_cmd "rm -rf /tmp/repos/*"
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if w_cmd "rpm -q ansible-navigator &>/dev/null"; then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "安装ansible-navigator"
  else
    print_FAIL ; echo "安装ansible-navigator"
  fi

  w_cmd "podman login hub.lab.example.com -u student -p redhat123" &>/dev/null
  w_cmd "cd /tmp/repos;git clone https://student:Student'%40'123@git.lab.example.com/student/create_users" &>/dev/null

    SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if w_cmd " cat /tmp/repos/create_users/user_list.yml | grep  'name: greg' &>/dev/null" && w_cmd " cat /tmp/repos/create_users/user_list.yml | grep 'group: developer' &>/dev/null"; then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "在 developer 组中添加用户 greg"
  else
    print_FAIL ; echo "在 developer 组中添加用户 greg"
  fi
     SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if w_cmd " cat /tmp/repos/create_users/inventory | grep -A2 dev |grep serverc &>/dev/null"; then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "在 dev 组中添加 serverc 节点"
  else
    print_FAIL ; echo "在 dev 组中添加 serverc 节点"
  fi

  w_cmd " ansible-navigator run -i /tmp/repos/create_users/inventory -m stdout /tmp/repos/create_users/create_users.yml " &>/dev/null 
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if a_cmd "id greg 2>/dev/null | grep -q developer"  && b_cmd "id greg 2>/dev/null | grep -q developer" && c_cmd "id greg 2>/dev/null | grep -q developer"; then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "运行create_users.yml剧本检查greg用户和developer组"
  else
    print_FAIL ; echo "运行create_users.yml剧本检查greg用户和developer组"
  fi
}

function grade_http {
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  w_cmd "rm -rf /tmp/repos/*"
  a_cmd "rm -f /etc/httpd/conf.d/alias.conf" &>/dev/null
  w_cmd "cd /tmp/repos;git clone https://student:Student'%40'123@git.lab.example.com/student/httpd_alias.git" &>/dev/null
  if w_cmd " cat /tmp/repos/httpd_alias/install_httpd_alias.yml | grep notify &>/dev/null" && w_cmd " cat /tmp/repos/httpd_alias/install_httpd_alias.yml | grep -A5 handlers |grep httpd  &>/dev/null" &&  w_cmd " cat /tmp/repos/httpd_alias/install_httpd_alias.yml | grep -A5 handlers |grep restarted  &>/dev/null"; then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "只有在安装别名时，才会重启httpd服务器"
  else
    print_FAIL ; echo "只有在安装别名时，才会重启httpd服务器"
  fi 

  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  w_cmd "cd /tmp/repos/httpd_alias/; ansible-navigator run -i /tmp/repos/httpd_alias/inventory -m stdout /tmp/repos/httpd_alias/install_httpd_alias.yml | grep  'RUNNING HANDLER' " &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "第一次运行install_httpd_alias.yml剧本检查handlers执行 "
  else
    print_FAIL ; echo "第一次运行install_httpd_alias.yml剧本检查handlers执行"
  fi
   SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if ! w_cmd " ansible-navigator run -i /tmp/repos/httpd_alias/inventory -m stdout /tmp/repos/httpd_alias/install_httpd_alias.yml | grep  'RUNNING HANDLER' " &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "第二次运行install_httpd_alias.yml剧本检查handlers没有执行 "
  else
    print_FAIL ; echo "第二次运行install_httpd_alias.yml剧本检查handlers没有执行"
  fi
}

function grade_tags {
  w_cmd "rm -rf /tmp/repos/*"
  w_cmd "cd /tmp/repos;git clone https://student:Student'%40'123@git.lab.example.com/student/manage_content.git" &>/dev/null
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
   w_cmd " ansible-navigator run -i /tmp/repos/manage_content/inventory -m stdout /tmp/repos/manage_content/manage_content.yml -t alpha " &>/dev/null 
   if curl http://servera 2>/dev/null |grep 'Que Sera' &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "运行manage_content.yml剧本带alpha标签时浏览网站内容"
  else
    print_FAIL ; echo "运行manage_content.yml剧本带alpha标签时浏览网站内容"
  fi
  
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
   w_cmd " ansible-navigator run -i /tmp/repos/manage_content/inventory -m stdout /tmp/repos/manage_content/manage_content.yml -t beta " &>/dev/null                      
   if curl http://servera 2>/dev/null |grep 'Whatever will be' &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "运行manage_content.yml剧本带beta标签时浏览网站内容"
  else
    print_FAIL ; echo "运行manage_content.yml剧本带beta标签时浏览网站内容"
  fi
}

function grade_tune {
  w_cmd "rm -rf /tmp/repos/*"
  w_cmd "cd /tmp/repos;git clone https://student:Student'%40'123@git.lab.example.com/student/tune_ansible.git" &>/dev/null
SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if w_cmd "cat /tmp/repos/tune_ansible/ansible.cfg 2>/dev/null | grep 'gathering.*=.*explicit'" &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "默认情况下,禁用事实收集"
  else
    print_FAIL ; echo "默认情况下,禁用事实收集"
  fi
  
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if w_cmd "cat /tmp/repos/tune_ansible/ansible.cfg 2>/dev/null | grep 'forks.*=.*45'" &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "最大并发主机连接数为 45"
  else
    print_FAIL ; echo "最大并发主机连接数为 45"
  fi
}
function grade_users_complex {
  w_cmd "rm -rf /tmp/repos/*"
  w_cmd "cd /tmp/repos;git clone https://student:Student'%40'123@git.lab.example.com/student/create_users_complex.git" &>/dev/null
   SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
   w_cmd " ansible-navigator run -i /tmp/repos/create_users_complex/inventory -m stdout /tmp/repos/create_users_complex/manage_accounts.yml " &>/dev/null 
  if a_cmd "cat /etc/passwd | grep bach |grep 2000 |grep 'Johann.* Sebastian.* Bach' " &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "运行manage_accounts.yml剧本检查创建用户bach"
  else
    print_FAIL ; echo "运行manage_accounts.yml剧本检查创建用户bach"
  fi

   SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
   scp workstation:/tmp/repos/create_users_complex/password-bach . &>/dev/null
   bach_pass=$( cat password-bach 2>/dev/null | awk '{print $1}' )
   if sshpass -p$bach_pass  ssh bach@servera whoami |grep -q bach  ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "验证bach用户的密码"
  else
    print_FAIL ; echo "验证bach用户的密码"
  fi
}

function grade_collection {
  w_cmd "rm -rf /tmp/repos/*"
SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if w_cmd "ansible-galaxy collection list -p /home/student/mycollections | grep 'redhat.rhel_system_roles 1.20.0' " &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "Collection 安装在/home/student/mycollections目录中"
  else
    print_FAIL ; echo "Collection 安装在/home/student/mycollections目录中"
  fi
}
function grade_custom_collection {
  w_cmd "rm -rf /tmp/repos/*"
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  w_cmd "mkdir /tmp/repos/collection" &>/dev/null
  cat >  /var/tmp/ansible.cfg << EOF
[defaults]
inventory = ./inventory
collections_paths = ./collections
[galaxy]
server_list = published_repo
[galaxy_server.published_repo]
url=https://hub.lab.example.com/api/galaxy/content/published/
username=admin
password=redhat
EOF
  scp /var/tmp/ansible.cfg student@workstation:/tmp/repos/collection/ansible.cfg &>/dev/null
  w_cmd "cd /tmp/repos/collection/ ; ansible-galaxy collection download rhel.user" &>/dev/null
  if w_cmd "ls /tmp/repos/collection/collections/rhel-user-1.0.0.tar.gz " &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "上传Collection rhel.user到hub.lab.example.com的rhel命名空间下"
  else
    print_FAIL ; echo "上传Collection rhel.user到hub.lab.example.com的rhel命名空间下"
  fi
 SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  w_cmd "cd /tmp/repos/collection/collections ;tar xf rhel-user-1.0.0.tar.gz" &>/dev/null
  if w_cmd "cat /tmp/repos/collection/collections/roles/newuser/files/users.conf 2>/dev/null | grep jack " &>/dev/null  && w_cmd "cat /tmp/repos/collection/collections/roles/newuser/tasks/main.yml 2>/dev/null |grep lookup" &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "文件tasks_main.yml和users.conf存放在roles/newuser中"
  else
    print_FAIL ; echo "文件tasks_main.yml和users.conf存放在roles/newuser中"
  fi
}


function grade_build_1 {
  w_cmd "rm -rf /tmp/repos/*"
SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  podman login -u admin -p redhat &>/dev/null
  if w_cmd "podman images | grep 'ee-user-supported.*2.2'" &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "本地镜像中存在自定义执行环境ee-user-supported:2.2"
  else
    print_FAIL ; echo "本地镜像中存在自定义执行环境ee-user-supported:2.2"
  fi
  
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  w_cmd "podman rmi hub.lab.example.com/ee-user-supported:2.2" &>/dev/null
  w_cmd "podman pull hub.lab.example.com/ee-user-supported:2.2" &>/dev/null
  if w_cmd "podman images | grep 'hub.lab.example.com/ee-user-supported.*2.2'" &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "hub仓库中存在自定义执行环境ee-user-supported:2.2"
  else
    print_FAIL ; echo "hub仓库中存在自定义执行环境ee-user-supported:2.2"
  fi
}
function grade_build_2 {
  w_cmd "rm -rf /tmp/repos/*"
SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  w_cmd "podman login -u admin -p redhat" &>/dev/null
  if w_cmd "podman images | grep 'ee-dyninventory.*1.0'" &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "本地镜像中存在自定义执行环境ee-dyninventory:1.0"
  else
    print_FAIL ; echo "本地镜像中存在自定义执行环境ee-dyninventory:1.0"
  fi
  
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  w_cmd "podman rmi hub.lab.example.com/ee-dyninventory:1.0" &>/dev/null
  w_cmd "podman pull hub.lab.example.com/ee-dyninventory:1.0" &>/dev/null
  if w_cmd "podman images | grep 'hub.lab.example.com/ee-dyninventory.*1.0'" &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "hub仓库中存在自定义执行环境ee-dyninventory:1.0"
  else
    print_FAIL ; echo "hub仓库中存在自定义执行环境ee-dyninventory:1.0"
  fi
}
function grade_dynamic_inventory {
  w_cmd "rm -rf /tmp/repos/*"
  w_cmd "cd /tmp/repos;git clone https://student:Student'%40'123@git.lab.example.com/student/dynamic_inventory.git" &>/dev/null
  w_cmd "echo ansible-navigator run /tmp/repos/dynamic_inventory/main.yml -i /tmp/repos/dynamic_inventory/ldap-freeipa.py --eei hub.lab.example.com/ee-dyninventory:1.0 > /tmp/repos/dynamic_inventory/main.sh " &>/dev/null 
  w_cmd "chmod +x /tmp/repos/dynamic_inventory/{main.sh,ldap-freeipa.py}" &>/dev/null
  w_cmd " /tmp/repos/dynamic_inventory/main.sh" &>/dev/null
   SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  f_cmd "cat /etc/motd.d/banner | grep 'The Sun comes up and then it goes down' " &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "脚本main.sh用于在自定义执行环境中使用动态清单运行剧本"
  else
    print_FAIL ; echo "脚本main.sh用于在自定义执行环境中使用动态清单运行剧本"
  fi
}
function grade_master_playbook {
  w_cmd "rm -rf /tmp/repos/*"
  w_cmd "podman login -u admin -p redhat" &>/dev/null
  w_cmd "cd /tmp/repos;git clone https://student:Student'%40'123@git.lab.example.com/student/master_playbook.git" &>/dev/null
  w_cmd "chmod +x /tmp/repos/master_playbook/inventory.py" &>/dev/null
  w_cmd "cd /tmp/repos/master_playbook/ ;ansible-navigator run master_playbook.yml -m stdout -i inventory.py -e directory=/tmp/mydir -e content="liweijie" -e file=lwj --eei hub.lab.example.com/ee-dyninventory:1.0" &>/dev/null
   SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  f_cmd "cat /tmp/mydir/lwj | grep liweijie " &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "创建剧本用于部署文件并且使用下列变量"
  else
    print_FAIL ; echo "创建剧本用于部署文件并且使用下列变量"
  fi
}


function grade_master_user {
  w_cmd "rm -rf /tmp/repos/*"
  w_cmd "cd /tmp/repos;git clone https://student:Student'%40'123@git.lab.example.com/student/master_user.git" &>/dev/null
  w_cmd "echo serverb >> /tmp/repos/master_user/inventory " &>/dev/null
  w_cmd "cd /tmp/repos/master_user/ ;ansible-navigator run main.yml -m stdout --ee false" &>/dev/null 
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  w_cmd "ansible-galaxy collection list -p /home/student/mycollections |grep rhel.user " &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "安装和使用rhel.user Collection"
  else
    print_FAIL ; echo "安装和使用rhel.user Collection"
  fi

   SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  b_cmd "tail /etc/passwd |grep jack | grep 7890 " &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "剧本运行时使用newuser角色创建用户"
  else
    print_FAIL ; echo "剧本运行时使用newuser角色创建用户"
  fi
}
function grade_awx_project {
  w_cmd "rm -rf /tmp/repos/*"
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  w_cmd "curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/projects/ -k | jq |grep -A4 'DO374 copy file project' | grep 'status.*successful' "  &>/dev/null;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "创建Ansible automation controller项目DO374 copy file project"
  else
    print_FAIL ; echo "创建Ansible automation controller项目DO374 copy file project"
  fi
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  w_cmd "curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/projects/ -k | jq |grep -A4 'DO374 user project' | grep 'status.*successful' "  &>/dev/null;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "创建Ansible automation controller项目DO374 user project"
  else
    print_FAIL ; echo "创建Ansible automation controller项目DO374 user project"
  fi
}
function grade_awx_inventory {
  w_cmd "rm -rf /tmp/repos/*"
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  w_cmd "curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/inventories/ -k | jq |grep 'DO374 static inventory' "  &>/dev/null;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "创建Ansible automation controller静态清单DO374 static inventory"
  else
    print_FAIL ; echo "创建Ansible automation controller静态清单DO374 static inventory"
  fi

  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  w_cmd "curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/inventories/ -k | jq |grep 'DO374 dynamic inventory' "  &>/dev/null;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "创建Ansible automation controller动态清单DO374 dynamic inventory"
  else
    print_FAIL ; echo "创建Ansible automation controller动态清单DO374 dynamic inventory"
  fi
}

function grade_awx_exec_env {
  w_cmd "rm -rf /tmp/repos/*"
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  w_cmd "curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/execution_environments/ -k | jq |grep -A5 'DO374 custom user execution environment' |grep 'image.*hub.lab.example.com/ee-user-supported:2.2' "  &>/dev/null;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "在automation controller中使用hub.lab.example.com/ee-user-supported:2.2执行镜像"
  else
    print_FAIL ; echo "在automation controller中使用hub.lab.example.com/ee-user-supported:2.2执行镜像"
  fi

}

function grade_awx_template {
  w_cmd "rm -rf /tmp/repos/*"
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  w_cmd "curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/job_templates/ -k | jq |grep 'DO374 static copy project template'  "  &>/dev/null;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "创建模板DO374 static copy project template"
  else
    print_FAIL ; echo "创建模板DO374 static copy project template"
  fi

  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  id1=$(curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/job_templates/ -k | jq -r --arg TEMPLATE_NAME "DO374 static copy project template" '.results[] | select(.name == "DO374 static copy project template") | .id')
  curl -X POST --user admin:redhat https://controller.lab.example.com/api/v2/job_templates/${id1}/launch/ -k &>/dev/null
  sleep 70
  if  a_cmd "cat /etc/motd.d/todays_message |grep 'The sun goes down' "  &>/dev/null;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "运行模板DO374 static copy project template检查结果"
  else
    print_FAIL ; echo "运行模板DO374 static copy project template检查结果"
  fi

  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  w_cmd "curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/job_templates/ -k | jq | grep 'DO374 dynamic copy project template'  "  &>/dev/null;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "创建模板DO374 dynamic copy project template"
  else
    print_FAIL ; echo "创建模板DO374 dynamic copy project template"
  fi
 
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  id2=$(curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/job_templates/ -k | jq -r --arg TEMPLATE_NAME "DO374 dynamic copy project template" '.results[] | select(.name == "DO374 dynamic copy project template") | .id')
  curl -X POST --user admin:redhat https://controller.lab.example.com/api/v2/job_templates/${id2}/launch/ -k &>/dev/null
  sleep 120
  if  f_cmd "cat /etc/issue.d/todays_issue |grep 'After the moon goes dow' "  &>/dev/null;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "运行模板DO374 dynamic copy project template检查结果"
  else
    print_FAIL ; echo "运行模板DO374 dynamic copy project template检查结果"
  fi
 
  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  if  w_cmd "curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/job_templates/ -k | jq | grep 'DO374 user project template' "  &>/dev/null;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "创建模板DO374 user project template"
  else
    print_FAIL ; echo "创建模板DO374 user project template"
  fi

  SCORE_COUNT=$(expr $SCORE_COUNT + 1 )
  a_cmd "userdel -r jack" &>/dev/null
  id3=$(curl -s -X GET --user admin:redhat https://controller.lab.example.com/api/v2/job_templates/ -k | jq -r --arg TEMPLATE_NAME "DO374 user project template" '.results[] | select(.name == "DO374 user project template") | .id')
  curl -X POST --user admin:redhat https://controller.lab.example.com/api/v2/job_templates/${id3}/launch/ -k &>/dev/null
  sleep 120
  if  a_cmd "tail /etc/passwd |grep jack | grep 7890 " &>/dev/null ;then
    SCORE=$(expr $SCORE + 1 )
    print_PASS ; echo "运行DO374 user project template模板并检查结果"
  else
    print_FAIL ; echo "运行DO374 user project template模板并检查结果"
  fi
}
## Main area
# /etc/ssh/ssh_config
sed -i '/^Host/a\    LogLevel QUIET' ~/.ssh/config
echo -en " Spend Time: \033[1;32m$(expr \( $(date +%s) - $(date +%s -d "$(stat -c %x /content/slides/index.html | cut -f 1 -d . )") \) / 60)\033[0;39m Minutes, "
echo "$(uptime -p), $(date)"
LINE
if [ ! -d /tmp/repos ];then
  w_cmd "mkdir -p /tmp/repos" &>/dev/null
fi

 if ( [ $# -eq 1 ] 2>/dev/null ) ; then
    case $1 in
      1)
        grade_git
        echo	;;
      2)
        grade_user 
	echo ;;
      3) 
	grade_http
        echo ;;
      4)
        grade_tags
        echo ;;
      5)
        grade_tune
        echo ;;
      6)
        grade_users_complex
        echo ;;
      7)
        grade_collection
        echo ;;
       8)
        grade_custom_collection
        echo ;;
       9)
        grade_build_1
        echo ;;
       10)
        grade_build_2
        echo ;;
      11)
        grade_dynamic_inventory
        echo ;;
       12)
        grade_master_playbook
        echo ;;
      13)
        grade_master_user
        echo ;;
      14)
        grade_awx_project
        echo ;;
      15)
        grade_awx_inventory
        echo ;;
      16)
        grade_awx_exec_env
        echo ;;
     17)
        grade_awx_template
        echo ;;
      *)
        echo -ne "   Example 1：\033[1;32m[kiosk@foundation0 ~]$ exam-grade 5\033[0;39m\n"
        echo -ne "   Example 2：\033[1;32m[kiosk@foundation0 ~]$ exam-grade \033[0;39m\n"
        echo
         exit 3
    esac
  elif [ $# -eq 0 ] 2>/dev/null ; then
     read -p "请确认是否重置servera-sererf后评分,确认请输入[y],按其他任意键直接评分.  " Input
    if [ $Input = y ] 2>/dev/null;then 
     echo "重置被管机需要几分钟时间，请稍候.........."
      for i in servera serverb serverc serverd servere serverf; do
        rht-vmctl -y reset $i &>/dev/null
         wait_online $i
       done
    fi
    LINE
     grade_git
     grade_user
     grade_http
     grade_tags
     grade_tune
     grade_users_complex
     grade_collection
     grade_custom_collection
     grade_build_1
     grade_build_2
     grade_dynamic_inventory
     grade_master_playbook
     grade_master_user
     grade_awx_project
     grade_awx_inventory
     grade_awx_exec_env
     grade_awx_template
     LINE
     LCOURSE
  else
        echo -ne "   Example 1：\033[1;32m[kiosk@foundation0 ~]$ exam-grade 5\033[0;39m\n"
        echo -ne "   Example 2：\033[1;32m[kiosk@foundation0 ~]$ exam-grade \033[0;39m\n"
        echo
         exit 3
  fi


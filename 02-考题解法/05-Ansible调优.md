---
title: 5. Ansible调优
tags:
  - DO374/考题
  - 实操/Ansible调优
---

# 5. Ansible调优

> [!info] 返回：[[DO374-考试总索引]] · 题库：[[01-阶段题库/题库总览]]

## 内容

按照以下要求更新Git仓库（ https://git.lab.example.com/student/tune_ansible.git ）中的Ansible配置文件:
默认情况下，禁用事实收集
最大并发主机连接数为 45
commit 并 push 变更到 git 仓库
除上面列出的以外，请勿进行任何其他更改
[student@workstation]

```bash
$ rpm -qa | grep ansible
$ rpm -qc ansible-core
$ head /etc/ansible/ansible.cfg
$ ansible-config init --disabled | less
/forks
/gather
<q>
*$ git clone https://git.lab.example.com/student/tune_ansible.git
*$ cd tune_ansible
$ ls
ansible.cfg  inventory
*$ vim ansible.cfg
```

```ini
[defaults]
# 增加 2 行
gathering = explicit
forks = 45
collections_paths = /home/student/mycollections
inventory = ./inventory
remote_user = devops
ask_pass = false
[privilege_escalation]
become = false
become_method = sudo
become_user = root
become_ask_pass = false
```

```bash
*$ git add .
*$ git commit -m 5
*$ git push
*$ cd
```

## 关联

- [[DO374-考试总索引]]

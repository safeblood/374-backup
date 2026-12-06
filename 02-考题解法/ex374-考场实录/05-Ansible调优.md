---
title: 5. Ansible调优（ex374 实录）
tags:
  - DO374/考题
  - 实录/Ansible调优
---

# 5. Ansible调优（ex374 实录）

> [!tip] 来源：[[02-考题解法/00-考试环境与评测说明]] 同目录 ex374 考场实录解法 · 返回：[[DO374-考试总索引]]

## 内容

按照以下要求更新Git仓库（ https://git.lab.example.com/student/tune_ansible.git ）中的Ansible配置文件: 默认情况下，禁用事实收集 最大并发主机连接数为 45 commit 并 push 变更到 git 仓库 除上面列出的以外，请勿进行任何其他更改 [student@]

```bash
[student@workstation ~]$ cd
$ cat /etc/ansible/ansible.cfg
$ ansible-config init --disabled > /tmp/ansible.cfg
/forks
/gather
$ git clone https://git.lab.example.com/student/tune_ansible.git
$ cd tune_ansible
$ vim ansible.cfg
```

```ini
[defaults]
inventory = ./inventory
# 增加 2 行
forks = 45
gathering = explicit
```

```bash
$ git add .
$ git commit -m 5
$ git push
$ cd
```

## 关联

- [[DO374-考试总索引]]
- [[02-考题解法/考题总览]]

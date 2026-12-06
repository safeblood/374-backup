---
title: 1. 为用户配置Git（ex374 实录）
tags:
  - DO374/考题
  - 实录/为用户配置Git
---

# 1. 为用户配置Git（ex374 实录）

> [!tip] 来源：[[02-考题解法/00-考试环境与评测说明]] 同目录 ex374 考场实录解法 · 返回：[[DO374-考试总索引]]

## 内容

在 workstation.lab.example.com 节点上为用户管理员配置Git: Git user name: student Git 用户电子邮箱: student@lab.example.com Default push method: simple [student@workstation]

```bash
[kiosk@foundation0 ~]$ ssh student@workstation
[student@workstation ~]$
$ dnf -y install git
[sudo] password for student: `student`
$ git help config | grep name
$ git help config | grep email
$ git help config | grep push
*$ git config --global user.name student
*$ git config --global user.email student@lab.example.com
*$ git config --global push.default simple
$ git config --global -l
user.name=student
user.email=student@lab.example.com
push.default=simple
```

## 关联

- [[DO374-考试总索引]]
- [[02-考题解法/考题总览]]

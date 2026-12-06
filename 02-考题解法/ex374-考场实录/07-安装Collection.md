---
title: 7. 安装Collection（ex374 实录）
tags:
  - DO374/考题
  - 实录/安装Collection
---

# 7. 安装Collection（ex374 实录）

> [!tip] 来源：[[02-考题解法/00-考试环境与评测说明]] 同目录 ex374 考场实录解法 · 返回：[[DO374-考试总索引]]

## 内容

安装 hub.lab.example.com 上的 redhat-rhel_system_roles Collection， 使用 admin 用户， Collection 安装在 /home/student/mycollections 目录中 [foundation] / 🦊firefox 🌐 http://hub.lab.example.com ​ Username admin ​ Password redhat Collections / Collections / ​ Red Hat Certified / ​ rhel_system_roles / Download tarball

```bash
[kiosk@foundation0 ~]$
$ scp Downloads/redhat-rhel_system_roles-1.20.0.tar.gz student@workstation:
```

[student@workstation]

```bash
[student@workstation ~]$ cd
$ mkdir -p /home/student/mycollections
$ ansible-galaxy collection install -p /home/student/mycollections redhat-rhel_system_roles-1.20.0.tar.gz
$ ansible-galaxy collection list -p /home/student/mycollections
```

## 关联

- [[DO374-考试总索引]]
- [[02-考题解法/考题总览]]

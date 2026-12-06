---
title: 7. 安装Collection
tags:
  - DO374/考题
  - 实操/安装Collection
---

# 7. 安装Collection

> [!info] 返回：[[DO374-考试总索引]] · 题库：[[01-阶段题库/题库总览]]

## 内容

安装 hub.lab.example.com 上的 redhat-rhel_system_roles Collection，
使用 admin 用户，
Collection 安装在 /home/student/mycollections 目录中
[foundation] / 🦊firefox
​ 🌐 http://hub.lab.example.com
​ Username admin
​ Password redhat
​ Collections / Collections /
​ Red Hat Certified /
​ rhel_system_roles / Download tarball

```bash
*$ scp Downloads/redhat-rhel_system_roles-1.20.0.tar.gz workstation:
```

[student@workstation]

```bash
*$ mkdir -p /home/student/mycollections
*$ ansible-galaxy collection install \
     -p /home/student/mycollections \
     redhat-rhel_system_roles-1.20.0.tar.gz
$ ansible-galaxy collection list -p /home/student/mycollections
# /home/student/mycollections/ansible_collections
Collection               Version
------------------------ -------
`redhat.rhel_system_roles 1.20.0`
# /usr/share/ansible/collections/ansible_collections
Collection               Version
------------------------ -------
redhat.rhel_system_roles 1.16.2
```

## 关联

- [[DO374-考试总索引]]

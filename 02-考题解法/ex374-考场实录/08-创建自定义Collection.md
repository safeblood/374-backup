---
title: 8. 创建自定义Collection（ex374 实录）
tags:
  - DO374/考题
  - 实录/创建自定义Collection
---

# 8. 创建自定义Collection（ex374 实录）

> [!tip] 来源：[[02-考题解法/00-考试环境与评测说明]] 同目录 ex374 考场实录解法 · 返回：[[DO374-考试总索引]]

## 内容

使用 https://git.lab.example.com/student/custom_collection.git 完成以下要求： 在项目中包含以下资源 tasks_main.yml users.conf 不要对以上文件做任何修改 在控制节点创建自定义 Collection 并满足以下要求： Collection 名称叫做 rhel.user Collection 包含一个角色叫做 newuser 文件 tasks_main.yml 存放在 roles/newuser/tasks/main.yml 文件 users.conf 存放在 roles/newusers/files/users.conf 上传 Collection rhel.user 到 hub.lab.example.com 的 rhel 命名空间下 （如果 Collection 未显示在 Content Hub，且已按照正确流程上传，递增 Collection 的版本并再次上传） [student@workstation]

```bash
[student@workstation ~]$ cd
$ git clone https://git.lab.example.com/student/custom_collection.git
$ cd custom_collection
$ ansible-galaxy collection init rhel.user
$ tree
├── rhel
│   └── user
│       ├── galaxy.yml
│       ├── plugins
│       │   └── README.md
│       └── README.md
├── tasks_main.yml
└── users.conf
$ cd rhel/user/
$ ansible-galaxy role init newuser --init-path roles
$ cp /home/student/custom_collection/tasks_main.yml roles/newuser/tasks/main.yml
$ cp cp /home/student/custom_collection/users.conf roles/newuser/files/
$ mkdir meta
$ vim meta/runtime.yml
```

```ini
requires_ansible: ">=2.9.0"
```

```bash
$ ansible-galaxy collection build
Created collection for rhel.user at /home/student/custom_collection/rhel/user/rhel-user-1.0.0.tar.gz
```

[kiosk@foundation]

```bash
[kiosk@foundation0 ~]$
$ scp student@workstation:custom_collection/rhel/user/rhel-user-1.0.0.tar.gz .
```

🦊firefox 🌐 http://hub.lab.example.com Username admin Password redhat Collections / Namespaces / Create / Name：rhel ​ Namespace owners：Content Developers / Create Collections / Namespaces / rhel / Upload collection / Select file / 📂 rhel-user-1.0.0.tar.gz / Upload Collections / Approval /rhel user 1.0.0 a few seconds ago Needs review Approve

## 关联

- [[DO374-考试总索引]]
- [[02-考题解法/考题总览]]

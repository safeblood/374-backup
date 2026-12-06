# 8. 创建自定义Collection

> 使用 [https://git.lab.example.com/student/custom_collection.git](https://git.lab.example.com/student/custom_collection.git) 完成以下要求：
>
> 在项目中包含以下资源
>
> - [ ] `tasks_main.yml`
> - [ ] `users.conf`
>
> 不要对以上文件做任何修改
>
> 在控制节点创建自定义 Collection 并满足以下要求：
>
> - [ ] Collection 名称叫做 `rhel.user`
> - [ ] Collection 包含一个角色叫做 `newuser`
> - [ ] 文件 `tasks_main.yml` 存放在 roles/newuser/tasks/main.yml
> - [ ] 文件 `users.conf` 存放在 roles/newuser/files/users.conf
> - [ ] 上传 Collection `rhel.user` 到 [hub.lab.example.com](http://hub.lab.example.com) 的 rhel 命名空间下
>
> （如果 Collection 未显示在 Content Hub，且已按照正确流程上传，递增 Collection 的版本并再次上传）

**💻 [student@workstation]**

```bash
*$ git clone https://git.lab.example.com/student/custom_collection.git

*$ cd custom_collection
$ tree
.
├── tasks_main.yml
└── users.conf

*$ ansible-galaxy collection init rhel.user
*$ cd rhel/user/
$ tree
.
├── docs
├── galaxy.yml
├── plugins
│   └── README.md
├── README.md
└── roles

*$ ansible-galaxy role init newuser --init-path roles
.
├── docs
├── galaxy.yml
├── plugins
│   └── README.md
├── README.md
└── roles
    └── newuser
        ├── defaults
        │   └── main.yml
        ├── files
        ├── handlers
        │   └── main.yml
        ├── meta
        │   └── main.yml
        ├── README.md
        ├── tasks
        │   └── main.yml
        ├── templates
        ├── tests
        │   ├── inventory
        │   └── test.yml
        └── vars
            └── main.yml

*$ cp ../../tasks_main.yml roles/newuser/tasks/main.yml
*$ cp ../../users.conf roles/newuser/files/

*$ mkdir meta
*$ vim meta/runtime.yml
```

```yaml
requires_ansible: ">=2.90"
```

```bash
$ tree
.
├── docs
├── galaxy.yml
├── meta
│   └── runtime.yml
├── plugins
│   └── README.md
├── README.md
└── roles
    └── newuser
        ├── defaults
        │   └── main.yml
        ├── files
        │   └── users.conf
        ├── handlers
        │   └── main.yml
        ├── meta
        │   └── main.yml
        ├── README.md
        ├── tasks
        │   └── main.yml
        ├── templates
        ├── tests
        │   ├── inventory
        │   └── test.yml
        └── vars
            └── main.yml

*$ ansible-galaxy collection build
```

🖥️ **[kiosk@foundation]**

```bash
*$ scp student@workstation:custom_collection/rhel/user/rhel-user-1.0.0.tar.gz .
```

`🦊firefox` 🌐 [http://hub.lab.example.com](http://hub.lab.example.com)
Username `admin`
Password `redhat`

0. `Collections` / `Namespaces` / `Create` /

    Name：`rhel`
    Namespace owners：`Content Developers` / `Create`
    PS: 考试时，名字空间已存在
1. `Collections` / `Namespaces` / rhel / `Upload collection` /

    `Select file` / 📂 rhel-user-1.0.0.tar.gz / `Upload`
2. `Collections` / `Approval` /

    rhel user 1.0.0 a few seconds ago Needs review `Approve`

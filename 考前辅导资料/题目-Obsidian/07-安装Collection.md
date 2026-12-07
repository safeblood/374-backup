# 7. 安装Collection

> 安装 [hub.lab.example.com](http://hub.lab.example.com) 上的 `redhat-rhel_system_roles` Collection，
>
> 使用 admin 用户，
>
> Collection 安装在 `/home/student/mycollections` 目录中

🖥️ **[foundation]** / `🦊firefox`

🌐 [http://hub.lab.example.com](http://hub.lab.example.com)
Username `admin`
Password `redhat`

![登录页](attachments/07-hub-download/01-hub-login.png)
![登录信息已填写](attachments/07-hub-download/02-login-filled.png)

---

`Collections` / `Collections` /
`Red Hat Certified` /
rhel_system_roles / `Download tarball`

![Hub 首页](attachments/07-hub-download/03-hub-home.png)
![Red Hat Certified 仓库](attachments/07-hub-download/04-red-hat-certified.png)
![rhel_system_roles 下载页](attachments/07-hub-download/05-rhel-system-roles-download.png)
![点击 Download tarball](attachments/07-hub-download/06-download-clicked.png)

```bash
scp Downloads/redhat-rhel_system_roles-1.20.0.tar.gz workstation:
```

**💻 [student@workstation]**

```bash
mkdir -p /home/student/mycollections

ansible-galaxy collection install \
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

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

![登录信息已填写](attachments/07-hub-download/02-login-filled.png)

---

`Collections` / `Collections` /
`Red Hat Certified` /
rhel_system_roles / `Download tarball`

> [!tip] 中文界面 + 仓库过滤器
> 中文界面路径：左侧「集合」→ 顶部「按仓库过滤」下拉选 **「红帽认证」** → 点 `rhel_system_roles` 卡片 → `Download tarball`。
> 过滤器停在「已发布」(Published) 时只能看到 rhel.user，**看不到** rhel_system_roles。

![Hub 首页](attachments/07-hub-download/03-hub-home.png)
![Red Hat Certified 仓库](attachments/07-hub-download/04-red-hat-certified.png)
![rhel_system_roles 下载页](attachments/07-hub-download/05-rhel-system-roles-download.png)
![点击 Download tarball](attachments/07-hub-download/06-download-clicked.png)

```bash
# Windows 浏览器下载后文件名会丢 .gz 后缀（变成 .tar），先改回 .tar.gz 再传：
# scp "C:\Users\83773\Downloads\redhat-rhel_system_roles-1.20.0.tar.gz" kiosk@172.25.254.250:/home/kiosk/Downloads/redhat-rhel_system_roles-1.20.0.tar.gz
scp Downloads/redhat-rhel_system_roles-1.20.0.tar.gz workstation:
```

**💻 [student@workstation]**

```bash
mkdir -p /home/student/mycollections

ansible-galaxy collection install \
     -p /home/student/mycollections \
     redhat-rhel_system_roles-1.20.0.tar.gz

ansible-galaxy collection list -p /home/student/mycollections
# /home/student/mycollections/ansible_collections
Collection               Version
------------------------ -------
`redhat.rhel_system_roles 1.20.0`
# /usr/share/ansible/collections/ansible_collections
Collection               Version
------------------------ -------
redhat.rhel_system_roles 1.16.2
```

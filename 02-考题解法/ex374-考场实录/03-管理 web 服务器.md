---
title: 3. 管理 web 服务器（ex374 实录）
tags:
  - DO374/考题
  - 实录/管理web服务器
---

# 3. 管理 web 服务器（ex374 实录）

> [!tip] 来源：[[02-考题解法/00-考试环境与评测说明]] 同目录 ex374 考场实录解法 · 返回：[[DO374-考试总索引]]

## 内容

在 Git 仓库 httpd_alias 中管理的 Web 服务器，添加别名： Git 项目在 https://git.lab.example.com/student/httpd_alias.git 部署新别名的剧本文件是 install_httpd_alias.yml 只有在安装别名时，才会重启 httpd 服务器。也就是说，如果已经安装了别名，再运行剧本，则不会重新启动 httpd 服务 commit 并 push 变更到 git 仓库 除上面列出的以外，请勿进行任何其他更改 [student@workstation ~]

```bash
[student@workstation ~]$ cd
$ git clone http://git.lab.example.com/student/httpd_alias.git
$ cd httpd_alias
$ vim install_httpd_alias.yml
```

```yaml
---
- name: Add Apache alias
  hosts: dev
  become: yes
  tasks:
  - name: Install the latest version of Apache
    ansible.builtin.dnf:
      name: httpd
      state: latest
  - name: permit traffic
    ansible.posix.firewalld:
      service: http
      permanent: yes
      state: enabled
      immediate: yes
  - name: Copy file
    ansible.builtin.copy:
      src: alias.conf
      dest: /etc/httpd/conf.d
    # 增加 7 行
    notify: Restart apache
  handlers:
    - name: Restart apache
      ansible.builtin.service:
        name: httpd
        state: restarted
```

```bash
$ ansible-navigator run install_httpd_alias.yml
```

```bash
$ git add .
$ git commit -m 3
$ git push
$ cd
```

## 关联

- [[DO374-考试总索引]]
- [[02-考题解法/考题总览]]

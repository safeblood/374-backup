---
title: 3. 管理 web 服务器
tags:
  - DO374/考题
  - 实操/管理web服务器
---

# 3. 管理 web 服务器

> [!info] 返回：[[DO374-考试总索引]] · 题库：[[01-阶段题库/题库总览]]

## 内容

在 Git 仓库 httpd_alias 中管理的 Web 服务器，添加别名：
Git 项目在 https://git.lab.example.com/student/httpd_alias.git
部署新别名的剧本文件是 install_httpd_alias.yml
只有在安装别名时，才会重启 httpd 服务器。也就是说，如果已经安装了别名，再运行剧本，则不会重新启动 httpd 服务
commit 并 push 变更到 git 仓库
除上面列出的以外，请勿进行任何其他更改
[student@workstation ~]

```bash
*$ git clone http://git.lab.example.com/student/httpd_alias.git
*$ cd httpd_alias
$ ls
alias.conf  ansible.cfg  install_httpd_alias.yml  inventory
*$ vim install_httpd_alias.yml
```

```yaml
---
- name: Add Apache alias
  hosts: prod
  become: yes
  tasks:
    - name: copy alias file
      copy:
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
*$ ansible-navigator run install_httpd_alias.yml -m stdout
...
serverb : ok=3 changed=`2`    ...
*$ ansible-navigator run install_httpd_alias.yml -m stdout
...
serverb : ok=2 changed=`0`    ...
```

```bash
*$ git add .
*$ git commit -m 3
*$ git push
*$ cd
```

## 关联

- [[DO374-考试总索引]]

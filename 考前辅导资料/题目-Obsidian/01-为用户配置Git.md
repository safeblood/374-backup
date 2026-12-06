# 1. 为用户配置Git

> 在 [workstation.lab.example.com](http://workstation.lab.example.com) 节点上为用户管理员配置Git:
>
> - [ ] Git user name: `student`
> - [ ] Git 用户电子邮箱: `student@lab.example.com`
> - [ ] Default push method: `simple`
>
> 除上述要求外，请勿做任何更改

![](http://k8s.ruitong.cn:8080/Redhat/apps/virt-viewer.png)**[student@workstation]**

```bash
*$ git config --global user.name student
*$ git config --global user.email student@lab.example.com
*$ git config --global push.default simple

$ git config --global -l
user.name=student
user.email=student@lab.example.com
push.default=simple

建议操作
$ man -k git | grep cache
$ man git-credential-cache | grep cache
$ git config \
  --global \
  credential.helper cache --timeout=7200
```

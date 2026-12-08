# 1. 为用户配置Git

> 🛠 **切换到本题组环境**（foundation 上执行：`ssh kiosk@172.25.254.250`，密码 redhat；细节见 [[98-做题与还原手册]]）
>
> ```bash
> rht-vmctl start bastion         # reset 前必须先开 bastion，否则 getkeys 卡 ~40 分钟
> rht-vmctl reset exam1_6         # 01-06 组：bastion git workstation hub servera/b/c
> rht-vmctl stop bastion          # 全部启动后停掉省 1G
> ```
>
> 本组用不到、可顺手停的：controller、serverf。

> 在 [workstation.lab.example.com](http://workstation.lab.example.com) 节点上为用户管理员配置Git:
>
> - [ ] Git user name: `student`
> - [ ] Git 用户电子邮箱: `student@lab.example.com`
> - [ ] Default push method: `simple`
>
> 除上述要求外，请勿做任何更改

<details>
<summary>标准答案</summary>

💻 **[student@workstation]**

```bash
git config --global user.name student
git config --global user.email student@lab.example.com
git config --global push.default simple

git config --global -l
user.name=student
user.email=student@lab.example.com
push.default=simple

# 建议操作
man git
man git-credential-cache | grep cache
git config --global credential.helper 'cache --timeout=7200'

```


</details>

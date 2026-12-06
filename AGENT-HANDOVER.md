# 环境与工具交接文档(给后续 Agent)

> 最后更新:2026-12-06 · 由 Claude Code 会话整理
> 读者:任何接手这台机器上 EX374 练习环境 / 本机 AI 工具的 agent
> 另见:kimi-memory 工作区记忆 `memory/knowledge/ex374-lab-environment`、`memory/knowledge/synapsevault-vibe-learning-install`

---

## 0. 宿主机硬约束(一切决策的前提)

- Windows 11,**8 逻辑核 / 32GB 内存**,单块 2TB SSD(C/D 同盘)
- 装有火绒,会拦:PowerShell 创建快捷方式、`-ExecutionPolicy Bypass`、计划任务注册——遇到拦截让用户加信任区,不要反复重试
- Claude Code 有内存保护:宿主内存临界时会自动杀后台任务(见 §3 的恢复方法)
- **任何虚拟机 CPU 不要超过 8 核**,这是踩过的坑(foundation 原配 16C 直接开不了机)

---

## 1. EX374 练习环境(VMware)

### 1.1 基本信息

| 项 | 值 |
|---|---|
| VMX | `D:\虚拟机\do374\foundation.vmx` |
| 配置 | 8 vCPU / **18GB** / NVMe 控制器 |
| 备份 | `foundation.vmx.bak`(16C/32G 原始配置,仅存档,勿恢复) |
| 快照 | 「foundation only」「DO374」= 还原点,**勿删**(删除可提速但失去回滚,用户已选择保留) |
| vmrun | `C:\Program Files\VMware\VMware Workstation\vmrun.exe` |
| 课程 | 已 `rht-setcourse do374`,机群 12 台全部部署完毕 |

### 1.2 机群与当前做题状态(2026-12-06，第二轮为准)

常规自启 8 台:`bastion git workstation hub controller servera serverb serverc`。
第 11、12、17 题另需 `serverf`,已启动并修复;`serverd/servere/utility` 平时保持关闭。

- **第二轮第 1–17 题已全部实跑并验证，网页要求环节均通过网页完成并保存截图。**
- 第二轮总报告：`EX374-第二轮重做-20261206/第二轮完成报告.md`。
- 第二轮截图索引：`EX374-第二轮重做-20261206/截图索引.md`。
- 第 1–6 题命令行回显：`EX374-第二轮重做-20261206/第二轮-题01-06.log`，标记 `RERUN_TASKS_1_6_VERIFIED`。
- 第 7–16 题逐题日志均保存在 `EX374-第二轮重做-20261206/`；第 7、8、13 题 Hub 网页操作和第 14–16 题 Controller 网页操作均有截图。
- 第 17 题三个模板均实际 Launch，Job `3/4/7` 均 Successful；远端内容和 UID 精确断言见 `第二轮-题17-远端结果验证.log`。
- 真正未作答的新保存点为 **`20261206-clean-base`**，记录见 `EX374-第二轮重做-20261206/干净基线快照-20261206-clean-base.log`。不要再次重建或覆盖它。
- 当前运行状态包含第二轮全部 17 题答案和 Controller 配置，不能当作未作答基线。
- 首轮历史回显为 `EX374-第1-6题-实跑回显-20261205.log`、`EX374-第7-11题-实跑回显-20261205.log`、`EX374-第12-17题-实跑回显-20261206.log`；其中的 API 操作和旧 Job 编号仅作历史参考。
- 环境问题和干净基线流程：`EX374-干净基线快照-环境修复清单.md`。

每台用途对照考题见 `02-考题解法/ex374-考场实录/00-考场环境与配置.md` 与本目录各题解法。

### 1.3 凭据(全部来自用户自己的笔记,课程默认值)

| 系统 | 用户/密码 |
|---|---|
| foundation SSH | root @ 172.25.254.250,密码见本目录 `reset-vm.sh` 里 `sshpass -p` 后的字符串 |
| workstation | student / student |
| GitLab (git.lab.example.com) | student / Student@123 |
| Controller | admin / redhat |
| Hub | student / redhat123 |

foundation 的 sshd 已开 `PermitRootLogin yes`。git bash 免交互 SSH 方式:

```bash
# 密码只进入当前 shell 的环境变量，不写入 askpass 文件或日志
EX374_FOUNDATION_PASS=$(grep -oE "sshpass -p [^ ]+" reset-vm.sh | head -1 | awk '{print $3}')
export EX374_FOUNDATION_PASS
# askpass.cmd 内容仅为：@echo off 与 echo %EX374_FOUNDATION_PASS%
SSH_ASKPASS='C:/Users/83773/AppData/Local/Temp/ex374-foundation-askpass.cmd' \
SSH_ASKPASS_REQUIRE=force DISPLAY=localhost:0 \
ssh -o StrictHostKeyChecking=no -o LogLevel=ERROR root@172.25.254.250 '<命令>'
```

实验 foundation 的 OpenSSH 后量子提示通过 `LogLevel ERROR` 隐藏；没有更改 KEX 或加密算法。

vmrun guest 操作:`-gu root -gp <同密码>`,**必须用 `runScriptInGuest "<vmx>" "" "<脚本>"`**;`runProgramInGuest` 会报 "file not found"(原因未查明,绕过即可)。

### 1.4 考场网络补丁(冷启动正常的关键,全部已持久化)

foundation 身兼考场服务器角色(httpd DocumentRoot=/content):

1. **br0 别名 IP ×2**(nmcli 持久化):
   - `172.25.254.254` = content/materials/classroom 别名(嵌套机的软件源)
   - `172.25.252.254` = bastion 的默认网关
2. **privbr0 必须有 `172.25.250.250/24`**。原 NM 配置是 `ipv4.method=disabled`,冷启动会丢地址 → 静态路由 `172.25.0.0/16 via 172.25.254.254` 会把实验网流量错误引出 br0 → 全部 "No route to host"。已改为 manual + 持久地址。
3. zswap 已启用(grubby 内核参数);KSM 由 `ksm-enable.service` 开机拉起(pages_to_scan=1000,实测去重省 5G+)
4. `rht-lab-autostart.service`:开机自动 `rht-vmctl start` 精简 8 台
5. workstation 内存已 `virsh setmem workstation 4G --config`(原 6G;`fullreset` 会还原)

### 1.5 故障手册(按症状查)

| 症状 | 原因 | 修法 |
|---|---|---|
| 嵌套机互访 "No route to host",但 virsh 显示 RUNNING | vnet 端口掉了,或 privbr0 丢 IP | ① `ip -4 addr show privbr0` 应有 250.250;② `ip link show master privbr0 \| grep -c vnet` 应为 8;③ 掉端口就:`for vm in $(virsh list --name); do for v in $(virsh domiflist $vm \| awk '$3=="privbr0"{print $1}'); do ip link set dev $v master privbr0 up; done; done`(br0 同理) |
| **对任何网桥 `nmcli con up` 之后网络全断** | NM 会踢掉运行中 VM 的 vnet 端口(踩过两次) | 用上面的循环挂回;冷启动无此问题 |
| 某台 server 起不来,报缺 `.ovl` | 部署被打断(suspend/关机) | `rm -f /tmp/.lock-rht-vmctl-<名字>` 再 `rht-vmctl start <名字>`,会自愈 |
| serverf RUNNING 但持续 No route to host | 2026-12-05 发现 master 被截断为 59MB(正常 837MB),qcow2 大量越界错误 | 已将旧 master/ovl 移到 `/var/lib/libvirt/images/corrupt-backup-20261205-serverf/`,重新 `rht-vmctl get serverf`;新镜像 877264896 字节且检查通过。其他 16 个 master 也全部通过完整性检查 |
| GitLab 502 | 预热中,15 个服务全 run 就等等 | `gitlab-ctl status`,等 5~10 分钟 |
| 软件源 content.example.com 不通 | 见 1.4 第 1、2 条 | 先查 br0 别名 IP,再查 bastion vnet |
| foundation 开不了机报 CPU 不足 | vmx 被改回 >8 核 | numvcpus 改回 8 |

### 1.6 日常操作(用户桌面有两个一键脚本)

- `恢复EX374实验环境.cmd` = `vmrun start ... nogui`(冷启动约 10 分钟机群就绪;挂起恢复几十秒)
- `挂起EX374实验环境.cmd` = `vmrun suspend`(练完必挂起,否则宿主机被吃满)
- VMware 界面若弹「升级虚拟机硬件」→ **点稍后,永不升级**(单向操作,会破坏快照兼容性)
- 优雅关机用 `vmrun stop ... soft`(libvirt 会带嵌套机一起优雅关)

### 1.6.1 响应优化入口(2026-12-06)

- 新增桌面 `EX374按题组启动.cmd` 和 `EX374网页预热.cmd`；原恢复/挂起脚本不变。说明与验证见 `EX374-响应优化-20261206/README.md`。
- 题组菜单使用 `rht-vmctl -y stop` 正常停止无关嵌套 VM，再启动所需 VM；不执行 reset/restore/fullreset。原 8 台冷启动自启仍保留，所以该菜单主要优化进入题组后的持续资源占用。
- 预热使用 Windows 端口 18443/18444/18445 检查 GitLab/Hub/Controller，就绪后交给系统默认浏览器，复用其正常缓存和登录会话。
- 已验证 PowerShell 语法和第 7–10 题 `-WhatIf` 预演；当前环境网页预热约 5 秒(302/302/200)。未实际改变嵌套 VM 状态，未修改 `20261206-clean-base`。
- 只读采样发现宿主可用内存一度仅约 0.35–0.50 GB 且有分页；不要盲加 vCPU/内存或代关用户程序。foundation 当前 17 GiB 中约 2.8 GiB available，swap 用约 713 MiB。

### 1.7 快照与第二轮答案产物

- `git/20261205`、`workstation/20261205`:首轮做题前初始快照;`workstation/20261205-ready` 含首轮第 1–6 题结果，均不是当前干净基线。
- **`20261206-clean-base` 是第二轮验收通过的未作答保存点**，包含环境修复、初始 Git 资源和基础 EE，不含第 1–17 题答案。首轮答案已归档到 `EX374-首轮作答归档-20261206`。
- 第二轮第 8 题 `rhel.user 1.0.0` 已通过 Hub 网页发布；第 9/10 题自定义 EE 已推送。
- 第二轮提交：题 1–6 为 `090f4b5`、`60cd3f5`、`02b0f5c`、`fe211ba`、`7634d81`；题 11 为 `98ac837`，题 12 为 `3510f26`，题 13 为 `b1c0457`。
- Controller 第二轮网页资源：Git Credential、两个项目、两个清单、自定义 EE、host credential 和三个模板；Job `3/4/7` 全部 Successful。网页截图见第二轮截图索引。
- 题 12 实际 `inventory.py` 的 testing 是 serverf。题 17 静态文案使用 `The sun goes down, and then the moon comes  up`（`comes` 后两个空格），动态文案使用 `After the moon goes down, the sun comes up`；两者均已远端精确断言。
- workstation registry 使用 `REGISTRY_AUTH_FILE=$HOME/.config/containers/auth.json`;第二轮完成后该 auth 和 Git 凭据缓存已清理，后续 push 前需重新 `podman login`。含敏感信息不进 Git/公开快照。
- 权威初始化脚本为 `考前辅导资料/extracted/ex374/ex374-setup.sh`,会 reset 全部课程 VM;**不得再次整跑来替代恢复 `20261206-clean-base`**。
- 旧 VMware 快照和旧 libvirt 保存点均保留;不得删除或覆盖。

---

## 2. SynapseVault(跨 Agent 记忆库)

- pip 全局安装(mise Python 3.14.0):`synapsevault` / `synapsevault-mcp` 在 PATH
- 守护进程:`http://127.0.0.1:8775`,健康检查 `curl --noproxy '*' http://127.0.0.1:8775/v1/health`
- **开机自启**:计划任务 `SynapseVaultDaemon`(onlogon)→ `C:\Users\83773\AppData\Local\llm-memory\start-daemon.cmd`
  - 坑:pythonw 直接跑起不来(无 stdout),必须经该 cmd 重定向到 `daemon.log`
  - 被内存保护杀掉后:手动执行一次该 cmd 即可
- Claude Code 已注册用户级 MCP `synapsevault`,令牌为 DPAPI 加密文件 `C:\Users\83773\.llm-memory\claude-code.token.dpapi`(contributor 角色);**令牌明文不进任何配置文件/对话**,新客户端接入用 `synapsevault token issue ... | python 管道直存`,参考已有做法
- WebUI 管理员令牌:`synapsevault token bootstrap`(用户自己跑,别代跑打印)

## 3. Vibe Learning(画图学习工具)

- 装在 `~/.claude/skills/vibe-learning/`(全局 skill,`/vibe-learning` 可用),服务 `http://127.0.0.1:4178`
- 数据目录 = 仓库下 `data/`(启动器里 `VIBE_LEARNING_HOME` 指定,不是默认的 `~/.vibe-learning`)
- 已开 `readAnywhere: true`(data/settings.json)——页面 AI 可读全盘文件,用户已知情同意
- 桌面快捷方式指向 `Start Vibe Learning.ps1`;火绒拦 PowerShell 时让用户加信任

---

## 4. 未尽事项

- [x] 第二轮第 1–17 题已全部完成并保留回显和网页截图
- [x] 干净基线已重建并保存为 `20261206-clean-base`；后续重新练习直接恢复该保存点，不要重复重建
- [ ] foundation 有闲时可考虑快照合并提速(会失去还原点,需用户拍板)
- [ ] 综合实验(课程 lab start review-cr1 等)未跑过,`lab` 命令在 workstation 上
- [ ] `materials/classroom/` 路径 404(/content 下无 classroom 目录),如遇考题要材料再查 virthosts.conf

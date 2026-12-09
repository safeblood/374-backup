# 新题 · 封装自定义执行环境（证书 + 配置文件 + collection 依赖）

> 🔁 **2026-12-09 考场回忆重建**（EX374K / AAP 2.6 新版题型，对应老题 08-13 中变化的一题）。
> 题面要素：基于 **ee-minimal 镜像**（registry 里叫 minimal 的那个）构建自定义 EE；
> 镜像里要封装一个 **`.crt` 证书文件** 和一个 **`.conf` 配置文件**；EE **依赖一个 collection**。
> 与旧笔记 [[08-创建自定义Collection]] 的流程不同——builder v3 封装文件用 `additional_build_files`，
> 不是老 builder 1.1 的裸 `COPY _build/...` 自动拷贝。

## 核心知识：builder v3 怎么把文件塞进镜像

官方定义文件（docs.ansible.com/projects/builder/en/latest/definition/）：

- **`additional_build_files`**：把定义文件同目录的文件**显式登记**进构建上下文，
  每条 `{src: 源文件相对路径, dest: 上下文里的子目录名}`，构建时出现在 `_build/<dest>/` 下
- **`additional_build_steps`**：各阶段插入 Containerfile 指令，用
  `COPY _build/<dest>/<文件名> <镜像内目标路径>` 把文件拷进镜像
  （可用阶段：prepend/append × base/galaxy/builder/final）

> ⚠️ 老笔记 builder 1.1 是"项目目录所有文件自动进 `_build/`"；
> **v3 不自动拷，必须在 `additional_build_files` 里登记，否则 COPY 找不到文件报错**。

## 参考答案（v3 流程）

💻 **[student@workstation ~]**

```bash
mkdir ee-custom && cd ee-custom
# 题面给的 crt/conf 放 files/ 子目录（没有就自己按题面造）
mkdir files
cp /path/from/question/ca.crt files/        # 文件名按题面
cp /path/from/question/app.conf files/      # 文件名按题面
```

`requirements.yml` —— 依赖的那个 collection：

```yaml
---
collections:
  - name: ansible.posix        # ← 按题面换
```

`execution-environment.yml`：

```yaml
---
version: 3

images:
  base_image:
    name: registry.redhat.io/ansible-automation-platform-26/ee-minimal-rhel9:latest
    # ↑ 考场上 registry 地址/标签以题面为准；mini 镜像就是 ee-minimal

dependencies:
  galaxy: requirements.yml

additional_build_files:
  - src: files/ca.crt
    dest: certs
  - src: files/app.conf
    dest: configs

additional_build_steps:
  append_final:
    # 证书：放进 CA 信任锚并刷新信任库
    - COPY _build/certs/ca.crt /etc/pki/ca-trust/source/anchors/ca.crt
    - RUN update-ca-trust
    # 配置文件：目标路径按题面要求
    - COPY _build/configs/app.conf /etc/app/app.conf
```

```bash
# 构建（-f 可省，默认找 execution-environment.yml）
ansible-builder build -t hub.lab.example.com/ee-custom:1.0

# ① 验证文件真的进去了
podman run --rm hub.lab.example.com/ee-custom:1.0 ls /etc/pki/ca-trust/source/anchors/
podman run --rm hub.lab.example.com/ee-custom:1.0 cat /etc/app/app.conf
# ② 验证 collection 装上了
ansible-navigator collections --eei hub.lab.example.com/ee-custom:1.0 -m stdout
# ③ 验证证书被信任（可选）
podman run --rm hub.lab.example.com/ee-custom:1.0 trust list | grep -i <证书CN>
```

若题面要求上架 hub：

```bash
podman login hub.lab.example.com   # admin / redhat123（以题面为准）
podman push hub.lab.example.com/ee-custom:1.0
```

## 考场易错点

| 坑 | 说明 |
| --- | --- |
| COPY 报 "file not found" | `additional_build_files` 漏登记 / `src` 路径不对 / 步骤里写的是 `files/` 而不是 `_build/<dest>/` |
| `update-ca-trust` not found | ee-minimal 极精简，缺 ca-certificates 包时先 `$PKGMGR install -y ca-certificates`（prepend_final 里装） |
| collection 没装上 | `requirements.yml` 里的 collection 名/版本打错；构建日志里 grep `Installing '...'` 确认 |
| 依赖 hub 上的私有 collection | requirements.yml 写源：`source: https://hub.lab.example.com/api/galaxy/content/published/`（ansible.cfg 里配 token） |
| tag 规范 | 题面给什么 tag 用什么 tag（如 `1.0` / `latest`），push 前核对仓库名拼写 |

## 与老题的对照

| 环节 | 老笔记（builder 1.1） | 新版（builder v3，考试用这个） |
| --- | --- | --- |
| 定义文件 | 无 `version` 或 version 1 | **`version: 3` 必填** |
| 文件进镜像 | 目录自动拷 `_build/` | **`additional_build_files` 显式登记** |
| copy 指令 | `append:` 单阶段 | `append_final:` 等多阶段可选 |
| base 镜像 | 题面指定 | `ansible-automation-platform-26/ee-minimal-rhel9`（以题面为准） |
| python 依赖 | 只能写文件名 | 可内联 `- pywinrm` 列表 |

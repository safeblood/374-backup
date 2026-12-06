---
title: RHAAP 组件介绍
tags:
  - DO374/阶段检验
  - 题库/RHAAP组件
source: 阶段性检验题目
---

> [!info] 共 9 题 · 返回：[[DO374-考试总索引]]

# RHAAP 组件介绍

## 单选题

### 1. Ansible Core 的主要作用是什么？

- A. 提供 Web 界面和 REST API
- B. 定义 Playbook 的自动化语言并提供基础功能
- C. 管理自动化内容的分发
- D. 替代 ansible-playbook 等命令
> [!success] 答案：B

### 2. 在 RHAAP 2.2 中，Ansible Core 的版本是多少？

- A. 2.10
- B. 2.12
- C. 2.13
- D. 2.15
> [!success] 答案：C

### 3. 自动化内容导航器（ansible-navigator）的主要功能是什么？

- A. 创建自定义的自动化执行环境
- B. 替代旧版的 ansible-playbook 等命令，通过容器运行 Playbook
- C. 提供一个在线仓库来管理和分发自动化内容
- D. 提供 Web 界面和 REST API
> [!success] 答案：B

### 4. 自动化执行环境的本质是什么？

- A. 一个包含 Ansible Core 和内容集合的容器镜像
- B. 一个独立的 Python 虚拟环境
- C. 一个在线仓库
- D. 一个 Web 界面
> [!success] 答案：A

### 5. 自动化控制器（以前叫 Ansible Tower）的主要功能是什么？

- A. 提供 Web 界面和 REST API 来配置、运行和评估自动化作业
- B. 创建自定义的自动化执行环境
- C. 管理自动化内容的分发
- D. 替代旧版的 ansible-playbook 等命令
> [!success] 答案：A

## 多选题

### 6. Ansible 内容集合的优点有哪些？

- A. 开发者可以独立于 Ansible Core 更新模块
- B. 可以根据需要选择不同版本的模块
- C. 提供 Web 界面和 REST API
- D. 替代旧版的 ansible-playbook 等命令
> [!success] 答案：A, B

### 7. 自动化控制器（新的设计）解决了哪些问题？

- A. 解决了控制节点和自动化执行环境分离的问题
- B. 解决了手动创建 Python 虚拟环境的麻烦
- C. 提供了更灵活的执行环境管理
- D. 提供了更方便的 Playbook 开发工具
> [!success] 答案：A, B, C

### 8. 自动化中心（Automation Hub）的功能有哪些？

- A. 提供一个在线仓库来管理和分发自动化内容
- B. 提供 Web 界面和 REST API
- C. 可以部署私有的 Automation Hub 来管理私有内容
- D. 替代旧版的 ansible-playbook 等命令
> [!success] 答案：A, C

### 9. RHAAP 2.2 架构的优势有哪些？

- A. 不再需要使用虚拟环境
- B. 不需要在自动化控制器上手动安装模块和依赖项
- C. 可以自定义执行环境
- D. 提供了更灵活的 Playbook 开发工具
> [!success] 答案：A, B, C

## 关联

- [[DO374-考试总索引]]

---
title: ansible-navigator.yml题目
tags:
  - DO374/阶段检验
  - 题库/navigator配置
source: 阶段性检验题目
---

> [!info] 共 12 题 · 返回：[[DO374-考试总索引]]

# ansible-navigator.yml题目

## 单选题

### 1. ansible-navigator config 命令的主要作用是什么？

- A. 运行 Ansible Playbook
- B. 以交互模式展示当前 Ansible 配置
- C. 安装 Ansible 内容集合
- D. 列出所有可用的 Ansible 模块
> [!success] 答案：B

### 2. Ansible 配置文件 ansible.cfg 的来源不包括以下哪一项？

- A. 环境变量
- B. 通过 ANSIBLE_CONFIG 环境变量指定的配置文件
- C. 硬编码的默认值
- D. 本地系统中的 /etc/ansible/hosts 文件
> [!success] 答案：D

### 3. 如果项目没有提供 ansible.cfg 配置文件，ansible-navigator 会使用哪个配置文件？

- A. 自动化执行环境内的 /etc/ansible/ansible.cfg 文件
- B. 本地系统中的 /etc/ansible/ansible.cfg 文件
- C. 本地系统中的 ~/.ansible.cfg 文件
- D. 默认不使用任何配置文件
> [!success] 答案：A

### 4. 如何禁止 ansible-navigator 使用自动化执行环境中的配置？

- A. 使用 --execution-environment false 选项
- B. 使用 --ee true 选项
- C. 删除自动化执行环境中的 ansible.cfg 文件
- D. 无法禁止使用自动化执行环境中的配置
> [!success] 答案：A

### 5. 在交互式模式下，如何筛选特定的配置项？

- A. 使用 :f 或 :filter 命令
- B. 使用 :search 命令
- C. 使用 :grep 命令
- D. 使用 :find 命令
> [!success] 答案：A

### 6. ansible-navigator config -m stdout 的子命令 dump 的作用是什么？

- A. 列出所有 Ansible 配置参数
- B. 列出所有 Ansible 配置参数及其当前值
- C. 显示当前使用的 ansible.cfg 配置文件内容
- D. 生成一个静态的参数列表
> [!success] 答案：B

### 7. 如何查看当前使用的 ansible.cfg 配置文件内容？

- A. 使用 ansible-navigator config -m stdout list
- B. 使用 ansible-navigator config -m stdout dump
- C. 使用 ansible-navigator config -m stdout view
- D. 使用 ansible-navigator config -m stdout show
> [!success] 答案：C

## 多选题

### 8. ansible-navigator config 命令可以显示哪些内容？

- A. 当前配置
- B. 默认配置
- C. 配置来源
- D. 配置文件路径
> [!success] 答案：A, B, C, D

### 9. Ansible 配置文件 ansible.cfg 的来源包括哪些？

- A. 环境变量
- B. 通过 ANSIBLE_CONFIG 环境变量指定的配置文件
- C. 硬编码的默认值
- D. 本地系统中的 /etc/ansible/ansible.cfg 文件
> [!success] 答案：A, B, C

### 10. ansible-navigator config -m stdout 的子命令有哪些？

- A. list
- B. dump
- C. view
- D. show
> [!success] 答案：A, B, C

### 11. 如何在交互式模式下查看特定配置项的详细信息？

- A. 使用 :f 或 :filter 命令筛选
- B. 使用 :数字 打开特定内容的详细信息
- C. 使用 :show 命令
- D. 使用 :info 命令
> [!success] 答案：A, B

### 12. 在交互式模式下，配置项的详细信息包括哪些内容？

- A. 当前配置文件路径
- B. 当前配置值
- C. 默认值
- D. 配置来源
> [!success] 答案：A, B, C, D

## 关联

- [[DO374-考试总索引]]

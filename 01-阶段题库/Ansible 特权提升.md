---
title: Ansible 特权提升
tags:
  - DO374/阶段检验
  - 题库/特权提升
source: 阶段性检验题目
---

> [!info] 共 12 题 · 返回：[[DO374-考试总索引]]

# Ansible 特权提升

## 单选题

### 1. Ansible 特权提升的主要作用是什么？

- A. 限制任务的执行权限
- B. 允许任务以管理员权限执行
- C. 配置服务器的网络设置
- D. 管理用户权限
> [!success] 答案：B

### 2. 在 ansible.cfg 文件中，become=true 的含义是什么？

- A. 禁用特权提升功能
- B. 启用特权提升功能
- C. 设置默认的特权提升用户
- D. 设置特权提升的方法
> [!success] 答案：B

### 3. 在 Play 中定义 become: true 的作用是什么？

- A. 仅当前任务使用特权提升
- B. 所有任务默认使用特权提升
- C. 禁用特权提升
- D. 提示输入密码
> [!success] 答案：B

### 4. 在任务中定义 become: true 的作用是什么？

- A. 仅当前任务使用特权提升
- B. 所有任务默认使用特权提升
- C. 禁用特权提升
- D. 提示输入密码
> [!success] 答案：A

### 5. 在 block 中定义 become: true 的作用是什么？

- A. 仅当前任务使用特权提升
- B. 所有任务默认使用特权提升
- C. block 内的任务使用特权提升
- D. 禁用特权提升
> [!success] 答案：C

### 6. 在角色中定义 become: true 的作用是什么？

- A. 仅当前任务使用特权提升
- B. 所有任务默认使用特权提升
- C. 角色中的所有任务使用特权提升
- D. 禁用特权提升
> [!success] 答案：C

### 7. 连接变量 ansible_become 的优先级如何？

- A. 最低
- B. 最高
- C. 与 ansible.cfg 中的设置相同
- D. 与 Play 中的设置相同
> [!success] 答案：B

## 多选题

### 8. Ansible 提供了哪些特权提升相关的选项？

- A. become
- B. become_user
- C. become_method
- D. become_ask_pass
> [!success] 答案：A, B, C, D

### 9. 在哪些层级可以定义特权提升？

- A. ansible.cfg 文件
- B. Play
- C. Task
- D. Block
- E. 角色
> [!success] 答案：A, B, C, D, E

### 10. 哪些情况下需要使用特权提升？

- A. 安装系统级软件包
- B. 修改系统配置文件
- C. 启动系统服务
- D. 读取文件内容
> [!success] 答案：A, B, C

### 11. 在 Playbook 中，如何为特定任务启用特权提升？

- A. 在 Play 级别设置 become: true
- B. 在 Task 级别设置 become: true
- C. 在 Block 级别设置 become: true
- D. 在角色中设置 become: true
> [!success] 答案：A, B, C, D

### 12. 连接变量 ansible_become 的作用是什么？

- A. 覆盖 ansible.cfg 中的 become 设置
- B. 覆盖 Play 中的 become 设置
- C. 覆盖 Task 中的 become 设置
- D. 覆盖 Block 中的 become 设置
> [!success] 答案：A, B, C, D

## 关联

- [[DO374-考试总索引]]

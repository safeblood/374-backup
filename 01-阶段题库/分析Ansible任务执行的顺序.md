---
title: 分析Ansible任务执行的顺序
tags:
  - DO374/阶段检验
  - 题库/任务执行顺序
source: 阶段性检验题目
---

> [!info] 共 13 题 · 返回：[[DO374-考试总索引]]

# 分析Ansible任务执行的顺序

## 单选题

### 1. 在 Ansible Playbook 中，roles 部分和 tasks 部分的执行顺序是什么？

- A. tasks 先于 roles 执行
- B. roles 先于 tasks 执行
- C. tasks 和 roles 同时执行
- D. 执行顺序不确定
> [!success] 答案：B

### 2. include_role 和 import_role 的主要区别是什么？

- A. include_role 是静态加载，import_role 是动态加载
- B. include_role 是动态加载，import_role 是静态加载
- C. 两者没有区别
- D. include_role 不支持条件加载，import_role 支持条件加载
> [!success] 答案：B

### 3. 在 Ansible Playbook 中，pre_tasks 的作用是什么？

- A. 在 tasks 部分之后执行的任务
- B. 在 tasks 部分之前执行的任务
- C. 在 roles 部分之后执行的任务
- D. 在 roles 部分之前执行的任务
> [!success] 答案：D

### 4. 在 Ansible Playbook 中，post_tasks 的作用是什么？

- A. 在 tasks 部分之前执行的任务
- B. 在 tasks 部分之后执行的任务
- C. 在 roles 部分之前执行的任务
- D. 在 roles 部分之后执行的任务
> [!success] 答案：B

### 5. 在 Ansible Playbook 中，handlers 的执行顺序是什么？

- A. 按照通知的顺序执行
- B. 按照 handlers 部分中列出的顺序执行
- C. 随机执行
- D. 仅在 tasks 部分完成后执行
> [!success] 答案：B

### 6. meta: flush_handlers 的作用是什么？

- A. 立即运行所有已通知的处理程序
- B. 清空所有已通知的处理程序
- C. 延迟运行所有已通知的处理程序
- D. 无实际作用
> [!success] 答案：A

### 7. listen 指令的作用是什么？

- A. 触发特定的处理程序
- B. 订阅通知名称
- C. 延迟处理程序的执行
- D. 无实际作用
> [!success] 答案：B

### 8. order 指令的作用是什么？

- A. 控制任务的执行顺序
- B. 控制主机的执行顺序
- C. 控制处理程序的执行顺序
- D. 控制角色的执行顺序
> [!success] 答案：B

## 多选题

### 9. 在 Ansible Playbook 中，哪些部分可以定义任务？

- A. tasks
- B. roles
- C. pre_tasks
- D. post_tasks
> [!success] 答案：A, B, C, D

### 10. 在 Ansible Playbook 中，哪些部分可以触发处理程序？

- A. tasks
- B. roles
- C. pre_tasks
- D. post_tasks
> [!success] 答案：A, B, C, D

### 11. order 指令可以接受哪些值？

- A. inventory
- B. reverse_inventory
- C. sorted
- D. reverse_sorted
- E. shuffle
> [!success] 答案：A, B, C, D, E

### 12. 在 Ansible Playbook 中，哪些部分会在 tasks 部分之前执行？

- A. pre_tasks
- B. roles
- C. post_tasks
- D. handlers
> [!success] 答案：A, B

### 13. 在 Ansible Playbook 中，哪些部分会在 tasks 部分之后执行？

- A. pre_tasks
- B. roles
- C. post_tasks
- D. handlers
> [!success] 答案：C, D

## 关联

- [[DO374-考试总索引]]

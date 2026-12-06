---
title: Playbook 标签
tags:
  - DO374/阶段检验
  - 题库/标签
source: 阶段性检验题目
---

> [!info] 共 13 题 · 返回：[[DO374-考试总索引]]

# Playbook 标签

## 单选题

### 1. Ansible 标签（tags）的主要作用是什么？

- A. 为任务添加描述
- B. 控制任务的执行顺序
- C. 精确选择运行或跳过特定的任务
- D. 管理任务的依赖关系
> [!success] 答案：C

### 2. 在 Ansible Playbook 中，标签可以应用于哪些层级？

- A. 仅任务层级
- B. 仅 Play 层级
- C. 任务、块、任务文件、角色和 Play 层级
- D. 仅角色层级
> [!success] 答案：C

### 3. 如何在 Playbook 中运行带有特定标签的任务？

- A. 使用 --tags 参数
- B. 使用 --skip-tags 参数
- C. 使用 --list-tags 参数
- D. 使用 --tags all 参数
> [!success] 答案：A

### 4. 如何在 Playbook 中跳过带有特定标签的任务？

- A. 使用 --tags 参数
- B. 使用 --skip-tags 参数
- C. 使用 --list-tags 参数
- D. 使用 --tags all 参数
> [!success] 答案：B

### 5. always 标签的作用是什么？

- A. 仅在指定标签时运行
- B. 无论是否指定标签，始终运行
- C. 仅在未指定标签时运行
- D. 无实际作用
> [!success] 答案：B

### 6. tagged 标签的作用是什么？

- A. 运行所有显式标记的任务
- B. 运行所有未标记的任务
- C. 运行所有任务
- D. 无实际作用
> [!success] 答案：A

### 7. untagged 标签的作用是什么？

- A. 运行所有显式标记的任务
- B. 运行所有未标记的任务
- C. 运行所有任务
- D. 无实际作用
> [!success] 答案：B

### 8. all 标签的作用是什么？

- A. 运行所有显式标记的任务
- B. 运行所有未标记的任务
- C. 运行所有任务
- D. 无实际作用
> [!success] 答案：C

## 多选题

### 9. 在 Ansible Playbook 中，哪些层级可以使用标签？

- A. 任务（Task）
- B. 块（Block）
- C. 任务文件（Task File）
- D. 角色（Role）
- E. Play
> [!success] 答案：A, B, C, D, E

### 10. 使用 --tags 参数时，可以指定哪些类型的标签？

- A. 单个标签
- B. 多个标签，用逗号分隔
- C. 特殊标签（如 always、tagged、untagged）
- D. 无限制
> [!success] 答案：A, B, C

### 11. 哪些特殊标签在 Ansible 中有预定义的行为？

- A. always
- B. tagged
- C. untagged
- D. all
> [!success] 答案：A, B, C, D

### 12. 如何列出 Playbook 中的所有标签？

- A. 使用 --list-tags 参数
- B. 使用 --tags 参数
- C. 使用 --skip-tags 参数
- D. 使用 --tags all 参数
> [!success] 答案：A

### 13. 在 Ansible Playbook 中，哪些命令可以用来控制标签的执行？

- A. --tags
- B. --skip-tags
- C. --list-tags
- D. --tags all
> [!success] 答案：A, B, C

## 关联

- [[DO374-考试总索引]]

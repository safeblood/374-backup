---
title: Ansible 内容集合开发与发布指南
tags:
  - DO374/阶段检验
  - 题库/内容集合开发
source: 阶段性检验题目
---

> [!info] 共 13 题 · 返回：[[DO374-考试总索引]]

# Ansible 内容集合开发与发布指南

## 单选题

### 1. 开发自己的 Ansible 内容集合的主要好处是什么？

- A. 提高任务执行速度
- B. 满足特定业务需求
- C. 减少代码量
- D. 提高任务的可读性
> [!success] 答案：B

### 2. 在 Ansible 中，命名空间的作用是什么？

- A. 用于存储集合的元数据
- B. 用于定义集合的依赖关系
- C. 用于区分不同集合的唯一性
- D. 用于管理集合的版本
> [!success] 答案：C

### 3. 使用 ansible-galaxy collection init 命令的作用是什么？

- A. 构建集合
- B. 初始化集合的目录结构
- C. 发布集合
- D. 更新集合
> [!success] 答案：B

### 4. 在 galaxy.yml 文件中，dependencies 参数的作用是什么？

- A. 定义集合的依赖关系
- B. 定义集合的元数据
- C. 定义集合的版本
- D. 定义集合的作者信息
> [!success] 答案：A

### 5. 在 galaxy.yml 文件中，requires_ansible 参数的作用是什么？

- A. 定义集合的依赖关系
- B. 定义集合的元数据
- C. 定义集合的版本
- D. 定义集合所需的 Ansible 版本
> [!success] 答案：D

### 6. 使用 ansible-galaxy collection build 命令的作用是什么？

- A. 初始化集合的目录结构
- B. 构建集合
- C. 发布集合
- D. 更新集合
> [!success] 答案：B

### 7. 在 ansible.cfg 配置文件中，server_list 参数的作用是什么？

- A. 定义集合的依赖关系
- B. 定义集合的元数据
- C. 定义集合的版本
- D. 定义集合发布的服务器列表
> [!success] 答案：D

### 8. 在 ansible.cfg 配置文件中，token 参数的作用是什么？

- A. 定义集合的依赖关系
- B. 定义集合的元数据
- C. 定义集合的版本
- D. 定义集合发布的身份验证令牌
> [!success] 答案：D

## 多选题

### 9. 开发自己的 Ansible 内容集合的好处有哪些？

- A. 满足特定业务需求
- B. 提高灵活性和可控性
- C. 避免冗余和冲突
- D. 提升安全性
- E. 增强团队技能
> [!success] 答案：A, B, C, D, E

### 10. 在 Ansible 中，哪些文件和目录可以用于管理集合的依赖关系？

- A. galaxy.yml
- B. requirements.txt
- C. bindep.txt
- D. meta/runtime.yml
> [!success] 答案：A, B, C, D

### 11. 在 Ansible 中，哪些命令可以用于管理集合？

- A. ansible-galaxy collection init
- B. ansible-galaxy collection build
- C. ansible-galaxy collection publish
- D. ansible-galaxy collection install
> [!success] 答案：A, B, C, D

### 12. 在 galaxy.yml 文件中，哪些参数是必需的？

- A. namespace
- B. name
- C. version
- D. readme
- E. requires_ansible
> [!success] 答案：A, B, C, D, E

### 13. 在 Ansible 中，哪些工具可以用于验证和测试集合？

- A. ansible-lint
- B. ansible-navigator
- C. ansible-builder
- D. galaxy
> [!success] 答案：A, B

## 关联

- [[DO374-考试总索引]]

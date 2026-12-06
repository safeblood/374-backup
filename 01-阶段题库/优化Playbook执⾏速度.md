---
title: 优化Playbook执⾏速度
tags:
  - DO374/阶段检验
  - 题库/性能优化
source: 阶段性检验题目
---

> [!info] 共 15 题 · 返回：[[DO374-考试总索引]]

# 优化Playbook执⾏速度

## 单选题

### 1. 优化 Ansible Playbook 执行速度的一个有效方法是将控制节点放得更靠近受管节点，这是因为 Ansible 对什么有很高的依赖？

- A. 磁盘 I/O
- B. 网络通信和数据传输
- C. CPU 性能
- D. 内存容量
> [!success] 答案：B

### 2. 在 Ansible Playbook 中，gather_facts 的默认值是什么？

- A. true
- B. false
- C. auto
- D. smart
> [!success] 答案：A

### 3. 如果 Playbook 中不需要使用 facts，可以通过设置 gather_facts 为 false 来跳过事实收集过程，从而提升执行效率。这种做法是否正确？

- A. 正确
- B. 错误
> [!success] 答案：A

### 4. Ansible 的默认缓存插件是什么？

- A. memory
- B. jsonfile
- C. redis
- D. none
> [!success] 答案：A

### 5. forks 参数决定了 Ansible 一次能同时处理多少个连接。默认值是多少？

- A. 5
- B. 10
- C. 20
- D. 50
> [!success] 答案：A

### 6. ansible.builtin.copy 模块适合用来复制文件和目录，但如果要复制的东西特别多，像很大的目录或者几百个文件，那速度就会慢点。这种情况下，使用哪个模块会更快？

- A. ansible.builtin.copy
- B. ansible.posix.synchronize
- C. ansible.builtin.template
- D. ansible.builtin.lineinfile
> [!success] 答案：B

### 7. ansible.builtin.lineinfile 模块适合在文件里插入或删除某些行，但如果需要在不同地方修改大量参数，建议使用哪个模块？

- A. ansible.builtin.lineinfile
- B. ansible.builtin.template
- C. ansible.builtin.copy
- D. ansible.builtin.replace
> [!success] 答案：B

### 8. 启用流水线功能后，Ansible 的运行速度提升主要体现在减少 SSH 连接次数、优化远程操作和减少模块调用开销。这种说法是否正确？

- A. 正确
- B. 错误
> [!success] 答案：A

### 9. timer 回调插件的作用是什么？

- A. 显示整个 Playbook 的执行时间
- B. 分析每个任务的执行时间
- C. 监控性能资源，比如 CPU 和内存的使用情况
- D. 无实际作用
> [!success] 答案：A

### 10. profile_tasks 回调插件的作用是什么？

- A. 显示整个 Playbook 的执行时间
- B. 分析每个任务的执行时间
- C. 监控性能资源，比如 CPU 和内存的使用情况
- D. 无实际作用
> [!success] 答案：B

## 多选题

### 11. 优化 Ansible Playbook 执行速度的方法有哪些？

- A. 保持在最新版本的红帽 Ansible 自动化平台上
- B. 将控制节点放得更靠近受管节点
- C. 禁用不必要的 facts 收集
- D. 使用缓存插件存储 facts 和清单数据
> [!success] 答案：A, B, C, D

### 12. 在 Ansible Playbook 中，哪些方法可以减少 facts 收集的开销？

- A. 禁用自动 facts 收集
- B. 手动触发 facts 收集
- C. 使用 facts 缓存
- D. 使用 smart 收集模式
> [!success] 答案：A, B, C, D

### 13. 哪些模块可以直接处理一个列表的项目，从而提高执行效率？

- A. ansible.builtin.yum
- B. ansible.builtin.copy
- C. ansible.builtin.lineinfile
- D. ansible.builtin.template
> [!success] 答案：A, B, D

### 14. 哪些方法可以提高文件复制的效率？

- A. 使用 ansible.builtin.copy 模块
- B. 使用 ansible.posix.synchronize 模块
- C. 使用 rsync 工具
- D. 使用 ansible.builtin.template 模块
> [!success] 答案：B, C

### 15. 哪些回调插件可以帮助分析 Playbook 的执行性能？

- A. timer
- B. profile_tasks
- C. cgroup_perf_recap
- D. profile_roles
> [!success] 答案：A, B, C, D

## 关联

- [[DO374-考试总索引]]

---
title: Ansible滚动更新策略
tags:
  - DO374/阶段检验
  - 题库/滚动更新
source: 阶段性检验题目
---

> [!info] 共 13 题 · 返回：[[DO374-考试总索引]]

# Ansible滚动更新策略

## 单选题

### 1. Ansible 滚动更新的主要目的是什么？

- A. 提高任务执行速度
- B. 减少服务中断时间
- C. 增加任务的复杂性
- D. 提高任务的可读性
> [!success] 答案：B

### 2. 在 Ansible Playbook 中，serial 关键字的作用是什么？

- A. 设置每批次处理的主机数量
- B. 设置任务的执行顺序
- C. 设置任务的优先级
- D. 设置任务的超时时间
> [!success] 答案：A

### 3. 如果在 Playbook 中设置了 serial: 20%，并且有 10 台主机，那么每次处理的主机数量是多少？

- A. 1 台
- B. 2 台
- C. 5 台
- D. 10 台
> [!success] 答案：B

### 4. 在 Ansible Playbook 中，max_fail_percentage 的作用是什么？

- A. 设置最大失败的主机数量
- B. 设置最大失败的百分比
- C. 设置最大失败的任务数量
- D. 设置最大失败的批次数量
> [!success] 答案：B

### 5. 在 Ansible Playbook 中，run_once: true 的作用是什么？

- A. 任务在所有主机上只执行一次
- B. 任务在每个批次的第一台主机上执行一次
- C. 任务在每个批次的所有主机上都执行
- D. 任务在每个批次的最后一台主机上执行一次
> [!success] 答案：A

### 6. 如果在 Playbook 中设置了 serial: [1, 10%, 50%, 100%]，那么 Ansible 会如何处理主机？

- A. 每次处理 1 台主机
- B. 每次处理 10% 的主机
- C. 每次处理 50% 的主机
- D. 逐步增加批次大小，从 1 台主机开始，逐步增加到 10%，50%，最后 100%
> [!success] 答案：D

### 7. 在 Ansible Playbook 中，ansible_play_batch 变量的作用是什么？

- A. 存储当前批次的主机列表
- B. 存储所有主机的列表
- C. 存储失败的主机列表
- D. 存储成功的主机列表
> [!success] 答案：A

### 8. 如果某个批次中的所有主机都失败，Ansible 会如何处理？

- A. 继续执行下一个批次
- B. 停止整个 Playbook
- C. 重新尝试当前批次
- D. 跳过当前批次，继续执行下一个批次
> [!success] 答案：B

## 多选题

### 9. Ansible 滚动更新策略的优点有哪些？

- A. 减少服务中断时间
- B. 逐步验证每个阶段的变化
- C. 便于问题分析和回滚
- D. 提高任务执行速度
> [!success] 答案：A, B, C

### 10. 在 Ansible Playbook 中，哪些关键字可以用于控制滚动更新的批次大小？

- A. serial
- B. batch_size
- C. max_fail_percentage
- D. run_once
> [!success] 答案：A

### 11. 在 Ansible Playbook 中，哪些关键字可以用于控制任务的执行？

- A. serial
- B. max_fail_percentage
- C. run_once
- D. batch_size
> [!success] 答案：A, B, C

### 12. 在 Ansible Playbook 中，哪些方法可以用于错误处理？

- A. 使用 serial 关键字分批执行任务
- B. 使用 max_fail_percentage 设置最大失败百分比
- C. 使用 run_once 关键字只在一台主机上执行任务
- D. 使用 ansible_play_batch 变量动态更新主机列表
> [!success] 答案：A, B, D

### 13. 在 Ansible Playbook 中，哪些方法可以用于提高任务的灵活性？

- A. 使用 serial 关键字分批执行任务
- B. 使用 max_fail_percentage 设置最大失败百分比
- C. 使用 run_once 关键字只在一台主机上执行任务
- D. 使用 ansible_play_batch 变量动态更新主机列表
> [!success] 答案：A, C, D

## 关联

- [[DO374-考试总索引]]

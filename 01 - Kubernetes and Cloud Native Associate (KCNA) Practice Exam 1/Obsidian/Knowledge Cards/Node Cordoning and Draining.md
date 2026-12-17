---
title: "Node Cordoning and Draining"
aliases:
  - "节点封锁与排空（cordon / drain）"
  - "节点封锁与排空"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/scheduling
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Scheduling"
question_count: 2
---

# Node Cordoning and Draining · 节点封锁与排空（cordon / drain）

> [!abstract] 一句话定义
> `kubectl cordon` 将节点标记为不可调度以阻止新 Pod 进入，`kubectl drain` 则在此基础上优雅驱逐已有 Pod 并遵循 PDB，适用于安全的节点维护与退役。

## 核心要点
- **`kubectl cordon <node>`**：将节点标记为 `Unschedulable`，阻止新 Pod 调度到该节点，但已有 Pod 继续在原节点运行。
- **`kubectl uncordon <node>`**：执行相反操作，解除封锁，重新允许节点参与调度。
- **`kubectl drain <node>`**：先自动封锁节点，再以优雅终止方式驱逐已有 Pod，并检查 Pod Disruption Budget（PDB）约束，适合安全事件中的受控节点下线或维护。
- **常用配套参数**：维护场景常用 `kubectl drain <node> --ignore-daemonsets --delete-emptydir-data` 处理 DaemonSet 和临时存储数据。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **cordon ≠ drain**：cordon 只禁止新调度、保留存量 Pod；drain 会驱逐存量 Pod 并检查 PDB。
> - **NoExecute 污点不是受控 drain**：NoExecute taint 会触发驱逐，但不是原题所指的受控 drain + PDB 流程。
> - **避免暴力强删**：强制删除或 `--grace-period=0` 可能造成数据丢失；`rollout restart` 用于工作负载更新，不是节点退役工具。

## 知识图谱关联
- **基础依赖**：[[Pod Disruption Budget (PDB)]] — drain 驱逐 Pod 时遵循 PDB 约束以保障应用可用性
- **相关概念**：[[kube-scheduler]] — cordon 通过将节点设为 Unschedulable 将其排除在调度候选之外
- **易混对比**：[[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]] — Cluster Autoscaler 缩容节点时也会安全驱逐 Pod，drain 是管理员手动受控下线

## 相关题目（共 2 题）
- [[05 - KCNA Practice Exam 5#Question 23|Exam 5 Q23]]：将节点标记为不可调度、阻止新 Pod 调度且保留现有 Pod 运行的命令是 `kubectl cordon`。
- [[05 - KCNA Practice Exam 5#Question 25|Exam 5 Q25]]：安全事件中优雅终止 Pod 并强制检查 PDB 以最小化应用中断的节点退役方法是 `kubectl drain`。

---
title: "CronJob and Job"
aliases:
  - "CronJob 与 Job 控制器"
  - "CronJob and Job"
  - "CronJob and Job Controllers"
  - "CronJobs"
  - "定时任务（CronJob）"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/core-concepts
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Core Concepts"
question_count: 2
---

# CronJob and Job · CronJob 与 Job 控制器

> [!abstract] 一句话定义
> CronJob 按预定义 cron 时间表周期性地创建 Job 对象，再由 Job 控制器创建运行至完成的 Pod，适用于定时与一次性批处理任务。

## 核心要点
- **CronJob 到 Pod 的完整链路**：CronJob 到达预定执行时间 → CronJob controller 创建 `Job` 对象 → Job controller 接管并创建 `Pod` → `kube-scheduler` 将 Pod 分配到节点 → 节点上的 `kubelet` 启动容器。
- **分层职责保障可靠性**：控制器只负责生成任务对象，调度与容器执行由控制平面调度器和节点代理分别完成，保证了定时任务的可靠性与可重复性。
- **cron 时间表语法**：`spec.schedule` 采用类 Linux crontab 格式（如 `0 2 * * *` 表示每天凌晨 2 点），也可通过 `spec.timeZone` 指定时区。
- **运行至完成即终止**：Job 中的 Pod 成功完成后进入 `Succeeded` 状态，CronJob 可保留历史 Job/Pod 供审计，与 Deployment 维持常驻副本的模式不同。

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: daily-backup
spec:
  schedule: "0 2 * * *"
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
            - name: backup
              image: busybox
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆控制器分工**：`kubelet` 只运行已被调度到本节点的 Pod，不管理 CronJob；`kube-apiserver` 只存储资源定义而不执行任务；`kube-scheduler` 调度的是 `Pod` 而非 `CronJob`。
> - **与常驻工作负载混淆**：DaemonSet 确保每节点运行副本、Deployment 负责滚动更新与副本扩缩容、StatefulSet 管理有状态应用，三者均不提供按预定义时间表运行任务的能力。
> - **CronJob 不直接创建 Pod**：到达时间点时 CronJob 先生成 `Job` 对象，再由 Job 控制器生成 Pod，而不是 CronJob 直接拉起容器。

## 知识图谱关联
- **基础依赖**：[[kube-controller-manager]] — CronJob 与 Job 控制器均运行在控制器管理器中
- **相关概念**：[[Kubernetes Workload Controllers]] — 在批处理与常驻服务控制器之间进行选型
- **相关概念**：[[Kubernetes Garbage Collection]] — 自动清理已完成或超过历史保留数量的 Job/Pod
- **易混对比**：[[Deployment]] — Deployment 持续维持常驻副本，CronJob/Job 运行至完成即结束

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 46|Exam 1 Q46]]：CronJob 到点后先由 CronJob controller 创建 Job，再由 Job controller 创建 Pod 并经调度与 kubelet 启动
- [[02 - KCNA Practice Exam 2#Question 31|Exam 2 Q31]]：按预定义时间表运行周期性批处理任务最有用的资源是 CronJob

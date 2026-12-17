---
title: "Falco"
aliases:
  - "Falco 运行时安全监控"
  - "Falco"
  - "Falco Runtime Security"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 1
---

# Falco · Falco 运行时安全监控

> [!abstract] 一句话定义
> Falco 是 CNCF 开源的云原生运行时安全工具，通过监控系统调用（System Calls）实时检测容器和 Pod 内的权限提升、未授权访问等异常行为。

## 核心要点
- **核心定位**：专注于容器和 Pod 的**运行时安全监控（Runtime Security）**与异常行为检测。
- **工作原理**：通过内核模块或 eBPF 探针捕获系统调用（syscalls），结合规则引擎检测权限提升（privilege escalation）、未授权访问、容器逃逸或可疑 shell 执行，并实时告警。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **工具分类混淆**：`Istio` 是服务网格（流量管理与安全策略）；`Prometheus` 采集性能与监控指标；`Helm` 是应用包管理器——三者均不提供系统调用级的运行时安全检测。

## 知识图谱关联
- **框架定位**：[[Cloud Native Security 4C's Framework]] — Falco 守护 Containers 层的运行时安全。
- **易混对比**：[[Kubescape Security Posture Assessment]] — Falco 做运行时动态行为检测，Kubescape 做配置与合规静态态势评估。
- **策略协同**：[[Open Policy Agent (OPA)]] — OPA 负责准入期策略校验，Falco 负责运行期异常检测与告警。
- **易混对比**：[[Service Mesh]] — Service Mesh 治理微服务网络流量，Falco 监控系统调用级主机/容器行为。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 16|Exam 1 Q16]]：考查用于容器和 Pod 运行时安全监控与异常活动检测的安全工具是 Falco。

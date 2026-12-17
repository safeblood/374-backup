---
title: "Kubescape Security Posture Assessment"
aliases:
  - "Kubescape 集群安全态势评估"
  - "Kubescape Security Posture Assessment"
  - "Kubescape"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 1
---

# Kubescape Security Posture Assessment · Kubescape 集群安全态势评估

> [!abstract] 一句话定义
> Kubescape 是一款开源 Kubernetes 安全态势评估工具，依据 NSA 与 CISA 安全指南扫描集群配置、漏洞与合规风险并输出分析报告。

## 核心要点
- **核心用途**：作为开源集群安全扫描器，专门根据 **NSA（美国国家安全局）和 CISA（网络安全与基础设施安全局）** 的 Kubernetes 安全加固指南评估集群安全态势。
- **检测能力**：扫描集群配置中的漏洞、错误配置（Misconfigurations）、RBAC 风险与合规问题，提供全面的风险分析报告与修复建议。
- **同类工具对比**：**Falco** 专注于云原生运行时威胁实时检测；**Aqua Security** 和 **Sysdig Secure** 均为商业安全平台。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **工具混淆**：不要将运行时的 Falco 或商业平台 Aqua Security、Sysdig Secure 误认为专门依据 NSA/CISA 基准做开源集群静态态势评估的工具。

## 知识图谱关联
- **框架定位**：[[Cloud Native Security 4C's Framework]] — Kubescape 主要覆盖 Clusters 与 Containers 配置层面的安全态势评估。
- **易混对比**：[[Falco]] — Kubescape 偏向配置/合规态势扫描，Falco 偏向系统调用级运行时异常检测。
- **基线协同**：[[Pod Security Admission (PSA) and PSS]] — Kubescape 可检查集群是否落实了 PSS 等安全基线配置。

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 14|Exam 3 Q14]]：考查专门根据 NSA 和 CISA 指南评估 Kubernetes 集群安全态势的开源工具是 Kubescape。

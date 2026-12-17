---
title: "GitOps"
aliases:
  - "GitOps 声明式交付"
  - "GitOps Continuous Delivery (Argo CD and Flux)"
  - "GitOps 持续交付（Argo CD 与 Flux）"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 4
---

# GitOps · GitOps 声明式交付

> [!abstract] 一句话定义
> GitOps 以版本控制的源代码仓库作为基础设施和应用期望状态的唯一权威来源，由自动化控制器持续将实际运行状态调和到声明式目标状态。

## 核心要点
- 将 Kubernetes manifests、Helm/Kustomize 配置及环境差异存入 Git，通过提交、评审和合并记录可追溯的变更过程。
- 调和控制器持续比较 Git 中的 `desired state` 与集群 `live state`，自动部署变更、检测漂移，并可按策略修复手工造成的差异。
- 交付流程自动化、可审计且一致；晋升环境通常通过修改或合并 Git 内容完成，而不是绕过仓库直接改集群。
- **Argo CD** 提供 Web UI 和多应用管理，**Flux** 以模块化控制器和 GitOps Toolkit 实现持续同步；两者都是 CNCF 生态中的 GitOps 持续交付工具。
- Git 保存与自动同步属于正确实践，而绕过流程手工执行 `kubectl` 修改生产资源违背 GitOps 原则并可能造成状态漂移。
- CI 负责频繁集成、构建和测试，CD 可泛指自动交付；持续交付本身并不必然以 Git 仓库为唯一事实来源。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - GitOps 不只是“把 YAML 放进 Git”，还包含声明式状态、自动同步与持续调和。
> - IaC 是更广的基础设施代码化方法；GitOps 特指以版本化仓库为权威状态并自动交付的运行模式。
> - Helm 是应用包管理器，Git 是版本控制工具；单独使用二者不会自动保持集群与仓库同步。
> - Jenkins X 偏流水线，Ansible 偏配置管理，Istio/Cilium 与 Prometheus/Fluent Bit 则分别承担网络、安全、监控或日志职责。

## 知识图谱关联
- **基础依赖**：[[Infrastructure as Code (IaC)]] — GitOps 常以代码化、声明式资源作为交付基础。
- **相关概念**：[[Argo CD ApplicationSet]] — 用生成器规模化创建和同步多个 Argo CD Application。
- **相关概念**：[[Flux and GitOps Toolkit]] — 提供 Flux 的持续同步能力与可组合 API。
- **易混对比**：[[CI-CD Pipelines and Jenkins]] — 流水线偏构建测试交付，不等同于持续状态调和。

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 36|Exam 1 Q36]]：识别以版本控制仓库为唯一权威来源的交付方法。
- [[03 - KCNA Practice Exam 3#Question 26|Exam 3 Q26]]：考查面向 Kubernetes GitOps 持续交付的 CNCF 工具。
- [[03 - KCNA Practice Exam 3#Question 54|Exam 3 Q54]]：识别能让集群自动与 Git 仓库同步的工具。
- [[05 - KCNA Practice Exam 5#Question 17|Exam 5 Q17]]：判断绕过 GitOps 流程直接修改集群的矛盾做法。

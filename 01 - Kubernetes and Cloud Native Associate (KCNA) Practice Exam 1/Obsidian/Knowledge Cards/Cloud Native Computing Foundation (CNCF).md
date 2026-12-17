---
title: "Cloud Native Computing Foundation (CNCF)"
aliases:
  - "云原生计算基金会（CNCF）"
  - "Cloud Native Computing Foundation"
  - "云原生计算基金会（CNCF）及其技术监督委员会"
  - "CNCF Project Maturity Stages"
  - "CNCF 项目成熟度阶段"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/ecosystem
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Cloud Native Ecosystem"
question_count: 4
---

# Cloud Native Computing Foundation (CNCF) · 云原生计算基金会（CNCF）

> [!abstract] 一句话定义
> CNCF 是 Linux Foundation 旗下于 2015 年成立的中立开源基金会，通过托管、治理和标准化推动 Kubernetes、Prometheus、Envoy 等云原生技术生态。

## 核心要点
- CNCF 全称 **Cloud Native Computing Foundation**，中文为云原生计算基金会，不是容器网络或集群合规类的虚构组织。
- 托管项目经历三个官方成熟度阶段：**Sandbox**（早期探索）、**Incubating**（采用度和贡献者增长）、**Graduated**（广泛生产采用且社区可持续）。
- Kubernetes、Prometheus 和 Envoy 都是 Graduated 项目的代表；成熟度反映项目与社区状态，不等于每次版本都没有缺陷。
- Technical Oversight Committee（TOC）负责托管项目的技术指导、监督、成熟度推进和治理决策，项目维护者承担具体项目的日常开发维护。
- Linux Foundation 提供中立组织、财务和后勤支持，OSI 主要推动开源及许可证认证；它们不替代 CNCF TOC 的技术治理职责。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - CNCF 三阶段不是 Alpha/Beta/Stable；后者常用于 Kubernetes API 成熟度或特性门控。
> - Proposal/Active/Archived 也不是 CNCF 官方项目晋级路径。
> - TOC 做生态技术治理，Maintainers 做具体项目维护，不能把项目日常运维或用户集群运营都归给 CNCF。
> - CNCF 不是虚构的 Container Network Coordination Forum、Centralized Network Configuration Federation 或 Cluster Node Compliance Foundation。

## 知识图谱关联
- **相关概念**：[[CNCF Community Roles and Governance]] — 具体说明 TOC、Maintainers、SIG 与 Ambassador 的职责。
- **相关概念**：[[Cloud Native Architecture Pillars]] — 云原生生态共同支撑微服务、容器和自动化交付。
- **相关概念**：[[Kubernetes Community Days (KCD)]] — 社区活动促进 CNCF 技术与用户交流。
- **易混对比**：[[Open Container Initiative (OCI)]] — OCI 聚焦容器格式与运行时标准，CNCF 是更广泛的云原生项目基金会。

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 19|Exam 1 Q19]]：考查 CNCF 的 Sandbox、Incubating、Graduated 三个成熟度阶段。
- [[04 - KCNA Practice Exam 4#Question 36|Exam 4 Q36]]：识别推动 Kubernetes 等云原生技术发展的 CNCF。
- [[05 - KCNA Practice Exam 5#Question 12|Exam 5 Q12]]：识别负责 CNCF 托管项目技术治理的 TOC。
- [[05 - KCNA Practice Exam 5#Question 14|Exam 5 Q14]]：考查 CNCF 的英文全称。

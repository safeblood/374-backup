---
title: "Serverless Architecture"
aliases:
  - "Serverless 无服务器架构"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/ecosystem
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Cloud Native Ecosystem"
question_count: 1
---

# Serverless Architecture · Serverless 无服务器架构

> [!abstract] 一句话定义
> Serverless 让开发者无需管理底层服务器即可构建和运行应用与服务，由云厂商负责基础设施托管，并按实际用量而非预分配容量计费。

## 核心要点
- 云厂商负责服务器供给、操作系统维护、扩缩容和底层可用性等基础设施工作。
- 函数即服务（FaaS）是常见实现，也包含按请求或事件自动运行的托管服务。
- 计费通常基于调用次数、执行时长或实际资源消耗，闲置时成本可显著降低。
- 开发者仍需处理代码、依赖、超时、冷启动、权限和观测等应用层问题，“无服务器”不等于完全没有服务器。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 微服务、SOA 是应用拆分或架构风格，容器化是打包运行方式；它们本身不意味着免基础设施管理或按用量计费。
> - Serverless 与微服务可以组合，但不是同义词。
> - Serverless 不是没有服务器，而是服务器运维责任主要由云厂商承担。

## 知识图谱关联
- **相关概念**：[[FinOps]] — 按用量计费需要持续观测和优化云支出。
- **易混对比**：[[Containers vs Virtual Machines]] — 容器和虚拟机涉及不同资源抽象，不直接定义 Serverless 的托管计费模型。
- **相关概念**：[[Container Runtimes (runc, containerd, CRI-O)]] — 底层运行时与 Serverless 的应用托管模式属于不同层级。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 52|Exam 1 Q52]]：识别免底层基础设施管理并按用量计费的 Serverless 模式。

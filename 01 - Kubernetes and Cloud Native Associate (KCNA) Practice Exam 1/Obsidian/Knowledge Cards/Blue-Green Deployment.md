---
title: "Blue-Green Deployment"
aliases:
  - "蓝绿部署（Blue-Green Deployment）"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 1
---

# Blue-Green Deployment · 蓝绿部署（Blue-Green Deployment）

> [!abstract] 一句话定义
> 蓝绿部署通过并行维护旧版本与新版两套完整环境，在新版本验证后一次性切换流量，以实现接近零停机的发布和快速回切。

## 核心要点
- 通常 Blue 承载当前生产流量、Green 运行待发布版本；先在 Green 中完成独立验证，再把入口流量整体切到 Green。
- 若新版本出现严重问题，可将流量切回仍保留的 Blue，回滚路径清晰且通常无需重新发布。
- 核心机制是环境冗余和整体流量切换，而非按用户比例逐步灰度，也不是依赖应用运行时功能开关。
- 数据库结构变更、会话兼容和双环境数据一致性需要额外设计，蓝绿部署本身不会自动解决这些问题。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 自动扩缩容用于应对负载变化，不是蓝绿部署的定义特征。
> - Feature Flags 可在运行时开关功能，A/B Testing 用于比较功能效果，都不等同于双环境整体切换。
> - 蓝绿与金丝雀都支持渐进式风险控制，但金丝雀强调小流量逐步放大，蓝绿强调验证后的整体切换。

## 知识图谱关联
- **基础依赖**：[[Deployment]] — Kubernetes 工作负载可作为蓝绿环境的运行载体。
- **易混对比**：[[Canary Deployment]] — 金丝雀按小比例流量逐步验证，蓝绿通常整体切换。
- **相关概念**：[[Kubernetes Gateway API]] — 可配合网关与路由策略完成入口流量切换。
- **相关概念**：[[Site Reliability Engineering (SRE)]] — 通过指标验证发布并控制回滚风险。

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 19|Exam 3 Q19]]：识别零停机蓝绿部署中双环境验证后整体切换流量的特征。

---
title: "Canary Deployment"
aliases:
  - "金丝雀发布（Canary Deployment）"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 1
---

# Canary Deployment · 金丝雀发布（Canary Deployment）

> [!abstract] 一句话定义
> 金丝雀发布先让少量真实流量进入新版本，并依据错误率、延迟等指标逐步扩大比例，在控制爆炸半径的同时完成无停机升级。

## 核心要点
- 同时保留稳定版与 Canary 版本，通过流量分配把一小部分用户请求路由到新版本。
- 持续监控错误率、延迟、饱和度和业务指标；验证正常才逐步提高流量，异常则停止扩量或回退。
- 流量比例可通过 Service 路由、服务网格、Gateway API/Ingress 控制器或发布自动化工具实现，**不强制要求多个 Ingress Controller**。
- 目标是在最小化受影响用户范围的前提下尽早发现真实生产问题，而非向所有节点一次性并行全量更新。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 全集群重启或全量并行部署无法保留小范围验证能力。
> - A/B 测试侧重比较功能或用户体验，多 Ingress 也不是 Canary 的必要条件。
> - 蓝绿部署通常验证后整体切流量，Canary 则强调“小流量 + 指标驱动 + 逐步扩量”。

## 知识图谱关联
- **易混对比**：[[Blue-Green Deployment]] — 通过双环境整体切换而非持续小比例灰度。
- **相关概念**：[[Rolling Update and Rollback]] — Kubernetes 原生滚动更新并不自动提供按业务指标控制的金丝雀策略。
- **相关概念**：[[Service Mesh]] — 可提供细粒度流量切分、指标采集和自动回滚支撑。
- **相关概念**：[[Kubernetes Gateway API]] — 可参与南北向入口的流量路由。

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 20|Exam 4 Q20]]：识别成功金丝雀发布所需的少量流量验证与逐步扩量能力。

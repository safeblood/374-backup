---
title: "Site Reliability Engineering (SRE)"
aliases:
  - "站点可靠性工程（SRE）"
  - "站点可靠性工程与事件管理"
  - "Site Reliability Engineer (SRE) and SLIs/SLOs/SLAs"
  - "站点可靠性工程师（SRE）与服务等级管理"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 4
---

# Site Reliability Engineering (SRE) · 站点可靠性工程（SRE）

> [!abstract] 一句话定义
> SRE（Site Reliability Engineering，站点可靠性工程）以软件工程方法自动化运维，通过可靠性目标、监控和事件响应在系统稳定性与迭代速度之间取得平衡。

## 核心要点
- SRE 角色关注系统可靠性、可用性和快速恢复，通常负责创建并执行事件管理流程，以缩短检测、缓解和恢复时间。
- 通过实施并持续调优健康监控、阈值与告警规则，在异常演变为重大故障前通知和处置问题。
- 使用 SLI（实际测量指标）、SLO（期望可靠性目标）和 SLA（对服务承诺及违约后果的协议）定义并管理服务等级。
- 强调自动化、错误预算思维和持续改进，避免把全部时间投入重复手工运维。
- 与云工程师、架构师、开发者及产品经理协作，但网络拓扑设计、前端 UI 开发和市场调研不是其核心职责；FinOps 的成本治理也与 SRE 的可靠性目标不同。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - SRE 是 Site Reliability Engineering，不是 Systematic Review Engineering、Software Runtime Environment 或 Service Resource Engineering。
> - DevOps 工程师更偏交付流程协作，云架构师偏系统设计，系统管理员偏日常安装配置；SLI/SLO/SLA 体系管理是 SRE 的典型职责。
> - 事件管理与告警调优属于可靠性工作，但成本优化、商业需求和市场研究应分别由相应角色负责。

## 知识图谱关联
- **基础依赖**：[[Cloud Native Observability]] — 日志、指标和链路追踪为健康度量与事件定位提供数据。
- **相关概念**：[[Prometheus]] — 支撑 SLI 计算、告警和可靠性趋势观测。
- **相关概念**：[[Deployment Rollout Monitoring]] — 发布进度与失败反馈是变更风险控制的一部分。
- **易混对比**：[[FinOps]] — FinOps 聚焦云成本与财务 ROI，SRE 聚焦可靠性工程。

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 33|Exam 1 Q33]]：识别负责建立并执行事件管理流程的 SRE 角色。
- [[02 - KCNA Practice Exam 2#Question 56|Exam 2 Q56]]：考查 SRE 的全称及自动化、持续改进的学科定位。
- [[03 - KCNA Practice Exam 3#Question 53|Exam 3 Q53]]：识别 SRE 的健康监控与告警阈值调优职责。
- [[04 - KCNA Practice Exam 4#Question 56|Exam 4 Q56]]：识别负责 SLA、SLI 和 SLO 管理的 SRE 角色。

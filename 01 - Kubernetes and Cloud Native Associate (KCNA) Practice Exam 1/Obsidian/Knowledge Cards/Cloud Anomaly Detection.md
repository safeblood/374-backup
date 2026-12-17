---
title: "Cloud Anomaly Detection"
aliases:
  - "云异常检测（Cloud Anomaly Detection）"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/ecosystem
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Cloud Native Ecosystem"
question_count: 1
---

# Cloud Anomaly Detection · 云异常检测（Cloud Anomaly Detection）

> [!abstract] 一句话定义
> 云异常检测通过持续监控和分析云环境中的系统与活动数据识别异常行为模式，以同时辅助安全威胁发现和云成本异常治理。

## 核心要点
- 使用基线、规则或机器学习分析访问、资源、网络与费用等数据，识别偏离正常模式的活动。
- 异常既可能意味着账号盗用、异常数据外传或加密挖矿，也可能反映资源消耗突增、闲置浪费或错误配置。
- 检测结果可与告警、响应和成本优化联动，从单一监控数据走向安全与运营治理。
- 其价值在于识别“异常”，而不是简单设定资源分配方案或直接承诺降低成本。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Cloud Cost Reduction 只关注降本，Cloud Resource Allocation 只关注资源分配，Cloud Service Efficiency 只关注效率。
> - 只有异常检测能同时覆盖异常活动、安全威胁与成本优化这三个考点要素。
> - 异常检测不是无条件阻断所有异常，仍需结合误报分析和响应流程。

## 知识图谱关联
- **基础依赖**：[[Cloud Native Observability]] — 日志、指标和事件等遥测为异常分析提供输入。
- **相关概念**：[[FinOps]] — 异常费用和资源消耗可进入成本优化流程。
- **相关概念**：[[Falco]] — 代表运行时安全检测，与更广泛的云活动异常分析形成互补。
- **易混对比**：[[Kubernetes NetworkPolicy]] — 网络策略执行访问控制，不负责识别跨维度异常模式。

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 54|Exam 4 Q54]]：选择通过识别异常活动同时应对安全威胁与成本优化的方法。

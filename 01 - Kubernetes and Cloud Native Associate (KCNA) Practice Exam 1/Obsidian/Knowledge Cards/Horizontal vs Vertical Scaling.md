---
title: "Horizontal vs Vertical Scaling"
aliases:
  - "水平扩展与垂直扩展"
  - "Vertical Scaling vs Horizontal Scaling"
  - "垂直扩展与水平扩展"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/scheduling
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Scheduling"
question_count: 2
---

# Horizontal vs Vertical Scaling · 水平扩展与垂直扩展

> [!abstract] 一句话定义
> 水平扩展（Scale Out/In）通过增减实例（Pod 副本）数量分摊负载，垂直扩展（Scale Up/Down）通过提升单个实例的 CPU、内存规格增强单机承载能力。

## 核心要点
- **水平扩展（Horizontal Scaling / Scale Out/In）**：根据需求自动增加或减少应用实例（Pod/副本）的数量，将负载分摊到多个实例上，常与负载均衡配合。
- **垂直扩展（Vertical Scaling / Scale Up/Down）**：提升单个已有实例的计算资源规格（如增加 CPU 核数或内存容量），不改变实例数量。
- **概念边界**：负载均衡只负责将流量分发到多个实例，本身不改变实例数量；向集群添加 worker node 属于集群容量扩展；跨地域分发负载属于多区域部署（geo-distribution）；单机性能调优属于 Server optimisation。

| 维度 | 水平扩展（Horizontal） | 垂直扩展（Vertical） |
| --- | --- | --- |
| 调整对象 | 实例/副本数量 | 单个实例的 CPU/内存规格 |
| 动作 | Scale Out（增）/ Scale In（减） | Scale Up（升配）/ Scale Down（降配） |
| K8s 对应 | HPA、手动调整 replicas | VPA、修改 Pod resources |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **改单机规格 ≠ 水平扩展**：给单实例加 CPU/内存是垂直扩展。
> - **负载均衡 ≠ 扩缩容**：负载均衡分发流量，不增减实例数。
> - **加节点 ≠ 应用垂直扩展**：添加集群节点属于集群容量扩展，多地域部署属于 geo-distribution，均不同于对单个实例的垂直扩展。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Workload Controllers]] — Deployment、StatefulSet 等控制器维护副本数与 Pod 资源模板
- **相关概念**：[[Horizontal Pod Autoscaler (HPA)]] — 基于指标自动调整副本数的水平扩展实现
- **易混对比**：[[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]] — VPA 实现垂直扩展，Cluster Autoscaler 调整集群节点容量

## 相关题目（共 2 题）
- [[03 - KCNA Practice Exam 3#Question 5|Exam 3 Q5]]：根据需求自动增加或减少实例数量的过程称为水平扩展（Horizontal Scaling）。
- [[04 - KCNA Practice Exam 4#Question 7|Exam 4 Q7]]：垂直扩展是指提升单个已有实例的计算资源规格（如增加 CPU 核数或内存容量）。

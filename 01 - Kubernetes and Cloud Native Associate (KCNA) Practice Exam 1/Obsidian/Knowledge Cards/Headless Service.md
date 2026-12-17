---
title: "Headless Service"
aliases:
  - "Headless Service（无头服务）"
  - "无头服务（Headless Service）"
  - "无头服务"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 3
---

# Headless Service · Headless Service（无头服务）

> [!abstract] 一句话定义
> Headless Service 是将 `spec.clusterIP` 显式设置为 `None` 的特殊 Service，不分配集群虚拟 IP，而是通过 DNS 直接返回后端 Pod 的 IP 列表供客户端直连。

## 核心要点
- **创建方式**：将普通 Service 的 `spec.clusterIP` 字段显式设置为 `None`。
- **流量机制**：Kubernetes 不为其分配集群虚拟 IP，kube-proxy 也不建立虚拟 IP 负载均衡代理规则；控制面仍维护 EndpointSlice，DNS 查询直接返回匹配后端 Pod 的 IP 列表，由客户端直接发现和访问具体 Pod。
- **典型应用**：配合 StatefulSet 使用，为每个有状态 Pod 提供稳定、唯一且可预测的 DNS 名称（如 `<pod-name>.<headless-svc>.<namespace>.svc.cluster.local`），确保有状态实例在重建后仍拥有固定的网络标识。

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web-headless
spec:
  clusterIP: None
  selector:
    app: web
  ports:
    - port: 80
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **虚构概念**：`Stateless Service`、`Anonymous Service`、`Clusterless Service` 均非 Kubernetes 合法概念。
> - **配置误区**：将 Service 改为 `NodePort`、开启会话亲和性（`sessionAffinity: ClientIP`，用于将同一客户端请求固定到同一 Pod）或分配外部 IP，都不会取消 Service 的 `ClusterIP`，无法创建 Headless Service。
> - **职责混淆**：ConfigMap 存储配置；Ingress Controller 负责七层外部 HTTP 路由；HPA 负责副本自动扩缩容——为 StatefulSet Pod 提供稳定 DNS 命名的是 Headless Service。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Service]] — Headless Service 是 `clusterIP: None` 的 Service 特殊形态。
- **相关概念**：[[StatefulSet]] — 依赖 Headless Service 为有状态副本提供稳定、可预测的 DNS 标识。
- **相关概念**：[[Endpoints and EndpointSlice]] — 无头服务通过 EndpointSlice 维护后端 Pod IP 供 DNS 直接返回。
- **易混对比**：[[kube-proxy]] — 普通 Service 由 kube-proxy 做虚拟 IP 负载均衡转发，无头服务则绕过该代理。

## 相关题目（共 3 题）
- [[03 - KCNA Practice Exam 3#Question 8|Exam 3 Q8]]：考查没有分配 ClusterIP 的 Service 被称为 Headless Service（无头服务）。
- [[03 - KCNA Practice Exam 3#Question 52|Exam 3 Q52]]：考查为 StatefulSet 管理的 Pod 实现一致且可预测 DNS 命名应搭配 Headless Service。
- [[04 - KCNA Practice Exam 4#Question 14|Exam 4 Q14]]：考查将 ClusterIP Service 转换为无头服务的修改方式——将 `spec.clusterIP` 设为 `None`。

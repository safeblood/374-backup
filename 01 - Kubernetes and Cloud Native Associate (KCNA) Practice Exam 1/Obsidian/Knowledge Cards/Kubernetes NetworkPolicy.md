---
title: "Kubernetes NetworkPolicy"
aliases:
  - "Kubernetes 网络策略（NetworkPolicy）"
  - "NetworkPolicy and CNI"
  - "NetworkPolicy 网络策略与 CNI"
  - "NetworkPolicy"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 5
---

# Kubernetes NetworkPolicy · Kubernetes 网络策略（NetworkPolicy）

> [!abstract] 一句话定义
> NetworkPolicy 是 Kubernetes 中定义 Pod 级入站（Ingress）和出站（Egress）L3/L4 网络访问控制（防火墙规则）的 API 资源，由支持策略的 CNI 插件执行。

## 核心要点
- **核心作用**：按需控制并限制 Pod 之间以及 Pod 与外部之间的入站（`ingress`）和出站（`egress`）网络流量，为集群提供额外的网络隔离与安全层。
- **`policyTypes` 方向**：明确支持 `Ingress`（入站）和 `Egress`（出站）两个流量方向，方向以**被选中的 Pod** 为参照。
- **匹配维度**：通过 `podSelector`（选择本命名空间 Pod）、`namespaceSelector`（选择其他命名空间）、`ipBlock`（CIDR 网段，用于集群外或非 Pod IP）以及端口（`ports`）组合控制通信。
- **叠加语义（Additive）**：当多个 NetworkPolicy 作用于同一组 Pod 时，它们是**叠加（additive）而非互相覆盖**的——各策略允许的流量取并集，不会彼此冲突报错，也不会只取最宽松或最新的一条策略。
- **执行依赖**：Kubernetes API 仅负责定义和存储规则，具体的规则下发与执行由支持 NetworkPolicy 的 CNI 插件负责；CNI 提供基础连通性，NetworkPolicy 实施 L3/L4 访问控制。

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-web-ingress
spec:
  podSelector:
    matchLabels:
      app: web
  policyTypes: ["Ingress"]
  ingress:
    - from:
        - podSelector:
            matchLabels:
              role: frontend
      ports:
        - protocol: TCP
          port: 80
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **方向取值误区**：`policyTypes` 的合法值只有 `Ingress` 和 `Egress`；`http/https`（应用层协议）、`node/pod`（资源对象）或 `internal/external` 均不是合法方向值。
> - **叠加误区**：多条策略不是后者覆盖前者、不是只应用最宽松的一条，也不会引发冲突报错，而是允许规则的并集。
> - **职责混淆**：Service 负责稳定访问与负载均衡；Ingress/Gateway API 负责外部 L7 路由；HPA 负责基于指标的自动扩缩容；PDB 管自愿中断可用性；NetworkPolicy 不提供存储效率优化、负载均衡或 L7 加密，也不用于直接配置 CNI 插件参数或管理存储网络。

## 知识图谱关联
- **基础依赖**：[[Container Network Interface (CNI)]] — NetworkPolicy 的规则必须由支持策略的 CNI 插件下发执行。
- **基础依赖**：[[Kubernetes Labels and Selectors]] — 通过 `podSelector` 和 `namespaceSelector` 精确圈定策略作用的 Pod 与来源。
- **相关概念**：[[Kubernetes Namespaces]] — 配合 `namespaceSelector` 实现跨命名空间的网络隔离或放行。
- **易混对比**：[[Ingress]] — Ingress 处理外部 HTTP/HTTPS 七层路由，NetworkPolicy 处理 Pod 级 L3/L4 流量过滤。
- **安全协同**：[[Pod Security Admission (PSA) and PSS]] — PSA 约束 Pod 运行权限，NetworkPolicy 约束 Pod 网络通信。

## 相关题目（共 5 题）
- [[02 - KCNA Practice Exam 2#Question 40|Exam 2 Q40]]：考查专门用于在网络层控制 Pod 入站与出站流量的 API 资源是 NetworkPolicy。
- [[04 - KCNA Practice Exam 4#Question 39|Exam 4 Q39]]：考查实施 NetworkPolicy 的主要收益——为 Pod 间及内外部通信提供网络隔离与安全访问控制。
- [[04 - KCNA Practice Exam 4#Question 41|Exam 4 Q41]]：考查多条 NetworkPolicy 作用于同一组 Pod 时的行为——允许规则叠加（additive）取并集而非覆盖。
- [[03 - KCNA Practice Exam 3#Question 44|Exam 3 Q44]]：考查 NetworkPolicy `policyTypes` 字段明确支持的流量方向对——`Ingress` 与 `Egress`。
- [[03 - KCNA Practice Exam 3#Question 46|Exam 3 Q46]]：考查 CNI 与 NetworkPolicy 的关系——CNI 提供基础网络连通性并负责执行 NetworkPolicy 规则。

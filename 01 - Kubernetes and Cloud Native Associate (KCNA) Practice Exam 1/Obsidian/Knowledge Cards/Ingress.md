---
title: "Ingress"
aliases:
  - "Kubernetes Ingress 七层入口"
  - "Ingress API"
  - "Kubernetes Ingress"
  - "IngressClass"
  - "IngressClass 控制器绑定"
  - "Ingress 入口路由"
  - "Kubernetes 七层入口（Ingress）"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 5
---

# Ingress · Kubernetes Ingress 七层入口

> [!abstract] 一句话定义
> Ingress 是 Kubernetes 内置的七层（L7）流量入口资源，通过定义基于 Host/Path 的 HTTP/HTTPS 路由和 TLS 终止规则，将集群外部流量统一转发到内部多个 Service。

## 核心要点
- **统一入口**：Ingress 用于将集群外部的 HTTP 和 HTTPS 流量路由到集群内部的 Service，支持基于 URL 路径（`path`）、主机名（`host`）等多种规则的七层流量分发，使多个 Service 能通过单一外部入口暴露。
- **TLS 终止**：支持在入口处统一终止 TLS（`spec.tls` 引用 TLS Secret），卸载 HTTPS 证书加密开销，并支持多个后端服务共享证书。
- **控制器实现**：Ingress 本身只是路由规则的声明资源，需由集群中运行的 **Ingress Controller**（如 NGINX、Traefik）监听并实现；外部集群 DNS 记录需另行配置指向 Ingress 的外部地址。
- **`IngressClass` 绑定**：当集群运行多个 Ingress Controller 时，通过设置 Ingress 的 `spec.ingressClassName` 指向目标 `IngressClass`，对应控制器只处理声明了该类的 Ingress 资源。
- **对外暴露对比**：Services（ClusterIP/NodePort/LoadBalancer）和 Ingress 均可对外暴露应用；`ClusterIP` 仅集群内可达；`NodePort`/`LoadBalancer` 通常一对一暴露服务且无路径路由与共享 TLS 终止；Ingress 是内置 L7 统一入口，相比 Istio 等 Service Mesh 复杂度更低。

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: web-ingress
spec:
  ingressClassName: nginx
  tls:
    - hosts: ["api.example.com"]
      secretName: api-tls
  rules:
    - host: api.example.com
      http:
        paths:
          - path: /v1
            pathType: Prefix
            backend:
              service:
                name: backend-svc
                port:
                  number: 80
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **能力窄化误区**：Ingress 并非“只能按 URL 路径路由”，它同时支持基于主机名的路由和 TLS 终止。
> - **内外部混淆**：Ingress 面向集群外部 HTTP/HTTPS 入口；集群内部服务间通信使用 `ClusterIP` Service。
> - **控制器绑定误区**：`namespace` 标签不用于选择控制器；在后端 Service 上加注解无效（控制器监听的是 Ingress 而非 Service）；`nodeSelector` 只影响控制器 Pod 自身的调度位置；Ingress 不负责集群 DNS 自动注册。
> - **资源混淆**：跨节点 Pod 网络由 CNI 负责；Deployment/StatefulSet 管生命周期，PV 管存储，均不负责流量入口。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Service]] — Ingress 将外部 HTTP/HTTPS 请求按规则路由到后端 ClusterIP Service。
- **相关概念**：[[Kubernetes Secrets]] — Ingress 通过引用 `kubernetes.io/tls` 类型 Secret 实现 TLS 终止。
- **进阶演进**：[[Kubernetes Gateway API]] — Gateway API 通过 GatewayClass/Gateway/HTTPRoute 提供更标准化的角色分离与路由能力。
- **易混对比**：[[Kubernetes NetworkPolicy]] — Ingress 是北向七层入口，NetworkPolicy 是东西向 L3/L4 访问控制。
- **调试对比**：[[kubectl port-forward]] — 本地临时调试直连 Pod，而 Ingress 面向生产环境的共享外部入口。

## 相关题目（共 5 题）
- [[03 - KCNA Practice Exam 3#Question 55|Exam 3 Q55]]：考查 Ingress 的路由能力——将外部 HTTP/HTTPS 按主机名和路径路由到 Service，并支持 TLS 终止。
- [[01 - KCNA Practice Exam 1#Question 37|Exam 1 Q37]]：考查 Ingress API 的主要作用——定义七层路由规则，使多个 Service 能通过单一外部入口暴露。
- [[01 - KCNA Practice Exam 1#Question 35|Exam 1 Q35]]：考查多 Ingress Controller 场景下通过 `spec.ingressClassName` 指定处理该 Ingress 的控制器。
- [[02 - KCNA Practice Exam 2#Question 16|Exam 2 Q16]]：考查对外暴露应用的资源类型组合——Service（ClusterIP/NodePort/LoadBalancer）与 Ingress。
- [[02 - KCNA Practice Exam 2#Question 48|Exam 2 Q48]]：考查为独立 HTTP 服务提供集中访问、路径路由与共享 TLS 终止的资源是 Ingress。

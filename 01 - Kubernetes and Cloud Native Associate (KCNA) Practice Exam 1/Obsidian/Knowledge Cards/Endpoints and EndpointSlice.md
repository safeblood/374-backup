---
title: "Endpoints and EndpointSlice"
aliases:
  - "Endpoints 与 EndpointSlice"
  - "Service Endpoints"
  - "EndpointSlice"
  - "EndpointSlice 端点切片"
  - "Endpoints and Selector-less Services"
  - "手动创建 Endpoints 与无选择器 Service"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/networking
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Networking"
question_count: 4
---

# Endpoints and EndpointSlice · Endpoints 与 EndpointSlice

> [!abstract] 一句话定义
> Endpoints 与 EndpointSlice 是记录 Service 后端 Pod IP 和端口的控制面资源，在 Pod 扩缩容或重建时动态更新，是连接 Service 虚拟入口与实际工作负载 Pod 的桥梁。

## 核心要点
- **核心作用**：Endpoints 及其可扩展替代资源 EndpointSlice 记录并追踪匹配 Service `selector` 的后端 Pod 的 IP 地址和端口；当 Pod 扩缩容、重建或通过就绪探针时，控制面动态更新端点列表。
- **路由链路**：`Service selector -> EndpointSlice（Pod IP:Port） -> kube-proxy 节点规则 -> 实际 Pod`。EndpointSlice 中的 IP 直接指向运行应用的 **Pod**。
- **无选择器 Service（Selector-less Service）**：不带 `selector` 的 Service 不会自动创建 Endpoints；此时可手动创建同名 Endpoints，将流量指向外部数据库 IP、集群外服务或其他非 Pod 静态端点。

```yaml
apiVersion: discovery.k8s.io/v1
kind: EndpointSlice
metadata:
  name: my-svc-abc12
  labels:
    kubernetes.io/service-name: my-svc
addressType: IPv4
endpoints:
  - addresses: ["10.244.1.15"]
    conditions:
      ready: true
ports:
  - port: 8080
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **寻址单位误区**：Node 是 Pod 的宿主机；Deployment 只是管理 Pod 副本的抽象，本身没有接收 Service 流量的 IP；Container 位于 Pod 内部。Service 端点记录使用 **Pod 级 IP**，而非 Node、Deployment 或 Container 的独立寻址单位。
> - **手动 Endpoints 误区**：带 `selector` 的 Service 会自动维护 Endpoints 实现负载均衡，无需手动创建；手动 Endpoints 用于无选择器 Service 指向外部/非 Pod 地址，不能实现跨命名空间 Pod 自动发现，也与 NetworkPolicy 配置无关。
> - **资源职责混淆**：PV/PVC 管理存储容量；NetworkPolicy 定义网络策略；Ingress 配置外部入口的负载均衡与路由；ConfigMap/Secret 存配置与密钥；CronJob 调度定时任务；API Server URL 不是 Endpoints 资源。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Service]] — Service 依赖 Endpoints/EndpointSlice 将流量分发到匹配的后端 Pod。
- **相关概念**：[[kube-proxy]] — kube-proxy 监听 Service 与端点变化并生成流量转发规则。
- **相关概念**：[[Kubernetes Pod]] — EndpointSlice 中的 IP 地址指向具体的后端 Pod。
- **易混对比**：[[Kubernetes Service Discovery and CoreDNS]] — CoreDNS 将 Service 名解析为 ClusterIP，端点资源则维护 ClusterIP 背后的 Pod IP 列表。

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 25|Exam 1 Q25]]：考查 Endpoint 的主要用途——表示并记录 Service 后端 Pod 的 IP 地址与端口。
- [[01 - KCNA Practice Exam 1#Question 27|Exam 1 Q27]]：考查 Service Endpoints 的作用——追踪匹配 selector 的后端 Pod 并在其扩缩容或重建时动态更新。
- [[02 - KCNA Practice Exam 2#Question 14|Exam 2 Q14]]：考查手动创建 Endpoints 的场景——为不带 selector 的 Service 指向外部 IP 或非 Pod 端点。
- [[05 - KCNA Practice Exam 5#Question 24|Exam 5 Q24]]：考查 EndpointSlice 中 IP 地址指向的 Kubernetes 对象类型是 Pod，而非 Node、Deployment 或 Container。

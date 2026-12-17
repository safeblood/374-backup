---
title: "KCNA Knowledge Graph MOC"
aliases:
  - KCNA 知识图谱总索引
  - KCNA 知识卡片导航
tags:
  - kubernetes/kcna
  - moc
  - kcna/knowledge-card
created: 2026-12-17
---

# 🗺️ KCNA 知识图谱总索引（MOC）

[[00 - KCNA Practice Exams Index|← 返回试卷索引]] · [[KCNA Knowledge Graph.canvas|📊 打开 Canvas 可视化图谱]]

> [!abstract] 图谱概览
> 本知识图谱基于 **5 套 KCNA 模拟试卷（320 道题）** 跨卷去重整合而成，共包含 **115 张原子知识卡片**，覆盖全部 **320 道题目**。
> 每张卡片包含：一句话定义、核心要点、易错辨析（避坑指南）、知识图谱关联与相关题目回链。

## 知识领域架构图

```mermaid
graph LR
    subgraph D1["K8s Fundamentals (44%)"]
        C1["Containerization · 容器化"] --> C2["Core Concepts · 核心概念"]
        C2 --> C3["Scheduling · 调度"]
        C2 --> C4["Administration · 运维管理"]
    end
    subgraph D2["Container Orchestration (28%)"]
        C2 --> N1["K8s Networking · 网络"]
        C2 --> N2["K8s Storage · 存储"]
        C2 --> N3["K8s Security · 安全"]
    end
    subgraph D3["Cloud Native App Delivery (16%)"]
        C2 --> A1["App Delivery · 应用交付"]
    end
    subgraph D4["Cloud Native Architecture (12%)"]
        C2 --> E1["Cloud Native Ecosystem · 生态"]
        C2 --> O1["Observability · 可观测性"]
    end
```

## 高频考点 Top 15（按跨卷考查题数排序）

| 排名 | 知识卡片 | 子主题 | 考查题数 |
| :---: | :--- | :--- | :---: |
| 1 | [[Pod Security Admission (PSA) and PSS\|Pod 安全准入（PSA）与 Pod 安全标准（PSS）]] | K8s Security | 11 |
| 2 | [[Kubernetes Service\|Kubernetes Service 与服务发现]] | K8s Networking | 10 |
| 3 | [[Kubernetes Cluster Architecture\|Kubernetes 集群架构（控制平面与节点）]] | Core Concepts | 8 |
| 4 | [[Node Selection and Node Affinity\|节点选择与节点亲和性]] | Scheduling | 8 |
| 5 | [[Kubernetes Labels and Selectors\|Kubernetes 标签（Labels）与选择器（Selectors）]] | Core Concepts | 7 |
| 6 | [[Kubernetes Pod\|Kubernetes Pod]] | Core Concepts | 7 |
| 7 | [[Kubernetes Secrets\|Kubernetes Secret 敏感信息管理]] | K8s Security | 7 |
| 8 | [[Argo CD ApplicationSet\|Argo CD ApplicationSet]] | App Delivery | 6 |
| 9 | [[CNCF Community Roles and Governance\|CNCF 社区角色与治理]] | Cloud Native Ecosystem | 6 |
| 10 | [[Container Runtime Interface (CRI)\|容器运行时接口（CRI）]] | Containerization | 6 |
| 11 | [[Kubernetes Gateway API\|Kubernetes Gateway API]] | K8s Networking | 6 |
| 12 | [[Service Mesh\|Service Mesh 服务网格]] | K8s Networking | 6 |
| 13 | [[kubelet\|kubelet 节点代理]] | Core Concepts | 6 |
| 14 | [[ConfigMap\|ConfigMap 配置字典]] | Administration | 5 |
| 15 | [[DaemonSet\|DaemonSet 守护进程集]] | Core Concepts | 5 |

## 全部知识卡片（按考纲子主题分类）

### K8s Fundamentals · Containerization（11 张卡片 / 22 题）

`#容器化` · 所属领域占比 44%

| 知识卡片 | 题数 |
| :--- | :---: |
| [[Container Runtime Interface (CRI)\|容器运行时接口（CRI）]] | 6 |
| [[Container Runtimes (runc, containerd, CRI-O)\|容器运行时：runc、containerd 与 CRI-O]] | 3 |
| [[Dockerfile\|Dockerfile 镜像构建]] | 2 |
| [[Kubernetes Security Context\|Kubernetes 安全上下文（SecurityContext）]] | 2 |
| [[Linux cgroups vs Namespaces\|Linux cgroups 与 Namespaces 隔离机制]] | 2 |
| [[Open Container Initiative (OCI)\|开放容器倡议（OCI）]] | 2 |
| [[Cloud Controller Manager (CCM)\|云控制器管理器（CCM）]] | 1 |
| [[Containers vs Virtual Machines\|容器与虚拟机架构对比]] | 1 |
| [[Docker Multistage Builds\|Docker 多阶段构建与镜像瘦身]] | 1 |
| [[Sandboxed Container Runtimes (Kata Containers and gVisor)\|沙箱容器运行时（Kata Containers 与 gVisor）]] | 1 |
| [[Secure Container Image Building\|安全的容器镜像构建实践]] | 1 |

### K8s Fundamentals · Core Concepts（25 张卡片 / 88 题）

`#核心概念` · 所属领域占比 44%

| 知识卡片 | 题数 |
| :--- | :---: |
| [[Kubernetes Cluster Architecture\|Kubernetes 集群架构（控制平面与节点）]] | 8 |
| [[Kubernetes Labels and Selectors\|Kubernetes 标签（Labels）与选择器（Selectors）]] | 7 |
| [[Kubernetes Pod\|Kubernetes Pod]] | 7 |
| [[kubelet\|kubelet 节点代理]] | 6 |
| [[DaemonSet\|DaemonSet 守护进程集]] | 5 |
| [[Deployment\|Deployment 与 ReplicaSet]] | 5 |
| [[Pod Disruption Budget (PDB)\|Pod 中断预算（PDB）]] | 5 |
| [[Pod Failure Troubleshooting\|Pod 常见故障排查]] | 5 |
| [[StatefulSet\|StatefulSet 有状态副本集]] | 5 |
| [[Kubernetes REST API and Manifests\|Kubernetes REST API 与 YAML 清单]] | 4 |
| [[ResourceQuota\|ResourceQuota 命名空间资源配额]] | 4 |
| [[etcd\|etcd 分布式键值存储]] | 4 |
| [[Pod Health Probes\|容器健康检查探针（Probes）]] | 3 |
| [[Rolling Update and Rollback\|Deployment 滚动更新与回滚]] | 3 |
| [[kube-controller-manager\|kube-controller-manager 控制器管理器]] | 3 |
| [[CronJob and Job\|CronJob 与 Job 控制器]] | 2 |
| [[Init Container\|Init Container（初始化容器）]] | 2 |
| [[Kubernetes API Server\|Kubernetes API Server]] | 2 |
| [[Kubernetes Workload Controllers\|Kubernetes 工作负载控制器概览]] | 2 |
| [[CustomResourceDefinition (CRD)\|自定义资源定义（CRD）与 API 扩展]] | 1 |
| [[Immutable ConfigMaps and Secrets\|不可变 ConfigMap 与 Secret]] | 1 |
| [[Kubernetes Garbage Collection\|Kubernetes 垃圾回收]] | 1 |
| [[Kubernetes Namespaces\|Kubernetes 命名空间（Namespaces）]] | 1 |
| [[LimitRange\|LimitRange 资源限制范围]] | 1 |
| [[Traditional CI-CD Pipeline\|传统 CI/CD 流水线阶段]] | 1 |

### K8s Fundamentals · Scheduling（6 张卡片 / 20 题）

`#调度` · 所属领域占比 44%

| 知识卡片 | 题数 |
| :--- | :---: |
| [[Node Selection and Node Affinity\|节点选择与节点亲和性]] | 8 |
| [[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)\|Kubernetes 自动伸缩体系（HPA/VPA/CA/KEDA）]] | 4 |
| [[Horizontal Pod Autoscaler (HPA)\|HorizontalPodAutoscaler（HPA）]] | 3 |
| [[Horizontal vs Vertical Scaling\|水平扩展与垂直扩展]] | 2 |
| [[Node Cordoning and Draining\|节点封锁与排空（cordon / drain）]] | 2 |
| [[kube-scheduler\|kube-scheduler 调度器]] | 1 |

### Container Orchestration · K8s Networking（14 张卡片 / 51 题）

`#网络` · 所属领域占比 28%

| 知识卡片 | 题数 |
| :--- | :---: |
| [[Kubernetes Service\|Kubernetes Service 与服务发现]] | 10 |
| [[Kubernetes Gateway API\|Kubernetes Gateway API]] | 6 |
| [[Service Mesh\|Service Mesh 服务网格]] | 6 |
| [[Ingress\|Kubernetes Ingress 七层入口]] | 5 |
| [[Kubernetes NetworkPolicy\|Kubernetes 网络策略（NetworkPolicy）]] | 5 |
| [[Endpoints and EndpointSlice\|Endpoints 与 EndpointSlice]] | 4 |
| [[Kubernetes Service Discovery and CoreDNS\|Kubernetes 服务发现与 CoreDNS]] | 4 |
| [[Headless Service\|Headless Service（无头服务）]] | 3 |
| [[Container Network Interface (CNI)\|容器网络接口（CNI）]] | 2 |
| [[Sidecar Pattern\|Sidecar 模式（边车容器）]] | 2 |
| [[Pod-to-Pod Networking\|Pod 间网络通信]] | 1 |
| [[Service Mesh Interface (SMI)\|Service Mesh Interface（SMI）]] | 1 |
| [[kube-proxy\|kube-proxy 网络代理]] | 1 |
| [[kubectl port-forward\|kubectl port-forward 端口转发]] | 1 |

### Container Orchestration · K8s Storage（5 张卡片 / 13 题）

`#存储` · 所属领域占比 28%

| 知识卡片 | 题数 |
| :--- | :---: |
| [[PersistentVolume and PersistentVolumeClaim\|持久卷（PV）与持久卷声明（PVC）]] | 4 |
| [[Container Storage Interface (CSI)\|容器存储接口（CSI）]] | 3 |
| [[Ceph Unified Storage\|Ceph 统一分布式存储]] | 2 |
| [[Ephemeral Storage\|临时存储（Ephemeral Storage）]] | 2 |
| [[Rook Storage Orchestrator\|Rook 云原生存储编排器]] | 2 |

### Container Orchestration · K8s Security（11 张卡片 / 37 题）

`#安全` · 所属领域占比 28%

| 知识卡片 | 题数 |
| :--- | :---: |
| [[Pod Security Admission (PSA) and PSS\|Pod 安全准入（PSA）与 Pod 安全标准（PSS）]] | 11 |
| [[Kubernetes Secrets\|Kubernetes Secret 敏感信息管理]] | 7 |
| [[Kubernetes RBAC\|Kubernetes 基于角色的访问控制（RBAC）]] | 5 |
| [[OpenID Connect (OIDC)\|OpenID Connect（OIDC）身份认证]] | 4 |
| [[Kubernetes ServiceAccounts\|Kubernetes 服务账户（ServiceAccount）]] | 3 |
| [[Open Policy Agent (OPA)\|开放策略代理（OPA）]] | 2 |
| [[Cloud Native Security 4C's Framework\|云原生安全 4C 框架]] | 1 |
| [[Falco\|Falco 运行时安全监控]] | 1 |
| [[Kubescape Security Posture Assessment\|Kubescape 集群安全态势评估]] | 1 |
| [[Software Bill of Materials (SBOM)\|软件物料清单（SBOM）]] | 1 |
| [[cert-manager\|cert-manager TLS 证书自动化]] | 1 |

### K8s Fundamentals · Administration（9 张卡片 / 25 题）

`#运维管理` · 所属领域占比 44%

| 知识卡片 | 题数 |
| :--- | :---: |
| [[ConfigMap\|ConfigMap 配置字典]] | 5 |
| [[kubectl Basics and Inspection\|kubectl 基础命令与集群巡检]] | 5 |
| [[kubectl exec\|kubectl exec 容器内命令执行]] | 4 |
| [[Kubernetes Cluster Scalability Limits\|Kubernetes 集群规模上限]] | 3 |
| [[kubectl logs\|kubectl logs 日志查看]] | 3 |
| [[kubectl apply\|kubectl apply 声明式配置管理]] | 2 |
| [[Kubernetes Annotations\|Kubernetes 注解（Annotations）]] | 1 |
| [[Metrics Server (metrics.k8s.io)\|Metrics Server 与指标 API]] | 1 |
| [[kubectl explain\|kubectl explain 资源字段文档查询]] | 1 |

### Cloud Native App Delivery · App Delivery（12 张卡片 / 28 题）

`#应用交付` · 所属领域占比 16%

| 知识卡片 | 题数 |
| :--- | :---: |
| [[Argo CD ApplicationSet\|Argo CD ApplicationSet]] | 6 |
| [[Helm\|Helm Kubernetes 包管理器]] | 5 |
| [[GitOps\|GitOps 声明式交付]] | 4 |
| [[Site Reliability Engineering (SRE)\|站点可靠性工程（SRE）]] | 4 |
| [[CI-CD Pipelines and Jenkins\|CI/CD 流水线与 Jenkins]] | 2 |
| [[Argo Workflows\|Argo Workflows]] | 1 |
| [[Blue-Green Deployment\|蓝绿部署（Blue-Green Deployment）]] | 1 |
| [[Canary Deployment\|金丝雀发布（Canary Deployment）]] | 1 |
| [[Continuous Integration (CI)\|持续集成（CI）]] | 1 |
| [[Flux and GitOps Toolkit\|Flux 与 GitOps Toolkit]] | 1 |
| [[Infrastructure as Code (IaC)\|基础设施即代码（IaC）]] | 1 |
| [[Kustomize\|Kustomize 多环境配置管理]] | 1 |

### Cloud Native Architecture · Cloud Native Ecosystem（14 张卡片 / 23 题）

`#云原生生态` · 所属领域占比 12%

| 知识卡片 | 题数 |
| :--- | :---: |
| [[CNCF Community Roles and Governance\|CNCF 社区角色与治理]] | 6 |
| [[Cloud Native Computing Foundation (CNCF)\|云原生计算基金会（CNCF）]] | 4 |
| [[Envoy Proxy\|Envoy 高性能代理]] | 2 |
| [[Cloud Anomaly Detection\|云异常检测（Cloud Anomaly Detection）]] | 1 |
| [[Cloud Native Architecture Pillars\|云原生架构四大支柱]] | 1 |
| [[Cloud Native Community Collaboration\|云原生社区协作与交流]] | 1 |
| [[CloudEvents Specification\|CloudEvents 事件规范]] | 1 |
| [[FinOps\|云成本运营（FinOps）]] | 1 |
| [[Kubernetes Community Days (KCD)\|Kubernetes 社区日（KCD）]] | 1 |
| [[Lightweight Kubernetes Distributions (k3s)\|轻量级 Kubernetes 发行版（k3s）]] | 1 |
| [[Microservices Resiliency\|微服务云原生架构的韧性（Resiliency）]] | 1 |
| [[Platform Engineers\|平台工程师（Platform Engineers）]] | 1 |
| [[Semantic Versioning\|语义化版本（SemVer）]] | 1 |
| [[Serverless Architecture\|Serverless 无服务器架构]] | 1 |

### Cloud Native Architecture · Observability（8 张卡片 / 13 题）

`#可观测性` · 所属领域占比 12%

| 知识卡片 | 题数 |
| :--- | :---: |
| [[Prometheus Metric Types\|Prometheus 指标类型]] | 3 |
| [[Cloud Native Observability\|云原生可观测性三大支柱]] | 2 |
| [[Distributed Tracing\|分布式链路追踪与 OpenTelemetry]] | 2 |
| [[Prometheus\|Prometheus 监控告警系统]] | 2 |
| [[Deployment Rollout Monitoring\|Deployment 滚动发布进度监控]] | 1 |
| [[Grafana\|Grafana 可视化平台]] | 1 |
| [[Kubernetes Cost Monitoring (KubeCost)\|Kubernetes 成本监控（KubeCost）]] | 1 |
| [[kube-state-metrics\|kube-state-metrics 集群状态指标]] | 1 |

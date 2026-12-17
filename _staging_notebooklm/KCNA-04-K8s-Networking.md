# KCNA · K8s Networking（K8s 网络）

> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。
> 本域包含 14 张原子知识卡片、45 道真题（含全部 4 个选项的逐项解析）。

## 第一部分：原子知识卡片

### Kubernetes Service

# Kubernetes Service · Kubernetes Service 与服务发现

> [!abstract] 一句话定义
> Kubernetes Service 是一层稳定的网络抽象，通过标签选择器将流量负载均衡到一组动态变化的 Pod 上，并为集群内外提供固定的访问入口与服务发现能力。

## 核心要点
- **稳定入口与负载均衡**：Pod 的 IP 随重建、扩缩容和重调度动态变化，Service 通过 `spec.selector` 关联一组健康 Pod，为其提供稳定的虚拟 IP（`ClusterIP`）和 DNS 名称，调用方无需追踪底层 Pod 的变化。
- **服务发现与 `kubectl expose`**：服务发现（Service Discovery）指服务之间能够在网络中相互定位并通信的机制；对现有 Pod、Deployment 或 ReplicaSet 执行 `kubectl expose` 创建的资源就是 Service，从而为指定端口建立网络入口和负载均衡。
- **四种标准 Service 类型**：

  | 类型 | 作用范围与核心特点 |
  |---|---|
  | `ClusterIP`（默认） | 分配仅集群内部可达的虚拟 IP，供集群内服务通信；不开放节点静态端口，也不直接配置外部云负载均衡器。 |
  | `NodePort` | 在 `ClusterIP` 基础上扩展：保留内部虚拟 IP 供集群内发现，同时在每个节点开放固定静态端口，通过 `<NodeIP>:<固定端口>` 将外部流量转发至后端 Pod；不会自动配置云负载均衡器。 |
  | `LoadBalancer` | 进一步集成云厂商 API，自动配置外部负载均衡器，将外部流量路由到节点端口。 |
  | `ExternalName` | 通过 DNS `CNAME` 记录将 Service 名称映射到外部 DNS 名称；不使用选择器，也不分配集群虚拟 IP。 |

- **无头服务补充**：将 `spec.clusterIP` 设置为 `None` 可创建 Headless Service，不分配虚拟 IP，DNS 直接返回后端 Pod IP 列表，常与 StatefulSet 配合。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **职责混淆**：Service 只提供稳定网络入口与负载均衡，不负责 Pod 故障自愈重启；Deployment/ReplicaSet 管理版本发布与副本扩缩容；CronJob 调度定时任务；PV 管理持久化存储；kube-scheduler 负责 Pod 放置；node controller 负责节点组件健康检查；cert-manager/kubelet 负责 TLS 证书相关生命周期。
> - **虚构类型名**：`NodeLink`、`InternalName`、`DataBalancer`、`ClusterNode` 均不是合法的 Kubernetes Service 类型。
> - **NodePort 误区**：NodePort 仍然分配 `ClusterIP`，并非直接使用 Pod 物理 IP 对外路由，也不会自动创建云负载均衡器。
> - **ClusterIP 误区**：`ClusterIP` 不自动暴露静态节点端口，也不直接配置外部云 LB；`ExternalName` 仅返回外部 DNS 的 CNAME，不分配集群虚拟 IP。
> - **expose 命令混淆**：`kubectl expose` 创建的是 Service，而不是 Deployment、Ingress、ConfigMap 或 ReplicaSet。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Service 通过 Label Selector 将流量路由到后端健康 Pod。
- **相关概念**：[[Endpoints and EndpointSlice]] — 记录并维护 Service 匹配到的后端 Pod IP 与端口列表。
- **相关概念**：[[Kubernetes Service Discovery and CoreDNS]] — 将 Service 名称解析为 ClusterIP 实现集群内服务发现。
- **易混对比**：[[Headless Service]] — 不分配 ClusterIP，直接通过 DNS 暴露单个 Pod 地址。
- **进阶关联**：[[Ingress]] — 在 Service 之上提供七层 HTTP/HTTPS 统一入口与路由。
- **进阶关联**：[[Cloud Controller Manager (CCM)]] — 云厂商实现中负责为 `LoadBalancer` 类型 Service 创建外部负载均衡器。

## 相关题目（共 10 题）
- [[02 - KCNA Practice Exam 2#Question 12|Exam 2 Q12]]：考查 Service 的核心定位——为动态变化的一组 Pod 提供稳定的网络访问入口与负载均衡。
- [[02 - KCNA Practice Exam 2#Question 18|Exam 2 Q18]]：考查 Kubernetes 四种主要 Service 类型（ClusterIP、NodePort、LoadBalancer、ExternalName）的辨识。
- [[02 - KCNA Practice Exam 2#Question 60|Exam 2 Q60]]：考查负载均衡的本质——将传入请求分发到后端健康的 Pod，而非负责容器重启自愈。
- [[03 - KCNA Practice Exam 3#Question 2|Exam 3 Q2]]：考查 Service 独有的核心能力，即为动态 Pod 组提供稳定的虚拟 IP 与 DNS 服务发现。
- [[03 - KCNA Practice Exam 3#Question 4|Exam 3 Q4]]：考查 Kubernetes 中 Service 类型的数量（四种）及其分类。
- [[03 - KCNA Practice Exam 3#Question 6|Exam 3 Q6]]：考查 NodePort 在 ClusterIP 基础上的扩展能力，即通过各节点固定端口接收外部流量并保留内部虚拟 IP。
- [[04 - KCNA Practice Exam 4#Question 10|Exam 4 Q10]]：考查服务发现（Service Discovery）的定义，即借助稳定 IP 与 DNS 定位后端服务而无需关心 Pod 动态变化。
- [[04 - KCNA Practice Exam 4#Question 12|Exam 4 Q12]]：考查负责将一组运行中 Pod 暴露为网络服务的组件是 Service。
- [[04 - KCNA Practice Exam 4#Question 16|Exam 4 Q16]]：考查执行 `kubectl expose` 命令时创建的 Kubernetes 资源是 Service。
- [[05 - KCNA Practice Exam 5#Question 22|Exam 5 Q22]]：考查默认 ClusterIP 类型 Service 的特征——分配仅集群内部可访问的虚拟 IP。

### Kubernetes Gateway API

# Kubernetes Gateway API · Kubernetes Gateway API

> [!abstract] 一句话定义
> Kubernetes Gateway API 是 SIG-Network 推出的新一代标准化 L4/L7 流量管理 API，通过面向角色的资源模型实现基础设施与应用路由的职责分离，是 Ingress 的演进方向。

## 核心要点
- **标准化框架**：为进入 Kubernetes Service 的流量提供标准化的 L4（TCP/UDP）和 L7（HTTP/gRPC/TLS）路由、负载均衡和 TLS 终止配置，并允许厂商通过自定义资源与策略扩展（如 WAF 集成）。
- **四大核心资源分工**：
  - `GatewayClass`：定义网关的类别/控制器实现（集群级，由平台团队管理）。
  - `Gateway`：配置具体的网关基础设施、地址与监听器（Listeners，绑定端口/协议/TLS）。
  - `HTTPRoute`：定义基于 `host`、`path`、`header` 等条件的应用路由规则，将匹配请求转发到后端 Service。
  - `ReferenceGrant`：显式授权跨命名空间的对象引用（如允许某命名空间的 Route 引用另一命名空间的资源）。
- **关注点分离（Separation of Concerns）**：采用面向角色的资源模型——基础设施/平台团队负责管理 `GatewayClass` 和 `Gateway`（跨集群网关绑定与监听器），应用团队独立声明 `HTTPRoute` 等路由规则，使多个团队能更安全地共享同一数据平面。
- **相比 Ingress 的优势**：摆脱厂商特定注解的混杂配置；原生支持 HTTPRoute 按权重流量拆分（便于蓝绿/金丝雀部署）和可扩展策略挂载（如 WAF）；避免为每个命名空间单独创建 LoadBalancer 类型 Service 带来的高成本与治理缺失。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **资源职责混淆**：`HTTPRoute` 负责路由匹配与后端转发，`Gateway` 负责监听器与基础设施入口，`GatewayClass` 对应控制器实现，`ReferenceGrant` 负责跨命名空间引用授权，四者不可混为一谈。
> - **非独有优势**：给传统 Ingress 加注解、使用 RBAC 或通过普通 Service 暴露应用，都不是 Gateway API 独有的架构优势。
> - **能力边界**：基于指标的扩缩容由 HPA 负责；mTLS 加密主要由服务网格或相关安全机制实现（NetworkPolicy 本身不提供加密）；内部 DNS 由 CoreDNS 负责；NetworkPolicy 只管 Pod 间 L3/L4 流量，不管理 L4/L7 网关。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Service]] — HTTPRoute 等路由规则最终引用后端 Service 转发流量。
- **易混对比**：[[Ingress]] — Gateway API 以角色分离和显式资源模型取代 Ingress 的注解式厂商扩展。
- **相关概念**：[[CustomResourceDefinition (CRD)]] — Gateway API 通过 CRD 与控制器在集群中扩展实现。
- **发布协同**：[[Canary Deployment]] — HTTPRoute 原生流量权重拆分可直接支撑金丝雀/蓝绿发布。
- **易混对比**：[[Kubernetes NetworkPolicy]] — NetworkPolicy 管 Pod 间 L3/L4 防火墙，Gateway API 管入口 L4/L7 流量路由。

## 相关题目（共 6 题）
- [[01 - KCNA Practice Exam 1#Question 44|Exam 1 Q44]]：考查标准化 L4/L7 流量管理（含负载均衡与 TLS）并支持厂商扩展的 API 是 Gateway API。
- [[02 - KCNA Practice Exam 2#Question 38|Exam 2 Q38]]：考查 Gateway API 相比标准 Ingress 的优势——原生 HTTPRoute 流量拆分与可扩展策略挂载（如 WAF 集成）。
- [[02 - KCNA Practice Exam 2#Question 42|Exam 2 Q42]]：考查 HTTPRoute 资源的角色——定义基于主机、路径、请求头的路由规则并转发到后端服务。
- [[02 - KCNA Practice Exam 2#Question 59|Exam 2 Q59]]：考查多集群/多团队环境下 Gateway API 如何实现平台团队管基础设施绑定、开发者声明路由规则。
- [[04 - KCNA Practice Exam 4#Question 58|Exam 4 Q58]]：考查从 Ingress 迁移到 Gateway API 的核心收益——面向角色的职责分离与更安全的多租户流量管理。
- [[05 - KCNA Practice Exam 5#Question 59|Exam 5 Q59]]：考查 Gateway API 在集群中的主要功能——标准化控制进入 Service 的请求路由与流量管理。

### Service Mesh

# Service Mesh · Service Mesh 服务网格

> [!abstract] 一句话定义
> Service Mesh（服务网格）是专门处理微服务间东西向通信的基础设施层，通过数据平面代理与控制平面协同，为应用透明提供流量管理、安全和可观测性能力。

## 核心要点
- **核心职责**：管理服务间通信（service-to-service communication），无需修改业务代码即可实现负载均衡、服务发现、流量控制、mTLS 加密和遥测采集，侧重集群内**东西向流量**。
- **架构分层**：
  - **数据平面（Data Plane）**：以 Sidecar 形式注入 Pod 的代理（事实标准为 **Envoy Proxy**），拦截并处理出入站流量，执行负载均衡、流量路由、安全与遥测采集。
  - **控制平面（Control Plane）**：统一管理和下发配置、证书与策略，决定数据平面代理的行为。
- **主流实现对比**：
  - **Istio**：面向微服务的综合性服务网格，提供重试、熔断、故障注入等高级流量管理，以及 mTLS、认证策略等安全功能；构建在 Kubernetes 等容器编排平台之上，关注运行时服务间通信而非容器生命周期或 CI/CD。
  - **Linkerd**：专为 Kubernetes 设计的服务网格实现，以轻量、简单和易用著称。
  - **Cilium**：更侧重基于 eBPF 的网络与安全（亦可提供服务网格能力）。
- **代理选型对比**：Envoy 是服务网格数据平面主流标准；HAProxy 偏传统负载均衡；NGINX 偏 Web 服务器/反向代理；Traefik 偏动态反向代理与 Ingress 控制器。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **职责混淆**：持久化存储由存储方案负责；批处理任务由 Kubernetes Job/CronJob 负责；监控与日志只是网格附加的可观测性能力而非核心定义；容器生命周期编排和 CI/CD 也不属于 Istio 的主要技术分类。
> - **组件混淆**：Pod/Node、Deployment/ReplicaSet 属于 Kubernetes 基础资源，ConfigMap/Secret 是通用配置资源，均非服务网格自身的架构分层组件。
> - **工具分类混淆**：Traefik（HTTP 反向代理/负载均衡）、MetalLB（裸金属集群负载均衡）、Weave Net（Pod 网络 fabric）、Helm（包管理器）、Kubernetes Dashboard（Web 管理界面）、Knative（Serverless 平台）均不等同于完整服务网格。

## 知识图谱关联
- **基础依赖**：[[Sidecar Pattern]] — 服务网格通过向 Pod 注入 Sidecar 代理容器透明接管出入站流量。
- **相关概念**：[[Envoy Proxy]] — 服务网格数据平面代理的事实标准（如 Istio 使用 Envoy）。
- **相关概念**：[[Distributed Tracing]] — 网格代理自动采集调用链遥测数据，支撑分布式追踪与可观测性。
- **易混对比**：[[Ingress]] — Ingress 处理集群北向入口流量，服务网格主要治理集群内东西向微服务通信。
- **进阶标准**：[[Service Mesh Interface (SMI)]] — 为不同服务网格实现定义统一的交互接口规范。

## 相关题目（共 6 题）
- [[01 - KCNA Practice Exam 1#Question 45|Exam 1 Q45]]：考查服务网格的核心特性——管理服务间网络流量并提供负载均衡、服务发现、加密与流量控制。
- [[02 - KCNA Practice Exam 2#Question 64|Exam 2 Q64]]：考查服务网格中常用于透明接管入站和出站流量的数据平面代理项目是 Envoy Proxy。
- [[03 - KCNA Practice Exam 3#Question 63|Exam 3 Q63]]：考查专为 Kubernetes 设计且以轻量易用著称的服务网格实现是 Linkerd。
- [[04 - KCNA Practice Exam 4#Question 50|Exam 4 Q50]]：考查服务网格实现的常见组件——数据平面（代理）与控制平面（配置管理）。
- [[05 - KCNA Practice Exam 5#Question 16|Exam 5 Q16]]：考查用于控制、保护和观测微服务交互并提供高级流量管理的综合工具是 Istio。
- [[05 - KCNA Practice Exam 5#Question 28|Exam 5 Q28]]：考查云原生微服务工具分类中 Istio 的主要定位——服务网格（运行时服务间通信治理）。

### Ingress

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

### Kubernetes NetworkPolicy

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

### Endpoints and EndpointSlice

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

### Kubernetes Service Discovery and CoreDNS

# Kubernetes Service Discovery and CoreDNS · Kubernetes 服务发现与 CoreDNS

> [!abstract] 一句话定义
> Kubernetes 服务发现主要通过 DNS（默认由 CoreDNS 提供）和 Pod 环境变量实现，使集群内应用能够通过稳定的 Service 名称定位并访问后端服务。

## 核心要点
- **两种主要发现模式**：集群内主要服务发现方式是 **DNS**（推荐，动态且支持跨命名空间）和**环境变量**（如 `<SVC_NAME>_SERVICE_HOST` / `<SVC_NAME>_SERVICE_PORT`，仅在 Service 先于 Pod 创建时注入）。
- **CoreDNS 定位**：CoreDNS 是默认的集群 DNS 实现，负责将 Service 名称解析到其虚拟 IP（ClusterIP）；对于 Headless Service，则直接返回后端 Pod 的 IP 列表。
- **DNS 命名规则**：默认情况下，Service 的完整 DNS 名称形如 `<service-name>.<namespace>.svc.cluster.local`，并映射到 Service 的 `ClusterIP`。
- **命名空间与短名称**：同一命名空间内可借助 DNS search path 使用较短名称（如 `service-name` 或 `service-name:port`）；跨命名空间通常需要包含命名空间的名称（如 `service-name.namespace`）。
- **DNS 排障第一步**：排查 Pod 调用内部服务报 `temporary failure in name resolution` 时，首选从故障 Pod 视角验证端到端 DNS 解析——使用 `kubectl exec` 进入故障 Pod 或启动临时 debug Pod，执行 `dig` 或 `nslookup` 查询目标服务名，直接检验 `resolv.conf`、search domains 和 `dnsPolicy`。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **组件职责混淆**：`LoadBalancer` 和 Ingress Controller 主要面向外部流量暴露；kube-proxy 负责基于 IP 的流量路由规则，不做名称解析；CNI 负责 Pod 网络与 IP 配置；ConfigMap、Secret 和存储卷不是主要发现机制；Ingress Controller 负责外部 HTTP/HTTPS 入口，均不替代 CoreDNS 的名称解析。
> - **跨命名空间误区**：跨命名空间访问时仅写裸服务名无法解析，因为默认 search path 只包含当前命名空间、`.svc` 和集群根域。
> - **排障误区**：仅查看 CoreDNS Deployment 日志可能遗漏 Pod/namespace 级问题；重启所有节点 kubelet 具有破坏性且不直接测试解析；删除重建 CoreDNS 过于激进且可能引发进一步故障。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Service]] — CoreDNS 为 Service 自动创建 DNS 记录并解析到其虚拟 IP。
- **相关概念**：[[Endpoints and EndpointSlice]] — CoreDNS 对无头服务的解析依赖端点切片中的 Pod IP。
- **相关概念**：[[kubelet]] — 通过 Pod 的 `dnsPolicy`（如 `ClusterFirst`）配置 Pod 的 DNS 解析行为。
- **易混对比**：[[kube-proxy]] — CoreDNS 负责“名字到 IP”的解析，kube-proxy 负责“Service IP 到后端 Pod”的流量转发。
- **工具关联**：[[kubectl exec]] — 用于进入 Pod 内执行 `dig`/`nslookup` 进行 DNS 端到端排障。

## 相关题目（共 4 题）
- [[05 - KCNA Practice Exam 5#Question 26|Exam 5 Q26]]：考查集群内两种主要的服务发现方式——DNS 与 Pod 环境变量。
- [[05 - KCNA Practice Exam 5#Question 56|Exam 5 Q56]]：考查默认 CoreDNS 下 Service 的内部 DNS 暴露格式及命名空间对短名称/跨命名空间解析的影响。
- [[05 - KCNA Practice Exam 5#Question 57|Exam 5 Q57]]：考查负责将集群内服务名称翻译为 IP 地址的组件是 CoreDNS。
- [[01 - KCNA Practice Exam 1#Question 54|Exam 1 Q54]]：考查排查 `temporary failure in name resolution` 的首选步骤——从 Pod 内执行 `dig`/`nslookup` 验证端到端 DNS 解析。

### Headless Service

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

### Container Network Interface (CNI)

# Container Network Interface (CNI) · 容器网络接口（CNI）

> [!abstract] 一句话定义
> CNI（Container Network Interface）是 Kubernetes 与容器网络插件之间的标准接口，负责为 Pod 分配 IP、配置网络接口并实现跨节点的 Pod 到 Pod 通信。

## 核心要点
- **核心职责**：为每个 Pod 分配集群内唯一的 IP 地址，配置 Pod 网络命名空间与底层路由或 Overlay 网络，实现**跨节点的 Pod-to-Pod 网络通信（Pod-to-Pod networking across different nodes）**。
- **关键价值**：使不同工作节点上的 Pod 能够进行集群级通信，而不局限于同一宿主机。
- **常见实现**：Calico、Cilium、Flannel、Weave Net 等；许多 CNI 插件（如 Calico、Cilium）同时负责执行 NetworkPolicy 的 L3/L4 访问控制规则。
- **通信范围区分**：同一 Pod 内的容器已经共享网络命名空间，可通过 `localhost` 直接通信，无需调用外部 CNI 插件解决路由。

```text
通信范围速查：
同 Pod 容器  -> 共享 Network Namespace -> localhost 直连（无需 CNI 路由）
同节点 Pod   -> 节点内 CNI/网桥直连     -> 无 NAT
跨节点 Pod   -> CNI Overlay/Underlay 路由 -> CNI 核心职责
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **范围误区**：只处理同一节点上的 Pod 路由不能概括 CNI 的核心职责，其核心考点是**跨节点 Pod 网络互通**。
> - **天然共享误区**：同一 Pod 内容器共享网络命名空间，天然支持 `localhost` 通信，不需要 CNI 再解决路由。
> - **控制面通信误区**：kubelet 与 API Server 之间的安全通信由证书、认证和 TLS API 机制负责，属于控制平面通道，不属于 CNI 职责。
> - **策略混淆**：CNI 负责提供基础网络连通性，NetworkPolicy 在此基础上实施 L3/L4 访问控制，两者互补而非相互替代。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — CNI 为每个 Pod 分配唯一 IP 并接入集群网络。
- **相关概念**：[[Pod-to-Pod Networking]] — CNI 是实现同节点及跨节点 Pod 无 NAT 通信的底层机制。
- **相关概念**：[[Kubernetes NetworkPolicy]] — 依赖支持策略的 CNI 插件将 L3/L4 网络策略下发到节点执行。
- **易混对比**：[[kube-proxy]] — CNI 建立 Pod 间底层网络，kube-proxy 在其上实现 Service 虚拟 IP 转发。
- **命名空间基础**：[[Linux cgroups vs Namespaces]] — Pod 网络隔离基于 Linux Network Namespace。

## 相关题目（共 2 题）
- [[05 - KCNA Practice Exam 5#Question 62|Exam 5 Q62]]：考查 CNI 插件的主要功能——为 Pod 分配 IP 并建立跨节点的 Pod 网络通信。
- [[04 - KCNA Practice Exam 4#Question 60|Exam 4 Q60]]：考查 CNI 插件的核心职责——实现不同工作节点之间的 Pod-to-Pod 网络通信。

### Sidecar Pattern

# Sidecar Pattern · Sidecar 模式（边车容器）

> [!abstract] 一句话定义
> Sidecar 模式是在同一个 Pod 中与主应用容器并行运行一个或多个辅助容器，将日志、监控、网络代理等横切关注点从核心业务逻辑中剥离的设计模式。

## 核心要点
- **定义**：Sidecar 容器与主容器同置于一个 Pod（co-located containers），负责日志收集、监控指标导出、配置管理或网络流量代理等支撑性/管理性任务，使主容器专注于核心业务逻辑。
- **共享机制**：同一 Pod 内的所有容器共享同一个**网络命名空间**（可通过 `localhost:<port>` 直接通信，对外共享同一个 Pod IP），并可共享挂载卷（Volumes）交换文件数据。
- **生命周期与扩缩容**：同一 Pod 内的容器作为一个整体被调度和扩缩容；无法在同一 Pod 内根据各自资源使用情况独立扩缩容，如需独立扩缩容应拆分为不同的 Pod/Deployment。
- **典型应用**：服务网格（如 Istio 注入 Envoy sidecar）、日志采集 Agent、配置同步器等。

```yaml
spec:
  containers:
    - name: main-app
      image: my-app:1.0
    - name: log-shipper
      image: fluent-bit:2.0   # sidecar 辅助容器
      volumeMounts:
        - name: logs
          mountPath: /var/log
  volumes:
    - name: logs
      emptyDir: {}
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **主备误区**：主容器负责主要工作负载，Sidecar 不是主容器故障时的备用接管容器，它与主容器并行运行。
> - **定义窄化误区**：虽然部分 Sidecar 处理网络流量，但日志、监控等辅助任务同样属于 Sidecar，处理网络流量并非其唯一定义。
> - **资源误区**：误以为同 Pod 内容器意味着必须使用各自独立的持久存储、必须各自独立访问外部服务，或需要按各自资源独立扩缩容——实际上它们共享网络命名空间与卷，且作为整体扩缩容。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Pod 是 Sidecar 与主容器共享网络命名空间和存储卷的运行边界。
- **相关概念**：[[Linux cgroups vs Namespaces]] — 同 Pod 内容器共享 Network Namespace，因此可通过 localhost 通信。
- **相关概念**：[[Init Container]] — Init 容器在 Pod 启动前按序运行完成初始化，而 Sidecar 与主容器长期并行运行。
- **进阶应用**：[[Service Mesh]] — Envoy 等网格代理正是以 Sidecar 模式注入业务 Pod。
- **易混对比**：[[Deployment]] — Pod 作为整体由控制器管理扩缩容，单个 Sidecar 无法脱离 Pod 独立伸缩。

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 43|Exam 1 Q43]]：考查 `sidecar` 容器的定义——在同一 Pod 中与主容器并行运行并处理日志、监控等辅助任务的容器。
- [[04 - KCNA Practice Exam 4#Question 52|Exam 4 Q52]]：考查何时在单个 Pod 内使用同置容器（Sidecar 模式）——需要与主应用共享网络和卷进行日志/监控/代理等辅助协作时。

### Pod-to-Pod Networking

# Pod-to-Pod Networking · Pod 间网络通信

> [!abstract] 一句话定义
> Kubernetes 网络模型要求每个 Pod 拥有唯一 IP 且 Pod 间可直接通信，其中同一节点上的 Pod 之间通过直接、无 NAT（NAT-less）的扁平网络进行高效通信。

## 核心要点
- **网络模型原则**：每个 Pod 拥有唯一的 IP 地址；所有 Pod 无需 NAT 即可直接通信；节点上的系统组件（如 kubelet）可通过该网络与 Pod 通信。
- **同节点通信**：同一节点上的 Pod 之间通过节点内的虚拟网桥或 CNI 同节点转发逻辑直接通信，无需 NAT、不依赖外部路由器，也不需要专用消息队列，高效且直接。
- **跨节点通信**：不同节点上的 Pod 之间同样要求无 NAT 直达，由 CNI 插件通过 Overlay 隧道或 Underlay 路由实现。
- **同 Pod 内通信**：同一 Pod 内的多个容器共享同一个网络命名空间，可直接通过 `localhost:<port>` 通信。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **常见误区**：误以为同节点 Pod 通信必须经过 NAT、通过外部路由跳转，或需要引入专用消息队列/外部服务中转。
> - **概念区分**：Pod 间直接通信是底层网络模型（由 CNI 实现），Service 负载均衡（kube-proxy）是在此之上为动态 Pod 集合提供的稳定访问抽象。

## 知识图谱关联
- **基础依赖**：[[Container Network Interface (CNI)]] — CNI 插件实现 Pod 网络命名空间、IP 分配及同节点/跨节点无 NAT 通信。
- **相关概念**：[[Linux cgroups vs Namespaces]] — 每个 Pod 拥有独立的 Linux Network Namespace，同 Pod 内容器共享该命名空间。
- **易混对比**：[[kube-proxy]] — 同节点 Pod 直连不经过 Service NAT，而 Service 访问由 kube-proxy 做地址转换。
- **上层抽象**：[[Kubernetes Service]] — 在动态变化的 Pod 直连网络之上提供稳定的 ClusterIP 入口。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 60|Exam 1 Q60]]：考查同一节点上 Pod 间通信的特征——直接、无 NAT（NAT-less），不依赖外部路由或专用消息队列。

### Service Mesh Interface (SMI)

# Service Mesh Interface (SMI) · Service Mesh Interface（SMI）

> [!abstract] 一句话定义
> Service Mesh Interface（SMI）是一套为 Kubernetes 服务网格定义标准化接口与数据模型的开放规范，旨在屏蔽不同网格实现之间的差异并提升互操作性。

## 核心要点
- **规范定位**：SMI 是为服务网格定义标准化接口的规范（Specification），而非某一个具体的服务网格产品。
- **通用抽象**：提供通用 API 和数据模型（如流量拆分、访问控制、可观测性指标接口），使上层应用与工具链能够以一致的方式与不同服务网格交互。
- **生态价值**：提高不同服务网格实现之间的**可替换性**与生态兼容性，避免上层工具绑定单一网格厂商。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **名称干扰替换**：`ServiceMeshArchitecture`（SMA）、`ServiceMeshProtocol`（SMP）和 `ServiceMeshFramework`（SMF）都不是广泛认可的标准名称，正确全称是 **Service Mesh Interface**（Architecture、Protocol、Framework 是对 Interface 的干扰替换）。
> - **与 Istio 混淆**：Istio 是一种具体的服务网格实现，而 SMI 是定义网格通用能力的接口规范。

## 知识图谱关联
- **基础依赖**：[[Service Mesh]] — SMI 建立在服务网格的数据平面/控制平面能力之上，为其定义统一接口。
- **相关概念**：[[Kubernetes Gateway API]] — 同为云原生网络领域的标准化 API 规范，分别面向网格互操作与集群入口流量管理。
- **相关概念**：[[CustomResourceDefinition (CRD)]] — SMI 规范在 Kubernetes 中通常以 CRD 形式落地接口对象。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 64|Exam 5 Q64]]：考查被公认为服务网格标准化接口规范的框架是 Service Mesh Interface（SMI）。

### kube-proxy

# kube-proxy · kube-proxy 网络代理

> [!abstract] 一句话定义
> kube-proxy 是运行在每个 Kubernetes 节点上的网络代理组件，负责维护节点的 IP 转发规则（如 iptables/IPVS），将发往 Service 的流量路由到后端 Pod。

## 核心要点
- **核心职责**：运行在每个节点上，监听控制面中 Service 与 Endpoints/EndpointSlice 的变化，在节点上维护 IP 转发规则（支持 `iptables`、`IPVS` 等模式）。
- **流量路由**：将发往 Service 虚拟 IP（`ClusterIP:Port`）的请求导向后端健康的 Pod，即使目标 Pod 位于不同的工作节点上。
- **协同关系**：依赖 CNI 提供底层 Pod 网络连通性，依赖 CoreDNS 解析出 Service IP；无头服务（`clusterIP: None`）不经过 kube-proxy 的虚拟 IP 代理。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **组件职责混淆**：`kubelet` 管理节点上 Pod 的生命周期；`API Server` 提供集群 RESTful API 入口；`etcd` 存储集群状态数据——三者均不负责节点上的 Service 流量路由与 IP 规则维护。
> - **范围误区**：kube-proxy 负责 Service 级流量规则，不负责 Pod 网卡创建与跨节点底层网络路由（由 CNI 负责），也不负责外部 HTTP 七层路由（由 Ingress Controller 负责）。

## 知识图谱关联
- **基础依赖**：[[Endpoints and EndpointSlice]] — kube-proxy 根据端点列表生成到后端 Pod 的转发规则。
- **相关概念**：[[Kubernetes Service]] — Service 定义逻辑虚拟 IP，kube-proxy 在节点上实现其实际路由。
- **易混对比**：[[Container Network Interface (CNI)]] — CNI 负责 Pod 网络接口与跨节点连通性，kube-proxy 负责 Service 级负载均衡转发。
- **架构关联**：[[Kubernetes Cluster Architecture]] — kube-proxy 是与 kubelet 并列的核心节点组件。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 29|Exam 1 Q29]]：考查在集群中负责为 Service 路由流量并维护节点 IP 转发规则的组件是 kube-proxy。

### kubectl port-forward

# kubectl port-forward · kubectl port-forward 端口转发

> [!abstract] 一句话定义
> `kubectl port-forward` 用于在本地机器与集群中的 Pod 之间建立一条临时的 TCP 端口转发隧道，常用于本地开发与调试。

## 核心要点
- **基本语法**：`kubectl port-forward pod/my-app 8080:80` 建立从本地机器 `8080` 端口到目标 Pod `80` 端口的直接 TCP 隧道（冒号左侧为本地端口，右侧为 Pod 目标端口）。
- **流量路径**：流量在 **TCP 层**经由 **Kubernetes API Server** 中转——kubectl 与 API Server 建立连接，由 API Server 代理连接到运行该 Pod 的节点上的 **kubelet**，最终抵达容器端口。
- **使用特点**：按需手动建立的临时隧道，整个过程不会创建任何集群级负载均衡资源，常用于本地调试。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **资源创建误区**：`port-forward` 不会动态创建 `8080` 端口的 ClusterIP Service、Ingress 规则、外部 LoadBalancer，也不会通过 DaemonSet 在工作节点上创建代理 Pod。
> - **路由机制误区**：不依赖 Ingress Controller 映射 localhost，也不是绕过 API Server 直接连接节点。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 端口转发的流量经由 API Server 中转代理到目标节点 kubelet。
- **相关概念**：[[kubelet]] — API Server 转发连接至节点 kubelet，再由其接入目标 Pod 网络。
- **易混对比**：[[Ingress]] — Ingress 是面向外部流量的持久化七层路由入口，port-forward 是面向开发者的临时四层调试隧道。
- **工具协同**：[[kubectl exec]] — 同为常用 Pod 调试命令，exec 用于在容器内执行命令，port-forward 用于转发本地端口。
- **网络对比**：[[Kubernetes Service]] — Service 提供集群级稳定入口，port-forward 不创建任何 Service 资源。

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 57|Exam 3 Q57]]：考查执行 `kubectl port-forward pod/my-app 8080:80` 时的流量转发机制——经 API Server 中转代理到目标节点 kubelet 的 TCP 隧道。

## 第二部分：真题与逐项解析

### 01 - KCNA Practice Exam 1 · Question 25
## Question 25

> [!question] Q25 · Container Orchestration / K8s Networking
> In Kubernetes, what is an Endpoint primarily used to represent?
>
> - [ ] A. The storage capacity available to a Pod
> - [ ] B. The network policies applied to a service
> - [ ] C. The IP addresses and ports of the Pods backing a Service
> - [ ] D. The URL of the Kubernetes API server

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Endpoints and EndpointSlice]]

> [!success]- Answer & Explanation
> **Correct Answer: C. The IP addresses and ports of the Pods backing a Service**
>
> - **A. The storage capacity available to a Pod** ❌ The correct answer is `The IP addresses and ports of the Pods backing a Service`. This option is incorrect because Endpoints are unrelated to storage; storage capacity is managed through Persistent Volumes (PVs) and Persistent Volume Claims (PVCs) in Kubernetes.
> - **B. The network policies applied to a service** ❌ The correct answer is `The IP addresses and ports of the Pods backing a Service`. This option is incorrect because network policies are defined using NetworkPolicy resources, not Endpoints; Endpoints solely handle network address tracking for Service routing.
> - **C. The IP addresses and ports of the Pods backing a Service** ✅ This is the correct answer. In Kubernetes, an Endpoint resource is primarily used to store and track the IP addresses and ports of Pods that match a Service's selector, enabling the Service to route traffic to those Pods as documented in the official Kubernetes API reference.
> - **D. The URL of the Kubernetes API server** ❌ The correct answer is `The IP addresses and ports of the Pods backing a Service`. This option is incorrect because the Kubernetes API server URL is a fixed cluster endpoint (e.g., https://kubernetes.default.svc) and is not represented by an Endpoint resource; Endpoints are for application Services.

### 01 - KCNA Practice Exam 1 · Question 27
## Question 27

> [!question] Q27 · Container Orchestration / K8s Networking
> In Kubernetes, what are Service Endpoints primarily used for?
>
> - [ ] A. Configuring load balancing and routing rules for ingress traffic
> - [ ] B. Storing encrypted secrets and configuration data
> - [ ] C. Tracking the IP addresses and ports of Pods associated with a Service
> - [ ] D. Scheduling automated backup and maintenance tasks

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Endpoints and EndpointSlice]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Tracking the IP addresses and ports of Pods associated with a Service**
>
> - **A. Configuring load balancing and routing rules for ingress traffic** ❌ The correct answer is `Tracking the IP addresses and ports of Pods associated with a Service`. This option is incorrect because it refers to Ingress resources, which are used for configuring load balancing and routing rules for ingress traffic. While related to Services, Ingress resources serve a different purpose than Service Endpoints.
> - **B. Storing encrypted secrets and configuration data** ❌ The correct answer is `Tracking the IP addresses and ports of Pods associated with a Service`. This option is incorrect because it refers to ConfigMaps and Secrets, which are used for storing configuration data and encrypted secrets respectively. These resources are not related to tracking Pod information.
> - **C. Tracking the IP addresses and ports of Pods associated with a Service** ✅ This is the correct answer. In Kubernetes, Service Endpoints are primarily used for tracking the IP addresses and ports of Pods associated with a Service. A Service Endpoint represents a network endpoint that is exposed by a Pod or an external service. By tracking these endpoints, Services can route traffic to the correct Pods, even as they scale up or down.
> - **D. Scheduling automated backup and maintenance tasks** ❌ The correct answer is `Tracking the IP addresses and ports of Pods associated with a Service`. This option is incorrect because it refers to CronJobs, which are used for scheduling automated tasks such as backups and maintenance. While important for cluster management, these resources are not related to tracking Pod information.

### 01 - KCNA Practice Exam 1 · Question 29
## Question 29

> [!question] Q29 · Container Orchestration / K8s Networking
> In a Kubernetes cluster, which component is responsible for routing traffic for services and managing IP rules?
>
> - [ ] A. Kubelet
> - [ ] B. Kube-Proxy
> - [ ] C. API Server
> - [ ] D. Etcd

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[kube-proxy]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kube-Proxy**
>
> - **A. Kubelet** ❌ The correct answer is `Kube-Proxy`. This option is incorrect because Kubelet is an agent that runs on each node in a Kubernetes cluster and is responsible for managing the lifecycle of pods, not routing traffic or managing IP rules. Kubelet communicates with the API server to receive instructions and reports back to the API server.
> - **B. Kube-Proxy** ✅ This is the correct answer. Kube-Proxy is a network proxy that runs on each node in a Kubernetes cluster and is responsible for routing traffic for services and managing IP rules. It ensures that incoming requests are directed to the correct pod, even if the pod is running on a different node.
> - **C. API Server** ❌ The correct answer is `Kube-Proxy`. This option is incorrect because API Server (also known as Kube-Apiserver) is the central management component of a Kubernetes cluster and is responsible for providing a RESTful API for interacting with the cluster. While it does manage the cluster's configuration, it does not route traffic or manage IP rules.
> - **D. Etcd** ❌ The correct answer is `Kube-Proxy`. This option is incorrect because Etcd is a distributed key-value store that is used by Kubernetes to store the cluster's state and configuration. While it provides a critical function for the cluster, it does not route traffic or manage IP rules.

### 01 - KCNA Practice Exam 1 · Question 35
## Question 35

> [!question] Q35 · Container Orchestration / K8s Networking
> In a Kubernetes cluster running multiple Ingress Controllers, how should you configure an Ingress resource so that it is handled by a specific controller?
>
> - [ ] A. Add a label to the Ingress namespace with the name of the desired controller
> - [ ] B. Annotate the Service backing the Ingress with the desired controller name
> - [ ] C. Set spec.ingressClassName on the Ingress to the name of the desired IngressClass
> - [ ] D. Schedule the Ingress Controller pods only on specific nodes using nodeSelector

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Ingress]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Set spec.ingressClassName on the Ingress to the name of the desired IngressClass**
>
> - **A. Add a label to the Ingress namespace with the name of the desired controller** ❌ The correct answer is 'Set spec.ingressClassName on the Ingress to the name of the desired IngressClass'. This option is incorrect because namespace labels are not used by Ingress Controllers to decide ownership of Ingress resources
> - **B. Annotate the Service backing the Ingress with the desired controller name** ❌ The correct answer is 'Set spec.ingressClassName on the Ingress to the name of the desired IngressClass'. This option is incorrect because Ingress Controllers watch Ingress objects, not the backing Services, so annotating the Service does not select a controller
> - **C. Set spec.ingressClassName on the Ingress to the name of the desired IngressClass** ✅ This is the correct answer. Setting spec.ingressClassName to the name of the desired IngressClass explicitly binds the Ingress resource to the controller that advertises and watches that IngressClass
> - **D. Schedule the Ingress Controller pods only on specific nodes using nodeSelector** ❌ The correct answer is 'Set spec.ingressClassName on the Ingress to the name of the desired IngressClass'. This option is incorrect because nodeSelector only affects pod scheduling and does not influence which Ingress Controller claims a given Ingress resource

### 01 - KCNA Practice Exam 1 · Question 37
## Question 37

> [!question] Q37 · Container Orchestration / K8s Networking
> What is the primary role of the Ingress API in a Kubernetes cluster?
>
> - [ ] A. To expose each Service with its own dedicated external IP using NodePort or LoadBalancer
> - [ ] B. To manage cluster networking between Pods on different nodes
> - [ ] C. To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint
> - [ ] D. To handle DNS registration for all Services in the cluster

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Ingress]]

> [!success]- Answer & Explanation
> **Correct Answer: C. To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint**
>
> - **A. To expose each Service with its own dedicated external IP using NodePort or LoadBalancer** ❌ The correct answer is 'To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint'. This option is incorrect because NodePort and LoadBalancer are Service types, not the role of the Ingress API, and they typically expose Services one-to-one rather than aggregating routes
> - **B. To manage cluster networking between Pods on different nodes** ❌ The correct answer is 'To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint'. This option is incorrect because Pod-to-Pod networking is handled by the CNI plugin and cluster networking layer, not directly by the Ingress API
> - **C. To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint** ✅ This is the correct answer. The Ingress API defines Ingress resources that describe HTTP/HTTPS routing rules so that an Ingress controller can expose multiple Services behind a single external address, using features like path-based and host-based routing
> - **D. To handle DNS registration for all Services in the cluster** ❌ The correct answer is 'To define HTTP/HTTPS routing rules that expose multiple Services through a single external endpoint'. This option is incorrect because the Ingress API does not manage DNS records; DNS must be configured separately, often to point to the Ingress controller's external IP or load balancer

### 01 - KCNA Practice Exam 1 · Question 43
## Question 43

> [!question] Q43 · Container Orchestration / K8s Networking
> In Kubernetes, what is a `sidecar` container?
>
> - [ ] A. A container that runs alongside the main container to handle administrative tasks
> - [ ] B. The main container in a Pod responsible for the primary workload
> - [ ] C. A backup container that takes over if the main container fails
> - [ ] D. A container that manages network traffic for the Pod

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Sidecar Pattern]]

> [!success]- Answer & Explanation
> **Correct Answer: A. A container that runs alongside the main container to handle administrative tasks**
>
> - **A. A container that runs alongside the main container to handle administrative tasks** ✅ This is the correct answer. In Kubernetes, a `sidecar` container is a secondary container that runs alongside the main container in a Pod. The sidecar container typically handles administrative or supporting tasks that are not part of the primary workload, such as logging, monitoring, or configuration management. By separating these tasks into a separate container, developers can keep their main application code focused on its core functionality while still benefiting from additional features and services.
> - **B. The main container in a Pod responsible for the primary workload** ❌ The correct answer is 'A container that runs alongside the main container to handle administrative tasks'. This option is incorrect because it refers to the main container in a Pod, which is responsible for the primary workload. While the main container may be accompanied by one or more sidecar containers, it is not itself a sidecar.
> - **C. A backup container that takes over if the main container fails** ❌ The correct answer is 'A container that runs alongside the main container to handle administrative tasks'. This option is incorrect because it describes a backup or failover scenario, which is not the typical use case for a sidecar container. While Kubernetes does provide features like self-healing and rolling updates to ensure high availability, these are separate concepts from sidecars.
> - **D. A container that manages network traffic for the Pod** ❌ The correct answer is 'A container that runs alongside the main container to handle administrative tasks'. This option is incorrect because it refers to network traffic management, which is not a typical function of a sidecar container. While some sidecars may interact with network traffic as part of their administrative tasks (e.g., logging or monitoring), this is not their primary purpose.

### 01 - KCNA Practice Exam 1 · Question 45
## Question 45

> [!question] Q45 · Container Orchestration / K8s Networking
> What are the core features typically provided by a service mesh in a cloud-native environment?
>
> - [ ] A. Managing network traffic between services
> - [ ] B. Managing storage volumes and persistent data
> - [ ] C. Scheduling and running batch jobs
> - [ ] D. Monitoring and logging network traffic

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Managing network traffic between services**
>
> - **A. Managing network traffic between services** ✅ This is the correct answer. A service mesh primarily handles managing network traffic between services in a cloud-native environment. It offers features like load balancing, service discovery, encryption, and traffic control, all to optimize the communication between microservices within distributed systems.
> - **B. Managing storage volumes and persistent data** ❌ The correct answer is `Managing network traffic between services`. Managing storage volumes and persistent data is a responsibility typically handled by storage solutions or databases, not a service mesh. Service meshes focus on networking, not data storage.
> - **C. Scheduling and running batch jobs** ❌ The correct answer is `Managing network traffic between services`. Scheduling and running batch jobs are typically handled by container orchestrators like Kubernetes, not a service mesh. A service mesh does not manage job execution or batch processing tasks.
> - **D. Monitoring and logging network traffic** ❌ The correct answer is `Managing network traffic between services`. While a service mesh can provide some level of monitoring and logging related to network traffic, its primary function is not logging and monitoring itself. Instead, it focuses on routing and controlling traffic between services, while logging might be a feature added to help with observability.

### 01 - KCNA Practice Exam 1 · Question 54
## Question 54

> [!question] Q54 · Container Orchestration / K8s Networking
> In a Kubernetes cluster, several Pods report `temporary failure in name resolution` when calling an internal service. What is the most effective first step to verify whether cluster DNS is working correctly from the Pod perspective?
>
> - [ ] A. Use kubectl describe on the CoreDNS Deployment and check its logs for errors
> - [ ] B. Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name
> - [ ] C. Restart the kubelet on all worker nodes to refresh DNS configuration
> - [ ] D. Delete and recreate the kube-dns or CoreDNS Deployment to force a fresh configuration

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service Discovery and CoreDNS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name**
>
> - **A. Use kubectl describe on the CoreDNS Deployment and check its logs for errors** ❌ The correct answer is 'Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name'. This option is incorrect because inspecting CoreDNS logs alone does not confirm whether DNS queries from within a Pod are succeeding or failing, and you may miss Pod- or namespace-specific issues.
> - **B. Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name** ✅ This is the correct answer. Running dig or nslookup from inside an actual Pod (or a temporary debug Pod) verifies that DNS resolution works end-to-end from the Pod network namespace, using the same DNS configuration (resolv.conf, search domains, and DNS policy) as the affected workloads.
> - **C. Restart the kubelet on all worker nodes to refresh DNS configuration** ❌ The correct answer is 'Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name'. This option is incorrect because restarting kubelet is disruptive and does not directly test whether DNS lookups from inside Pods succeed, making it a poor first troubleshooting step.
> - **D. Delete and recreate the kube-dns or CoreDNS Deployment to force a fresh configuration** ❌ The correct answer is 'Exec into one of the failing Pods or start a temporary debug Pod and run dig or nslookup for the target service name'. This option is incorrect because deleting the DNS Deployment is a heavy-handed action that can cause further outages and still does not validate Pod-level DNS behavior as directly as testing from within a Pod.

### 01 - KCNA Practice Exam 1 · Question 60
## Question 60

> [!question] Q60 · Container Orchestration / K8s Networking
> What is true about Pod-to-Pod communication within the same node in Kubernetes?
>
> - [ ] A. It is facilitated through a dedicated messaging queue
> - [ ] B. Pods require Network Address Translation (NAT) for this communication
> - [ ] C. Pods use direct, NAT-less networking for communication on the same node
> - [ ] D. Communication between Pods on the same node is not possible without external routing

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Pod-to-Pod Networking]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Pods use direct, NAT-less networking for communication on the same node**
>
> - **A. It is facilitated through a dedicated messaging queue** ❌ The correct answer is 'Pods use direct, NAT-less networking for communication on the same node'. This option is incorrect because Pod-to-Pod communication within the same node in Kubernetes does not rely on a dedicated messaging queue. Instead, Pods on the same node can communicate directly with each other without the need for any additional infrastructure.
> - **B. Pods require Network Address Translation (NAT) for this communication** ❌ The correct answer is 'Pods use direct, NAT-less networking for communication on the same node'. This option is incorrect because Network Address Translation (NAT) is not required for Pod-to-Pod communication within the same node. In fact, one of the benefits of this type of communication is that it does not require NAT, making it more efficient and straightforward.
> - **C. Pods use direct, NAT-less networking for communication on the same node** ✅ This is the correct answer. Pods on the same node in a Kubernetes cluster can communicate with each other directly, without the need for Network Address Translation (NAT) or any additional routing infrastructure. This direct, NAT-less networking allows for efficient communication between Pods on the same node.
> - **D. Communication between Pods on the same node is not possible without external routing** ❌ The correct answer is 'Pods use direct, NAT-less networking for communication on the same node'. This option is incorrect because communication between Pods on the same node is indeed possible without external routing. As explained above, Pods on the same node can communicate directly with each other, making this type of communication efficient and straightforward.

### 02 - KCNA Practice Exam 2 · Question 12
## Question 12

> [!question] Q12 · Container Orchestration / K8s Networking
> In Kubernetes, what is a Service primarily used for?
>
> - [ ] A. Executing batch jobs on a schedule
> - [ ] B. Exposing an application running on a set of Pods as a network service
> - [ ] C. Managing persistent storage for applications
> - [ ] D. Automating the deployment and scaling of applications

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Exposing an application running on a set of Pods as a network service**
>
> - **A. Executing batch jobs on a schedule** ❌ The correct answer is `Exposing an application running on a set of Pods as a network service`. This option is incorrect because executing batch jobs on a schedule is actually the primary function of a Kubernetes CronJob, not a Service. A CronJob is used to run a job on a schedule, whereas a Service is used to provide a stable network identity and load balancing for accessing an application.
> - **B. Exposing an application running on a set of Pods as a network service** ✅ This is the correct answer. In Kubernetes, a Service is primarily used for exposing an application running on a set of Pods as a network service. It provides a stable network identity and load balancing for accessing the application, allowing clients to access the application without needing to know the individual IP addresses of the Pods.
> - **C. Managing persistent storage for applications** ❌ The correct answer is `Exposing an application running on a set of Pods as a network service`. This option is incorrect because managing persistent storage for applications is actually the primary function of a Kubernetes Persistent Volume (PV), not a Service. A PV provides a way to manage persistent storage for applications, whereas a Service is used to provide network access to an application.
> - **D. Automating the deployment and scaling of applications** ❌ The correct answer is `Exposing an application running on a set of Pods as a network service`. This option is incorrect because automating the deployment and scaling of applications is actually the primary function of a Kubernetes Deployment or ReplicaSet, not a Service. A Deployment or ReplicaSet is used to manage the rollout of new versions of an application and scale the number of replicas, whereas a Service is used to provide network access to the application.

### 02 - KCNA Practice Exam 2 · Question 14
## Question 14

> [!question] Q14 · Container Orchestration / K8s Networking
> What is a reason to manually create Kubernetes Endpoints for a Service?
>
> - [ ] A. To enable automatic load balancing between Pods using labels
> - [ ] B. To define a Service that does not use selectors to map to backend Pods
> - [ ] C. To allow the Service to automatically discover Pods across multiple namespaces
> - [ ] D. To configure network policies for a headless Service

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Endpoints and EndpointSlice]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To define a Service that does not use selectors to map to backend Pods**
>
> - **A. To enable automatic load balancing between Pods using labels** ❌ The correct answer is `To define a Service that does not use selectors to map to backend Pods`. Load Balancers interact with Endpoints but they don't create them.
> - **B. To define a Service that does not use selectors to map to backend Pods** ✅ This is the correct answer. Kubernetes Services typically use selectors to find and associate with backend Pods. However, if you want to define a Service without using selectors - perhaps to point to external IPs or non-Pod endpoints - you must manually create the corresponding Endpoints object. This allows you to direct traffic to specific endpoints not automatically discovered by Kubernetes.
> - **C. To allow the Service to automatically discover Pods across multiple namespaces** ❌ The correct answer is `To define a Service that does not use selectors to map to backend Pods`. Kubernetes Services do not natively support cross-namespace Pod discovery. To discover Pods across multiple namespaces, you'd typically use external tools or service meshes, not manually defined Endpoints.
> - **D. To configure network policies for a headless Service** ❌ The correct answer is `To define a Service that does not use selectors to map to backend Pods`. Network policies can be applied based on Pod selectors and namespaces. Configuring them does not require manually defining Endpoints, even for headless Services.

### 02 - KCNA Practice Exam 2 · Question 16
## Question 16

> [!question] Q16 · Container Orchestration / K8s Networking
> In Kubernetes, which two types of resources are used to expose applications to external traffic, including options like ClusterIP, NodePort, and LoadBalancer?
>
> - [ ] A. Pods and Nodes
> - [ ] B. Deployments and StatefulSets
> - [ ] C. Services and Ingress
> - [ ] D. Volumes and PersistentVolumes

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Ingress]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Services and Ingress**
>
> - **A. Pods and Nodes** ❌ The correct answer is `Services and Ingress`. This option is incorrect because Pods and Nodes are not used to expose applications to external traffic. Pods are the basic execution unit in Kubernetes, representing a single instance of a running application, while Nodes are the machines that run the Pods.
> - **B. Deployments and StatefulSets** ❌ The correct answer is `Services and Ingress`. This option is incorrect because Deployments and StatefulSets are used for managing stateless and stateful applications respectively, but they do not expose applications to external traffic. They define how an application should be deployed and scaled, but they rely on other resources like Services to handle incoming traffic.
> - **C. Services and Ingress** ✅ This is the correct answer. In Kubernetes, Services and Ingress are two types of resources used to expose applications to external traffic. A Service provides a stable IP address and DNS name for accessing an application, while an Ingress resource acts as an entry point for HTTP requests, allowing you to define routing rules and SSL termination.
> - **D. Volumes and PersistentVolumes** ❌ The correct answer is `Services and Ingress`. This option is incorrect because Volumes and PersistentVolumes are used for persistent storage in Kubernetes. They provide a way to store data that needs to be preserved across Pod restarts or deletions, but they do not handle incoming traffic or expose applications to external networks.

### 02 - KCNA Practice Exam 2 · Question 18
## Question 18

> [!question] Q18 · Container Orchestration / K8s Networking
> What are the four types of Kubernetes Services?
>
> - [ ] A. ClusterIP, NodePort, LoadBalancer, ExternalName
> - [ ] B. ClusterIP, NodeLink, LoadBalancer, InternalName
> - [ ] C. ClusterIP, NodePort, DataBalancer, ExternalName
> - [ ] D. ClusterNode, NodePort, LoadBalancer, ExternalName

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ClusterIP, NodePort, LoadBalancer, ExternalName**
>
> - **A. ClusterIP, NodePort, LoadBalancer, ExternalName** ✅ This is the correct answer. The four types of Kubernetes Services are indeed ClusterIP, NodePort, LoadBalancer, and ExternalName. ClusterIP is a virtual IP address that allows access to a service from within the cluster. NodePort exposes a service on a specific port on each node in the cluster, allowing external access. LoadBalancer provisions an external load balancer for accessing a service. ExternalName maps a service to a DNS name or a URL.
> - **B. ClusterIP, NodeLink, LoadBalancer, InternalName** ❌ The correct answer is `ClusterIP, NodePort, LoadBalancer, ExternalName`. This option is incorrect because it contains two non-existent types of Kubernetes Services: NodeLink and InternalName. NodeLink does not exist as a valid type of Service in Kubernetes, and InternalName is also not recognized by Kubernetes.
> - **C. ClusterIP, NodePort, DataBalancer, ExternalName** ❌ The correct answer is `ClusterIP, NodePort, LoadBalancer, ExternalName`. This option is incorrect because it includes DataBalancer, which is not a valid type of Kubernetes Service. There is no such thing as a DataBalancer service in Kubernetes.
> - **D. ClusterNode, NodePort, LoadBalancer, ExternalName** ❌ The correct answer is `ClusterIP, NodePort, LoadBalancer, ExternalName`. This option is incorrect because it contains two non-existent types of Kubernetes Services: ClusterNode and InternalName are not recognized by Kubernetes.

### 02 - KCNA Practice Exam 2 · Question 40
## Question 40

> [!question] Q40 · Container Orchestration / K8s Networking
> In Kubernetes, which API resource is specifically designed to control ingress and egress traffic to and from pods at the network layer?
>
> - [ ] A. Service
> - [ ] B. Ingress
> - [ ] C. NetworkPolicy
> - [ ] D. PodDisruptionBudget

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes NetworkPolicy]]

> [!success]- Answer & Explanation
> **Correct Answer: C. NetworkPolicy**
>
> - **A. Service** ❌ The correct answer is `NetworkPolicy`. This option is incorrect because a Service provides stable networking and load-balancing for pods but does not implement firewall-style rules for ingress or egress traffic
> - **B. Ingress** ❌ The correct answer is `NetworkPolicy`. This option is incorrect because an Ingress manages HTTP/HTTPS routing from outside the cluster to Services, not pod-level firewalling of traffic
> - **C. NetworkPolicy** ✅ This is the correct answer. NetworkPolicy is the Kubernetes API resource that defines how pods are allowed to communicate with each other and with external endpoints, effectively acting as a firewall for ingress and egress traffic at the pod level
> - **D. PodDisruptionBudget** ❌ The correct answer is `NetworkPolicy`. This option is incorrect because a PodDisruptionBudget controls voluntary disruptions of pods, not network traffic filtering

### 02 - KCNA Practice Exam 2 · Question 42
## Question 42

> [!question] Q42 · Container Orchestration / K8s Networking
> What is the role of the HTTPRoute GatewayAPI Resource?
>
> - [ ] A. Defining rules for routing HTTP requests to backend services based on host, path, or headers
> - [ ] B. Providing the network infrastructure and listener configuration for accepting incoming traffic
> - [ ] C. Defining a reusable class of Gateways that share the same configuration and behavior
> - [ ] D. Granting permissions for resources to reference services and secrets across namespaces

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Defining rules for routing HTTP requests to backend services based on host, path, or headers**
>
> - **A. Defining rules for routing HTTP requests to backend services based on host, path, or headers** ✅ This is the correct answer. The HTTPRoute resource in the Gateway API is specifically designed for defining rules to route HTTP requests to backend services based on host, path, or headers, as documented in the official Gateway API specification.
> - **B. Providing the network infrastructure and listener configuration for accepting incoming traffic** ❌ The correct answer is 'Defining rules for routing HTTP requests to backend services based on host, path, or headers'. This option is incorrect because it describes the role of the Gateway resource, which handles network infrastructure and listener configuration, not HTTPRoute.
> - **C. Defining a reusable class of Gateways that share the same configuration and behavior** ❌ The correct answer is 'Defining rules for routing HTTP requests to backend services based on host, path, or headers'. This option is incorrect because it describes the role of the GatewayClass resource, which defines a class of Gateways, not HTTPRoute.
> - **D. Granting permissions for resources to reference services and secrets across namespaces** ❌ The correct answer is 'Defining rules for routing HTTP requests to backend services based on host, path, or headers'. This option is incorrect because it describes the role of the ReferenceGrant resource, which manages cross-namespace references, not HTTPRoute.

### 02 - KCNA Practice Exam 2 · Question 59
## Question 59

> [!question] Q59 · Container Orchestration / K8s Networking
> In a multi-cluster Kubernetes environment requiring centralized network policy enforcement, which API enables platform teams to manage infrastructure bindings while allowing developers to declare routing rules (e.g., `route api.example.com to backend-service`)?
>
> - [ ] A. NetworkPolicy
> - [ ] B. Gateway API
> - [ ] C. EndpointSlice
> - [ ] D. ClusterClass

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Gateway API**
>
> - **A. NetworkPolicy** ❌ The correct answer is `Gateway API`. This option is incorrect because NetworkPolicy controls traffic flow between pods within a single cluster but lacks multi-cluster routing capabilities and separation of infrastructure/routing concerns.
> - **B. Gateway API** ✅ This is the correct answer. Gateway API provides explicit separation of concerns: platform teams manage Gateway infrastructure bindings across clusters, while developers declare routing rules (e.g., host-based routing) via Route resources, enabling centralized enforcement.
> - **C. EndpointSlice** ❌ The correct answer is `Gateway API`. This option is incorrect because EndpointSlice is a low-level resource for tracking network endpoints in a single cluster and does not support routing rule declarations or multi-cluster policy enforcement.
> - **D. ClusterClass** ❌ The correct answer is `Gateway API`. This option is incorrect because ClusterClass is part of the Cluster API for defining cluster templates and lifecycle management, not for network routing or policy enforcement.

### 02 - KCNA Practice Exam 2 · Question 60
## Question 60

> [!question] Q60 · Container Orchestration / K8s Networking
> In a Kubernetes cluster, what does load balancing primarily refer to?
>
> - [ ] A. Distributing incoming network traffic across multiple healthy Pods backing a Service
> - [ ] B. Restarting failed Pods on a node to balance load
> - [ ] C. Persisting application data across node restarts
> - [ ] D. Distributing user access to the Kubernetes API

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Distributing incoming network traffic across multiple healthy Pods backing a Service**
>
> - **A. Distributing incoming network traffic across multiple healthy Pods backing a Service** ✅ This is the correct answer. In Kubernetes, load balancing primarily refers to how Services distribute network traffic to healthy Pods that match the Service's selector, as documented in the official Kubernetes Service documentation.
> - **B. Restarting failed Pods on a node to balance load** ❌ The correct answer is 'Distributing incoming network traffic across multiple healthy Pods backing a Service'. This option is incorrect because restarting failed Pods is handled by controllers like ReplicaSets or Deployments to maintain desired state, which is a self-healing mechanism, not load balancing.
> - **C. Persisting application data across node restarts** ❌ The correct answer is 'Distributing incoming network traffic across multiple healthy Pods backing a Service'. This option is incorrect because persisting data is managed by storage resources like PersistentVolumes and PersistentVolumeClaims, which are unrelated to traffic distribution.
> - **D. Distributing user access to the Kubernetes API** ❌ The correct answer is 'Distributing incoming network traffic across multiple healthy Pods backing a Service'. This option is incorrect because user access to the API is handled by the Kubernetes API server and may involve external load balancers for high availability, but this is not the primary focus of load balancing in Kubernetes, which centers on application traffic to Pods.

### 02 - KCNA Practice Exam 2 · Question 64
## Question 64

> [!question] Q64 · Container Orchestration / K8s Networking
> In service meshes, which project is commonly used to handle both incoming and outgoing traffic?
>
> - [ ] A. HAProxy
> - [ ] B. NGINX
> - [ ] C. Traefik
> - [ ] D. Envoy Proxy

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Envoy Proxy**
>
> - **A. HAProxy** ❌ The correct answer is `Envoy Proxy`. This option is incorrect because HAProxy is primarily a load balancer and proxy for traditional architectures, not commonly integrated as the core component in service meshes; Envoy Proxy is the standard for handling traffic in service meshes like Istio.
> - **B. NGINX** ❌ The correct answer is `Envoy Proxy`. This option is incorrect because NGINX is mainly used as a web server or reverse proxy, and while it has a service mesh offering, Envoy Proxy is more widely adopted in service meshes for managing both incoming and outgoing traffic.
> - **C. Traefik** ❌ The correct answer is `Envoy Proxy`. This option is incorrect because Traefik is typically employed as an ingress controller or dynamic reverse proxy, not the predominant choice for service mesh data planes; Envoy Proxy is commonly used for this purpose.
> - **D. Envoy Proxy** ✅ This is the correct answer. Envoy Proxy is the de facto standard in service meshes, such as Istio, for handling both incoming and outgoing traffic as a sidecar proxy, due to its design for cloud-native environments and widespread adoption in the industry.

### 03 - KCNA Practice Exam 3 · Question 2
## Question 2

> [!question] Q2 · Container Orchestration / K8s Networking
> In Kubernetes architecture, which capability is exclusively provided by a Service object?
>
> - [ ] A. Maintaining persistent network endpoints for dynamic pod groups
> - [ ] B. Orchestrating pod placement based on node network thresholds
> - [ ] C. Automating certificate rotation for TLS-secured infrastructure
> - [ ] D. Executing network checks on worker node system components

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Maintaining persistent network endpoints for dynamic pod groups**
>
> - **A. Maintaining persistent network endpoints for dynamic pod groups** ✅ This is the correct answer. A Kubernetes Service provides a stable virtual IP address and DNS name that persists even as the underlying Pods are created, destroyed, or rescheduled. This allows clients to reliably reach a dynamic set of Pods without tracking individual Pod IPs, which is a capability exclusively provided by the Service object.
> - **B. Orchestrating pod placement based on node network thresholds** ❌ The correct answer is 'Maintaining persistent network endpoints for dynamic pod groups'. This option is incorrect because orchestrating pod placement is the responsibility of the kube-scheduler, which assigns Pods to nodes based on resource availability, affinity rules, and constraints. Services do not influence where Pods are scheduled.
> - **C. Automating certificate rotation for TLS-secured infrastructure** ❌ The correct answer is 'Maintaining persistent network endpoints for dynamic pod groups'. This option is incorrect because certificate rotation is handled by tools such as cert-manager or the kubelet's certificate rotation feature, not by Service objects. Services provide network abstraction, not TLS certificate management.
> - **D. Executing network checks on worker node system components** ❌ The correct answer is 'Maintaining persistent network endpoints for dynamic pod groups'. This option is incorrect because network checks on node components are performed by the kubelet and the node controller as part of node health monitoring. Services provide stable network endpoints for accessing Pods, not health checking of node-level components.

### 03 - KCNA Practice Exam 3 · Question 4
## Question 4

> [!question] Q4 · Container Orchestration / K8s Networking
> How many types of services are there in Kubernetes?
>
> - [ ] A. Two
> - [ ] B. Three
> - [ ] C. Four
> - [ ] D. Five

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Four**
>
> - **A. Two** ❌ The correct answer is `Four`. In Kubernetes, services provide a way to expose pods to the network and allow communication between them. There are indeed four primary types of services: ClusterIP for internal communication, NodePort for exposing pods on specific ports, LoadBalancer for integrating with cloud providers' load balancers, and ExternalName for mapping a service to an external DNS name. The other options were incorrect because they either undercounted or overcounted the number of service types available in Kubernetes.
> - **B. Three** ❌ The correct answer is `Four`. In Kubernetes, services provide a way to expose pods to the network and allow communication between them. There are indeed four primary types of services: ClusterIP for internal communication, NodePort for exposing pods on specific ports, LoadBalancer for integrating with cloud providers' load balancers, and ExternalName for mapping a service to an external DNS name. The other options were incorrect because they either undercounted or overcounted the number of service types available in Kubernetes.
> - **C. Four** ✅ This is the correct answer. In Kubernetes, services provide a way to expose pods to the network and allow communication between them. There are indeed four primary types of services: ClusterIP for internal communication, NodePort for exposing pods on specific ports, LoadBalancer for integrating with cloud providers' load balancers, and ExternalName for mapping a service to an external DNS name. The other options were incorrect because they either undercounted or overcounted the number of service types available in Kubernetes.
> - **D. Five** ❌ The correct answer is `Four`. In Kubernetes, services provide a way to expose pods to the network and allow communication between them. There are indeed four primary types of services: ClusterIP for internal communication, NodePort for exposing pods on specific ports, LoadBalancer for integrating with cloud providers' load balancers, and ExternalName for mapping a service to an external DNS name. The other options were incorrect because they either undercounted or overcounted the number of service types available in Kubernetes.

### 03 - KCNA Practice Exam 3 · Question 6
## Question 6

> [!question] Q6 · Container Orchestration / K8s Networking
> How does the functionality of a NodePort Service in Kubernetes extend beyond that of a ClusterIP Service?
>
> - [ ] A. While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access
> - [ ] B. The main difference is that NodePort Services do not assign a virtual IP and rely solely on the node ports for communication
> - [ ] C. NodePort Services automatically provision a cloud load balancer to route traffic, which ClusterIP does not
> - [ ] D. ClusterIP Services expose the service externally via a virtual IP, but NodePort uses the physical IPs of the Pods

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: A. While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access**
>
> - **A. While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access** ✅ This is the correct answer. NodePort Services build upon ClusterIP by adding exposure on a static port across all cluster nodes, enabling external traffic access while retaining the internal ClusterIP for intra-cluster communication.
> - **B. The main difference is that NodePort Services do not assign a virtual IP and rely solely on the node ports for communication** ❌ The correct answer is 'While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access'. This option is incorrect because NodePort Services do assign a virtual IP (the ClusterIP) for internal use and do not rely solely on node ports; they integrate ClusterIP functionality for service discovery within the cluster.
> - **C. NodePort Services automatically provision a cloud load balancer to route traffic, which ClusterIP does not** ❌ The correct answer is 'While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access'. This option is incorrect because NodePort Services do not automatically provision a cloud load balancer; that functionality is specific to a LoadBalancer Service, which may use NodePort as a foundation but requires cloud provider integration.
> - **D. ClusterIP Services expose the service externally via a virtual IP, but NodePort uses the physical IPs of the Pods** ❌ The correct answer is 'While both provide a stable cluster-internal IP, NodePort also exposes the service on a fixed port on every cluster node, allowing external access'. This option is incorrect because ClusterIP Services are designed for internal cluster access only and do not expose services externally, and NodePort routes traffic using node IPs and ports, not the physical IPs of individual Pods.

### 03 - KCNA Practice Exam 3 · Question 8
## Question 8

> [!question] Q8 · Container Orchestration / K8s Networking
> In Kubernetes, what is a service called when it is created without a ClusterIP?
>
> - [ ] A. Stateless Service
> - [ ] B. Headless Service
> - [ ] C. Anonymous Service
> - [ ] D. Clusterless Service

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Headless Service]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Headless Service**
>
> - **A. Stateless Service** ❌ The correct answer is `Headless Service`. This option is incorrect because a stateless service is not a specific type of service in Kubernetes. A stateless application is one that does not store any data, but this term does not relate to the creation of a service without a ClusterIP.
> - **B. Headless Service** ✅ This is the correct answer. In Kubernetes, a headless service is created by setting the clusterIP field to None. This type of service does not have a cluster IP address and does not perform load balancing or proxying. Instead, it allows pods to be accessed directly using their pod IPs.
> - **C. Anonymous Service** ❌ The correct answer is `Headless Service`. This option is incorrect because an anonymous service is not a valid term in Kubernetes. While the name might suggest a service without an identity, this is not a recognized concept in Kubernetes.
> - **D. Clusterless Service** ❌ The correct answer is `Headless Service`. This option is incorrect because a clusterless service is not a valid term in Kubernetes. A cluster refers to a group of machines running Kubernetes, and a service is always created within the context of a cluster.

### 03 - KCNA Practice Exam 3 · Question 44
## Question 44

> [!question] Q44 · Container Orchestration / K8s Networking
> In Kubernetes NetworkPolicies, which pair of directions does the PolicyTypes field explicitly support for rule enforcement?
>
> - [ ] A. http and https
> - [ ] B. node and pod
> - [ ] C. ingress and egress
> - [ ] D. internal and external

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes NetworkPolicy]]

> [!success]- Answer & Explanation
> **Correct Answer: C. ingress and egress**
>
> - **A. http and https** ❌ The correct answer is `ingress and egress`. This option is incorrect because http and https are application-layer protocols, not directions for traffic enforcement; NetworkPolicies handle traffic flow directions like ingress and egress, not specific protocols.
> - **B. node and pod** ❌ The correct answer is `ingress and egress`. This option is incorrect because NetworkPolicies define traffic directions relative to pods (e.g., ingress for incoming traffic to a pod and egress for outgoing traffic), not between nodes and pods as abstract entities.
> - **C. ingress and egress** ✅ This is the correct answer. The PolicyTypes field in Kubernetes NetworkPolicies explicitly supports `Ingress` for incoming traffic rules and `Egress` for outgoing traffic rules, as documented in the official Kubernetes NetworkPolicies specification.
> - **D. internal and external** ❌ The correct answer is `ingress and egress`. This option is incorrect because Kubernetes does not use `internal` and `external` as standard direction types; NetworkPolicies rely on ingress and egress to enforce traffic policies, regardless of whether the source or destination is internal or external to the cluster.

### 03 - KCNA Practice Exam 3 · Question 46
## Question 46

> [!question] Q46 · Container Orchestration / K8s Networking
> How does the Container Network Interface (CNI) in Kubernetes relate to Network Policies?
>
> - [ ] A. The CNI is responsible for implementing the rules defined in Network Policies
> - [ ] B. Network Policies are used to configure the CNI plugins
> - [ ] C. The CNI replaces the need for Network Policies in Kubernetes
> - [ ] D. Network Policies manage storage networking, independent of CNI

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes NetworkPolicy]]

> [!success]- Answer & Explanation
> **Correct Answer: A. The CNI is responsible for implementing the rules defined in Network Policies**
>
> - **A. The CNI is responsible for implementing the rules defined in Network Policies** ✅ This is the correct answer. The Container Network Interface (CNI) in Kubernetes is a specification that defines how container runtime environments should interact with network providers. One of its key responsibilities is to implement the rules defined in Network Policies, which are used to control traffic flow between pods and services within a cluster. CNI plugins work together with Network Policies to enforce these rules, ensuring that only authorized communication occurs.
> - **B. Network Policies are used to configure the CNI plugins** ❌ The correct answer is 'The CNI is responsible for implementing the rules defined in Network Policies'. This option is incorrect because it suggests that Network Policies are used to configure CNI plugins directly, which is not their primary function. While some configuration may overlap, Network Policies primarily focus on defining network traffic rules rather than configuring the underlying networking infrastructure provided by CNI.
> - **C. The CNI replaces the need for Network Policies in Kubernetes** ❌ The correct answer is 'The CNI is responsible for implementing the rules defined in Network Policies'. This option is incorrect because it implies that the CNI makes Network Policies unnecessary, which is not true. Both components serve distinct purposes within a Kubernetes cluster: CNI focuses on providing network connectivity to containers, while Network Policies focus on controlling and securing network traffic between pods.
> - **D. Network Policies manage storage networking, independent of CNI** ❌ The correct answer is 'The CNI is responsible for implementing the rules defined in Network Policies'. This option is incorrect because it inaccurately suggests that Network Policies are related to storage networking. In reality, Network Policies in Kubernetes specifically deal with managing network traffic at the pod level, not storage networking. Storage networking would involve different components and configurations.

### 03 - KCNA Practice Exam 3 · Question 52
## Question 52

> [!question] Q52 · Container Orchestration / K8s Networking
> To achieve consistent DNS naming for pods managed by a StatefulSet in Kubernetes, what additional Kubernetes resource should you use?
>
> - [ ] A. ConfigMap
> - [ ] B. Ingress Controller
> - [ ] C. Headless Service
> - [ ] D. Horizontal Pod Autoscaler

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Headless Service]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Headless Service**
>
> - **A. ConfigMap** ❌ The correct answer is `Headless Service`. This option is incorrect because a ConfigMap is used to store and manage configuration data that can be used by pods, but it does not provide DNS naming for pods. While a ConfigMap can be used in conjunction with other resources to achieve consistent DNS naming, it is not the primary resource responsible for this functionality.
> - **B. Ingress Controller** ❌ The correct answer is `Headless Service`. This option is incorrect because an Ingress Controller is used to manage incoming HTTP requests and route them to appropriate services within a Kubernetes cluster. While an Ingress Controller can provide load balancing and routing capabilities, it does not provide DNS naming for pods.
> - **C. Headless Service** ✅ This is the correct answer. A Headless Service is a type of service in Kubernetes that allows you to access a pod using a DNS name without exposing the pod directly to the outside world. By creating a Headless Service, you can achieve consistent DNS naming for pods managed by a StatefulSet, which ensures that each pod has a unique and predictable DNS name.
> - **D. Horizontal Pod Autoscaler** ❌ The correct answer is `Headless Service`. This option is incorrect because a Horizontal Pod Autoscaler (HPA) is used to automatically scale the number of replicas of a pod based on CPU utilization or other metrics. While an HPA can help manage the size of a deployment, it does not provide DNS naming for pods.

### 03 - KCNA Practice Exam 3 · Question 55
## Question 55

> [!question] Q55 · Container Orchestration / K8s Networking
> Which statement is true about Ingress in Kubernetes in relation to the routing of traffic?
>
> - [ ] A. Ingress can only route traffic based on the URL path
> - [ ] B. Ingress is incapable of providing TLS termination
> - [ ] C. Ingress routes external HTTP and HTTPS traffic to services within the cluster
> - [ ] D. Ingress is primarily used for internal cluster communications

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Ingress]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Ingress routes external HTTP and HTTPS traffic to services within the cluster**
>
> - **A. Ingress can only route traffic based on the URL path** ❌ The correct answer is 'Ingress routes external HTTP and HTTPS traffic to services within the cluster'. This option is incorrect because it only partially describes the capabilities of Ingress. While it is true that Ingress can route traffic based on the URL path, this statement does not fully capture its functionality.
> - **B. Ingress is incapable of providing TLS termination** ❌ The correct answer is 'Ingress routes external HTTP and HTTPS traffic to services within the cluster'. This option is incorrect because it is actually false. Ingress is capable of providing TLS termination, which allows for secure communication between clients and the cluster.
> - **C. Ingress routes external HTTP and HTTPS traffic to services within the cluster** ✅ This is the correct answer. Ingress in Kubernetes provides a way to route external HTTP and HTTPS traffic to services within the cluster. It acts as an entry point for incoming requests and can be configured to direct traffic based on various rules, including URL paths, hostnames, and more.
> - **D. Ingress is primarily used for internal cluster communications** ❌ The correct answer is 'Ingress routes external HTTP and HTTPS traffic to services within the cluster'. This option is incorrect because it misrepresents the primary use of Ingress. While internal cluster communications are important, Ingress is specifically designed to manage incoming traffic from outside the cluster.

### 03 - KCNA Practice Exam 3 · Question 57
## Question 57

> [!question] Q57 · Container Orchestration / K8s Networking
> When executing `kubectl port-forward pod/my-app 8080:80`, which mechanism handles the traffic routing between your local machine and the pod?
>
> - [ ] A. Direct TCP tunnel via the Kubernetes API server
> - [ ] B. ClusterIP service dynamically created on port 8080
> - [ ] C. Ingress controller mapping localhost to pod IP
> - [ ] D. DaemonSet proxying requests through worker nodes

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[kubectl port-forward]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Direct TCP tunnel via the Kubernetes API server**
>
> - **A. Direct TCP tunnel via the Kubernetes API server** ✅ This is the correct answer. The `kubectl port-forward` command establishes a direct TCP tunnel from your local machine to the target pod through the Kubernetes API server, which proxies the connection to the kubelet on the node hosting the pod.
> - **B. ClusterIP service dynamically created on port 8080** ❌ The correct answer is `Direct TCP tunnel via the Kubernetes API server`. This option is incorrect because `kubectl port-forward` does not create any Kubernetes service objects; it establishes a direct tunnel without involving ClusterIP services.
> - **C. Ingress controller mapping localhost to pod IP** ❌ The correct answer is `Direct TCP tunnel via the Kubernetes API server`. This option is incorrect because Ingress controllers manage external HTTP/S traffic to services and are not involved in the port-forwarding mechanism, which operates at the TCP level without Ingress resources.
> - **D. DaemonSet proxying requests through worker nodes** ❌ The correct answer is `Direct TCP tunnel via the Kubernetes API server`. This option is incorrect because DaemonSets are not used in port-forwarding; the connection is directly managed by the API server and kubelet, without requiring node-level proxy pods.

### 03 - KCNA Practice Exam 3 · Question 63
## Question 63

> [!question] Q63 · Container Orchestration / K8s Networking
> Which of these options is a Service Mesh implementation specifically designed for Kubernetes, known for its simplicity and ease of use?
>
> - [ ] A. Linkerd
> - [ ] B. Helm
> - [ ] C. Kubernetes Dashboard
> - [ ] D. Knative

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Linkerd**
>
> - **A. Linkerd** ✅ This is the correct answer. Linkerd is a Service Mesh implementation specifically designed for Kubernetes, known for its simplicity and ease of use. It provides features such as traffic management, security, and observability, making it an attractive choice for developers and operators.
> - **B. Helm** ❌ The correct answer is `Linkerd`. This option is incorrect because Helm is a package manager for Kubernetes, not a Service Mesh implementation. While Helm can be used to install and manage Linkerd, it does not provide the same functionality as a Service Mesh.
> - **C. Kubernetes Dashboard** ❌ The correct answer is `Linkerd`. This option is incorrect because Kubernetes Dashboard is a web-based user interface for managing Kubernetes resources, not a Service Mesh implementation. It provides a graphical interface for interacting with Kubernetes clusters, but does not provide features such as traffic management or security.
> - **D. Knative** ❌ The correct answer is `Linkerd`. This option is incorrect because Knative is an open-source platform for building and deploying serverless applications on Kubernetes, not a Service Mesh implementation. While Knative can be used to build scalable and event-driven applications, it does not provide the same level of traffic management or security as a Service Mesh.

### 04 - KCNA Practice Exam 4 · Question 10
## Question 10

> [!question] Q10 · Container Orchestration / K8s Networking
> In Kubernetes, what does Service Discovery refer to?
>
> - [ ] A. A process for automatically scaling applications based on demand
> - [ ] B. A system that allows services to locate and communicate with each other on the network
> - [ ] C. A tool for managing persistent storage for services
> - [ ] D. A strategy for distributing network traffic evenly among services

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A system that allows services to locate and communicate with each other on the network**
>
> - **A. A process for automatically scaling applications based on demand** ❌ The correct answer is 'a system that allows services to locate and communicate with each other on the network'. This option is incorrect because it refers to a process of automatically scaling applications based on demand, which is actually related to Horizontal Pod Autoscaling (HPA) in Kubernetes. Service Discovery is not directly related to scaling applications.
> - **B. A system that allows services to locate and communicate with each other on the network** ✅ This is the correct answer. In Kubernetes, Service Discovery refers to the process by which services can locate and communicate with each other on the network. This is achieved through the use of Services, which provide a stable IP address and DNS name for accessing pods that are running in the cluster. This allows services to be decoupled from specific pod instances and enables communication between services.
> - **C. A tool for managing persistent storage for services** ❌ The correct answer is 'a system that allows services to locate and communicate with each other on the network'. This option is incorrect because it refers to a tool for managing persistent storage for services, which is actually related to Persistent Volumes (PVs) and StatefulSets in Kubernetes. Service Discovery is not directly related to managing storage.
> - **D. A strategy for distributing network traffic evenly among services** ❌ The correct answer is 'a system that allows services to locate and communicate with each other on the network'. This option is incorrect because it refers to a strategy for distributing network traffic evenly among services, which is actually related to Ingress Controllers and Load Balancing in Kubernetes. While Service Discovery does enable communication between services, it is not directly responsible for distributing network traffic.

### 04 - KCNA Practice Exam 4 · Question 12
## Question 12

> [!question] Q12 · Container Orchestration / K8s Networking
> Which Kubernetes component is responsible for exposing applications running on a set of Pods as a network service?
>
> - [ ] A. Deployment
> - [ ] B. Service
> - [ ] C. Ingress
> - [ ] D. ConfigMap

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Service**
>
> - **A. Deployment** ❌ The correct answer is `Service`. This option is incorrect because Deployment is a Kubernetes component that manages the rollout of new versions of an application, but it does not expose applications as network services. Deployments are responsible for scaling and managing Pods, but they do not provide a way to access the application from outside the cluster.
> - **B. Service** ✅ This is the correct answer. A Service in Kubernetes is a resource that provides a stable IP address and DNS name for accessing an application running on a set of Pods. It acts as a network proxy, routing traffic to the appropriate Pod, allowing applications to be exposed to the outside world.
> - **C. Ingress** ❌ The correct answer is `Service`. This option is incorrect because Ingress is a Kubernetes component that manages incoming HTTP requests and routes them to the correct Service. While Ingress does provide a way to access an application from outside the cluster, it relies on Services to expose the application as a network service in the first place.
> - **D. ConfigMap** ❌ The correct answer is `Service`. This option is incorrect because ConfigMap is a Kubernetes component that stores configuration data for applications, but it does not expose applications as network services. ConfigMaps provide a way to decouple configuration from code, but they do not play a role in exposing applications to the outside world.

### 04 - KCNA Practice Exam 4 · Question 14
## Question 14

> [!question] Q14 · Container Orchestration / K8s Networking
> In Kubernetes, what modification is made to a ClusterIP service to create a headless service?
>
> - [ ] A. Setting the ClusterIP to `None`
> - [ ] B. Changing the service type to NodePort
> - [ ] C. Enabling session affinity
> - [ ] D. Assigning an external IP address

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Headless Service]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Setting the ClusterIP to `None`**
>
> - **A. Setting the ClusterIP to `None`** ✅ This is the correct answer. To create a headless service in Kubernetes, you need to set the clusterIP field of the Service object to `None`. This tells Kubernetes not to allocate an IP address for the Service, effectively making it headless. A headless service allows you to access pods directly without going through a load balancer or proxy.
> - **B. Changing the service type to NodePort** ❌ The correct answer is 'Setting the ClusterIP to `None`'. This option is incorrect because changing the service type to NodePort only exposes the service on each node's IP address at a specific port, but it does not make the service headless. NodePort services still have a cluster IP and can be accessed through that IP.
> - **C. Enabling session affinity** ❌ The correct answer is 'Setting the ClusterIP to `None`'. This option is incorrect because enabling session affinity (also known as sticky sessions or session persistence) only ensures that subsequent requests from a client are directed to the same pod, but it does not affect the service's cluster IP. Session affinity can be used with both headless and non-headless services.
> - **D. Assigning an external IP address** ❌ The correct answer is 'Setting the ClusterIP to `None`'. This option is incorrect because assigning an external IP address only allows access to the service from outside the cluster, but it does not make the service headless. External IPs are typically used in conjunction with LoadBalancer or NodePort services.

### 04 - KCNA Practice Exam 4 · Question 16
## Question 16

> [!question] Q16 · Container Orchestration / K8s Networking
> When the kubectl expose command is used in Kubernetes, which component is created?
>
> - [ ] A. Deployment
> - [ ] B. Service
> - [ ] C. Pod
> - [ ] D. ReplicaSet

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Service**
>
> - **A. Deployment** ❌ The correct answer is `Service`. This option is incorrect because kubectl expose does not create a Deployment. A Deployment is a Kubernetes resource that manages the rollout of new versions of an application, but it is not directly related to exposing a service.
> - **B. Service** ✅ This is the correct answer. When you run kubectl expose, it creates a Service, which is a Kubernetes resource that provides a network identity and load balancing for accessing one or more pods. The expose command takes an existing pod or replication controller and creates a new Service that exposes the specified port.
> - **C. Pod** ❌ The correct answer is `Service`. This option is incorrect because kubectl expose does not create a Pod. A Pod is the basic execution unit in Kubernetes, representing a single instance of a running application, but it is not what is created by the expose command.
> - **D. ReplicaSet** ❌ The correct answer is `Service`. This option is incorrect because kubectl expose does not create a ReplicaSet. A ReplicaSet is a Kubernetes resource that ensures a specified number of replicas (i.e., copies) of a Pod are running at any given time, but it is not directly related to exposing a service.

### 04 - KCNA Practice Exam 4 · Question 39
## Question 39

> [!question] Q39 · Container Orchestration / K8s Networking
> In Kubernetes, what primary benefit is achieved by implementing NetworkPolicy resources?
>
> - [ ] A. Increased storage efficiency for pod data
> - [ ] B. Enhanced load balancing across services
> - [ ] C. Controlled and restricted network traffic flows between pods as required
> - [ ] D. Automated scaling of pod resources based on network usage

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes NetworkPolicy]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Controlled and restricted network traffic flows between pods as required**
>
> - **A. Increased storage efficiency for pod data** ❌ The correct answer is 'Controlled and restricted network traffic flows between pods as required'. This option is incorrect because NetworkPolicy resources in Kubernetes do not directly impact storage efficiency. Storage efficiency is more related to Persistent Volumes, StatefulSets, and other storage-related concepts.
> - **B. Enhanced load balancing across services** ❌ The correct answer is 'Controlled and restricted network traffic flows between pods as required'. This option is incorrect because load balancing across services is primarily achieved through the use of Services and Ingress resources in Kubernetes, not NetworkPolicy. While NetworkPolicies can control traffic flow, they do not directly impact load balancing.
> - **C. Controlled and restricted network traffic flows between pods as required** ✅ This is the correct answer. Implementing NetworkPolicy resources in Kubernetes allows for controlled and restricted network traffic flows between pods as required. By defining a NetworkPolicy, you can specify which pods are allowed to communicate with each other, and under what conditions. This provides an additional layer of security and isolation within your cluster.
> - **D. Automated scaling of pod resources based on network usage** ❌ The correct answer is 'Controlled and restricted network traffic flows between pods as required'. This option is incorrect because automated scaling of pod resources based on network usage is not a primary benefit of NetworkPolicy resources. While Kubernetes does provide features like Horizontal Pod Autoscaling (HPA), which can scale pods based on CPU utilization or other metrics, this is not directly related to NetworkPolicies.

### 04 - KCNA Practice Exam 4 · Question 41
## Question 41

> [!question] Q41 · Container Orchestration / K8s Networking
> In Kubernetes, how do Network Policies behave when multiple policies are applied to the same set of pods?
>
> - [ ] A. They override each other, with the latest policy taking precedence
> - [ ] B. They are additive, where each additional policy further restricts allowed traffic
> - [ ] C. Only the most permissive policy is applied
> - [ ] D. They cause a conflict and result in an error

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes NetworkPolicy]]

> [!success]- Answer & Explanation
> **Correct Answer: B. They are additive, where each additional policy further restricts allowed traffic**
>
> - **A. They override each other, with the latest policy taking precedence** ❌ The correct answer is 'They are additive, where each additional policy further restricts allowed traffic'. This option is incorrect because Network Policies do not override each other. Instead, they work together to define the overall network traffic rules for a set of pods.
> - **B. They are additive, where each additional policy further restricts allowed traffic** ✅ This is the correct answer. In Kubernetes, when multiple Network Policies are applied to the same set of pods, they are additive. This means that each additional policy further restricts allowed traffic. The policies do not override each other; instead, they work together to define the overall network traffic rules for a set of pods.
> - **C. Only the most permissive policy is applied** ❌ The correct answer is 'They are additive, where each additional policy further restricts allowed traffic'. This option is incorrect because Network Policies do not simply apply the most permissive policy. Instead, they combine to create an overall set of rules that govern network traffic for a set of pods.
> - **D. They cause a conflict and result in an error** ❌ The correct answer is 'They are additive, where each additional policy further restricts allowed traffic'. This option is incorrect because multiple Network Policies applied to the same set of pods do not cause a conflict or result in an error. Instead, they work together to define the overall network traffic rules for a set of pods.

### 04 - KCNA Practice Exam 4 · Question 50
## Question 50

> [!question] Q50 · Container Orchestration / K8s Networking
> What are common components found in a service mesh implementation?
>
> - [ ] A. Data plane and Control plane
> - [ ] B. Pod and Node
> - [ ] C. Deployment and ReplicaSet
> - [ ] D. ConfigMap and Secret

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Data plane and Control plane**
>
> - **A. Data plane and Control plane** ✅ This is the correct answer. In a service mesh implementation, there are two primary components: the data plane and the control plane. The data plane refers to the proxies that intercept and manage traffic between services, while the control plane manages the configuration and behaviour of the data plane. Examples of service meshes include Istio, Linkerd, and Envoy.
> - **B. Pod and Node** ❌ The correct answer is `Data plane and Control plane`. This option is incorrect because Pod and Node are components of a Kubernetes cluster, not a service mesh implementation. A Pod represents a logical host in a Kubernetes cluster, while a Node is a machine (physical or virtual) that runs one or more Pods.
> - **C. Deployment and ReplicaSet** ❌ The correct answer is `Data plane and Control plane`. This option is incorrect because Deployment and ReplicaSet are also components of a Kubernetes cluster, not a service mesh implementation. A Deployment manages the rollout of new versions of an application, while a ReplicaSet ensures a specified number of replicas (i.e., copies) of a Pod are running at any given time.
> - **D. ConfigMap and Secret** ❌ The correct answer is `Data plane and Control plane`. This option is incorrect because ConfigMap and Secret are Kubernetes resources used to store configuration data and sensitive information, respectively. While they may be used in conjunction with a service mesh, they are not components of the service mesh itself.

### 04 - KCNA Practice Exam 4 · Question 52
## Question 52

> [!question] Q52 · Container Orchestration / K8s Networking
> In Kubernetes, when would you use co-located containers within a single Pod, specifically in a sidecar pattern?
>
> - [ ] A. When each container in the Pod requires separate persistent storage
> - [ ] B. When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container
> - [ ] C. When containers need to be scaled independently based on their resource usage
> - [ ] D. When each container in the Pod must communicate with external services separately

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Sidecar Pattern]]

> [!success]- Answer & Explanation
> **Correct Answer: B. When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container**
>
> - **A. When each container in the Pod requires separate persistent storage** ❌ The correct answer is 'When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container'. This option is incorrect because using co-located containers within a single Pod does not necessarily imply separate persistent storage requirements. In fact, containers in the same Pod can share volumes and communicate with each other more easily.
> - **B. When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container** ✅ This is the correct answer. The sidecar pattern is a common use case for co-located containers within a single Pod. The sidecar container provides auxiliary support to the main application container, such as logging, monitoring, or configuration management. By running these containers together in the same Pod, you can simplify communication and resource sharing between them.
> - **C. When containers need to be scaled independently based on their resource usage** ❌ The correct answer is 'When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container'. This option is incorrect because co-located containers within a single Pod are not designed for independent scaling. In fact, all containers in a Pod are scaled together as a single unit. If you need to scale containers independently based on their resource usage, you would typically use separate Pods or Deployments.
> - **D. When each container in the Pod must communicate with external services separately** ❌ The correct answer is 'When the sidecar container provides auxiliary support, like logging or monitoring, to the main application container'. This option is incorrect because co-located containers within a single Pod do not necessarily require separate communication with external services. In fact, all containers in a Pod share the same network namespace and can communicate with each other and external services using the same IP address.

### 04 - KCNA Practice Exam 4 · Question 58
## Question 58

> [!question] Q58 · Container Orchestration / K8s Networking
> In a Kubernetes platform where multiple application teams share the same data-plane, you are planning to move from classic Ingress resources to the Gateway API. Which benefit of Gateway API best addresses separation of concerns and safer multi-tenant traffic management in this scenario?
>
> - [ ] A. Using annotations on Ingress resources to configure all load balancer behavior per application team
> - [ ] B. Relying on a single cluster-wide NetworkPolicy object to isolate traffic between tenants
> - [ ] C. Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration
> - [ ] D. Replacing Ingress with Service type LoadBalancer for every application namespace

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration**
>
> - **A. Using annotations on Ingress resources to configure all load balancer behavior per application team** ❌ The correct answer is 'Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration'. This option is incorrect because annotations on Ingress still mix infra and app concerns on one object and remain implementation-specific, making multi-tenant governance harder
> - **B. Relying on a single cluster-wide NetworkPolicy object to isolate traffic between tenants** ❌ The correct answer is 'Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration'. This option is incorrect because NetworkPolicy controls pod-to-pod network flows, not L4/L7 gateway configuration or shared load balancer governance
> - **C. Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration** ✅ This is the correct answer. Gateway API introduces a role-oriented resource model where infra teams manage GatewayClass and Gateway objects while application teams attach HTTPRoute and other Route resources, enabling safe multi-tenant sharing of data-plane components with clear boundaries
> - **D. Replacing Ingress with Service type LoadBalancer for every application namespace** ❌ The correct answer is 'Introducing role-oriented resources like GatewayClass, Gateway and Route to separate infra ownership from application routing configuration'. This option is incorrect because exposing each Service with its own LoadBalancer increases cost and does not provide the shared, policy-driven, multi-tenant gateway model that Gateway API offers

### 04 - KCNA Practice Exam 4 · Question 60
## Question 60

> [!question] Q60 · Container Orchestration / K8s Networking
> In Kubernetes, what is the primary responsibility of a CNI plugin?
>
> - [ ] A. Allowing communication between containers inside the same Pod
> - [ ] B. Facilitating Pod-to-Pod networking across different nodes
> - [ ] C. Enabling API server communication with kubelets
> - [ ] D. Supporting Pod networking only on a single worker node

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Container Network Interface (CNI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Facilitating Pod-to-Pod networking across different nodes**
>
> - **A. Allowing communication between containers inside the same Pod** ❌ The correct answer is `Facilitating Pod-to-Pod networking across different nodes`. Communication between containers in the same Pod does not require a CNI plugin. Containers inside one Pod share the same network namespace, which means they can connect to each other using localhost. This is handled by default without invoking any external networking layer.
> - **B. Facilitating Pod-to-Pod networking across different nodes** ✅ This is the correct answer. CNI (Container Network Interface) plugins are designed to provide networking so that Pods can communicate with each other across multiple nodes in a Kubernetes cluster. Each Pod receives its own unique IP address, and the CNI ensures traffic can be routed between Pods regardless of the host they are running on.
> - **C. Enabling API server communication with kubelets** ❌ The correct answer is `Facilitating Pod-to-Pod networking across different nodes`. The communication between kubelets and the API server is part of the Kubernetes control plane and not handled by the CNI. This channel uses TLS-secured connections and cluster configuration, not Pod networking.
> - **D. Supporting Pod networking only on a single worker node** ❌ The correct answer is `Facilitating Pod-to-Pod networking across different nodes`. While a Pod can communicate with others on the same node, this is not the primary function of the CNI. Basic local networking is possible without it, but Kubernetes requires CNIs to enable seamless networking that spans across multiple nodes in the cluster.

### 05 - KCNA Practice Exam 5 · Question 22
## Question 22

> [!question] Q22 · Container Orchestration / K8s Networking
> Which of the following describes the Kubernetes ClusterIP service?
>
> - [ ] A. Exposes an application on a static port across all nodes using their individual IP addresses
> - [ ] B. Automatically provisions an external load balancer to direct traffic to backend pods
> - [ ] C. Maps a service to an external DNS name for resolution outside the Kubernetes network
> - [ ] D. Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment**
>
> - **A. Exposes an application on a static port across all nodes using their individual IP addresses** ❌ The correct answer is 'Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment'. This option is incorrect because it describes a NodePort service, which opens a specific port on every node in the cluster and forwards traffic to the target pods. NodePort builds on top of ClusterIP but adds external accessibility through node IP addresses.
> - **B. Automatically provisions an external load balancer to direct traffic to backend pods** ❌ The correct answer is 'Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment'. This option is incorrect because it describes a LoadBalancer service, which integrates with cloud provider load balancers to expose services externally. LoadBalancer builds on top of both ClusterIP and NodePort.
> - **C. Maps a service to an external DNS name for resolution outside the Kubernetes network** ❌ The correct answer is 'Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment'. This option is incorrect because it describes an ExternalName service, which maps a service to an external DNS name using a CNAME record. ExternalName services do not use selectors or cluster IPs and serve a fundamentally different purpose from ClusterIP.
> - **D. Provides an internal virtual IP address only reachable by workloads within the Kubernetes environment** ✅ This is the correct answer. A ClusterIP service is the default Kubernetes service type. It assigns a virtual IP address that is only accessible from within the cluster, allowing pods and other internal workloads to communicate with the service. It does not expose the service to external traffic.

### 05 - KCNA Practice Exam 5 · Question 24
## Question 24

> [!question] Q24 · Container Orchestration / K8s Networking
> A developer has configured a Kubernetes Service to route traffic to their application. The service makes use of Kubernetes EndpointSlices that contain IP addresses pointing to the which type of Kubernetes Object?
>
> - [ ] A. Pod
> - [ ] B. Node
> - [ ] C. Deployment
> - [ ] D. Container

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Endpoints and EndpointSlice]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Pod**
>
> - **A. Pod** ✅ This is the correct answer. EndpointSlices contain IP addresses that directly reference Pods, as Pods are the actual endpoints that run application instances and receive traffic based on the Service's selector.
> - **B. Node** ❌ The correct answer is `Pod`. This option is incorrect because Nodes are the worker machines that host Pods, but EndpointSlices do not point to Node IPs; they specifically target Pod IPs for service routing.
> - **C. Deployment** ❌ The correct answer is `Pod`. This option is incorrect because Deployments are abstractions that manage Pod replicas but do not have their own IP addresses; EndpointSlices reference the underlying Pods, not the Deployment itself.
> - **D. Container** ❌ The correct answer is `Pod`. This option is incorrect because containers are components within Pods, and Kubernetes assigns IP addresses at the Pod level, not to individual containers; EndpointSlices use these Pod IPs.

### 05 - KCNA Practice Exam 5 · Question 26
## Question 26

> [!question] Q26 · Container Orchestration / K8s Networking
> What are the primary modes of service discovery within a Kubernetes cluster?
>
> - [ ] A. Load Balancers and Ingress Controllers
> - [ ] B. Environment Variables and DNS
> - [ ] C. ConfigMaps and Secrets
> - [ ] D. Volumes and PersistentVolumeClaims

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service Discovery and CoreDNS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Environment Variables and DNS**
>
> - **A. Load Balancers and Ingress Controllers** ❌ The correct answer is `Environment Variables and DNS`. This option is incorrect because Load Balancers and Ingress Controllers are primarily used for exposing services to external traffic, not for service discovery within a Kubernetes cluster. While they do play a role in routing traffic to services, they are not the primary modes of service discovery.
> - **B. Environment Variables and DNS** ✅ This is the correct answer. Environment Variables and DNS are the primary modes of service discovery within a Kubernetes cluster. When a pod is created, Kubernetes automatically configures environment variables for the pod's container that point to other services running in the same namespace. Additionally, Kubernetes provides a built-in DNS service that allows pods to discover and communicate with each other using DNS names.
> - **C. ConfigMaps and Secrets** ❌ The correct answer is `Environment Variables and DNS`. This option is incorrect because ConfigMaps and Secrets are used for storing and managing configuration data and sensitive information, respectively. While they can be used to store information about services, they are not the primary modes of service discovery within a Kubernetes cluster.
> - **D. Volumes and PersistentVolumeClaims** ❌ The correct answer is `Environment Variables and DNS`. This option is incorrect because Volumes and PersistentVolumeClaims are used for persisting data across pod restarts and providing access to shared storage, respectively. They do not play a role in service discovery within a Kubernetes cluster.

### 05 - KCNA Practice Exam 5 · Question 56
## Question 56

> [!question] Q56 · Container Orchestration / K8s Networking
> In a default Kubernetes cluster with CoreDNS enabled, how are Service resources exposed through the internal DNS, and how do namespaces influence the DNS names that pods use to reach a Service?
>
> - [ ] A. Each Service automatically gets a DNS record pointing directly to all node IPs, using the pattern service-name.node.cluster.local, and namespaces are ignored
> - [ ] B. Services are not integrated with Kubernetes DNS, so pods must use Service IP addresses or environment variables instead of DNS names
> - [ ] C. Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace
> - [ ] D. Each pod registers its own DNS name and Services just query DNS to discover pod IPs, so there is no DNS record for the Service itself

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Service Discovery and CoreDNS]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace**
>
> - **A. Each Service automatically gets a DNS record pointing directly to all node IPs, using the pattern service-name.node.cluster.local, and namespaces are ignored** ❌ The correct answer is 'Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace'. This option is incorrect because DNS records for Services do not point to node IPs and namespaces are not ignored; namespaces are part of the fully qualified Service DNS name
> - **B. Services are not integrated with Kubernetes DNS, so pods must use Service IP addresses or environment variables instead of DNS names** ❌ The correct answer is 'Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace'. This option is incorrect because Services are tightly integrated with cluster DNS, and pods are expected to use DNS names rather than raw Service IPs
> - **C. Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace** ✅ This is the correct answer. Kubernetes creates DNS records for each Service following a naming convention that includes the Service name and its namespace, such as service-name.namespace.svc.cluster.local, resolving to the Service's virtual IP; within the same namespace, pods can use just service-name or service-name:port thanks to DNS search paths
> - **D. Each pod registers its own DNS name and Services just query DNS to discover pod IPs, so there is no DNS record for the Service itself** ❌ The correct answer is 'Kubernetes automatically creates DNS records that map names like service-name.namespace.svc.cluster.local to the Service's virtual IP, and pods can use shorter names like service-name for Services in the same namespace'. This option is incorrect because DNS records are created for Services, not just for individual pods, and Services are the primary stable DNS targets

### 05 - KCNA Practice Exam 5 · Question 59
## Question 59

> [!question] Q59 · Container Orchestration / K8s Networking
> What is the primary function of the Gateway API within Kubernetes clusters?
>
> - [ ] A. To automate scaling decisions for workloads based on network metrics
> - [ ] B. To encrypt network traffic between pods using mutual TLS authentication
> - [ ] C. To manage internal DNS resolution for service discovery across namespaces
> - [ ] D. To provide a framework for controlling request routing to Kubernetes services

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: D. To provide a framework for controlling request routing to Kubernetes services**
>
> - **A. To automate scaling decisions for workloads based on network metrics** ❌ The correct answer is 'To provide a framework for controlling request routing to Kubernetes services'. This option is incorrect because automating scaling decisions is handled by the Horizontal Pod Autoscaler or similar Kubernetes components, which use metrics for scaling, not the Gateway API.
> - **B. To encrypt network traffic between pods using mutual TLS authentication** ❌ The correct answer is 'To provide a framework for controlling request routing to Kubernetes services'. This option is incorrect because encrypting network traffic with mutual TLS is managed by service meshes (e.g., Istio) or network policies, not the Gateway API, which focuses on routing.
> - **C. To manage internal DNS resolution for service discovery across namespaces** ❌ The correct answer is 'To provide a framework for controlling request routing to Kubernetes services'. This option is incorrect because internal DNS resolution for service discovery is handled by Kubernetes' built-in DNS service (e.g., CoreDNS), not the Gateway API.
> - **D. To provide a framework for controlling request routing to Kubernetes services** ✅ This is the correct answer. The Gateway API is designed to standardize and manage traffic routing for Kubernetes services, including HTTP, TCP, and UDP traffic, as documented in the official Kubernetes Gateway API specifications.

### 05 - KCNA Practice Exam 5 · Question 62
## Question 62

> [!question] Q62 · Container Orchestration / K8s Networking
> In Kubernetes, what is the primary function of a CNI (Container Network Interface) plugin?
>
> - [ ] A. Allow containers inside the same Pod to share a localhost network
> - [ ] B. Enable Pods on separate nodes to communicate with each other
> - [ ] C. Provide secure communication between the kubelet and the API server
> - [ ] D. Handle traffic routing only for Pods scheduled on the same node

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Container Network Interface (CNI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Enable Pods on separate nodes to communicate with each other**
>
> - **A. Allow containers inside the same Pod to share a localhost network** ❌ The correct answer is `Enable Pods on separate nodes to communicate with each other`.
>   Containers inside the same Pod already share the same network namespace. This means they can communicate over localhost without requiring any external networking setup. CNI does not play a role here since no cross-node routing is required.
> - **B. Enable Pods on separate nodes to communicate with each other** ✅ This is the correct answer.
>   CNI plugins in Kubernetes are responsible for assigning IP addresses to Pods and ensuring that Pods can seamlessly communicate across different nodes. Without the CNI, Pods would only be able to reach others on the same host. The plugin establishes standardized cross-node networking, allowing Kubernetes applications to scale properly across clusters.
> - **C. Provide secure communication between the kubelet and the API server** ❌ The correct answer is `Enable Pods on separate nodes to communicate with each other`.
>   Communication between the kubelet and the API server belongs to the Kubernetes control plane. This interaction is managed by certificates, authentication, and API mechanisms, not the CNI. The CNI's concern is Pod networking, not control plane traffic.
> - **D. Handle traffic routing only for Pods scheduled on the same node** ❌ The correct answer is `Enable Pods on separate nodes to communicate with each other`.
>   While local Pod-to-Pod networking on the same node can happen through the host's virtual networking setup, this does not require a full CNI plugin. The unique contribution of the CNI is in bridging communication between nodes, which is essential for cluster-wide Pod-to-Pod traffic.

### 05 - KCNA Practice Exam 5 · Question 64
## Question 64

> [!question] Q64 · Container Orchestration / K8s Networking
> In the context of cloud-native applications, which framework is recognised as the standardised interface specification for service meshes?
>
> - [ ] A. ServiceMeshInterface (SMI)
> - [ ] B. ServiceMeshArchitecture (SMA)
> - [ ] C. ServiceMeshProtocol (SMP)
> - [ ] D. ServiceMeshFramework (SMF)

#kcna/container-orchestration/networking

> [!tip] 知识图谱关联
> [[Service Mesh Interface (SMI)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ServiceMeshInterface (SMI)**
>
> - **A. ServiceMeshInterface (SMI)** ✅ This is the correct answer. The Service Mesh Interface (SMI) is a specification that defines a standardized interface for service meshes, allowing different service mesh implementations to be used interchangeably. It provides a common set of APIs and data models that can be used by applications and tools to interact with service meshes.
> - **B. ServiceMeshArchitecture (SMA)** ❌ The correct answer is `ServiceMeshInterface (SMI)`. This option is incorrect because there is no widely recognized framework called ServiceMeshArchitecture (SMA). While architecture is an important aspect of service mesh design, SMA is not a specific framework or specification that has gained industry-wide recognition.
> - **C. ServiceMeshProtocol (SMP)** ❌ The correct answer is `ServiceMeshInterface (SMI)`. This option is incorrect because there is no widely recognized framework called ServiceMeshProtocol (SMP). While protocols are an essential part of service mesh communication, SMP is not a specific protocol or specification that has gained industry-wide recognition.
> - **D. ServiceMeshFramework (SMF)** ❌ The correct answer is `ServiceMeshInterface (SMI)`. This option is incorrect because there is no widely recognized framework called ServiceMeshFramework (SMF). While frameworks are often used to implement service meshes, SMF is not a specific framework or specification that has gained industry-wide recognition.

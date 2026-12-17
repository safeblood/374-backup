# KCNA · Observability（可观测性）

> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。
> 本域包含 8 张原子知识卡片、17 道真题（含全部 4 个选项的逐项解析）。

## 第一部分：原子知识卡片

### Prometheus Metric Types

# Prometheus Metric Types · Prometheus 指标类型

> [!abstract] 一句话定义
> Prometheus 的四种官方客户端指标类型是 Counter、Gauge、Histogram 和 Summary，分别适合累计量、可增减瞬时值以及观测值分布分析。

## 核心要点
- **Counter**：累计计数，通常单调递增，进程重启等场景可重置；适合请求总数、错误总数和任务完成数，可配合 `rate()` 计算速率。
- **Gauge**：表示可升可降的当前瞬时值，适合队列长度、温度、内存使用量、CPU/内存使用率。
- **Histogram**：将观测值按 bucket 分桶计数，可计算分布和近似分位数，常用于请求延迟。
- **Summary**：在客户端计算观测值总和、计数和分位数，适合客户端侧延迟摘要。
- 计时和延迟需求通常选择 Histogram 或 Summary；表示当前待处理队列深度应选 Gauge，而不是只增 Counter。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - `Timer` 不是 Prometheus 官方四种指标类型之一。
> - `rate()` 是 PromQL 查询函数，不是指标类型；它通常用于计算 Counter 的每秒增长率。
> - Counter 不能表示会下降的队列长度，Histogram/Summary 也不是表示单一瞬时可增减值的普通 Gauge。
> - Summary 与 Histogram 都能分析分布，但实现与分位数计算方式不同。

## 知识图谱关联
- **基础依赖**：[[Prometheus]] — 指标类型由 Prometheus 采集、存储并通过 PromQL 查询。
- **相关概念**：[[Grafana]] — 将不同类型的指标趋势与分布进行可视化。
- **相关概念**：[[Horizontal Pod Autoscaler (HPA)]] — 可依据合适的指标理解工作负载，但队列深度需选用恰当类型。
- **易混对比**：[[Cloud Native Observability]] — 指标类型只解决 Metrics 的表达，不等同于完整可观测性。

## 相关题目（共 3 题）
- [[01 - KCNA Practice Exam 1#Question 14|Exam 1 Q14]]：识别 Counter、Gauge、Histogram、Summary 四种官方指标类型。
- [[02 - KCNA Practice Exam 2#Question 15|Exam 2 Q15]]：为可增可减的待处理队列长度选择 Gauge。
- [[05 - KCNA Practice Exam 5#Question 18|Exam 5 Q18]]：为温度、内存等任意增减瞬时值选择 Gauge。

### Cloud Native Observability

# Cloud Native Observability · 云原生可观测性三大支柱

> [!abstract] 一句话定义
> 可观测性是通过分析系统外部输出理解其内部状态的能力，经典三大数据支柱为 Logs、Metrics 和 Traces，并可结合 Events 等遥测信号。

## 核心要点
- **Logs（日志）**记录带时间戳的离散事件和详细上下文，适合查看具体错误与运行过程。
- **Metrics（指标）**以可聚合的数值时序衡量响应时间、错误率、吞吐量和资源使用，适合趋势分析与告警。
- **Traces（链路追踪）**通过 Span 与上下文传播记录单个请求跨服务的完整路径、依赖和耗时，便于定位跨服务瓶颈。
- **Events（事件）**表示重大状态变化或用户动作，但通常不具备 Trace 那样的跨组件调用链上下文。
- 性能、可靠性、可扩展性是系统质量属性；配置、优化、自动化、安全与合规是管理或治理活动，均不是三大数据支柱。
- 可观测性不仅是收集数据，还包括关联信号、形成上下文并支持对未知问题的探索。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 不要把 Performance/Reliability/Scalability 或 Configuration/Optimization/Automation 当作三大支柱。
> - Metrics 适合聚合数值趋势，Logs 偏离散消息，Events 偏状态变化，只有 Traces 专责请求跨服务完整路径。
> - 收集遥测不等于自动获得可观测性，还需要有效关联、查询和告警。

## 知识图谱关联
- **相关概念**：[[Distributed Tracing]] — 提供 Traces 的采集、传播和可视化分析。
- **相关概念**：[[Prometheus]] — 提供 Metrics 的采集、时序存储和告警。
- **相关概念**：[[Grafana]] — 将不同来源的遥测信号组织为可分析视图。
- **相关概念**：[[Site Reliability Engineering (SRE)]] — 使用可观测性度量 SLI、驱动告警和事件响应。

## 相关题目（共 2 题）
- [[03 - KCNA Practice Exam 3#Question 27|Exam 3 Q27]]：识别记录请求跨服务完整路径的 Traces 遥测信号。
- [[04 - KCNA Practice Exam 4#Question 25|Exam 4 Q25]]：考查 Logs、Metrics、Traces 三大可观测性支柱。

### Distributed Tracing

# Distributed Tracing · 分布式链路追踪与 OpenTelemetry

> [!abstract] 一句话定义
> 分布式链路追踪通过上下文传播和 Span 记录请求跨服务的完整路径、依赖与耗时，OpenTelemetry 则提供应用层埋点、采集和导出的开放标准。

## 核心要点
- 从用户请求入口到前端、后端和下游服务串联调用链，帮助定位跨服务延迟、错误和性能瓶颈。
- 通过 `trace_id` 关联同一请求，通过 `span_id`、父子关系和时间戳描述各组件操作。
- OpenTracing 与 OpenTelemetry 主要面向**应用层（Application Layer）**可观测性，通过 API/SDK 或自动埋点采集追踪数据，并可统一处理指标和日志信号。
- OpenTelemetry 支持将数据导出到不同后端；Jaeger、Zipkin 等可承担追踪后端、存储和可视化职责。
- Envoy 等服务网格代理能自动生成和转发 Span，但容器编排器本身不提供完整的端到端业务请求追踪。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - CI/CD 负责构建测试部署自动化，不是提供请求全链路可见性的类别。
> - Service Mesh 聚焦服务间通信与安全，虽可集成追踪，但不等同于专门的分布式追踪工具类别。
> - OpenTracing/OpenTelemetry 的主要目标不是服务器基础设施层、纯网络协议层或底层数据库存储系统。
> - Envoy 能生成追踪数据，但 Span 聚合与调用链查询需要 Jaeger 等后端。

## 知识图谱关联
- **基础依赖**：[[Cloud Native Observability]] — Traces 是理解跨服务请求路径的可观测性信号。
- **相关概念**：[[Envoy Proxy]] — 可作为数据平面产生和转发 Span。
- **相关概念**：[[Service Mesh]] — 与服务网格的遥测和流量治理能力互补。
- **易混对比**：[[Prometheus]] — Prometheus 聚合数值指标，不直接呈现单请求完整调用链。

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 12|Exam 1 Q12]]：选择提供微服务请求端到端可见性的分布式链路追踪。
- [[02 - KCNA Practice Exam 2#Question 11|Exam 2 Q11]]：识别 OpenTracing 与 OpenTelemetry 主要面向应用层可观测性。

### Prometheus

# Prometheus · Prometheus 监控告警系统

> [!abstract] 一句话定义
> Prometheus 是 CNCF 毕业的云原生监控系统，通过 HTTP 主动抓取指标，以本地时间序列数据库存储样本，并结合规则与 Alertmanager 提供告警。

## 核心要点
- 常用 pull/scrape 模型定期从 exporter 和应用的 HTTP 端点采集样本，也支持服务发现和多种集成方式。
- 内置 TSDB 将样本按时间序列持久化到本地磁盘，通过标签索引和分块压缩实现高效查询、存储与 retention 管理。
- 架构职责需区分：scrape 子系统负责 HTTP 采集，rules 引擎负责记录和告警规则计算，Alertmanager 负责告警分组、去重、静默与通知。
- PromQL 可查询和聚合指标；Grafana 通常用于可视化，不是 Prometheus 内置存储的组成部分。
- 在 Kubernetes 中广泛用于集群、节点、工作负载和应用性能监控。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 内置 TSDB 的核心是存储、索引和保留时间序列，不负责 HTTP 抓取、规则评估、通知发送或图表渲染。
> - Prometheus 的告警规则计算与 Alertmanager 的实际通知发送是不同组件职责。
> - Envoy 是流量代理，Istio 是服务网格，Helm 是应用包管理器，均不以监控告警为核心。

## 知识图谱关联
- **相关概念**：[[Prometheus Metric Types]] — 决定采集样本应如何表达计数、瞬时值与分布。
- **相关概念**：[[Grafana]] — 将 Prometheus 等指标数据构建为可视化仪表板。
- **相关概念**：[[kube-state-metrics]] — 为 Prometheus 提供 Kubernetes 对象状态指标。
- **易混对比**：[[Cloud Native Observability]] — Prometheus 主要覆盖 Metrics，完整可观测性还包括日志与链路追踪。

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 23|Exam 1 Q23]]：识别提供云原生监控与告警能力的 CNCF 项目 Prometheus。
- [[02 - KCNA Practice Exam 2#Question 17|Exam 2 Q17]]：区分 Prometheus 内置 TSDB 的存储索引职责与抓取、告警、可视化职责。

### Deployment Rollout Monitoring

# Deployment Rollout Monitoring · Deployment 滚动发布进度监控

> [!abstract] 一句话定义
> 使用 `kubectl rollout status deployment/<name>` 可持续跟踪标准 Deployment 的滚动更新，直到发布完成或出现需要处理的状态。

## 核心要点
- 标准命令为 `kubectl rollout status deployment/<name>`，可配合 `-n <namespace>` 指定命名空间。
- 发布成功后可用 `kubectl rollout history deployment/<name>` 查看修订记录。
- 若新版本异常，可用 `kubectl rollout undo deployment/<name>` 回滚到先前版本。
- `status` 关注当前滚动进度，`history` 关注历史修订，`undo` 执行回滚，三者职责不同。

```bash
kubectl rollout status deployment/web -n prod
kubectl rollout history deployment/web -n prod
kubectl rollout undo deployment/web -n prod
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - `kubectl get rollout`、`kubectl monitor deployment/...`、`kubectl track rollout` 都不是跟踪标准 Deployment 发布状态的有效命令。
> - `kubectl get deployment` 可查看资源摘要，但不等同于持续等待滚动发布完成。
> - `rollout undo` 用于回滚，不是查询当前进度。

## 知识图谱关联
- **基础依赖**：[[Rolling Update and Rollback]] — 提供滚动更新策略、修订历史与回滚机制。
- **相关概念**：[[Deployment]] — 被监控的 Kubernetes 工作负载对象。
- **相关概念**：[[kubectl Basics and Inspection]] — 提供发布状态检查所需的基础 kubectl 操作。
- **相关概念**：[[Site Reliability Engineering (SRE)]] — 发布状态与告警共同支撑变更风险控制。

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 13|Exam 2 Q13]]：选择实时跟踪 Deployment 滚动发布进度的 `kubectl rollout status`。

### Grafana

# Grafana · Grafana 可视化平台

> [!abstract] 一句话定义
> Grafana 是支持多数据源的可视化与仪表板平台，常与 Prometheus 配合，将指标和日志等数据展示为图表并辅助分析。

## 核心要点
- 可连接 Prometheus、日志后端、数据库等多种数据源，构建可定制的仪表板和可视化界面。
- 支持图表、变量、仪表盘模板与告警集成，便于跨组件观察趋势、比较异常和定位问题。
- Prometheus 主要承担指标采集、时序存储和告警计算，Grafana 更侧重查询展示与分析。
- Grafana 并非只支持 Prometheus，其价值在于统一呈现不同来源的运维和观测数据。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Jenkins 是 CI/CD 工具，Docker 是容器化平台，都不能替代 Grafana 的数据可视化能力。
> - Kubernetes Dashboard 是集群资源管理和基础监控界面，不等同于面向多数据源的通用可观测性仪表板。
> - Grafana 不负责代替 Prometheus 的 TSDB 抓取和存储职责。

## 知识图谱关联
- **相关概念**：[[Prometheus]] — 提供 Grafana 常用的指标数据源。
- **相关概念**：[[Prometheus Metric Types]] — 指标语义决定仪表板应采用的增长率、分位数或瞬时值展示方式。
- **相关概念**：[[kube-state-metrics]] — 提供可展示的 Kubernetes 对象状态指标。
- **相关概念**：[[Cloud Native Observability]] — Grafana 是多信号分析与呈现的一环。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 20|Exam 5 Q20]]：识别常与 Prometheus 配合进行数据可视化和分析的 Grafana。

### Kubernetes Cost Monitoring (KubeCost)

# Kubernetes Cost Monitoring (KubeCost) · Kubernetes 成本监控（KubeCost）

> [!abstract] 一句话定义
> KubeCost 是面向 Kubernetes 的成本监控与管理工具，将云支出分摊到命名空间、工作负载和 Pod，并提供资源优化建议。

## 核心要点
- 通过采集集群用量并结合云资源定价，提供支出可视化和成本分摊。
- 可识别闲置、过度配置等资源浪费，帮助团队按命名空间、Deployment 或 Pod 理解和优化开支。
- 与 FinOps 的成本治理流程配合，将数据转化为预算、责任归属和优化行动。
- Prometheus 可采集性能指标，Grafana 可展示数据，Helm 可安装应用，但它们本身都不是专门的 Kubernetes 成本核算工具。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 通用指标监控（Prometheus）不等于成本分摊，数据可视化（Grafana）不等于成本优化。
> - Helm 是应用包管理器，不负责 Kubernetes 成本管理。
> - KubeCost 提供洞察和建议，实际节省仍需团队执行资源调整与持续治理。

## 知识图谱关联
- **基础依赖**：[[FinOps]] — 成本数据服务于云支出治理和投资回报优化。
- **相关概念**：[[Prometheus]] — 可提供性能与资源指标，但不是专用成本工具。
- **易混对比**：[[Grafana]] — Grafana 偏可视化展示，KubeCost 偏成本分摊和优化建议。
- **相关概念**：[[Site Reliability Engineering (SRE)]] — 成本优化需与可靠性和性能目标共同权衡。

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 25|Exam 3 Q25]]：识别专用于 Kubernetes 成本分摊与资源优化的 KubeCost。

### kube-state-metrics

# kube-state-metrics · kube-state-metrics 集群状态指标

> [!abstract] 一句话定义
> kube-state-metrics 从 Kubernetes API 获取对象信息，并以 Prometheus 文本格式暴露 Deployment、Pod、Node 等集群资源的状态指标。

## 核心要点
- 通过访问 Kubernetes API 获取资源对象，转换为 `kube_*` 形式的 Prometheus 指标，供监控系统抓取。
- 可反映副本数、Pod 阶段、节点条件和资源对象状态，例如 `kube_deployment_status_replicas`。
- 关注的是 Kubernetes 对象的期望与实际状态，而不是直接采集容器内部性能或网络数据包。
- 常与 Prometheus 和 Grafana 组合，用于判断副本不足、Pod 异常和节点状态变化。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 不负责有状态应用部署或 PV 管理，也不负责跨节点负载均衡和自动扩缩容决策。
> - 不以监控 Pod 间网络流量为主要目的；网络流量需要其他 exporter 或网络观测工具。
> - Metrics Server 主要提供资源用量指标，kube-state-metrics 提供对象状态指标，两者用途不同。

## 知识图谱关联
- **相关概念**：[[Prometheus]] — 抓取并存储 kube-state-metrics 暴露的指标。
- **易混对比**：[[Metrics Server (metrics.k8s.io)]] — Metrics Server 偏 CPU/内存用量，kube-state-metrics 偏对象状态。
- **相关概念**：[[Deployment]] — Deployment 副本和滚动状态是其典型监控对象。
- **相关概念**：[[Cloud Native Observability]] — 为可观测性提供集群资源状态维度。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 10|Exam 1 Q10]]：识别通过 Kubernetes API 暴露集群对象状态的 kube-state-metrics。

## 第二部分：真题与逐项解析

### 01 - KCNA Practice Exam 1 · Question 10
## Question 10

> [!question] Q10 · Cloud Native Architecture / Observability
> What is the primary purpose of kube-state-metrics in a Kubernetes cluster?
>
> - [ ] A. To deploy and manage stateful applications
> - [ ] B. To generate and expose cluster state data
> - [ ] C. To balance the load across different nodes
> - [ ] D. To monitor the network traffic between pods

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[kube-state-metrics]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To generate and expose cluster state data**
>
> - **A. To deploy and manage stateful applications** ❌ The correct answer is `To generate and expose cluster state data`. This option is incorrect because kube-state-metrics is not responsible for deploying or managing stateful applications. That task falls under the purview of other Kubernetes components, such as Deployments, StatefulSets, and Persistent Volumes.
> - **B. To generate and expose cluster state data** ✅ This is the correct answer. Kube-state-metrics is a service that generates and exposes cluster state data in Prometheus format. It does this by scraping the Kubernetes API server to gather information about the current state of the cluster, including metrics on deployments, pods, nodes, and more.
> - **C. To balance the load across different nodes** ❌ The correct answer is `To generate and expose cluster state data`. This option is incorrect because kube-state-metrics is not responsible for balancing load across different nodes. That task falls under the purview of other Kubernetes components, such as the scheduler and the Horizontal Pod Autoscaler.
> - **D. To monitor the network traffic between pods** ❌ The correct answer is `To generate and expose cluster state data`. This option is incorrect because kube-state-metrics is not primarily concerned with monitoring network traffic between pods. While it may provide some metrics related to pod networking, its primary purpose is to expose cluster state data in a format that can be easily consumed by Prometheus and other monitoring tools.

### 01 - KCNA Practice Exam 1 · Question 12
## Question 12

> [!question] Q12 · Cloud Native Architecture / Observability
> A development team is migrating their microservices to the cloud and needs to monitor request flows across services. They want a solution that shows the entire journey of a user request from frontend through backend services. Which cloud-native tool category specifically provides this end-to-end request visibility?
>
> - [ ] A. Distributed Tracing
> - [ ] B. CI/CD Pipeline
> - [ ] C. Container Orchestrator
> - [ ] D. Service Mesh

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Distributed Tracing]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Distributed Tracing**
>
> - **A. Distributed Tracing** ✅ This is the correct answer. Distributed tracing is specifically designed to monitor and visualize the flow of requests across distributed systems, such as microservices, by tracking the entire path of a user request from frontend to backend services, including latency and dependencies, using tools like Jaeger or OpenTelemetry as defined by the Cloud Native Computing Foundation (CNCF).
> - **B. CI/CD Pipeline** ❌ The correct answer is 'Distributed Tracing'. This option is incorrect because CI/CD pipelines automate software development processes like building, testing, and deployment, but they do not provide runtime monitoring or tracing of user request flows across services.
> - **C. Container Orchestrator** ❌ The correct answer is 'Distributed Tracing'. This option is incorrect because container orchestrators, such as Kubernetes, manage the deployment, scaling, and networking of containerized applications, but they lack built-in capabilities for end-to-end request tracing and visibility across microservices.
> - **D. Service Mesh** ❌ The correct answer is 'Distributed Tracing'. This option is incorrect because service meshes focus on managing service-to-service communication, security, and resilience, and while they may integrate with distributed tracing tools, the category itself is not specifically designed for end-to-end request visibility; distributed tracing is the dedicated solution.

### 01 - KCNA Practice Exam 1 · Question 14
## Question 14

> [!question] Q14 · Cloud Native Architecture / Observability
> Which of the following options are metric types available in Prometheus?
>
> - [ ] A. Counter, Gauge, Histogram, Summary
> - [ ] B. Counter, Gauge, Timer, Histogram
> - [ ] C. Counter, Rate, Histogram, Summary
> - [ ] D. Counter, Gauge, Histogram, Rate

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Prometheus Metric Types]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Counter, Gauge, Histogram, Summary**
>
> - **A. Counter, Gauge, Histogram, Summary** ✅ This is the correct answer. According to the official Prometheus documentation, the four metric types are Counter, Gauge, Histogram, and Summary.
> - **B. Counter, Gauge, Timer, Histogram** ❌ The correct answer is `Counter, Gauge, Histogram, Summary`. This option is incorrect because Timer is not a standard metric type in Prometheus; timing is typically implemented using Histograms or Summaries.
> - **C. Counter, Rate, Histogram, Summary** ❌ The correct answer is `Counter, Gauge, Histogram, Summary`. This option is incorrect because Rate is not a metric type; it is a function used to calculate the per-second rate of increase for Counters.
> - **D. Counter, Gauge, Histogram, Rate** ❌ The correct answer is `Counter, Gauge, Histogram, Summary`. This option is incorrect because Rate is not a metric type; it is a query function, and Gauge is missing from the list of core types.

### 01 - KCNA Practice Exam 1 · Question 16
## Question 16

> [!question] Q16 · Cloud Native Architecture / Observability
> In Kubernetes, which security-focused tool is commonly used for runtime security monitoring and detection of anomalous activities within containers and pods?
>
> - [ ] A. Falco
> - [ ] B. Istio
> - [ ] C. Prometheus
> - [ ] D. Helm

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Falco]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Falco**
>
> - **A. Falco** ✅ This is the correct answer. Falco is a cloud-native, open-source security tool that provides runtime security monitoring and detection of anomalous activities within containers and pods in Kubernetes environments. It uses system calls to monitor container activity and can detect unusual behavior such as privilege escalation or unauthorized access.
> - **B. Istio** ❌ The correct answer is `Falco`. This option is incorrect because Istio is a service mesh platform that provides traffic management, security, and observability features for microservices-based applications. While it does provide some security features, its primary focus is on service discovery, traffic control, and policy enforcement, rather than runtime security monitoring.
> - **C. Prometheus** ❌ The correct answer is `Falco`. This option is incorrect because Prometheus is a monitoring system that provides metrics collection, storage, and alerting capabilities for Kubernetes environments. It focuses on collecting performance data from applications and infrastructure components, but does not provide runtime security monitoring or anomaly detection.
> - **D. Helm** ❌ The correct answer is `Falco`. This option is incorrect because Helm is a package manager for Kubernetes that simplifies the process of installing and managing applications in a cluster. While it provides some basic security features such as secure storage of sensitive data, its primary focus is on application deployment and lifecycle management, rather than runtime security monitoring.

### 02 - KCNA Practice Exam 2 · Question 11
## Question 11

> [!question] Q11 · Cloud Native Architecture / Observability
> What layer of a software architecture is primarily targeted by OpenTracing and OpenTelemetry for monitoring and observability?
>
> - [ ] A. Infrastructure
> - [ ] B. Network
> - [ ] C. Application
> - [ ] D. Data Storage

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Distributed Tracing]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Application**
>
> - **A. Infrastructure** ❌ The correct answer is `Application`. This option is incorrect because OpenTracing and OpenTelemetry primarily target the application layer, not the infrastructure layer. Infrastructure refers to the underlying systems and services that support the application, such as servers, databases, and networks.
> - **B. Network** ❌ The correct answer is `Application`. This option is incorrect because OpenTracing and OpenTelemetry are focused on monitoring and observability at the application level, not at the network level. Network refers to the communication protocols and infrastructure that enable data exchange between systems.
> - **C. Application** ✅ This is the correct answer. OpenTracing and OpenTelemetry are designed to provide visibility into the behavior of applications, allowing developers to monitor and troubleshoot issues at the application layer. They provide APIs and tools for instrumenting code, collecting telemetry data, and analyzing performance metrics.
> - **D. Data Storage** ❌ The correct answer is `Application`. This option is incorrect because while data storage systems may be involved in the application's operation, OpenTracing and OpenTelemetry primarily target the application logic itself, not the underlying data storage systems.

### 02 - KCNA Practice Exam 2 · Question 13
## Question 13

> [!question] Q13 · Cloud Native Architecture / Observability
> When using kubectl to monitor and track the progress of a deployment rollout in Kubernetes, which command or option should you use?
>
> - [ ] A. `kubectl rollout status deployment/<deployment-name>`
> - [ ] B. `kubectl get rollout <deployment-name>`
> - [ ] C. `kubectl monitor deployment/<deployment-name>`
> - [ ] D. `kubectl track rollout <deployment-name>`

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Deployment Rollout Monitoring]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl rollout status deployment/<deployment-name>`**
>
> - **A. `kubectl rollout status deployment/<deployment-name>`** ✅ This is the correct answer. The kubectl rollout status command is used to monitor and track the progress of a deployment rollout in Kubernetes. By specifying the deployment name, you can view the current status of the rollout, including any errors or issues that may have occurred.
> - **B. `kubectl get rollout <deployment-name>`** ❌ The correct answer is `kubectl rollout status deployment/<deployment-name>`. This option is incorrect because kubectl get rollout is not a valid command for monitoring and tracking the progress of a deployment rollout. While kubectl get can be used to retrieve information about various Kubernetes resources, it does not provide the same level of detail as kubectl rollout status.
> - **C. `kubectl monitor deployment/<deployment-name>`** ❌ The correct answer is `kubectl rollout status deployment/<deployment-name>`. This option is incorrect because kubectl monitor is not a valid command for monitoring and tracking the progress of a deployment rollout. While kubectl provides several commands for monitoring and managing Kubernetes resources, monitor is not one of them.
> - **D. `kubectl track rollout <deployment-name>`** ❌ The correct answer is `kubectl rollout status deployment/<deployment-name>`. This option is incorrect because kubectl track is not a valid command for monitoring and tracking the progress of a deployment rollout. While track might seem like an intuitive choice for monitoring a rollout, it is not a supported command in kubectl.

### 02 - KCNA Practice Exam 2 · Question 15
## Question 15

> [!question] Q15 · Cloud Native Architecture / Observability
> You want to track the current queue length of pending jobs in a worker service using Prometheus. Which metric type is most appropriate?
>
> - [ ] A. Counter
> - [ ] B. Gauge
> - [ ] C. Histogram
> - [ ] D. Summary

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Prometheus Metric Types]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Gauge**
>
> - **A. Counter** ❌ The correct answer is `Gauge`. This option is incorrect because a Counter only increases and is suited to aggregating events over time, not representing a value that rises and falls like queue length
> - **B. Gauge** ✅ This is the correct answer. A Gauge is designed for values that can go up and down, such as queue depth, CPU usage or memory utilisation, making it the right choice for current queue length
> - **C. Histogram** ❌ The correct answer is `Gauge`. This option is incorrect because a Histogram is used to bucket individual observations (such as request durations) rather than directly representing a single current value like queue length
> - **D. Summary** ❌ The correct answer is `Gauge`. This option is incorrect because a Summary focuses on calculating quantiles over observations, not on representing an instantaneous value that can increase and decrease

### 02 - KCNA Practice Exam 2 · Question 17
## Question 17

> [!question] Q17 · Cloud Native Architecture / Observability
> In a standard Prometheus server, what is the primary role of the built-in Time Series Database (TSDB)?
>
> - [ ] A. Collect metrics from instrumented applications and exporters over HTTP endpoints
> - [ ] B. Store, index, and compress scraped samples as time series on local disk for efficient querying and retention
> - [ ] C. Evaluate alerting and recording rules on the collected metrics and send notifications
> - [ ] D. Render dashboards and graphs for visualizing metrics over time

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Prometheus]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Store, index, and compress scraped samples as time series on local disk for efficient querying and retention**
>
> - **A. Collect metrics from instrumented applications and exporters over HTTP endpoints** ❌ The correct answer is 'Store, index, and compress scraped samples as time series on local disk for efficient querying and retention'. This option is incorrect because metric collection over HTTP is handled by the Prometheus scrape subsystem, not by the TSDB itself
> - **B. Store, index, and compress scraped samples as time series on local disk for efficient querying and retention** ✅ This is the correct answer. The TSDB is responsible for persisting scraped samples as time series on disk, organizing them with label-based indexes, and using compression and block files so that read and write operations, as well as retention, are efficient
> - **C. Evaluate alerting and recording rules on the collected metrics and send notifications** ❌ The correct answer is 'Store, index, and compress scraped samples as time series on local disk for efficient querying and retention'. This option is incorrect because alerting and recording rule evaluation is done by the Prometheus rules engine, and Alertmanager handles notifications, not the TSDB
> - **D. Render dashboards and graphs for visualizing metrics over time** ❌ The correct answer is 'Store, index, and compress scraped samples as time series on local disk for efficient querying and retention'. This option is incorrect because Prometheus itself offers only basic graphing and tools like Grafana usually handle dashboards; the TSDB does not render visualizations

### 03 - KCNA Practice Exam 3 · Question 23
## Question 23

> [!question] Q23 · Cloud Native Architecture / Observability
> In Kubernetes, which node-level agent directly monitors and enforces CPU/memory boundaries for containers based on Pod specifications?
>
> - [ ] A. kube-controller-manager
> - [ ] B. kubelet
> - [ ] C. cloud-controller-manager
> - [ ] D. Container Runtime Interface (CRI)

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. kubelet**
>
> - **A. kube-controller-manager** ❌ The correct answer is `kubelet`. This option is incorrect because kube-controller-manager runs on the control plane and manages cluster-level controllers, such as node or replication controllers, but it does not operate at the node level or enforce resource boundaries for containers.
> - **B. kubelet** ✅ This is the correct answer. The kubelet is the node-level agent that runs on each Kubernetes node and directly monitors and enforces CPU and memory boundaries for containers by configuring cgroups based on Pod specifications, as documented in the official Kubernetes architecture.
> - **C. cloud-controller-manager** ❌ The correct answer is `kubelet`. This option is incorrect because cloud-controller-manager integrates with cloud provider APIs for tasks like node management and does not handle resource enforcement for containers at the node level.
> - **D. Container Runtime Interface (CRI)** ❌ The correct answer is `kubelet`. This option is incorrect because CRI is an interface specification that enables the kubelet to communicate with container runtimes; it is not an agent, and resource enforcement is performed by the kubelet, not the interface itself.

### 03 - KCNA Practice Exam 3 · Question 25
## Question 25

> [!question] Q25 · Cloud Native Architecture / Observability
> Which tool is specifically designed for monitoring and managing costs in a Kubernetes environment, providing insights into spending and resource optimisation?
>
> - [ ] A. KubeCost
> - [ ] B. Prometheus
> - [ ] C. Grafana
> - [ ] D. Helm

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Kubernetes Cost Monitoring (KubeCost)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. KubeCost**
>
> - **A. KubeCost** ✅ This is the correct answer. KubeCost is a tool specifically designed for monitoring and managing costs in a Kubernetes environment, providing insights into spending and resource optimisation. It helps users understand their cloud spend, identify areas of waste, and optimize their resources to reduce costs.
> - **B. Prometheus** ❌ The correct answer is `KubeCost`. This option is incorrect because Prometheus is a monitoring system and time series database that provides metrics and alerting capabilities for Kubernetes environments, but it does not specifically focus on cost management or resource optimisation.
> - **C. Grafana** ❌ The correct answer is `KubeCost`. This option is incorrect because Grafana is a visualization tool used to create dashboards and charts from various data sources, including Prometheus. While it can be used to display cost-related metrics, it is not specifically designed for monitoring and managing costs in Kubernetes environments.
> - **D. Helm** ❌ The correct answer is `KubeCost`. This option is incorrect because Helm is a package manager for Kubernetes that simplifies the process of installing and managing applications on a cluster. It does not provide any features related to cost management or resource optimisation.

### 03 - KCNA Practice Exam 3 · Question 27
## Question 27

> [!question] Q27 · Cloud Native Architecture / Observability
> In telemetry, which entity is primarily used to record and analyse the path that a request takes through various services in a distributed system?
>
> - [ ] A. Logs
> - [ ] B. Metrics
> - [ ] C. Traces
> - [ ] D. Events

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Cloud Native Observability]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Traces**
>
> - **A. Logs** ❌ The correct answer is `Traces`. This option is incorrect because logs are primarily used to record events or messages that occur during the execution of a program, but they do not provide information about the path that a request takes through various services in a distributed system. Logs typically contain timestamped records of events, errors, and other significant occurrences, but they lack the context and relationships between different components.
> - **B. Metrics** ❌ The correct answer is `Traces`. This option is incorrect because metrics are primarily used to measure quantitative aspects of a system's performance, such as response times, error rates, or throughput. While metrics can provide insights into the overall behavior of a system, they do not capture the detailed path that a request takes through various services in a distributed system.
> - **C. Traces** ✅ This is the correct answer. Traces are primarily used to record and analyze the path that a request takes through various services in a distributed system. A trace represents the sequence of events or interactions between different components as a request flows through the system, providing valuable insights into performance bottlenecks, errors, and other issues.
> - **D. Events** ❌ The correct answer is `Traces`. This option is incorrect because events are primarily used to represent significant occurrences within a system, such as user actions, errors, or changes in state. While events can provide some context about what happened within a system, they do not capture the detailed path that a request takes through various services in a distributed system.

### 04 - KCNA Practice Exam 4 · Question 23
## Question 23

> [!question] Q23 · Cloud Native Architecture / Observability
> Which Kubernetes feature automatically scales the number of pods in a deployment or replica set based on observed CPU utilisation or other select metrics?
>
> - [ ] A. Kubernetes Service
> - [ ] B. Horizontal Pod Autoscaler
> - [ ] C. Deployment Controller
> - [ ] D. StatefulSets

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Horizontal Pod Autoscaler (HPA)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Horizontal Pod Autoscaler**
>
> - **A. Kubernetes Service** ❌ The correct answer is `Horizontal Pod Autoscaler`. This option is incorrect because Kubernetes Service is a feature that provides a stable network identity and load balancing for accessing applications, but it does not scale pods based on CPU utilisation or other metrics.
> - **B. Horizontal Pod Autoscaler** ✅ This is the correct answer. Horizontal Pod Autoscaler (HPA) is a Kubernetes feature that automatically scales the number of replicas in a deployment or replica set based on observed CPU utilisation or other select metrics, such as memory usage or custom metrics. HPA uses a control loop to monitor the desired metric and adjust the number of replicas accordingly.
> - **C. Deployment Controller** ❌ The correct answer is `Horizontal Pod Autoscaler`. This option is incorrect because Deployment Controller is a component that manages the rollout of new versions of an application, but it does not scale pods based on CPU utilisation or other metrics. While Deployment Controller can be used to manually scale deployments, it does not provide automatic scaling based on observed metrics.
> - **D. StatefulSets** ❌ The correct answer is `Horizontal Pod Autoscaler`. This option is incorrect because StatefulSets are a type of Kubernetes object that manages stateful applications, such as databases or message queues. While StatefulSets provide features like ordered deployment and scaling, they do not automatically scale pods based on CPU utilisation or other metrics.

### 04 - KCNA Practice Exam 4 · Question 25
## Question 25

> [!question] Q25 · Cloud Native Architecture / Observability
> What are the three pillars of observability in a software system?
>
> - [ ] A. Logs, Metrics, Traces
> - [ ] B. Performance, Reliability, Scalability
> - [ ] C. Configuration, Optimization, Automation
> - [ ] D. Security, Compliance, Governance

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Cloud Native Observability]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Logs, Metrics, Traces**
>
> - **A. Logs, Metrics, Traces** ✅ This is the correct answer. The three pillars of observability in a software system are indeed Logs, Metrics, and Traces. Observability refers to the ability to understand the internal state of a system by analyzing its outputs. These three pillars provide different types of insights into the system's behavior: logs provide detailed records of events, metrics offer quantitative measurements of performance and health, and traces allow for the analysis of complex interactions between components.
> - **B. Performance, Reliability, Scalability** ❌ The correct answer is `Logs, Metrics, Traces`. This option is incorrect because Performance, Reliability, and Scalability are important aspects of a software system's quality attributes, but they do not directly relate to observability. While these attributes can be influenced by observability, they are not the primary means of achieving it.
> - **C. Configuration, Optimization, Automation** ❌ The correct answer is `Logs, Metrics, Traces`. This option is incorrect because Configuration, Optimization, and Automation are important aspects of software system management, but they do not provide direct insights into the internal state of a system. While these activities can be informed by observability data, they are not the primary means of achieving it.
> - **D. Security, Compliance, Governance** ❌ The correct answer is `Logs, Metrics, Traces`. This option is incorrect because Security, Compliance, and Governance are important aspects of software system management, but they do not directly relate to observability. While these attributes can be influenced by observability, they are not the primary means of achieving it.

### 04 - KCNA Practice Exam 4 · Question 27
## Question 27

> [!question] Q27 · Cloud Native Architecture / Observability
> In Kubernetes, what is a primary benefit of DaemonSets when deploying system-level pods like monitoring agents?
>
> - [ ] A. Balances pod replicas evenly across nodes for optimal resource utilization
> - [ ] B. Guarantees that every node runs a single pod instance and adapts to cluster scaling
> - [ ] C. Automatically rolls back pod updates upon failure detection
> - [ ] D. Restricts resources per pod to prevent node overutilization

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[DaemonSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Guarantees that every node runs a single pod instance and adapts to cluster scaling**
>
> - **A. Balances pod replicas evenly across nodes for optimal resource utilization** ❌ The correct answer is 'Guarantees that every node runs a single pod instance and adapts to cluster scaling'. This option is incorrect because DaemonSets do not focus on balancing replicas; that is the role of Deployments and ReplicaSets, which distribute pods for load balancing and resource efficiency.
> - **B. Guarantees that every node runs a single pod instance and adapts to cluster scaling** ✅ This is the correct answer. DaemonSets ensure that a copy of a pod runs on every node (or selected nodes) in the cluster, and they automatically scale by adding pods to new nodes or removing them from deleted nodes, which is essential for system-level pods like monitoring agents that require per-node presence.
> - **C. Automatically rolls back pod updates upon failure detection** ❌ The correct answer is 'Guarantees that every node runs a single pod instance and adapts to cluster scaling'. This option is incorrect because automatic rollback is a feature of Deployments, which manage updates and reversions; DaemonSets support rolling updates but do not inherently provide automatic rollback as a primary benefit.
> - **D. Restricts resources per pod to prevent node overutilization** ❌ The correct answer is 'Guarantees that every node runs a single pod instance and adapts to cluster scaling'. This option is incorrect because resource restrictions are defined in pod specifications via requests and limits, and are not a unique feature of DaemonSets; they can be applied to any pod type, including those managed by Deployments or StatefulSets.

### 05 - KCNA Practice Exam 5 · Question 16
## Question 16

> [!question] Q16 · Cloud Native Architecture / Observability
> In Kubernetes, which tool is specifically designed as a comprehensive service mesh to control, secure, and observe the interactions between microservices, apart from facilitating advanced traffic management?
>
> - [ ] A. Traefik
> - [ ] B. MetalLB
> - [ ] C. Istio
> - [ ] D. Weave Net

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Istio**
>
> - **A. Traefik** ❌ The correct answer is `Istio`. This option is incorrect because Traefik is a modern HTTP reverse proxy and load balancer that can be used in Kubernetes, but it's not specifically designed as a comprehensive service mesh. While Traefik provides some features like traffic management and SSL termination, it doesn't offer the same level of control, security, and observability as Istio.
> - **B. MetalLB** ❌ The correct answer is `Istio`. This option is incorrect because MetalLB is a load balancer for bare metal Kubernetes clusters. It's designed to provide load balancing capabilities in environments where traditional cloud-based load balancers aren't available. While MetalLB provides some traffic management features, it's not a comprehensive service mesh like Istio.
> - **C. Istio** ✅ This is the correct answer. Istio is an open-source service mesh that provides a comprehensive set of features for controlling, securing, and observing interactions between microservices in Kubernetes. It offers advanced traffic management capabilities, including circuit breakers, retries, and fault injection, as well as security features like mutual TLS and authentication policies.
> - **D. Weave Net** ❌ The correct answer is `Istio`. This option is incorrect because Weave Net is a networking solution for Kubernetes that provides a simple and resilient network fabric for connecting pods. While Weave Net offers some basic traffic management features, it's not designed to provide the same level of control, security, and observability as Istio.

### 05 - KCNA Practice Exam 5 · Question 18
## Question 18

> [!question] Q18 · Cloud Native Architecture / Observability
> In Prometheus, which metric type represents a value that can arbitrarily go up or down, like temperature or memory usage?
>
> - [ ] A. Counter
> - [ ] B. Histogram
> - [ ] C. Gauge
> - [ ] D. Summary

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Prometheus Metric Types]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Gauge**
>
> - **A. Counter** ❌ The correct answer is `Gauge`. This option is incorrect because a counter in Prometheus represents a value that can only increase or be reset to zero, such as the number of requests served. It does not allow for arbitrary decreases.
> - **B. Histogram** ❌ The correct answer is `Gauge`. This option is incorrect because a histogram in Prometheus represents a distribution of values, allowing you to calculate quantiles and other aggregations. While it can capture changes over time, it's not designed to represent a single value that can go up or down arbitrarily.
> - **C. Gauge** ✅ This is the correct answer. A gauge in Prometheus represents a value that can arbitrarily go up or down, making it suitable for metrics like temperature or memory usage. Gauges are often used for metrics that need to be measured at a specific point in time and may fluctuate over time.
> - **D. Summary** ❌ The correct answer is `Gauge`. This option is incorrect because a summary in Prometheus represents a distribution of values, similar to a histogram, but with a focus on quantiles. While it can capture changes over time, it's not designed to represent a single value that can go up or down arbitrarily.

### 05 - KCNA Practice Exam 5 · Question 20
## Question 20

> [!question] Q20 · Cloud Native Architecture / Observability
> Which tool is typically used in combination with Prometheus to visualise and analyse data?
>
> - [ ] A. Jenkins
> - [ ] B. Grafana
> - [ ] C. Docker
> - [ ] D. Kubernetes Dashboard

#kcna/cloud-native-architecture/observability

> [!tip] 知识图谱关联
> [[Grafana]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Grafana**
>
> - **A. Jenkins** ❌ The correct answer is `Grafana`. This option is incorrect because Jenkins is a continuous integration and continuous deployment (CI/CD) tool, not a visualization or analysis tool. While Jenkins can be used in conjunction with Prometheus to automate tasks, it is not typically used for visualizing or analyzing data.
> - **B. Grafana** ✅ This is the correct answer. Grafana is an open-source platform for building dashboards and visualizing data from various sources, including Prometheus. It provides a user-friendly interface for creating custom dashboards and charts, making it easier to analyze and understand the data collected by Prometheus.
> - **C. Docker** ❌ The correct answer is `Grafana`. This option is incorrect because Docker is a containerization platform that allows users to package, ship, and run applications in containers. While Docker can be used to deploy Prometheus and Grafana, it is not typically used for visualizing or analyzing data.
> - **D. Kubernetes Dashboard** ❌ The correct answer is `Grafana`. This option is incorrect because Kubernetes Dashboard is a web-based user interface for managing and monitoring Kubernetes clusters. While it provides some basic visualization capabilities, it is not designed for in-depth analysis or customization of dashboards like Grafana.

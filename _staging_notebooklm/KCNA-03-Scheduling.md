# KCNA · Scheduling（调度）

> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。
> 本域包含 6 张原子知识卡片、21 道真题（含全部 4 个选项的逐项解析）。

## 第一部分：原子知识卡片

### Node Selection and Node Affinity

# Node Selection and Node Affinity · 节点选择与节点亲和性

> [!abstract] 一句话定义
> nodeSelector 和 Node Affinity 通过匹配节点标签（Node Labels）控制 Pod 的放置位置，其中 `nodeSelector` 与 `requiredDuringScheduling` 为硬约束，`preferredDuringScheduling` 为软偏好。

## 核心要点
- **nodeSelector（简单硬约束）**：在 Pod `spec` 下直接指定节点标签键值对（如 `environment: production`、`compliance: pci-dss`），强制 Pod 只调度到匹配节点；必须位于 `spec.nodeSelector` 而非 `metadata` 下。
- **Node Affinity（丰富表达式）**：位于 `spec.affinity.nodeAffinity`，支持 `In`、`NotIn`、`Exists` 等操作符，表达更复杂的匹配逻辑。
  - `requiredDuringSchedulingIgnoredDuringExecution`：**硬要求**，无匹配节点则 Pod 处于 Pending（适用于 GPU、生产隔离、机密数据合规场景）。
  - `preferredDuringSchedulingIgnoredDuringExecution`：**软偏好**，优先调度到匹配节点（如 `disktype=nvme`），不可用时仍允许调度到其他节点。
  - `IgnoredDuringExecution` 表示节点标签在运行中发生变化时，不会驱逐已运行的 Pod。
- **Taints 与 Tolerations 的区别**：污点用于“排斥”Pod；容忍仅表示“允许”调度到带污点的节点，不能像 nodeSelector 那样强制选中带特定标签的节点。
- **CPU/内存与地域属性**：CPU、内存容量通过 `requests`/`limits` 影响调度而非 nodeSelector；若要按地域等属性选节点，需先将该属性表达为节点标签。

```yaml
spec:
  nodeSelector:
    environment: production   # 简单硬约束
  affinity:
    nodeAffinity:
      preferredDuringSchedulingIgnoredDuringExecution:  # 软偏好
        - weight: 100
          preference:
            matchExpressions:
              - key: disktype
                operator: In
                values: [nvme]
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **字段位置错误**：`nodeSelector` 写在 `metadata` 下无效；给 Pod 自身打同名 label 只用于标识或被 Service 选中，不影响节点选择。
> - **软硬约束混淆**：Required 和 nodeSelector 是硬约束（不满足则 Pending），Preferred 是软偏好（不满足可降级调度）。
> - **Toleration 不是强制选择器**：它只针对污点放行，不能强制选标签。
> - **其他机制各司其职**：Pod anti-affinity 按 Pod 标签防共置；PDB 保障自愿中断可用性；HPA 管副本数；ConfigMap 与 requests/limits 不做节点标签选择；NetworkPolicy 管流量。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Labels and Selectors]] — nodeSelector 与节点亲和性均基于节点标签匹配
- **相关概念**：[[kube-scheduler]] — 调度器根据 nodeSelector 与 affinity 规则筛选和打分节点
- **易混对比**：[[Pod Disruption Budget (PDB)]] — PDB 限制自愿中断时的副本可用性，不影响节点标签选择

## 相关题目（共 8 题）
- [[01 - KCNA Practice Exam 1#Question 39|Exam 1 Q39]]：要求 GPU Pod 只调度到 `gpu=true` 节点，需使用 requiredDuringSchedulingIgnoredDuringExecution 硬亲和性。
- [[01 - KCNA Practice Exam 1#Question 41|Exam 1 Q41]]：敏感医疗 Pod 强制只运行在 `environment: prod` 节点，应配置 nodeSelector 或 Required 节点亲和性。
- [[01 - KCNA Practice Exam 1#Question 42|Exam 1 Q42]]：满足 `data-classification: confidential` 监管合规的严格节点放置需用 nodeSelector 或 Required 硬约束。
- [[01 - KCNA Practice Exam 1#Question 57|Exam 1 Q57]]：金融审计要求 Pod 仅运行在 `compliance: pci-dss` 节点，使用 nodeSelector 或 Required 节点亲和性。
- [[02 - KCNA Practice Exam 2#Question 29|Exam 2 Q29]]：优先调度到 `disktype=nvme` 节点但不可用时允许运行在其他节点，应使用 PreferredDuringSchedulingIgnoredDuringExecution。
- [[05 - KCNA Practice Exam 5#Question 60|Exam 5 Q60]]：PodSpec 中的 nodeSelector 根据分配给 Node 的标签（Labels）匹配目标节点。
- [[03 - KCNA Practice Exam 3#Question 45|Exam 3 Q45]]：强制交易应用只运行在 `tier: high-performance` 节点，最直接的方法是在 Pod spec.nodeSelector 中配置该标签。
- [[03 - KCNA Practice Exam 3#Question 62|Exam 3 Q62]]：只调度到 `environment: production` 节点的正确配置是 `spec.nodeSelector: {environment: production}`。

### Kubernetes Autoscaling (HPA, VPA, CA, KEDA)

# Kubernetes Autoscaling (HPA, VPA, CA, KEDA) · Kubernetes 自动伸缩体系（HPA/VPA/CA/KEDA）

> [!abstract] 一句话定义
> Kubernetes 自动伸缩体系按维度分工：HPA 调 Pod 副本数、VPA 调单 Pod 资源规格、Cluster Autoscaler 调节点数量、KEDA 基于外部事件驱动伸缩并支持缩容到 0。

## 核心要点
- **四大伸缩组件分工**：HPA 根据指标调整工作负载副本数；VPA 动态调整单个 Pod 内容器的 CPU/内存 `requests` 和 `limits`；Cluster Autoscaler（CA）根据节点资源余量增减集群节点；KEDA 基于外部事件源驱动伸缩。
- **缩容到 0**：KEDA 支持将工作负载缩容到 0 个 Pod；标准 HPA 受 `minReplicas` 限制，不能缩容到 0。
- **KEDA 核心机制**：KEDA（Kubernetes Event-driven Autoscaling）使用自定义资源 `ScaledObjects`（CRD）定义目标工作负载、外部触发器（如消息队列长度、HTTP 请求速率）及阈值，并可与 HPA 配合将外部事件指标转换为扩缩容信号。
- **Cluster Autoscaler 定位**：确保有足够节点资源运行 Pod，并在需求降低时减少节点，不直接调整 Pod 规格或副本数。

| 组件 | 调整对象 | 触发依据 | 缩容到 0 |
| --- | --- | --- | --- |
| HPA | 工作负载副本数 | CPU/内存或自定义指标 | 否（受 minReplicas 限制） |
| VPA | 单 Pod 容器 CPU/内存 | 历史与实时资源用量 | 否 |
| Cluster Autoscaler | 集群节点数量 | 节点资源余量 / 待调度 Pod | 否 |
| KEDA | 工作负载副本数 | 外部事件源（队列、HTTP 等） | 是 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **四者不可混为一谈**：HPA 扩副本、VPA 调单 Pod 资源、CA 调节点、ResourceQuota 管命名空间资源总量上限。
> - **HPA 不能缩到 0**：受 `minReplicas` 约束，支持 scale-to-zero 的是 KEDA。
> - **KEDA 的 CRD 名称**：是 `ScaledObjects`，不是 NodeScaler、StorageScaler 或 PerformanceScaler；KEDA 也不负责节点健康、存储管理或通用集群性能监控。
> - **PDB 不管扩缩容**：PDB 只限制自愿中断时的副本可用性。

## 知识图谱关联
- **基础依赖**：[[Horizontal vs Vertical Scaling]] — 自动伸缩体系按扩展维度分为水平（HPA）、垂直（VPA）与节点容量（CA）
- **相关概念**：[[CustomResourceDefinition (CRD)]] — KEDA 通过 ScaledObjects CRD 扩展 Kubernetes API
- **易混对比**：[[ResourceQuota]] — ResourceQuota 是命名空间静态资源上限，不是自动伸缩控制器

## 相关题目（共 4 题）
- [[02 - KCNA Practice Exam 2#Question 32|Exam 2 Q32]]：负责动态自动调整 Pod CPU 和内存资源规格的是 Vertical Pod Autoscaler（VPA）。
- [[02 - KCNA Practice Exam 2#Question 34|Exam 2 Q34]]：具备将工作负载缩容到 0 个 Pod 能力的自动伸缩方案是 KEDA。
- [[03 - KCNA Practice Exam 3#Question 35|Exam 3 Q35]]：KEDA 通过自定义资源 ScaledObjects 定义外部事件源指标与阈值，实现事件驱动的自动扩缩容。
- [[05 - KCNA Practice Exam 5#Question 33|Exam 5 Q33]]：根据工作负载需求自动调整集群节点数量的组件是 Cluster Autoscaler。

### Horizontal Pod Autoscaler (HPA)

# Horizontal Pod Autoscaler (HPA) · HorizontalPodAutoscaler（HPA）

> [!abstract] 一句话定义
> HPA 通过控制循环观测 CPU/内存利用率或自定义指标，自动调整 Deployment、ReplicaSet、StatefulSet 等控制器的副本数，实现应用层水平扩缩容。

## 核心要点
- **工作机制**：HPA 控制器（由 kube-controller-manager 运行）持续观测指标，根据当前指标与目标值的比值计算期望副本数，在负载升高时扩容、降低时缩容。
- **目标对象**：通过 `scale` 子资源调整 Deployment、ReplicaSet、StatefulSet 的副本数；副本数变化由相应控制器创建或删除 Pod，HPA 不直接逐个操作 Pod。
- **自定义指标方案**：部署 Prometheus 采集应用指标，配合 `prometheus-adapter` 实现 Kubernetes Custom Metrics API；kube-controller-manager 只执行扩缩容决策，本身不提供自定义指标数据源。
- **职责边界**：HPA 不提供网络访问入口（Service 职责），也不负责应用版本滚动发布（Deployment Controller 职责）。

| 组件 | 在 HPA 体系中的角色 |
| --- | --- |
| kube-controller-manager | 运行 HPA 控制器，计算并执行副本调整 |
| Metrics Server / cAdvisor | 提供内置 CPU、内存基础资源指标 |
| Prometheus + prometheus-adapter | 提供业务自定义指标（Custom Metrics API） |
| etcd | 存储集群状态，不提供监控指标数据源 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **不直接操作 Pod 或无副本对象**：HPA 通过控制器扩缩副本，ConfigMap、Secret 没有副本数，Node 也不是 HPA 的目标资源。
> - **指标数据源不可混淆**：cAdvisor 只提供基础资源指标；自定义业务指标需要 Prometheus + adapter，不能指望 kube-scheduler + etcd 单独供给。
> - **不替代 Service 与滚动发布**：HPA 只管副本数，不管稳定网络入口或版本滚动更新。

## 知识图谱关联
- **基础依赖**：[[Metrics Server (metrics.k8s.io)]] — 为 HPA 默认的 CPU/内存扩缩容提供指标数据
- **相关概念**：[[Deployment]] — HPA 通过 scale 子资源调整 Deployment 等控制器的副本数
- **易混对比**：[[Kubernetes Service]] — Service 提供稳定网络入口与负载均衡，HPA 只调整 Pod 副本数量

## 相关题目（共 3 题）
- [[05 - KCNA Practice Exam 5#Question 35|Exam 5 Q35]]：HPA 直接针对具有 scale 子资源的控制器对象（如 Deployment、ReplicaSet、StatefulSet）调整副本数。
- [[04 - KCNA Practice Exam 4#Question 23|Exam 4 Q23]]：基于观测到的 CPU 利用率或其他指标自动扩缩 Deployment/ReplicaSet Pod 数量的特性是 HPA。
- [[03 - KCNA Practice Exam 3#Question 37|Exam 3 Q37]]：让 HPA 基于自定义应用指标扩缩容需部署 Prometheus 并配合 prometheus-adapter 提供 Custom Metrics API。

### Horizontal vs Vertical Scaling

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

### Node Cordoning and Draining

# Node Cordoning and Draining · 节点封锁与排空（cordon / drain）

> [!abstract] 一句话定义
> `kubectl cordon` 将节点标记为不可调度以阻止新 Pod 进入，`kubectl drain` 则在此基础上优雅驱逐已有 Pod 并遵循 PDB，适用于安全的节点维护与退役。

## 核心要点
- **`kubectl cordon <node>`**：将节点标记为 `Unschedulable`，阻止新 Pod 调度到该节点，但已有 Pod 继续在原节点运行。
- **`kubectl uncordon <node>`**：执行相反操作，解除封锁，重新允许节点参与调度。
- **`kubectl drain <node>`**：先自动封锁节点，再以优雅终止方式驱逐已有 Pod，并检查 Pod Disruption Budget（PDB）约束，适合安全事件中的受控节点下线或维护。
- **常用配套参数**：维护场景常用 `kubectl drain <node> --ignore-daemonsets --delete-emptydir-data` 处理 DaemonSet 和临时存储数据。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **cordon ≠ drain**：cordon 只禁止新调度、保留存量 Pod；drain 会驱逐存量 Pod 并检查 PDB。
> - **NoExecute 污点不是受控 drain**：NoExecute taint 会触发驱逐，但不是原题所指的受控 drain + PDB 流程。
> - **避免暴力强删**：强制删除或 `--grace-period=0` 可能造成数据丢失；`rollout restart` 用于工作负载更新，不是节点退役工具。

## 知识图谱关联
- **基础依赖**：[[Pod Disruption Budget (PDB)]] — drain 驱逐 Pod 时遵循 PDB 约束以保障应用可用性
- **相关概念**：[[kube-scheduler]] — cordon 通过将节点设为 Unschedulable 将其排除在调度候选之外
- **易混对比**：[[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]] — Cluster Autoscaler 缩容节点时也会安全驱逐 Pod，drain 是管理员手动受控下线

## 相关题目（共 2 题）
- [[05 - KCNA Practice Exam 5#Question 23|Exam 5 Q23]]：将节点标记为不可调度、阻止新 Pod 调度且保留现有 Pod 运行的命令是 `kubectl cordon`。
- [[05 - KCNA Practice Exam 5#Question 25|Exam 5 Q25]]：安全事件中优雅终止 Pod 并强制检查 PDB 以最小化应用中断的节点退役方法是 `kubectl drain`。

### kube-scheduler

# kube-scheduler · kube-scheduler 调度器

> [!abstract] 一句话定义
> kube-scheduler 监听尚未分配节点（Pending）的 Pod，综合资源可用性、亲和性等约束为其选择最佳工作节点，并将绑定结果写回 API Server。

## 核心要点
- **触发时机**：当新建 Pod 处于 `Pending` 状态且尚未分配节点（`spec.nodeName` 为空）时，触发 kube-scheduler 为其选择工作节点。
- **决策依据**：综合考虑节点资源可用性（节点可分配资源与 Pod requests）、节点亲和性/反亲和性（affinity / anti-affinity）、污点与容忍（taints / tolerations）等约束完成节点选择。
- **结果绑定**：选定节点后，kube-scheduler 通过绑定（binding）将结果写回 API Server，后续由该节点上的 kubelet 接手启动容器。
- **非触发事件**：Pod 删除、Pod 执行完成不会触发调度；新节点加入只是为未来待调度 Pod 增加候选节点；在节点上创建容器属于 kubelet 而非调度器的职责。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Pod 删除或完成不触发调度**：只有未分配节点的待调度 Pod 才需要调度器介入。
> - **新节点加入只是扩充候选池**：不是调度器为存量已运行 Pod 重新选节点的触发器。
> - **选节点 ≠ 创建容器**：kube-scheduler 在控制平面做决策并绑定，真正在节点上启动容器的是 kubelet。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 调度器从 API Server 监听未绑定 Pod，并将节点绑定结果写回 API Server
- **相关概念**：[[Node Selection and Node Affinity]] — 调度器依据 nodeSelector 和节点亲和性规则过滤与优选节点
- **易混对比**：[[kubelet]] — kube-scheduler 决定 Pod 落在哪个节点，kubelet 在节点上启动容器

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 46|Exam 4 Q46]]：触发 kube-scheduler 为 Pod 分配节点的事件是新建 Pod 处于 Pending 且尚未绑定节点。

## 第二部分：真题与逐项解析

### 01 - KCNA Practice Exam 1 · Question 39
## Question 39

> [!question] Q39 · K8s Fundamentals / Scheduling
> A Kubernetes cluster has nodes labeled with `gpu=true` for GPU-equipped nodes. A team needs to run a Pod that requires a GPU and must run on one of these nodes. Which node affinity configuration ensures the Pod is scheduled only on a node with the GPU label?
>
> - [ ] A. Require node with label `gpu=true`
> - [ ] B. Prefer node with label `gpu=true`
> - [ ] C. Require node without label `gpu=true`
> - [ ] D. Prefer node without label `gpu=true`

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Require node with label `gpu=true`**
>
> - **A. Require node with label `gpu=true`** ✅ This is the correct answer. Using `require` enforces a hard requirement that the Pod is scheduled only on nodes with the `gpu=true` label, as specified by Kubernetes node affinity with requiredDuringSchedulingIgnoredDuringExecution, ensuring GPU access.
> - **B. Prefer node with label `gpu=true`** ❌ The correct answer is 'Require node with label `gpu=true`'. This option is incorrect because `prefer` only indicates a soft preference (preferredDuringSchedulingIgnoredDuringExecution), so the Pod might be scheduled on a node without the GPU label if no suitable node is available, failing to guarantee GPU access.
> - **C. Require node without label `gpu=true`** ❌ The correct answer is 'Require node with label `gpu=true`'. This option is incorrect because it mandates scheduling on nodes lacking the `gpu=true` label, which would prevent the Pod from running on GPU-equipped nodes, contradicting the requirement.
> - **D. Prefer node without label `gpu=true`** ❌ The correct answer is 'Require node with label `gpu=true`'. This option is incorrect because it expresses a preference for nodes without the GPU label, increasing the likelihood of scheduling on non-GPU nodes and violating the need for exclusive GPU node usage.

### 01 - KCNA Practice Exam 1 · Question 41
## Question 41

> [!question] Q41 · K8s Fundamentals / Scheduling
> A healthcare company uses Kubernetes to manage a cluster with nodes labeled `environment: prod` for patient data processing and `environment: dev` for testing. They need to deploy a sensitive Pod that must run exclusively on production nodes. Which Pod scheduling configuration ensures this?
>
> - [ ] A. Set node affinity to balance Pods across all nodes for load optimization
> - [ ] B. Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`
> - [ ] C. Add a toleration to the Pod for taints applied to dev nodes
> - [ ] D. Use pod anti-affinity to prevent scheduling on dev nodes

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`**
>
> - **A. Set node affinity to balance Pods across all nodes for load optimization** ❌ The correct answer is 'Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`'. This option is incorrect because it prioritizes load distribution and may schedule the Pod on development nodes, failing to enforce exclusive execution on production nodes.
> - **B. Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`** ✅ This is the correct answer. Node affinity with requiredDuringSchedulingIgnoredDuringExecution mandates that the Pod is scheduled only on nodes with the label `environment: prod`, ensuring exclusive placement on production nodes as per Kubernetes scheduling rules.
> - **C. Add a toleration to the Pod for taints applied to dev nodes** ❌ The correct answer is 'Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`'. This option is incorrect because adding a toleration for dev node taints allows the Pod to be scheduled on development nodes, which violates the requirement for exclusive production node usage.
> - **D. Use pod anti-affinity to prevent scheduling on dev nodes** ❌ The correct answer is 'Configure node affinity with requiredDuringSchedulingIgnoredDuringExecution to match `environment: prod`'. This option is incorrect because pod anti-affinity prevents co-location based on pod labels and is not designed for node selection based on node labels, making it ineffective for ensuring exclusive scheduling on production nodes.

### 02 - KCNA Practice Exam 2 · Question 27
## Question 27

> [!question] Q27 · K8s Fundamentals / Scheduling
> Which Kubernetes control plane component is responsible for performing pod scheduling steps such as filtering nodes, scoring them, and binding a Pod to the chosen Node?
>
> - [ ] A. kube-apiserver
> - [ ] B. kube-controller-manager
> - [ ] C. kube-scheduler
> - [ ] D. kubelet

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: C. kube-scheduler**
>
> - **A. kube-apiserver** ❌ The correct answer is `kube-scheduler`. This option is incorrect because kube-apiserver only exposes the Kubernetes API and persists cluster state; it does not run the scheduling logic of filtering, scoring, or binding Pods to Nodes
> - **B. kube-controller-manager** ❌ The correct answer is `kube-scheduler`. This option is incorrect because kube-controller-manager runs controllers that reconcile cluster state (like ReplicaSets or Nodes) but does not execute the node selection and binding steps for Pods
> - **C. kube-scheduler** ✅ This is the correct answer. kube-scheduler implements the scheduling pipeline, including filtering out unsuitable Nodes, scoring the remaining candidates, and finally binding the Pod to the selected Node using a binding object via the API server
> - **D. kubelet** ❌ The correct answer is `kube-scheduler`. This option is incorrect because kubelet runs on worker Nodes to manage containers and report status, but it does not make scheduling decisions or perform filtering, scoring, or binding of Pods

### 02 - KCNA Practice Exam 2 · Question 29
## Question 29

> [!question] Q29 · K8s Fundamentals / Scheduling
> When you want your Kubernetes pods to prefer being scheduled on nodes that have the label disktype=nvme, but still allow them to run elsewhere if those nodes are unavailable, which scheduling strategy is most appropriate?
>
> - [ ] A. Node Affinity with RequiredDuringSchedulingIgnoredDuringExecution
> - [ ] B. Pod Anti-Affinity with PreferredDuringScheduling
> - [ ] C. Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution
> - [ ] D. NodeSelector

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution**
>
> - **A. Node Affinity with RequiredDuringSchedulingIgnoredDuringExecution** ❌ The correct answer is `Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution`. This option is incorrect because RequiredDuringSchedulingIgnoredDuringExecution enforces a strict requirement that the node must have the label, preventing scheduling if no such node is available, which contradicts the need to allow running elsewhere.
> - **B. Pod Anti-Affinity with PreferredDuringScheduling** ❌ The correct answer is `Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution`. This option is incorrect because Pod Anti-Affinity is designed to avoid scheduling pods on nodes with certain labels or alongside other pods, not to express a preference for a specific node label like disktype=nvme.
> - **C. Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution** ✅ This is the correct answer. Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution specifies a soft preference for nodes with the disktype=nvme label, allowing the scheduler to place pods on such nodes when possible but still schedule them on other nodes if preferred nodes are unavailable, aligning with the requirement.
> - **D. NodeSelector** ❌ The correct answer is `Node Affinity with PreferredDuringSchedulingIgnoredDuringExecution`. This option is incorrect because NodeSelector imposes a hard requirement for node labels, meaning pods will only be scheduled if a node with disktype=nvme is available, and will not run elsewhere if unavailable.

### 02 - KCNA Practice Exam 2 · Question 31
## Question 31

> [!question] Q31 · K8s Fundamentals / Scheduling
> Which Kubernetes resource is most useful for running tasks on a predefined schedule?
>
> - [ ] A. DaemonSet
> - [ ] B. Deployment
> - [ ] C. CronJob
> - [ ] D. StatefulSet

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[CronJob and Job]]

> [!success]- Answer & Explanation
> **Correct Answer: C. CronJob**
>
> - **A. DaemonSet** ❌ The correct answer is `CronJob`. This option is incorrect because DaemonSets are used to run a specific number of replicas of a pod across a cluster, typically for daemon-like processes that need to be running on every machine. They do not provide scheduling capabilities.
> - **B. Deployment** ❌ The correct answer is `CronJob`. This option is incorrect because Deployments are used to manage the rollout of new versions of an application, and to scale the number of replicas of an application. While they can be used to run a specific number of replicas of a pod, they do not provide scheduling capabilities.
> - **C. CronJob** ✅ This is the correct answer. CronJobs are a type of Kubernetes resource that allows you to run tasks on a predefined schedule, similar to a Linux cron job. They provide a way to schedule jobs to run at specific times or intervals, making them ideal for running periodic tasks.
> - **D. StatefulSet** ❌ The correct answer is `CronJob`. This option is incorrect because StatefulSets are used to manage stateful applications, such as databases or message queues, where the order of deployment and scaling matters. While they can be used to run a specific number of replicas of a pod, they do not provide scheduling capabilities.

### 02 - KCNA Practice Exam 2 · Question 32
## Question 32

> [!question] Q32 · K8s Fundamentals / Scheduling
> Which Kubernetes resource is responsible for dynamically autoscaling the resources (like CPU and memory) of pods?
>
> - [ ] A. Horizontal Pod Autoscaler
> - [ ] B. Cluster Autoscaler
> - [ ] C. Vertical Pod Autoscaler
> - [ ] D. ResourceQuota

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Vertical Pod Autoscaler**
>
> - **A. Horizontal Pod Autoscaler** ❌ The correct answer is `Vertical Pod Autoscaler`. This option is incorrect because Horizontal Pod Autoscaler (HPA) is responsible for scaling the number of replicas of a pod, not the resources allocated to individual pods. HPA adjusts the number of replicas based on CPU utilization or other custom metrics.
> - **B. Cluster Autoscaler** ❌ The correct answer is `Vertical Pod Autoscaler`. This option is incorrect because Cluster Autoscaler (CA) is responsible for adjusting the size of the cluster by adding or removing nodes, not scaling the resources allocated to individual pods. CA ensures that there are enough nodes in the cluster to run all scheduled pods.
> - **C. Vertical Pod Autoscaler** ✅ This is the correct answer. Vertical Pod Autoscaler (VPA) is a Kubernetes resource that dynamically adjusts the CPU and memory resources allocated to individual containers within a pod. VPA ensures that the resources allocated to a container match its actual usage, preventing over- or under-provisioning of resources.
> - **D. ResourceQuota** ❌ The correct answer is `Vertical Pod Autoscaler`. This option is incorrect because ResourceQuota (RQ) is a Kubernetes resource that defines the total amount of resources available within a namespace. RQ sets limits on the aggregate resources that can be allocated to all pods within a namespace, but it does not dynamically adjust the resources allocated to individual pods.

### 02 - KCNA Practice Exam 2 · Question 34
## Question 34

> [!question] Q34 · K8s Fundamentals / Scheduling
> Which Kubernetes autoscaling solution has the capability to scale workloads down to zero pods?
>
> - [ ] A. Horizontal Pod Autoscaler
> - [ ] B. Cluster Autoscaler
> - [ ] C. Vertical Pod Autoscaler
> - [ ] D. Kubernetes Event-Driven Autoscaling (KEDA)

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Kubernetes Event-Driven Autoscaling (KEDA)**
>
> - **A. Horizontal Pod Autoscaler** ❌ The correct answer is `Kubernetes Event-Driven Autoscaling (KEDA)`. This option is incorrect because Horizontal Pod Autoscaler (HPA) scales the number of replicas of a deployment or replica set based on observed CPU utilization, but it does not scale down to zero pods. HPA has a minimum number of replicas that can be set, and it will not go below this threshold.
> - **B. Cluster Autoscaler** ❌ The correct answer is `Kubernetes Event-Driven Autoscaling (KEDA)`. This option is incorrect because Cluster Autoscaler (CA) scales the number of nodes in a cluster based on the current utilization of resources such as CPU and memory. While CA can scale down to zero nodes, it does not directly control the scaling of individual workloads or pods.
> - **C. Vertical Pod Autoscaler** ❌ The correct answer is `Kubernetes Event-Driven Autoscaling (KEDA)`. This option is incorrect because Vertical Pod Autoscaler (VPA) adjusts the resource requests and limits for containers within a pod based on observed utilization. While VPA can adjust resources, it does not directly control the scaling of pods or workloads.
> - **D. Kubernetes Event-Driven Autoscaling (KEDA)** ✅ This is the correct answer. Kubernetes Event-Driven Autoscaling (KEDA) is an autoscaling solution that allows you to scale your workloads down to zero pods based on events such as message queue lengths or HTTP requests. KEDA uses a pull-based approach, where it periodically checks for new events and scales accordingly.

### 03 - KCNA Practice Exam 3 · Question 5
## Question 5

> [!question] Q5 · K8s Fundamentals / Scheduling
> What is the term for the process of automatically increasing or decreasing the number of instances based on demand?
>
> - [ ] A. Vertical scaling
> - [ ] B. Load balancing
> - [ ] C. Horizontal scaling
> - [ ] D. Server optimisation

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Horizontal vs Vertical Scaling]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Horizontal scaling**
>
> - **A. Vertical scaling** ❌ The correct answer is `Horizontal scaling`. This option is incorrect because vertical scaling refers to increasing or decreasing the resources (such as CPU, memory, or storage) of a single instance, rather than adding or removing instances. Vertical scaling does not involve changing the number of instances.
> - **B. Load balancing** ❌ The correct answer is `Horizontal scaling`. This option is incorrect because load balancing refers to distributing incoming traffic across multiple instances to improve responsiveness and reliability. While load balancing can be used in conjunction with horizontal scaling, it is a distinct concept that focuses on traffic distribution rather than instance management.
> - **C. Horizontal scaling** ✅ This is the correct answer. Horizontal scaling, also known as scaling out or in, refers to automatically increasing or decreasing the number of instances based on demand. This approach allows for more efficient use of resources and improved responsiveness to changing workloads.
> - **D. Server optimisation** ❌ The correct answer is `Horizontal scaling`. This option is incorrect because server optimisation refers to improving the performance and efficiency of individual servers or instances, rather than managing the number of instances. Server optimisation can involve techniques such as caching, tuning database queries, or optimizing resource allocation, but it does not involve automatically adding or removing instances.

### 03 - KCNA Practice Exam 3 · Question 35
## Question 35

> [!question] Q35 · K8s Fundamentals / Scheduling
> How does KEDA enable event-driven autoscaling in Kubernetes, and what custom resource does it utilise for this purpose?
>
> - [ ] A. By managing node health, using NodeScaler
> - [ ] B. By handling storage demands, using StorageScaler
> - [ ] C. By scaling applications based on external metrics, using ScaledObjects
> - [ ] D. By monitoring cluster performance, using PerformanceScaler

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. By scaling applications based on external metrics, using ScaledObjects**
>
> - **A. By managing node health, using NodeScaler** ❌ The correct answer is `By scaling applications based on external metrics, using ScaledObjects`. This option is incorrect because KEDA (Kubernetes Event-driven Autoscaling) does not manage node health. Node health is typically managed by Kubernetes itself or other tools like Prometheus and Grafana.
> - **B. By handling storage demands, using StorageScaler** ❌ The correct answer is `By scaling applications based on external metrics, using ScaledObjects`. This option is incorrect because KEDA does not handle storage demands. Storage demands are typically handled by Persistent Volumes (PVs) and StatefulSets in Kubernetes.
> - **C. By scaling applications based on external metrics, using ScaledObjects** ✅ This is the correct answer. KEDA enables event-driven autoscaling in Kubernetes by scaling applications based on external metrics, such as message queue lengths or HTTP requests. It utilizes a custom resource called ScaledObjects for this purpose. ScaledObjects define how to scale an application based on these external metrics.
> - **D. By monitoring cluster performance, using PerformanceScaler** ❌ The correct answer is `By scaling applications based on external metrics, using ScaledObjects`. This option is incorrect because KEDA does not monitor cluster performance. Cluster performance monitoring is typically handled by tools like Prometheus and Grafana.

### 03 - KCNA Practice Exam 3 · Question 37
## Question 37

> [!question] Q37 · K8s Fundamentals / Scheduling
> Which Kubernetes components must be configured to allow HorizontalPodAutoscaler to scale pods based on custom application metrics?
>
> - [ ] A. kube-scheduler and etcd for metric storage
> - [ ] B. kube-controller-manager with custom metrics API
> - [ ] C. Prometheus server with prometheus-adapter
> - [ ] D. kubelet integrated with cAdvisor for pod metrics

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Horizontal Pod Autoscaler (HPA)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Prometheus server with prometheus-adapter**
>
> - **A. kube-scheduler and etcd for metric storage** ❌ The correct answer is `Prometheus server with prometheus-adapter`. This option is incorrect because kube-scheduler handles pod scheduling, not metric collection or autoscaling decisions, and etcd stores cluster state, not custom metrics. Custom metrics require a dedicated metrics pipeline.
> - **B. kube-controller-manager with custom metrics API** ❌ The correct answer is `Prometheus server with prometheus-adapter`. This option is incorrect because kube-controller-manager runs the HPA controller but does not provide the custom metrics API. The custom metrics API must be implemented by an external adapter (e.g., prometheus-adapter) that sources metrics from systems like Prometheus.
> - **C. Prometheus server with prometheus-adapter** ✅ This is the correct answer. The prometheus-adapter implements the Kubernetes custom metrics API, allowing HPA to access custom application metrics collected by Prometheus. This configuration provides the necessary pipeline for HPA to scale based on non-default metrics.
> - **D. kubelet integrated with cAdvisor for pod metrics** ❌ The correct answer is `Prometheus server with prometheus-adapter`. This option is incorrect because kubelet and cAdvisor only provide built-in resource metrics (e.g., CPU/memory), not custom application metrics. Custom metrics require an external system like Prometheus and an adapter to expose them via the custom metrics API.

### 03 - KCNA Practice Exam 3 · Question 60
## Question 60

> [!question] Q60 · K8s Fundamentals / Scheduling
> In Kubernetes, which probe is specifically used to automatically restart a container if it becomes unresponsive during operation?
>
> - [ ] A. livenessProbe
> - [ ] B. readinessProbe
> - [ ] C. startupProbe
> - [ ] D. resourceQuota

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Pod Health Probes]]

> [!success]- Answer & Explanation
> **Correct Answer: A. livenessProbe**
>
> - **A. livenessProbe** ✅ This is the correct answer. The livenessProbe checks if the container is running and responsive during operation. If it fails, Kubernetes restarts the container based on the pod's restart policy to recover from unresponsive states, as documented in the Kubernetes official documentation.
> - **B. readinessProbe** ❌ The correct answer is `livenessProbe`. This option is incorrect because the readinessProbe only determines if the container is ready to accept traffic and does not trigger a restart; it affects traffic routing but leaves the container running if unresponsive.
> - **C. startupProbe** ❌ The correct answer is `livenessProbe`. This option is incorrect because the startupProbe is used during container initialization to check if the application has started, and it does not monitor or restart containers for unresponsiveness during ongoing operation after startup.
> - **D. resourceQuota** ❌ The correct answer is `livenessProbe`. This option is incorrect because resourceQuota is not a probe; it is a resource management feature that sets limits on resource usage in a namespace and has no role in restarting containers or checking responsiveness.

### 03 - KCNA Practice Exam 3 · Question 62
## Question 62

> [!question] Q62 · K8s Fundamentals / Scheduling
> To schedule a pod only on nodes labeled with `environment: production`, which pod spec configuration is correct?
>
> - [ ] A. Add a nodeSelector field under spec with environment: production
> - [ ] B. Add a nodeSelector field under metadata with environment: production
> - [ ] C. Add a toleration for a taint with key `environment` and value `production`
> - [ ] D. Add a label to the pod with environment: production

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Add a nodeSelector field under spec with environment: production**
>
> - **A. Add a nodeSelector field under spec with environment: production** ✅ This is the correct answer. In Kubernetes, the nodeSelector field is specified under the pod's spec section to require scheduling only on nodes that have a matching label, such as `environment: production`, as documented in the Kubernetes official documentation.
> - **B. Add a nodeSelector field under metadata with environment: production** ❌ The correct answer is `Add a nodeSelector field under spec with environment: production`. This option is incorrect because the nodeSelector field must be placed under the pod's spec section, not metadata; metadata is used for pod identification and annotations, and placing nodeSelector there would be invalid and ignored by the scheduler, per Kubernetes specifications.
> - **C. Add a toleration for a taint with key `environment` and value `production`** ❌ The correct answer is `Add a nodeSelector field under spec with environment: production`. This option is incorrect because tolerations allow a pod to schedule on nodes with matching taints, but they do not enforce scheduling on nodes with specific labels; taints and tolerations are for repelling pods, not selecting nodes based on labels, as defined in Kubernetes documentation.
> - **D. Add a label to the pod with environment: production** ❌ The correct answer is `Add a nodeSelector field under spec with environment: production`. This option is incorrect because adding a label to the pod does not affect scheduling; pod labels are used for identification and service selectors, not for node selection, which is controlled by nodeSelector or affinity rules in the pod spec, according to Kubernetes authoritative sources.

### 04 - KCNA Practice Exam 4 · Question 7
## Question 7

> [!question] Q7 · K8s Fundamentals / Scheduling
> Which of the following best describes the concept of vertical scaling of an application?
>
> - [ ] A. Increasing the number of instances of an application
> - [ ] B. Adding more nodes to a Kubernetes cluster
> - [ ] C. Increasing the computational resources (like CPU or memory) of an existing instance
> - [ ] D. Distributing an application's load across multiple geographic locations

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Horizontal vs Vertical Scaling]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Increasing the computational resources (like CPU or memory) of an existing instance**
>
> - **A. Increasing the number of instances of an application** ❌ The correct answer is 'Increasing the computational resources (like CPU or memory) of an existing instance'. This option is incorrect because it describes horizontal scaling, which involves adding more instances of an application to distribute the load. In contrast, vertical scaling focuses on increasing the power of a single instance.
> - **B. Adding more nodes to a Kubernetes cluster** ❌ The correct answer is 'Increasing the computational resources (like CPU or memory) of an existing instance'. This option is incorrect because it refers to scaling a Kubernetes cluster, which can involve both horizontal and vertical scaling. However, adding more nodes to a cluster does not necessarily mean that individual instances are being scaled vertically.
> - **C. Increasing the computational resources (like CPU or memory) of an existing instance** ✅ This is the correct answer. Vertical scaling involves increasing the computational resources (like CPU or memory) of an existing instance, allowing it to handle more load without requiring additional instances. This approach can be useful when an application requires a significant amount of processing power or memory to function efficiently.
> - **D. Distributing an application's load across multiple geographic locations** ❌ The correct answer is 'Increasing the computational resources (like CPU or memory) of an existing instance'. This option is incorrect because it describes a different concept, often referred to as geo-distribution or multi-region deployment. While this approach can help distribute load and improve application availability, it does not involve scaling individual instances vertically.

### 04 - KCNA Practice Exam 4 · Question 46
## Question 46

> [!question] Q46 · K8s Fundamentals / Scheduling
> In Kubernetes, what event triggers the kube-scheduler to assign a Pod to a specific node?
>
> - [ ] A. When a Pod is deleted from a node
> - [ ] B. When a new Pod is created and needs to be scheduled
> - [ ] C. After a Pod completes its execution
> - [ ] D. When a node is added to the cluster

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[kube-scheduler]]

> [!success]- Answer & Explanation
> **Correct Answer: B. When a new Pod is created and needs to be scheduled**
>
> - **A. When a Pod is deleted from a node** ❌ The correct answer is `When a new Pod is created and needs to be scheduled`. This option is incorrect because the kube-scheduler is not triggered when a Pod is deleted from a node. Instead, the scheduler is responsible for assigning Pods to nodes, not removing them.
> - **B. When a new Pod is created and needs to be scheduled** ✅ This is the correct answer. When a new Pod is created, it is in a "Pending" state and needs to be scheduled on a node. The kube-scheduler is responsible for selecting a suitable node for the Pod based on factors such as resource availability, affinity rules, and anti-affinity rules. Once a node is selected, the scheduler assigns the Pod to that node.
> - **C. After a Pod completes its execution** ❌ The correct answer is `When a new Pod is created and needs to be scheduled`. This option is incorrect because the kube-scheduler is not triggered after a Pod completes its execution. Instead, the scheduler is responsible for assigning Pods to nodes when they are first created, not after they have finished running.
> - **D. When a node is added to the cluster** ❌ The correct answer is `When a new Pod is created and needs to be scheduled`. This option is incorrect because the addition of a new node to the cluster does not trigger the kube-scheduler to assign a specific Pod to that node. Instead, the scheduler may consider the new node as a potential candidate for scheduling future Pods.

### 04 - KCNA Practice Exam 4 · Question 48
## Question 48

> [!question] Q48 · K8s Fundamentals / Scheduling
> You notice that Pods are successfully scheduled onto a specific Kubernetes worker node, but on that node no containers are actually being created or started. Which component on that node is primarily responsible for creating and managing the Pod containers and should be investigated first?
>
> - [ ] A. kube-scheduler
> - [ ] B. kube-proxy
> - [ ] C. kubelet
> - [ ] D. kube-apiserver

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. kubelet**
>
> - **A. kube-scheduler** ❌ The correct answer is `kubelet`. This option is incorrect because the kube-scheduler runs in the control plane and is responsible for deciding which node a Pod should run on, not for creating containers on the node itself
> - **B. kube-proxy** ❌ The correct answer is `kubelet`. This option is incorrect because kube-proxy configures iptables or IPVS rules to handle Service networking and load balancing, but it does not create or manage containers
> - **C. kubelet** ✅ This is the correct answer. The kubelet runs on each node, communicates with the API server to learn which Pods should run on that node, and then works with the container runtime to create, start, monitor, and restart containers as needed
> - **D. kube-apiserver** ❌ The correct answer is `kubelet`. This option is incorrect because the kube-apiserver is a control plane component that exposes the Kubernetes API and persists cluster state; it does not run on every worker node just to create containers

### 04 - KCNA Practice Exam 4 · Question 63
## Question 63

> [!question] Q63 · K8s Fundamentals / Scheduling
> During Kubernetes pod initialization, what is the standard execution order for container probes?
>
> - [ ] A. Startup first, then Readiness and Liveness concurrently
> - [ ] B. Liveness first, then Startup, then Readiness
> - [ ] C. Readiness and Liveness together first, then Startup
> - [ ] D. All probes execute simultaneously

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Pod Health Probes]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Startup first, then Readiness and Liveness concurrently**
>
> - **A. Startup first, then Readiness and Liveness concurrently** ✅ This is the correct answer. According to Kubernetes documentation, the Startup probe runs first and must succeed before Readiness and Liveness probes begin; after that, Readiness and Liveness probes execute concurrently.
> - **B. Liveness first, then Startup, then Readiness** ❌ The correct answer is `Startup first, then Readiness and Liveness concurrently`. This option is incorrect because the Startup probe must run first to indicate the container has started before Liveness or Readiness probes are initiated, as per Kubernetes design.
> - **C. Readiness and Liveness together first, then Startup** ❌ The correct answer is `Startup first, then Readiness and Liveness concurrently`. This option is incorrect because the Startup probe is executed first during initialization to handle slow-starting containers, and Readiness and Liveness probes only run concurrently after it succeeds.
> - **D. All probes execute simultaneously** ❌ The correct answer is `Startup first, then Readiness and Liveness concurrently`. This option is incorrect because probes do not run simultaneously; the Startup probe has priority and runs first, followed by concurrent execution of Readiness and Liveness probes after success.

### 05 - KCNA Practice Exam 5 · Question 21
## Question 21

> [!question] Q21 · K8s Fundamentals / Scheduling
> Which Kubernetes resource defines the unit of work that the scheduler assigns to a node and consists of one or more tightly coupled containers?
>
> - [ ] A. Deployment
> - [ ] B. ReplicaSet
> - [ ] C. Pod
> - [ ] D. StatefulSet

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Pod**
>
> - **A. Deployment** ❌ The correct answer is `Pod`. A Deployment manages ReplicaSets, which in turn manage Pods, but it operates at a higher level. It provides declarative updates for Pods but does not define the actual unit of work assigned by the scheduler.
> - **B. ReplicaSet** ❌ The correct answer is `Pod`. A ReplicaSet ensures that a specified number of identical Pods are running, but it manages multiple Pods rather than defining a single unit of work. The scheduler does not assign ReplicaSets to nodes-it assigns individual Pods.
> - **C. Pod** ✅ This is the correct answer. A Pod is the fundamental unit that the Kubernetes scheduler works with. It represents one or more tightly coupled containers that are scheduled together onto a node. This makes the Pod the actual "unit of work" for scheduling and resource management.
> - **D. StatefulSet** ❌ The correct answer is `Pod`. A StatefulSet is used for managing stateful applications and provides guarantees about the ordering and uniqueness of Pods. However, like ReplicaSets and Deployments, it manages Pods-it doesn't define the scheduling unit itself.

### 05 - KCNA Practice Exam 5 · Question 23
## Question 23

> [!question] Q23 · K8s Fundamentals / Scheduling
> In a Kubernetes cluster, which kubectl command is used to mark a node as unschedulable so that no new Pods are scheduled onto it while leaving existing Pods running?
>
> - [ ] A. `kubectl drain node-1 --ignore-daemonsets --delete-emptydir-data`
> - [ ] B. `kubectl cordon node-1`
> - [ ] C. `kubectl taint nodes node-1 key=value:NoSchedule`
> - [ ] D. `kubectl uncordon node-1`

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Cordoning and Draining]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl cordon node-1`**
>
> - **A. `kubectl drain node-1 --ignore-daemonsets --delete-emptydir-data`** ❌ The correct answer is `kubectl cordon node-1`. This option is incorrect because kubectl drain node-1 --ignore-daemonsets --delete-emptydir-data will evict Pods from the node, not just disable scheduling of new Pods
> - **B. `kubectl cordon node-1`** ✅ This is the correct answer. kubectl cordon node-1 marks the node as Unschedulable, preventing new Pods from being placed on it while allowing existing Pods to continue running
> - **C. `kubectl taint nodes node-1 key=value:NoSchedule`** ❌ The correct answer is `kubectl cordon node-1`. This option is incorrect because kubectl taint nodes node-1 key=value:NoSchedule uses a taint, which requires matching tolerations; it is a different mechanism and not the standard way to simply mark the node as unschedulable
> - **D. `kubectl uncordon node-1`** ❌ The correct answer is `kubectl cordon node-1`. This option is incorrect because kubectl uncordon node-1 does the opposite: it re-enables scheduling on a node that was previously cordoned

### 05 - KCNA Practice Exam 5 · Question 25
## Question 25

> [!question] Q25 · K8s Fundamentals / Scheduling
> When decommissioning a Kubernetes node during a security incident, which method ensures minimal application disruption by gracefully terminating pods and enforcing budget constraints?
>
> - [ ] A. Apply a NoExecute taint to the node and wait for automatic pod eviction
> - [ ] B. Use kubectl rollout restart for all affected StatefulSets
> - [ ] C. Force-delete the node using kubectl delete --grace-period=0
> - [ ] D. Perform a controlled drain with kubectl drain and PDB checks

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Node Cordoning and Draining]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Perform a controlled drain with kubectl drain and PDB checks**
>
> - **A. Apply a NoExecute taint to the node and wait for automatic pod eviction** ❌ The correct answer is `Perform a controlled drain with kubectl drain and PDB checks`. This option is incorrect because applying a NoExecute taint evicts pods but does not enforce Pod Disruption Budgets (PDBs), potentially violating budget constraints and causing unnecessary disruption during eviction.
> - **B. Use kubectl rollout restart for all affected StatefulSets** ❌ The correct answer is `Perform a controlled drain with kubectl drain and PDB checks`. This option is incorrect because kubectl rollout restart is designed for restarting pods in StatefulSets or Deployments as part of updates, not for node decommissioning; it does not evict pods from a specific node or enforce PDBs for graceful termination.
> - **C. Force-delete the node using kubectl delete --grace-period=0** ❌ The correct answer is `Perform a controlled drain with kubectl drain and PDB checks`. This option is incorrect because force-deleting the node immediately terminates pods without allowing graceful shutdown, which can cause application errors or data loss, and it ignores Pod Disruption Budgets, leading to high disruption.
> - **D. Perform a controlled drain with kubectl drain and PDB checks** ✅ This is the correct answer. kubectl drain cordons the node to prevent new pods, gracefully terminates existing pods with proper termination grace periods, and enforces Pod Disruption Budgets to ensure disruptions stay within defined constraints, minimizing application impact during security incidents.

### 05 - KCNA Practice Exam 5 · Question 33
## Question 33

> [!question] Q33 · K8s Fundamentals / Scheduling
> Which component in Kubernetes automatically adjusts the number of nodes in a cluster based on the demands of the workloads?
>
> - [ ] A. Horizontal Pod Autoscaler
> - [ ] B. Vertical Pod Autoscaler
> - [ ] C. Cluster Autoscaler
> - [ ] D. Pod Disruption Budget

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Cluster Autoscaler**
>
> - **A. Horizontal Pod Autoscaler** ❌ The correct answer is `Cluster Autoscaler`. This option is incorrect because the Horizontal Pod Autoscaler (HPA) automatically adjusts the number of replicas of a pod based on CPU utilization or other custom metrics, but it does not adjust the number of nodes in a cluster.
> - **B. Vertical Pod Autoscaler** ❌ The correct answer is `Cluster Autoscaler`. This option is incorrect because the Vertical Pod Autoscaler (VPA) automatically adjusts the resources allocated to a pod, such as CPU and memory, but it does not adjust the number of nodes in a cluster.
> - **C. Cluster Autoscaler** ✅ This is the correct answer. Cluster Autoscaler (CA) is a Kubernetes component that automatically adjusts the number of nodes in a cluster based on the demands of the workloads. It scales up or down the number of nodes to ensure that there are enough resources available to run the pods.
> - **D. Pod Disruption Budget** ❌ The correct answer is `Cluster Autoscaler`. This option is incorrect because Pod Disruption Budget (PDB) is a Kubernetes feature that specifies the maximum number of pods that can be terminated within a certain time period, but it does not adjust the number of nodes in a cluster.

### 05 - KCNA Practice Exam 5 · Question 35
## Question 35

> [!question] Q35 · K8s Fundamentals / Scheduling
> In a standard Kubernetes cluster, which types of objects are directly targeted by a HorizontalPodAutoscaler (HPA) to adjust the number of running Pods?
>
> - [ ] A. Individual Pods
> - [ ] B. Deployments, ReplicaSets and StatefulSets
> - [ ] C. ConfigMaps and Secrets
> - [ ] D. Nodes in the cluster

#kcna/k8s-fundamentals/scheduling

> [!tip] 知识图谱关联
> [[Horizontal Pod Autoscaler (HPA)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Deployments, ReplicaSets and StatefulSets**
>
> - **A. Individual Pods** ❌ The correct answer is 'Deployments, ReplicaSets, and StatefulSets that expose the scale subresource'. This option is incorrect because the HPA does not directly scale individual Pods; it scales controllers that manage Pods via the scale subresource
> - **B. Deployments, ReplicaSets and StatefulSets** ✅ This is the correct answer. The HPA works by modifying the replicas count on scalable controllers such as Deployments, ReplicaSets, and StatefulSets that implement the scale subresource, which in turn causes the number of Pods to increase or decrease
> - **C. ConfigMaps and Secrets** ❌ The correct answer is 'Deployments, ReplicaSets, and StatefulSets that expose the scale subresource'. This option is incorrect because ConfigMaps and Secrets are configuration resources and cannot be scaled by changing a replica count
> - **D. Nodes in the cluster** ❌ The correct answer is 'Deployments, ReplicaSets, and StatefulSets that expose the scale subresource'. This option is incorrect because HPA does not scale Nodes; Node-level scaling is typically handled by a Cluster Autoscaler, not the HorizontalPodAutoscaler

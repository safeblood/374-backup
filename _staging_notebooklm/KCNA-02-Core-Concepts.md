# KCNA · Core Concepts（核心概念）

> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。
> 本域包含 25 张原子知识卡片、81 道真题（含全部 4 个选项的逐项解析）。

## 第一部分：原子知识卡片

### Kubernetes Cluster Architecture

# Kubernetes Cluster Architecture · Kubernetes 集群架构（控制平面与节点）

> [!abstract] 一句话定义
> Kubernetes 集群采用控制平面（Control Plane）与工作节点（Worker Nodes）职责分离的分布式架构，通过核心组件协同将用户声明的期望状态持续调谐为实际运行状态。

## 核心要点
- **控制平面负责全局编排与管理**：运行 `kube-apiserver`、`etcd`、`kube-scheduler`、`kube-controller-manager`（以及对接云厂商的 `cloud-controller-manager`），通过控制器维护期望状态、做出调度决策并持久化集群状态。
- **工作节点负责运行实际负载**：每个节点运行 `kubelet`（节点代理，管理本节点 Pod/容器生命周期）、`kube-proxy`（维护节点网络规则与 Service 流量转发）以及容器运行时（如 `containerd`、`CRI-O`）。
- **调度器与节点代理的分工**：`kube-scheduler` 在控制平面执行过滤（Filtering）、打分（Scoring）并向 API Server 提交 Binding 将 Pod 绑定到节点；`kubelet` 与 `kube-proxy` 均不参与调度决策。
- **云控制器管理器（CCM）**：`cloud-controller-manager` 属于控制平面，负责调用底层云厂商 API 管理云路由（routes）、负载均衡器和持久云盘生命周期。
- **对象层级自顶向下**：`Cluster`（集群）→ `Node`（物理或虚拟工作节点）→ `Pod`（最小可部署/可执行单元，封装一个或多个容器）→ `Container`（运行具体应用）；同一 Pod 内的容器共享网络命名空间、存储卷与生命周期。

| 控制平面组件 | 节点组件 |
| --- | --- |
| `kube-apiserver`、`etcd`、`kube-scheduler`、`kube-controller-manager`、`cloud-controller-manager` | `kubelet`、`kube-proxy`、容器运行时（`containerd` / `CRI-O`） |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **以偏概全或混淆层级**：`kube-controller-manager` 和 `kube-scheduler` 只是控制平面的组成部分，不能代表整体管理；`kubelet` 是节点代理而非全局管理者。
> - **控制平面与节点组件混淆**：`kube-proxy`、`kubelet` 和容器运行时属于节点基础设施，不是控制平面组件；`Helm` 只是外部包管理工具，也不是控制平面组件。
> - **职责张冠李戴**：调度决策属于 `kube-scheduler`（不是 `kubelet` 或 API Server）；本节点容器生命周期管理属于 `kubelet`（不是 `kube-scheduler`）；Service 流量转发由 `kube-proxy` 配合网络机制完成。
> - **对象层级颠倒**：最小可执行单元是 `Pod`（不是 Cluster、Node、Namespace 或 Service）；层级是 `Cluster → Node → Pod → Container`，不能颠倒为 Node 包含 Cluster 或 Container 包含 Pod。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 集群所有资源操作的统一入口，串联控制平面与节点组件
- **基础依赖**：[[etcd]] — 持久化存储集群期望状态与实际状态的事实来源
- **相关概念**：[[kube-scheduler]] — 执行 Pod 过滤、打分与绑定，决定 Pod 落在哪个节点
- **相关概念**：[[kube-controller-manager]] — 运行集群级控制循环，维持期望状态
- **易混对比**：[[kubelet]] 与 [[kube-proxy]] — 运行在每个工作节点上的代理组件，常被误认为控制平面组件

## 相关题目（共 8 题）
- [[01 - KCNA Practice Exam 1#Question 4|Exam 1 Q4]]：负责集群整体管理并协调工作节点的是控制平面（Control Plane）
- [[01 - KCNA Practice Exam 1#Question 32|Exam 1 Q32]]：控制平面与 Worker 节点的功能职责分离
- [[02 - KCNA Practice Exam 2#Question 27|Exam 2 Q27]]：执行节点过滤、打分和绑定调度的组件是 `kube-scheduler`
- [[02 - KCNA Practice Exam 2#Question 33|Exam 2 Q33]]：`kube-proxy` 属于节点基础设施而非控制平面组件
- [[02 - KCNA Practice Exam 2#Question 61|Exam 2 Q61]]：`kubelet` 的核心职责是在本节点按 Pod 规范管理容器生命周期
- [[03 - KCNA Practice Exam 3#Question 39|Exam 3 Q39]]：识别控制平面组件（如 `cloud-controller-manager`），排除节点组件与外部工具
- [[03 - KCNA Practice Exam 3#Question 41|Exam 3 Q41]]：集群环境的正确层级顺序为 Cluster → Node → Pod → Container
- [[03 - KCNA Practice Exam 3#Question 59|Exam 3 Q59]]：Pod 是封装共享资源的最小可执行单元

### Kubernetes Labels and Selectors

# Kubernetes Labels and Selectors · Kubernetes 标签（Labels）与选择器（Selectors）

> [!abstract] 一句话定义
> Labels 是附加在 Kubernetes 对象上的键值对标识元数据，Selectors 是基于标签匹配和筛选对象子集的查询机制，二者共同支撑资源分组、服务发现与控制器关联。

## 核心要点
- **Labels（标识元数据）**：附加在 Pod、Service、Deployment、Node、Namespace 等对象上的 `key: value` 键值对，用于分类、组织和识别对象（如 `env: prod`、`team: payment`），支持按团队/项目/环境进行成本归集与分摊。
- **Selectors（筛选查询）**：基于标签匹配对象的表达式，支持等值选择（`app=web`、`tier!=frontend`）和集合选择（`env in (prod, staging)`），被 Service、Deployment、ReplicaSet、NetworkPolicy、kubectl 等广泛使用。
- **命令行过滤**：`kubectl get pods -l app=web` 中的 `-l`（`--selector`）只读取并过滤带有 `app=web` 标签的 Pod，不会创建或修改标签；变更标签使用 `kubectl label`。
- **与 Annotations 的分工**：Labels 用于标识和选择；Annotations 存储非标识性的任意元数据（如说明文字、外部链接、工具配置），控制平面不使用注解进行对象选择。
- **与 Namespaces 的分工**：Labels 提供细粒度的跨命名空间分组与选择；Namespaces 提供名称作用域和逻辑边界，但不控制 Pod 节点分布，也不直接提供安全隔离（需配合 RBAC/NetworkPolicy）。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆 Labels 与 Selectors**：Labels 是对象上的元数据，Selectors 是筛选查询机制；只有标签而没有选择器，系统无法按条件筛选对象子集。
> - **适用范围误判**：Label 不只能打在 Node 上，Selector 也不限于 Service 或 Pod，更不是用来定义 NetworkPolicy 的（NetworkPolicy 用 Selector 选择目标 Pod）。
> - **查询与变更混淆**：`kubectl get pods -l app=web` 是只读查询，不是创建或编辑标签。
> - **与 Annotations/ConfigMap/Taints 混淆**：注解不承担标识分类，ConfigMap 存配置数据，节点亲和性与污点（Taints/Tolerations）定义在 `spec` 专用字段中而非注解中。

## 知识图谱关联
- **基础依赖**：[[Deployment]] — 通过 `spec.selector` 匹配 Pod 标签并交由 ReplicaSet 维持副本
- **相关概念**：[[Kubernetes Annotations]] — 存储非标识性元数据，与 Labels 的标识筛选用途互补
- **相关概念**：[[Kubernetes Namespaces]] — 提供名称作用域与逻辑隔离边界，常与 Labels 配合使用
- **相关概念**：[[Node Selection and Node Affinity]] — 利用节点标签（`nodeSelector`/nodeAffinity）调度 Pod
- **易混对比**：[[Kubernetes NetworkPolicy]] — 使用 Pod Selector 选定受控 Pod，但 Labels 本身不定义网络策略

## 相关题目（共 7 题）
- [[05 - KCNA Practice Exam 5#Question 1|Exam 5 Q1]]：Labels 通过细粒度分类和组织资源有效支持成本归集与管理
- [[05 - KCNA Practice Exam 5#Question 31|Exam 5 Q31]]：`kubectl get pods -l app=web` 展示的是用选择器过滤已有 Pod 而非创建或修改标签
- [[03 - KCNA Practice Exam 3#Question 43|Exam 3 Q43]]：Labels 是对象上的标识键值对，Selectors 是基于标签匹配对象的查询机制
- [[02 - KCNA Practice Exam 2#Question 6|Exam 2 Q6]]：Labels 是对 Pod、Service 等资源进行分类和组织的基本方法
- [[02 - KCNA Practice Exam 2#Question 58|Exam 2 Q58]]：Namespaces 提供逻辑作用域边界，Labels 提供细粒度分组与选择，二者均不直接控制节点分布或安全隔离
- [[04 - KCNA Practice Exam 4#Question 38|Exam 4 Q38]]：Label Selectors 用于筛选并检索共享指定标签的资源集合
- [[04 - KCNA Practice Exam 4#Question 40|Exam 4 Q40]]：Annotations 用于存储非标识性工具元数据，Labels 用于标识与筛选

### Kubernetes Pod

# Kubernetes Pod · Kubernetes Pod

> [!abstract] 一句话定义
> Pod 是 Kubernetes 中最小、最基本的可部署与可执行计算单元，将一组紧耦合的一个或多个容器及其共享的网络和存储资源封装为一个应用运行实例。

## 核心要点
- **共享网络与存储**：同一 Pod 内的所有容器共享同一个 IP 地址、网络命名空间（可通过 `localhost` 通信）和存储卷（如临时存储 `emptyDir`）；集群在 Pod 层面分配 IP，而非给每个容器单独分配 Service 使用的 IP。
- **调度单位**：`kube-scheduler` 以 Pod 为单位选择节点，同一 Pod 内的所有容器必然共同调度到同一个节点上。
- **不支持直接扩缩容**：Pod 规格中**没有 `replicas` 字段**，副本数与扩缩容必须由 `Deployment`、`ReplicaSet` 或 `StatefulSet` 等上层控制器管理。
- **合法重启策略（`spec.restartPolicy`）**：仅有 `Always`（默认，容器退出即重启）、`OnFailure`（仅非零退出码时重启）和 `Never`（从不重启）。
- **合法生命周期阶段（`status.phase`）**：`Pending`（已接受但至少一个容器仍在等待资源分配或拉取镜像）、`Running`（已绑定节点且所有容器均已启动并运行）、`Succeeded`（也称 Completed，所有容器成功执行完毕）、`Failed`、`Unknown`。

```yaml
spec:
  restartPolicy: Always   # 可选值：Always（默认）、OnFailure、Never
  containers:
    - name: app
      image: nginx:1.25
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **层级混淆**：Deployment、ReplicaSet、StatefulSet 是更高层的 Pod 管理控制器；Node 是承载 Pod 的机器；Service 只提供网络身份与负载均衡；ConfigMap、PV 不能代替 Pod 的封装作用。
> - **Pod 扩缩容误区**：不能在 Pod spec 中设置 `replicas` 实现扩缩容；直接创建的裸 Pod 在节点故障时也不会被自动重建。
> - **虚构重启策略**：`Occasionally`、`Once`、`Frequently`、`Sometimes`、`OnDemand` 均非法，合法值只有 `Always`、`OnFailure`、`Never`。
> - **虚构阶段名**：`Initializing` 不是合法的 Pod phase；它对应的是 `initContainers` 初始化容器资源（或容器状态原因），拉取镜像期间的 Pod phase 是 `Pending` 而非 `Running`。

## 知识图谱关联
- **基础依赖**：[[Linux cgroups vs Namespaces]] — 同一 Pod 内容器共享 Linux 网络命名空间等内核隔离资源
- **相关概念**：[[Deployment]] — 管理无状态 Pod 副本、扩缩容与滚动更新的上层控制器
- **相关概念**：[[Init Container]] — 在主应用容器启动前按顺序执行初始化任务的 Pod 内组件
- **相关概念**：[[Pod Health Probes]] — 用于监控 Pod 内主容器健康状态并控制重启与流量接入
- **易混对比**：[[Kubernetes Service]] — Service 为 Pod 集合提供稳定网络入口，而 Pod 是实际运行实例的载体

## 相关题目（共 7 题）
- [[05 - KCNA Practice Exam 5#Question 6|Exam 5 Q6]]：将容器与共享存储、网络设置捆绑为单一可部署实例的资源是 Pod
- [[05 - KCNA Practice Exam 5#Question 21|Exam 5 Q21]]：调度器分配到节点的最小工作单位是由一个或多个紧耦合容器组成的 Pod
- [[05 - KCNA Practice Exam 5#Question 50|Exam 5 Q50]]：Pod 是 Kubernetes 中可定义和管理的最小计算单元
- [[02 - KCNA Practice Exam 2#Question 45|Exam 2 Q45]]：不能在 Pod spec 中直接设置 `replicas` 进行扩缩容
- [[02 - KCNA Practice Exam 2#Question 47|Exam 2 Q47]]：合法重启策略组合为 `Always`、`OnFailure`、`Never`
- [[01 - KCNA Practice Exam 1#Question 7|Exam 1 Q7]]：正在下载容器镜像时 Pod 通常处于 `Pending` 阶段
- [[05 - KCNA Practice Exam 5#Question 48|Exam 5 Q48]]：合法重启策略只有 `Always`、`Never`、`OnFailure`

### kubelet

# kubelet · kubelet 节点代理

> [!abstract] 一句话定义
> `kubelet` 是运行在集群每个工作节点上的节点代理，负责从 API Server 获取分配到本节点的 PodSpec，并协调容器运行时按规范创建、运行、监控和重启容器。

## 核心要点
- **节点级核心代理**：运行在每个 Worker Node 上，确保分配到该节点的 Pod 中的容器按照 `PodSpec` 定义启动、运行并保持健康，同时向 API Server 汇报节点和 Pod 状态。
- **与容器运行时协作**：通过 CRI（Container Runtime Interface）指示 `containerd` 或 `CRI-O` 执行容器的创建、启动、停止、监控与重启。
- **Watch 与调谐**：通过 API Server watch 或接收绑定到本节点的 `PodSpec`，在本地持续调谐容器实际运行状态与期望状态。
- **执行探针与重启策略**：在节点本地执行 `livenessProbe`、`readinessProbe`、`startupProbe`，并根据 `restartPolicy` 对退出容器进行重启。
- **故障排查定位**：当 Pod 已成功调度到某节点但容器始终未创建时，应优先排查该节点上的 `kubelet` 状态及其与容器运行时的通信（CRI socket）。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆节点组件与控制平面**：`kube-scheduler` 只负责把 Pod 分配到节点；`etcd` 维护键值存储；`kube-controller-manager` 管理集群级控制循环，均不直接管理单个节点上的容器。
> - **混淆网络代理与容器代理**：`kube-proxy` 虽也运行在每个节点，但负责维护 Service 网络与负载均衡规则，而非容器生命周期管理；CoreDNS 负责 DNS 服务发现。
> - **混淆容器运行时与 kubelet**：容器运行时执行底层容器操作，但不替代 `kubelet` 对 `PodSpec` 的节点级监督与调谐职责。

## 知识图谱关联
- **基础依赖**：[[Container Runtime Interface (CRI)]] — kubelet 通过 CRI 调用底层容器运行时
- **基础依赖**：[[Container Runtimes (runc, containerd, CRI-O)]] — 实际执行容器创建与运行的底层运行时
- **相关概念**：[[Kubernetes Pod]] — kubelet 负责在节点上落地并维持 Pod 规范
- **相关概念**：[[Pod Health Probes]] — kubelet 负责执行存活、就绪与启动探针
- **易混对比**：[[kube-proxy]] — 同为每节点代理，但 kube-proxy 负责网络规则而非容器管理

## 相关题目（共 6 题）
- [[01 - KCNA Practice Exam 1#Question 6|Exam 1 Q6]]：主要负责管理节点（Node）的组件是 `kubelet`
- [[01 - KCNA Practice Exam 1#Question 40|Exam 1 Q40]]：运行在每个节点上管理容器生命周期的组件是 `kubelet`
- [[04 - KCNA Practice Exam 4#Question 9|Exam 4 Q9]]：`kubelet` 负责确保节点上的容器按 Pod 规范运行
- [[04 - KCNA Practice Exam 4#Question 48|Exam 4 Q48]]：Pod 已调度但容器未创建时，应优先检查节点上的 `kubelet` 及其与运行时的通信
- [[04 - KCNA Practice Exam 4#Question 61|Exam 4 Q61]]：`kubelet` 在每个工作节点上的核心职责是落实 Pod 规范并管理容器
- [[05 - KCNA Practice Exam 5#Question 43|Exam 5 Q43]]：`kubelet` 确保 Pod 内容器按指定要求运行，区别于控制器与容器运行时

### DaemonSet

# DaemonSet · DaemonSet 守护进程集

> [!abstract] 一句话定义
> DaemonSet 确保集群中每个节点（或匹配选择器规则的选定节点）上都自动运行一个指定的 Pod 副本，并随节点的新增或移除自动创建或回收实例。

## 核心要点
- **每节点单实例保证**：默认确保每个工作节点上运行一个 Pod 副本；可通过 `nodeSelector` 或节点亲和性（nodeAffinity）限定特定节点子集（如仅 GPU 节点或特定可用区节点）。
- **随节点扩缩自动覆盖**：集群新增节点（包括 Cluster Autoscaler 水平扩容或节点池弹性伸缩）时，DaemonSet 控制器自动在新节点上创建 Pod；节点被移除时对应 Pod 自动清理。
- **典型应用场景**：日志采集器（Fluent Bit/Fluentd）、节点监控代理（node-exporter）、实时安全扫描代理、网络组件（如 `kube-proxy`、CNI 插件）等基础设施守护进程。
- **与业务副本数解耦**：副本总数由节点数量决定，而非像 Deployment 那样按业务负载指定任意副本数；可通过污点容忍（Tolerations）覆盖控制平面节点等污点节点。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **与 Deployment/ReplicaSet 混淆**：Deployment/ReplicaSet 只保证指定副本总数而不保证每节点一个实例，也不会随新节点加入自动增加副本；需要每节点覆盖时应选 DaemonSet。
> - **通用特性误作核心优势**：自动回滚是 Deployment 的能力；`resources.requests/limits` 资源限制是所有工作负载通用特性，并非 DaemonSet 独有或区别于 Deployment 的主要理由。
> - **与 StatefulSet/Job 混淆**：为每个 Pod 分配独立持久卷是 StatefulSet 的特征；服务发现由 Service 负责；Job 执行有限任务并运行至完成，不维持每节点常驻代理。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — DaemonSet 通过 Pod 模板在每个目标节点上实例化守护 Pod
- **相关概念**：[[Node Selection and Node Affinity]] — 用于将 DaemonSet 限定在匹配的节点子集上
- **相关概念**：[[Kubernetes Cluster Scalability Limits]] — 节点自动扩缩容时 DaemonSet 自动覆盖新节点
- **易混对比**：[[Deployment]] — Deployment 保证指定副本数，DaemonSet 保证每节点一个实例
- **易混对比**：[[StatefulSet]] — StatefulSet 为每实例绑定独立持久卷，DaemonSet 面向无状态节点级代理

## 相关题目（共 5 题）
- [[04 - KCNA Practice Exam 4#Question 27|Exam 4 Q27]]：部署监控代理时 DaemonSet 能保证每个节点自动运行一个实例并覆盖新节点
- [[04 - KCNA Practice Exam 4#Question 53|Exam 4 Q53]]：需要确保集群每个节点都运行一个 Pod 实例时应使用 DaemonSet
- [[05 - KCNA Practice Exam 5#Question 32|Exam 5 Q32]]：混合云环境下要求每台节点（含自动扩容新增节点）自动运行安全扫描代理应使用 DaemonSet
- [[05 - KCNA Practice Exam 5#Question 41|Exam 5 Q41]]：在所有工作节点（含水平扩展新增节点）上自动实例化安全策略 Pod 由 DaemonSet 保证
- [[02 - KCNA Practice Exam 2#Question 49|Exam 2 Q49]]：相比 Deployment，DaemonSet 的主要优势是每节点运行一个副本并随节点增减自动调整

### Deployment

# Deployment · Deployment 与 ReplicaSet

> [!abstract] 一句话定义
> Deployment 是管理无状态应用的声明式控制器，通过自动创建并管理底层 ReplicaSet 来维持期望副本数，并提供滚动更新、扩缩容与回滚能力。

## 核心要点
- **Deployment 与 ReplicaSet 的层级关系**：Deployment 处于更高抽象层，创建时由控制器自动生成底层 `ReplicaSet`；每次更新 Pod 模板通常会生成对应新版本 ReplicaSet（旧版本保留用于回滚）。
- **职责分工**：`ReplicaSet` 只负责通过标签选择器维持指定数量的 Pod 副本（`spec.replicas`），而 `Deployment` 负责版本滚动发布与更新策略。
- **关键 YAML 字段**：Pod 模板定义在 `spec.template`，容器列表位于 `spec.template.spec.containers`；副本数由 `spec.replicas` 指定，Pod 匹配规则由 `spec.selector` 指定。
- **副本数独立于节点数**：例如 20 节点集群中运行恰好 5 个无状态前端实例并支持滚动更新，应使用 `replicas: 5` 的 Deployment，副本数不随节点数变化。
- **常用操作命令**：`kubectl scale deployment <name> --replicas=N` 扩缩容，`kubectl set image deployment/<name> <container>=<image>` 更新镜像。

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 5
  selector:
    matchLabels:
      app: web
  template:              # 定义 Pod 模板
    metadata:
      labels:
        app: web
    spec:
      containers:
        - name: nginx
          image: nginx:1.25
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **层级关系误解**：误以为 Deployment 是 ReplicaSet 的一种类型、两者完全无关或继承关系，或误以为 ReplicaSet 用于给 Deployment 提供持久化存储。
> - **与 StatefulSet 混淆**：StatefulSet 面向需要稳定身份与持久存储的有状态应用；无状态 Web 应用用 Deployment 更简单高效。
> - **与 ReplicaSet 混用**：只要求维持副本数可以用 ReplicaSet，但它不包含 Deployment 的完整声明式更新与回滚能力。
> - **与 DaemonSet/Job/Service/PV 混淆**：DaemonSet 每节点运行一个实例（数量随节点变化）；Job/CronJob 面向一次性/定时批任务；Service 提供网络访问而非部署管理；PV 是存储资源；裸 Pod 缺乏副本管理与滚动更新能力。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Deployment 通过 `spec.template` 描述并创建 Pod
- **相关概念**：[[Rolling Update and Rollback]] — Deployment 的默认更新策略与版本回滚机制
- **相关概念**：[[Kubernetes Workload Controllers]] — 无状态工作负载在各类控制器中的选型
- **相关概念**：[[Kubernetes Labels and Selectors]] — Deployment 通过 selector 关联并管理其 ReplicaSet 与 Pod
- **易混对比**：[[StatefulSet]] 与 [[DaemonSet]] — 分别面向有状态实例和每节点单实例，区别于 Deployment 的任意副本数管理

## 相关题目（共 5 题）
- [[01 - KCNA Practice Exam 1#Question 55|Exam 1 Q55]]：20 节点集群运行固定 5 个无状态前端实例并支持滚动更新应使用 Deployment
- [[05 - KCNA Practice Exam 5#Question 3|Exam 5 Q3]]：部署无状态应用最合适的对象是 Deployment
- [[05 - KCNA Practice Exam 5#Question 37|Exam 5 Q37]]：需要零停机更新与自动回滚能力的可扩展 Web 应用适合 Deployment
- [[05 - KCNA Practice Exam 5#Question 54|Exam 5 Q54]]：Deployment 中定义 Pod 模板的字段是 `spec.template`
- [[04 - KCNA Practice Exam 4#Question 51|Exam 4 Q51]]：Deployment 自动创建并管理底层 ReplicaSet，负责版本更新而 ReplicaSet 维持副本数

### Pod Disruption Budget (PDB)

# Pod Disruption Budget (PDB) · Pod 中断预算（PDB）

> [!abstract] 一句话定义
> PodDisruptionBudget（PDB）用于在节点排空、升级驱逐等自愿中断（voluntary disruptions）期间，通过 `minAvailable` 或 `maxUnavailable` 保障应用的最低可用副本数。

## 核心要点
- **保障自愿中断可用性**：管理员执行 `kubectl drain` 维护或升级节点时，`kubectl drain` 会检查 PDB 的 `disruptionsAllowed`，避免一次性驱逐过多 Pod 破坏服务可用性。
- **合法 spec 字段**：`minAvailable`（必须保持可用的最小 Pod 数量或百分比）与 `maxUnavailable`（允许同时不可用的最大 Pod 数量或百分比），二者通常只设其一，并配合 `selector` 选择目标 Pod。
- **百分比向上取整规则**：`maxUnavailable` 的百分比计算结果**向上取整**。例如 10 副本设置 `maxUnavailable: 41%`（`10 × 0.41 = 4.1 → 5`），允许 5 个不可用（仅剩 50% 可用）；若要求至少 60% 可用（6 个 Pod），应显式设置 `minAvailable: 60%` 或 `minAvailable: 6`。
- **状态字段区分**：`availablePods`、`desiredHealthy`、`currentHealthy`、`disruptionsAllowed` 属于 `status` 字段，用于观察当前状态而非配置预算。

```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: web-pdb
spec:
  minAvailable: 60%        # 或 maxUnavailable: 2
  selector:
    matchLabels:
      app: web
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **非法字段名**：`podMinimum`、`disruptionThreshold`、`requiredPods`、`availabilityThreshold`、`voluntaryMin`、`minPods` 均不是 PDB 合法字段；`minReplicas` 属于 HPA 等自动扩缩容字段而非 PDB API。
> - **混淆 status 与 spec**：`availablePods` 是状态字段而非配置字段；计算 `maxUnavailable` 百分比时忽略向上取整会导致可用副本数算错。
> - **不防护非自愿中断**：PDB 只约束自愿驱逐，不能防护节点意外宕机等非自愿中断，也不会在节点宕机时自动跨节点重启 Pod。
> - **与 HPA/存储/网络混淆**：PDB 不分配持久存储、不做负载均衡，也不按资源使用率自动扩缩容（那是 HPA 的职责），也不按资源用量排列中断优先级。

## 知识图谱关联
- **基础依赖**：[[Node Cordoning and Draining]] — `kubectl drain` 执行排空时检查 PDB 以限制自愿驱逐数量
- **相关概念**：[[Deployment]] — PDB 通过 selector 关联 Deployment/StatefulSet 管理的 Pod
- **相关概念**：[[Pod Health Probes]] — Pod 的就绪状态影响 PDB 统计的 `availablePods`
- **易混对比**：[[Horizontal Pod Autoscaler (HPA)]] — HPA 按负载自动扩缩容，PDB 只保障自愿中断期间的可用副本底线
- **易混对比**：[[ResourceQuota]] — ResourceQuota 限制命名空间资源用量，与可用性预算无关

## 相关题目（共 5 题）
- [[05 - KCNA Practice Exam 5#Question 44|Exam 5 Q44]]：PDB 在自愿中断期间限制可同时中断的副本数量，维持最低可用副本数
- [[02 - KCNA Practice Exam 2#Question 4|Exam 2 Q4]]：PDB 中指定自愿中断期间必须保持可用的最小 Pod 数量的字段是 `minAvailable`
- [[02 - KCNA Practice Exam 2#Question 51|Exam 2 Q51]]：10 副本要求至少 60% 可用时，最佳设计是设置 `minAvailable: 60%`（`maxUnavailable: 41%` 会因向上取整仅留 50% 可用）
- [[03 - KCNA Practice Exam 3#Question 3|Exam 3 Q3]]：`minAvailable` 确保在自愿节点维护期间保持指定数量的 Pod 可用
- [[04 - KCNA Practice Exam 4#Question 44|Exam 4 Q44]]：PDB 通过 `minAvailable`/`maxUnavailable` 在节点排空等自愿中断期间维持健康副本底线

### Pod Failure Troubleshooting

# Pod Failure Troubleshooting · Pod 常见故障排查

> [!abstract] 一句话定义
> 排查 Pod 故障应优先通过 `kubectl describe pod <name>` 查看事件与退出码，区分容器启动后的 `CrashLoopBackOff`（应用异常退出）与启动前的 `ImagePullBackOff`（镜像拉取失败）。

## 核心要点
- **首选诊断步骤**：Pod 陷入 `CrashLoopBackOff` 或 `ImagePullBackOff` 时，首先执行 `kubectl describe pod <name>` 查看 `Events`、`Last State`（上次终止原因与退出码）及重启策略。
- **CrashLoopBackOff（启动后崩溃）**：容器成功启动但立即以非零退出码（non-zero exit code）退出，最常见原因是应用在启动阶段抛出未处理的异常（如缺少环境变量、配置错误、数据库迁移脚本失败、依赖加载失败）；kubelet 会进行指数退避重启（10s、20s、40s…最长 5 分钟）。
- **配合日志定位根因**：使用 `kubectl logs <pod-name> --previous` 查看上一次崩溃容器的日志（数据库迁移失败等场景尤其关键），多容器 Pod 需加 `-c <container-name>` 指定容器。
- **ImagePullBackOff（拉取失败）**：发生在容器启动之前；最常见且最易排查的原因是镜像名或 tag 拼写错误，应先用 `kubectl describe pod` 检查 Events 及 spec 中的镜像引用，其次检查镜像仓库认证凭证（imagePullSecrets）是否过期。

| 现象 | 发生阶段 | 最常见原因 | 首选排查命令 |
| --- | --- | --- | --- |
| `CrashLoopBackOff` | 容器启动后退出 | 应用未捕获异常、配置/环境变量缺失、迁移脚本错误 | `kubectl describe pod <name>` + `kubectl logs --previous` |
| `ImagePullBackOff` | 容器启动前 | 镜像名/tag 拼写错误、仓库凭证过期 | `kubectl describe pod <name>` 查看 Events |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆崩溃与拉取失败**：`CrashLoopBackOff` 是启动后异常退出；镜像仓库缺少认证导致的是 `ImagePullBackOff`，发生在启动之前。
> - **误判资源与网络因素**：CPU request/limit 过低通常导致 throttling（节流、延迟升高）而不会直接杀死进程；NetworkPolicy 阻断出口流量或 DNS 解析错误通常会伴随明确的连接/解析报错，而非启动后立即非零退出的最普遍原因。
> - **盲目操作**：未诊断就调大资源 limits 属于盲目试错；一开始就重启节点容器运行时破坏性强；扩容只缓解副本不足而非定位崩溃根因；节点级 `journalctl` 范围过大，不如 Pod 专属 Events 聚焦。

## 知识图谱关联
- **基础依赖**：[[kubectl Basics and Inspection]] — 使用 `kubectl describe pod <name>` 查看 Pod 专属事件与退出码
- **基础依赖**：[[kubectl logs]] — 使用 `kubectl logs <pod> --previous` 查看崩溃容器的上一次日志
- **相关概念**：[[Kubernetes Pod]] — 理解 Pod 生命周期阶段与重启策略有助于区分故障阶段
- **相关概念**：[[Pod Health Probes]] — 存活探针持续失败也会触发容器重启
- **相关概念**：[[kubelet]] — 负责在节点上执行容器重启与指数退避
- **相关概念**：[[Kubernetes Secrets]] — 镜像拉取凭证过期需检查 imagePullSecrets

## 相关题目（共 5 题）
- [[01 - KCNA Practice Exam 1#Question 61|Exam 1 Q61]]：Pod 陷入 CrashLoopBackOff 时优先用 `kubectl describe` 检查该 Pod 的事件以定位崩溃原因
- [[04 - KCNA Practice Exam 4#Question 42|Exam 4 Q42]]：应用启动后立即以非零退出码退出，最可能原因是启动阶段抛出未处理的异常
- [[03 - KCNA Practice Exam 3#Question 17|Exam 3 Q17]]：容器启动成功后几分钟内进入 CrashLoopBackOff，最可能是应用运行时初始化异常（如缺少配置/环境变量）
- [[03 - KCNA Practice Exam 3#Question 32|Exam 3 Q32]]：排查 ImagePullBackOff 的第一步是用 `kubectl describe pod` 检查事件并核对镜像名与 tag 拼写
- [[02 - KCNA Practice Exam 2#Question 62|Exam 2 Q62]]：数据库迁移时反复 CrashLoopBackOff，应通过 `kubectl describe pod` 查看退出码并配合 `kubectl logs --previous` 定位应用层根因

### StatefulSet

# StatefulSet · StatefulSet 有状态副本集

> [!abstract] 一句话定义
> StatefulSet 是为有状态工作负载（如数据库、消息队列）设计的控制器，为每个 Pod 提供稳定唯一的网络身份、独立持久卷以及有序的部署、扩缩容和终止管理。

## 核心要点
- **稳定可预测的身份**：为每个副本生成带序号的稳定 Pod 名与主机名（如 `app-0`、`app-1`），配合 `spec.serviceName` 指向的 Headless Service 实现稳定的 DNS 标识，Pod 重建或重新调度后身份不变。
- **独立持久化存储**：通过 `spec.volumeClaimTemplates` 为每个副本动态创建独立的 PVC 并绑定持久卷（PV），避免多实例共享存储冲突，重启或迁移后仍挂载原数据卷。
- **有序生命周期管理**：默认按序号顺序启动（`app-0` → `app-1`）、逆序终止（`app-2` → `app-1`），并支持有序扩缩容，降低分布式节点同时重启引发状态冲突（如脑裂 split-brain）的风险。
- **与 Deployment 的共性**：两者的 Pod 模板（`spec.template`）使用完全相同的容器规范结构，所有副本的容器定义一致；区别主要在于生命周期顺序、网络身份与存储管理方式。
- **无状态与有状态选型**：无状态 Web 应用用 Deployment，每节点代理用 DaemonSet，一次性批处理用 Job/CronJob；数据库等有状态应用用 StatefulSet。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **控制器选型混淆**：故障重启和副本扩缩容是 Deployment 等控制器通用能力，并非 StatefulSet 独有；跨可用区分布由拓扑分布约束（Topology Spread Constraints）等调度特性实现，而非 StatefulSet 本身。
> - **与 PDB/HPA 混淆**：PDB 管理自愿中断期间的可用性，HPA 按指标调整副本数，二者均不提供有状态身份管理。
> - **脑裂防护的边界**：StatefulSet 提供稳定身份与有序启动以降低冲突风险，但完整的防脑裂仍需应用自身的一致性协议（如 Raft）或仲裁机制；Leader Election 是分布式系统中的选主模式，并非 StatefulSet 内建功能。

## 知识图谱关联
- **基础依赖**：[[PersistentVolume and PersistentVolumeClaim]] — 通过 `volumeClaimTemplates` 为每个有状态副本绑定独立 PVC/PV
- **基础依赖**：[[Headless Service]] — 配合 `serviceName` 为 StatefulSet Pod 提供稳定的 DNS 网络标识
- **相关概念**：[[Init Container]] — 可在挂载持久卷后主容器启动前执行数据或 schema 初始化
- **易混对比**：[[Deployment]] — 两者 Pod 模板结构相同，但 Deployment 面向无状态副本，不保证有序身份
- **易混对比**：[[Pod Disruption Budget (PDB)]] — PDB 只限制自愿中断数量，不负责有状态身份与存储管理

## 相关题目（共 5 题）
- [[04 - KCNA Practice Exam 4#Question 28|Exam 4 Q28]]：需要持久化存储和稳定网络标识的有状态负载最适用 StatefulSet
- [[05 - KCNA Practice Exam 5#Question 7|Exam 5 Q7]]：稳定唯一身份与有序部署有助于降低分布式有状态应用冲突（如 split-brain）风险
- [[05 - KCNA Practice Exam 5#Question 8|Exam 5 Q8]]：Deployment 与 StatefulSet 的容器规范结构相同，所有副本容器定义一致
- [[02 - KCNA Practice Exam 2#Question 21|Exam 2 Q21]]：数据库等有状态应用的场景最适合由 StatefulSet 管理
- [[02 - KCNA Practice Exam 2#Question 25|Exam 2 Q25]]：StatefulSet 的定义特征是稳定唯一身份及通过 `volumeClaimTemplates` 提供独立持久存储

### Kubernetes REST API and Manifests

# Kubernetes REST API and Manifests · Kubernetes REST API 与 YAML 清单

> [!abstract] 一句话定义
> Kubernetes 中的所有资源均以结构化 REST API 对象形式由 API Server 管理，日常配置清单以人类可读的 YAML 编写，API 按 Alpha、Beta、GA 划分成熟度并提供至少 1 年的向后兼容保证。

## 核心要点
- **REST API 对象模型**：Pod、Deployment、Service 等集群资源都是结构化 API 对象，客户端通过 `GET`、`POST`、`PUT`、`PATCH`、`DELETE` 等 HTTP 方法经 API Server 访问和修改；网络传输底层常采用 JSON 编码，YAML 只是声明式清单的常用表示格式。
- **YAML 清单主流地位**：YAML 可读性强、易于编写和维护，适合描述复杂集群配置，是日常编写 Kubernetes 配置清单（Manifests）的主流格式；不应将其简单归类为纯文本或二进制格式。
- **向后兼容保证**：针对已发布的 GA 版本 API 编写的客户端代码，官方保证在发布后**至少 1 年（12 个月）**内保持向后兼容，无需修改即可继续工作。
- **API 成熟度等级**：
  - `Alpha`：实验特性，默认禁用，随时可能变更或移除，仅建议用于短期测试集群。
  - `Beta`：已经过充分测试，通常默认启用，被视为“足够安全”可用于一般用途，但版本迭代间仍可能出现不兼容变更（breaking changes），尚无 GA 的强兼容保证。
  - `GA (Stable)`：最稳定，具有强向后兼容保证，推荐用于关键生产负载。
  - `Deprecated`：已弃用并进入移除通道，不应再用于新开发。

| 成熟度等级 | 默认启用 | 兼容性保证 | 适用场景 |
| --- | --- | --- | --- |
| `Alpha` | 否 | 无，随时可能变更/移除 | 短期实验测试 |
| `Beta` | 是 | 较弱，仍可能不兼容 | 一般用途验证 |
| `GA / Stable` | 是 | 至少 12 个月强向后兼容 | 关键生产环境 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆资源模型与序列化格式**：把集群资源归类为“Text Objects”忽略了其结构化模型；仅称为“JSON/YAML Objects”只强调格式，未准确概括其通过 RESTful API 表示和操作的资源对象模型。
> - **记错兼容周期**：GA API 向后兼容保证是至少 1 年（12 个月），不是 6 个月，官方也未承诺 2 年或 3 年。
> - **混淆 Beta 与 GA/Alpha**：Beta 是“安全可用但仍可能有 breaking changes”；GA 才有完全稳定与强兼容保证；Alpha 默认禁用且实验性；Deprecated 即将移除。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 所有 REST API 请求的统一入口
- **相关概念**：[[kubectl apply]] — 基于 YAML 清单进行声明式资源管理的常用方式
- **相关概念**：[[etcd]] — API 对象的持久化存储后端
- **易混对比**：[[CustomResourceDefinition (CRD)]] — 扩展 API 资源类型时同样遵循 API 成熟度与版本演进规范

## 相关题目（共 4 题）
- [[05 - KCNA Practice Exam 5#Question 36|Exam 5 Q36]]：Pod 和 Service 等资源通过 API Server 以结构化 REST API 对象形式被访问和修改
- [[01 - KCNA Practice Exam 1#Question 62|Exam 1 Q62]]：Kubernetes 配置清单中的 Service 和 Pod 通常以 YAML 对象表示
- [[01 - KCNA Practice Exam 1#Question 50|Exam 1 Q50]]：Kubernetes API 在发布后保证至少 1 年（12 个月）向后兼容
- [[02 - KCNA Practice Exam 2#Question 53|Exam 2 Q53]]：`Beta` 级 API 被视为足够安全可用于一般用途，但仍不保证没有 breaking changes

### ResourceQuota

# ResourceQuota · ResourceQuota 命名空间资源配额

> [!abstract] 一句话定义
> ResourceQuota 在指定命名空间级别强制实施聚合资源硬上限，限制该命名空间内所有工作负载累计消耗的 CPU、内存以及 PVC、Service 等对象数量。

## 核心要点
- **命名空间级总量约束**：强制限制命名空间内的累计 CPU（`requests.cpu` / `limits.cpu`）、累计内存（`requests.memory` / `limits.memory`）以及 `pods`、`services`、`persistentvolumeclaims` 等资源对象数量。
- **防止资源耗尽**：防止单个团队或命名空间过度消耗集群资源，保障多租户环境下的容量边界。
- **命令行快速创建**：`kubectl create quota <name> --hard=cpu=1,memory=1Gi,pods=10,services=5` 或 `kubectl create quota my-quota --hard=cpu=8,memory=16Gi --namespace=production`（`quota` 是 `resourcequota` 的别名）。
- **与单 Pod 限制配合**：命名空间配额与容器级 `resources.limits` 配合，可同时约束工作负载自身边界和命名空间整体容量。

```bash
kubectl create quota my-quota --hard=cpu=8,memory=16Gi,pods=20 --namespace=production
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆 LimitRange 与 ResourceQuota**：`LimitRange` 只约束单个 Pod/容器粒度，不控制命名空间聚合总量；`ResourceQuota` 才是命名空间级聚合上限。
> - **混淆 HPA 与 PDB**：HPA 按指标调整副本数，PDB 保障自愿中断期间的可用副本数，均不能限制命名空间总 CPU/内存消耗。
> - **混淆优先级与网络策略**：`PriorityClass` 只影响 Pod 调度优先级，`NetworkPolicy` 控制网络流量，均不能限制命名空间累计内存。
> - **跨平台对象与臆造术语**：`ClusterResourceQuota` 是 Red Hat OpenShift 特有的集群级配额对象，并非标准 Kubernetes 资源；`ResourceClass`、`NamespacePolicy` 不是合法的 K8s 配额 API 对象；单独的 `Namespace` 只是逻辑边界，不会自动执行配额。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Namespaces]] — ResourceQuota 以命名空间为作用域强制实施聚合上限
- **易混对比**：[[LimitRange]] — LimitRange 约束单个 Pod/容器的默认与最小/最大限制，ResourceQuota 约束命名空间总量
- **易混对比**：[[Horizontal Pod Autoscaler (HPA)]] — HPA 调整副本数，不限制命名空间累计 CPU/内存消耗
- **相关概念**：[[Pod Disruption Budget (PDB)]] — 同属可用性与容量治理对象，但 PDB 管中断副本数而非资源用量

## 相关题目（共 4 题）
- [[02 - KCNA Practice Exam 2#Question 23|Exam 2 Q23]]：对命名空间内 CPU、内存、PVC 和 Service 数量实施聚合限制应使用 ResourceQuota
- [[02 - KCNA Practice Exam 2#Question 41|Exam 2 Q41]]：限制命名空间内所有 Pod 聚合内存上限的对象是 ResourceQuota
- [[04 - KCNA Practice Exam 4#Question 59|Exam 4 Q59]]：在 `production` 命名空间限制总 CPU 8 核、内存 16GiB 使用 ResourceQuota（可用 `kubectl create quota`）
- [[05 - KCNA Practice Exam 5#Question 61|Exam 5 Q61]]：ResourceQuota 专门限制指定命名空间内所有工作负载的累计内存消耗

### etcd

# etcd · etcd 分布式键值存储

> [!abstract] 一句话定义
> `etcd` 是基于 Raft 一致性算法的分布式强一致性键值存储，作为 Kubernetes 集群所有状态与配置数据的“事实来源”（source of truth）。

## 核心要点
- **集群状态的事实来源**：保存 Pod 定义、Service 配置、持久卷（PV）等全部集群元数据，控制平面各组件均通过 API Server 依赖它读写状态，以维持集群状态的一致视图。
- **单一职责**：`etcd` 只负责数据存储与一致性维护，不直接提供 REST 请求处理、负载均衡、网络策略或容器调度执行能力。
- **Raft 共识与高可用仲裁（Quorum）**：基于 Raft 算法进行共识决策；高可用部署必须配置**奇数个成员节点**（最少 3 个，如 3、5），以便在节点故障或网络分区时仍维持多数派（`N/2 + 1`），防止脑裂（split-brain）。
- **跨可用区部署**：应将奇数个 `etcd` 成员分布在不同可用区，避免将成员集中在同一可用区形成单点故障，同时兼顾容错与仲裁能力。
- **约 1.5MB 大小限制的含义**：指的是**单个 value 的建议最大尺寸**（可通过 `--max-request-bytes` 调整），旨在防止大对象写入影响性能与稳定性，而不是整个数据库文件的总大小或所有 key 的总配额。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **把 API Server 当事实存储**：API Server 是无状态的 REST 入口，真正的数据持久化在 `etcd`。
> - **误读 1.5MB 限制**：它不是整个 `etcd` 数据库文件上限、单节点最佳容量或所有 key 的总存储配额。
> - **混淆 HA 仲裁与备份/网络优化**：跨可用区部署奇数节点是为了防止脑裂的 Raft 仲裁要求，而非每日云备份灾难恢复、网络隔离优化或单可用区低延迟。
> - **职责误判**：跨节点流量负载均衡由 `kube-proxy` 等网络机制负责，Pod 节点选择由 `kube-scheduler` 负责，容器运行由节点组件负责，均非 `etcd` 职责。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 所有对 etcd 的读写均经由 API Server 发起
- **相关概念**：[[Kubernetes Cluster Architecture]] — etcd 是控制平面的核心状态存储组件
- **相关概念**：[[Kubernetes Secrets]] — Secret 等敏感元数据同样编码存储在 etcd 中
- **易混对比**：[[kube-controller-manager]] — etcd 被动存储状态，控制器主动监听并调谐状态

## 相关题目（共 4 题）
- [[02 - KCNA Practice Exam 2#Question 35|Exam 2 Q35]]：1.5MB 限制指单个 value 的建议最大尺寸而非数据库总容量
- [[04 - KCNA Practice Exam 4#Question 17|Exam 4 Q17]]：`etcd` 是集群所有状态与配置数据的“事实来源”
- [[04 - KCNA Practice Exam 4#Question 21|Exam 4 Q21]]：高可用 `etcd` 初始部署时配置跨可用区奇数成员以维持仲裁、防止脑裂
- [[05 - KCNA Practice Exam 5#Question 38|Exam 5 Q38]]：`etcd` 用于保存集群配置和状态数据，不直接执行负载均衡或调度

### Pod Health Probes

# Pod Health Probes · 容器健康检查探针（Probes）

> [!abstract] 一句话定义
> Kubernetes 通过存活（Liveness）、就绪（Readiness）和启动（Startup）三种探针监控容器健康状态，分别负责故障重启、Service 流量接入控制与慢启动保护。

## 核心要点
- **Liveness Probe（存活探针）**：检测容器运行期间是否存活/响应，连续失败达到 `failureThreshold` 时按 `restartPolicy` 自动重启容器，用于从死锁或无响应状态中恢复。
- **Readiness Probe（就绪探针）**：周期性检测容器是否已准备好接收流量；失败时即使容器仍在运行，Pod 也会变为 `Not Ready`（如 `0/1`），并被排除出 Service 的可用端点（Endpoints/EndpointSlice），**不会重启容器**。
- **Startup Probe（启动探针）**：仅在容器启动初始化阶段检测应用是否启动完成；慢启动应用必须等 Startup Probe 成功后才算通过初始化阶段。
- **标准执行顺序**：若配置了 `startupProbe`，它**最先执行且必须成功**；成功之后，`readinessProbe` 与 `livenessProbe` 才会在容器整个生命周期内**并发（concurrently）独立执行**。若未配置 `startupProbe`，Readiness 和 Liveness 探针将立即开始执行。

| 探针 | 失败动作 | 主要目的 |
| --- | --- | --- |
| `startupProbe` | 在启动期内反复探测，超时则重启容器 | 防止慢启动应用被存活探针误杀 |
| `readinessProbe` | 从 Service 端点摘除，不重启容器 | 确保未就绪实例不接收流量 |
| `livenessProbe` | 按 `restartPolicy` 重启容器 | 自动恢复死锁或无响应容器 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆就绪与存活探针**：Readiness 失败只切流量不重启容器；需要运行期无响应时自动重启容器的是 `livenessProbe`。
> - **混淆探针执行顺序**：不是 Liveness 先于 Startup，也不是三种探针同时启动；正确顺序是 `Startup` 先成功，随后 `Readiness` 与 `Liveness` 并发运行。
> - **资源对象误判**：`resourceQuota`（ResourceQuota）是命名空间资源配额限制，不是健康检查机制。
> - **与其他机制混淆**：PDB 限制自愿中断，不控制基于就绪状态的流量路由；Topology Spread Constraints 影响跨故障域调度；StorageClass Provisioner 负责动态存储供应，均与就绪探针无关。

## 知识图谱关联
- **基础依赖**：[[kubelet]] — 探针由节点上的 kubelet 周期性执行并执行重启或更新 Ready 条件
- **相关概念**：[[Kubernetes Pod]] — 探针结果直接影响 Pod 的 Ready 状态与容器重启行为
- **相关概念**：[[Endpoints and EndpointSlice]] — Readiness Probe 失败时从 Service 端点列表中摘除该 Pod IP
- **易混对比**：[[Pod Failure Troubleshooting]] — CrashLoopBackOff 可能由启动异常或 Liveness Probe 持续失败触发

## 相关题目（共 3 题）
- [[03 - KCNA Practice Exam 3#Question 60|Exam 3 Q60]]：`livenessProbe` 在容器运行期间无响应时按重启策略自动重启容器
- [[04 - KCNA Practice Exam 4#Question 63|Exam 4 Q63]]：探针执行顺序为 Startup Probe 先成功，随后 Readiness 与 Liveness Probe 并发独立执行
- [[05 - KCNA Practice Exam 5#Question 46|Exam 5 Q46]]：Readiness Probe 失败使 Pod 处于非就绪状态（0/1）并被排除出 Service 可用端点以阻止流量进入

### Rolling Update and Rollback

# Rolling Update and Rollback · Deployment 滚动更新与回滚

> [!abstract] 一句话定义
> `RollingUpdate` 是 Deployment 默认的更新策略，通过逐步替换新旧版本 Pod 实现零停机发布；配合发布历史（rollout history）与 `rollout undo` 可快速回滚到稳定版本。

## 核心要点
- **默认更新策略**：`.spec.strategy.type: RollingUpdate` 为默认值，滚动更新时逐步创建新版本 Pod 并终止旧版本 Pod，平滑完成版本切换。
- **可用性控制参数**：`maxSurge`（允许超出期望副本数的最大 Pod 数/比例）与 `maxUnavailable`（更新期间允许不可用的最大 Pod 数/比例，默认均为 25%），确保更新期间服务不中断。
- **查看发布历史**：`kubectl rollout history deployment/api-service` 可查看所有历史修订版本（revisions），对应底层管理的各个 ReplicaSet。
- **记录变更原因**：更新时通过 `--record`（或 CI/CD 写入 `kubernetes.io/change-cause` 注解），可在 `rollout history` 中同时显示每次版本变更的触发原因。
- **执行回滚**：先通过 `rollout history` 确认目标修订版本，再执行 `kubectl rollout undo deployment/api-service --to-revision=<N>` 回滚到指定稳定版本。

```bash
kubectl rollout history deployment/api-service
kubectl rollout undo deployment/api-service --to-revision=2
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆更新策略**：`Recreate` 会先删除所有旧 Pod 再创建新 Pod（存在停机时间）；Blue-Green（蓝绿部署）是双环境整体切换；Canary（金丝雀发布）是先小流量灰度验证，均非默认的 `RollingUpdate`。
> - **混淆职责边界**：`RollingUpdate` 关注增量发布而非回滚本身（回滚由 `kubectl rollout undo` 完成），也不负责流量负载均衡（由 Service 与 kube-proxy 负责）。
> - **错误的历史查询命令**：`kubectl get events` 只显示近期事件而非完整修订历史；`kubectl describe --show-revisions` 是不存在的参数；`kubectl version` 只显示客户端/服务端版本，不接受资源名参数。

## 知识图谱关联
- **基础依赖**：[[Deployment]] — 滚动更新与回滚是 Deployment 管理 ReplicaSet 版本的核心能力
- **相关概念**：[[Deployment Rollout Monitoring]] — 使用 `kubectl rollout status` 实时观察滚动发布进度
- **相关概念**：[[Pod Health Probes]] — 就绪探针配合 `maxUnavailable` 保证新 Pod 就绪后才接入流量
- **易混对比**：[[Canary Deployment]] 与 [[Blue-Green Deployment]] — 区别于原生 RollingUpdate 的灰度与双环境发布策略

## 相关题目（共 3 题）
- [[04 - KCNA Practice Exam 4#Question 5|Exam 4 Q5]]：`RollingUpdate` 策略通过逐步替换 Pod 并借助 `maxSurge`/`maxUnavailable` 避免服务中断
- [[04 - KCNA Practice Exam 4#Question 22|Exam 4 Q22]]：Kubernetes Deployment 默认的更新策略是 `RollingUpdate`
- [[04 - KCNA Practice Exam 4#Question 3|Exam 4 Q3]]：使用 `kubectl rollout history deployment/api-service` 查看历史版本及变更原因以支持回滚

### kube-controller-manager

# kube-controller-manager · kube-controller-manager 控制器管理器

> [!abstract] 一句话定义
> `kube-controller-manager` 在控制平面运行多个控制器（control loops），持续将集群实际状态调谐（reconcile）至用户声明的期望状态，并在节点失联时通过驱逐与重建实现自愈。

## 核心要点
- **调谐期望状态**：持续监听集群状态，将实际状态（actual state）向配置中声明的期望状态（desired state）调谐，确保部署的应用符合指定配置。
- **集群级自动化运维**：负责副本数维持（如 Deployment/ReplicaSet 控制器）、节点生命周期管理、端点维护等集群范围控制逻辑，而非单次调度或单节点容器操作。
- **Node Controller 默认驱逐超时**：当节点不可达（unreachable）时，默认等待 **5 分钟**（`--pod-eviction-timeout=5m0s`）才会驱逐该节点上的 Pod，兼顾避免短暂网络抖动误驱逐与宕机后的及时恢复。
- **自愈重建**：Pod 被驱逐后，工作负载控制器会维持期望副本数，在健康的可用节点上重新调度并启动替代 Pod，而不是永久删除或卡在 `Terminating`。
- **注意区分 `cloud-controller-manager`**：云厂商相关的节点、路由、负载均衡与云盘控制逻辑由独立的 `cloud-controller-manager` 负责。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **误把 etcd 当主动执行者**：`etcd` 只是被动存储状态的分布式键值库，不具备主动监控和强制执行配置的能力。
> - **混淆 Scheduler 与 Controller**：`kube-scheduler` 只在 Pod 创建时做一次节点选择；`kube-controller-manager` 持续循环调谐集群状态。
> - **混淆节点级与集群级职责**：`kubelet` 只管本节点的 Pod/容器生命周期，不负责集群级应用配置调谐。
> - **记错驱逐参数**：默认超时是 5 分钟（不是 1、2 或 10 分钟）；节点失联后 Pod 会被控制器自动重建到健康节点，而非仅标记为 Failed 不再恢复。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — 控制器通过 API Server 监听对象变化并写回期望状态
- **基础依赖**：[[etcd]] — 集群状态的实际存储位置，供控制器比对实际状态与期望状态
- **相关概念**：[[Kubernetes Workload Controllers]] — 由控制器管理器承载的具体工作负载控制循环
- **相关概念**：[[Pod Disruption Budget (PDB)]] — 约束节点维护驱逐时的可用副本底线
- **易混对比**：[[kube-scheduler]] — 调度器只做一次性节点选择，控制器负责持续调谐与自愈

## 相关题目（共 3 题）
- [[04 - KCNA Practice Exam 4#Question 1|Exam 4 Q1]]：`kube-controller-manager` 持续确保应用符合指定配置（调谐期望状态）
- [[03 - KCNA Practice Exam 3#Question 28|Exam 3 Q28]]：节点不可达导致 Pod 被驱逐后，自愈机制会在健康节点重新调度重建
- [[03 - KCNA Practice Exam 3#Question 30|Exam 3 Q30]]：Node Controller 在驱逐不可达节点 Pod 前默认等待 5 分钟

### CronJob and Job

# CronJob and Job · CronJob 与 Job 控制器

> [!abstract] 一句话定义
> CronJob 按预定义 cron 时间表周期性地创建 Job 对象，再由 Job 控制器创建运行至完成的 Pod，适用于定时与一次性批处理任务。

## 核心要点
- **CronJob 到 Pod 的完整链路**：CronJob 到达预定执行时间 → CronJob controller 创建 `Job` 对象 → Job controller 接管并创建 `Pod` → `kube-scheduler` 将 Pod 分配到节点 → 节点上的 `kubelet` 启动容器。
- **分层职责保障可靠性**：控制器只负责生成任务对象，调度与容器执行由控制平面调度器和节点代理分别完成，保证了定时任务的可靠性与可重复性。
- **cron 时间表语法**：`spec.schedule` 采用类 Linux crontab 格式（如 `0 2 * * *` 表示每天凌晨 2 点），也可通过 `spec.timeZone` 指定时区。
- **运行至完成即终止**：Job 中的 Pod 成功完成后进入 `Succeeded` 状态，CronJob 可保留历史 Job/Pod 供审计，与 Deployment 维持常驻副本的模式不同。

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: daily-backup
spec:
  schedule: "0 2 * * *"
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
            - name: backup
              image: busybox
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆控制器分工**：`kubelet` 只运行已被调度到本节点的 Pod，不管理 CronJob；`kube-apiserver` 只存储资源定义而不执行任务；`kube-scheduler` 调度的是 `Pod` 而非 `CronJob`。
> - **与常驻工作负载混淆**：DaemonSet 确保每节点运行副本、Deployment 负责滚动更新与副本扩缩容、StatefulSet 管理有状态应用，三者均不提供按预定义时间表运行任务的能力。
> - **CronJob 不直接创建 Pod**：到达时间点时 CronJob 先生成 `Job` 对象，再由 Job 控制器生成 Pod，而不是 CronJob 直接拉起容器。

## 知识图谱关联
- **基础依赖**：[[kube-controller-manager]] — CronJob 与 Job 控制器均运行在控制器管理器中
- **相关概念**：[[Kubernetes Workload Controllers]] — 在批处理与常驻服务控制器之间进行选型
- **相关概念**：[[Kubernetes Garbage Collection]] — 自动清理已完成或超过历史保留数量的 Job/Pod
- **易混对比**：[[Deployment]] — Deployment 持续维持常驻副本，CronJob/Job 运行至完成即结束

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 46|Exam 1 Q46]]：CronJob 到点后先由 CronJob controller 创建 Job，再由 Job controller 创建 Pod 并经调度与 kubelet 启动
- [[02 - KCNA Practice Exam 2#Question 31|Exam 2 Q31]]：按预定义时间表运行周期性批处理任务最有用的资源是 CronJob

### Init Container

# Init Container · Init Container（初始化容器）

> [!abstract] 一句话定义
> Init Container 是在 Pod 内主应用容器启动之前按顺序串行执行并运行至完成的一次性容器，用于完成应用启动所必需的预置与初始化任务。

## 核心要点
- **顺序执行至完成**：在 `spec.initContainers` 中定义，按声明顺序依次执行，前一个成功退出（退出码为 0）后才会启动下一个；全部成功后主应用容器才开始启动。
- **典型用途**：准备目录、下载文件、拉取依赖、生成或等待配置就绪等应用启动前置条件（配置环境变量只是可能用途之一，并非全部定义）。
- **结合 PVC 初始化持久数据**：将 Init Container 与 `PersistentVolumeClaim`（PVC）挂载结合，可在主应用启动前完成持久卷上的数据准备，例如在持久卷上初始化数据库表结构（database schema）。
- **失败处理**：若 Init Container 失败退出，Kubernetes 会根据 Pod 的 `restartPolicy` 反复重启该 Init Container，主应用容器会一直等待。
- **资源特性**：与主容器不同，Init Container 不支持 `livenessProbe`、`readinessProbe` 或 `startupProbe`；若配置了多个 Init Container 的 `requests`/`limits`，Pod 的有效调度资源会取各阶段最大值。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **以偏概全**：把“初始化环境变量”当作 Init Container 的全部定义，忽略了目录准备、数据下载与依赖等待等更广泛用途。
> - **职责误判**：Init Container 不天然等同于额外的安全隔离机制，也不负责持续管理主应用容器运行期间产生的日志（日志采集通常由 Sidecar 或节点级 DaemonSet 负责）。
> - **场景混淆**：将 `Init Containers + PVC` 的持久数据初始化场景与实时流数据处理、无状态应用动态扩缩容（HPA）或网络访问控制（NetworkPolicy）混淆；无状态应用通常也不需要挂载 PVC。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Init Container 是 Pod 生命周期中主容器启动前的串行初始化阶段
- **相关概念**：[[PersistentVolume and PersistentVolumeClaim]] — 通过挂载 PVC 在持久卷上完成数据库 schema 等预初始化
- **相关概念**：[[StatefulSet]] — 常结合 `volumeClaimTemplates` 与 Init Container 初始化有状态实例
- **易混对比**：[[Sidecar Pattern]] — Init Container 运行至完成即退出，而 Sidecar 与主容器并行持续运行

## 相关题目（共 2 题）
- [[05 - KCNA Practice Exam 5#Question 52|Exam 5 Q52]]：Init Container 的核心用途是在主容器启动前执行预启动/初始化任务
- [[04 - KCNA Practice Exam 4#Question 26|Exam 4 Q26]]：Init Container 结合 PVC 可在主应用启动前完成持久化数据准备（如初始化数据库表结构）

### Kubernetes API Server

# Kubernetes API Server · Kubernetes API Server

> [!abstract] 一句话定义
> `kube-apiserver` 是 Kubernetes 集群的中央管理实体与统一 RESTful API 入口，负责处理资源请求、执行认证授权与准入控制，并将状态持久化到 `etcd`。

## 核心要点
- **统一交互入口**：为 `kubectl`、控制器、调度器及节点代理等所有客户端提供对 Pod、Service、Deployment 等资源的 RESTful CRUD 操作入口。
- **请求处理链路**：接收请求后依次执行身份认证（Authentication）、授权（Authorization）、准入控制（Admission Control），校验通过后将资源状态写入 `etcd`。
- **只管理定义不执行工作**：API Server 本身只存储和管理资源定义，不直接执行任务或创建 Pod；实际容器创建由节点上的 `kubelet` 配合容器运行时完成。
- **默认授权模式**：在未使用 `--authorization-config` 且未显式指定 `--authorization-mode` 时，API Server 默认授权模式为 `AlwaysAllow`（放行所有请求，不做授权检查）。
- **生产环境授权配置**：`RBAC`（基于角色的访问控制）与 `Node`（节点授权插件）均需显式启用；生产环境（如 kubeadm 集群）通常配置 `--authorization-mode=Node,RBAC`。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **误把存储或控制器当 API 入口**：`etcd` 仅负责存储配置与状态数据，不处理 RESTful 请求；`kube-controller-manager` 运行各类控制器（如 NodeController、ReplicationManager），但不对外提供统一 API；`kubelet` 是节点代理。
> - **误把 RBAC 当作默认值**：原生未显式配置时默认是 `AlwaysAllow` 而非 `RBAC`（kubeadm 等发行版会在安装时主动设置 `Node,RBAC`，容易让人误以为源码默认就是 RBAC）。
> - **混淆其余授权插件**：`AlwaysDeny` 会拒绝所有请求导致集群不可用；`Node` 是基于节点身份的授权插件，均不是 API Server 的默认授权模式。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Cluster Architecture]] — API Server 是控制平面的核心中枢
- **基础依赖**：[[etcd]] — API Server 将校验后的资源状态持久化到 etcd
- **相关概念**：[[Kubernetes REST API and Manifests]] — 客户端通过 YAML/JSON 清单向 API Server 发起 RESTful 请求
- **相关概念**：[[Kubernetes RBAC]] — 生产环境用于替代默认 `AlwaysAllow` 的细粒度授权机制
- **易混对比**：[[Metrics Server (metrics.k8s.io)]] — 通过 API 聚合层扩展指标 API，区别于主 API Server 的资源管理职责

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 30|Exam 1 Q30]]：`kube-apiserver` 作为中央管理实体处理集群资源的 RESTful 请求
- [[04 - KCNA Practice Exam 4#Question 19|Exam 4 Q19]]：未使用 `--authorization-config` 时 `--authorization-mode` 默认为 `AlwaysAllow`

### Kubernetes Workload Controllers

# Kubernetes Workload Controllers · Kubernetes 工作负载控制器概览

> [!abstract] 一句话定义
> Kubernetes 提供 Deployment、StatefulSet、DaemonSet 和 Job/CronJob 等工作负载控制器，分别针对无状态服务、有状态应用、节点级守护进程和批处理任务维持期望运行状态。

## 核心要点
- **Deployment**：用于管理无状态应用，通过底层 ReplicaSet 维持指定副本数，内置声明式扩缩容、滚动更新（RollingUpdate）与回滚（rollback）能力。
- **StatefulSet**：用于有状态应用（如数据库、消息队列），提供稳定的网络标识（有序 Pod 名与主机名）、`volumeClaimTemplates` 持久化存储以及有序的部署、扩缩容和终止。
- **DaemonSet**：确保每个（或匹配 `nodeSelector`/亲和性规则的选定）节点上运行一个 Pod 副本，节点增减时自动创建或清理，常用于日志采集器、监控代理与网络插件。
- **CronJob 与 Job**：CronJob 使用类 Linux crontab 的 cron 表达式按周期创建 Job，Job 控制器再创建运行至完成的 Pod，适用于定时离线批处理任务。
- **裸 Pod vs 控制器**：直接创建的 Pod 没有副本维持、自愈和滚动更新能力，生产环境应通过合适的工作负载控制器管理。

| 需求场景 | 推荐控制器 |
| --- | --- |
| 多副本无状态 Web 应用、零停机滚动更新与回滚 | `Deployment` |
| 数据库、消息队列等需稳定身份与独立持久卷 | `StatefulSet` |
| 每个节点运行日志采集/监控/安全代理 | `DaemonSet` |
| 每小时/每天定时运行的离线批处理任务 | `CronJob`（底层创建 `Job`） |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **用 Deployment 跑定时批处理**：Deployment 维持常驻副本，不提供 cron 定时调度；周期性批处理应使用 `CronJob`。
> - **用 StatefulSet 跑无状态 Web 服务**：徒增有序启动与存储绑定复杂度，无状态应用应优先使用 `Deployment`。
> - **用 DaemonSet 替代可控副本数应用**：DaemonSet 副本数由节点数决定，无法像 Deployment 那样自由指定任意业务副本数。
> - **运行一次即结束的批任务误用常驻控制器**：Job/CronJob 运行至完成即结束，而非长期驻留。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — 所有工作负载控制器最终都通过管理 Pod 模板来落地应用实例
- **相关概念**：[[Deployment]] — 无状态应用与滚动更新最常用的控制器
- **相关概念**：[[StatefulSet]] — 提供稳定身份与持久卷的有状态控制器
- **相关概念**：[[DaemonSet]] — 保证每个节点运行一个守护 Pod 的控制器
- **相关概念**：[[CronJob and Job]] — 负责定时与一次性批处理任务的控制器

## 相关题目（共 2 题）
- [[03 - KCNA Practice Exam 3#Question 7|Exam 3 Q7]]：按周期多次运行的批处理任务推荐使用 `CronJob`
- [[03 - KCNA Practice Exam 3#Question 21|Exam 3 Q21]]：需要多副本、滚动更新和便捷回滚的无状态 Web 应用应使用 `Deployment`

### CustomResourceDefinition (CRD)

# CustomResourceDefinition (CRD) · 自定义资源定义（CRD）与 API 扩展

> [!abstract] 一句话定义
> CustomResourceDefinition（CRD）允许开发者在 Kubernetes 主 API 中注册自定义资源类型，使自定义对象能够像内置 Pod、Service 一样通过 `kubectl` 和 API Server 进行声明式管理。

## 核心要点
- **扩展 Kubernetes API**：通过 `apiextensions.k8s.io/v1` 的 `CustomResourceDefinition` 声明自定义资源（如 `Application`、`Database`、`Prometheus`），无需修改 Kubernetes 源码即可扩展 API。
- **声明式与自动化结合**：CRD 常与自定义 Controller / Operator 配合，由控制器监听自定义资源实例并执行调谐逻辑（如 Argo CD 的 `Application`、cert-manager 的 `Certificate`）。
- **使用方式**：创建 CRD 后，即可使用 `kubectl apply -f custom-resource.yaml` 创建自定义资源实例（Custom Resource, CR），并通过 `kubectl get <plural-name>` 查看。
- **另一种扩展机制——API 聚合层**：`API Aggregation Layer` 用于将多个独立的 API Server 聚合呈现为单一 API Server 入口（如 `metrics-server`、`prometheus-adapter`），与 CRD 机制不同。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **混淆 CRD 与 API Aggregation Layer**：CRD 直接在主 API Server 中注册新资源类型（依赖 kube-apiserver 的 CRD 存储与校验）；API 聚合层通过 `APIService` 对象代理到独立的 API Server，适用于需要自定义鉴权/存储或高性能独立服务的场景。
> - **臆造术语**：`ExtendedAPIResource` 和 `Kubernetes Resource Extension (KRE)` 均不是 Kubernetes 中存在的 API 扩展机制或术语。

## 知识图谱关联
- **基础依赖**：[[Kubernetes API Server]] — CRD 由主 API Server 承载并提供 RESTful 端点
- **相关概念**：[[Metrics Server (metrics.k8s.io)]] — 通过 API Aggregation Layer 扩展指标 API 的典型例子
- **相关概念**：[[GitOps]] — Argo CD/Flux 大量依赖 CRD 定义声明式交付对象
- **易混对比**：[[Kubernetes REST API and Manifests]] — 内置 API 资源与 CRD 自定义资源在对象模型与成熟度上的关系

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 48|Exam 3 Q48]]：`CustomResourceDefinition (CRD)` 允许开发者定义和使用自己的资源类型以扩展 Kubernetes API

### Immutable ConfigMaps and Secrets

# Immutable ConfigMaps and Secrets · 不可变 ConfigMap 与 Secret

> [!abstract] 一句话定义
> ConfigMap 和 Secret 支持将顶层 `immutable` 属性设置为 `true`，使数据在创建后无法被修改，从而防止运行中的应用因配置被意外更新而受到影响。

## 核心要点
- **顶层 `immutable: true`**：在 ConfigMap 或 Secret 清单中设置 `immutable: true` 后，对象数据即被锁定，确保创建后不可更改。
- **更新报错保护**：一旦设为不可变，任何尝试更新该对象的 `data` 或 `stringData` 的请求都会返回 API 错误，防止误修改影响运行中的应用。
- **适用范围限定**：Pods、Deployments、Services、Ingresses、StatefulSets 和 DaemonSets 均不提供这种顶层的 `immutable: true` 属性。
- **特定字段天然不可变 vs 整体不可变**：Service 的 `clusterIP` 等个别字段在创建后本身具有不可变性，但并非通过 `immutable: true` 属性实现；若需更新不可变 ConfigMap/Secret 的内容，只能新建对象并切换引用。

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
immutable: true
data:
  config.yaml: |
    feature_flag: enabled
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **扩大 immutable 属性适用范围**：误以为 Pods/Deployments、Services/Ingresses 或 StatefulSets/DaemonSets 也支持通过 `immutable: true` 锁定全部数据。
> - **混淆字段不可变与对象不可变**：把 Service `clusterIP` 等特定字段天然不可变，与 ConfigMap/Secret 专用的顶层 `immutable: true` 属性混为一谈。

## 知识图谱关联
- **基础依赖**：[[ConfigMap]] — 配置字典对象，支持 `immutable: true` 锁定键值数据
- **基础依赖**：[[Kubernetes Secrets]] — 敏感信息对象，同样支持 `immutable: true` 锁定敏感数据
- **相关概念**：[[Kubernetes REST API and Manifests]] — 不可变对象在 API 更新校验时拒绝 `data` 变更
- **相关概念**：[[Deployment]] — 通常通过引用新的 ConfigMap/Secret 名称触发滚动更新以替代原地修改不可变配置

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 62|Exam 4 Q62]]：ConfigMap 和 Secret 可使用顶层 `immutable: true` 属性确保创建后数据不可被修改

### Kubernetes Garbage Collection

# Kubernetes Garbage Collection · Kubernetes 垃圾回收

> [!abstract] 一句话定义
> Kubernetes 垃圾回收器（Garbage Collector）自动清理不再被引用的无效集群资源，如孤立的 ReplicaSets、已终止的 Pods 和已完成的 Jobs，保持集群元数据整洁。

## 核心要点
- **自动清理无效资源**：垃圾回收器会自动清理孤立的 ReplicaSets（orphaned ReplicaSets，如超出 `revisionHistoryLimit` 的旧版本或所属 Deployment 已删除且无活跃副本管理的 RS）、已终止的 Pods 以及已完成的 Jobs（如配置了 `ttlSecondsAfterFinished` 的 Job）。
- **基于 OwnerReference 的级联回收**：当删除带有级联策略的父对象（如删除 Deployment）时，控制器会依据 `ownerReferences` 清理其子对象（ReplicaSet、Pod），避免孤儿资源持续累积。
- **常见清理范围**：已终止的 Pod（`--pod-gc-threshold` 控制保留数量，避免大量 Completed/Failed Pod 拖慢 API Server 与控制器）。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **仍在使用的活跃资源不会被回收**：活跃的 ReplicaSets/Pods、ServiceAccounts、已绑定的 PersistentVolumes（PV）、当前 Deployment、HPA、Ingress、CronJob 和活跃 Service 均在使用中，不会被垃圾回收器清理。
> - **与正常扩缩容/存储回收策略区分**：垃圾回收针对的是“不再有用或失去所有者”的元数据对象，而不是直接删除正在提供服务的实例或随意清空仍被 PVC 引用的 PV。

## 知识图谱关联
- **基础依赖**：[[Deployment]] — Deployment 删除或滚动更新后产生的旧 ReplicaSet 与终止 Pod 依赖垃圾回收清理
- **相关概念**：[[CronJob and Job]] — 已完成 Job 及其 Pod 是垃圾回收与 TTL 清理的重要对象
- **相关概念**：[[kube-controller-manager]] — 垃圾回收控制器与 TTL-after-finished 控制器均运行于控制平面

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 48|Exam 1 Q48]]：Kubernetes 垃圾回收器自动清理孤立的 ReplicaSets、已终止的 Pods 等不再使用的资源

### Kubernetes Namespaces

# Kubernetes Namespaces · Kubernetes 命名空间（Namespaces）

> [!abstract] 一句话定义
> Namespace 是 Kubernetes 集群内逻辑隔离资源并划分名称作用域的机制，安装后默认包含 `default`、`kube-system`、`kube-public` 和 `kube-node-lease` 四个命名空间。

## 核心要点
- **`default`**：存放未显式指定命名空间的用户应用与资源，日常开发测试的默认归属地。
- **`kube-system`**：存放 Kubernetes 系统组件对象（如 API Server、Controller Manager、Scheduler、CoreDNS、kube-proxy 等静态 Pod 或系统服务）。
- **`kube-public`**：用于存放集群级公共信息（如集群签名 ConfigMap），通常允许未经认证的公开读取。
- **`kube-node-lease`**：存放节点租约（Lease）对象，通过节点心跳租约机制支撑高频率的节点存活检测，减轻 API Server 与 etcd 压力。
- **作用边界**：Namespace 提供对象名称唯一性作用域，并可配合 `ResourceQuota`、`LimitRange` 和 RBAC 实现多团队资源配额与权限隔离，但**不提供节点级物理隔离，也不直接保证 Pod 跨节点分布**。

| 默认命名空间 | 主要用途 |
| --- | --- |
| `default` | 未指定命名空间的用户资源 |
| `kube-system` | 集群系统组件对象 |
| `kube-public` | 可公开读取的集群公共信息 |
| `kube-node-lease` | 节点租约（Lease）与心跳对象 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **臆造默认命名空间**：`kube-node`、`kube-config`、`kube-services`、`kube-controller`、`kube-scheduler` 均不是默认命名空间，不要按组件名望文生义。
> - **遗漏默认项**：容易漏掉 `default` 或 `kube-public`；完整集合必须是上述四个。
> - **过度理解隔离能力**：Namespaces 不等同于多用户安全隔离或节点调度约束，仅用于安全隔离是片面的，且不能保证 Pod 跨节点分布。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Cluster Architecture]] — Namespace 是集群内划分逻辑资源边界的对象
- **相关概念**：[[ResourceQuota]] — 在指定命名空间内强制实施聚合资源上限
- **相关概念**：[[Kubernetes RBAC]] — Role/RoleBinding 在命名空间内授权，配合 Namespace 实现多租户隔离
- **相关概念**：[[Kubernetes Labels and Selectors]] — 命名空间内仍通过 Labels/Selectors 进行细粒度资源分组

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 56|Exam 3 Q56]]：Kubernetes 默认创建的四个命名空间是 `default`、`kube-system`、`kube-public`、`kube-node-lease`

### LimitRange

# LimitRange · LimitRange 资源限制范围

> [!abstract] 一句话定义
> LimitRange 用于在命名空间内为 Pod 和容器设置默认的 requests/limits（`default`、`defaultRequest`）以及最小/最大资源约束（`min`、`max`）。

## 核心要点
- **单对象粒度约束**：作用于命名空间内的单个 Pod 或容器，可设置默认资源请求与限制、最小值和最大值，避免单个 Pod 无限制占用资源或配置过小导致调度失败。
- **关键字段**：`default`（默认 limits）、`defaultRequest`（默认 requests）、`min`、`max`，均定义在 `spec.limits` 列表中，按 `type: Container` 或 `type: Pod` 生效。
- **无 LimitRange 时的行为**：Pod 显式指定 `resources.limits` 时，即使没有 LimitRange 也会原样生效，不会被拒绝或忽略；Kubernetes 也不会自动创建 LimitRange。
- **与 ResourceQuota 配合**：LimitRange 管单 Pod/容器边界，ResourceQuota 管命名空间聚合总量，两者常结合使用。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **误以为无 LimitRange 会拒绝 Pod**：显式设置了 `resources.limits` 的 Pod 在没有 LimitRange 的命名空间中仍会正常被接受并按配置生效。
> - **误以为会静默忽略 limits 或自动创建**：K8s 不会静默忽略用户显式指定的 limits，也不会自动为命名空间创建默认 LimitRange。
> - **与 ResourceQuota 混淆**：LimitRange 不限制命名空间内所有 Pod 的累计资源总量，聚合上限属于 ResourceQuota。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Namespaces]] — LimitRange 定义在特定命名空间内生效
- **易混对比**：[[ResourceQuota]] — ResourceQuota 限制命名空间聚合总量，LimitRange 限制单个 Pod/容器
- **相关概念**：[[Kubernetes Pod]] — LimitRange 为 Pod/容器的 `resources` 字段提供默认值与边界校验

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 43|Exam 2 Q43]]：命名空间无 LimitRange 时，Pod 显式设置的 `resources.limits` 仍会正常生效

### Traditional CI-CD Pipeline

# Traditional CI/CD Pipeline · 传统 CI/CD 流水线阶段

> [!abstract] 一句话定义
> 当 CI/CD 中的 “D” 指 Deployment 时，传统 CI/CD 流水线的基本阶段顺序为 **Build → Testing → Release → Deployment**。

## 核心要点
- **Build（构建）**：先拉取代码、编译并打包为可部署的制品（如二进制包、容器镜像）。
- **Testing（测试）**：对构建出的制品执行单元测试、集成测试等质量验证，确保满足发布标准。
- **Release（发布）**：将通过测试的制品提升为正式发布版本，准备生产发布所需的版本与配置。
- **Deployment（部署）**：最后将正式发布版本部署到目标生产环境。
- **阶段顺序要点**：Testing 不能放在 Build 之前（无制品可测）；当 D 代表 Deployment 时，应保留 `Release` 之后再 `Deployment` 的顺序。

```text
Build → Testing → Release → Deployment
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **颠倒基本顺序**：把 Testing 放在 Build 前违背了“先构建制品再测试制品”的逻辑。
> - **混淆 Delivery 与 Deployment**：把最后阶段写成 Delivery 不符合本题中 “D” 明确代表 Deployment 的设定。
> - **随意插入额外阶段**：额外插入独立的 Security 阶段并非本题所述传统流程中的固定阶段顺序。

## 知识图谱关联
- **相关概念**：[[Continuous Integration (CI)]] — 覆盖 Build 与 Testing 阶段的自动化集成流程
- **相关概念**：[[CI-CD Pipelines and Jenkins]] — 常见的传统 CI/CD 流水线实现工具
- **易混对比**：[[GitOps]] — 云原生声明式交付模式，以 Git 仓库为事实来源驱动 Kubernetes 部署

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 39|Exam 5 Q39]]：当 D 代表 Deployment 时，传统 CI/CD 流水线顺序为 Build → Testing → Release → Deployment

## 第二部分：真题与逐项解析

### 01 - KCNA Practice Exam 1 · Question 4
## Question 4

> [!question] Q4 · K8s Fundamentals / Core Concepts
> Which part of the Kubernetes cluster is responsible for overall cluster management, including coordinating worker nodes?
>
> - [ ] A. Kubelet
> - [ ] B. Control Plane
> - [ ] C. Kube-Controller-Manager
> - [ ] D. Kube-Scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Control Plane**
>
> - **A. Kubelet** ❌ The correct answer is `Control Plane`. While the kubelet runs on each node and ensures containers are running as expected, it does not manage the nodes themselves. It acts as an agent for communication between the node and the control plane, not the manager.
> - **B. Control Plane** ✅ This is the correct answer. The control plane is responsible for managing the overall state of the Kubernetes cluster, including the nodes. It includes various components such as the API server, scheduler, and controller manager, which collectively manage the lifecycle, health, and availability of nodes.
> - **C. Kube-Controller-Manager** ❌ The correct answer is `Control Plane`. The Kube-Controller-Manager handles controllers that regulate the state of the cluster, but it is only a part of the broader control plane. On its own, it does not encompass the full management of Kubernetes nodes.
> - **D. Kube-Scheduler** ❌ The correct answer is `Control Plane`. The Kube-Scheduler is responsible for scheduling pods to nodes, not managing the nodes themselves. It plays a role in workload distribution, not in node lifecycle or health management.

### 01 - KCNA Practice Exam 1 · Question 6
## Question 6

> [!question] Q6 · K8s Fundamentals / Core Concepts
> In Kubernetes, which component is primarily responsible for managing a Node?
>
> - [ ] A. Kube-Proxy
> - [ ] B. Kubelet
> - [ ] C. API Server
> - [ ] D. Scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kubelet**
>
> - **A. Kube-Proxy** ❌ The correct answer is `Kubelet`. This option is incorrect because Kube-Proxy is primarily responsible for managing network traffic and providing a proxy service for Kubernetes services. It runs on each Node and helps to manage the network communication between Pods.
> - **B. Kubelet** ✅ This is the correct answer. Kubelet is an agent that runs on each Node in a Kubernetes cluster. Its primary responsibility is to manage the Node, ensuring that it is running the expected number of containers and maintaining the desired state. Kubelet communicates with the API Server to receive instructions and report the status of the Node.
> - **C. API Server** ❌ The correct answer is `Kubelet`. This option is incorrect because the API Server (also known as Kube-apiserver) is primarily responsible for providing a unified interface for interacting with the Kubernetes cluster. It receives requests from clients, such as kubectl, and communicates with other components to perform actions on behalf of the client.
> - **D. Scheduler** ❌ The correct answer is `Kubelet`. This option is incorrect because the Scheduler (also known as Kube-scheduler) is primarily responsible for scheduling Pods onto Nodes in a Kubernetes cluster. While it does interact with Nodes, its primary focus is on determining which Node is best suited to run a particular Pod, rather than managing the Node itself.

### 01 - KCNA Practice Exam 1 · Question 30
## Question 30

> [!question] Q30 · K8s Fundamentals / Core Concepts
> In a Kubernetes cluster architecture, which component acts as the central management entity, processing RESTful requests to manage and control the various resources within the cluster?
>
> - [ ] A. etcd
> - [ ] B. Kubelet
> - [ ] C. Kubernetes API Server
> - [ ] D. Controller Manager

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes API Server]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Kubernetes API Server**
>
> - **A. etcd** ❌ The correct answer is `Kubernetes API Server`. This option is incorrect because etcd is a distributed key-value store that stores the cluster's configuration data, but it does not act as the central management entity. While etcd provides a way to store and retrieve data, it does not process RESTful requests or manage resources within the cluster.
> - **B. Kubelet** ❌ The correct answer is `Kubernetes API Server`. This option is incorrect because Kubelet is an agent that runs on each node in the cluster and communicates with the Kubernetes API Server. It is responsible for managing the lifecycle of pods on a specific node, but it does not act as the central management entity or process RESTful requests.
> - **C. Kubernetes API Server** ✅ This is the correct answer. The Kubernetes API Server acts as the central management entity in a Kubernetes cluster architecture. It processes RESTful requests to manage and control various resources within the cluster, such as creating, updating, and deleting pods, services, and deployments. The API Server provides a unified interface for users and other components to interact with the cluster.
> - **D. Controller Manager** ❌ The correct answer is `Kubernetes API Server`. This option is incorrect because the Controller Manager is a component that runs control plane components, such as the NodeController and the ReplicationManager. While it plays a crucial role in managing the cluster's resources, it does not act as the central management entity or process RESTful requests.

### 01 - KCNA Practice Exam 1 · Question 32
## Question 32

> [!question] Q32 · K8s Fundamentals / Core Concepts
> In Kubernetes, which of the following accurately describes the functional separation between control-plane and worker nodes?
>
> - [ ] A. Control-plane nodes are responsible for running user applications, while worker nodes manage the etcd database and API server.
> - [ ] B. Worker nodes handle the scheduling of pods and manage cluster state, whereas control-plane nodes are only used for load balancing.
> - [ ] C. Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.
> - [ ] D. Control-plane nodes and worker nodes share all responsibilities equally in a fully distributed architecture.

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.**
>
> - **A. Control-plane nodes are responsible for running user applications, while worker nodes manage the etcd database and API server.** ❌ The correct answer is 'Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.'. This option is incorrect because control-plane nodes do not run user applications; worker nodes handle that. Additionally, worker nodes do not manage etcd or the API server; these are exclusive to the control-plane.
> - **B. Worker nodes handle the scheduling of pods and manage cluster state, whereas control-plane nodes are only used for load balancing.** ❌ The correct answer is 'Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.'. This option is incorrect because scheduling and cluster state management are control-plane functions, not handled by worker nodes. Control-plane nodes also perform roles beyond load balancing, such as running controllers and the API server.
> - **C. Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.** ✅ This is the correct answer. Kubernetes documentation states that control-plane nodes orchestrate the cluster, maintain the desired state via controllers, and manage pod scheduling. Worker nodes are dedicated to running pods and containers, executing application workloads.
> - **D. Control-plane nodes and worker nodes share all responsibilities equally in a fully distributed architecture.** ❌ The correct answer is 'Control-plane nodes orchestrate the cluster, maintain the desired state, and manage scheduling, while worker nodes run the pods and containers.'. This option is incorrect because Kubernetes enforces a strict separation: control-plane nodes manage cluster operations, while worker nodes run workloads. Distributed architectures do not equalize responsibilities; roles remain distinct.

### 01 - KCNA Practice Exam 1 · Question 38
## Question 38

> [!question] Q38 · K8s Fundamentals / Core Concepts
> In a Kubernetes node, which component is directly responsible for running containers?
>
> - [ ] A. Container Runtime
> - [ ] B. Kubelet
> - [ ] C. Kube-Proxy
> - [ ] D. Etcd

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Container Runtimes (runc, containerd, CRI-O)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Container Runtime**
>
> - **A. Container Runtime** ✅ This is the correct answer. The Container Runtime is directly responsible for running containers in a Kubernetes node. It is the software component that manages the lifecycle of containers, including starting, stopping, and monitoring them. Examples of container runtimes include Containerd and cri-o.
> - **B. Kubelet** ❌ The correct answer is `Container Runtime`. This option is incorrect because Kubelet is an agent that runs on each node in a Kubernetes cluster and is responsible for managing the node's pods and containers. While Kubelet does interact with the Container Runtime to manage containers, it is not directly responsible for running them.
> - **C. Kube-Proxy** ❌ The correct answer is `Container Runtime`. This option is incorrect because Kube-Proxy is a network proxy that runs on each node in a Kubernetes cluster and is responsible for managing the node's network traffic. It is not involved in running containers.
> - **D. Etcd** ❌ The correct answer is `Container Runtime`. This option is incorrect because Etcd is a distributed key-value store that is used by Kubernetes to store its configuration data. While Etcd is an important component of a Kubernetes cluster, it is not directly responsible for running containers.

### 01 - KCNA Practice Exam 1 · Question 40
## Question 40

> [!question] Q40 · K8s Fundamentals / Core Concepts
> In a Kubernetes cluster, which component runs on every node to manage the lifecycle of containers?
>
> - [ ] A. API Server
> - [ ] B. Kube-Proxy
> - [ ] C. Kubelet
> - [ ] D. Scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Kubelet**
>
> - **A. API Server** ❌ The correct answer is `Kubelet`. This option is incorrect because the API Server is a central component that runs on the master node and provides a unified interface for interacting with the cluster. It does not run on every node.
> - **B. Kube-Proxy** ❌ The correct answer is `Kubelet`. This option is incorrect because Kube-Proxy is a network proxy that runs on each node to manage communication between pods, but it does not manage the lifecycle of containers.
> - **C. Kubelet** ✅ This is the correct answer. Kubelet is an agent that runs on every node in the cluster and is responsible for managing the lifecycle of containers, including starting, stopping, and monitoring them. It communicates with the API Server to receive instructions and report status.
> - **D. Scheduler** ❌ The correct answer is `Kubelet`. This option is incorrect because the Scheduler is a component that runs on the master node and is responsible for scheduling pods on nodes based on resource availability and other constraints. It does not run on every node and does not manage the lifecycle of containers.

### 01 - KCNA Practice Exam 1 · Question 46
## Question 46

> [!question] Q46 · K8s Fundamentals / Core Concepts
> What takes place in a Kubernetes cluster when a CronJob reaches its scheduled execution time?
>
> - [ ] A. The kubelet instantly starts a container whenever the CronJob schedule is triggered
> - [ ] B. The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod
> - [ ] C. The API server directly runs the CronJob and spins up a Pod immediately
> - [ ] D. The scheduler assigns the CronJob to a node and launches a Pod on that node

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[CronJob and Job]]

> [!success]- Answer & Explanation
> **Correct Answer: B. The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod**
>
> - **A. The kubelet instantly starts a container whenever the CronJob schedule is triggered** ❌ The correct answer is "The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod." The kubelet only runs containers that have already been assigned to its node by the scheduler - it does not manage CronJob scheduling or Pod creation.
> - **B. The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod** ✅ This is the correct answer. A CronJob controller monitors time-based schedules and, when triggered, creates a Job object. The Job controller then takes over to ensure a Pod is created and run for the workload. This layered responsibility ensures reliable and repeatable execution.
> - **C. The API server directly runs the CronJob and spins up a Pod immediately** ❌ The correct answer is "The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod." The API server is the cluster's communication and persistence layer. It doesn't execute CronJobs or create Pods directly - it only stores resource definitions.
> - **D. The scheduler assigns the CronJob to a node and launches a Pod on that node** ❌ The correct answer is "The CronJob controller spawns a Job, which is then processed by the Job controller to create a Pod." The scheduler assigns Pods to nodes, not CronJobs. The CronJob must first create a Job, then a Pod, and only then is the scheduler involved in placing the Pod.

### 01 - KCNA Practice Exam 1 · Question 48
## Question 48

> [!question] Q48 · K8s Fundamentals / Core Concepts
> Which resources are commonly cleaned up automatically by the Kubernetes garbage collector?
>
> - [ ] A. Orphaned ReplicaSets, Completed Jobs, Terminated Pods
> - [ ] B. Active ReplicaSets, Service Accounts, Running Pods
> - [ ] C. Bound PersistentVolumes, Current Deployments, HorizontalPodAutoscalers
> - [ ] D. Ingress Resources, CronJobs, Active Services

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Garbage Collection]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Orphaned ReplicaSets, Completed Jobs, Terminated Pods**
>
> - **A. Orphaned ReplicaSets, Completed Jobs, Terminated Pods** ✅ This is the correct answer. The garbage collector removes resources that are no longer useful, such as terminated pods, jobs that have finished, and ReplicaSets no longer tied to a Deployment.
> - **B. Active ReplicaSets, Service Accounts, Running Pods** ❌ The correct answer is `Orphaned ReplicaSets, Completed Jobs, Terminated Pods`. Active and running resources like Pods, ServiceAccounts, and ReplicaSets in use are not garbage-collected.
> - **C. Bound PersistentVolumes, Current Deployments, HorizontalPodAutoscalers** ❌ The correct answer is `Orphaned ReplicaSets, Completed Jobs, Terminated Pods`. PersistentVolumes and active Deployments are still necessary resources and therefore not subject to cleanup.
> - **D. Ingress Resources, CronJobs, Active Services** ❌ The correct answer is `Orphaned ReplicaSets, Completed Jobs, Terminated Pods`. Services, CronJobs, and Ingress resources are active workloads that Kubernetes continues to manage.

### 01 - KCNA Practice Exam 1 · Question 50
## Question 50

> [!question] Q50 · K8s Fundamentals / Core Concepts
> For how long is the Kubernetes API guaranteed to be backward compatible following a release?
>
> - [ ] A. 6 months
> - [ ] B. 1 year
> - [ ] C. 2 years
> - [ ] D. 3 years

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes REST API and Manifests]]

> [!success]- Answer & Explanation
> **Correct Answer: B. 1 year**
>
> - **A. 6 months** ❌ The correct answer is `1 year`. This option is incorrect because Kubernetes' backward compatibility guarantee is not limited to just 6 months. While it's true that Kubernetes releases new versions frequently, the project maintains a more extensive compatibility window.
> - **B. 1 year** ✅ This is the correct answer. The Kubernetes API is guaranteed to be backward compatible for at least 1 year following a release. This means that if you write code against a specific version of the API, you can expect it to continue working without changes for at least 12 months after that version's release.
> - **C. 2 years** ❌ The correct answer is `1 year`. This option is incorrect because while Kubernetes does maintain backward compatibility for an extended period, there is no guarantee that the API will remain compatible for a full 2 years. In fact, the project explicitly states that it only guarantees compatibility for at least 1 year.
> - **D. 3 years** ❌ The correct answer is `1 year`. This option is incorrect because there is no evidence to suggest that Kubernetes maintains backward compatibility for as long as 3 years. While the project does prioritize stability and compatibility, its official guarantee only extends to 1 year.

### 01 - KCNA Practice Exam 1 · Question 55
## Question 55

> [!question] Q55 · K8s Fundamentals / Core Concepts
> A Kubernetes cluster has 20 nodes, but you want to run exactly 5 instances of a stateless frontend service, independent of how many nodes are in the cluster. You also want Kubernetes to handle rolling updates to new image versions. Which Kubernetes resource should manage this frontend service?
>
> - [ ] A. DaemonSet
> - [ ] B. Deployment
> - [ ] C. StatefulSet
> - [ ] D. Pod

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Deployment**
>
> - **A. DaemonSet** ❌ The correct answer is `Deployment`. This option is incorrect because a DaemonSet runs one Pod on every node (or selected nodes), so the number of Pods would scale with node count, not stay fixed at 5 instances
> - **B. Deployment** ✅ This is the correct answer. A Deployment allows you to specify an exact replica count independent of node count, manages the underlying ReplicaSets, and supports rolling updates for the stateless frontend service
> - **C. StatefulSet** ❌ The correct answer is `Deployment`. This option is incorrect because a StatefulSet is aimed at stateful applications requiring stable network identities and storage, which is unnecessary for this stateless frontend and does not add value over a Deployment
> - **D. Pod** ❌ The correct answer is `Deployment`. This option is incorrect because defining a single Pod does not provide replica management, rolling updates, or resilient scaling for multiple instances

### 01 - KCNA Practice Exam 1 · Question 57
## Question 57

> [!question] Q57 · K8s Fundamentals / Core Concepts
> A financial services firm must deploy Kubernetes Pods exclusively on nodes labeled `compliance: pci-dss` for audit purposes. Which configuration enforces this requirement?
>
> - [ ] A. Specify nodeSelector: `compliance: pci-dss` in the Pod spec
> - [ ] B. Add a toleration for taint `compliance: pci-dss` on the Pod
> - [ ] C. Configure a HorizontalPodAutoscaler targeting labeled nodes
> - [ ] D. Mount a ConfigMap containing node label constraints as environment variables

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Specify nodeSelector: `compliance: pci-dss` in the Pod spec**
>
> - **A. Specify nodeSelector: `compliance: pci-dss` in the Pod spec** ✅ This is the correct answer. nodeSelector in the Pod specification directly enforces scheduling on nodes with the specified label, as documented in Kubernetes official documentation for node selection.
> - **B. Add a toleration for taint `compliance: pci-dss` on the Pod** ❌ The correct answer is 'Specify nodeSelector: `compliance: pci-dss` in the Pod spec'. This option is incorrect because tolerations are for taints, not labels, and allow Pods to schedule on tainted nodes but do not enforce exclusive scheduling on labeled nodes; `compliance: pci-dss` is a label, not a taint.
> - **C. Configure a HorizontalPodAutoscaler targeting labeled nodes** ❌ The correct answer is 'Specify nodeSelector: `compliance: pci-dss` in the Pod spec'. This option is incorrect because HorizontalPodAutoscaler scales Pods based on metrics and does not control node affinity or scheduling constraints, as per Kubernetes documentation.
> - **D. Mount a ConfigMap containing node label constraints as environment variables** ❌ The correct answer is 'Specify nodeSelector: `compliance: pci-dss` in the Pod spec'. This option is incorrect because ConfigMaps provide runtime configuration to Pods but do not influence scheduler decisions; node selection must be defined in the Pod spec, not via environment variables.

### 01 - KCNA Practice Exam 1 · Question 59
## Question 59

> [!question] Q59 · K8s Fundamentals / Core Concepts
> In a Kubernetes cluster, which API feature and configuration most directly prevent pods from running with elevated privileges across all namespaces and is the best practice?
>
> - [ ] A. Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted
> - [ ] B. Use a PodSecurityPolicy to restrict elevated privileges
> - [ ] C. Configure a ClusterRoleBinding that grants cluster-admin to all service accounts
> - [ ] D. Use a NetworkPolicy in each namespace that denies all ingress and egress traffic

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted**
>
> - **A. Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted** ✅ This is the correct answer. The Pod Security Admission controller enforces the restricted profile, which explicitly prevents pods from running with elevated privileges (e.g., disallowing privileged containers, root users, and privilege escalation), and labeling all namespaces ensures this policy is applied cluster-wide, aligning with Kubernetes best practices as documented in official Kubernetes security standards.
> - **B. Use a PodSecurityPolicy to restrict elevated privileges** ❌ The correct answer is 'Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted'. This option is incorrect because PodSecurityPolicy was deprecated in Kubernetes 1.21 and removed in 1.25, as per Kubernetes release notes, making it obsolete and not a current best practice for preventing elevated privileges.
> - **C. Configure a ClusterRoleBinding that grants cluster-admin to all service accounts** ❌ The correct answer is 'Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted'. This option is incorrect because granting cluster-admin to all service accounts provides them with elevated privileges across the cluster, which directly contradicts the goal of preventing such privileges and increases security vulnerabilities, as stated in Kubernetes RBAC documentation.
> - **D. Use a NetworkPolicy in each namespace that denies all ingress and egress traffic** ❌ The correct answer is 'Enable the Pod Security Admission controller and label all namespaces with pod-security.kubernetes.io/enforce=restricted'. This option is incorrect because NetworkPolicy only controls network traffic flow and has no effect on pod security contexts or privileges, such as preventing elevated permissions, as defined in Kubernetes network policy documentation.

### 01 - KCNA Practice Exam 1 · Question 61
## Question 61

> [!question] Q61 · K8s Fundamentals / Core Concepts
> During a deployment of a real-time analytics platform on Kubernetes, the data-ingester pods are stuck in CrashLoopBackOff. As the site reliability engineer, which action should you prioritize to identify the cause?
>
> - [ ] A. Examine the container runtime logs on the worker nodes for generic errors using journalctl
> - [ ] B. Check cluster-wide resource utilization and increase where necessary
> - [ ] C. Scale the application to reduce load
> - [ ] D. Inspect pod-specific events using kubectl describe

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Failure Troubleshooting]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Inspect pod-specific events using kubectl describe**
>
> - **A. Examine the container runtime logs on the worker nodes for generic errors using journalctl** ❌ The correct answer is `Inspect pod-specific events using kubectl describe`. This option is incorrect because journalctl provides node-level container runtime logs, which may not directly reveal application-specific crash reasons; Kubernetes-specific tools like kubectl describe offer more targeted pod event information for diagnosis.
> - **B. Check cluster-wide resource utilization and increase where necessary** ❌ The correct answer is `Inspect pod-specific events using kubectl describe`. This option is incorrect because while resource issues can cause crashes, this action focuses on cluster-wide metrics rather than identifying the specific cause of the pod failure; pod events often indicate if resources are the root issue.
> - **C. Scale the application to reduce load** ❌ The correct answer is `Inspect pod-specific events using kubectl describe`. This option is incorrect because scaling is a mitigation step to address symptoms like high load, but it does not prioritize identifying the underlying cause of the pod crashes, such as application errors or misconfigurations.
> - **D. Inspect pod-specific events using kubectl describe** ✅ This is the correct answer. kubectl describe provides detailed pod-specific events, such as crash reasons, exit codes, and error messages, which is the most direct and prioritized method to diagnose why a pod is in CrashLoopBackOff, as per Kubernetes troubleshooting best practices.

### 01 - KCNA Practice Exam 1 · Question 62
## Question 62

> [!question] Q62 · K8s Fundamentals / Core Concepts
> In the context of Kubernetes configuration files and manifests, what types of objects are Services and Pods typically represented as?
>
> - [ ] A. Text Objects
> - [ ] B. JSON Objects
> - [ ] C. YAML Objects
> - [ ] D. Binary Objects

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes REST API and Manifests]]

> [!success]- Answer & Explanation
> **Correct Answer: C. YAML Objects**
>
> - **A. Text Objects** ❌ The correct answer is `YAML Objects`. This option is incorrect because Kubernetes configuration files and manifests typically use a human-readable format, but it's not just plain text. While text objects could be used to represent Services and Pods, this option is too vague and doesn't accurately describe the specific format used in Kubernetes.
> - **B. JSON Objects** ❌ The correct answer is `YAML Objects`. This option is incorrect because while JSON (JavaScript Object Notation) is a popular data interchange format, it's not typically used for Kubernetes configuration files and manifests. YAML (YAML Ain't Markup Language) is more commonly used due to its readability and ease of use.
> - **C. YAML Objects** ✅ This is the correct answer. In the context of Kubernetes configuration files and manifests, Services and Pods are typically represented as YAML objects. YAML provides a human-readable format that's easy to understand and work with, making it well-suited for defining complex configurations like those found in Kubernetes.
> - **D. Binary Objects** ❌ The correct answer is `YAML Objects`. This option is incorrect because binary objects are not typically used to represent Services and Pods in Kubernetes configuration files and manifests. Binary formats can be more compact and efficient than text-based formats, but they're often less readable and more difficult to work with, making them a poor choice for this use case.

### 02 - KCNA Practice Exam 2 · Question 4
## Question 4

> [!question] Q4 · K8s Fundamentals / Core Concepts
> In Kubernetes, which PodDisruptionBudget field specifies the minimum number of Pods that must be available during voluntary disruptions like node drains?
>
> - [ ] A. minAvailable
> - [ ] B. podMinimum
> - [ ] C. disruptionThreshold
> - [ ] D. availablePods

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Disruption Budget (PDB)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. minAvailable**
>
> - **A. minAvailable** ✅ This is the correct answer. The minAvailable field in PodDisruptionBudget specifies the minimum number or percentage of Pods that must be available during voluntary disruptions, as defined in the Kubernetes API documentation.
> - **B. podMinimum** ❌ The correct answer is `minAvailable`. This option is incorrect because `podMinimum` is not a valid field in the PodDisruptionBudget specification; Kubernetes uses minAvailable or maxUnavailable for such configurations.
> - **C. disruptionThreshold** ❌ The correct answer is `minAvailable`. This option is incorrect because `disruptionThreshold` is not a recognized field in the PodDisruptionBudget API; the standard fields are minAvailable and maxUnavailable.
> - **D. availablePods** ❌ The correct answer is `minAvailable`. This option is incorrect because `availablePods` is not a field for specifying the minimum in the spec; it may refer to status information, but the defining field is minAvailable.

### 02 - KCNA Practice Exam 2 · Question 6
## Question 6

> [!question] Q6 · K8s Fundamentals / Core Concepts
> In Kubernetes, what is the fundamental method for categorising and organising resources such as Pods or Services?
>
> - [ ] A. ConfigMaps
> - [ ] B. Labels
> - [ ] C. Label Selectors
> - [ ] D. Annotations

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Labels**
>
> - **A. ConfigMaps** ❌ The correct answer is `Labels`. ConfigMaps are intended for storing configuration data in a key/value format, not for grouping or categorizing Kubernetes objects.
> - **B. Labels** ✅ This is the correct answer. Labels are lightweight key/value pairs that are directly attached to Kubernetes resources. They allow logical grouping, selection, and organisation of related objects, making them the primary mechanism for grouping in Kubernetes.
> - **C. Label Selectors** ❌ The correct answer is `Labels`. Label Selectors are used to query and select objects based on labels, but they themselves are not the grouping mechanism. Labels are what actually provide the grouping metadata.
> - **D. Annotations** ❌ The correct answer is `Labels`. Annotations also store key/value metadata but are intended for non-identifying or tool-specific information, not for grouping and organizing objects.

### 02 - KCNA Practice Exam 2 · Question 33
## Question 33

> [!question] Q33 · K8s Fundamentals / Core Concepts
> In Kubernetes, which component is a part of the node infrastructure rather than the control plane?
>
> - [ ] A. etcd
> - [ ] B. kube-proxy
> - [ ] C. api-server
> - [ ] D. kube-scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: B. kube-proxy**
>
> - **A. etcd** ❌ The correct answer is `kube-proxy`. This option is incorrect because etcd is a part of the control plane, specifically responsible for storing and managing the cluster's state.
> - **B. kube-proxy** ✅ This is the correct answer. kube-proxy is a network proxy that runs on each node in the cluster, allowing communication between pods and services. It is indeed a part of the node infrastructure rather than the control plane.
> - **C. api-server** ❌ The correct answer is `kube-proxy`. This option is incorrect because api-server (also known as kube-apiserver) is a central component of the control plane that exposes the Kubernetes API to clients.
> - **D. kube-scheduler** ❌ The correct answer is `kube-proxy`. This option is incorrect because kube-scheduler is also a part of the control plane, responsible for scheduling pods on nodes in the cluster.

### 02 - KCNA Practice Exam 2 · Question 35
## Question 35

> [!question] Q35 · K8s Fundamentals / Core Concepts
> In the context of etcd used in Kubernetes, what is the significance of the 1.5MB size limit for etcd?
>
> - [ ] A. It is the maximum size for the etcd database file
> - [ ] B. It represents the optimal size for a single etcd node in a cluster
> - [ ] C. It is the recommended maximum size for an individual value stored in etcd
> - [ ] D. It signifies the total storage capacity available for all keys in etcd

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[etcd]]

> [!success]- Answer & Explanation
> **Correct Answer: C. It is the recommended maximum size for an individual value stored in etcd**
>
> - **A. It is the maximum size for the etcd database file** ❌ The correct answer is 'It is the recommended maximum size for an individual value stored in etcd'. This option is incorrect because the 1.5MB size limit does not refer to the maximum size of the etcd database file, but rather to the size of individual values stored within it.
> - **B. It represents the optimal size for a single etcd node in a cluster** ❌ The correct answer is 'It is the recommended maximum size for an individual value stored in etcd'. This option is incorrect because the 1.5MB size limit is not related to the optimal size for a single etcd node in a cluster. The size limit applies to individual values, not nodes.
> - **C. It is the recommended maximum size for an individual value stored in etcd** ✅ This is the correct answer. In the context of etcd used in Kubernetes, the 1.5MB size limit represents the recommended maximum size for an individual value stored in etcd. This means that any value stored in etcd should be less than or equal to 1.5MB in size. This limit helps prevent large values from impacting the performance and stability of the etcd cluster.
> - **D. It signifies the total storage capacity available for all keys in etcd** ❌ The correct answer is 'It is the recommended maximum size for an individual value stored in etcd'. This option is incorrect because the 1.5MB size limit does not signify the total storage capacity available for all keys in etcd. Instead, it applies to individual values, and there is no fixed total storage capacity limit.

### 02 - KCNA Practice Exam 2 · Question 36
## Question 36

> [!question] Q36 · K8s Fundamentals / Core Concepts
> In the world of software development and continuous integration, what tool is widely used for automating building, testing, and deploying applications?
>
> - [ ] A. Kubernetes
> - [ ] B. Docker
> - [ ] C. Jenkins
> - [ ] D. Git

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[CI-CD Pipelines and Jenkins]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Jenkins**
>
> - **A. Kubernetes** ❌ The correct answer is `Jenkins`. This option is incorrect because Kubernetes is a container orchestration tool that automates the deployment, scaling, and management of containers. While it can be used in conjunction with continuous integration tools, it is not primarily used for automating building, testing, and deploying applications.
> - **B. Docker** ❌ The correct answer is `Jenkins`. This option is incorrect because Docker is a containerization platform that allows developers to package their applications into containers that can run consistently across different environments. While Docker can be used in conjunction with continuous integration tools, it is not primarily used for automating building, testing, and deploying applications.
> - **C. Jenkins** ✅ This is the correct answer. Jenkins is an open-source automation server that is widely used for automating building, testing, and deploying applications. It supports a wide range of plugins that allow developers to integrate their favorite development tools into their continuous integration pipeline.
> - **D. Git** ❌ The correct answer is `Jenkins`. This option is incorrect because Git is a version control system that allows developers to track changes in their codebase over time. While Git can be used in conjunction with continuous integration tools, it is not primarily used for automating building, testing, and deploying applications.

### 02 - KCNA Practice Exam 2 · Question 38
## Question 38

> [!question] Q38 · K8s Fundamentals / Core Concepts
> A cloud engineering team is designing a Kubernetes-based platform for a healthcare application that requires granular traffic control, including blue-green deployments and real-time integration with a security service like a Web Application Firewall. Which capability specific to Gateway API makes it superior to standard Ingress for meeting these requirements?
>
> - [ ] A. Path routing using annotations on Ingress controllers
> - [ ] B. Advanced traffic management features and traffic splitting
> - [ ] C. Role-based access control for cluster resource management
> - [ ] D. Exposing applications externally via a Service resource

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Advanced traffic management features and traffic splitting**
>
> - **A. Path routing using annotations on Ingress controllers** ❌ The correct answer is `Advanced traffic management features and traffic splitting`. This option is incorrect because path routing with annotations is a feature of standard Ingress controllers and is not specific to Gateway API; Gateway API provides path routing through standardized resources like HTTPRoute without relying on vendor-specific annotations, but this does not directly enable advanced traffic control or WAF integration.
> - **B. Advanced traffic management features and traffic splitting** ✅ This is the correct answer. Gateway API includes built-in support for advanced traffic management such as traffic splitting through HTTPRoute resources, which facilitates blue-green deployments by directing traffic between service versions. It also enables real-time integration with security services like Web Application Firewalls via extensible policy attachments, providing granular control that standard Ingress lacks.
> - **C. Role-based access control for cluster resource management** ❌ The correct answer is `Advanced traffic management features and traffic splitting`. This option is incorrect because role-based access control is a core Kubernetes feature applicable to various resources, including Ingress, and is not unique to Gateway API. It does not specifically address traffic control, blue-green deployments, or WAF integration, which are networking concerns.
> - **D. Exposing applications externally via a Service resource** ❌ The correct answer is `Advanced traffic management features and traffic splitting`. This option is incorrect because exposing applications externally is a fundamental capability of both standard Ingress and Gateway API; Gateway API's superiority for the given requirements stems from its advanced traffic management features, not basic exposure, which Ingress also provides.

### 02 - KCNA Practice Exam 2 · Question 41
## Question 41

> [!question] Q41 · K8s Fundamentals / Core Concepts
> What Kubernetes object type is designed to enforce a memory ceiling for the aggregate usage of Pods in a namespace?
>
> - [ ] A. ResourceQuota
> - [ ] B. HorizontalPodAutoscaler
> - [ ] C. LimitRange
> - [ ] D. Namespace

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[ResourceQuota]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ResourceQuota**
>
> - **A. ResourceQuota** ✅ This is the correct answer. ResourceQuota is designed to set aggregate resource limits, such as a memory ceiling, for all Pods in a namespace, ensuring the total usage does not exceed specified amounts.
> - **B. HorizontalPodAutoscaler** ❌ The correct answer is `ResourceQuota`. This option is incorrect because HorizontalPodAutoscaler is used for automatically scaling the number of Pods based on resource utilization or other metrics, not for enforcing aggregate resource ceilings.
> - **C. LimitRange** ❌ The correct answer is `ResourceQuota`. This option is incorrect because LimitRange defines constraints for resource requests and limits on a per-Pod or per-Container basis, but it does not control the total aggregate usage across all Pods in a namespace.
> - **D. Namespace** ❌ The correct answer is `ResourceQuota`. This option is incorrect because a Namespace is a logical boundary for organizing resources, and it does not enforce resource limits; ResourceQuotas are applied to namespaces to set aggregate limits.

### 02 - KCNA Practice Exam 2 · Question 43
## Question 43

> [!question] Q43 · K8s Fundamentals / Core Concepts
> In a Kubernetes namespace where no LimitRange objects exist, you apply a Pod manifest that explicitly sets resources.limits for each container. What will be the outcome?
>
> - [ ] A. The Pod is rejected because a LimitRange is required to define any container limits
> - [ ] B. The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange
> - [ ] C. The Pod is created but Kubernetes silently ignores the container limits because no LimitRange exists
> - [ ] D. The Pod is created and Kubernetes automatically creates a LimitRange in the namespace to store the limits

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[LimitRange]]

> [!success]- Answer & Explanation
> **Correct Answer: B. The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange**
>
> - **A. The Pod is rejected because a LimitRange is required to define any container limits** ❌ The correct answer is 'The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange'. This option is incorrect because LimitRange is not required to use limits; it only enforces defaults and constraints if present. Explicit limits on the Pod are valid without a LimitRange
> - **B. The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange** ✅ This is the correct answer. When you explicitly set resources.limits in the Pod spec, Kubernetes honors those values even if no LimitRange exists in the namespace. LimitRange is only used to provide defaults and enforce min/max constraints, so in its absence your explicit limits are applied as-is
> - **C. The Pod is created but Kubernetes silently ignores the container limits because no LimitRange exists** ❌ The correct answer is 'The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange'. This option is incorrect because Kubernetes does not ignore valid resources.limits just because no LimitRange exists; it still enforces the specified limits at runtime
> - **D. The Pod is created and Kubernetes automatically creates a LimitRange in the namespace to store the limits** ❌ The correct answer is 'The Pod is created and uses the explicitly specified limits without any defaulting from LimitRange'. This option is incorrect because Kubernetes does not auto-create LimitRange objects based on Pod specs; LimitRange must be created by an administrator or via automation

### 02 - KCNA Practice Exam 2 · Question 45
## Question 45

> [!question] Q45 · K8s Fundamentals / Core Concepts
> Which of the following is NOT something you can do with Kubernetes Pods?
>
> - [ ] A. Attach an emptyDir volume to a Pod for scratch storage
> - [ ] B. Run multiple containers in a single Pod that share the same IP address and volumes
> - [ ] C. Create and manage pods via Deployments/StatefulSets and DaemonSets
> - [ ] D. Scale a Pod by setting a replicas count on the Pod specification

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Scale a Pod by setting a replicas count on the Pod specification**
>
> - **A. Attach an emptyDir volume to a Pod for scratch storage** ❌ The correct answer is 'Scale a Pod horizontally by setting a replicas count directly on the Pod specification'. This option is incorrect because Kubernetes Pods can use emptyDir volumes for ephemeral scratch storage, so this is a valid Pod capability
> - **B. Run multiple containers in a single Pod that share the same IP address and volumes** ❌ The correct answer is 'Scale a Pod horizontally by setting a replicas count directly on the Pod specification'. This option is incorrect because multi-container Pods are a core feature of Kubernetes; containers in the same Pod do share the same IP and volumes
> - **C. Create and manage pods via Deployments/StatefulSets and DaemonSets** ❌ The correct answer is 'Scale a Pod horizontally by setting a replicas count directly on the Pod specification'. This option is incorrect because higher-level controllers such as Deployments, StatefulSets, and DaemonSets are specifically designed to create and manage Pods
> - **D. Scale a Pod by setting a replicas count on the Pod specification** ✅ This is the correct answer. Kubernetes Pods do not have a replicas field; horizontal scaling is handled by higher-level controllers such as Deployments, ReplicaSets, or StatefulSets. You cannot scale a Pod by editing a replicas count on the Pod resource itself

### 02 - KCNA Practice Exam 2 · Question 47
## Question 47

> [!question] Q47 · K8s Fundamentals / Core Concepts
> Which of the following groupings exclusively consists of valid Kubernetes container restart policies?
>
> - [ ] A. Always, OnFailure, Never
> - [ ] B. Occasionally, Regularly, Always
> - [ ] C. Once, Repeatedly, Never
> - [ ] D. Frequently, Sometimes, Always

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Always, OnFailure, Never**
>
> - **A. Always, OnFailure, Never** ✅ This is the correct answer. The three valid Kubernetes container restart policies are indeed `Always`, `OnFailure`, and `Never`.
>   `Always` means that the container will always be restarted if it exits or terminates.
>   `OnFailure` means that the container will only be restarted if it exits with a non-zero status code, indicating failure.
>   `Never` means that the container will never be restarted after it exits or terminates.
> - **B. Occasionally, Regularly, Always** ❌ The correct answer is `Always, OnFailure, Never`. This option is incorrect because `Occasionally`, `Regularly`, and `Always` are not valid Kubernetes container restart policies. These terms do not provide clear guidance on when a container should be restarted.
> - **C. Once, Repeatedly, Never** ❌ The correct answer is `Always, OnFailure, Never`. This option is incorrect because `Once`, `Repeatedly`, and `Never` are not valid Kubernetes container restart policies. While `Once` might seem like it could be related to the `OnFailure` policy, it does not provide enough context for a clear decision on when to restart a container.
> - **D. Frequently, Sometimes, Always** ❌ The correct answer is `Always, OnFailure, Never`. This option is incorrect because `Frequently`, `Sometimes`, and `Always` are not valid Kubernetes container restart policies. These terms do not provide clear guidance on when a container should be restarted.

### 02 - KCNA Practice Exam 2 · Question 49
## Question 49

> [!question] Q49 · K8s Fundamentals / Core Concepts
> What is a primary reason to use a DaemonSet in Kubernetes rather than a Deployment?
>
> - [ ] A. To create multiple replicas of a pod that can be scaled dynamically
> - [ ] B. To assign unique persistent volumes to each pod instance
> - [ ] C. To ensure that a pod is running on every node for infrastructure-level tasks
> - [ ] D. To automatically restart failed pods and manage service discovery

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[DaemonSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. To ensure that a pod is running on every node for infrastructure-level tasks**
>
> - **A. To create multiple replicas of a pod that can be scaled dynamically** ❌ The correct answer is 'To ensure that a pod is running on every node for infrastructure-level tasks'. This option is incorrect because Deployments are specifically designed for managing multiple replicas of pods with dynamic scaling capabilities, while DaemonSets focus on per-node pod placement without the same scaling mechanisms.
> - **B. To assign unique persistent volumes to each pod instance** ❌ The correct answer is 'To ensure that a pod is running on every node for infrastructure-level tasks'. This option is incorrect because assigning unique persistent volumes is a characteristic of StatefulSets, not DaemonSets; both Deployments and DaemonSets can use persistent volumes, but this is not a primary differentiator for choosing DaemonSet.
> - **C. To ensure that a pod is running on every node for infrastructure-level tasks** ✅ This is the correct answer. DaemonSets are used in Kubernetes to guarantee that a copy of a pod runs on every node (or a specified subset of nodes), which is essential for infrastructure-level tasks like log collection, monitoring, or storage daemons, whereas Deployments do not ensure per-node pod placement.
> - **D. To automatically restart failed pods and manage service discovery** ❌ The correct answer is 'To ensure that a pod is running on every node for infrastructure-level tasks'. This option is incorrect because both Deployments and DaemonSets automatically restart failed pods as part of Kubernetes' controller functionality, and service discovery is managed by Services, not by the choice between DaemonSet and Deployment.

### 02 - KCNA Practice Exam 2 · Question 51
## Question 51

> [!question] Q51 · K8s Fundamentals / Core Concepts
> During voluntary Kubernetes node maintenance, which PodDisruptionBudget field is the best design choice to ensure 60% of Pods remain available when the deployment has 10 replicas?
>
> - [ ] A. maxUnavailable: 41%
> - [ ] B. minAvailable: 60%
> - [ ] C. requiredPods: 6
> - [ ] D. availabilityThreshold: 60

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Disruption Budget (PDB)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. minAvailable: 60%**
>
> - **A. maxUnavailable: 41%** ❌ The correct answer is `minAvailable: 60%`. This option is incorrect because maxUnavailable: 41% allows up to 5 Pods to be unavailable (as ceil(41% of 10) = 5), meaning only 5 Pods (50%) are available, which is less than the required 60% (6 Pods).
> - **B. minAvailable: 60%** ✅ This is the correct answer. minAvailable: 60% specifies that at least 60% of Pods must be available, which for 10 replicas equals 6 Pods, directly ensuring the requirement of 60% availability.
> - **C. requiredPods: 6** ❌ The correct answer is `minAvailable: 60%`. This option is incorrect because `requiredPods` is not a valid field in PodDisruptionBudget; the standard fields defined in Kubernetes documentation are minAvailable and maxUnavailable.
> - **D. availabilityThreshold: 60** ❌ The correct answer is `minAvailable: 60%`. This option is incorrect because `availabilityThreshold` is not a valid field in PodDisruptionBudget; the standard fields defined in Kubernetes documentation are minAvailable and maxUnavailable.

### 02 - KCNA Practice Exam 2 · Question 53
## Question 53

> [!question] Q53 · K8s Fundamentals / Core Concepts
> In Kubernetes, which API maturity level is usually regarded as "safe enough" for general use, but still not fully guaranteed against breaking changes?
>
> - [ ] A. Alpha
> - [ ] B. Beta
> - [ ] C. General Availability (GA)
> - [ ] D. Deprecated

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes REST API and Manifests]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Beta**
>
> - **A. Alpha** ❌ The correct answer is `Beta`. Alpha APIs are experimental, disabled by default in Kubernetes, and recommended only for short-lived testing clusters. They can change or be removed at any time, so they are not considered safe to rely on for general use.
> - **B. Beta** ✅ This is the correct answer. Kubernetes describes beta APIs as well tested and considers enabling them safe, so many users treat them as "safe enough" for general use. However, beta APIs are still allowed to change in incompatible ways between releases, so they do not have the same strong no-breaking-changes guarantee as GA and are used more cautiously for critical production workloads.
> - **C. General Availability (GA)** ❌ The correct answer is `Beta`. GA (General Availability) APIs are the most stable and fully supported; they are the recommended choice for production and come with strong backwards-compatibility guarantees, which goes beyond the "safe enough but not fully guaranteed" level described in the question.
> - **D. Deprecated** ❌ The correct answer is `Beta`. Deprecated APIs are on a path to removal and may be dropped in a future Kubernetes release, so they should be avoided for new development and are not considered safe for long-term general use.

### 02 - KCNA Practice Exam 2 · Question 58
## Question 58

> [!question] Q58 · K8s Fundamentals / Core Concepts
> In a Kubernetes cluster, how are namespaces and labels primarily intended to be used when organizing and operating workloads?
>
> - [ ] A. Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources
> - [ ] B. Namespaces are used to ensure pods from different deployments always run on different nodes, while labels are used only for grouping objects
> - [ ] C. Namespaces are used exclusively for security isolation, while labels are used only to configure preferences
> - [ ] D. Namespaces are reserved for system components, while labels are identifiers

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources**
>
> - **A. Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources** ✅ This is the correct answer. According to Kubernetes documentation, namespaces provide a scope for names and logically isolate resources for multi-tenant environments, while labels are key/value pairs attached to objects for grouping, querying, and selecting resources, such as in service selectors or deployments.
> - **B. Namespaces are used to ensure pods from different deployments always run on different nodes, while labels are used only for grouping objects** ❌ The correct answer is 'Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources'. This option is incorrect because namespaces do not control pod scheduling or node placement; that is managed by node selectors, affinity rules, or taints and tolerations. Additionally, labels are not only for grouping but also for selecting resources, such as in defining which pods a service targets.
> - **C. Namespaces are used exclusively for security isolation, while labels are used only to configure preferences** ❌ The correct answer is 'Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources'. This option is incorrect because namespaces are not exclusively for security isolation; they primarily enable logical grouping and resource management, with security handled by RBAC and network policies. Labels are not for configuring preferences like resource limits; they are metadata for identification, grouping, and selection of objects.
> - **D. Namespaces are reserved for system components, while labels are identifiers** ❌ The correct answer is 'Namespaces are used to logically isolate resources within a cluster, while labels are key/value metadata used to group and select resources'. This option is incorrect because namespaces are not reserved for system components; users can create namespaces (e.g., for applications) beyond system ones like kube-system. Labels are identifiers but specifically as key/value pairs for flexible grouping and selection, not just simple identification.

### 02 - KCNA Practice Exam 2 · Question 61
## Question 61

> [!question] Q61 · K8s Fundamentals / Core Concepts
> What is the primary function of the Kubelet in a Kubernetes cluster?
>
> - [ ] A. It schedules pods to run on nodes
> - [ ] B. It manages the lifecycle of containers on a node
> - [ ] C. It exposes APIs for cluster management
> - [ ] D. It balances network traffic among pods

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: B. It manages the lifecycle of containers on a node**
>
> - **A. It schedules pods to run on nodes** ❌ The correct answer is `It manages the lifecycle of containers on a node`. This option is incorrect because scheduling pods to run on nodes is actually the primary function of the Kubernetes Scheduler, not the Kubelet. The Scheduler decides which node a pod should run on based on factors like resource availability and affinity.
> - **B. It manages the lifecycle of containers on a node** ✅ This is the correct answer. The Kubelet is an agent that runs on each node in a Kubernetes cluster and is responsible for managing the lifecycle of containers on that node. It ensures that the containers are running as specified, restarts them if they fail, and reports their status back to the Kubernetes control plane.
> - **C. It exposes APIs for cluster management** ❌ The correct answer is `It manages the lifecycle of containers on a node`. This option is incorrect because exposing APIs for cluster management is actually the primary function of the Kubernetes API Server. The API Server provides a unified interface for interacting with the cluster, including creating, updating, and deleting resources like pods and services.
> - **D. It balances network traffic among pods** ❌ The correct answer is `It manages the lifecycle of containers on a node`. This option is incorrect because balancing network traffic among pods is not a primary function of the Kubelet. While Kubernetes does provide features like Services that can help balance traffic, this is not directly related to the Kubelet's role in managing container lifecycles.

### 02 - KCNA Practice Exam 2 · Question 62
## Question 62

> [!question] Q62 · K8s Fundamentals / Core Concepts
> When Kubernetes pods repeatedly fail with CrashLoopBackOff errors during a database migration, which diagnostic approach most efficiently isolates the root cause?
>
> - [ ] A. Increase pod resource limits in the deployment manifest and redeploy
> - [ ] B. Check kubelet service status on affected nodes using systemctl
> - [ ] C. Review container environment variables using kubectl get configmap
> - [ ] D. Analyze container exit codes and restart policies via kubectl describe pod

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Failure Troubleshooting]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Analyze container exit codes and restart policies via kubectl describe pod**
>
> - **A. Increase pod resource limits in the deployment manifest and redeploy** ❌ The correct answer is 'Analyze container exit codes and restart policies via kubectl describe pod'. This option is incorrect because it involves implementing a solution without diagnosing the problem, which does not isolate the root cause; during a database migration, the issue is likely application-specific (e.g., migration script errors), and resource increases may not address it.
> - **B. Check kubelet service status on affected nodes using systemctl** ❌ The correct answer is 'Analyze container exit codes and restart policies via kubectl describe pod'. This option is incorrect because CrashLoopBackOff errors occur when containers start and crash repeatedly, indicating that kubelet is operational (as it manages restarts); checking kubelet status is irrelevant for isolating application-level crashes during migrations.
> - **C. Review container environment variables using kubectl get configmap** ❌ The correct answer is 'Analyze container exit codes and restart policies via kubectl describe pod'. This option is incorrect because kubectl get configmap only displays configuration data and does not provide runtime diagnostics like exit codes or termination reasons; it is inefficient for directly identifying why containers crash during database migrations.
> - **D. Analyze container exit codes and restart policies via kubectl describe pod** ✅ This is the correct answer. kubectl describe pod provides immediate access to container exit codes, restart policies, and termination messages, which efficiently isolates root causes such as application errors or misconfigurations during database migrations by revealing specific failure reasons.

### 03 - KCNA Practice Exam 3 · Question 3
## Question 3

> [!question] Q3 · K8s Fundamentals / Core Concepts
> When configuring a PodDisruptionBudget in Kubernetes, which field ensures that a specified number of Pods remain available during voluntary node maintenance?
>
> - [ ] A. voluntaryMin
> - [ ] B. minAvailable
> - [ ] C. minPods
> - [ ] D. minReplicas

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Disruption Budget (PDB)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. minAvailable**
>
> - **A. voluntaryMin** ❌ The correct answer is `minAvailable`. This option is incorrect because `voluntaryMin` is not a valid field in the PodDisruptionBudget specification. Kubernetes uses `minAvailable` or `maxUnavailable` to define pod availability during disruptions.
> - **B. minAvailable** ✅ This is the correct answer. The `minAvailable` field in a PodDisruptionBudget specifies the minimum number or percentage of Pods that must remain available during voluntary disruptions, such as node maintenance, as documented in the Kubernetes official documentation.
> - **C. minPods** ❌ The correct answer is `minAvailable`. This option is incorrect because `minPods` is not a recognized field in PodDisruptionBudget. The valid fields are `minAvailable` and `maxUnavailable`, which control pod availability during voluntary and involuntary disruptions.
> - **D. minReplicas** ❌ The correct answer is `minAvailable`. This option is incorrect because `minReplicas` is not part of the PodDisruptionBudget API; it may refer to fields in workload resources like Deployments, but PDB relies on `minAvailable` to ensure pod availability during node maintenance.

### 03 - KCNA Practice Exam 3 · Question 7
## Question 7

> [!question] Q7 · K8s Fundamentals / Core Concepts
> In Kubernetes, which object is recommended for managing jobs that need to run multiple times according to a batch process?
>
> - [ ] A. CronJob
> - [ ] B. Deployment
> - [ ] C. StatefulSet
> - [ ] D. DaemonSet

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Workload Controllers]]

> [!success]- Answer & Explanation
> **Correct Answer: A. CronJob**
>
> - **A. CronJob** ✅ This is the correct answer. A CronJob is a Kubernetes object that is specifically designed to manage jobs that need to run multiple times according to a batch process, such as running a job every hour or daily. It allows you to specify a schedule using a cron expression and ensures that the job runs at the specified time.
> - **B. Deployment** ❌ The correct answer is `CronJob`. This option is incorrect because a Deployment is a Kubernetes object that is used to manage stateless applications, not batch processes. Deployments are designed to ensure that a certain number of replicas of an application are running at any given time, but they do not provide the ability to schedule jobs.
> - **C. StatefulSet** ❌ The correct answer is `CronJob`. This option is incorrect because a StatefulSet is a Kubernetes object that is used to manage stateful applications, such as databases or message queues. While StatefulSets can be used to run multiple replicas of an application, they do not provide the ability to schedule jobs according to a batch process.
> - **D. DaemonSet** ❌ The correct answer is `CronJob`. This option is incorrect because a DaemonSet is a Kubernetes object that is used to manage daemon applications, such as logging or monitoring agents. While DaemonSets can be used to run multiple replicas of an application on each node in the cluster, they do not provide the ability to schedule jobs according to a batch process.

### 03 - KCNA Practice Exam 3 · Question 17
## Question 17

> [!question] Q17 · K8s Fundamentals / Core Concepts
> A DevOps team deploys a new microservice via a CI/CD pipeline. The deployment initially succeeds, but within minutes, the Pod enters a CrashLoopBackOff state. Deployment logs show the container started successfully before failing. What is the most probable cause?
>
> - [ ] A. The cluster's network policies are blocking egress traffic to external dependencies
> - [ ] B. The application encountered an unhandled exception during runtime initialization
> - [ ] C. The configured CPU limit is too low for the service's peak load
> - [ ] D. The container registry credentials expired during the deployment process

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Failure Troubleshooting]]

> [!success]- Answer & Explanation
> **Correct Answer: B. The application encountered an unhandled exception during runtime initialization**
>
> - **A. The cluster's network policies are blocking egress traffic to external dependencies** ❌ The correct answer is 'The application encountered an unhandled exception during runtime initialization'. This option is incorrect because network policies blocking egress would typically manifest as connectivity failures during runtime, but the container started successfully, indicating initial network setup was functional. The crash occurred after startup, pointing to an application-level issue rather than network misconfiguration.
> - **B. The application encountered an unhandled exception during runtime initialization** ✅ This is the correct answer. The container started successfully but failed shortly after, which aligns with an unhandled exception during runtime initialization, such as missing environment variables, configuration errors, or failed dependency loading. This causes the application to exit abruptly, triggering the CrashLoopBackOff state.
> - **C. The configured CPU limit is too low for the service's peak load** ❌ The correct answer is 'The application encountered an unhandled exception during runtime initialization'. This option is incorrect because low CPU limits typically cause resource throttling or gradual performance degradation, not an immediate crash after startup. The CrashLoopBackOff state indicates the container exited due to an internal error, not resource constraints.
> - **D. The container registry credentials expired during the deployment process** ❌ The correct answer is 'The application encountered an unhandled exception during runtime initialization'. This option is incorrect because expired container registry credentials would prevent the image from being pulled during deployment, resulting in the container never starting. However, the logs confirm the container started successfully, so credentials were valid at deployment time.

### 03 - KCNA Practice Exam 3 · Question 19
## Question 19

> [!question] Q19 · K8s Fundamentals / Core Concepts
> When updating a critical application with zero-downtime requirements, what is a defining feature of Blue-Green Deployment?
>
> - [ ] A. It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.
> - [ ] B. It relies on-demand scaling to handle traffic spikes during updates, often using cloud auto-scaling groups.
> - [ ] C. It requires feature flags to toggle functionality incrementally without deploying separate environments.
> - [ ] D. It integrates directly with A/B testing frameworks to compare user engagement metrics in real-time.

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Blue-Green Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: A. It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.**
>
> - **A. It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.** ✅ This is the correct answer. Blue-Green Deployment requires two identical production environments (blue and green); traffic is fully routed to the new environment (green) after validation, enabling instant switchover with zero downtime.
> - **B. It relies on-demand scaling to handle traffic spikes during updates, often using cloud auto-scaling groups.** ❌ The correct answer is 'It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.' This option is incorrect because it describes auto-scaling capabilities, which are unrelated to Blue-Green Deployment's core mechanism of maintaining two environments and switching traffic.
> - **C. It requires feature flags to toggle functionality incrementally without deploying separate environments.** ❌ The correct answer is 'It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.' This option is incorrect because it describes feature flagging (used in canary releases or trunk-based development), not Blue-Green Deployment, which relies on environment duplication and full traffic switching.
> - **D. It integrates directly with A/B testing frameworks to compare user engagement metrics in real-time.** ❌ The correct answer is 'It maintains two parallel production environments and shifts all traffic instantly after validation, minimizing user impact.' This option is incorrect because it describes A/B testing, which is a separate technique. Blue-Green Deployment focuses on risk-free deployment via environment switching, not user engagement analysis.

### 03 - KCNA Practice Exam 3 · Question 21
## Question 21

> [!question] Q21 · K8s Fundamentals / Core Concepts
> In Kubernetes, which resource should you use to run a stateless web application that needs multiple replicas, rolling updates, and easy rollback support?
>
> - [ ] A. Pod
> - [ ] B. StatefulSet
> - [ ] C. Deployment
> - [ ] D. DaemonSet

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Workload Controllers]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Deployment**
>
> - **A. Pod** ❌ The correct answer is `Deployment`. This option is incorrect because a Pod represents a single instance without built-in mechanisms for scaling, rolling updates, or rollback management
> - **B. StatefulSet** ❌ The correct answer is `Deployment`. This option is incorrect because a StatefulSet is intended for stateful workloads that require stable identities and persistent storage, which adds unnecessary complexity for a stateless web app
> - **C. Deployment** ✅ This is the correct answer. A Deployment manages ReplicaSets to provide multiple replicas, supports rolling updates, and offers rollback capabilities, making it the ideal choice for a stateless web application
> - **D. DaemonSet** ❌ The correct answer is `Deployment`. This option is incorrect because a DaemonSet is used to run one Pod on every (or selected) node, not to manage a scalable, stateless web application with controlled replica counts

### 03 - KCNA Practice Exam 3 · Question 28
## Question 28

> [!question] Q28 · K8s Fundamentals / Core Concepts
> What action does Kubernetes take after evicting pods from an unreachable node?
>
> - [ ] A. A replacement pod is started on another healthy node
> - [ ] B. The pod is permanently deleted without replacement
> - [ ] C. The pod remains stuck in a terminating state
> - [ ] D. The pod is simply marked as failed on the old node

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kube-controller-manager]]

> [!success]- Answer & Explanation
> **Correct Answer: A. A replacement pod is started on another healthy node**
>
> - **A. A replacement pod is started on another healthy node** ✅ This is the correct answer. Kubernetes' self-healing mechanism ensures that once pods are evicted, the scheduler creates new pods on available nodes to maintain workload availability.
> - **B. The pod is permanently deleted without replacement** ❌ The correct answer is `A replacement pod is started on another healthy node`. Kubernetes doesn't just delete pods and reduce replica counts - it ensures the declared desired state is preserved.
> - **C. The pod remains stuck in a terminating state** ❌ The correct answer is `A replacement pod is started on another healthy node`. Pods are not left indefinitely in terminating; Kubernetes takes corrective action to replace them.
> - **D. The pod is simply marked as failed on the old node** ❌ The correct answer is `A replacement pod is started on another healthy node`. Pods aren't abandoned as failed resources; Kubernetes actively reschedules them.

### 03 - KCNA Practice Exam 3 · Question 30
## Question 30

> [!question] Q30 · K8s Fundamentals / Core Concepts
> How long does the Kubernetes Node Controller wait by default before evicting pods from a node that becomes unreachable?
>
> - [ ] A. 10 minutes
> - [ ] B. 2 minutes
> - [ ] C. 5 minutes
> - [ ] D. 1 minute

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kube-controller-manager]]

> [!success]- Answer & Explanation
> **Correct Answer: C. 5 minutes**
>
> - **A. 10 minutes** ❌ The correct answer is `5 minutes`. 10 minutes would cause unnecessary delays in rescheduling workloads, reducing system availability if a node is permanently down.
> - **B. 2 minutes** ❌ The correct answer is `5 minutes`. 2 minutes would be too aggressive, leading to false positives during short network blips.
> - **C. 5 minutes** ✅ This is the correct answer. By default, the Node Controller waits for 5 minutes before evicting pods from an unreachable node. This ensures stability while still allowing timely recovery if the node is genuinely unavailable.
> - **D. 1 minute** ❌ The correct answer is `5 minutes`. 1 minute is too short and could trigger needless pod evictions from temporary connectivity problems.

### 03 - KCNA Practice Exam 3 · Question 32
## Question 32

> [!question] Q32 · K8s Fundamentals / Core Concepts
> A Kubernetes pod is experiencing ImagePullBackOff errors after a deployment. What should be the initial step to diagnose the root cause?
>
> - [ ] A. Check network connectivity to the container registry from the node
> - [ ] B. Inspect the image name and tag in the pod specification for errors
> - [ ] C. Increase the resource limits for the pod to allow more time for image pulling
> - [ ] D. Restart the container runtime on the affected worker nodes

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Failure Troubleshooting]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Inspect the image name and tag in the pod specification for errors**
>
> - **A. Check network connectivity to the container registry from the node** ❌ The correct answer is `Inspect the image name and tag in the pod specification for errors`. This option is incorrect because while network issues can cause image pull failures, the initial diagnostic step should prioritize verifying the image details, as misconfigured image names or tags are a more common and easily identifiable cause that can be checked immediately using kubectl commands.
> - **B. Inspect the image name and tag in the pod specification for errors** ✅ This is the correct answer. Inspecting the image name and tag is the recommended first step because errors in the pod specification, such as typos or invalid tags, are the most frequent cause of ImagePullBackOff errors, and this can be quickly diagnosed using kubectl describe pod to review pod events and specifications.
> - **C. Increase the resource limits for the pod to allow more time for image pulling** ❌ The correct answer is `Inspect the image name and tag in the pod specification for errors`. This option is incorrect because increasing resource limits does not resolve image pull failures; ImagePullBackOff indicates an inability to retrieve the image, not a timeout due to insufficient resources, and resource constraints are rarely the root cause for this error.
> - **D. Restart the container runtime on the affected worker nodes** ❌ The correct answer is `Inspect the image name and tag in the pod specification for errors`. This option is incorrect because restarting the container runtime is a disruptive action that should only be considered after basic checks like image verification, as it does not address common causes such as image specification errors and may cause unnecessary downtime.

### 03 - KCNA Practice Exam 3 · Question 39
## Question 39

> [!question] Q39 · K8s Fundamentals / Core Concepts
> Which of the following is a component of the Kubernetes Control Plane?
>
> - [ ] A. Helm
> - [ ] B. Kube-Proxy
> - [ ] C. Cloud-controller-manager
> - [ ] D. Container Runtime

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Cloud-controller-manager**
>
> - **A. Helm** ❌ The correct answer is `Cloud-controller-manager`. This option is incorrect because Helm is a package manager for Kubernetes, not a component of the Control Plane. It allows users to easily install and manage applications on their cluster.
> - **B. Kube-Proxy** ❌ The correct answer is `Cloud-controller-manager`. This option is incorrect because Kube-Proxy is a network proxy that runs on each node in the cluster, allowing pods to communicate with each other. While it is an important component of Kubernetes, it is not part of the Control Plane.
> - **C. Cloud-controller-manager** ✅ This is the correct answer. The Cloud-controller-manager is a component of the Kubernetes Control Plane that manages the lifecycle of cloud resources such as routes, load balancers, and persistent disks. It runs in the master node and interacts with the underlying cloud infrastructure to manage these resources.
> - **D. Container Runtime** ❌ The correct answer is `Cloud-controller-manager`. This option is incorrect because Container Runtime is responsible for running containers on a node, but it is not part of the Control Plane. Examples of container runtimes include Containerd and cri-o.

### 03 - KCNA Practice Exam 3 · Question 41
## Question 41

> [!question] Q41 · K8s Fundamentals / Core Concepts
> Which of the following represents the correct hierarchical workflow of components in a Kubernetes environment?
>
> - [ ] A. Nodes, Clusters, Pods, Containers
> - [ ] B. Pods, Containers, Nodes, Clusters
> - [ ] C. Clusters, Nodes, Pods, Containers
> - [ ] D. Containers, Pods, Nodes, Clusters

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Clusters, Nodes, Pods, Containers**
>
> - **A. Nodes, Clusters, Pods, Containers** ❌ The correct answer is `Clusters, Nodes, Pods, Containers`. This option is incorrect because it starts with `Nodes`, which are actually a subset of a `Cluster`. A Cluster is the top-level component in a Kubernetes environment, and it consists of one or more Nodes.
> - **B. Pods, Containers, Nodes, Clusters** ❌ The correct answer is `Clusters, Nodes, Pods, Containers`. This option is incorrect because it starts with `Pods`, which are actually a subset of a `Node`. A Node is a machine (physical or virtual) that runs one or more Pods, and a Pod is the basic execution unit in Kubernetes.
> - **C. Clusters, Nodes, Pods, Containers** ✅ This is the correct answer. In a Kubernetes environment, the hierarchical workflow of components is as follows: Clusters are the top-level component, which consists of one or more Nodes. Nodes are machines (physical or virtual) that run one or more Pods. Pods are the basic execution unit in Kubernetes, and they consist of one or more Containers. Containers are the lowest-level component, which runs a specific application or service.
> - **D. Containers, Pods, Nodes, Clusters** ❌ The correct answer is `Clusters, Nodes, Pods, Containers`. This option is incorrect because it starts with `Containers`, which are actually the lowest-level component in the hierarchy. A Container runs a specific application or service, and it is part of a Pod, which is part of a Node, which is part of a Cluster.

### 03 - KCNA Practice Exam 3 · Question 43
## Question 43

> [!question] Q43 · K8s Fundamentals / Core Concepts
> In Kubernetes, how do labels and selectors relate to each other when identifying objects?
>
> - [ ] A. Labels and selectors are identical metadata fields stored on each object
> - [ ] B. Labels define network policies, while selectors are only used by Services
> - [ ] C. Labels are key-value tags on objects, and selectors are queries that match objects based on those labels
> - [ ] D. Labels are applied only to nodes, while selectors are applied only to pods

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Labels are key-value tags on objects, and selectors are queries that match objects based on those labels**
>
> - **A. Labels and selectors are identical metadata fields stored on each object** ❌ The correct answer is 'Labels are key-value tags on objects, and selectors are queries that match objects based on those labels'. This option is incorrect because labels and selectors are not the same thing; labels are data attached to objects, whereas selectors are expressions used to filter or select objects based on those labels
> - **B. Labels define network policies, while selectors are only used by Services** ❌ The correct answer is 'Labels are key-value tags on objects, and selectors are queries that match objects based on those labels'. This option is incorrect because labels themselves do not define network policies, and selectors are used by multiple Kubernetes resources, not just Services
> - **C. Labels are key-value tags on objects, and selectors are queries that match objects based on those labels** ✅ This is the correct answer. Labels are arbitrary key-value pairs attached to Kubernetes objects, and selectors are mechanisms (like label selectors on Services, Deployments, and ReplicaSets) that query for objects whose labels match specific criteria
> - **D. Labels are applied only to nodes, while selectors are applied only to pods** ❌ The correct answer is 'Labels are key-value tags on objects, and selectors are queries that match objects based on those labels'. This option is incorrect because labels can be applied to many kinds of objects (pods, nodes, namespaces, etc.), and selectors can target any objects that have labels, not just pods

### 03 - KCNA Practice Exam 3 · Question 45
## Question 45

> [!question] Q45 · K8s Fundamentals / Core Concepts
> A financial services firm needs to run its trading application Pods exclusively on nodes labeled with `tier: high-performance`. What is the most direct method to enforce this requirement?
>
> - [ ] A. Use nodeSelector in the Pod template with the label `tier: high-performance`
> - [ ] B. Implement a NetworkPolicy to restrict traffic to high-performance nodes
> - [ ] C. Use a StatefulSet to ensure Pods are placed on stable nodes
> - [ ] D. Configure a HorizontalPodAutoscaler to scale based on node performance metrics

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Use nodeSelector in the Pod template with the label `tier: high-performance`**
>
> - **A. Use nodeSelector in the Pod template with the label `tier: high-performance`** ✅ This is the correct answer. nodeSelector is a Kubernetes Pod specification field that directly constrains Pod scheduling to nodes with specific labels, such as `tier: high-performance`, ensuring Pods run exclusively on those nodes.
> - **B. Implement a NetworkPolicy to restrict traffic to high-performance nodes** ❌ The correct answer is 'Use nodeSelector in the Pod template with the label `tier: high-performance`'. This option is incorrect because NetworkPolicy controls network traffic between Pods based on rules, but it does not influence where Pods are scheduled on nodes, so it cannot enforce node placement.
> - **C. Use a StatefulSet to ensure Pods are placed on stable nodes** ❌ The correct answer is 'Use nodeSelector in the Pod template with the label `tier: high-performance`'. This option is incorrect because StatefulSet provides stable network identities and persistent storage for stateful applications but does not inherently restrict Pod placement to specific nodes; nodeSelector or affinity rules must be used for that purpose.
> - **D. Configure a HorizontalPodAutoscaler to scale based on node performance metrics** ❌ The correct answer is 'Use nodeSelector in the Pod template with the label `tier: high-performance`'. This option is incorrect because HorizontalPodAutoscaler adjusts the number of Pod replicas based on resource usage or custom metrics, but it does not control node selection for scheduling Pods, which is handled by the Kubernetes scheduler.

### 03 - KCNA Practice Exam 3 · Question 48
## Question 48

> [!question] Q48 · K8s Fundamentals / Core Concepts
> In Kubernetes, which API extension mechanism allows developers to define and use their own, custom resource types, effectively extending the Kubernetes API?
>
> - [ ] A. API Aggregation Layer
> - [ ] B. CustomResourceDefinition (CRD)
> - [ ] C. ExtendedAPIResource
> - [ ] D. Kubernetes Resource Extension (KRE)

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[CustomResourceDefinition (CRD)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. CustomResourceDefinition (CRD)**
>
> - **A. API Aggregation Layer** ❌ The correct answer is `CustomResourceDefinition (CRD)`. This option is incorrect because API Aggregation Layer is a mechanism that allows multiple, independent API servers to be presented as a single API server. While it does allow extension of the Kubernetes API, it's not specifically designed for defining custom resource types.
> - **B. CustomResourceDefinition (CRD)** ✅ This is the correct answer. CustomResourceDefinition (CRD) is an API extension mechanism in Kubernetes that allows developers to define and use their own, custom resource types. CRDs provide a way to extend the Kubernetes API with new resources that can be used alongside built-in resources like Pods and Services.
> - **C. ExtendedAPIResource** ❌ The correct answer is `CustomResourceDefinition (CRD)`. This option is incorrect because ExtendedAPIResource is not a valid or recognized term in the context of Kubernetes API extension mechanisms. It's possible that this option was intended to sound plausible, but it doesn't correspond to any actual feature or mechanism in Kubernetes.
> - **D. Kubernetes Resource Extension (KRE)** ❌ The correct answer is `CustomResourceDefinition (CRD)`. This option is incorrect because Kubernetes Resource Extension (KRE) is not a real or recognized term in the context of Kubernetes API extension mechanisms. Like ExtendedAPIResource, this option may have been intended to sound plausible but doesn't correspond to any actual feature or mechanism in Kubernetes.

### 03 - KCNA Practice Exam 3 · Question 56
## Question 56

> [!question] Q56 · K8s Fundamentals / Core Concepts
> What are the default namespaces in a Kubernetes installation?
>
> - [ ] A. default, kube-system, kube-public, kube-node-lease
> - [ ] B. default, kube-system, kube-node, kube-config
> - [ ] C. kube-system, kube-public, kube-services, kube-node-lease
> - [ ] D. default, kube-controller, kube-scheduler, kube-node-lease

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Namespaces]]

> [!success]- Answer & Explanation
> **Correct Answer: A. default, kube-system, kube-public, kube-node-lease**
>
> - **A. default, kube-system, kube-public, kube-node-lease** ✅ This is the correct answer. In a Kubernetes installation, there are four default namespaces that are created during the cluster setup process. These namespaces are `default`, `kube-system`, `kube-public`, and `kube-node-lease`. The `default` namespace is where user-deployed applications typically run. The `kube-system` namespace contains objects created by the Kubernetes system, such as the API server, controller manager, and scheduler. The `kube-public` namespace is used for cluster-wide information that can be safely exposed publicly without authentication. The `kube-node-lease` namespace is used for node lease objects.
> - **B. default, kube-system, kube-node, kube-config** ❌ The correct answer is `default, kube-system, kube-public, kube-node-lease`. This option is incorrect because it includes `kube-node`, which is not a default namespace in Kubernetes. Additionally, `kube-config` is also not a valid default namespace.
> - **C. kube-system, kube-public, kube-services, kube-node-lease** ❌ The correct answer is `default, kube-system, kube-public, kube-node-lease`. This option is incorrect because it includes `kube-services` and `kube-node-lease` but does not include the `default` namespace. Also, `kube-services` is not a valid default namespace in Kubernetes.
> - **D. default, kube-controller, kube-scheduler, kube-node-lease** ❌ The correct answer is `default, kube-system, kube-public, kube-node-lease`. This option is incorrect because it includes `kube-controller`, `kube-scheduler`, and `kube-node-lease` but does not include the `kube-system` and `kube-public` namespaces. Also, `kube-controller` and `kube-scheduler` are not valid default namespaces in Kubernetes.

### 03 - KCNA Practice Exam 3 · Question 58
## Question 58

> [!question] Q58 · K8s Fundamentals / Core Concepts
> In the context of Kubernetes, which component on a node is responsible for running containers as specified in the Pod definitions?
>
> - [ ] A. Kube-Scheduler
> - [ ] B. Kubelet
> - [ ] C. Container Runtime
> - [ ] D. API Server

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kubelet**
>
> - **A. Kube-Scheduler** ❌ The correct answer is `Kubelet`. This option is incorrect because Kube-Scheduler is a component that runs on the master node and is responsible for scheduling Pods on available nodes. It does not run containers.
> - **B. Kubelet** ✅ This is the correct answer. Kubelet is an agent that runs on each node in the cluster and is responsible for running containers as specified in the Pod definitions. It communicates with the API server to receive instructions and reports back to the master node.
> - **C. Container Runtime** ❌ The correct answer is `Kubelet`. This option is incorrect because Container Runtime (such as Containerd, or cri-o) is a component that runs on each node and is responsible for running containers. However, it does not directly interact with Pod definitions. Instead, Kubelet uses the Container Runtime to run containers.
> - **D. API Server** ❌ The correct answer is `Kubelet`. This option is incorrect because API Server (also known as Kube-APIServer) is a component that runs on the master node and provides a RESTful interface for interacting with the Kubernetes cluster. It does not run containers directly.

### 03 - KCNA Practice Exam 3 · Question 59
## Question 59

> [!question] Q59 · K8s Fundamentals / Core Concepts
> In Kubernetes, which entity acts as the basic executable unit that encapsulates shared resources for containerized applications?
>
> - [ ] A. A cluster coordinating multiple worker machines
> - [ ] B. A namespace segmenting resources for access control
> - [ ] C. A service providing stable network access
> - [ ] D. A pod hosting one or more containers with common storage and networking

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: D. A pod hosting one or more containers with common storage and networking**
>
> - **A. A cluster coordinating multiple worker machines** ❌ The correct answer is 'A pod hosting one or more containers with common storage and networking'. This option is incorrect because a cluster is a set of machines that run containerized applications, but it is not the basic executable unit; pods are the fundamental units that execute within a cluster.
> - **B. A namespace segmenting resources for access control** ❌ The correct answer is 'A pod hosting one or more containers with common storage and networking'. This option is incorrect because a namespace is used for dividing cluster resources and managing access, but it does not encapsulate executable units; pods are the entities that run containers and share resources.
> - **C. A service providing stable network access** ❌ The correct answer is 'A pod hosting one or more containers with common storage and networking'. This option is incorrect because a service provides a stable endpoint for accessing pods, but it is not the executable unit; pods contain the actual containers that run the application.
> - **D. A pod hosting one or more containers with common storage and networking** ✅ This is the correct answer. In Kubernetes, a pod is the smallest and most basic deployable object. It represents a single instance of an application and can contain one or more containers that share storage, networking, and lifecycle, making it the fundamental executable unit that encapsulates shared resources.

### 03 - KCNA Practice Exam 3 · Question 64
## Question 64

> [!question] Q64 · K8s Fundamentals / Core Concepts
> In Kubernetes, how would you enable data sharing between different cronjobs running at various times?
>
> - [ ] A. ConfigMap
> - [ ] B. Secret
> - [ ] C. Persistent Volume Claim (PVC)
> - [ ] D. Job Controller

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[PersistentVolume and PersistentVolumeClaim]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Persistent Volume Claim (PVC)**
>
> - **A. ConfigMap** ❌ The correct answer is `Persistent Volume Claim (PVC)`. This option is incorrect because ConfigMap is used to store and manage configuration data, not share data between different cronjobs. While ConfigMap can be used to provide configuration data to multiple pods, it's not suitable for sharing large amounts of data or files.
> - **B. Secret** ❌ The correct answer is `Persistent Volume Claim (PVC)`. This option is incorrect because Secret is used to store sensitive information such as passwords and API keys, not share data between different cronjobs. Secrets are encrypted and not intended for storing large amounts of data.
> - **C. Persistent Volume Claim (PVC)** ✅ This is the correct answer. Persistent Volume Claim (PVC) allows multiple pods to access a shared storage volume, enabling data sharing between different cronjobs running at various times. By using a PVC, you can mount a persistent volume to multiple pods, allowing them to read and write data to the same storage location.
> - **D. Job Controller** ❌ The correct answer is `Persistent Volume Claim (PVC)`. This option is incorrect because Job Controller is used to manage the lifecycle of jobs in Kubernetes, not enable data sharing between different cronjobs. While Job Controller can be used to run multiple jobs concurrently or sequentially, it doesn't provide a mechanism for sharing data between them.

### 04 - KCNA Practice Exam 4 · Question 1
## Question 1

> [!question] Q1 · K8s Fundamentals / Core Concepts
> Within Kubernetes architecture, which component continuously ensures that deployed applications adhere to their specified configurations?
>
> - [ ] A. etcd
> - [ ] B. Controller Manager
> - [ ] C. Scheduler
> - [ ] D. kubelet

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kube-controller-manager]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Controller Manager**
>
> - **A. etcd** ❌ The correct answer is `Controller Manager`. This option is incorrect because etcd is a distributed key-value store used for storing cluster state data, but it does not perform any active monitoring or enforcement of configurations.
> - **B. Controller Manager** ✅ This is the correct answer. The Controller Manager hosts controllers that run control loops to continuously watch the cluster state and reconcile it with the desired state specified in configurations, ensuring applications adhere to their specifications.
> - **C. Scheduler** ❌ The correct answer is `Controller Manager`. This option is incorrect because the Scheduler's role is to assign pods to nodes during initial deployment or rescheduling, but it does not continuously ensure ongoing adherence to configurations.
> - **D. kubelet** ❌ The correct answer is `Controller Manager`. This option is incorrect because the kubelet is responsible for managing the lifecycle of pods and containers on individual nodes, but it does not handle the cluster-wide application configurations; that is the role of the Controller Manager.

### 04 - KCNA Practice Exam 4 · Question 5
## Question 5

> [!question] Q5 · K8s Fundamentals / Core Concepts
> What is the purpose of the RollingUpdate strategy in a Kubernetes Deployment?
>
> - [ ] A. To update all pods simultaneously to a new version
> - [ ] B. To incrementally update pods with a new version while maintaining availability
> - [ ] C. To roll back deployments to a previous stable version
> - [ ] D. To balance load across different pods during high traffic

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Rolling Update and Rollback]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To incrementally update pods with a new version while maintaining availability**
>
> - **A. To update all pods simultaneously to a new version** ❌ The correct answer is 'To incrementally update pods with a new version while maintaining availability'. This option is incorrect because the RollingUpdate strategy does not involve updating all pods simultaneously. Instead, it updates them one by one or in batches to ensure that there are always some available pods.
> - **B. To incrementally update pods with a new version while maintaining availability** ✅ This is the correct answer. The RollingUpdate strategy in Kubernetes Deployment allows for incremental updates of pods with a new version while maintaining availability. It ensures that at least a certain number of replicas are running and available during the update process, preventing downtime and ensuring continuous service delivery.
> - **C. To roll back deployments to a previous stable version** ❌ The correct answer is 'To incrementally update pods with a new version while maintaining availability'. This option is incorrect because rolling back deployments to a previous stable version is not the primary purpose of the RollingUpdate strategy. While rollbacks can be performed using other Kubernetes features, the RollingUpdate strategy focuses on incremental updates rather than rollbacks.
> - **D. To balance load across different pods during high traffic** ❌ The correct answer is 'To incrementally update pods with a new version while maintaining availability'. This option is incorrect because balancing load across different pods during high traffic is not directly related to the purpose of the RollingUpdate strategy. Load balancing can be achieved through other means, such as using Kubernetes Services or external load balancers.

### 04 - KCNA Practice Exam 4 · Question 9
## Question 9

> [!question] Q9 · K8s Fundamentals / Core Concepts
> In a Kubernetes node, which component is primarily responsible for ensuring that the containers are running as defined in the Pod specifications?
>
> - [ ] A. API Server
> - [ ] B. Container Runtime
> - [ ] C. Kubelet
> - [ ] D. Scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Kubelet**
>
> - **A. API Server** ❌ The correct answer is `Kubelet`. This option is incorrect because the API Server is primarily responsible for providing a RESTful interface to the Kubernetes cluster, allowing users and other components to interact with the cluster. It does not directly manage containers or ensure they are running as defined in Pod specifications.
> - **B. Container Runtime** ❌ The correct answer is `Kubelet`. This option is incorrect because while Container Runtime (such as Containerd) is responsible for running containers on a node, it does not ensure that containers are running as defined in Pod specifications. That responsibility lies with another component.
> - **C. Kubelet** ✅ This is the correct answer. Kubelet is primarily responsible for ensuring that the containers are running as defined in the Pod specifications. It communicates with the API Server to retrieve Pod specifications and then uses this information to manage the lifecycle of containers on a node, including starting, stopping, and monitoring them.
> - **D. Scheduler** ❌ The correct answer is `Kubelet`. This option is incorrect because the Scheduler is primarily responsible for scheduling Pods on nodes in the cluster, taking into account factors such as resource availability and affinity. While it plays a role in determining where a Pod should run, it does not directly manage containers or ensure they are running as defined in Pod specifications.

### 04 - KCNA Practice Exam 4 · Question 17
## Question 17

> [!question] Q17 · K8s Fundamentals / Core Concepts
> In Kubernetes architecture, which component is considered the "source of truth" for all cluster state and configuration?
>
> - [ ] A. API Server
> - [ ] B. etcd
> - [ ] C. Kubelet
> - [ ] D. Scheduler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[etcd]]

> [!success]- Answer & Explanation
> **Correct Answer: B. etcd**
>
> - **A. API Server** ❌ The correct answer is `etcd`. This option is incorrect because the API Server is the central management entity that receives and processes REST requests, including those from kubectl commands. While it does provide a unified view of the cluster state, it relies on etcd to store and retrieve the actual data.
> - **B. etcd** ✅ This is the correct answer. etcd is considered the "source of truth" for all cluster state and configuration in Kubernetes architecture. It is a distributed key-value store that stores the entire state of the cluster, including pod definitions, service configurations, and other metadata. All components of the Kubernetes control plane rely on etcd to retrieve and update this data.
> - **C. Kubelet** ❌ The correct answer is `etcd`. This option is incorrect because Kubelet is an agent that runs on each node in the cluster and is responsible for managing the lifecycle of pods on that node. While it does report the state of the node and its pods back to the API Server, it does not store or manage the overall cluster state.
> - **D. Scheduler** ❌ The correct answer is `etcd`. This option is incorrect because the Scheduler is a component that assigns pods to nodes based on resource availability and other constraints. While it does rely on etcd to retrieve information about available resources and pod definitions, it does not store or manage the overall cluster state.

### 04 - KCNA Practice Exam 4 · Question 18
## Question 18

> [!question] Q18 · K8s Fundamentals / Core Concepts
> In the CI/CD pipeline, what does "Integration" in Continuous Integration (CI) particularly emphasise?
>
> - [ ] A. The combination and testing of code changes from multiple developers to a shared repository
> - [ ] B. The connection of various stages of the pipeline for seamless software delivery
> - [ ] C. Integration of automated deployment tools into the software development process
> - [ ] D. Merging different application features into a final product for release

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Continuous Integration (CI)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. The combination and testing of code changes from multiple developers to a shared repository**
>
> - **A. The combination and testing of code changes from multiple developers to a shared repository** ✅ This is the correct answer. In Continuous Integration (CI), "Integration" particularly emphasizes the practice of combining and testing code changes from multiple developers into a shared repository, often through automated processes. This ensures that the codebase remains stable and functional as new features or fixes are added.
> - **B. The connection of various stages of the pipeline for seamless software delivery** ❌ The correct answer is 'the combination and testing of code changes from multiple developers to a shared repository'. This option is incorrect because it refers more broadly to the connection of various stages in the pipeline for seamless software delivery, which is actually a characteristic of Continuous Delivery (CD), not specifically the "Integration" aspect of CI.
> - **C. Integration of automated deployment tools into the software development process** ❌ The correct answer is 'the combination and testing of code changes from multiple developers to a shared repository'. This option is incorrect because it talks about integrating automated deployment tools into the software development process. While integration with deployment tools is important, this description aligns more closely with Continuous Deployment (CD), not the core concept of "Integration" in CI.
> - **D. Merging different application features into a final product for release** ❌ The correct answer is 'the combination and testing of code changes from multiple developers to a shared repository'. This option is incorrect because it describes merging different application features into a final product for release. Although integration does involve combining code, this description leans more towards the outcome of successful integration rather than what "Integration" in CI specifically emphasizes.

### 04 - KCNA Practice Exam 4 · Question 19
## Question 19

> [!question] Q19 · K8s Fundamentals / Core Concepts
> What is the default setting for the --authorization-mode flag in the Kubernetes API server if the --authorization-config is not used?
>
> - [ ] A. AlwaysAllow
> - [ ] B. AlwaysDeny
> - [ ] C. RBAC
> - [ ] D. Node

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes API Server]]

> [!success]- Answer & Explanation
> **Correct Answer: A. AlwaysAllow**
>
> - **A. AlwaysAllow** ✅ This is the correct answer. The default setting for the --authorization-mode flag in the Kubernetes API server if the --authorization-config is not used is indeed AlwaysAllow. This means that all requests to the API server will be allowed, without any authorization checks.
> - **B. AlwaysDeny** ❌ The correct answer is `AlwaysAllow`. This option is incorrect because AlwaysDeny would deny all requests to the API server, which is not the default behavior. If this were the case, no requests would be allowed, and the cluster would be unusable.
> - **C. RBAC** ❌ The correct answer is `AlwaysAllow`. This option is incorrect because RBAC (Role-Based Access Control) is a specific authorization mode that requires configuration and setup. It's not the default setting when --authorization-config is not used.
> - **D. Node** ❌ The correct answer is `AlwaysAllow`. This option is incorrect because Node is an authorization mode that authorizes API requests based on the node's identity, but it's not the default setting when --authorization-config is not used.

### 04 - KCNA Practice Exam 4 · Question 20
## Question 20

> [!question] Q20 · K8s Fundamentals / Core Concepts
> What is the essential requirement for a successful canary deployment in Kubernetes?
>
> - [ ] A. Gradual shifting of user traffic to the new version while monitoring key metrics
> - [ ] B. Full cluster restart after deployment to ensure consistency
> - [ ] C. Deployment of the new version to all nodes in parallel
> - [ ] D. Use of multiple ingress controllers for A/B testing

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Canary Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Gradual shifting of user traffic to the new version while monitoring key metrics**
>
> - **A. Gradual shifting of user traffic to the new version while monitoring key metrics** ✅ This is the correct answer. Canary deployments in Kubernetes fundamentally rely on incrementally routing a small percentage of traffic to the new version and continuously monitoring metrics such as error rates and latency to detect issues before a full rollout, ensuring minimal risk and zero downtime.
> - **B. Full cluster restart after deployment to ensure consistency** ❌ The correct answer is 'Gradual shifting of user traffic to the new version while monitoring key metrics'. This option is incorrect because a full cluster restart causes unnecessary downtime and disrupts service availability, which contradicts the purpose of canary deployments that emphasize continuous, uninterrupted operation.
> - **C. Deployment of the new version to all nodes in parallel** ❌ The correct answer is 'Gradual shifting of user traffic to the new version while monitoring key metrics'. This option is incorrect because deploying to all nodes simultaneously results in an immediate full rollout, which bypasses the core canary principle of controlled, incremental exposure to a subset of users for validation.
> - **D. Use of multiple ingress controllers for A/B testing** ❌ The correct answer is 'Gradual shifting of user traffic to the new version while monitoring key metrics'. This option is incorrect because while ingress controllers can facilitate traffic routing, they are not essential; canary deployments can be achieved using Kubernetes-native tools like Service objects or service meshes without multiple ingress controllers, and A/B testing focuses on feature comparison rather than stability monitoring.

### 04 - KCNA Practice Exam 4 · Question 21
## Question 21

> [!question] Q21 · K8s Fundamentals / Core Concepts
> When establishing a highly available Kubernetes control plane, which etcd configuration step is most vital during initial deployment to prevent split-brain scenarios?
>
> - [ ] A. Deploying all etcd members within a single availability zone for low latency
> - [ ] B. Configuring an odd number of etcd nodes, minimally three, for quorum resilience
> - [ ] C. Enabling daily automated backups to cloud storage
> - [ ] D. Isolating etcd traffic on a dedicated high-bandwidth network

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[etcd]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Configuring an odd number of etcd nodes, minimally three, for quorum resilience**
>
> - **A. Deploying all etcd members within a single availability zone for low latency** ❌ The correct answer is 'Configuring an odd number of etcd nodes, minimally three, for quorum resilience'. This option is incorrect because deploying all members in a single availability zone creates a single point of failure and increases vulnerability to zone outages, which can lead to split-brain scenarios if network partitions occur, rather than preventing them through quorum management.
> - **B. Configuring an odd number of etcd nodes, minimally three, for quorum resilience** ✅ This is the correct answer. Configuring an odd number of etcd nodes ensures that a quorum (majority) can be maintained for consensus decisions under the Raft algorithm, which is essential for preventing split-brain scenarios by allowing the cluster to tolerate node failures without partitioning into independent subsets.
> - **C. Enabling daily automated backups to cloud storage** ❌ The correct answer is 'Configuring an odd number of etcd nodes, minimally three, for quorum resilience'. This option is incorrect because backups are for disaster recovery and data restoration, not for real-time prevention of split-brain scenarios, which depend on consensus mechanisms during network partitions and node failures.
> - **D. Isolating etcd traffic on a dedicated high-bandwidth network** ❌ The correct answer is 'Configuring an odd number of etcd nodes, minimally three, for quorum resilience'. This option is incorrect because while network isolation can reduce latency and improve reliability, it does not address the fundamental requirement for an odd node count to achieve quorum and prevent split-brain scenarios in the event of network issues.

### 04 - KCNA Practice Exam 4 · Question 22
## Question 22

> [!question] Q22 · K8s Fundamentals / Core Concepts
> What is the default update strategy used by Kubernetes Deployments for rolling out updates?
>
> - [ ] A. Recreate
> - [ ] B. RollingUpdate
> - [ ] C. Blue/Green Deployment
> - [ ] D. Canary Deployment

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Rolling Update and Rollback]]

> [!success]- Answer & Explanation
> **Correct Answer: B. RollingUpdate**
>
> - **A. Recreate** ❌ The correct answer is `RollingUpdate`. This option is incorrect because Recreate is a strategy that deletes all existing pods and then creates new ones with the updated version. While this approach can be used, it's not the default update strategy used by Kubernetes Deployments.
> - **B. RollingUpdate** ✅ This is the correct answer. RollingUpdate is the default update strategy used by Kubernetes Deployments for rolling out updates. It allows for a gradual rollout of new versions while maintaining availability and minimizing downtime. With RollingUpdate, new pods are created with the updated version, and old pods are terminated once the new ones are available.
> - **C. Blue/Green Deployment** ❌ The correct answer is `RollingUpdate`. This option is incorrect because Blue/Green Deployment is a deployment strategy that involves creating two separate environments (blue and green) for different versions of an application. While this approach can be used in Kubernetes, it's not the default update strategy used by Deployments.
> - **D. Canary Deployment** ❌ The correct answer is `RollingUpdate`. This option is incorrect because Canary Deployment is a deployment strategy that involves rolling out new versions to a small subset of users before rolling it out to the entire user base. While this approach can be used in Kubernetes, it's not the default update strategy used by Deployments.

### 04 - KCNA Practice Exam 4 · Question 38
## Question 38

> [!question] Q38 · K8s Fundamentals / Core Concepts
> Which Kubernetes feature allows you to filter and retrieve a specific set of resources that share defined labels?
>
> - [ ] A. Annotations
> - [ ] B. Resource Limits
> - [ ] C. Label Selectors
> - [ ] D. Labels

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Label Selectors**
>
> - **A. Annotations** ❌ The correct answer is `Label Selectors`. Annotations provide metadata that can be used by tools but are not meant for filtering or selecting objects.
> - **B. Resource Limits** ❌ The correct answer is `Label Selectors`. Resource Limits define constraints on CPU and memory usage, not a way of selecting objects.
> - **C. Label Selectors** ✅ This is the correct answer. Label Selectors are the querying mechanism in Kubernetes. They work hand-in-hand with Labels, enabling users to retrieve or manage groups of objects (e.g., in Services, Deployments, or ReplicaSets) that match specific label criteria.
> - **D. Labels** ❌ The correct answer is `Label Selectors`. Labels themselves provide the identifying metadata, but without selectors, Kubernetes cannot filter or operate on subsets of objects.

### 04 - KCNA Practice Exam 4 · Question 40
## Question 40

> [!question] Q40 · K8s Fundamentals / Core Concepts
> You are defining a convention for metadata in your Kubernetes cluster. How should you use annotations compared to labels on Kubernetes objects?
>
> - [ ] A. Use annotations for all metadata and avoid labels completely
> - [ ] B. Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools
> - [ ] C. Use annotations only for node affinity and taints, labels for everything else
> - [ ] D. Use labels strictly for metrics collection and annotations strictly for autoscaling

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools**
>
> - **A. Use annotations for all metadata and avoid labels completely** ❌ The correct answer is 'Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools'. This option is incorrect because labels are essential for selection, grouping, and queries in Kubernetes; you cannot avoid them completely
> - **B. Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools** ✅ This is the correct answer. Labels are intended for identifying, grouping, and selecting objects (for example, by Services, Deployments, and selectors), while annotations store non-identifying metadata such as descriptions, links, and tool-specific data that the Kubernetes control plane does not use for selection
> - **C. Use annotations only for node affinity and taints, labels for everything else** ❌ The correct answer is 'Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools'. This option is incorrect because node affinity and taints are defined in specific fields of the spec, not via annotations, and annotations have a broader role than that
> - **D. Use labels strictly for metrics collection and annotations strictly for autoscaling** ❌ The correct answer is 'Use labels for identifying and selecting objects, and annotations for non-identifying metadata consumed by tools'. This option is incorrect because metrics collection and autoscaling can rely on various signals and fields; labels and annotations are not restricted to these purposes

### 04 - KCNA Practice Exam 4 · Question 42
## Question 42

> [!question] Q42 · K8s Fundamentals / Core Concepts
> A pod in a Kubernetes cluster is stuck in CrashLoopBackOff. The container logs indicate that the application started but then immediately exited with a non-zero exit code. What is the most probable cause?
>
> - [ ] A. The application encountered an unhandled exception during startup
> - [ ] B. The pod's CPU request is set too low, causing the process to be throttled
> - [ ] C. The container is unable to resolve the hostname of a dependent service due to DNS misconfiguration
> - [ ] D. The image registry requires authentication which was not provided in the pod specification

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Failure Troubleshooting]]

> [!success]- Answer & Explanation
> **Correct Answer: A. The application encountered an unhandled exception during startup**
>
> - **A. The application encountered an unhandled exception during startup** ✅ This is the correct answer. An unhandled exception during application startup can cause the process to terminate immediately with a non-zero exit code, which directly results in the pod entering CrashLoopBackOff as Kubernetes attempts to restart the container repeatedly after each failure.
> - **B. The pod's CPU request is set too low, causing the process to be throttled** ❌ The correct answer is `The application encountered an unhandled exception during startup`. This option is incorrect because CPU throttling due to low requests typically results in reduced performance or increased latency, not an immediate process exit with a non-zero code. Kubernetes CPU throttling does not cause containers to crash; it only limits CPU usage without terminating the process.
> - **C. The container is unable to resolve the hostname of a dependent service due to DNS misconfiguration** ❌ The correct answer is `The application encountered an unhandled exception during startup`. This option is incorrect because while DNS misconfiguration could lead to application failure if hostname resolution fails, it is not the most probable cause for an immediate exit after startup. Such issues often produce specific DNS error messages in logs, but an unhandled exception is a more common and direct reason for a crash.
> - **D. The image registry requires authentication which was not provided in the pod specification** ❌ The correct answer is `The application encountered an unhandled exception during startup`. This option is incorrect because missing image registry authentication prevents the image from being pulled, resulting in ImagePullBackOff status, not CrashLoopBackOff. CrashLoopBackOff occurs only after the container has started and crashed, whereas image pull failures happen before container initialization.

### 04 - KCNA Practice Exam 4 · Question 44
## Question 44

> [!question] Q44 · K8s Fundamentals / Core Concepts
> How do Pod Disruption Budgets (PDBs) in Kubernetes help manage voluntary disruptions?
>
> - [ ] A. They automatically scale up pods during high load
> - [ ] B. They ensure a minimum number of pods are always running during voluntary disruptions
> - [ ] C. They restart disrupted pods on different nodes
> - [ ] D. They prioritise which pods are disrupted first based on resource usage

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Disruption Budget (PDB)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. They ensure a minimum number of pods are always running during voluntary disruptions**
>
> - **A. They automatically scale up pods during high load** ❌ The correct answer is 'They ensure a minimum number of pods are always running during voluntary disruptions'. This option is incorrect because Pod Disruption Budgets (PDBs) do not automatically scale up pods during high load. PDBs are used to manage voluntary disruptions, such as draining nodes for maintenance or upgrades, by ensuring that a specified number of replicas are available at all times.
> - **B. They ensure a minimum number of pods are always running during voluntary disruptions** ✅ This is the correct answer. Pod Disruption Budgets (PDBs) in Kubernetes help manage voluntary disruptions by ensuring that a minimum number of pods are always running during these disruptions. PDBs specify the maximum number of pods that can be terminated within a certain time period, allowing for controlled and predictable behavior during maintenance or upgrades.
> - **C. They restart disrupted pods on different nodes** ❌ The correct answer is 'They ensure a minimum number of pods are always running during voluntary disruptions'. This option is incorrect because Pod Disruption Budgets (PDBs) do not restart disrupted pods on different nodes. While Kubernetes does have mechanisms to restart failed pods, PDBs specifically focus on managing the impact of voluntary disruptions.
> - **D. They prioritise which pods are disrupted first based on resource usage** ❌ The correct answer is 'They ensure a minimum number of pods are always running during voluntary disruptions'. This option is incorrect because Pod Disruption Budgets (PDBs) do not prioritize which pods are disrupted first based on resource usage. While resource usage can be an important consideration in pod scheduling, PDBs primarily focus on ensuring the availability of a specified number of replicas.

### 04 - KCNA Practice Exam 4 · Question 51
## Question 51

> [!question] Q51 · K8s Fundamentals / Core Concepts
> In Kubernetes, what is the relationship between Deployments and ReplicaSets?
>
> - [ ] A. Deployments are a type of ReplicaSet
> - [ ] B. ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas
> - [ ] C. Deployments and ReplicaSets are completely independent resources with no direct relationship
> - [ ] D. ReplicaSets are used to manage the storage for Deployments

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: B. ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas**
>
> - **A. Deployments are a type of ReplicaSet** ❌ The correct answer is 'ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas'. This option is incorrect because Deployments and ReplicaSets are two separate resources in Kubernetes, with different purposes. Deployments manage the rollout of new versions of an application, while ReplicaSets ensure a specified number of replicas (i.e., copies) of a Pod are running at any given time.
> - **B. ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas** ✅ This is the correct answer. In Kubernetes, when you create a Deployment, it automatically creates a ReplicaSet to manage the desired number of pod replicas. The ReplicaSet ensures that the specified number of replicas are running and available, while the Deployment manages the rollout of new versions of the application.
> - **C. Deployments and ReplicaSets are completely independent resources with no direct relationship** ❌ The correct answer is 'ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas'. This option is incorrect because there is a direct relationship between Deployments and ReplicaSets. As mentioned earlier, when you create a Deployment, it automatically creates a ReplicaSet to manage the desired number of pod replicas.
> - **D. ReplicaSets are used to manage the storage for Deployments** ❌ The correct answer is 'ReplicaSets are created and managed by Deployments to ensure the desired number of pod replicas'. This option is incorrect because ReplicaSets have nothing to do with managing storage for Deployments. ReplicaSets are solely responsible for ensuring that the specified number of replicas are running and available, while Deployments manage the rollout of new versions of an application.

### 04 - KCNA Practice Exam 4 · Question 53
## Question 53

> [!question] Q53 · K8s Fundamentals / Core Concepts
> Which Kubernetes resource should you use if you need to ensure that an instance of a pod runs on every node in the cluster?
>
> - [ ] A. Deployment
> - [ ] B. DaemonSet
> - [ ] C. StatefulSet
> - [ ] D. ReplicaSet

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[DaemonSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. DaemonSet**
>
> - **A. Deployment** ❌ The correct answer is `DaemonSet`. This option is incorrect because a Deployment is used to manage multiple replicas of a pod, but it does not guarantee that an instance of the pod will run on every node in the cluster. Deployments are typically used for stateless applications and do not provide any guarantees about where the pods will be scheduled.
> - **B. DaemonSet** ✅ This is the correct answer. A DaemonSet is a Kubernetes resource that ensures that an instance of a pod runs on every node in the cluster. It is commonly used for logging, monitoring, and networking components that need to run on each machine in the cluster. DaemonSets provide a way to deploy pods that need to be present on every node, making them ideal for use cases where a pod needs to be running on every machine.
> - **C. StatefulSet** ❌ The correct answer is `DaemonSet`. This option is incorrect because a StatefulSet is used to manage stateful applications, such as databases or message queues. While StatefulSets do provide some guarantees about the placement of pods, they do not guarantee that an instance of the pod will run on every node in the cluster.
> - **D. ReplicaSet** ❌ The correct answer is `DaemonSet`. This option is incorrect because a ReplicaSet is used to manage multiple replicas of a pod, but it does not guarantee that an instance of the pod will run on every node in the cluster. ReplicaSets are similar to Deployments and do not provide any guarantees about where the pods will be scheduled.

### 04 - KCNA Practice Exam 4 · Question 59
## Question 59

> [!question] Q59 · K8s Fundamentals / Core Concepts
> To prevent resource overconsumption in a `production` namespace, a cluster admin must restrict total CPU usage to 8 cores and memory to 16GiB across all workloads. Which Kubernetes resource enforces these constraints?
>
> - [ ] A. HorizontalPodAutoscaler
> - [ ] B. PodDisruptionBudget
> - [ ] C. ResourceQuota
> - [ ] D. ClusterResourceQuota

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[ResourceQuota]]

> [!success]- Answer & Explanation
> **Correct Answer: C. ResourceQuota**
>
> - **A. HorizontalPodAutoscaler** ❌ The correct answer is `ResourceQuota`, which is used to set limits on the total resource consumption in a namespace. This option is incorrect because HorizontalPodAutoscaler automatically adjusts the number of pod replicas based on observed metrics (like CPU or memory usage) but does not enforce a hard limit on the total resources used in the namespace.
> - **B. PodDisruptionBudget** ❌ The correct answer is `ResourceQuota`, which is used to set limits on the total resource consumption in a namespace. This option is incorrect because PodDisruptionBudget is used to ensure a minimum number or percentage of pods are available during voluntary disruptions and does not control resource usage.
> - **C. ResourceQuota** ✅ This is the correct answer. ResourceQuota is used to enforce constraints on the total amount of resources that can be consumed in a namespace. To create a ResourceQuota that limits CPU to 8 cores and memory to 16GiB, you can use: `kubectl create quota my-quota --hard=cpu=8,memory=16Gi --namespace=production`. Alternatively, you can use the alias `kubectl create resourcequota`.
> - **D. ClusterResourceQuota** ❌ The correct answer is `ResourceQuota`, which is used to set limits on the total resource consumption in a namespace. This option is incorrect because ClusterResourceQuota is not a standard Kubernetes resource; it is specific to OpenShift and applies quotas at the cluster level, not per namespace. In standard Kubernetes, ResourceQuota is used for namespace-level resource limits.

### 04 - KCNA Practice Exam 4 · Question 61
## Question 61

> [!question] Q61 · K8s Fundamentals / Core Concepts
> In the Kubernetes architecture, what is the primary responsibility of the kubelet running on each worker node?
>
> - [ ] A. Schedule Pods onto available nodes based on resource requests and constraints
> - [ ] B. Maintain the cluster's distributed key-value store for configuration and state
> - [ ] C. Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs
> - [ ] D. Provide cluster-wide DNS-based service discovery for Services and Pods

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs**
>
> - **A. Schedule Pods onto available nodes based on resource requests and constraints** ❌ The correct answer is 'Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs'. This option is incorrect because scheduling Pods onto nodes is the responsibility of the kube-scheduler running in the control plane, not the kubelet on each node
> - **B. Maintain the cluster's distributed key-value store for configuration and state** ❌ The correct answer is 'Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs'. This option is incorrect because the distributed key-value store (etcd) is managed by the control plane, not by the kubelet on worker nodes
> - **C. Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs** ✅ This is the correct answer. The kubelet runs on each node, watches for PodSpecs assigned to that node from the API server, and works with the container runtime to start, stop, and monitor containers so that the actual state on the node matches the desired Pod configuration
> - **D. Provide cluster-wide DNS-based service discovery for Services and Pods** ❌ The correct answer is 'Ensure that containers for Pods assigned to the node are running and healthy according to their PodSpecs'. This option is incorrect because DNS-based service discovery is provided by components like CoreDNS, not by the kubelet

### 04 - KCNA Practice Exam 4 · Question 62
## Question 62

> [!question] Q62 · K8s Fundamentals / Core Concepts
> In Kubernetes, which entities can utilise the immutable:true attribute to ensure that their data cannot be modified after creation?
>
> - [ ] A. Pods and Deployments
> - [ ] B. ConfigMaps and Secrets
> - [ ] C. Services and Ingresses
> - [ ] D. StatefulSets and DaemonSets

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Immutable ConfigMaps and Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: B. ConfigMaps and Secrets**
>
> - **A. Pods and Deployments** ❌ The correct answer is `ConfigMaps and Secrets`. This option is incorrect because Pods and Deployments do not have an immutable attribute. While it's possible to set certain fields as immutable in a Pod or Deployment, this is not achieved through the immutable:true attribute.
> - **B. ConfigMaps and Secrets** ✅ This is the correct answer. In Kubernetes, ConfigMaps and Secrets can utilise the immutable:true attribute to ensure that their data cannot be modified after creation. When this attribute is set to true, any attempts to update the ConfigMap or Secret will result in an error.
> - **C. Services and Ingresses** ❌ The correct answer is `ConfigMaps and Secrets`. This option is incorrect because Services and Ingresses do not have an immutable attribute. While some fields in a Service or Ingress may be immutable by design (e.g., the cluster IP of a Service), this is not achieved through the immutable:true attribute.
> - **D. StatefulSets and DaemonSets** ❌ The correct answer is `ConfigMaps and Secrets`. This option is incorrect because StatefulSets and DaemonSets do not have an immutable attribute. While these controllers manage stateful applications, they do not provide a mechanism to make their data immutable using the immutable:true attribute.

### 05 - KCNA Practice Exam 5 · Question 3
## Question 3

> [!question] Q3 · K8s Fundamentals / Core Concepts
> In Kubernetes, which object is most suitable for deploying stateless applications?
>
> - [ ] A. StatefulSet
> - [ ] B. PersistentVolume
> - [ ] C. Deployment
> - [ ] D. Service

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Deployment**
>
> - **A. StatefulSet** ❌ The correct answer is `Deployment`. This option is incorrect because a StatefulSet is used to manage stateful applications, where each replica has its own identity and persistent storage. It's not suitable for deploying stateless applications.
> - **B. PersistentVolume** ❌ The correct answer is `Deployment`. This option is incorrect because a PersistentVolume (PV) is a resource that represents a piece of networked storage. While PVs can be used with Deployments, they are not the primary object used to deploy stateless applications.
> - **C. Deployment** ✅ This is the correct answer. A Deployment is an object that manages a set of replicas of a Pod, which makes it suitable for deploying stateless applications. Deployments provide features like rolling updates and self-healing, making them ideal for managing multiple instances of a stateless application.
> - **D. Service** ❌ The correct answer is `Deployment`. This option is incorrect because a Service provides a network identity and load balancing for accessing a group of Pods. While Services are often used in conjunction with Deployments, they do not manage the deployment of applications themselves.

### 05 - KCNA Practice Exam 5 · Question 7
## Question 7

> [!question] Q7 · K8s Fundamentals / Core Concepts
> In Kubernetes, which feature is crucial for managing distributed stateful applications to avoid conflicts like "split-brain" scenarios?
>
> - [ ] A. Pod Disruption Budgets
> - [ ] B. Horizontal Pod Autoscaler
> - [ ] C. Leader Election
> - [ ] D. StatefulSets

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[StatefulSet]]

> [!success]- Answer & Explanation
> **Correct Answer: D. StatefulSets**
>
> - **A. Pod Disruption Budgets** ❌ The correct answer is `StatefulSets`. This option is incorrect because Pod Disruption Budgets (PDBs) are used to manage voluntary disruptions, such as evictions due to lack of resources or node maintenance. While PDBs can help with managing stateful applications, they do not specifically address the issue of distributed state management and "split-brain" scenarios.
> - **B. Horizontal Pod Autoscaler** ❌ The correct answer is `StatefulSets`. This option is incorrect because Horizontal Pod Autoscaler (HPA) is used to automatically scale the number of replicas of a pod based on CPU utilization or other metrics. While HPA can help with managing the resources allocated to stateful applications, it does not provide any mechanism for managing distributed state.
> - **C. Leader Election** ❌ The correct answer is `StatefulSets`. This option is incorrect because Leader Election is a pattern used in distributed systems to elect a leader among multiple nodes. While leader election can be useful in certain scenarios, it is not a built-in feature of Kubernetes that specifically addresses the issue of managing distributed stateful applications.
> - **D. StatefulSets** ✅ This is the correct answer. StatefulSets are a type of controller in Kubernetes that provides guarantees about the deployment and management of stateful applications. They ensure that each replica has a unique identity and that the application can maintain its state even in the event of failures or network partitions, thus avoiding "split-brain" scenarios.

### 05 - KCNA Practice Exam 5 · Question 36
## Question 36

> [!question] Q36 · K8s Fundamentals / Core Concepts
> In Kubernetes, how are resources like Pods and Services represented when being accessed or modified through the API server?
>
> - [ ] A. Text Objects
> - [ ] B. JSON Objects
> - [ ] C. YAML Objects
> - [ ] D. REST Objects

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes REST API and Manifests]]

> [!success]- Answer & Explanation
> **Correct Answer: D. REST Objects**
>
> - **A. Text Objects** ❌ The correct answer is `REST Objects`. This option is incorrect because while Kubernetes manifests can be written in text format, the underlying objects managed by the API server are not treated as simple text - they follow a structured API object model.
> - **B. JSON Objects** ❌ The correct answer is `REST Objects`. This option is incorrect because although the data format used in transmission is often JSON, the actual resource representation is part of a RESTful architecture - making "REST Objects" the more accurate classification.
> - **C. YAML Objects** ❌ The correct answer is `REST Objects`. This option is incorrect because YAML is used for writing configuration files, not for representing the objects in communication with the Kubernetes API server. The API server handles structured resources as REST objects.
> - **D. REST Objects** ✅ This is the correct answer. Kubernetes represents its cluster resources such as Pods, Deployments, and Services as REST Objects. These objects are accessed and manipulated via standard RESTful API calls (GET, POST, PUT, DELETE), with the API server acting as the entry point for all client interactions.

### 05 - KCNA Practice Exam 5 · Question 37
## Question 37

> [!question] Q37 · K8s Fundamentals / Core Concepts
> For a scalable web application in Kubernetes that requires zero-downtime updates and automatic rollback capabilities, which controller is most appropriate?
>
> - [ ] A. Job
> - [ ] B. CronJob
> - [ ] C. ReplicaSet
> - [ ] D. Deployment

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Deployment**
>
> - **A. Job** ❌ The correct answer is `Deployment`. This option is incorrect because Job is designed for batch processes that run to completion and terminate, lacking support for long-running scalable applications, zero-downtime updates, or automatic rollbacks.
> - **B. CronJob** ❌ The correct answer is `Deployment`. This option is incorrect because CronJob is used for scheduling recurring tasks and does not provide features for continuous web applications, such as scalability, zero-downtime updates, or automatic rollbacks.
> - **C. ReplicaSet** ❌ The correct answer is `Deployment`. This option is incorrect because while ReplicaSet ensures a specified number of pod replicas are running for scalability, it does not include built-in mechanisms for zero-downtime updates or automatic rollbacks; Deployments manage ReplicaSets and add these capabilities.
> - **D. Deployment** ✅ This is the correct answer. Deployment is the most appropriate controller as it supports scalable web applications with rolling updates for zero-downtime deployments, automatic rollback to previous versions in case of failures, and declarative scaling, as per Kubernetes documentation.

### 05 - KCNA Practice Exam 5 · Question 38
## Question 38

> [!question] Q38 · K8s Fundamentals / Core Concepts
> In a Kubernetes cluster, what is the primary role of etcd?
>
> - [ ] A. To balance load across multiple nodes
> - [ ] B. To store configuration and state data for the cluster
> - [ ] C. To manage network policies for pods
> - [ ] D. To schedule and run containers on nodes

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[etcd]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To store configuration and state data for the cluster**
>
> - **A. To balance load across multiple nodes** ❌ The correct answer is `To store configuration and state data for the cluster`. This option is incorrect because load balancing across multiple nodes is not the primary role of etcd. Load balancing in a Kubernetes cluster is typically handled by the kube-proxy component, which runs on each node and helps to distribute traffic to pods.
> - **B. To store configuration and state data for the cluster** ✅ This is the correct answer. Etcd is a distributed key-value store that plays a critical role in a Kubernetes cluster. Its primary function is to store configuration and state data for the cluster, such as pod definitions, service configurations, and persistent volumes. This allows the cluster to maintain a consistent view of its state and configuration.
> - **C. To manage network policies for pods** ❌ The correct answer is `To store configuration and state data for the cluster`. This option is incorrect because managing network policies for pods is not the primary role of etcd. Network policies in a Kubernetes cluster are typically managed by the Network Policy API, which allows administrators to define rules for traffic flow between pods.
> - **D. To schedule and run containers on nodes** ❌ The correct answer is `To store configuration and state data for the cluster`. This option is incorrect because scheduling and running containers on nodes is not the primary role of etcd. Scheduling and running containers in a Kubernetes cluster is typically handled by the kube-scheduler component, which selects nodes to run pods based on factors such as resource availability and affinity.

### 05 - KCNA Practice Exam 5 · Question 39
## Question 39

> [!question] Q39 · K8s Fundamentals / Core Concepts
> What option aligns to the `traditional` workflow of a CI/CD pipeline, where "D" in CI/CD stands for Deployment?
>
> - [ ] A. Build, Testing, Release, Delivery
> - [ ] B. Testing, Build, Release, Deployment
> - [ ] C. Build, Testing, Security, Deployment
> - [ ] D. Build, Testing, Release, Deployment

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Traditional CI-CD Pipeline]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Build, Testing, Release, Deployment**
>
> - **A. Build, Testing, Release, Delivery** ❌ The correct answer is `Build, Testing, Release, Deployment`. This option is incorrect because it swaps the order of "Release" and "Delivery". In a traditional CI/CD pipeline, "Release" typically comes before "Deployment", not "Delivery".
> - **B. Testing, Build, Release, Deployment** ❌ The correct answer is `Build, Testing, Release, Deployment`. This option is incorrect because it incorrectly places "Testing" before "Build". In a traditional CI/CD pipeline, the code is first built, then tested.
> - **C. Build, Testing, Security, Deployment** ❌ The correct answer is `Build, Testing, Release, Deployment`. This option is incorrect because it introduces an extra step called "Security", which is not part of the traditional CI/CD workflow. While security is an important aspect of software development, it's not a distinct stage in the classic CI/CD pipeline.
> - **D. Build, Testing, Release, Deployment** ✅ This is the correct answer. In a traditional CI/CD pipeline, the workflow typically follows this order:
>   Build: The code is compiled and packaged into a deployable artifact.Testing: The built artifact is then tested to ensure it meets the required standards.Release: The tested artifact is prepared for deployment, which may involve creating a release candidate or packaging the artifact for distribution.Deployment: The released artifact is finally deployed to production, making it available to end-users.

### 05 - KCNA Practice Exam 5 · Question 41
## Question 41

> [!question] Q41 · K8s Fundamentals / Core Concepts
> To enforce uniform security policies across all worker nodes in a Kubernetes infrastructure, which controller guarantees that a dedicated pod is instantiated automatically on each node, even when the cluster scales horizontally?
>
> - [ ] A. DaemonSet
> - [ ] B. Job
> - [ ] C. Deployment
> - [ ] D. StatefulSet

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[DaemonSet]]

> [!success]- Answer & Explanation
> **Correct Answer: A. DaemonSet**
>
> - **A. DaemonSet** ✅ This is the correct answer. A DaemonSet ensures that a copy of a pod runs on every node in the cluster by default, automatically deploying to new nodes during horizontal scaling, which is essential for uniform security enforcement like monitoring or policy agents.
> - **B. Job** ❌ The correct answer is `DaemonSet`. This option is incorrect because a Job is designed for running a pod to completion in a finite task, such as a batch process, and does not maintain a continuous presence on every node or handle automatic scaling to new nodes.
> - **C. Deployment** ❌ The correct answer is `DaemonSet`. This option is incorrect because a Deployment manages a set of replica pods for stateless applications but does not guarantee one pod per node; pod scheduling depends on resource constraints and does not automatically adapt to new nodes during scaling.
> - **D. StatefulSet** ❌ The correct answer is `DaemonSet`. This option is incorrect because a StatefulSet is used for stateful applications requiring stable network identities and persistent storage, but it does not ensure a pod runs on every node; placement is based on scheduling rules and not automatic per-node instantiation.

### 05 - KCNA Practice Exam 5 · Question 43
## Question 43

> [!question] Q43 · K8s Fundamentals / Core Concepts
> On a Kubernetes worker node, which component ensures that containers within a Pod are running as specified?
>
> - [ ] A. kubelet
> - [ ] B. kube-controller-manager
> - [ ] C. kube-proxy
> - [ ] D. container runtime

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[kubelet]]

> [!success]- Answer & Explanation
> **Correct Answer: A. kubelet**
>
> - **A. kubelet** ✅ This is the correct answer. The kubelet is an agent that runs on each worker node and is directly responsible for ensuring that containers in a Pod are running and healthy based on the Pod specifications provided by the control plane.
> - **B. kube-controller-manager** ❌ The correct answer is `kubelet`. This option is incorrect because kube-controller-manager operates on the control plane, not worker nodes, and manages cluster-level functions like node status or replication, not the direct state of containers on nodes.
> - **C. kube-proxy** ❌ The correct answer is `kubelet`. This option is incorrect because kube-proxy handles network rules and load balancing for Pod communication, not the supervision or enforcement of container states within Pods.
> - **D. container runtime** ❌ The correct answer is `kubelet`. This option is incorrect because the container runtime (e.g., containerd or CRI-O) executes container operations, but it is the kubelet that ensures containers run as specified by coordinating with the runtime based on Kubernetes Pod definitions.

### 05 - KCNA Practice Exam 5 · Question 44
## Question 44

> [!question] Q44 · K8s Fundamentals / Core Concepts
> In Kubernetes, Pod Disruption Budgets (PDBs) were introduced to protect against voluntary disruptions. What is their primary function?
>
> - [ ] A. Allocating persistent storage to pods
> - [ ] B. Balancing load across different pods during high traffic
> - [ ] C. Maintaining a minimum number of available replicas during voluntary disruptions
> - [ ] D. Providing a mechanism for autoscaling pods based on resource usage

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Disruption Budget (PDB)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Maintaining a minimum number of available replicas during voluntary disruptions**
>
> - **A. Allocating persistent storage to pods** ❌ The correct answer is 'Maintaining a minimum number of available replicas during voluntary disruptions'. This option is incorrect because it refers to allocating persistent storage to pods, which is not the primary function of Pod Disruption Budgets (PDBs). PDBs are actually used to ensure that a certain number of replicas are always available, even in the event of voluntary disruptions such as rolling updates or scaling.
> - **B. Balancing load across different pods during high traffic** ❌ The correct answer is 'Maintaining a minimum number of available replicas during voluntary disruptions'. This option is incorrect because it refers to balancing load across different pods during high traffic, which is not the primary function of PDBs. While load balancing is an important aspect of Kubernetes, it is not directly related to the purpose of PDBs.
> - **C. Maintaining a minimum number of available replicas during voluntary disruptions** ✅ This is the correct answer. Pod Disruption Budgets (PDBs) were introduced in Kubernetes to protect against voluntary disruptions, such as rolling updates or scaling. Their primary function is to maintain a minimum number of available replicas during these disruptions, ensuring that a certain level of service availability is always maintained.
> - **D. Providing a mechanism for autoscaling pods based on resource usage** ❌ The correct answer is 'Maintaining a minimum number of available replicas during voluntary disruptions'. This option is incorrect because it refers to providing a mechanism for autoscaling pods based on resource usage, which is not the primary function of PDBs. While autoscaling is an important feature in Kubernetes, it is not directly related to the purpose of PDBs.

### 05 - KCNA Practice Exam 5 · Question 46
## Question 46

> [!question] Q46 · K8s Fundamentals / Core Concepts
> When a Kubernetes Pod remains in a non-ready state (0/1) despite running containers, which specific controller mechanism prevents it from receiving traffic?
>
> - [ ] A. Readiness Probe
> - [ ] B. Pod Disruption Budget
> - [ ] C. Topology Spread Constraints
> - [ ] D. StorageClass Provisioner

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Pod Health Probes]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Readiness Probe**
>
> - **A. Readiness Probe** ✅ This is the correct answer. The readiness probe is a Kubernetes mechanism that periodically checks if a container is ready to serve traffic; if it fails, the pod is marked as not ready (0/1) and is excluded from service endpoints, preventing traffic from being routed to it.
> - **B. Pod Disruption Budget** ❌ The correct answer is `Readiness Probe`. This option is incorrect because Pod Disruption Budget limits the number of pod disruptions during voluntary operations like node maintenance, but it does not control traffic routing based on pod readiness.
> - **C. Topology Spread Constraints** ❌ The correct answer is `Readiness Probe`. This option is incorrect because Topology Spread Constraints govern pod scheduling across failure domains to improve availability, but they do not influence whether a running pod receives traffic based on its readiness state.
> - **D. StorageClass Provisioner** ❌ The correct answer is `Readiness Probe`. This option is incorrect because StorageClass Provisioner handles dynamic provisioning of storage volumes and has no functionality related to pod readiness or traffic management.

### 05 - KCNA Practice Exam 5 · Question 48
## Question 48

> [!question] Q48 · K8s Fundamentals / Core Concepts
> Which of the following are valid restart policies for containers in Kubernetes?
>
> - [ ] A. Always, Never, Sometimes
> - [ ] B. Always, Never, OnFailure
> - [ ] C. Sometimes, Occasionally, OnFailure
> - [ ] D. OnDemand, Always, Never

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Always, Never, OnFailure**
>
> - **A. Always, Never, Sometimes** ❌ The correct answer is `Always, Never, OnFailure`. This option is incorrect because it includes `Sometimes`, which is not a valid restart policy in Kubernetes. In Kubernetes, containers can be configured to always restart, never restart, or restart on failure.
> - **B. Always, Never, OnFailure** ✅ This is the correct answer. In Kubernetes, there are three valid restart policies for containers: Always, Never, and OnFailure. The Always policy means that the container will always be restarted if it exits. The Never policy means that the container will not be restarted if it exits. The OnFailure policy means that the container will only be restarted if it exits with a non-zero status code.
> - **C. Sometimes, Occasionally, OnFailure** ❌ The correct answer is `Always, Never, OnFailure`. This option is incorrect because it includes `Sometimes` and `Occasionally`, which are not valid restart policies in Kubernetes. Additionally, it does not include `Always` or `Never`, which are both valid policies.
> - **D. OnDemand, Always, Never** ❌ The correct answer is `Always, Never, OnFailure`. This option is incorrect because it includes `OnDemand`, which is not a valid restart policy in Kubernetes. While containers can be manually restarted on demand, this is not a configured restart policy.

### 05 - KCNA Practice Exam 5 · Question 50
## Question 50

> [!question] Q50 · K8s Fundamentals / Core Concepts
> In Kubernetes, what is the smallest unit of compute that you can define and manage?
>
> - [ ] A. Cluster
> - [ ] B. Node
> - [ ] C. Pod
> - [ ] D. Service

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Pod**
>
> - **A. Cluster** ❌ The correct answer is `Pod`. This option is incorrect because a cluster is the highest level of organization in Kubernetes, comprising multiple nodes and pods. It's not the smallest unit of compute.
> - **B. Node** ❌ The correct answer is `Pod`. This option is incorrect because a node is a machine (physical or virtual) that runs one or more pods. While it's smaller than a cluster, it's still larger than a pod.
> - **C. Pod** ✅ This is the correct answer. In Kubernetes, a pod is the smallest unit of compute that you can define and manage. A pod represents a single instance of a running application, comprising one or more containers.
> - **D. Service** ❌ The correct answer is `Pod`. This option is incorrect because a service is an abstract resource that provides a network identity and load balancing for accessing one or more pods. It's not a unit of compute itself, but rather a way to access pods.

### 05 - KCNA Practice Exam 5 · Question 52
## Question 52

> [!question] Q52 · K8s Fundamentals / Core Concepts
> What is the primary purpose of an Init Container in Kubernetes?
>
> - [ ] A. To provide additional security measures for the main application container
> - [ ] B. To initialise environment variables for the main application container
> - [ ] C. To execute pre-start tasks or setup actions before the main application container starts
> - [ ] D. To manage log files generated by the main application container

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Init Container]]

> [!success]- Answer & Explanation
> **Correct Answer: C. To execute pre-start tasks or setup actions before the main application container starts**
>
> - **A. To provide additional security measures for the main application container** ❌ The correct answer is 'To execute pre-start tasks or setup actions before the main application container starts'. This option is incorrect because Init Containers are not primarily used for providing additional security measures. While they can be used to set up security-related configurations, their primary purpose is more focused on initialization and setup tasks.
> - **B. To initialise environment variables for the main application container** ❌ The correct answer is 'To execute pre-start tasks or setup actions before the main application container starts'. This option is incorrect because initializing environment variables is only one possible use case for Init Containers. They are designed to perform a broader range of tasks that need to be completed before the main application container can start successfully.
> - **C. To execute pre-start tasks or setup actions before the main application container starts** ✅ This is the correct answer. Init Containers in Kubernetes are used to execute pre-start tasks or setup actions that must be completed before the main application container starts. These tasks might include setting up environment variables, creating directories, downloading files, or any other initialization steps required by the application. By running these tasks separately and ensuring they complete successfully before starting the main container, Init Containers help ensure a reliable startup process for applications.
> - **D. To manage log files generated by the main application container** ❌ The correct answer is 'To execute pre-start tasks or setup actions before the main application container starts'. This option is incorrect because managing log files generated by the main application container is not the primary purpose of Init Containers. While an Init Container might be used to set up logging configurations, its main role is in initialization and setup rather than ongoing management tasks like log file management.

### 05 - KCNA Practice Exam 5 · Question 54
## Question 54

> [!question] Q54 · K8s Fundamentals / Core Concepts
> In Kubernetes, which field within a Deployment's specification is used to define the Pod template that will be used to create Pods?
>
> - [ ] A. spec.containers
> - [ ] B. spec.replicas
> - [ ] C. spec.template
> - [ ] D. spec.selector

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Deployment]]

> [!success]- Answer & Explanation
> **Correct Answer: C. spec.template**
>
> - **A. spec.containers** ❌ The correct answer is `spec.template`. This option is incorrect because `spec.containers` is not a valid field in a Deployment specification. Containers are defined within the Pod template under `spec.template.spec.containers`.
> - **B. spec.replicas** ❌ The correct answer is `spec.template`. This option is incorrect because `spec.replicas` specifies the number of Pod replicas to maintain, not the template for creating the Pods.
> - **C. spec.template** ✅ This is the correct answer. In Kubernetes, the `spec.template` field in a Deployment is a PodTemplateSpec that defines the Pod template used to create new Pods, including containers, labels, and other Pod-level configurations.
> - **D. spec.selector** ❌ The correct answer is `spec.template`. This option is incorrect because `spec.selector` is used to select which Pods the Deployment manages based on label matching, but it does not define the Pod template itself.

### 05 - KCNA Practice Exam 5 · Question 60
## Question 60

> [!question] Q60 · K8s Fundamentals / Core Concepts
> What does the nodeSelector field in a PodSpec use to place Pods on specific nodes in a Kubernetes cluster?
>
> - [ ] A. The CPU and memory capacity of nodes
> - [ ] B. Labels assigned to nodes
> - [ ] C. The health status of nodes
> - [ ] D. The geographic location of nodes

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Labels assigned to nodes**
>
> - **A. The CPU and memory capacity of nodes** ❌ The correct answer is `Labels assigned to nodes`. This option is incorrect because the nodeSelector field does not use CPU and memory capacity to place Pods on specific nodes. While CPU and memory capacity can be used to schedule Pods, this is done through other mechanisms such as resource requests and limits.
> - **B. Labels assigned to nodes** ✅ This is the correct answer. The nodeSelector field in a PodSpec uses labels assigned to nodes to place Pods on specific nodes in a Kubernetes cluster. By specifying a label selector in the nodeSelector field, you can ensure that a Pod is scheduled on a node with matching labels.
> - **C. The health status of nodes** ❌ The correct answer is `Labels assigned to nodes`. This option is incorrect because the nodeSelector field does not use the health status of nodes to place Pods on specific nodes. While the health status of nodes can be used to influence scheduling decisions, this is done through other mechanisms such as node conditions and taints.
> - **D. The geographic location of nodes** ❌ The correct answer is `Labels assigned to nodes`. This option is incorrect because the nodeSelector field does not use the geographic location of nodes to place Pods on specific nodes. While geographic location can be an important consideration in some deployments, this information is not used by the nodeSelector field.

### 05 - KCNA Practice Exam 5 · Question 61
## Question 61

> [!question] Q61 · K8s Fundamentals / Core Concepts
> Which Kubernetes resource management mechanism specifically restricts the cumulative memory consumption across all workloads within a designated namespace?
>
> - [ ] A. ResourceQuota
> - [ ] B. PriorityClass
> - [ ] C. NetworkPolicy
> - [ ] D. HorizontalPodAutoscaler

#kcna/k8s-fundamentals/core-concepts

> [!tip] 知识图谱关联
> [[ResourceQuota]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ResourceQuota**
>
> - **A. ResourceQuota** ✅ This is the correct answer. ResourceQuota is a Kubernetes object that enforces aggregate resource limits per namespace, including restricting the total memory usage by all pods and containers within that namespace.
> - **B. PriorityClass** ❌ The correct answer is `ResourceQuota`. This option is incorrect because PriorityClass assigns scheduling priority to pods but does not impose any restrictions on cumulative resource consumption in a namespace.
> - **C. NetworkPolicy** ❌ The correct answer is `ResourceQuota`. This option is incorrect because NetworkPolicy controls network traffic flow between pods and has no functionality for restricting memory or other resource usage.
> - **D. HorizontalPodAutoscaler** ❌ The correct answer is `ResourceQuota`. This option is incorrect because HorizontalPodAutoscaler dynamically scales pod replicas based on metrics but does not enforce namespace-level limits on cumulative memory consumption.

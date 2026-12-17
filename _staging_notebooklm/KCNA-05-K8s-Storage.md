# KCNA · K8s Storage（K8s 存储）

> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。
> 本域包含 5 张原子知识卡片、19 道真题（含全部 4 个选项的逐项解析）。

## 第一部分：原子知识卡片

### PersistentVolume and PersistentVolumeClaim

# PersistentVolume and PersistentVolumeClaim · 持久卷（PV）与持久卷声明（PVC）

> [!abstract] 一句话定义
> PersistentVolume（PV）代表集群中独立于 Pod 生命周期的持久存储资源，PersistentVolumeClaim（PVC）是 Pod 对存储的请求，二者绑定实现数据持久化与共享。

## 核心要点
- **持久化挂载方式**：为 Pod 添加持久化存储的标准方式是在 Pod `spec` 中引用 PersistentVolumeClaim（PVC）并挂载到容器；PVC 由集群中的 PersistentVolume（PV）满足，适用于数据库等跨重启保存数据的场景。
- **StorageClass 定位**：StorageClass 定义存储类别，由 PVC 引用以动态供给 PV，不能直接挂载到 Pod。
- **PV 回收策略（`persistentVolumeReclaimPolicy`）**：
  - `Retain`：手动回收策略。PVC 删除后 PV 保留，由管理员决定后续处理。
  - `Delete`：自动回收策略。PVC 删除时自动删除 PV。
  - `Recycle`：早期用于简单擦除数据的策略，现已废弃并从新版 Kubernetes 中移除。
- **跨 CronJob 数据共享**：让不同时间运行的多个 CronJob 挂载同一个 PVC（需存储后端支持相应访问模式，如 RWX），即可实现跨任务读写同一持久卷。

| 回收策略 | 行为 | 状态 |
| --- | --- | --- |
| `Retain` | PVC 删除后保留 PV，手动回收 | 手动回收策略 |
| `Delete` | PVC 删除时自动删除 PV | 自动回收策略 |
| `Recycle` | 简单擦除数据后复用 | 已废弃并移除 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **StorageClass 不能直接挂 Pod**：它只供 PVC 引用以动态供给存储；ConfigMap 仅提供配置数据，DaemonSet 用于每节点运行 Pod。
> - **Recycle 不是手动回收**：手动回收对应 `Retain`；`Reclaim` 和 `Release` 并非合法的 `reclaimPolicy` 取值。
> - **共享大文件不用 ConfigMap/Secret**：跨 CronJob 共享业务数据用同一 PVC；ConfigMap/Secret 不适合大文件共享，Job Controller 只管理生命周期不提供存储。

## 知识图谱关联
- **基础依赖**：[[Container Storage Interface (CSI)]] — CSI 驱动负责将底层存储动态供给为 PV
- **相关概念**：[[CronJob and Job]] — 多个 CronJob 可挂载同一 PVC 实现跨任务数据共享
- **易混对比**：[[Ephemeral Storage]] — Ephemeral Storage 随 Pod 删除，PV/PVC 独立保留数据

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 15|Exam 1 Q15]]：为 Pod 添加持久化存储的标准方式是在 Pod spec 中定义并挂载 PersistentVolumeClaim（PVC）。
- [[03 - KCNA Practice Exam 3#Question 15|Exam 3 Q15]]：手动回收策略（Manual Reclamation Policy）通常指 `Retain`，PVC 删除后保留 PV 由管理员处理。
- [[03 - KCNA Practice Exam 3#Question 64|Exam 3 Q64]]：让不同时间运行的多个 CronJob 挂载同一个 PVC 可实现跨任务持久数据共享。
- [[04 - KCNA Practice Exam 4#Question 24|Exam 4 Q24]]：管理和提供独立于 Pod 生命周期的持久化数据应使用 PersistentVolume（配合 PVC 使用）。

### Container Storage Interface (CSI)

# Container Storage Interface (CSI) · 容器存储接口（CSI）

> [!abstract] 一句话定义
> CSI 是由 CNCF 制定的开放标准，定义容器编排器与存储系统之间的统一接口，使存储驱动无需修改编排器核心即可跨平台接入并避免厂商锁定。

## 核心要点
- **开放标准与解耦**：CSI 由 CNCF 制定，将存储实现与容器编排器核心代码解耦；存储厂商基于开放规范开发驱动，即可在 Kubernetes、Docker Swarm、Mesos 等多种编排器上一致工作。
- **多云/混合云统一工作流**：不同云厂商和本地阵列实现 CSI 驱动后，均可通过相同的 Kubernetes 原语（StorageClass、PV、PVC）供给和管理存储卷，避免厂商锁定。
- **供给与挂载管理**：CSI 通过统一 API 接入、暴露和管理不同厂商的存储卷生命周期，无需在 K8s 内置特定厂商集成代码。
- **职责边界**：CSI 只标准化接口，不强制各后端性能一致，也不负责跨后端数据复制容灾；与容器执行接口 CRI、控制平面 TLS 通信加密及镜像仓库认证属于不同领域。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **不是内置集成或 K8s 专有**：CSI 不把存储逻辑集成进编排器核心，并非 K8s 专有，也不局限于私有驱动。
> - **不统一性能、不做容灾复制**：CSI 统一的是接口规范，不保证底层性能一致，也不会自动复制数据实现容灾，更不会用 ConfigMap 取代 PV/PVC。
> - **CSI ≠ CRI ≠ TLS**：CSI 管存储卷供给与挂载，CRI 管容器运行时，TLS/NetworkPolicy 管通信安全，镜像认证由 Secrets/运行时配置负责。

## 知识图谱关联
- **基础依赖**：[[PersistentVolume and PersistentVolumeClaim]] — 通过 CSI 驱动动态供给的存储最终呈现为 PV 供 PVC 绑定
- **相关概念**：[[Rook Storage Orchestrator]] — Rook 部署的 Ceph 等存储通过 CSI 驱动向 Kubernetes 提供卷
- **易混对比**：[[Container Runtime Interface (CRI)]] — CRI 面向容器生命周期，CSI 面向持久存储接入

## 相关题目（共 3 题）
- [[01 - KCNA Practice Exam 1#Question 11|Exam 1 Q11]]：CSI 通过开放标准解耦存储实现与编排器核心，实现跨平台兼容并避免厂商锁定。
- [[02 - KCNA Practice Exam 2#Question 19|Exam 2 Q19]]：CSI 让不同云厂商和本地阵列驱动通过统一的 StorageClass/PV/PVC 原语供给存储卷，支撑多云统一工作流。
- [[03 - KCNA Practice Exam 3#Question 13|Exam 3 Q13]]：CSI 规范的主要目的是定义容器编排器与存储系统之间的标准接口，统一接入和管理存储卷。

### Ceph Unified Storage

# Ceph Unified Storage · Ceph 统一分布式存储

> [!abstract] 一句话定义
> Ceph 是开源、高度可扩展的统一分布式存储平台，在同一系统中原生提供块存储（RBD）、文件存储（CephFS）和对象存储（RADOS Gateway）。

## 核心要点
- **统一分布式存储**：Ceph 是可高度扩展的开源分布式存储系统，“统一存储”意味着同一平台可承载块、文件、对象三种接口的存储服务，而非只提供单一协议。
- **三种原生接口**：块存储通过 RBD（RADOS Block Device）提供；文件存储通过 CephFS 提供；对象存储通过 RADOS Gateway（兼容 S3/Swift）提供。
- **模块化与云原生集成**：模块化设计支持灵活扩展和部署，常通过 Rook 在 Kubernetes 中编排部署，并经 CSI 驱动作为 PV 后端供 PVC 使用。

| 存储接口 | Ceph 组件 | 协议/特性 |
| --- | --- | --- |
| 块存储 | RBD | RADOS Block Device |
| 文件存储 | CephFS | 分布式 POSIX 文件系统 |
| 对象存储 | RADOS Gateway (RGW) | 兼容 S3 / Swift |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Rook ≠ Ceph**：Rook 是 K8s 的存储编排器，自动化部署管理 Ceph 等后端，而非存储系统本身。
> - **其他存储产品对比**：GlusterFS 主要提供文件存储；OpenEBS 聚焦 K8s 块存储，不原生支持对象与文件接口；MinIO 主要提供对象存储；HDFS 面向 Hadoop 大数据工作负载；Swift 是 OpenStack 对象存储，均不具备 Ceph 的块、文件、对象一体化能力。

## 知识图谱关联
- **基础依赖**：[[PersistentVolume and PersistentVolumeClaim]] — Ceph RBD / CephFS 可作为 K8s PV 的后端存储
- **相关概念**：[[Rook Storage Orchestrator]] — Rook 以 Operator 方式在 Kubernetes 中部署和管理 Ceph
- **易混对比**：[[Ephemeral Storage]] — Ceph 提供跨节点持久化统一存储，与 Pod 级临时存储相对

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 17|Exam 1 Q17]]：原生支持块（RBD）、对象（RGW）和文件（CephFS）接口的高度可扩展分布式存储是 Ceph。
- [[05 - KCNA Practice Exam 5#Question 2|Exam 5 Q2]]：提供块、文件、对象一体化存储的开源分布式存储平台是 Ceph。

### Ephemeral Storage

# Ephemeral Storage · 临时存储（Ephemeral Storage）

> [!abstract] 一句话定义
> Ephemeral Storage 是与 Pod 生命周期绑定的临时存储，由 Kubernetes 自动管理，适用于缓存、scratch 空间和可重建的临时文件，Pod 删除时数据随之删除。

## 核心要点
- **生命周期绑定 Pod**：Ephemeral Storage 是分配给 Pod 的临时存储，生命周期与 Pod 绑定，当 Pod 被删除时数据随之删除。
- **典型用途**：存储可轻易重建的临时文件、缓存数据或 scratch 空间，不适合保存关键持久数据。
- **自动管理与独立性**：由 Kubernetes 自动管理而非用户手动维护；每个 Pod 拥有独立的临时存储，同一节点上的多个 Pod 不会因此自动共享底层专属物理盘。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **持久存储 ≠ 临时存储**：跨 Pod 重启和删除仍保留数据、长期保存数据属于 Persistent Storage 范畴。
> - **NAS ≠ 临时存储**：多节点共享的网络附加存储（NAS）用于共享持久数据。
> - **节点物理盘 ≠ 自动共享**：节点专属物理盘不是临时存储的定义，同一节点多个 Pod 也不会自动共享底层专属物理盘。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Ephemeral Storage 的生命周期跟随 Pod
- **相关概念**：[[PersistentVolume and PersistentVolumeClaim]] — 需要跨重启和跨任务保留数据时应改用 PV/PVC
- **易混对比**：[[ConfigMap]] — ConfigMap 存非敏感配置键值对，临时存储存运行期临时文件与缓存

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 13|Exam 1 Q13]]：Ephemeral Storage 是与 Pod 生命周期绑定、Pod 重启或终止时被删除的自动管理临时存储。
- [[03 - KCNA Practice Exam 3#Question 11|Exam 3 Q11]]：Ephemeral Storage 是分配给 Pod、生命周期随 Pod 删除而结束的临时存储，适用于缓存与临时文件。

### Rook Storage Orchestrator

# Rook Storage Orchestrator · Rook 云原生存储编排器

> [!abstract] 一句话定义
> Rook 是以 Kubernetes Operator 模式运行的开源云原生存储编排器，自动化部署、扩展和管理 Ceph 等分布式存储系统的完整生命周期。

## 核心要点
- **云原生存储编排器**：Rook 是 Kubernetes 环境中广泛使用的开源云原生存储编排器（cloud-native storage orchestrator）。
- **Operator 模式**：自动化分布式存储系统（如 Ceph、EdgeFS 等）在 K8s 上的部署、引导、配置、扩缩容和生命周期管理，将存储软件转变为自管理的云原生服务，而不只是执行一次安装。
- **能力互补**：Kubernetes 提供通用容器编排和扩展机制，Rook 补充面向 Ceph 等存储系统的专业知识，并通过 CSI 向工作负载提供存储卷。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **不是可观测性/服务网格工具**：Istio 是服务网格（流量/安全/可观测），Fluentd 是日志收集器，Prometheus 是指标监控与时序数据库，均非存储编排器。
> - **不是通用 IaC/配置管理工具**：Kubernetes 是通用容器编排器；Ansible 偏配置管理和 Playbook 自动化；Terraform 偏基础设施即代码（IaC）资源供应，都不是 Ceph 云原生存储编排器。

## 知识图谱关联
- **基础依赖**：[[Ceph Unified Storage]] — Rook 最典型的应用场景是在 Kubernetes 中自动化编排 Ceph 集群
- **相关概念**：[[Container Storage Interface (CSI)]] — Rook 通过 CSI 驱动将 Ceph 卷提供给 PVC
- **易混对比**：[[Service Mesh]] — Istio 等服务网格管微服务流量与可观测性，Rook 管存储编排

## 相关题目（共 2 题）
- [[03 - KCNA Practice Exam 3#Question 9|Exam 3 Q9]]：Kubernetes 环境中广泛用于云原生存储编排的软件是 Rook。
- [[05 - KCNA Practice Exam 5#Question 4|Exam 5 Q4]]：可自动化部署和管理 Ceph 的开源云原生存储编排器是 Rook。

## 第二部分：真题与逐项解析

### 01 - KCNA Practice Exam 1 · Question 11
## Question 11

> [!question] Q11 · Container Orchestration / K8s Storage
> A software company aims to implement an open storage standard to prevent vendor lock-in and ensure uniform storage compatibility across both open source and commercial platforms. Which Container Storage Interface (CSI) benefit most directly supports these open standards objectives?
>
> - [ ] A. CSI integrates storage logic directly into each orchestrator's core, ensuring identical behavior across environments
> - [ ] B. CSI supports proprietary drivers exclusively for Kubernetes, providing greater ecosystem integration
> - [ ] C. CSI provides custom node-level plugins per storage vendor for orchestrators, streamlining cross-platform implementation
> - [ ] D. CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Container Storage Interface (CSI)]]

> [!success]- Answer & Explanation
> **Correct Answer: D. CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments**
>
> - **A. CSI integrates storage logic directly into each orchestrator's core, ensuring identical behavior across environments** ❌ The correct answer is 'CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments'. This option is incorrect because CSI does not integrate storage logic into the orchestrator's core; it uses an external, standardized interface to decouple storage from the orchestrator, avoiding core modifications and promoting vendor neutrality.
> - **B. CSI supports proprietary drivers exclusively for Kubernetes, providing greater ecosystem integration** ❌ The correct answer is 'CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments'. This option is incorrect because CSI is not exclusive to Kubernetes; it is an open standard that works with multiple container orchestrators (e.g., Kubernetes, Docker Swarm, Mesos) and supports both open source and commercial storage solutions, enabling broad compatibility.
> - **C. CSI provides custom node-level plugins per storage vendor for orchestrators, streamlining cross-platform implementation** ❌ The correct answer is 'CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments'. This option is incorrect because while CSI uses vendor-specific plugins, they adhere to open specifications, ensuring interoperability; the key benefit is the standardization, not the plugins themselves, which could imply vendor lock-in without the open interface.
> - **D. CSI allows vendors to create solutions using open specifications, allowing storage to operate consistently without core adjustments** ✅ This is the correct answer. CSI defines an open standard (developed by the Cloud Native Computing Foundation) that enables storage vendors to develop drivers compatible with any CSI-supported orchestrator, ensuring uniform storage access across diverse platforms without modifying core orchestrator code, thus preventing vendor lock-in and promoting compatibility.

### 01 - KCNA Practice Exam 1 · Question 13
## Question 13

> [!question] Q13 · Container Orchestration / K8s Storage
> What is Ephemeral Storage in the context of Kubernetes?
>
> - [ ] A. A persistent storage solution that retains data across pod restarts
> - [ ] B. A temporary storage type that is tied to the lifecycle of a Pod
> - [ ] C. A network storage system for long-term data retention
> - [ ] D. A type of volume that is manually managed by the user

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Ephemeral Storage]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A temporary storage type that is tied to the lifecycle of a Pod**
>
> - **A. A persistent storage solution that retains data across pod restarts** ❌ The correct answer is `a temporary storage type that is tied to the lifecycle of a Pod`. This option is incorrect because Ephemeral Storage in Kubernetes refers to a type of storage that is deleted when the Pod is restarted or deleted, whereas persistent storage solutions retain data across pod restarts.
> - **B. A temporary storage type that is tied to the lifecycle of a Pod** ✅ This is the correct answer. Ephemeral Storage in Kubernetes is a temporary storage type that is tied to the lifecycle of a Pod. It is used for storing data that can be lost when the Pod is restarted or deleted, such as cache data or temporary files. When the Pod is terminated, the ephemeral storage is also deleted.
> - **C. A network storage system for long-term data retention** ❌ The correct answer is `a temporary storage type that is tied to the lifecycle of a Pod`. This option is incorrect because Ephemeral Storage in Kubernetes is not designed for long-term data retention. Instead, it is used for storing temporary data that can be lost when the Pod is restarted or deleted.
> - **D. A type of volume that is manually managed by the user** ❌ The correct answer is `a temporary storage type that is tied to the lifecycle of a Pod`. This option is incorrect because Ephemeral Storage in Kubernetes is automatically managed by the Kubernetes system and is not manually managed by the user. It is a built-in feature of Kubernetes that provides a convenient way to store temporary data.

### 01 - KCNA Practice Exam 1 · Question 15
## Question 15

> [!question] Q15 · Container Orchestration / K8s Storage
> In Kubernetes, how do you add persistent storage to a Pod?
>
> - [ ] A. By defining a PersistentVolumeClaim in the Pod specification
> - [ ] B. By attaching a StorageClass directly to the Pod
> - [ ] C. By creating a ConfigMap for storage configuration
> - [ ] D. By using a DaemonSet to manage storage across Pods

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[PersistentVolume and PersistentVolumeClaim]]

> [!success]- Answer & Explanation
> **Correct Answer: A. By defining a PersistentVolumeClaim in the Pod specification**
>
> - **A. By defining a PersistentVolumeClaim in the Pod specification** ✅ This is the correct answer. In Kubernetes, you can add persistent storage to a Pod by defining a PersistentVolumeClaim (PVC) in the Pod specification. A PVC is a request for storage resources that can be fulfilled by a Persistent Volume (PV). By including a PVC in the Pod spec, you are requesting storage resources that will be provisioned and managed by Kubernetes.
> - **B. By attaching a StorageClass directly to the Pod** ❌ The correct answer is `By defining a PersistentVolumeClaim in the Pod specification`. This option is incorrect because attaching a StorageClass directly to a Pod is not a valid way to add persistent storage. A StorageClass is a resource that defines a class of storage, but it needs to be referenced by a PVC to provision storage for a Pod.
> - **C. By creating a ConfigMap for storage configuration** ❌ The correct answer is `By defining a PersistentVolumeClaim in the Pod specification`. This option is incorrect because creating a ConfigMap for storage configuration does not provide persistent storage. A ConfigMap is used to store and manage configuration data that can be consumed by Pods, but it does not provide storage resources.
> - **D. By using a DaemonSet to manage storage across Pods** ❌ The correct answer is `By defining a PersistentVolumeClaim in the Pod specification`. This option is incorrect because using a DaemonSet to manage storage across Pods is not relevant to adding persistent storage to an individual Pod. A DaemonSet is used to run a specific type of Pod on each machine in a cluster, but it does not provide storage resources.

### 01 - KCNA Practice Exam 1 · Question 17
## Question 17

> [!question] Q17 · Container Orchestration / K8s Storage
> Which of the following provides highly scalable distributed storage with support for block, object, and file interfaces?
>
> - [ ] A. Rook
> - [ ] B. GlusterFS
> - [ ] C. Ceph
> - [ ] D. OpenEBS

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Ceph Unified Storage]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Ceph**
>
> - **A. Rook** ❌ The correct answer is `Ceph`. This option is incorrect because Rook is a storage orchestrator for Kubernetes that automates the deployment and management of storage systems like Ceph, but it does not itself provide the storage interfaces; it relies on underlying storage providers.
> - **B. GlusterFS** ❌ The correct answer is `Ceph`. This option is incorrect because GlusterFS primarily provides a file storage interface and does not natively support block or object storage; additional components or integrations are required for those interfaces.
> - **C. Ceph** ✅ This is the correct answer. Ceph is a unified distributed storage system that provides block storage via RBD (RADOS Block Device), object storage via RADOS Gateway (S3/Swift compatible), and file storage via CephFS, making it highly scalable and supporting all three interfaces.
> - **D. OpenEBS** ❌ The correct answer is `Ceph`. This option is incorrect because OpenEBS is a container-attached storage solution focused on block storage for Kubernetes environments, and it does not natively support object or file interfaces.

### 02 - KCNA Practice Exam 2 · Question 19
## Question 19

> [!question] Q19 · Container Orchestration / K8s Storage
> You are designing a multi-cloud Kubernetes platform that must support provisioning volumes from different cloud providers and on-premises arrays using the same workflow. How does the Container Storage Interface (CSI) specification help achieve this goal?
>
> - [ ] A. CSI forces all storage backends to expose the same performance characteristics across clouds
> - [ ] B. CSI defines a common storage interface so different vendors' drivers can be consumed through the same Kubernetes primitives
> - [ ] C. CSI automatically replicates data between different storage backends to provide disaster recovery
> - [ ] D. CSI replaces the need for PersistentVolume and PersistentVolumeClaim resources by using ConfigMaps instead

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Container Storage Interface (CSI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. CSI defines a common storage interface so different vendors' drivers can be consumed through the same Kubernetes primitives**
>
> - **A. CSI forces all storage backends to expose the same performance characteristics across clouds** ❌ The correct answer is `CSI defines a common storage interface so different vendors` drivers can be consumed through the same Kubernetes primitives'. This option is incorrect because CSI does not enforce identical performance; it only standardizes how storage capabilities are advertised and requested
> - **B. CSI defines a common storage interface so different vendors' drivers can be consumed through the same Kubernetes primitives** ✅ This is the correct answer. CSI provides a standard API layer that storage vendors implement, allowing Kubernetes to manage volumes from different backends using the same abstractions such as StorageClass, PersistentVolume, and PersistentVolumeClaim, which is ideal for multi-cloud and hybrid environments
> - **C. CSI automatically replicates data between different storage backends to provide disaster recovery** ❌ The correct answer is `CSI defines a common storage interface so different vendors` drivers can be consumed through the same Kubernetes primitives'. This option is incorrect because CSI does not itself handle cross-backend data replication; that functionality, if provided, is implemented by the underlying storage systems or higher-level DR tooling
> - **D. CSI replaces the need for PersistentVolume and PersistentVolumeClaim resources by using ConfigMaps instead** ❌ The correct answer is `CSI defines a common storage interface so different vendors` drivers can be consumed through the same Kubernetes primitives'. This option is incorrect because CSI works alongside Kubernetes PV/PVC concepts rather than replacing them with ConfigMaps

### 02 - KCNA Practice Exam 2 · Question 21
## Question 21

> [!question] Q21 · Container Orchestration / K8s Storage
> In Kubernetes, which of these scenarios is optimally managed by a StatefulSet?
>
> - [ ] A. Processing a batch of data that runs once and then terminates
> - [ ] B. Applications requiring persistent storage and stable network identities for every pod
> - [ ] C. A stateless web application that scales horizontally
> - [ ] D. Running a logging agent on every node in the cluster

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[StatefulSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Applications requiring persistent storage and stable network identities for every pod**
>
> - **A. Processing a batch of data that runs once and then terminates** ❌ The correct answer is 'Applications requiring persistent storage and stable network identities for every pod'. This option is incorrect because StatefulSets are designed for stateful applications with persistent storage and stable identities, not for batch jobs; Kubernetes Jobs or CronJobs are the appropriate resources for one-time batch processing tasks.
> - **B. Applications requiring persistent storage and stable network identities for every pod** ✅ This is the correct answer. StatefulSets provide stable network identities (e.g., predictable pod names and hostnames) and persistent storage (via PersistentVolumeClaims) for each pod, making them optimal for stateful applications like databases that require these features.
> - **C. A stateless web application that scales horizontally** ❌ The correct answer is 'Applications requiring persistent storage and stable network identities for every pod'. This option is incorrect because stateless applications that scale horizontally are best managed by Deployments, which handle scaling, rolling updates, and replica management without the need for stable identities or persistent storage.
> - **D. Running a logging agent on every node in the cluster** ❌ The correct answer is 'Applications requiring persistent storage and stable network identities for every pod'. This option is incorrect because running a pod on every node is optimally handled by DaemonSets, which ensure one instance per node for tasks like logging agents, whereas StatefulSets are for stateful applications with ordered deployment and stable identities.

### 02 - KCNA Practice Exam 2 · Question 23
## Question 23

> [!question] Q23 · Container Orchestration / K8s Storage
> A DevOps team needs to implement namespace-level constraints for cluster resources including CPU, memory, persistent volume claims, and services in Kubernetes. Which Kubernetes API object should be applied to enforce these aggregate limits?
>
> - [ ] A. LimitRange
> - [ ] B. ResourceClass
> - [ ] C. ResourceQuota
> - [ ] D. NamespacePolicy

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[ResourceQuota]]

> [!success]- Answer & Explanation
> **Correct Answer: C. ResourceQuota**
>
> - **A. LimitRange** ❌ The correct answer is `ResourceQuota`. ResourceQuota enforces aggregate resource limits per namespace. This option is incorrect because LimitRange constrains resource allocations per pod/container within a namespace but does not enforce namespace-wide aggregate limits for resources like CPU, memory, or persistent volume claims.
> - **B. ResourceClass** ❌ The correct answer is `ResourceQuota`. ResourceQuota enforces aggregate resource limits per namespace. This option is incorrect because ResourceClass is not a standard Kubernetes API object; Kubernetes uses StorageClass for storage provisioning, but no ResourceClass exists for namespace-level resource constraints.
> - **C. ResourceQuota** ✅ This is the correct answer. ResourceQuota enforces aggregate namespace-level constraints for resources like CPU, memory, persistent volume claims, and services. You can create it using `kubectl create quota <name> --hard=cpu=1,memory=1Gi,pods=10,services=5` or the alias `kubectl create resourcequota`.
> - **D. NamespacePolicy** ❌ The correct answer is `ResourceQuota`. ResourceQuota enforces aggregate resource limits per namespace. This option is incorrect because NamespacePolicy is not a valid Kubernetes API object; namespace-level resource constraints are exclusively managed through ResourceQuota.

### 02 - KCNA Practice Exam 2 · Question 25
## Question 25

> [!question] Q25 · Container Orchestration / K8s Storage
> Which of the following is a defining characteristic of a StatefulSet in Kubernetes?
>
> - [ ] A. It ensures that a pod is restarted if it exits with an error.
> - [ ] B. It allows for scaling the number of pods up and down.
> - [ ] C. It provides each pod with a stable hostname and persistent storage.
> - [ ] D. It can schedule pods across multiple availability zones.

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[StatefulSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. It provides each pod with a stable hostname and persistent storage.**
>
> - **A. It ensures that a pod is restarted if it exits with an error.** ❌ The correct answer is `It provides each pod with a stable hostname and persistent storage`. This option is incorrect because restarting pods on failure is a feature of multiple Kubernetes controllers, such as Deployments and ReplicaSets, and is not a defining characteristic unique to StatefulSets.
> - **B. It allows for scaling the number of pods up and down.** ❌ The correct answer is `It provides each pod with a stable hostname and persistent storage`. This option is incorrect because scaling pods is a capability shared with other controllers like Deployments; the defining characteristic of StatefulSets is their management of stable identities and persistent storage during scaling operations.
> - **C. It provides each pod with a stable hostname and persistent storage.** ✅ This is the correct answer. StatefulSets are specifically designed for stateful applications, ensuring each pod has a stable, unique hostname and persistent storage that persists across pod rescheduling, as documented in the Kubernetes official documentation.
> - **D. It can schedule pods across multiple availability zones.** ❌ The correct answer is `It provides each pod with a stable hostname and persistent storage`. This option is incorrect because scheduling across availability zones is handled by cluster-wide configurations and features like pod topology spread constraints, not by StatefulSets specifically; this can also be achieved with other controllers like Deployments.

### 03 - KCNA Practice Exam 3 · Question 9
## Question 9

> [!question] Q9 · Container Orchestration / K8s Storage
> Which software is widely used in Kubernetes environments for cloud-native storage orchestration?
>
> - [ ] A. Istio
> - [ ] B. Rook
> - [ ] C. Fluentd
> - [ ] D. Prometheus

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Rook Storage Orchestrator]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Rook**
>
> - **A. Istio** ❌ The correct answer is `Rook`. This option is incorrect because Istio is a service mesh platform that provides traffic management, security, and observability features in Kubernetes environments. While it's an important tool for cloud-native applications, it's not primarily used for storage orchestration.
> - **B. Rook** ✅ This is the correct answer. Rook is a cloud-native storage orchestrator for Kubernetes that automates the deployment and management of storage systems such as Ceph, EdgeFS, and others. It provides a flexible and scalable way to manage storage resources in Kubernetes environments.
> - **C. Fluentd** ❌ The correct answer is `Rook`. This option is incorrect because Fluentd is an open-source data collector that's commonly used for log collection and aggregation in cloud-native applications. While it's an important tool for observability, it's not primarily used for storage orchestration.
> - **D. Prometheus** ❌ The correct answer is `Rook`. This option is incorrect because Prometheus is a monitoring system and time-series database that's widely used for metrics collection and alerting in Kubernetes environments. While it's an important tool for observability, it's not primarily used for storage orchestration.

### 03 - KCNA Practice Exam 3 · Question 11
## Question 11

> [!question] Q11 · Container Orchestration / K8s Storage
> In Kubernetes, what is Ephemeral Storage with respect to a Pod?
>
> - [ ] A. A type of persistent storage that retains data across pod restarts
> - [ ] B. Temporary storage assigned to a Pod, which is deleted when the Pod is removed
> - [ ] C. Network attached storage used exclusively by the Pod
> - [ ] D. A dedicated physical storage device attached to the node for Pod use

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Ephemeral Storage]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Temporary storage assigned to a Pod, which is deleted when the Pod is removed**
>
> - **A. A type of persistent storage that retains data across pod restarts** ❌ The correct answer is 'Temporary storage assigned to a Pod, which is deleted when the Pod is removed'. This option is incorrect because it describes Persistent Storage, not Ephemeral Storage. In Kubernetes, Persistent Storage retains data across pod restarts and deletions, whereas Ephemeral Storage does not.
> - **B. Temporary storage assigned to a Pod, which is deleted when the Pod is removed** ✅ This is the correct answer. Ephemeral Storage in Kubernetes refers to temporary storage assigned to a Pod that is deleted when the Pod is removed. This type of storage is suitable for storing temporary or cache data that can be easily recreated if lost.
> - **C. Network attached storage used exclusively by the Pod** ❌ The correct answer is 'Temporary storage assigned to a Pod, which is deleted when the Pod is removed'. This option is incorrect because it describes Network Attached Storage (NAS), not Ephemeral Storage. NAS is a type of storage that allows multiple nodes to access shared storage over a network, whereas Ephemeral Storage is specific to each Pod.
> - **D. A dedicated physical storage device attached to the node for Pod use** ❌ The correct answer is 'Temporary storage assigned to a Pod, which is deleted when the Pod is removed'. This option is incorrect because it describes a dedicated physical storage device attached to the node for Pod use, not Ephemeral Storage. In Kubernetes, nodes can have multiple Pods running on them, and each Pod has its own ephemeral storage.

### 03 - KCNA Practice Exam 3 · Question 13
## Question 13

> [!question] Q13 · Container Orchestration / K8s Storage
> What is the primary purpose of the Container Storage Interface (CSI) specification?
>
> - [ ] A. To define a standard interface for container runtimes like Docker and CRI-O
> - [ ] B. To provide a uniform API for container orchestrators to expose and manage storage from different vendors
> - [ ] C. To secure communication between Kubernetes control plane components
> - [ ] D. To specify image registry authentication for container platforms

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Container Storage Interface (CSI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To provide a uniform API for container orchestrators to expose and manage storage from different vendors**
>
> - **A. To define a standard interface for container runtimes like Docker and CRI-O** ❌ The correct answer is 'To provide a uniform API for container orchestrators to expose and manage storage from different vendors'. This option is incorrect because CSI is designed for storage orchestration and integration with container orchestrators, not for defining interfaces for container runtimes like Docker or CRI-O, which are responsible for container execution.
> - **B. To provide a uniform API for container orchestrators to expose and manage storage from different vendors** ✅ This is the correct answer. The Container Storage Interface (CSI) specification standardizes the interface between container orchestrators and storage systems, enabling orchestrators like Kubernetes to manage storage resources from multiple vendors through a consistent API without requiring vendor-specific integrations.
> - **C. To secure communication between Kubernetes control plane components** ❌ The correct answer is 'To provide a uniform API for container orchestrators to expose and manage storage from different vendors'. This option is incorrect because CSI focuses on storage management and provisioning, not on securing communications between Kubernetes control plane components, which is handled by mechanisms like TLS and network policies.
> - **D. To specify image registry authentication for container platforms** ❌ The correct answer is 'To provide a uniform API for container orchestrators to expose and manage storage from different vendors'. This option is incorrect because CSI deals with persistent storage volumes for containers, not image registry authentication, which is managed through container runtime configurations, secrets, and registry-specific credentials.

### 03 - KCNA Practice Exam 3 · Question 15
## Question 15

> [!question] Q15 · Container Orchestration / K8s Storage
> In the context of Persistent Volume Claims (PVCs) in Kubernetes, what is the Manual Reclamation Policy typically recognised as?
>
> - [ ] A. Retain
> - [ ] B. Recycle
> - [ ] C. Reclaim
> - [ ] D. Release

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[PersistentVolume and PersistentVolumeClaim]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Retain**
>
> - **A. Retain** ✅ This is the correct answer. The Manual Reclamation Policy in Kubernetes is typically recognized as `Retain`. When a Persistent Volume Claim (PVC) is deleted, the underlying Persistent Volume (PV) is not automatically reclaimed or deleted. Instead, it is retained and its fate is left to an administrator to decide what to do with it.
> - **B. Recycle** ❌ The correct answer is `Retain`. This option is incorrect because `Recycle` is actually a deprecated reclamation policy in Kubernetes that was used in earlier versions. It allowed for automatic deletion of the underlying Persistent Volume (PV) when a PVC was deleted, but this policy has been removed from newer versions of Kubernetes.
> - **C. Reclaim** ❌ The correct answer is `Retain`. This option is incorrect because `Reclaim` is not a valid reclamation policy in Kubernetes. While it might sound like a plausible option, it's actually the name of the process that occurs when a PVC is deleted and its underlying PV needs to be reclaimed or deleted.
> - **D. Release** ❌ The correct answer is `Retain`. This option is incorrect because `Release` is not a recognized reclamation policy in Kubernetes. It's possible that this term might be used in other contexts, but it's not relevant to the management of Persistent Volumes in Kubernetes.

### 04 - KCNA Practice Exam 4 · Question 24
## Question 24

> [!question] Q24 · Container Orchestration / K8s Storage
> When you need to manage and provide persistent data for an application running in Kubernetes, which resource should you use?
>
> - [ ] A. ConfigMap
> - [ ] B. Secret
> - [ ] C. Persistent Volume
> - [ ] D. Service Account

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[PersistentVolume and PersistentVolumeClaim]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Persistent Volume**
>
> - **A. ConfigMap** ❌ The correct answer is `Persistent Volume`. This option is incorrect because a ConfigMap is used to store and manage configuration data as key-value pairs, not persistent data. While it can be used to provide application settings or environment variables, it's not suitable for storing large amounts of data that need to be persisted across pod restarts.
> - **B. Secret** ❌ The correct answer is `Persistent Volume`. This option is incorrect because a Secret is used to store sensitive information such as passwords, API keys, or certificates. While Secrets can be mounted as files within a pod, they are not designed for storing large amounts of persistent data.
> - **C. Persistent Volume** ✅ This is the correct answer. A Persistent Volume (PV) is a resource that represents a piece of networked storage that can be provisioned and managed by Kubernetes. It provides a way to persist data across pod restarts and is suitable for applications that require access to shared storage.
> - **D. Service Account** ❌ The correct answer is `Persistent Volume`. This option is incorrect because a Service Account is used to provide an identity for a pod or deployment, allowing it to authenticate with the Kubernetes API server. While Service Accounts can be used to manage permissions and access control, they are not related to persistent data storage.

### 04 - KCNA Practice Exam 4 · Question 26
## Question 26

> [!question] Q26 · Container Orchestration / K8s Storage
> In Kubernetes, what could be a use case for combining Init Containers with Persistent Volume Claims (PVCs)?
>
> - [ ] A. To perform real-time data processing in stateful applications
> - [ ] B. To initialise a database schema before the application starts
> - [ ] C. To provide dynamic scaling for stateless applications
> - [ ] D. To manage network policies for inter-pod communication

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Init Container]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To initialise a database schema before the application starts**
>
> - **A. To perform real-time data processing in stateful applications** ❌ The correct answer is `to initialise a database schema before the application starts`. This option is incorrect because Init Containers with PVCs are not typically used for real-time data processing. Real-time data processing usually requires specialized tools and frameworks that can handle high-throughput and low-latency data streams.
> - **B. To initialise a database schema before the application starts** ✅ This is the correct answer. Combining Init Containers with Persistent Volume Claims (PVCs) can be useful when you need to perform some initialization tasks before the main application starts, such as initializing a database schema. The Init Container can run a script that sets up the database schema, and then the PVC can provide persistent storage for the database.
> - **C. To provide dynamic scaling for stateless applications** ❌ The correct answer is `to initialise a database schema before the application starts`. This option is incorrect because dynamic scaling is typically handled by other Kubernetes components, such as Horizontal Pod Autoscalers (HPAs), rather than Init Containers with PVCs. Additionally, stateless applications do not require persistent storage, so PVCs would not be necessary.
> - **D. To manage network policies for inter-pod communication** ❌ The correct answer is `to initialise a database schema before the application starts`. This option is incorrect because network policies for inter-pod communication are typically managed using Kubernetes Network Policies, rather than Init Containers with PVCs. Network Policies provide a way to control traffic flow between pods and services, but they do not involve persistent storage.

### 04 - KCNA Practice Exam 4 · Question 28
## Question 28

> [!question] Q28 · Container Orchestration / K8s Storage
> Which of the following situations would be most appropriately handled by a StatefulSet in Kubernetes?
>
> - [ ] A. An application that runs as a stateless service and scales horizontally without the need for persistent data
> - [ ] B. A service that must run on every node in the cluster, such as a logging agent
> - [ ] C. A workload needing durable storage and consistent network identifiers for each instance
> - [ ] D. A task that needs to run a single time to process a batch of data and then terminate

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[StatefulSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. A workload needing durable storage and consistent network identifiers for each instance**
>
> - **A. An application that runs as a stateless service and scales horizontally without the need for persistent data** ❌ The correct answer is 'A workload needing durable storage and consistent network identifiers for each instance'. This option is incorrect because StatefulSets are designed for stateful applications requiring persistent storage and stable identities, whereas stateless services are better suited for Deployments.
> - **B. A service that must run on every node in the cluster, such as a logging agent** ❌ The correct answer is 'A workload needing durable storage and consistent network identifiers for each instance'. This option is incorrect because running a pod on every node is the purpose of a DaemonSet, not a StatefulSet, which focuses on stateful workloads with ordered scaling.
> - **C. A workload needing durable storage and consistent network identifiers for each instance** ✅ This is the correct answer. StatefulSets provide stable network identifiers (e.g., predictable hostnames) and durable storage through PersistentVolumes, making them ideal for stateful applications like databases that require these features.
> - **D. A task that needs to run a single time to process a batch of data and then terminate** ❌ The correct answer is 'A workload needing durable storage and consistent network identifiers for each instance'. This option is incorrect because single-run batch tasks are handled by Jobs, while StatefulSets are intended for long-running, stateful services.

### 05 - KCNA Practice Exam 5 · Question 2
## Question 2

> [!question] Q2 · Container Orchestration / K8s Storage
> Which open-source storage platform offers integrated block, file, and object storage, making it a versatile choice for distributed environments?
>
> - [ ] A. MinIO
> - [ ] B. Ceph
> - [ ] C. HDFS
> - [ ] D. Swift

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Ceph Unified Storage]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Ceph**
>
> - **A. MinIO** ❌ The correct answer is `Ceph`. This option is incorrect because MinIO is an object storage platform, but it does not offer integrated block and file storage. While MinIO provides a scalable and performant object store, it lacks the versatility of Ceph in terms of supporting multiple storage protocols.
> - **B. Ceph** ✅ This is the correct answer. Ceph offers a unified storage platform that supports block, file, and object storage, making it an ideal choice for distributed environments. Its modular design allows for scalability and flexibility, enabling users to deploy Ceph in various configurations to meet their specific needs.
> - **C. HDFS** ❌ The correct answer is `Ceph`. This option is incorrect because HDFS (Hadoop Distributed File System) is a file system designed specifically for Hadoop workloads. While it provides scalable storage for big data analytics, it does not offer integrated block and object storage like Ceph.
> - **D. Swift** ❌ The correct answer is `Ceph`. This option is incorrect because Swift is an object storage platform developed by OpenStack. Although it provides a highly available and scalable object store, it lacks the versatility of Ceph in terms of supporting multiple storage protocols.

### 05 - KCNA Practice Exam 5 · Question 4
## Question 4

> [!question] Q4 · Container Orchestration / K8s Storage
> Which open-source cloud-native orchestrator can be used to automate the deployment and management of Ceph?
>
> - [ ] A. Kubernetes
> - [ ] B. Ansible
> - [ ] C. Terraform
> - [ ] D. Rook

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Rook Storage Orchestrator]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Rook**
>
> - **A. Kubernetes** ❌ The correct answer is `Rook`. This option is incorrect because Kubernetes is a general-purpose container orchestrator for applications but does not specialize in automating storage systems like Ceph; instead, it relies on operators such as Rook for that functionality.
> - **B. Ansible** ❌ The correct answer is `Rook`. This option is incorrect because Ansible is an automation tool for configuration management and deployment, not a cloud-native orchestrator; while it can deploy Ceph via playbooks, it lacks built-in integration for cloud-native environments and Kubernetes-based orchestration.
> - **C. Terraform** ❌ The correct answer is `Rook`. This option is incorrect because Terraform is an infrastructure-as-code tool for provisioning cloud resources, not for orchestrating the deployment and management of applications like Ceph; it handles infrastructure setup but not the ongoing lifecycle automation.
> - **D. Rook** ✅ This is the correct answer. Rook is an open-source cloud-native storage orchestrator specifically designed to automate the deployment, scaling, and management of Ceph within Kubernetes environments, as documented in the official Rook project.

### 05 - KCNA Practice Exam 5 · Question 6
## Question 6

> [!question] Q6 · Container Orchestration / K8s Storage
> In Kubernetes, what is the primary resource that bundles containers with shared storage and network settings to form a single deployable instance?
>
> - [ ] A. A ReplicaSet ensuring pod replication and availability
> - [ ] B. A ConfigMap storing configuration data for applications
> - [ ] C. A PersistentVolume providing durable storage to pods
> - [ ] D. A Pod managing one or more containers with common resources

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: D. A Pod managing one or more containers with common resources**
>
> - **A. A ReplicaSet ensuring pod replication and availability** ❌ The correct answer is `A pod managing one or more containers with common resources`. This option is incorrect because a ReplicaSet manages the scaling and availability of pods but does not bundle containers or provide shared storage and network settings; it operates at the pod level for replication purposes.
> - **B. A ConfigMap storing configuration data for applications** ❌ The correct answer is `A pod managing one or more containers with common resources`. This option is incorrect because a ConfigMap is used to store and provide configuration data to applications running in pods, but it does not handle the bundling of containers, shared storage, or network settings.
> - **C. A PersistentVolume providing durable storage to pods** ❌ The correct answer is `A pod managing one or more containers with common resources`. This option is incorrect because a PersistentVolume offers durable storage that can be mounted to pods, but it does not bundle containers or manage shared network settings; it is a separate storage resource.
> - **D. A Pod managing one or more containers with common resources** ✅ This is the correct answer. In Kubernetes, a pod is the smallest deployable unit that groups one or more containers, which share the same network namespace, storage volumes, and other resources, forming a single instance for deployment.

### 05 - KCNA Practice Exam 5 · Question 8
## Question 8

> [!question] Q8 · Container Orchestration / K8s Storage
> In Kubernetes, how are the container specifications in Deployments and StatefulSets similar?
>
> - [ ] A. Both require different container specifications for each replica
> - [ ] B. Both use a unique container spec for stateful and stateless applications
> - [ ] C. Both Deployments and StatefulSets use the same container spec within their pod templates
> - [ ] D. The container spec varies significantly between Deployments and StatefulSets

#kcna/container-orchestration/storage

> [!tip] 知识图谱关联
> [[StatefulSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Both Deployments and StatefulSets use the same container spec within their pod templates**
>
> - **A. Both require different container specifications for each replica** ❌ The correct answer is 'Both Deployments and StatefulSets use the same container spec within their pod templates'. This option is incorrect because neither Deployments nor StatefulSets require different container specifications for each replica. Both maintain consistent container specifications across all replicas.
> - **B. Both use a unique container spec for stateful and stateless applications** ❌ The correct answer is 'Both Deployments and StatefulSets use the same container spec within their pod templates'. This option is incorrect because the container specifications are not unique based on whether an application is stateful or stateless. The same spec is applied to all replicas, regardless of the application type.
> - **C. Both Deployments and StatefulSets use the same container spec within their pod templates** ✅ This is the correct answer. Both Deployments and StatefulSets use the same container specification within their pod templates. The key difference between these two resources is in how they manage the lifecycle and ordering of pods, but the container specification within the pod template remains consistent for all replicas in both cases.
> - **D. The container spec varies significantly between Deployments and StatefulSets** ❌ The correct answer is 'Both Deployments and StatefulSets use the same container spec within their pod templates'. This option is incorrect because the container spec does not vary significantly between Deployments and StatefulSets. While the behaviour of managing pods differs, the structure of the container specification is the same in both.

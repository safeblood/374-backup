# KCNA · Administration（运维管理）

> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。
> 本域包含 9 张原子知识卡片、25 道真题（含全部 4 个选项的逐项解析）。

## 第一部分：原子知识卡片

### ConfigMap

# ConfigMap · ConfigMap 配置字典

> [!abstract] 一句话定义
> ConfigMap 是以明文键值对存储非敏感配置数据的 Kubernetes 资源，可通过环境变量或卷挂载文件注入 Pod，实现配置与镜像代码解耦。

## 核心要点
- **非敏感配置存储**：ConfigMap 专门存储非敏感（non-sensitive）键值对配置数据，默认以未加密（plaintext）形式保存，支持配置静态数据加密的是 Secret。
- **注入 Pod 的方式**：支持通过环境变量（`env` / `envFrom`）、命令行参数或挂载卷（Volume）文件提供给容器，使配置与容器镜像/应用代码解耦。
- **与 Secret 的核心区别**：ConfigMap 存非敏感配置且默认明文；Secret 存密码、令牌、私钥等敏感值，支持在显式配置后对静态数据加密。注意 Secret 的 base64 编码不等于加密，两者的 env 和 volume 挂载方式并不互斥。
- **不适用场景**：不应用于存储密码、API 密钥、患者 ID 等敏感信息，也不能替代持久化共享存储；容器启动命令和参数由 Pod spec 的 `command`/`args` 定义。

| 对比项 | ConfigMap | Secret |
| --- | --- | --- |
| 数据类型 | 非敏感配置键值对 | 密码、令牌、私钥等敏感数据 |
| 默认存储 | 明文（plaintext） | Base64 编码（可配置静态加密） |
| 消费方式 | env / envFrom / 命令行参数 / Volume | env / Volume |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **加密与挂载误区**：把 ConfigMap 与 Secret 都视为敏感存储、认为挂载方式互斥，或把默认加密行为说反均错误。
> - **其他资源的定位**：ServiceAccount 是 Pod 访问 API 的身份，EndpointSlice 存 Service 后端网络端点，HPA 管副本扩缩容，Label 是选择用元数据，均不用于存储应用配置。
> - **不是持久存储**：持久化大量业务数据应使用 PersistentVolume 和 PersistentVolumeClaim。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — Pod 通过 env、envFrom 或 volume 挂载消费 ConfigMap
- **相关概念**：[[Kubernetes Secrets]] — Secret 用于存储敏感配置并支持加密存储
- **易混对比**：[[PersistentVolume and PersistentVolumeClaim]] — ConfigMap 管配置键值对，PV/PVC 管持久化业务数据

## 相关题目（共 5 题）
- [[01 - KCNA Practice Exam 1#Question 53|Exam 1 Q53]]：ConfigMap 的主要功能是以环境变量或卷文件形式向 Pod 提供非敏感配置数据。
- [[03 - KCNA Practice Exam 3#Question 51|Exam 3 Q51]]：用于存储非敏感键值对配置数据的 API 资源是 ConfigMap。
- [[05 - KCNA Practice Exam 5#Question 51|Exam 5 Q51]]：ConfigMap 与 Secret 的核心区别是前者存非敏感明文配置，后者存敏感数据且支持静态加密。
- [[05 - KCNA Practice Exam 5#Question 55|Exam 5 Q55]]：Pod 配置中使用 ConfigMap 的主要目的是解耦并注入非敏感配置数据。
- [[04 - KCNA Practice Exam 4#Question 55|Exam 4 Q55]]：管理未加密非敏感环境变量键值对的资源是 ConfigMap。

### kubectl Basics and Inspection

# kubectl Basics and Inspection · kubectl 基础命令与集群巡检

> [!abstract] 一句话定义
> kubectl 提供命令式快速操作（run、scale、set image）与集群巡检（top、api-resources）能力，是日常调试和运维 Kubernetes 的核心工具。

## 核心要点
- **命令式快速创建调试 Pod**：`kubectl run debug-pod --image=busybox -- sleep infinity` 一条命令直接创建临时调试 Pod，`--` 后的命令保持容器持续运行，便于后续进入容器测试网络；相比手写 YAML 再 apply 步骤最少，生产环境更推荐 Git 管理的声明式 YAML。
- **实时资源用量**：`kubectl top nodes` / `kubectl top pods` 显示节点和 Pod 的实际 CPU 与内存使用量（依赖 metrics-server），不是查看分配额度。
- **API 资源类型枚举**：`kubectl api-resources` 列出集群当前所有可用的 API 资源类型及其简称、作用域和所属 API 组；而 `kubectl get all` 仅列出当前命名空间下常见类型的资源实例。
- **手动扩缩容**：`kubectl scale deployment/<name> --replicas=<count>`（如 `kubectl scale deployment/cache --replicas=7`），由 Deployment 控制器据此创建或删除 Pod。
- **更新容器镜像**：`kubectl set image deployment/webserver nginx=nginx:mainline` 直接更新指定容器镜像并触发滚动更新，无需重建 Deployment；若用 `kubectl patch`，JSON 路径必须指向 `spec.template.spec.containers` 而非顶层 `spec.containers`。

| 操作目标 | 推荐命令 |
| --- | --- |
| 快速启动调试 Pod | `kubectl run debug-pod --image=busybox -- sleep infinity` |
| 查看实际资源用量 | `kubectl top nodes` / `kubectl top pods` |
| 列出 API 资源类型 | `kubectl api-resources` |
| 调整副本数 | `kubectl scale deployment/cache --replicas=7` |
| 更新镜像并滚动发布 | `kubectl set image deployment/webserver nginx=nginx:mainline` |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **kubectl create pod 语法错误**：`kubectl create pod <name> --image=...` 不是合法的直接创建语法；`kubectl modify`、`resize`、`update` 也不是有效命令，`--instances`、`--count`、`--pods` 不是合法参数。
> - **top 看实际用量**：不是显示顶层对象、按优先级排序或查看 requests/limits 分配额度。
> - **api-resources ≠ get all**：前者枚举 API 资源类型，后者列出当前命名空间的资源实例。
> - **rollout restart 不换镜像**：它只重启现有 Pod；patch 时漏写 `template.spec` 会导致路径错误。

## 知识图谱关联
- **基础依赖**：[[Metrics Server (metrics.k8s.io)]] — 为 `kubectl top` 提供节点与 Pod 的实时 CPU/内存数据
- **相关概念**：[[Rolling Update and Rollback]] — `kubectl set image` 修改 Pod 模板后触发 Deployment 滚动更新
- **易混对比**：[[kubectl apply]] — `kubectl apply` 使用声明式 YAML 管理资源，`run`/`scale`/`set image` 属于命令式操作

## 相关题目（共 5 题）
- [[02 - KCNA Practice Exam 2#Question 8|Exam 2 Q8]]：最快启动 busybox 调试 Pod 的方式是 `kubectl run debug-pod --image=busybox -- sleep infinity`。
- [[02 - KCNA Practice Exam 2#Question 52|Exam 2 Q52]]：`kubectl top` 的主要功能是显示节点和 Pod 的实时 CPU 与内存使用量。
- [[02 - KCNA Practice Exam 2#Question 54|Exam 2 Q54]]：列出集群中所有可用 API 资源类型（Pod、Service、Deployment 等）的命令是 `kubectl api-resources`。
- [[01 - KCNA Practice Exam 1#Question 47|Exam 1 Q47]]：将 cache Deployment 调整为 7 个实例的命令是 `kubectl scale deployment/cache --replicas=7`。
- [[03 - KCNA Practice Exam 3#Question 16|Exam 3 Q16]]：无需重建 Deployment 即可将 nginx 容器镜像更新为 nginx:mainline 的命令是 `kubectl set image deployment/webserver nginx=nginx:mainline`。

### kubectl exec

# kubectl exec · kubectl exec 容器内命令执行

> [!abstract] 一句话定义
> `kubectl exec` 在运行中的现有容器内启动并执行新进程，配合 `--` 分隔参数和 `-c` 指定容器，可进行交互式终端访问和环境变量检查。

## 核心要点
- **执行新进程**：`kubectl exec` 在运行中的现有容器内启动新命令/进程，可访问容器文件系统和网络命名空间进行排障；配合 `-it`（如 `kubectl exec -it <pod> -- /bin/sh`）开启交互式终端。
- **查看环境变量**：`kubectl exec <pod> -- env` 在默认容器内输出全部环境变量；多容器 Pod 使用 `kubectl exec <pod> -c <container> -- env` 指定目标容器。
- **`--` 分隔符**：双横线 `--` 用于明确区分 kubectl 自身选项与传递给容器内执行的命令及其参数；`env` 这类一次性命令无需 `-it`。
- **多容器日志定位**：`kubectl logs` 使用 `--container` 或 `-c` 指定读取日志的容器，例如 `kubectl logs <pod> -c <container>`。
- **与 attach 的区别**：`kubectl attach` 仅附加到容器主进程的输入输出流，不会创建新进程。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **run / apply / attach 的区别**：`kubectl run` 新建 Pod；`kubectl apply` 应用配置清单；`kubectl attach` 只能交互现有主进程，不能执行新命令。
> - **`--env` 不是 exec 的参数**：`--env` 用于 `kubectl run` 创建时设置环境变量，不能用 `kubectl exec <pod> --env` 查看环境变量。
> - **参数选择**：`-n` 指定命名空间、`-l` 按标签选 Pod、`-i` 开启标准输入，都不能代替 `-c` 指定容器；一次性命令加 `-it` 是多余的。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — exec 作用于运行中 Pod 的指定容器
- **相关概念**：[[kubectl logs]] — 排障时常配合 `-c` 查看目标容器日志
- **易混对比**：[[kubectl port-forward]] — port-forward 转发本地端口访问 Pod 网络，exec 在容器内直接执行命令

## 相关题目（共 4 题）
- [[03 - KCNA Practice Exam 3#Question 1|Exam 3 Q1]]：在现有运行中容器内执行另一个命令使用 `kubectl exec`。
- [[04 - KCNA Practice Exam 4#Question 31|Exam 4 Q31]]：查看活跃容器内环境变量的标准命令是 `kubectl exec <pod> -- env`。
- [[05 - KCNA Practice Exam 5#Question 27|Exam 5 Q27]]：`kubectl logs` 中指定 Pod 内特定容器的命令行参数是 `--container`（或 `-c`）。
- [[05 - KCNA Practice Exam 5#Question 29|Exam 5 Q29]]：列出运行中 Pod 指定容器全部环境变量的命令是 `kubectl exec <pod> -c <container> -- env`。

### Kubernetes Cluster Scalability Limits

# Kubernetes Cluster Scalability Limits · Kubernetes 集群规模上限

> [!abstract] 一句话定义
> Kubernetes 官方已验证的单集群支持规模为最多 5,000 个节点和 150,000 个 Pod，单节点默认验证上限为 110 个 Pod（含系统 Pod）。

## 核心要点
- **单集群节点上限**：官方已验证规模数据为单集群最多 **5,000** 个节点。
- **单集群 Pod 上限**：同一规模口径下，单集群最多支持 **150,000** 个 Pod。
- **单节点 Pod 上限**：官方支持并验证的单节点最大 Pod 数为 **110**（包含系统 Pod），可通过 kubelet 的 `--max-pods` 参数调整。
- **边界含义**：这些数值是官方测试和支持规模的边界，不等于任意硬件与配置下都能稳定运行的保证；超出该规模的配置不受官方测试保证。

| 规模维度 | 官方验证上限 | 关键说明 |
| --- | --- | --- |
| 单集群节点数 | 5,000 | 超出不受官方验证保证 |
| 单集群 Pod 总数 | 150,000 | 含各命名空间业务与系统 Pod |
| 单节点 Pod 数 | 110（含系统 Pod） | kubelet `--max-pods` 可调 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **数值记忆准确**：节点选项 2,000 低于已验证阈值，8,000 和 12,000 超出支持口径；Pod 选项 120,000 低于上限，180,000 和 220,000 超出官方测试规模。
> - **单节点 110 含系统 Pod**：90 低于上限；120 和 140 超出验证测试支持范围；调高 `--max-pods` 不代表官方验证保证。

## 知识图谱关联
- **基础依赖**：[[etcd]] — 集群规模上限受 etcd 存储性能与 API Server 处理能力约束
- **相关概念**：[[kubelet]] — `--max-pods` 参数控制单节点可运行的 Pod 数量
- **易混对比**：[[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]] — Cluster Autoscaler 可自动扩充节点，但仍受单集群规模上限约束

## 相关题目（共 3 题）
- [[05 - KCNA Practice Exam 5#Question 40|Exam 5 Q40]]：Kubernetes 单集群 Pod 总数的官方验证上限是 150,000。
- [[05 - KCNA Practice Exam 5#Question 42|Exam 5 Q42]]：Kubernetes 单集群支持的最大节点数是 5,000。
- [[01 - KCNA Practice Exam 1#Question 58|Exam 1 Q58]]：Kubernetes 单节点允许的最大 Pod 数（含系统 Pod）是 110。

### kubectl logs

# kubectl logs · kubectl logs 日志查看

> [!abstract] 一句话定义
> `kubectl logs` 用于读取 Pod 内容器的标准输出日志，支持 `-c` 指定容器、`-p` 查看已终止的上一次实例日志、`-f` 实时跟踪流式输出。

## 核心要点
- **指定容器**：多容器 Pod 使用 `kubectl logs <pod> -c <container>`（或 `--container <container>`）专门获取指定容器日志，例如 `kubectl logs web-app --container app-logger`；单容器 Pod 可省略，多容器 Pod 需明确指定。
- **查看已终止容器日志**：`kubectl logs <pod-name> -c <container-name> -p`（`--previous`）获取上一个已终止容器实例的日志，对诊断 `CrashLoopBackOff` 至关重要。
- **实时日志流**：`-f`（`--follow`）持续流式输出运行中 Pod 的日志，直到用户按 `Ctrl+C` 中断。
- **按标签聚合**：`-l` / `--selector` 用于按标签筛选并聚合多个 Pod 的日志。

| 参数 | 作用 |
| --- | --- |
| `-c` / `--container` | 指定多容器 Pod 中的目标容器 |
| `-p` / `--previous` | 查看上一次已终止容器实例的日志 |
| `-f` / `--follow` | 实时持续流式输出日志 |
| `-l` / `--selector` | 按标签选择多个 Pod 查看日志 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **非法命令与参数**：`kubectl get logs`、`--target`、`--pod-container`、`--component` 均不是合法命令或标志。
> - **describe 不是日志**：`kubectl describe pod` 只显示配置、状态和事件，不显示容器日志。
> - **exec 读不了死容器日志**：`kubectl exec` 只能在运行中的容器内执行命令，无法查看已终止容器日志。
> - **参数不可混淆**：`-f` 是实时跟踪，不是 `--previous` 历史日志，也不是 `-l` 多 Pod 筛选或 `-c` 容器选择。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — 日志来源于 Pod 内容器的标准输出与标准错误流
- **相关概念**：[[Pod Failure Troubleshooting]] — 结合 `-p` 与 `-c` 定位 CrashLoopBackOff 崩溃原因
- **易混对比**：[[kubectl exec]] — exec 在运行中容器内执行新命令，logs 读取容器日志流

## 相关题目（共 3 题）
- [[01 - KCNA Practice Exam 1#Question 49|Exam 1 Q49]]：查看多容器 Pod 中已终止容器日志的命令是 `kubectl logs <pod-name> -c <container-name> -p`。
- [[04 - KCNA Practice Exam 4#Question 33|Exam 4 Q33]]：`kubectl logs -f my-pod` 中 `-f` 的作用是实时持续流式输出日志直到中断。
- [[03 - KCNA Practice Exam 3#Question 36|Exam 3 Q36]]：从 web-app Pod 中仅获取 app-logger 容器日志的命令是 `kubectl logs web-app --container app-logger`。

### kubectl apply

# kubectl apply · kubectl apply 声明式配置管理

> [!abstract] 一句话定义
> `kubectl apply -f` 根据 YAML/JSON 清单声明式地创建或更新集群资源，通过记录上次应用配置的注解进行三方合并，实现声明式状态管理。

## 核心要点
- **声明式创建与更新**：`kubectl apply -f manifest.yaml` 根据清单文件创建或更新资源，资源已存在时执行更新而非报错，同样支持自定义资源（CRD）。
- **三方合并机制**：依赖 `kubectl.kubernetes.io/last-applied-configuration` 注解记录上次配置，综合本地清单、上次 apply 注解和集群当前状态进行三方合并（three-way merge）。
- **状态跟踪缺陷**：若从 manifest 中移除了某些资源后重新 apply（尤其配合 `--prune` 清理机制时），可能不再跟踪或误删集群中仍需保留的资源。
- **版本一致性**：apply 支持 CRD，且资源跟踪行为在不同 Kubernetes 版本间保持一致，并非版本随机问题。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **create 不能更新**：`kubectl create -f` 只能创建新资源，若资源已存在会直接报错。
> - **非法命令**：`kubectl set -f` 和 `kubectl init -f` 不是用于应用清单文件的合法命令。
> - **误删风险来自状态跟踪**：从清单移除对象或不当使用 `--prune` 会导致对象失联或被清理，不是版本兼容问题。

## 知识图谱关联
- **基础依赖**：[[Kubernetes REST API and Manifests]] — apply 将声明式 YAML 清单转换为对 API Server 的创建与更新请求
- **相关概念**：[[GitOps]] — GitOps 工具以声明式方式持续同步集群期望状态
- **易混对比**：[[CustomResourceDefinition (CRD)]] — kubectl apply 同样支持 CRD 自定义资源的声明式管理

## 相关题目（共 2 题）
- [[03 - KCNA Practice Exam 3#Question 34|Exam 3 Q34]]：根据 manifest.yaml 创建或更新集群资源使用 `kubectl apply -f manifest.yaml`。
- [[03 - KCNA Practice Exam 3#Question 38|Exam 3 Q38]]：kubectl apply 在资源状态跟踪上的潜在缺陷是从清单移除资源（尤其配合 --prune）后可能失联或误删仍需保留的资源。

### Kubernetes Annotations

# Kubernetes Annotations · Kubernetes 注解（Annotations）

> [!abstract] 一句话定义
> Annotations 是 Kubernetes 对象上用于存储非标识性键值元数据的机制，供外部工具或系统读取，不参与核心资源的分组与选择器匹配。

## 核心要点
- **非标识性元数据**：Annotations 专用于存储非标识性（non-identifying）key/value 元数据，如构建版本、部署信息或工具配置说明，值长度和格式比 Labels 更宽松。
- **与 Labels 的分工**：Labels 用于标识对象并支持选择器分组（如 Service 选 Pod、nodeSelector 选节点）；Annotations 供外部工具读取，不参与核心分组选择。
- **配置归属独立字段**：HPA 自定义指标、NetworkPolicy 规则和节点亲和性均通过各自独立的 API 字段配置，而不是依赖 Annotations。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Annotations ≠ Labels**：Labels 负责标识和选择器匹配，Annotations 只存非标识性元数据。
> - **功能配置不靠注解**：HPA 指标通过 `metrics` 字段与 Custom Metrics API 配置，NetworkPolicy 通过策略规则配置，节点亲和性通过 `spec.affinity` 配置，都不能当作元数据存储功能。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Labels and Selectors]] — Labels 与 Annotations 同属对象元数据，但只有 Labels 参与选择器匹配
- **相关概念**：[[Horizontal Pod Autoscaler (HPA)]] — HPA 的扩缩容指标通过 metrics 字段而非 annotations 配置
- **易混对比**：[[Node Selection and Node Affinity]] — 节点选择依赖节点 Labels 和 affinity 字段，而非 annotations

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 10|Exam 2 Q10]]：专用于存储非标识性元数据供外部工具读取的 Kubernetes 特性是 Annotations。

### Metrics Server (metrics.k8s.io)

# Metrics Server (metrics.k8s.io) · Metrics Server 与指标 API

> [!abstract] 一句话定义
> Metrics Server 通过 `metrics.k8s.io` API group 提供集群节点和 Pod 的实时 CPU、内存用量指标，是 `kubectl top` 和 HPA 默认的数据来源。

## 核心要点
- **核心职责**：Metrics Server 提供 `metrics.k8s.io` API group，用于查询集群中节点和 Pod 的 CPU、内存使用指标。
- **下游消费者**：该 API 是 `kubectl top` 命令和 Horizontal Pod Autoscaler（HPA）进行资源扩缩容决策的数据来源。
- **干扰 API group 辨析**：`stats.k8s.io` 对应 kubelet summary API 底层统计，不是集群级资源指标查询接口；`monitoring.k8s.io` 和 `resources.k8s.io` 均非标准 Kubernetes API group。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **API group 名称**：查询 CPU/内存资源指标必须可用的 API group 是 `metrics.k8s.io`。
> - **stats.k8s.io 不是集群指标 API**：它是 kubelet summary API 的底层统计路径，不能作为集群级 Metrics API 的替代品。

## 知识图谱关联
- **基础依赖**：[[kubelet]] — Metrics Server 从各节点 kubelet 采集资源使用数据
- **相关概念**：[[Horizontal Pod Autoscaler (HPA)]] — HPA 依赖 metrics.k8s.io 获取 CPU/内存利用率
- **易混对比**：[[kube-state-metrics]] — Metrics Server 采集实际资源用量，kube-state-metrics 暴露 K8s 对象状态指标

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 64|Exam 1 Q64]]：集群中查询 CPU 和内存资源指标必须可用的 API group 是 metrics.k8s.io。

### kubectl explain

# kubectl explain · kubectl explain 资源字段文档查询

> [!abstract] 一句话定义
> `kubectl explain` 显示 Kubernetes 资源及其字段的官方文档与定义，帮助用户在编写 YAML 清单时快速确认字段类型、必填项和默认值。

## 核心要点
- **主要作用**：显示 Kubernetes 资源及其字段的官方文档和字段定义（documentation and field definitions）。
- **递归查询嵌套字段**：如 `kubectl explain pod.spec.containers`、`kubectl explain deployment.spec.strategy --recursive`，便于确认字段层级、类型和默认值。
- **不查运行实例**：它不查询集群中具体运行实例的实时状态，也不用于读取日志或在容器内执行命令。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **explain ≠ describe**：`kubectl describe` 查看具体 Pod/Deployment 实例的详细状态与事件，`kubectl explain` 查看资源字段定义文档。
> - **不替代日志与 exec**：读取日志用 `kubectl logs`，在容器内执行命令用 `kubectl exec`。

## 知识图谱关联
- **基础依赖**：[[Kubernetes REST API and Manifests]] — explain 展示的就是 Kubernetes API 资源 Schema 定义
- **相关概念**：[[CustomResourceDefinition (CRD)]] — 安装 CRD 后同样可用 explain 查询自定义资源字段
- **易混对比**：[[kubectl Basics and Inspection]] — `kubectl describe` 查看运行实例状态，`explain` 查看字段定义文档

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 29|Exam 4 Q29]]：`kubectl explain` 的主要目的是显示 Kubernetes 资源及其字段的官方文档与字段定义。

## 第二部分：真题与逐项解析

### 01 - KCNA Practice Exam 1 · Question 47
## Question 47

> [!question] Q47 · K8s Fundamentals / Administration
> How would you adjust a Kubernetes Deployment named `cache` to run exactly 7 instances using kubectl?
>
> - [ ] A. `kubectl modify deployment/cache --instances=7`
> - [ ] B. `kubectl resize deployment cache --count=7`
> - [ ] C. `kubectl scale deployment/cache --replicas=7`
> - [ ] D. `kubectl update deployment/cache --pods=7`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl Basics and Inspection]]

> [!success]- Answer & Explanation
> **Correct Answer: C. `kubectl scale deployment/cache --replicas=7`**
>
> - **A. `kubectl modify deployment/cache --instances=7`** ❌ The correct answer is `kubectl scale deployment/cache --replicas=7`. This option is incorrect because `kubectl modify` is not a valid kubectl command, and `--instances` is not a recognized flag; the standard method uses `scale` with `--replicas` to adjust replica counts.
> - **B. `kubectl resize deployment cache --count=7`** ❌ The correct answer is `kubectl scale deployment/cache --replicas=7`. This option is incorrect because `kubectl resize` is not a valid kubectl command, and `--count` is not the correct flag; scaling deployments requires the `scale` command with the `--replicas` flag.
> - **C. `kubectl scale deployment/cache --replicas=7`** ✅ This is the correct answer. The `kubectl scale` command is the standard method for changing the number of replicas in a Deployment, and `--replicas` specifies the desired count, which here sets it to 7 instances.
> - **D. `kubectl update deployment/cache --pods=7`** ❌ The correct answer is `kubectl scale deployment/cache --replicas=7`. This option is incorrect because `kubectl update` is not a valid kubectl command, and `--pods` is not a recognized flag; replicas are managed using `--replicas` with the `scale` command, not by directly setting pods.

### 01 - KCNA Practice Exam 1 · Question 49
## Question 49

> [!question] Q49 · K8s Fundamentals / Administration
> Which kubectl command is used to view the logs of a terminated container in a multi-container pod in Kubernetes?
>
> - [ ] A. `kubectl logs [pod-name] -c [container-name] -p`
> - [ ] B. `kubectl describe pod [pod-name]`
> - [ ] C. `kubectl get logs [pod-name] -c [container-name]`
> - [ ] D. `kubectl exec [pod-name] -c [container-name] -- logs`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl logs]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl logs [pod-name] -c [container-name] -p`**
>
> - **A. `kubectl logs [pod-name] -c [container-name] -p`** ✅ This is the correct answer. The kubectl logs command is used to view the logs of a container in a pod. When dealing with a multi-container pod, you need to specify the container name using the -c flag. Additionally, when the container has terminated, you need to use the -p flag to tell kubectl to retrieve the logs from the previous instance of the container.
> - **B. `kubectl describe pod [pod-name]`** ❌ The correct answer is `kubectl logs [pod-name] -c [container-name] -p`. This option is incorrect because kubectl describe pod provides detailed information about a pod, including its configuration, status, and events. While it may provide some information about the containers in the pod, it does not display their logs.
> - **C. `kubectl get logs [pod-name] -c [container-name]`** ❌ The correct answer is `kubectl logs [pod-name] -c [container-name] -p`. This option is incorrect because kubectl get is used to retrieve information about resources, such as pods, services, and deployments. However, get logs is not a valid command for retrieving container logs.
> - **D. `kubectl exec [pod-name] -c [container-name] -- logs`** ❌ The correct answer is `kubectl logs [pod-name] -c [container-name] -p`. This option is incorrect because kubectl exec is used to execute commands inside a running container. While it can be used to retrieve information from a container, it is not the best way to view logs, especially when the container has terminated.

### 01 - KCNA Practice Exam 1 · Question 53
## Question 53

> [!question] Q53 · K8s Fundamentals / Administration
> What is the primary function of a ConfigMap in Kubernetes pod configuration?
>
> - [ ] A. Supplying non-sensitive settings to containers through environment variables or mounted files
> - [ ] B. Storing encrypted secrets for secure access by application containers
> - [ ] C. Directly managing network policies between pods across different nodes
> - [ ] D. Defining compute resource quotas for namespaces and clusters

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[ConfigMap]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Supplying non-sensitive settings to containers through environment variables or mounted files**
>
> - **A. Supplying non-sensitive settings to containers through environment variables or mounted files** ✅ This is the correct answer. ConfigMaps in Kubernetes are designed to provide non-sensitive configuration data to pods, which can be consumed as environment variables or as files in a volume, as documented in the Kubernetes official documentation.
> - **B. Storing encrypted secrets for secure access by application containers** ❌ The correct answer is 'Supplying non-sensitive settings to containers through environment variables or mounted files'. This option is incorrect because encrypted secrets are handled by Kubernetes Secrets, not ConfigMaps, as specified in the Kubernetes documentation.
> - **C. Directly managing network policies between pods across different nodes** ❌ The correct answer is 'Supplying non-sensitive settings to containers through environment variables or mounted files'. This option is incorrect because network policies are managed using NetworkPolicy resources, not ConfigMaps, according to Kubernetes networking documentation.
> - **D. Defining compute resource quotas for namespaces and clusters** ❌ The correct answer is 'Supplying non-sensitive settings to containers through environment variables or mounted files'. This option is incorrect because resource quotas are defined using ResourceQuota objects, not ConfigMaps, as per Kubernetes resource management documentation.

### 01 - KCNA Practice Exam 1 · Question 58
## Question 58

> [!question] Q58 · K8s Fundamentals / Administration
> What is the maximum number of pods allowed per node in Kubernetes?
>
> - [ ] A. 90
> - [ ] B. 120
> - [ ] C. 110
> - [ ] D. 140

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Scalability Limits]]

> [!success]- Answer & Explanation
> **Correct Answer: C. 110**
>
> - **A. 90** ❌ The correct answer is `110`. 90 pods per node are possible but below the official maximum.
> - **B. 120** ❌ The correct answer is `110`. 120 pods per node exceed Kubernetes' validated scaling tests.
> - **C. 110** ✅ This is the correct answer. Kubernetes supports up to 110 pods per node, including system pods.
> - **D. 140** ❌ The correct answer is `110`. 140 pods per node are beyond the supported and tested configuration.

### 01 - KCNA Practice Exam 1 · Question 64
## Question 64

> [!question] Q64 · K8s Fundamentals / Administration
> Which API group must be available in the cluster for resource metrics (CPU and memory) to be queried?
>
> - [ ] A. stats.k8s.io
> - [ ] B. monitoring.k8s.io
> - [ ] C. metrics.k8s.io
> - [ ] D. resources.k8s.io

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Metrics Server (metrics.k8s.io)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. metrics.k8s.io**
>
> - **A. stats.k8s.io** ❌ The correct answer is `metrics.k8s.io`. This API group is not used for querying CPU and memory metrics. The stats.k8s.io group relates to the kubelet's summary API, which provides lower-level statistics, but it is not exposed cluster-wide and not used by components like the Metrics Server.
> - **B. monitoring.k8s.io** ❌ The correct answer is `metrics.k8s.io`. monitoring.k8s.io is not a standard Kubernetes API group. It may appear in custom setups or third-party monitoring solutions, but it is not the required API group for querying resource metrics in standard Kubernetes environments.
> - **C. metrics.k8s.io** ✅ This is the correct answer. The metrics.k8s.io API group is provided by the Kubernetes Metrics Server. It is the standard API used to access CPU and memory usage metrics from nodes and pods within the cluster. This API is used by kubectl top and by Horizontal Pod Autoscalers.
> - **D. resources.k8s.io** ❌ The correct answer is `metrics.k8s.io`. resources.k8s.io is not a valid or recognized Kubernetes API group. There is no such group used for metrics or resource monitoring in Kubernetes.

### 02 - KCNA Practice Exam 2 · Question 8
## Question 8

> [!question] Q8 · K8s Fundamentals / Administration
> During a debugging session, you need to quickly run a temporary Pod named `debug-pod` that you can access to test network connectivity, using the `busybox` image. Which method is the QUICKEST to start this Pod?
>
> - [ ] A. Run the command: kubectl run debug-pod --image=busybox -- sleep infinity
> - [ ] B. Run the command: `kubectl create pod debug-pod --image=busybox`
> - [ ] C. Write a YAML manifest for the Pod from scratch and apply it using `kubectl apply`
> - [ ] D. Find a Pod manifest example in the Kubernetes documentation, modify it to set the name, image and command, save it to a file, and apply it

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl Basics and Inspection]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Run the command: kubectl run debug-pod --image=busybox -- sleep infinity**
>
> - **A. Run the command: kubectl run debug-pod --image=busybox -- sleep infinity** ✅ This is the correct answer. The `kubectl run` command creates the Pod imperatively in a single step without needing YAML files. It directly specifies the name, image, and command (`sleep infinity` keeps the container running), making it the fastest method.
> - **B. Run the command: `kubectl create pod debug-pod --image=busybox`** ❌ The correct answer is 'Run the command: kubectl run debug-pod --image=busybox -- sleep infinity'. This option is incorrect because `kubectl create pod` requires a YAML manifest and does not accept parameters like this. The command would fail with an error about missing resource definition, making it unusable for quick execution.
> - **C. Write a YAML manifest for the Pod from scratch and apply it using `kubectl apply`** ❌ The correct answer is 'Run the command: kubectl run debug-pod --image=busybox -- sleep infinity'. This option is incorrect because manually writing a YAML file requires multiple steps (drafting, saving, and applying), which is slower than a single imperative command. It also risks syntax errors, further delaying the process.
> - **D. Find a Pod manifest example in the Kubernetes documentation, modify it to set the name, image and command, save it to a file, and apply it** ❌ The correct answer is 'Run the command: kubectl run debug-pod --image=busybox -- sleep infinity'. This option is incorrect because searching documentation, copying examples, editing, saving, and applying involves the most steps and is the slowest method. It is impractical for a quick debugging task.

### 02 - KCNA Practice Exam 2 · Question 10
## Question 10

> [!question] Q10 · K8s Fundamentals / Administration
> When managing Kubernetes objects, which feature is exclusively designed to hold non-identifying metadata for external usage?
>
> - [ ] A. Annotations
> - [ ] B. Define custom metrics for Horizontal Pod Autoscaling
> - [ ] C. Configure network policies for ingress control
> - [ ] D. Set node affinity rules for workload distribution

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Kubernetes Annotations]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Annotations**
>
> - **A. Annotations** ✅ This is the correct answer. Annotations are key-value pairs specifically designed to store non-identifying metadata, such as build information or configuration details, for use by external tools and systems without Kubernetes interpreting them.
> - **B. Define custom metrics for Horizontal Pod Autoscaling** ❌ The correct answer is `Annotations`. This option is incorrect because defining custom metrics for Horizontal Pod Autoscaling involves specifying application-specific metrics for scaling decisions, not storing non-identifying metadata for external usage.
> - **C. Configure network policies for ingress control** ❌ The correct answer is `Annotations`. This option is incorrect because configuring network policies is focused on managing network traffic flow and security rules for pods, not on holding non-identifying metadata.
> - **D. Set node affinity rules for workload distribution** ❌ The correct answer is `Annotations`. This option is incorrect because setting node affinity rules is used to influence pod scheduling based on node attributes, not for storing metadata intended for external tools.

### 02 - KCNA Practice Exam 2 · Question 52
## Question 52

> [!question] Q52 · K8s Fundamentals / Administration
> What is the primary function of the kubectl top command in Kubernetes?
>
> - [ ] A. To display the resource usage of nodes and pods in the cluster
> - [ ] B. To show the top-level Kubernetes objects in a namespace
> - [ ] C. To rank pods based on their resource allocation
> - [ ] D. To display the highest priority pods in a cluster

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl Basics and Inspection]]

> [!success]- Answer & Explanation
> **Correct Answer: A. To display the resource usage of nodes and pods in the cluster**
>
> - **A. To display the resource usage of nodes and pods in the cluster** ✅ This is the correct answer. The kubectl top command is used to display the resource usage (CPU and memory) of nodes and pods in the Kubernetes cluster. It provides an overview of how resources are being utilized, allowing users to identify potential bottlenecks or areas for optimization.
> - **B. To show the top-level Kubernetes objects in a namespace** ❌ The correct answer is `To display the resource usage of nodes and pods in the cluster`. This option is incorrect because kubectl top does not show the top-level Kubernetes objects in a namespace. Instead, it focuses on resource utilization metrics.
> - **C. To rank pods based on their resource allocation** ❌ The correct answer is `To display the resource usage of nodes and pods in the cluster`. This option is incorrect because kubectl top does not rank pods based solely on their resource allocation. While it does provide information about resource usage, its primary function is to give an overview of resource utilization across the cluster.
> - **D. To display the highest priority pods in a cluster** ❌ The correct answer is `To display the resource usage of nodes and pods in the cluster`. This option is incorrect because kubectl top does not specifically identify or prioritize pods based on their priority. Its focus is on displaying resource usage metrics for nodes and pods, rather than ranking them by priority.

### 02 - KCNA Practice Exam 2 · Question 54
## Question 54

> [!question] Q54 · K8s Fundamentals / Administration
> Which kubectl command is used to list all the API resources, such as Pods, Services, and Deployments, available in a Kubernetes cluster?
>
> - [ ] A. `kubectl get all`
> - [ ] B. `kubectl api-resources`
> - [ ] C. `kubectl describe resources`
> - [ ] D. `kubectl list-apis`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl Basics and Inspection]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl api-resources`**
>
> - **A. `kubectl get all`** ❌ The correct answer is `kubectl api-resources`. This option is incorrect because kubectl get all is used to retrieve a list of all resources, but it does not provide information about the available API resources. Instead, it retrieves a list of all objects in the current namespace.
> - **B. `kubectl api-resources`** ✅ This is the correct answer. kubectl api-resources is used to list all the API resources, such as Pods, Services, and Deployments, available in a Kubernetes cluster. It provides a comprehensive list of all the resources that can be managed using the Kubernetes API.
> - **C. `kubectl describe resources`** ❌ The correct answer is `kubectl api-resources`. This option is incorrect because kubectl describe resources does not provide information about the available API resources. Instead, it provides detailed information about a specific resource or a set of resources.
> - **D. `kubectl list-apis`** ❌ The correct answer is `kubectl api-resources`. This option is incorrect because kubectl list-apis is not a valid command in Kubernetes. While it may seem like a plausible option, it does not exist and will result in an error if executed.

### 03 - KCNA Practice Exam 3 · Question 1
## Question 1

> [!question] Q1 · K8s Fundamentals / Administration
> In Kubernetes, which command is used to run another command within an existing container?
>
> - [ ] A. `kubectl exec`
> - [ ] B. `kubectl run`
> - [ ] C. `kubectl apply`
> - [ ] D. `kubectl attach`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl exec]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl exec`**
>
> - **A. `kubectl exec`** ✅ This is the correct answer. kubectl exec is used to execute a command within an existing container in a Kubernetes pod. It allows you to run a new process within the container, providing access to the container's file system and network.
> - **B. `kubectl run`** ❌ The correct answer is `kubectl exec`. This option is incorrect because kubectl run is used to create and start a new container or pod, not to execute a command within an existing one. kubectl run is typically used to deploy a new application or service.
> - **C. `kubectl apply`** ❌ The correct answer is `kubectl exec`. This option is incorrect because kubectl apply is used to apply a configuration file or directory of configuration files to the Kubernetes cluster. It's used to create, update, or delete resources such as deployments, services, and persistent volumes.
> - **D. `kubectl attach`** ❌ The correct answer is `kubectl exec`. This option is incorrect because kubectl attach is used to attach to a running container in a pod, allowing you to see its output and interact with it. While it does provide access to the container's output, it doesn't allow you to execute new commands within the container.

### 03 - KCNA Practice Exam 3 · Question 34
## Question 34

> [!question] Q34 · K8s Fundamentals / Administration
> Which kubectl command would you use to apply the configurations from a manifest.yaml file to create or update resources in a Kubernetes cluster?
>
> - [ ] A. `kubectl create -f manifest.yaml`
> - [ ] B. `kubectl apply -f manifest.yaml`
> - [ ] C. `kubectl set -f manifest.yaml`
> - [ ] D. `kubectl init -f manifest.yaml`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl apply]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl apply -f manifest.yaml`**
>
> - **A. `kubectl create -f manifest.yaml`** ❌ The correct answer is `kubectl apply -f manifest.yaml`. This option is incorrect because kubectl create is used to create a new resource, but it does not update existing resources. If the resource already exists, kubectl create will throw an error.
> - **B. `kubectl apply -f manifest.yaml`** ✅ This is the correct answer. kubectl apply is used to apply the configurations from a YAML or JSON file to create or update resources in a Kubernetes cluster. The -f flag specifies the file containing the configuration.
> - **C. `kubectl set -f manifest.yaml`** ❌ The correct answer is `kubectl apply -f manifest.yaml`. This option is incorrect because kubectl set is not a valid command for applying configurations from a file. kubectl set is used to set specific values on objects, such as setting an environment variable on a pod.
> - **D. `kubectl init -f manifest.yaml`** ❌ The correct answer is `kubectl apply -f manifest.yaml`. This option is incorrect because kubectl init is not a valid command for applying configurations from a file. kubectl init is not a standard Kubernetes command and does not have any relation to applying configurations.

### 03 - KCNA Practice Exam 3 · Question 36
## Question 36

> [!question] Q36 · K8s Fundamentals / Administration
> In a multi-container Pod named `web-app` with containers `nginx` and `app-logger`, which kubectl command retrieves logs exclusively from the `app-logger` container?
>
> - [ ] A. `kubectl logs web-app --target app-logger`
> - [ ] B. `kubectl logs web-app --container app-logger`
> - [ ] C. `kubectl logs web-app --pod-container nginx`
> - [ ] D. `kubectl logs web-app --component app-logger`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl logs]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl logs web-app --container app-logger`**
>
> - **A. `kubectl logs web-app --target app-logger`** ❌ The correct answer is `kubectl logs web-app --container app-logger`. This option is incorrect because kubectl logs does not support a --target flag. The official Kubernetes documentation specifies --container (or -c) as the valid flag to select a container in multi-container Pods.
> - **B. `kubectl logs web-app --container app-logger`** ✅ This is the correct answer. According to Kubernetes documentation, the --container flag (or its short form -c) explicitly specifies the container name when retrieving logs from a multi-container Pod. This command will exclusively show logs from the `app-logger` container.
> - **C. `kubectl logs web-app --pod-container nginx`** ❌ The correct answer is `kubectl logs web-app --container app-logger`. This option is incorrect because kubectl logs does not recognize a --pod-container flag. Additionally, it incorrectly references the `nginx` container instead of `app-logger`. The valid flag is --container as per Kubernetes documentation.
> - **D. `kubectl logs web-app --component app-logger`** ❌ The correct answer is `kubectl logs web-app --container app-logger`. This option is incorrect because kubectl logs does not support a --component flag. Kubernetes documentation confirms that --container (or -c) is the only valid flag for container selection in log retrieval commands.

### 03 - KCNA Practice Exam 3 · Question 38
## Question 38

> [!question] Q38 · K8s Fundamentals / Administration
> When using kubectl apply in Kubernetes, what is a potential drawback related to tracking the state of resources?
>
> - [ ] A. kubectl apply always ensures perfect tracking, so no drawbacks are associated
> - [ ] B. If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources
> - [ ] C. kubectl apply tracks resources accurately, but it doesn't work with custom resource definitions (CRDs)
> - [ ] D. The tracking behavior of kubectl apply depends on the Kubernetes version and cannot be relied upon

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl apply]]

> [!success]- Answer & Explanation
> **Correct Answer: B. If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources**
>
> - **A. kubectl apply always ensures perfect tracking, so no drawbacks are associated** ❌ The correct answer is 'If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources'. This is incorrect because kubectl apply does not guarantee perfect tracking of resources. Specifically, when a resource is removed from a manifest, kubectl apply may assume it is no longer needed and may delete it from the cluster.
> - **B. If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources** ✅ This is the correct answer. If you remove resources from the applied manifest and reapply it, kubectl apply may interpret the missing resources as no longer necessary and will delete them from the cluster. This behavior is particularly important in situations where a manifest was pruned or modified without intending to delete resources from the cluster.
> - **C. kubectl apply tracks resources accurately, but it doesn't work with custom resource definitions (CRDs)** ❌ The correct answer is 'If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources'. While kubectl apply does work with Custom Resource Definitions (CRDs), this option incorrectly suggests that kubectl apply is incompatible with CRDs. The real issue is with resources being removed from manifests, not with CRDs.
> - **D. The tracking behavior of kubectl apply depends on the Kubernetes version and cannot be relied upon** ❌ The correct answer is 'If you remove resources from the applied manifest, kubectl apply may not track them and can inadvertently delete those resources'. The tracking behavior of kubectl apply is consistent across Kubernetes versions, and the issue here is not related to the Kubernetes version but rather how the command handles resource deletions when removed from a manifest.

### 03 - KCNA Practice Exam 3 · Question 51
## Question 51

> [!question] Q51 · K8s Fundamentals / Administration
> In Kubernetes, which API resource is designed for storing non-sensitive key-value configuration data?
>
> - [ ] A. ConfigMap
> - [ ] B. PersistentVolume
> - [ ] C. Label
> - [ ] D. Secret

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[ConfigMap]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ConfigMap**
>
> - **A. ConfigMap** ✅ This is the correct answer. ConfigMap is a Kubernetes API resource explicitly designed to store non-sensitive configuration data as key-value pairs, enabling decoupling of configuration from application code, as documented in the official Kubernetes documentation.
> - **B. PersistentVolume** ❌ The correct answer is `ConfigMap`. This option is incorrect because PersistentVolume is an API resource for managing persistent storage volumes in the cluster, not for storing key-value configuration data, per Kubernetes documentation.
> - **C. Label** ❌ The correct answer is `ConfigMap`. This option is incorrect because Label is a metadata key-value pair used for identifying and selecting Kubernetes objects, not a standalone API resource for storing configuration data, as defined in Kubernetes documentation.
> - **D. Secret** ❌ The correct answer is `ConfigMap`. This option is incorrect because Secret is an API resource intended for storing sensitive information like passwords or tokens, whereas the question specifies non-sensitive data, according to Kubernetes documentation.

### 04 - KCNA Practice Exam 4 · Question 3
## Question 3

> [!question] Q3 · K8s Fundamentals / Administration
> When troubleshooting update failures for a Deployment called `api-service`, which command reveals all historical versions and their change triggers?
>
> - [ ] A. `kubectl rollout history deployment/api-service`
> - [ ] B. `kubectl get events --field-selector involvedObject.kind=Deployment`
> - [ ] C. `kubectl describe deployment api-service --show-revisions`
> - [ ] D. `kubectl version deployment/api-service --details`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Rolling Update and Rollback]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl rollout history deployment/api-service`**
>
> - **A. `kubectl rollout history deployment/api-service`** ✅ This is the correct answer. The command displays all rollout revisions of the Deployment, including the change-cause annotation (set via --record) which captures the trigger command for each update.
> - **B. `kubectl get events --field-selector involvedObject.kind=Deployment`** ❌ The correct answer is `kubectl rollout history deployment/api-service`. This option is incorrect because it shows real-time cluster events related to Deployments, not historical versions or change triggers. Events lack revision history and recorded change causes.
> - **C. `kubectl describe deployment api-service --show-revisions`** ❌ The correct answer is `kubectl rollout history deployment/api-service`. This option is incorrect because the --show-revisions flag does not exist for kubectl describe. The describe command shows current configuration and recent events, not historical versions or change triggers.
> - **D. `kubectl version deployment/api-service --details`** ❌ The correct answer is `kubectl rollout history deployment/api-service`. This option is incorrect because kubectl version displays Kubernetes client/server versions, not Deployment history. It does not accept resource names like `deployment/api-service` as arguments.

### 04 - KCNA Practice Exam 4 · Question 29
## Question 29

> [!question] Q29 · K8s Fundamentals / Administration
> What is the primary purpose of the kubectl explain command in Kubernetes?
>
> - [ ] A. To display detailed information about a specific pod or deployment
> - [ ] B. To retrieve logs from containers within a pod
> - [ ] C. To show documentation and field definitions for Kubernetes resources
> - [ ] D. To execute commands within a container in a pod

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl explain]]

> [!success]- Answer & Explanation
> **Correct Answer: C. To show documentation and field definitions for Kubernetes resources**
>
> - **A. To display detailed information about a specific pod or deployment** ❌ The correct answer is `To show documentation and field definitions for Kubernetes resources`. This option is incorrect because kubectl explain does not display detailed information about a specific pod or deployment. Instead, it provides documentation and field definitions for Kubernetes resources.
> - **B. To retrieve logs from containers within a pod** ❌ The correct answer is `To show documentation and field definitions for Kubernetes resources`. This option is incorrect because kubectl logs is used to retrieve logs from containers within a pod, not kubectl explain.
> - **C. To show documentation and field definitions for Kubernetes resources** ✅ This is the correct answer. The primary purpose of the kubectl explain command in Kubernetes is to show documentation and field definitions for Kubernetes resources. It provides detailed information about the fields and options available for a specific resource, such as pods, deployments, or services.
> - **D. To execute commands within a container in a pod** ❌ The correct answer is `To show documentation and field definitions for Kubernetes resources`. This option is incorrect because kubectl exec is used to execute commands within a container in a pod, not kubectl explain.

### 04 - KCNA Practice Exam 4 · Question 31
## Question 31

> [!question] Q31 · K8s Fundamentals / Administration
> When you need to examine the environment variables within an active container in a Kubernetes pod, which kubectl exec command should be employed?
>
> - [ ] A. `kubectl exec -it <pod> env`
> - [ ] B. `kubectl exec <pod> -- env`
> - [ ] C. `kubectl exec <pod> --env`
> - [ ] D. `kubectl exec <pod> -- printenv`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl exec]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl exec <pod> -- env`**
>
> - **A. `kubectl exec -it <pod> env`** ❌ The correct answer is `kubectl exec <pod> -- env`. This option is incorrect because it includes the `-it` flags, which are unnecessary for running the `env` command and are typically used for interactive sessions.
> - **B. `kubectl exec <pod> -- env`** ✅ This is the correct answer. The command `kubectl exec <pod> -- env` runs the `env` command in the specified pod, which prints all environment variables, and the `--` separator ensures that `env` is passed correctly as the command to execute.
> - **C. `kubectl exec <pod> --env`** ❌ The correct answer is `kubectl exec <pod> -- env`. This option is incorrect because `--env` is not a valid flag for `kubectl exec`; it may be confused with other commands like `kubectl run` where `--env` sets environment variables.
> - **D. `kubectl exec <pod> -- printenv`** ❌ The correct answer is `kubectl exec <pod> -- env`. This option is incorrect because while `printenv` can also print environment variables, `env` is the standard and more universally available command for this purpose, and the question implies the use of `env` as per common Kubernetes practice.

### 04 - KCNA Practice Exam 4 · Question 33
## Question 33

> [!question] Q33 · K8s Fundamentals / Administration
> A developer runs the command `kubectl logs -f my-pod` to view logs from a running pod. What is the effect of the `-f` option in this command?
>
> - [ ] A. It displays the logs from the previous instance of the container (if the container has restarted)
> - [ ] B. It aggregates and displays logs from all pods that have the same labels as the pod `my-pod`
> - [ ] C. It streams the log output continuously until the user interrupts the command
> - [ ] D. It specifies the container within the pod named `my-pod` to retrieve logs from

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl logs]]

> [!success]- Answer & Explanation
> **Correct Answer: C. It streams the log output continuously until the user interrupts the command**
>
> - **A. It displays the logs from the previous instance of the container (if the container has restarted)** ❌ The correct answer is 'It streams the log output continuously until the user interrupts the command'. This option is incorrect because the `-f` flag is for following current logs in real-time, not retrieving logs from previous container instances. To access logs from a previous instance, the `--previous` or `-p` flag must be used.
> - **B. It aggregates and displays logs from all pods that have the same labels as the pod `my-pod`** ❌ The correct answer is 'It streams the log output continuously until the user interrupts the command'. This option is incorrect because the `-f` flag does not aggregate logs from multiple pods. To retrieve logs from pods with matching labels, a selector such as `-l` or `--selector` is required.
> - **C. It streams the log output continuously until the user interrupts the command** ✅ This is the correct answer. The `-f` option, short for `--follow`, enables real-time streaming of logs from the specified pod, continuously outputting new log entries as they are generated until the user interrupts the command (e.g., by pressing Ctrl+C).
> - **D. It specifies the container within the pod named `my-pod` to retrieve logs from** ❌ The correct answer is 'It streams the log output continuously until the user interrupts the command'. This option is incorrect because the `-f` flag is not used to specify a container. To target a specific container within a pod, the `-c` or `--container` option must be used.

### 04 - KCNA Practice Exam 4 · Question 55
## Question 55

> [!question] Q55 · K8s Fundamentals / Administration
> For managing non-sensitive environment variables in Kubernetes, which resource provides key-value pairs without encryption?
>
> - [ ] A. ConfigMap
> - [ ] B. ServiceAccount
> - [ ] C. EndpointSlice
> - [ ] D. HorizontalPodAutoscaler

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[ConfigMap]]

> [!success]- Answer & Explanation
> **Correct Answer: A. ConfigMap**
>
> - **A. ConfigMap** ✅ This is the correct answer. A ConfigMap is the standard Kubernetes resource for storing non-sensitive configuration data as key-value pairs. ConfigMaps can be consumed by pods as environment variables, command-line arguments, or configuration files mounted as volumes, and their data is stored in plaintext without encryption.
> - **B. ServiceAccount** ❌ The correct answer is `ConfigMap`. This option is incorrect because a ServiceAccount provides an identity for processes running in a pod to interact with the Kubernetes API. It is used for authentication and authorisation, not for storing or managing application configuration data.
> - **C. EndpointSlice** ❌ The correct answer is `ConfigMap`. This option is incorrect because an EndpointSlice is a networking resource that stores information about the network endpoints (IP addresses and ports) backing a Kubernetes Service. It is not designed for storing application configuration or environment variables.
> - **D. HorizontalPodAutoscaler** ❌ The correct answer is `ConfigMap`. This option is incorrect because a HorizontalPodAutoscaler (HPA) automatically scales the number of pod replicas based on observed metrics such as CPU or memory utilisation. It is a scaling resource and has no capability for storing or providing configuration data to applications.

### 05 - KCNA Practice Exam 5 · Question 27
## Question 27

> [!question] Q27 · K8s Fundamentals / Administration
> When using kubectl logs, which command-line flag is used to specify a particular container inside a pod?
>
> - [ ] A. --namespace or -n
> - [ ] B. --stdin or -i
> - [ ] C. --container or -c
> - [ ] D. --selector or -l

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl exec]]

> [!success]- Answer & Explanation
> **Correct Answer: C. --container or -c**
>
> - **A. --namespace or -n** ❌ The correct answer is `--container or -c`. This option is incorrect because --namespace or -n is used to specify the Kubernetes namespace for the pod, not to select a container within a pod.
> - **B. --stdin or -i** ❌ The correct answer is `--container or -c`. This option is incorrect because --stdin or -i is used for interactive commands like kubectl exec to attach standard input, and it is not a valid or relevant flag for kubectl logs, which retrieves log output without interaction.
> - **C. --container or -c** ✅ This is the correct answer. The --container or -c flag is explicitly used in kubectl logs to specify the name of a particular container within a pod, as documented in the Kubernetes official kubectl reference.
> - **D. --selector or -l** ❌ The correct answer is `--container or -c`. This option is incorrect because --selector or -l is used to select pods based on label queries, not to specify a container inside an individual pod.

### 05 - KCNA Practice Exam 5 · Question 29
## Question 29

> [!question] Q29 · K8s Fundamentals / Administration
> For troubleshooting a Kubernetes application, which kubectl exec command accurately lists all environment variables in a specific container of a running pod?
>
> - [ ] A. `kubectl exec <pod> -c <container> -- env`
> - [ ] B. `kubectl exec <pod> --env -c <container>`
> - [ ] C. `kubectl exec <pod> -- /bin/sh -c 'printenv'`
> - [ ] D. `kubectl exec <pod> -- cat /proc/self/environ`

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[kubectl exec]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl exec <pod> -c <container> -- env`**
>
> - **A. `kubectl exec <pod> -c <container> -- env`** ✅ This is the correct answer. The command uses the `-c` flag to specify the container and runs the `env` command, which is a standard Unix utility that prints all environment variables in a readable format, as documented in Kubernetes and Linux man pages.
> - **B. `kubectl exec <pod> --env -c <container>`** ❌ The correct answer is `kubectl exec <pod> -c <container> -- env`. This option is incorrect because `--env` is not a valid flag for kubectl exec; the kubectl documentation states that environment variables are set using `--env` in kubectl run or create commands, not in exec, and the correct syntax for exec requires the command to follow `--`.
> - **C. `kubectl exec <pod> -- /bin/sh -c 'printenv'`** ❌ The correct answer is `kubectl exec <pod> -c <container> -- env`. This option is incorrect because it omits the `-c <container>` flag to specify the container, which is required for targeting a specific container in a pod. Additionally, it depends on `/bin/sh` being available, which may not exist in minimal container images, and `printenv` is not guaranteed to be present in all environments.
> - **D. `kubectl exec <pod> -- cat /proc/self/environ`** ❌ The correct answer is `kubectl exec <pod> -c <container> -- env`. This option is incorrect because it lacks the `-c <container>` flag to specify the container, and `/proc/self/environ` outputs environment variables in a null-delimited format, which is not human-readable and may require additional processing. It also assumes the proc filesystem is mounted, which is not always the case in secured containers.

### 05 - KCNA Practice Exam 5 · Question 31
## Question 31

> [!question] Q31 · K8s Fundamentals / Administration
> You run the command kubectl get pods -l app=web in a Kubernetes cluster. What does this command illustrate about the relationship between labels and selectors?
>
> - [ ] A. The command creates a new label app=web on all existing pods
> - [ ] B. The -l flag applies a label selector that filters pods based on their labels
> - [ ] C. The -l flag edits pod labels so that all pods match app=web
> - [ ] D. The command shows that labels can only be used with pods and not with other resource types

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: B. The -l flag applies a label selector that filters pods based on their labels**
>
> - **A. The command creates a new label app=web on all existing pods** ❌ The correct answer is 'The -l flag applies a label selector that filters pods based on their labels'. This option is incorrect because kubectl get with -l does not modify or create labels; it only reads and filters based on existing labels
> - **B. The -l flag applies a label selector that filters pods based on their labels** ✅ This is the correct answer. The -l app=web portion is a label selector that tells kubectl to list only those pods whose labels include the key-value pair app=web, demonstrating how selectors query objects using their labels
> - **C. The -l flag edits pod labels so that all pods match app=web** ❌ The correct answer is 'The -l flag applies a label selector that filters pods based on their labels'. This option is incorrect because the -l flag does not edit labels; label changes are done with other commands like kubectl label
> - **D. The command shows that labels can only be used with pods and not with other resource types** ❌ The correct answer is 'The -l flag applies a label selector that filters pods based on their labels'. This option is incorrect because label selectors can be used with many Kubernetes resource types (such as pods, services, deployments), not just pods

### 05 - KCNA Practice Exam 5 · Question 40
## Question 40

> [!question] Q40 · K8s Fundamentals / Administration
> What is the upper limit for total pods in a Kubernetes cluster?
>
> - [ ] A. 120,000
> - [ ] B. 180,000
> - [ ] C. 150,000
> - [ ] D. 220,000

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Scalability Limits]]

> [!success]- Answer & Explanation
> **Correct Answer: C. 150,000**
>
> - **A. 120,000** ❌ The correct answer is `150,000`. 120,000 pods are under the supported capacity for Kubernetes clusters.
> - **B. 180,000** ❌ The correct answer is `150,000`. 180,000 pods go beyond Kubernetes' officially tested scale.
> - **C. 150,000** ✅ This is the correct answer. Kubernetes supports up to 150,000 pods in a cluster, balancing stability and performance.
> - **D. 220,000** ❌ The correct answer is `150,000`. 220,000 pods would exceed Kubernetes' tested scalability limits.

### 05 - KCNA Practice Exam 5 · Question 42
## Question 42

> [!question] Q42 · K8s Fundamentals / Administration
> What is the maximum number of nodes supported in a Kubernetes cluster?
>
> - [ ] A. 2,000
> - [ ] B. 5,000
> - [ ] C. 8,000
> - [ ] D. 12,000

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[Kubernetes Cluster Scalability Limits]]

> [!success]- Answer & Explanation
> **Correct Answer: B. 5,000**
>
> - **A. 2,000** ❌ The correct answer is `5,000`. 2,000 nodes are well below the official scalability threshold.
> - **B. 5,000** ✅ This is the correct answer. Kubernetes officially supports up to 5,000 nodes per cluster, according to scalability testing.
> - **C. 8,000** ❌ The correct answer is `5,000`. While some clusters may run with 8,000 nodes, this is beyond the validated scalability limit.
> - **D. 12,000** ❌ The correct answer is `5,000`. 12,000 nodes exceed the supported node count for Kubernetes clusters.

### 05 - KCNA Practice Exam 5 · Question 55
## Question 55

> [!question] Q55 · K8s Fundamentals / Administration
> Within Kubernetes pod configuration, what is the principal purpose of utilizing a ConfigMap?
>
> - [ ] A. Delivering non-confidential configuration data to containers via environment variables or volume mounts
> - [ ] B. Managing sensitive credentials like API keys and database passwords
> - [ ] C. Defining the command and arguments executed when the container starts
> - [ ] D. Allocating persistent storage volumes for data preservation

#kcna/k8s-fundamentals/administration

> [!tip] 知识图谱关联
> [[ConfigMap]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Delivering non-confidential configuration data to containers via environment variables or volume mounts**
>
> - **A. Delivering non-confidential configuration data to containers via environment variables or volume mounts** ✅ This is the correct answer. ConfigMaps in Kubernetes are specifically designed to store and provide non-sensitive configuration data to containers, which can be accessed through environment variables or mounted as files in volumes, as documented in the Kubernetes official documentation.
> - **B. Managing sensitive credentials like API keys and database passwords** ❌ The correct answer is 'Delivering non-confidential configuration data to containers via environment variables or volume mounts'. This option is incorrect because ConfigMaps are not meant for sensitive data; Kubernetes uses Secrets for securely managing credentials such as API keys and passwords, as stated in the Kubernetes documentation.
> - **C. Defining the command and arguments executed when the container starts** ❌ The correct answer is 'Delivering non-confidential configuration data to containers via environment variables or volume mounts'. This option is incorrect because the command and arguments for a container are defined directly in the pod specification using the `command` and `args` fields, not through ConfigMaps, per Kubernetes best practices.
> - **D. Allocating persistent storage volumes for data preservation** ❌ The correct answer is 'Delivering non-confidential configuration data to containers via environment variables or volume mounts'. This option is incorrect because allocating persistent storage is handled by PersistentVolumes and PersistentVolumeClaims in Kubernetes, not ConfigMaps, as specified in the official Kubernetes storage documentation.

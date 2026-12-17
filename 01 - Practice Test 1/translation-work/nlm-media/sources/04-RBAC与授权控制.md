# KCSA 04 RBAC与授权控制（RBAC & Authorization）

> 来源：KCSA Practice Test 中文题库。本材料聚焦 **RBAC与授权控制** 知识域，共 20 道相关题目。

## 一、核心知识点

`Role` / `ClusterRole` / `RoleBinding` / `ClusterRoleBinding` 组合与权限并集评估、Node Authorizer 与 `NodeRestriction` 准入控制器、特权组 `system:masters` 绕过 RBAC 与取证难题、`imagePullSecrets` 最小权限

## 二、题库真题与解析

### 001-Q16（multiple-choice）

**题目**：哪个准入控制器确保 kubelet 只能访问与其特定节点上运行的 Pod 关联的 Secret 和 ConfigMap？

- a. PodSecurity
- b. NodeRestriction（Node Authorizer，节点授权器）
- c. AlwaysPullImages
- d. LimitRanger

**正确答案**：b

**选项解析**：
- a: 该控制器在命名空间级别强制执行特定的安全标准（Privileged、Baseline 或 Restricted）。它确保 Pod 不使用禁止的功能（如主机网络或 root 权限），但不管理 kubelet 特定的数据访问。
- b: 这是正确答案。它限制 kubelet 访问或修改对象的能力，确保其只能检索与当前调度到其自身节点上的 Pod 明确绑定的 Secret 和 ConfigMap。
- c: 该控制器会修改每个新建 Pod，将 ImagePullPolicy 设置为 Always。它强制 kubelet 每次都重新认证并从镜像仓库拉取容器镜像，防止使用可能未经授权的本地缓存镜像。
- d: 该控制器管理命名空间内的资源约束，自动为 Pod 分配默认的 CPU/内存 requests 和 limits，并确保其处于为该特定命名空间定义的最小和最大边界内。

**知识点详解**：NodeRestriction 准入控制器是一项关键的安全特性，实现了最小权限原则。通过将 kubelet 的访问权限限制为其正在运行的 Pod 所需的资源（如 Secret），它防止了单个被攻破的节点被用来窃取整个集群的敏感数据。

---

### 001-Q27（multiple-choice）

**题目**：有一个名为 "tmp-access" 的 ClusterRole
如果用户在 "dev" 命名空间中有一个关联到该 ClusterRole 的 RoleBinding，同时还有一个针对同一 ClusterRole 的 ClusterRoleBinding，该用户拥有哪些权限？

- a. 仅 "dev" 中的权限。
- b. "dev" 命名空间中的权限，以及定义的集群范围权限。
- c. ClusterRoleBinding 被忽略。
- d. 系统抛出错误。

**正确答案**：b

**选项解析**：
- a: RoleBinding 将权限限制在命名空间内，但不会覆盖其他绑定。如果还存在 ClusterRoleBinding，其权限仍然适用。
- b: Kubernetes 通过检查是否有任何策略允许该操作来评估 RBAC。RoleBinding 授予 "dev" 命名空间内的访问权限，而 ClusterRoleBinding 授予所有命名空间（包括 "dev"）和集群级资源的访问权限，结果是两者的并集。
- c: Kubernetes 绝不会因为存在另一个绑定而忽略有效的绑定。这两个对象由授权器独立处理；ClusterRoleBinding 实际上是两者中更强大的一个，因为它覆盖整个集群。
- d: 在 Kubernetes 中创建重叠或冗余的权限是完全合法的。API Server 会接受这两个对象而不会冲突，不过从管理角度来看，再保留本地的 RoleBinding，而 ClusterRoleBinding 已经覆盖了该命名空间，从管理角度看属于冗余。

**知识点详解**：Kubernetes 授权器使用或（OR）逻辑（累加式），而不是限制性逻辑。当用户尝试执行某项操作时，系统会问：“是否有任何绑定允许此操作？”
"dev" 中的 RoleBinding：仅在用户于 dev 命名空间内操作时，授予 ClusterRole 中定义的权限。
ClusterRoleBinding：在集群的每个命名空间以及集群级资源（如 Node 或 PersistentVolume）上授予用户相同的权限。
由于 ClusterRoleBinding 是全局的，用户实际上拥有集群范围的访问权限。"dev" 命名空间中的 RoleBinding 变得冗余但仍处于活动状态。这是将用户从本地团队角色过渡为更广泛管理员角色时的常见场景。

---

### 001-Q30（multiple-choice）

**题目**：一位安全工程师正在审计集群，以确保如果某个特定节点被攻破，攻击者无法访问其他节点上 Pod 所属的 Secret。
节点授权器（Node Authorizer）如何处理对 Secret 和 ConfigMap 的访问？

- a. 授予 kubelet 对 kube-system 命名空间中所有 Secret 的全局读取权限。
- b. 只要拥有 system:node ClusterRole，kubelet 就可以读取任何 Secret。
- c. 只有当 Secret 和 ConfigMap 挂载到当前已调度并运行在该 kubelet 所在节点上的 Pod 时，kubelet 才能读取它们。
- d. kubelet 无法读取 Secret；必须仅通过环境变量经 API Server 传递。

**正确答案**：c

**选项解析**：
- a: 授予对 kube-system 命名空间的全局访问权限将是一个巨大的安全漏洞。如果某个节点被攻破，攻击者就能窃取整个集群的管理员令牌和敏感凭据。
- b: 虽然 kubelet 属于 system:nodes 组，但节点授权器是一种位于 RBAC 之上的特殊授权模式。它特意忽略宽泛的权限，并基于节点身份强制进行“按需知密”检查。
- c: 这是节点授权器逻辑的核心。它执行基于图的检查，确保 kubelet（通过 system:node: 凭据标识）只能访问当前调度到该特定节点上的 Pod 明确需要的 Secret、ConfigMap 和卷。
- d: 这在技术上是不正确的。kubelet 必须能够从 API Server 读取 Secret 数据，以便拉取 imagePullSecrets 或将 Secret 卷挂载到其管理的容器文件系统中。

**知识点详解**：节点授权器（Node Authorizer）（通常与 NodeRestriction 准入控制器配对使用）旨在限制节点被攻破的“爆炸半径”。通过验证节点与其托管 Pod 之间的关系，Kubernetes 确保被攻破的 kubelet 无法进入 API Server 下载本属于运行在另一台服务器上 Pod 的 Secret。
这在基础设施层面强制执行了最小权限原则。

---

### 001-Q40（multiple-choice）

**题目**：你明确删除了 "dev" 命名空间中的一个 RoleBinding，以撤销用户的 edit 访问权限。然而，用户在该命名空间中仍能立即创建和删除 Pod。 
最可能的原因是什么？

- a. 需要重启 API Server。
- b. 用户绑定到了授予相同权限的 ClusterRoleBinding。
- c. 用户正在使用缓存的令牌。
- d. RBAC 已禁用。

**正确答案**：b

**选项解析**：
- a: Kubernetes RBAC 是动态且实时的。对 Role 或 Binding 的更改会立即生效，无需重启控制平面。
- b: RBAC 权限是累加式的。如果用户通过 ClusterRoleBinding 被授予权限，他们将在所有命名空间中拥有这些权限。删除命名空间特定的 RoleBinding 不会覆盖更广泛的集群级访问权限。
- c: 虽然认证令牌验证身份，但授权（RBAC）会针对每一个 API 请求对照数据库进行检查。不存在删除后仍持续存在的长期权限规则缓存。
- d: 虽然有可能，但在你正在积极管理 Binding 的标准设置中不太可能。

**知识点详解**：Kubernetes 使用累加式权限模型（仅允许，Allow-only），没有“拒绝”规则。
逻辑：Total Access = (Permissions from RoleBindings) + (Permissions from ClusterRoleBindings)
RoleBinding：在特定命名空间内授予权限。
ClusterRoleBinding：在整个集群范围（所有命名空间）内授予权限。

---

### 002-Q11（multiple-choice）

**题目**：要授予特定用户仅在“development”命名空间中查看日志的权限，你会使用哪项功能？

- a. 使用 view ClusterRole 的 ClusterRoleBinding。
- b. 降低 Linux 权能（capability）。
- c. 阻止访问其他命名空间的 NetworkPolicy。
- d. 在“development”命名空间内使用 view Role 的 RoleBinding。

**正确答案**：d

**选项解析**：
- a: 错误。ClusterRoleBinding 是全局资源。如果使用 ClusterRoleBinding 将用户绑定到 view 角色，他们将在整个集群的每个命名空间中获得 view 访问权限。这违反了最小权限原则。
- b: 错误。Linux 权能控制容器内运行进程的权限。它们与通过 Kubernetes API 进行交互的人类用户的 RBAC 权限无关。
- c: 错误。NetworkPolicy 控制 Pod 之间的网络流量（IP 和端口）。它们不管理用户对 Kubernetes API 的访问或通过 kubectl 查看日志的能力。
- d: 正确。RoleBinding 是命名空间级资源。通过在 'development' 命名空间内创建 RoleBinding，并将其关联到该用户和 view Role，你可以将其权限严格限制在该特定命名空间内。他们无法查看 'production' 或 'kube-system' 中的资源。

**知识点详解**：RBAC 的作用域至关重要；应始终使用 RoleBinding 进行命名空间特定的访问控制，仅将 ClusterRoleBinding 用于集群级资源（如 Node），以严格限制用户范围。

---

### 002-Q18（multiple-choice）

**题目**：Kubernetes 集群中节点授权器（Node Authorizer）的主要安全目标是什么？

- a. 授权人类用户访问节点指标。
- b. 自动批准所有证书签名请求（CSR）。
- c. 加密 API Server 与 etcd 之间的通信。
- d. 限制 kubelet 仅读取其特定节点所需的资源。

**正确答案**：d

**选项解析**：
- a: 人类用户通常通过 RBAC（基于角色的访问控制）进行授权。节点授权器是一种专门的授权模式，专门用于管理 kubelet（节点代理）的权限，而不是人类管理员或开发人员的权限。
- b: CSR 批准由 Certificate Subject Restriction 或专用控制器处理。自动批准所有 CSR 实际上会构成重大安全风险。
- c: 这由 TLS（传输层安全）处理，属于集群网络安全配置的一部分，而不是授权层。
- d: 这是主要目的。它通过确保 kubelet 只能访问当前调度到该特定节点上的 Pod 所需的 Secret、ConfigMap 和 PersistentVolume，来实施最小权限原则。这限制了单个节点被攻陷时的“爆炸半径”。

**知识点详解**：节点授权器（Node Authorizer）是一个内置的授权模块，专门处理来自 kubelet 的请求。它的主要目标是隔离。没有它，每个节点的 kubelet 可能拥有对整个集群敏感数据的广泛访问权限。通过将 kubelet 的“视野”限制为其自身调度的 Pod，节点授权器可以防止攻陷了某个节点的攻击者轻易窃取基础设施其他部分的凭据。

---

### 002-Q25（multiple-choice）

**题目**：管理员不小心将用户分配到了 system:masters 组。 
为什么这被认为是高优先级的安全风险？

- a. 它是服务账户的动态组。
- b. 它是所有工作节点的组。
- c. 它是一个硬编码的组，会绕过所有 RBAC 检查（超级管理员）。
- d. 它是只读用户的组

**正确答案**：c

**选项解析**：
- a: 服务账户通常属于 system:serviceaccounts 或基于特定命名空间的组
- b: 工作节点通常属于 system:nodes 组并使用节点授权器。对节点使用 system:masters 会违反最小权限原则
- c: system:masters 组硬编码在 Kubernetes API Server 源代码中。该组中的用户默认是“超级管理员”；API Server 完全绕过针对他们的 RBAC 授权器，这意味着无法通过 RBAC 策略撤销他们的权力
- d: 对于只读访问，你通常会使用 view ClusterRole。system:masters 提供对集群中所有内容的完全“读-写-删除”访问权限。

**知识点详解**：理解 system:masters 对 CKS 和 KCSA 至关重要，因为它代表了一种绕过标准安全审计/限制的“后门”：
硬编码的权力：与其他组不同，你不会找到授予 system:masters 权力的“ClusterRoleBinding”。它内置于 API Server 的逻辑中。
风险：如果攻击者获得了带有 O=system:masters（组织）的证书，他们就拥有完全控制权。你无法使用拒绝规则“阻止”他们，因为 Kubernetes RBAC 纯粹是累加式的。
最佳实践：切勿将此组用于日常操作或集成第三方工具（如 CI/CD 运行器）。相反，应创建具有特定权限的自定义 ClusterRole。

---

### 002-Q44（multiple-choice）

**题目**：平台工程师希望在多个命名空间中重用一组通用权限，而不必每次都重新定义它们。
他们考虑使用 ClusterRole 和 RoleBinding 进行绑定。这是否允许？授予的权限范围是什么？

- a. 允许，并且授予集群范围的权限。
- b. 允许，但仅授予该特定命名空间内的权限。
- c. 不允许，它必须引用 Role。
- d. 不允许，因为它们属于不同的 API 版本。

**正确答案**：b

**选项解析**：
- a: 仅当 ClusterRole 通过 ClusterRoleBinding 绑定时，才会授予集群范围的权限。
无论引用的角色类型如何，RoleBinding 始终将权限范围限制在一个命名空间内。
- b: RoleBinding 既可以引用 Role，也可以引用 ClusterRole。
当 ClusterRole 通过 RoleBinding 绑定时，其规则仅在 RoleBinding 所在的命名空间内适用。
这是安全重用标准化权限集的常见模式。
- c: Kubernetes 明确允许 RoleBinding 引用 ClusterRole。
此选项反映了关于 RBAC 作用域的常见误解。
- d: Role、ClusterRole、RoleBinding 和 ClusterRoleBinding 都属于同一个 RBAC API 组（rbac.authorization.k8s.io/v1）。
API 版本控制在这里不是限制因素。

---

### 003-Q11（multiple-choice）

**题目**：在节点授权器（Node Authorizer）模型下，kubelet 在什么情况下被允许读取特定的 Secret？

- a. 当该 Secret 位于 kube-system 命名空间时。
- b. 当该 kubelet 拥有 cluster-admin 角色时。
- c. 当调度到该 kubelet 所在节点的 Pod 引用了该 Secret 时。
- d. kubelet 默认对所有 Secret 拥有全局读取权限。

**正确答案**：c

**选项解析**：
- a: 命名空间的位置并不会自动授予 kubelet 访问权限。如果真是这样，任何被攻破的节点都可以窃取存储在 kube-system 中的关键全局凭证（如 cluster-admin 的 ServiceAccount 令牌）。
- b: 虽然从技术上讲，你可以使用 RBAC 为 kubelet 分配 cluster-admin 角色，但这违背了 Kubernetes 安全的每一项原则。节点授权器专门用于以基于身份的严格限制取代这种宽泛的权限。
- c: 节点授权器采用“基于图”的方法。它会检查 API，查看发起请求的 Node 与所请求的 Secret 之间是否存在直接关系。只有当分配给该节点的某个 Pod 确实需要该 Secret 才能运行时，才会建立这种关系。
- d: 在旧版 Kubernetes（1.7 之前）中，kubelet 拥有非常宽泛的访问权限。然而，在现代集群中，默认禁用该权限，以防止单个被攻破的节点获取整个集群的敏感数据。

**知识点详解**：节点授权器（Node Authorizer）对基础设施代理实施“按需知密”策略。它确保 kubelet 的权限严格绑定到其当前的工作负载。如果节点 A 正在运行 Pod X，它就能读取 Secret X；如果节点 B 未运行 Pod X，它就会被阻止读取 Secret X。该机制是防范 Kubernetes 集群内横向移动的最关键防御措施之一。

---

### 003-Q13（multiple-choice）

**题目**：在 Kubernetes 集群中，两个不同的 Pod 被调度到同一个工作节点上。两个 Pod 中都包含一个监听 8080 端口的容器。为什么这两个容器之间没有端口冲突？

- a. Kubernetes 在节点上使用虚拟负载均衡器，将外部端口映射到内部容器。
- b. 每个 Pod 都被分配一个唯一的网络命名空间，拥有自己的私有 IP 地址和端口范围。
- c. 容器运行时会自动为第二个 Pod 递增端口号以避免冲突。
- d. kube-proxy 服务会拦截所有流量，并根据容器 ID 进行路由。

**正确答案**：b

**选项解析**：
- a: 虽然 Service 提供负载均衡，但单个节点底层的端口隔离是由内核级命名空间提供的，而不是节点本地的负载均衡器。
- b: 正确。每个 Pod 都有自己隔离的网络协议栈，这意味着它拥有专用的 loopback 接口和 IP 地址，允许多个 Pod 使用相同的端口而互不干扰。
- c: Kubernetes 和容器运行时不会修改应用程序的监听端口；它们依靠网络隔离来区分端口。
- d: kube-proxy 负责集群范围内 Service（ClusterIP）的路由，但端口本身的隔离是由 Linux 内核的网络命名空间处理的。

**知识点详解**：每个 Pod 都被赋予自己的网络命名空间（Network Namespace/netns）。可以把命名空间看作网络协议栈的一个“逻辑分区”。在这个分区内，Pod 拥有：
自己的IP 地址。
自己的路由表。
自己的端口范围（0–65535）。
由于 Pod A 和 Pod B 位于不同的命名空间，它们各自看到一套全新的端口。Pod A 的 8080 端口绑定到 10.0.0.1:8080，而 Pod B 的 8080 端口绑定到 10.0.0.2:8080。没有重叠，也就没有冲突。

---

### 003-Q24（multiple-choice）

**题目**：哪项控制确保 kubelet 只能访问调度到其所在节点上的 Pod 的 Secret？

- a. 具有 admin 权限的 ClusterRoleBinding 和 ClusterRole
- b. MutatingWebhookConfiguration。
- c. 加密配置（Encryption Configuration）
- d. 节点授权器（Node Authorizer）

**正确答案**：d

**选项解析**：
- a: 为 kubelet 分配通用的 ClusterRole（如 edit 或 admin）将是严重的安全违规。无论资源位于哪个节点，这都会授予 kubelet 访问整个集群资源的权限。这违背了最小权限原则，而节点授权器专门用于将权限范围限定在节点的本地工作负载内。
- b: Mutating Webhook 用于拦截和修改发往 API Server 的请求（例如注入 Sidecar 或设置默认值）。它们属于准入阶段，发生在认证和授权之后。它们不用于定义 kubelet 本身的权限范围。
- c: 
- d: 节点授权器是一种特殊的授权模式，基于 system:nodes 组向 kubelet 授予权限。NodeRestriction 准入插件对其进行了补充，强制规定 kubelet 只能修改自己的 Node 对象，并且关键的是，只能读取当前在该特定节点上运行的 Pod 实际引用的 Secret 或 ConfigMap。

**知识点详解**：在安全的 Kubernetes 集群中，如果某个特定节点被攻破（例如攻击者获得了工作节点的 root 权限），我们希望限制“爆炸半径”。
如果没有 NodeRestriction，被攻破的 kubelet 凭证或许能够从 API Server 请求任何 Secret。通过启用节点授权器和 NodeRestriction 插件，API Server 会检查 Pod 与节点之间的关系图。它本质上是在问：“你是节点 A 的 kubelet。你正在请求 Secret X。节点 A 上是否有使用 Secret X 的 Pod？如果有，允许；如果没有，拒绝。”
这防止了被攻破的节点窃取其他节点上工作负载所属的 Secret。

---

### 003-Q29（multiple-choice）

**题目**：哪项 Kubernetes 特性允许你将敏感工作负载隔离在特定硬件上，以满足合规要求（例如 PCI-DSS）？

- a. PodDisruptionBudget。
- b. ServiceAccount 令牌卷投影。
- c. Horizontal Pod Autoscaler。
- d. 污点与容忍（Taints and Tolerations）结合节点亲和性（Node Affinity）。

**正确答案**：d

**选项解析**：
- a: PodDisruptionBudget（PDB）旨在节点升级等自愿中断期间确保可用性。它们防止过多 Pod 同时下线，但没有机制控制这些 Pod 调度到哪里。
- b: ServiceAccount 令牌卷投影是一项用于管理认证凭证的安全特性。它提高了令牌挂载到 Pod 中的安全性，但与调度或硬件隔离无关。
- c: Horizontal Pod Autoscaler（HPA）根据 CPU 或内存利用率自动调整 Pod 副本数量。它关注的是容量扩缩容，而不是放置策略。
- d: 污点（Taints）允许节点“排斥”任何未明确容忍该污点的 Pod，确保通用工作负载无法运行在敏感硬件上。节点亲和性（Node Affinity）允许 Pod 根据标签“吸引”到特定节点。将两者结合可确保敏感的 PCI-DSS 工作负载仅运行在指定节点上。

---

### 003-Q4（multiple-choice）

**题目**：某运维团队考虑在运行的生产容器内使用底层调试工具来排查意外行为。

为什么在这种场景下运行 strace 被普遍认为存在安全风险？

- a. 由于系统调用跟踪会使运行时不堪重负，它会立即终止应用程序。
- b. 它依赖于 ptrace 权能，而该权能可能被滥用于观察或操纵其他正在运行的进程。
- c. 它会产生过多的调试输出，迅速耗尽节点上的磁盘空间。
- d. 它会强制容器接入特殊的调试网络，从而扰乱正常的流量。

**正确答案**：b

**选项解析**：
- a: 虽然 strace 会增加性能开销，但它本身并不会导致应用程序崩溃。仅凭性能影响并不是主要的安全顾虑。
- b: strace 需要 ptrace，这是一种强大的权能，允许一个进程检查和控制另一个进程。如果该权能被攻破，就可能被用来窥探敏感数据或注入恶意行为。
- c: 大型跟踪日志会影响磁盘使用量，但这是运维风险，而非与 strace 相关的核心安全问题。
- d: strace 不会修改容器网络或 IP 地址。这种行为与该工具的运行方式无关。

**知识点详解**：在生产环境中运行 strace 会削弱容器安全性，因为它依赖于高权限的 ptrace 权能，该权能可能被利用来监控或干扰其他进程。授予如此强大的调试权限会扩大攻击面，并违背最小权限原则。

---

### 003-Q44（multiple-choice）

**题目**：哪个选项列出的全部是可在 Role 或 ClusterRole 规则中使用的有效 Kubernetes RBAC 动词？

- a. read、write、execute、delete
- b. describe、apply、patch、restart
- c. fetch、update、modify、remove
- d. get、list、watch、create

**正确答案**：d

**选项解析**：
- a: 在 Kubernetes 中，read、write 和 execute 不是有效的 RBAC 动词。
Kubernetes 改用 get 和 create 等细粒度动词。
- b: patch 有效，但 describe、apply 和 restart 是 kubectl 的概念，而非 RBAC 动词。
RBAC 控制 API 访问，而不是 CLI 快捷方式或工作流。
- c: 这里只有 update 有效；RBAC 中不存在 fetch、modify 和 remove。
RBAC 动词必须与 Kubernetes 定义的 API 操作完全匹配。
- d: 这些都是标准的、官方支持的 RBAC 动词，用于授权 API 操作。
它们直接映射到 Kubernetes API 操作。

---

### 004-Q29（multiple-choice）

**题目**：RoleBinding 可以引用 ClusterRole 吗？

- a. 可以，并且它将在整个集群范围内授予权限。
- b. 不可以，因为它们属于不同的 API 版本。
- c. 不可以，它必须引用 Role
- d. 可以，但它仅授予该特定命名空间内的权限。

**正确答案**：d

**选项解析**：
- a: 错误。要授予集群范围的权限，必须使用 ClusterRoleBinding。
- b: 错误。它们是兼容的。
- c: 错误。复用 ClusterRole 可以减少重复。
- d: 正确。这是一种常见模式。你只需定义一次“view” ClusterRole（全局定义），然后使用 RoleBinding 在“dev”命名空间中将其绑定给 Alice。Alice 将获得“view”权限，但仅限于“dev”命名空间。

---

### 004-Q4（multiple-choice）

**题目**：与使用节点授权器（Node Authorizer）相比，为什么仅使用 RBAC 通常被认为不足以限制 kubelet？

- a. RBAC 无法处理证书轮换。
- b. RBAC 需要外部身份提供方。
- c. Linux 节点不支持 RBAC。
- d. RBAC 角色通常过于宽泛（例如读取所有 Secrets），除非为每个工作节点手动管理复杂的范围限制。

**正确答案**：d

**选项解析**：
- a: 证书轮换由 kubelet 证书轮换功能和证书 API 处理。RBAC 纯粹用于在身份通过认证后授权其可以执行什么操作；它并不管理底层凭据。
- b: RBAC 可以与 Kubernetes 内部的 ServiceAccount 或 X.509 客户端证书完美配合工作。它不需要 OIDC、LDAP 或任何其他外部提供方即可运行。
- c: RBAC 是 Kubernetes API 的核心功能，无论底层操作系统（Linux 还是 Windows）是什么，其行为都完全相同。
- d: RBAC 是为“静态”权限设计的。要通过 RBAC 让 kubelet 访问 Secrets，你通常需要给它一个具有 get 或 list secrets 权限的角色。然而，RBAC 无法智能地判断“只允许该 kubelet 查看分配给它的 Pod 的 Secrets”。如果没有节点授权器（Node Authorizer），每当 Pod 发生迁移时，你都必须为每个节点手动创建和更新数千个细粒度的角色/绑定，这根本无法管理。

**知识点详解**：虽然 RBAC 非常适合人类用户和服务账号，但它是一个“机械”的权限系统——它只检查你是否拥有某项权限，而不检查你请求的上下文。节点授权器（Node Authorizer）则是一个“上下文感知”的授权器。它会实时检查节点名称（Node Name）以及 Pod 与 Secret 之间的归属关系。通过将两者结合，Kubernetes 确保 kubelet 既拥有所需的权限（通过 system:node 角色），又只能对其实际拥有的资源行使这些权限（通过节点授权器）。

---

### 004-Q45（multiple-choice）

**题目**：节点授权器（Node Authorizer）的实现最能体现哪项安全原则？

- a. 纵深防御
- b. 隐匿式安全
- c. 最小权限原则
- d. 职责分离

**正确答案**：c

**选项解析**：
- a: 纵深防御是一项安全原则，涉及实施多层安全控制来保护资源。虽然节点授权器可能有助于纵深防御策略，但它并不是其实现所体现的主要原则。
- b: 隐匿式安全是一种安全实践，依赖隐藏漏洞或弱点来阻止攻击者。节点授权器的实现不符合这一原则，因为它侧重于基于权限控制访问，而不是隐藏信息。
- c: 这是节点授权器的核心目标。它确保 kubelet 仅拥有执行其工作所需的最低访问级别。通过将节点限制为只能查看调度在该特定节点上的 Pod 的 Secrets 和 ConfigMaps，它确保该实体拥有的权限不超过绝对必要的范围。
- d: 职责分离是一项安全原则，涉及在多个用户之间划分职责，以防止利益冲突并降低未授权操作的风险。虽然节点授权器可能通过控制访问在强制执行职责分离方面发挥作用，但它并不是其实现所体现的主要原则。

**知识点详解**：在 Kubernetes 安全语境下，最小权限原则（PoLP）旨在限制凭据被盗后的潜在“爆炸半径”。节点授权器为集群中最脆弱的部分——工作节点——自动化实现了这一点。通过从“每个节点都能看到一切”的模型转变为“节点只能看到自己特定工作负载”的模型，Kubernetes 在基础设施层面有效实现了 PoLP。

---

### 004-Q55（multiple-choice）

**题目**：在 Kubernetes 中，为什么将 system:masters 组分配给个人用户客户端证书用于日常操作本身就存在危险？

- a. 每次用户登录时都需要手动刷新 API Server。
- b. 它将用户限制为只能查看 kube-system 命名空间内的资源。
- c. 它允许用户使用不安全的 HTTP 连接代替 HTTPS。
- d. 它绕过所有 RBAC 授权检查，使得无法限制用户的权限。

**正确答案**：d

**选项解析**：
- a: 当用户使用客户端证书进行认证时，Kubernetes 不需要重启或刷新 API Server。认证是动态处理的。
- b: system:masters 提供完整的集群范围管理权限，而不是限于命名空间或只读的访问。
- c: 通过客户端证书进行 Kubernetes API 认证始终使用 TLS；组成员身份对传输安全没有影响。
- d: system:masters 组映射到内置的 cluster-admin 角色，该角色绕过 RBAC 限制并授予对整个集群的无限制访问。

---

### 004-Q58（multiple-choice）

**题目**：如果发生安全漏洞，且攻击者使用了绑定到 system:masters 的证书，为什么与标准 RBAC 角色相比，取证分析和修复会困难得多？

- a. system:masters 组会自动加密所有审计日志。
- b. 这些证书每 15 分钟过期一次，不会留下攻击者的任何踪迹。
- c. Kubernetes API Server 不记录 system:masters 执行的操作。
- d. 不替换集群 CA 并生成一套新证书，就无法使用 RBAC 撤销或限制此组的权限。

**正确答案**：d

**选项解析**：
- a: 审计日志加密是集群配置的选择，与 system:masters 等组成员身份无关。
- b: 客户端证书通常具有较长的有效期，且过期时间与取证可追溯性无关。
- c: 启用审计日志后，system:masters 发出的请求会像任何其他经过认证的用户一样受到完整审计。
- d: Kubernetes 无法“检查”证书是否已被吊销。因此，攻击者的证书在其自然到期日之前始终保持有效且完全授权。

为了阻止攻击者，你必须轮换集群 CA——这实际上相当于更换整个集群的“锁”——这就需要为每个节点、用户和控制平面组件重新签发证书。

---

### 004-Q6（multiple-choice）

**题目**：开发人员需要仅在 payment 命名空间内查看 Secrets，以排查应用程序故障。哪种 Kubernetes 对象组合能提供限制最严格且最合适的访问权限？

- a. ClusterRole 和 ClusterRoleBinding
- b. Role 和 RoleBinding
- c. ClusterRole 和 RoleBinding
- d. Role 和 ClusterRoleBinding

**正确答案**：b

**选项解析**：
- a: 这授予了集群中所有命名空间下 Secrets 的访问权限，对于仅限特定命名空间的任务而言，这违反了最小权限原则。
- b: Role 定义在特定命名空间内，RoleBinding 在同一命名空间内将其关联到用户，从而确保用户无法访问其他地方的 Secrets。
- c: 虽然 RoleBinding 可以将 ClusterRole 限制在单个命名空间内，但通常认为使用本地 Role 来管理本地权限是更好的实践，以保持清晰性。
- d: 

**知识点详解**：对于特定命名空间的任务，请始终使用 Role 和 RoleBinding，以确保爆炸半径被限制在该特定边界之内。

---

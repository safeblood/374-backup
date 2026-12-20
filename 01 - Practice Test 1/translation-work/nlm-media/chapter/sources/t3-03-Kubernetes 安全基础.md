# KCSA Practice Test 3 · Kubernetes 安全基础 题目讲解材料

> 来源：KCSA Practice Test 中文题库（Kubernetes Security Fundamentals）。本组共 **19 题**，每题含题干、选项、正确答案、逐项解析与知识点详解。

## 本组题目清单

- T3-Q02：某组织运行来自第三方的不可信工作负载，希望获得比标准 Linux 容器更强的隔离性，但又不使用完整的虚拟机。 gVisor 的哪项架构能力主要带来了这种增强的隔…
- T3-Q03：某团队将一个新的应用 Pod 部署到 Kubernetes 集群，但尚未为其定义任何 NetworkPolicy 资源。 默认情况下，该 Pod 将如何处理网络…
- T3-Q04：某运维团队考虑在运行的生产容器内使用底层调试工具来排查意外行为。 为什么在这种场景下运行 strace 被普遍认为存在安全风险？
- T3-Q08：在 Kubernetes 环境中，CRI-O 与 Docker 有何不同？
- T3-Q12：开发人员希望确保其容器以 UID 5000 运行。应在哪里配置才能由 Kubernetes 强制执行？
- T3-Q13：在 Kubernetes 集群中，两个不同的 Pod 被调度到同一个工作节点上。两个 Pod 中都包含一个监听 8080 端口的容器。为什么这两个容器之间没有端…
- T3-Q15：你需要在某个敏感命名空间中实施“零信任”网络模型，默认阻止所有进出流量，任何通信都需要明确的允许规则。 哪种资源可以建立这一基线？
- T3-Q19：安全工程师需要在关键任务工作负载上强制应用自定义 AppArmor 配置文件，以限制 OS 级权能。 为确保此安全策略应用于特定 Pod 内的每个容器，应采用哪…
- T3-Q23：NetworkPolicy 如何支持 Kubernetes 集群内部的网络分段？
- T3-Q24：哪项控制确保 kubelet 只能访问调度到其所在节点上的 Pod 的 Secret？
- T3-Q31：某集群使用内置的 PodSecurity 准入控制器，为所有租户强制执行 Restricted Pod 安全标准。 尽管如此，某租户不仅拥有对自有命名空间及其命…
- T3-Q32：安全团队正在审查在 Kubernetes 中以 privileged: true 运行容器的风险。 他们想弄清特权容器是否比普通容器获得了额外的 Kuberne…
- T3-Q33：某团队认为将敏感数据存储在 Kubernetes Secret 对象中默认就提供了加密。 然而，他们被告知，除非配置额外的防护措施，否则 Secret 提供的保…
- T3-Q36：开发人员从本地工作站使用 kubectl 访问多个 Kubernetes 集群。 连接 Kubernetes 集群所需的这些敏感信息默认存储在哪个目录中？
- T3-Q38：集群管理员使用 kubeadm 默认设置搭建了一个 Kubernetes 集群。 他们想了解在没有任何额外配置的情况下，哪些认证机制是开箱即用的。 默认启用的是…
- T3-Q39：在引入 Pod 安全标准（PSS）之前，Kubernetes 使用了一种早期机制来控制 Pod 级安全设置。由于可用性和可维护性问题，该早期功能后来被弃用并由 …
- T3-Q44：哪个选项列出的全部是可在 Role 或 ClusterRole 规则中使用的有效 Kubernetes RBAC 动词？
- T3-Q45：攻击者如何利用变更准入 Webhook（Mutating Admission Webhooks）建立持久化驻留？
- T3-Q49：在 Pod 的 securityContext 中设置 readOnlyRootFilesystem: true 的主要安全收益是什么？

---

## 逐题内容

### T3-Q02（单选）

**题目**：某组织运行来自第三方的不可信工作负载，希望获得比标准 Linux 容器更强的隔离性，但又不使用完整的虚拟机。

gVisor 的哪项架构能力主要带来了这种增强的隔离性？

- a. 它默认阻止容器网络，仅允许经过明确批准的套接字连接。
- b. 它使用 TPM 等硬件安全模块对容器内存进行加密，从而保护容器内存。
- c. 它通过用户态内核层转发容器系统调用，阻止容器直接访问宿主 OS 内核。
- d. 它使用 Type-1 hypervisor 在完全硬件虚拟化的 VM 中执行容器。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 这描述的是一种网络安全控制，而非架构隔离机制。gVisor 并不依赖默认禁用网络来实现更强的隔离性。
- b: 内存加密是一种硬件级保护，并非 gVisor 实施隔离的方式。gVisor 的工作不依赖于基于 TPM 的内存加密。
- c: gVisor 使用用户态内核组件（即 Sentry）来拦截和模拟系统调用。这阻止了容器与宿主内核直接交互，显著减小了攻击面。
- d: 这描述的是传统虚拟化。gVisor 不是完整的 VM，也不需要 Type-1 hypervisor 之类的硬件虚拟化扩展。

**知识点详解**：gVisor 关键的隔离优势来自其用户态内核架构，该架构在系统调用到达宿主内核之前对其进行拦截和控制。这种设计在避免完整虚拟机开销的同时，提供了比标准容器更强的安全边界。

---

### T3-Q03（单选）

**题目**：某团队将一个新的应用 Pod 部署到 Kubernetes 集群，但尚未为其定义任何 NetworkPolicy 资源。

默认情况下，该 Pod 将如何处理网络流量？

- a. 在配置明确的允许规则之前，默认阻止所有网络流量。
- b. 该 Pod 可以自由地从任意源发送和接收流量，也可以向任意目标发送流量。
- c. 该 Pod 仅接受来自同一命名空间内工作负载的流量，并阻止所有其他流量。
- d. 该 Pod 仅允许来自 kube-system 命名空间的流量，以支持集群服务。

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 除非至少有一个 NetworkPolicy 选中该 Pod，否则 Kubernetes 不会实施默认拒绝模型。没有策略时，流量不受限制。
- b: 如果没有 NetworkPolicy 应用于某个 Pod，Kubernetes 默认允许所有入口（ingress）和出口（egress）流量。
- c: 命名空间的网络隔离不会自动发生。除非受到 NetworkPolicy 限制，否则允许跨命名空间流量。
- d: 没有内置规则将 Pod 通信限制在 kube-system 命名空间内。监控和系统访问也不会以这种方式强制执行。

**知识点详解**：在 Kubernetes 中，网络隔离是选择性启用的。未应用 NetworkPolicy 的 Pod 对入站和出站流量完全开放。只有明确选中某个 Pod 并定义了允许的通信路径后，NetworkPolicy 才会生效。

---

### T3-Q04（单选）

**题目**：某运维团队考虑在运行的生产容器内使用底层调试工具来排查意外行为。

为什么在这种场景下运行 strace 被普遍认为存在安全风险？

- a. 由于系统调用跟踪会使运行时不堪重负，它会立即终止应用程序。
- b. 它依赖于 ptrace 权能，而该权能可能被滥用于观察或操纵其他正在运行的进程。
- c. 它会产生过多的调试输出，迅速耗尽节点上的磁盘空间。
- d. 它会强制容器接入特殊的调试网络，从而扰乱正常的流量。

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 虽然 strace 会增加性能开销，但它本身并不会导致应用程序崩溃。仅凭性能影响并不是主要的安全顾虑。
- b: strace 需要 ptrace，这是一种强大的权能，允许一个进程检查和控制另一个进程。如果该权能被攻破，就可能被用来窥探敏感数据或注入恶意行为。
- c: 大型跟踪日志会影响磁盘使用量，但这是运维风险，而非与 strace 相关的核心安全问题。
- d: strace 不会修改容器网络或 IP 地址。这种行为与该工具的运行方式无关。

**知识点详解**：在生产环境中运行 strace 会削弱容器安全性，因为它依赖于高权限的 ptrace 权能，该权能可能被利用来监控或干扰其他进程。授予如此强大的调试权限会扩大攻击面，并违背最小权限原则。

---

### T3-Q08（单选）

**题目**：在 Kubernetes 环境中，CRI-O 与 Docker 有何不同？

- a. CRI-O 是专为 Red Hat OpenShift 开发的专有运行时，无法在标准 Kubernetes 集群上运行。
- b. CRI-O 无法运行标准 OCI（开放容器倡议）镜像，需要使用专有镜像格式。
- c. CRI-O 需要以 root 权限运行的重量级后台守护进程来管理镜像，这与 Docker 架构完全相同。
- d. CRI-O 是专为实现 Kubernetes CRI（容器运行时接口）而设计的轻量级运行时，而 Docker 是一个完整的平台。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 错误。它可以在任何 K8s 上运行。
- b: 错误。它可以运行标准 OCI。
- c: 错误。它可以以无 root 模式运行。
- d: 正确。Docker 包含构建器、Swarm、GUI 等。Kubernetes 不需要这些。CRI-O 是专门构建的极简运行时，只完成 kubelet 要求的事情。代码更少 = 攻击面更小。

**知识点详解**：极简主义就是安全。通过移除完整 Docker 套件中未使用的功能，CRI-O 减少了节点上可能被攻击者利用的漏洞数量。

---

### T3-Q12（单选）

**题目**：开发人员希望确保其容器以 UID 5000 运行。应在哪里配置才能由 Kubernetes 强制执行？

- a. 在 Dockerfile 的 CMD 指令中。
- b. spec.containers[].securityContext.fsGroup
- c. spec.nodeSelector
- d. spec.containers[].securityContext.runAsUser

**正确答案**：d

**逐项解析（选项反馈）**：
- a: CMD 指令定义要运行的可执行程序，而不是运行它的用户。虽然你可以在 Dockerfile 中使用 USER 指令设置用户，但它并非“由 Kubernetes 强制执行”，因为清单（manifest）可以轻松覆盖它。
- b: 此字段用于定义特殊的补充组 ID（GID），应用于挂载到该 Pod 的所有卷。虽然它有助于文件系统权限控制，但并不会改变运行进程本身的 UID。
- c: 此字段用于调度。它根据标签告诉 Kubernetes 该 Pod 应运行在哪个特定节点上。它对容器内部的安全或用户上下文没有影响。
- d: 此字段专门用于定义容器入口进程运行时的数字 UID。将其设置为 5000 后，Kubernetes 会覆盖 Dockerfile 中的任何 USER 指令，强制该进程以 UID 5000 启动。

**知识点详解**：在 Kubernetes 中，securityContext.runAsUser 字段是执行最小权限原则的权威方式。通过在清单中定义 UID，即使开发人员意外创建了默认以 root 运行的容器镜像，Kubernetes 集群也会强制其以你指定的受限用户（本例中为 5000）运行。

---

### T3-Q13（单选）

**题目**：在 Kubernetes 集群中，两个不同的 Pod 被调度到同一个工作节点上。两个 Pod 中都包含一个监听 8080 端口的容器。为什么这两个容器之间没有端口冲突？

- a. Kubernetes 在节点上使用虚拟负载均衡器，将外部端口映射到内部容器。
- b. 每个 Pod 都被分配一个唯一的网络命名空间，拥有自己的私有 IP 地址和端口范围。
- c. 容器运行时会自动为第二个 Pod 递增端口号以避免冲突。
- d. kube-proxy 服务会拦截所有流量，并根据容器 ID 进行路由。

**正确答案**：b

**逐项解析（选项反馈）**：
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

### T3-Q15（单选）

**题目**：你需要在某个敏感命名空间中实施“零信任”网络模型，默认阻止所有进出流量，任何通信都需要明确的允许规则。
哪种资源可以建立这一基线？

- a. 一个 PodSecurityPolicy，设置为 restricted
- b. 带有默认限制的 LimitRange。
- c. 一个 NetworkPolicy，具有空的 ingress 和 egress 列表。
- d. 一个 Service，类型为 ClusterIP: None。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 这管理的是 Pod 权限（例如 root 访问权限），而非网络。
- b: LimitRange 管理计算资源（CPU/内存），而非网络流量。
- c: 选中所有 Pod 但未列出任何规则的 NetworkPolicy 充当“默认拒绝”防火墙。
- d: 这会创建用于 DNS 发现的无头服务（Headless Service），而不是防火墙。

**知识点详解**：“默认拒绝”策略是加固命名空间的第一步。如果没有它，Kubernetes 默认允许所有流量（Any-Any）。

---

### T3-Q19（单选）

**题目**：安全工程师需要在关键任务工作负载上强制应用自定义 AppArmor 配置文件，以限制 OS 级权能。
为确保此安全策略应用于特定 Pod 内的每个容器，应采用哪种配置方法？

- a. 在每个容器定义上应用特定的注解
- b. 为每个容器单独配置 profile 字段
- c. 在 Pod 级 securityContext 中定义该配置文件
- d. 将该配置文件直接硬编码到节点的内核设置中

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 虽然这是 v1.30 之前版本使用的旧方法（使用 container.apparmor.security.beta.kubernetes.io），但现已弃用，转而采用一等公民字段 appArmorProfile。
- b: 虽然你可以按容器单独设置，但将其同时应用于 Pod 内“所有容器”的最高效方式是在 Pod 级别进行设置。
- c: 在现代 Kubernetes（v1.30+）中，appArmorProfile 字段可以在 securityContext 内的 Pod 级别进行设置。这确保该 Pod 中的所有容器都继承该配置文件，除非被显式覆盖。
- d: 虽然配置文件必须存在于节点的文件系统上，但节点配置本身并不决定哪些 Pod 使用哪些配置文件。这种映射必须通过 Kubernetes API 完成。

**知识点详解**：AppArmor 是一种 Linux 安全模块（LSM），通过限制程序（容器）能执行的操作（例如阻止它们写入特定目录或使用某些网络协议）来保护操作系统。在近期的 Kubernetes 更新中，AppArmor 支持已升级为“正式可用”（GA）。这使管理员能够摆脱杂乱的“注解”，使用结构化的 securityContext 字段，从而更轻松地大规模读取、审计和管理安全策略。

---

### T3-Q23（单选）

**题目**：NetworkPolicy 如何支持 Kubernetes 集群内部的网络分段？

- a. 通过自动加密所有 Pod 间流量。
- b. 通过为每个 Pod 分配唯一的 ServiceAccount。
- c. 通过定义限制 Pod 通信路径的入口和出口规则。
- d. 通过取代 kube-proxy 进行流量转发。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: NetworkPolicy 纯粹是一种防火墙机制（第 3/4 层）。它们控制连通性（允许/丢弃数据包），但不涉及有效载荷。流量加密（机密性）通常由服务网格（如 Istio 或 Linkerd）的 mTLS 或 CNI 加密功能（如 Cilium/Calico WireGuard）处理，而不是由 NetworkPolicy 资源本身处理。
- b: ServiceAccount 是用于对 Kubernetes API Server 进行认证和授权的身份资源（例如授予 Pod 读取 Secret 的权限）。虽然身份对安全至关重要，但分配 ServiceAccount 并不会限制网络数据包。除非被 NetworkPolicy 阻止，否则具有特定 ServiceAccount 的 Pod 仍可与集群中的任何其他 Pod 通信。
- c: NetworkPolicy 是在 Pod 级别定义防火墙规则的 Kubernetes 原生 API。它允许你创建“白名单”模型。例如，你可以编写一条策略规定“只有 Frontend Pod（入口源）才能通过 TCP 8080 端口与 Backend Pod（目标）通信”。一旦策略被选中，默认会丢弃所有其他流量，从而有效实现微分段。
- d: NetworkPolicy 由 CNI 插件（如 Calico、Cilium 或 Antrea）实现并执行规则。kube-proxy 负责 Service 发现和负载均衡（路由 ClusterIP 流量）。NetworkPolicy 不会取代 kube-proxy；相反，CNI 插件通常与 kube-proxy 并行安装 iptables 规则或 eBPF 程序，以过滤 kube-proxy 路由的流量。

---

### T3-Q24（单选）

**题目**：哪项控制确保 kubelet 只能访问调度到其所在节点上的 Pod 的 Secret？

- a. 具有 admin 权限的 ClusterRoleBinding 和 ClusterRole
- b. MutatingWebhookConfiguration。
- c. 加密配置（Encryption Configuration）
- d. 节点授权器（Node Authorizer）

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 为 kubelet 分配通用的 ClusterRole（如 edit 或 admin）将是严重的安全违规。无论资源位于哪个节点，这都会授予 kubelet 访问整个集群资源的权限。这违背了最小权限原则，而节点授权器专门用于将权限范围限定在节点的本地工作负载内。
- b: Mutating Webhook 用于拦截和修改发往 API Server 的请求（例如注入 Sidecar 或设置默认值）。它们属于准入阶段，发生在认证和授权之后。它们不用于定义 kubelet 本身的权限范围。
- c: 
- d: 节点授权器是一种特殊的授权模式，基于 system:nodes 组向 kubelet 授予权限。NodeRestriction 准入插件对其进行了补充，强制规定 kubelet 只能修改自己的 Node 对象，并且关键的是，只能读取当前在该特定节点上运行的 Pod 实际引用的 Secret 或 ConfigMap。

**知识点详解**：在安全的 Kubernetes 集群中，如果某个特定节点被攻破（例如攻击者获得了工作节点的 root 权限），我们希望限制“爆炸半径”。
如果没有 NodeRestriction，被攻破的 kubelet 凭证或许能够从 API Server 请求任何 Secret。通过启用节点授权器和 NodeRestriction 插件，API Server 会检查 Pod 与节点之间的关系图。它本质上是在问：“你是节点 A 的 kubelet。你正在请求 Secret X。节点 A 上是否有使用 Secret X 的 Pod？如果有，允许；如果没有，拒绝。”
这防止了被攻破的节点窃取其他节点上工作负载所属的 Secret。

---

### T3-Q31（单选）

**题目**：某集群使用内置的 PodSecurity 准入控制器，为所有租户强制执行 Restricted Pod 安全标准。
尽管如此，某租户不仅拥有对自有命名空间及其命名空间级资源的完全 CRUD 权限，还成功启动了特权 Pod。
这种绕过是如何实现的？

- a. 租户角色的作用域意味着不可能发生权限提升。
- b. 通过修改 / 移除命名空间标签。
- c. 通过使用从其他命名空间读取 Secret 获得的高级别访问凭证。
- d. 通过删除运行在其命名空间中的 PodSecurity 准入控制器 Deployment。

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 仅靠 RBAC 作用域并不能阻止对策略配置错误的滥用。
即使 RBAC 权限有限，租户仍可能影响依赖可变资源的安全控制。
- b: Pod 安全标准（PSS）是基于命名空间标签强制执行的。
拥有对命名空间对象的完全 CRUD 权限后，租户可以移除或修改诸如
pod-security.kubernetes.io/enforce: restricted 之类的标签。
这实际上禁用了该命名空间的强制策略，从而允许创建特权 Pod。
- c: 
- d: PodSecurity 准入控制器是内置的集群级组件，而不是命名空间作用域的 Deployment。
租户无法使用命名空间级权限删除或修改它。

---

### T3-Q32（单选）

**题目**：安全团队正在审查在 Kubernetes 中以 privileged: true 运行容器的风险。
他们想弄清特权容器是否比普通容器获得了额外的 Kubernetes Secret 访问权限。
哪种说法正确描述了这一行为？

- a. 在集群内以 privileged: true 运行的容器可以访问该集群内使用的所有 Secret。
- b. 在命名空间内以 privileged: true 运行的容器可以访问该命名空间内使用的所有 Secret。
- c. 在节点上以 privileged: true 运行的容器可以访问同一网络中所有工作节点上使用的所有 Secret。
- d. 以 privileged: true 运行的容器与以 privileged: false 运行时相比，不会获得额外的 Secret 访问权限。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: Kubernetes Secret 受 RBAC 和命名空间边界保护，而不是受容器特权级别保护。
privileged: true 不会授予集群范围 Secret 的 API 级访问权限。
- b: 即使在命名空间内，访问 Secret 也需要明确的 RBAC 权限。特权容器不会自动获得读取命名空间 Secret 的权限。
- c: 
- d: privileged: true 授予了广泛的宿主级权能，但它不会绕过 Kubernetes RBAC。Secret 访问由 API 授权管理，而不是由容器特权模式管理。

---

### T3-Q33（单选）

**题目**：某团队认为将敏感数据存储在 Kubernetes Secret 对象中默认就提供了加密。
然而，他们被告知，除非配置额外的防护措施，否则 Secret 提供的保护是有限的。

为什么默认的 Secret 数据 base64 处理被认为是不够的？

- a. Base64 编码容易受到暴力破解攻击。
- b. Base64 编码依赖于容易泄露的共享密钥。
- c. Base64 编码并未加密 Secret 的内容，只是对其进行了混淆。
- d. 并非所有 Secret 存储都支持 Base64 编码。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: Base64 不是加密算法，因此暴力破解的概念并不适用。任何人都可以立即解码 base64 数据，无需猜测。
- b: Base64 完全不使用密钥。它是一种可逆的编码机制，而不是加密方案。
- c: Base64 只是将二进制数据转换为文本安全格式。任何有权访问该 Secret 的人都可以轻松解码数据。如果没有静态加密或外部 Secret 管理，Secret 就得不到保护。
- d: Base64 得到普遍支持，并广泛用于数据编码。兼容性问题并不是 Kubernetes Secret 的问题所在。

**知识点详解**：Kubernetes Secret 默认仅经过 base64 编码，并未加密。这仅提供了表面上的混淆，意味着真正的保护需要额外的控制措施，例如静态加密、RBAC 加固或外部 Secret 管理解决方案。

---

### T3-Q36（单选）

**题目**：开发人员从本地工作站使用 kubectl 访问多个 Kubernetes 集群。
连接 Kubernetes 集群所需的这些敏感信息默认存储在哪个目录中？

- a. /etc/kubernetes/
- b. $HOME/.kube
- c. /opt/kubernetes/secrets/
- d. $HOME/.config/kubernetes/

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 此目录通常用于集群节点上的控制平面和 kubelet 配置。它不会在终端用户机器上存储客户端凭证。
- b: 默认情况下，Kubernetes 客户端凭证和集群访问详情存储在 ~/.kube/config 中。该文件可能包含令牌、客户端证书和集群端点。该目录一旦泄露，可能导致对集群的未授权访问。
- c: 这不是标准的 Kubernetes 目录。Kubernetes 默认不会将客户端凭证放在此路径中。
- d: 虽然某些应用程序使用 $HOME/.config，但 Kubernetes 默认不会将 kubeconfig 文件存储在这里。标准且预期的位置是 ~/.kube。

---

### T3-Q38（单选）

**题目**：集群管理员使用 kubeadm 默认设置搭建了一个 Kubernetes 集群。
他们想了解在没有任何额外配置的情况下，哪些认证机制是开箱即用的。
默认启用的是哪种组合？

- a. OIDC、引导令牌（Bootstrap Token）和 ServiceAccount 令牌
- b. X.509 客户端证书、OIDC 和 ServiceAccount 令牌
- c. X.509 客户端证书、引导令牌（Bootstrap Token）和 ServiceAccount 令牌
- d. X.509 客户端证书、Webhook 认证和 ServiceAccount 令牌

**正确答案**：c

**逐项解析（选项反馈）**：
- a: OIDC 认证默认未启用。它需要显式配置外部身份提供商和 API Server 标志。
- b: 虽然 X.509 客户端证书和 ServiceAccount 令牌默认启用，但 OIDC 必须手动配置，不属于 kubeadm 的默认设置。
- c: X.509 客户端证书用于认证核心组件和管理员。引导令牌允许新节点安全加入集群。ServiceAccount 令牌用于认证集群内工作负载。在默认的 kubeadm 集群中，这三者都会自动启用。
- d: Webhook 认证是可选的，需要外部认证服务。kubeadm 默认不会启用它。

**知识点详解**：默认情况下，由 kubeadm 管理的 Kubernetes 集群会启用 X.509 客户端证书、引导令牌（Bootstrap Token）和 ServiceAccount 令牌进行认证。
更高级的机制（如 OIDC 或 Webhook 认证）需要显式配置。

---

### T3-Q39（单选）

**题目**：在引入 Pod 安全标准（PSS）之前，Kubernetes 使用了一种早期机制来控制 Pod 级安全设置。由于可用性和可维护性问题，该早期功能后来被弃用并由 PSS 取代。
这个前身叫什么？

- a. 容器运行时安全
- b. Kubernetes 安全上下文
- c. 容器安全标准
- d. PodSecurityPolicy（PSP）

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 这是一个通用概念，不是具体的 Kubernetes 功能。它并不代表 Pod 准入控制的内置策略机制。
- b: 安全上下文定义 Pod 或容器如何运行，而不是是否允许其运行。它们至今仍在使用，并未被 PSS 取代。
- c: 这不是官方的 Kubernetes 功能或策略框架。它只是一个基于名称相似性设置的干扰项。
- d: PodSecurityPolicy（PSP）是最初用于执行 Pod 安全规则的准入控制机制。由于复杂性和可用性差，它被弃用并最终由 Pod 安全标准（PSS）取代。

---

### T3-Q44（单选）

**题目**：哪个选项列出的全部是可在 Role 或 ClusterRole 规则中使用的有效 Kubernetes RBAC 动词？

- a. read、write、execute、delete
- b. describe、apply、patch、restart
- c. fetch、update、modify、remove
- d. get、list、watch、create

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 在 Kubernetes 中，read、write 和 execute 不是有效的 RBAC 动词。
Kubernetes 改用 get 和 create 等细粒度动词。
- b: patch 有效，但 describe、apply 和 restart 是 kubectl 的概念，而非 RBAC 动词。
RBAC 控制 API 访问，而不是 CLI 快捷方式或工作流。
- c: 这里只有 update 有效；RBAC 中不存在 fetch、modify 和 remove。
RBAC 动词必须与 Kubernetes 定义的 API 操作完全匹配。
- d: 这些都是标准的、官方支持的 RBAC 动词，用于授权 API 操作。
它们直接映射到 Kubernetes API 操作。

---

### T3-Q45（单选）

**题目**：攻击者如何利用变更准入 Webhook（Mutating Admission Webhooks）建立持久化驻留？

- a. 在审计日志生成后立即将其删除。
- b. 阻止所有合法管理员登录。
- c. 向每个新创建的 Pod 自动注入恶意 Sidecar 容器。
- d. 使用只有他们自己知道的密钥加密 etcd 数据。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 在审计日志生成后立即将其删除，并不涉及使用变更准入 Webhook 来建立持久化驻留。该行为可能会妨碍对攻击者活动的取证分析和追踪，但与变更准入 Webhook 的使用没有直接关系。
- b: 阻止所有合法管理员登录，并不涉及使用变更准入 Webhook 来建立持久化驻留。该行为可能会阻止管理员访问系统，但它并未利用变更准入 Webhook 的能力来实现持久化。
- c: 向每个新创建的 Pod 自动注入恶意 Sidecar 容器，是攻击者利用变更准入 Webhook 建立持久化驻留的一种方法。通过在准入过程中注入恶意容器，攻击者可以确保其恶意代码与合法应用程序一起运行，从而保持对系统的访问和控制。
- d: 使用只有攻击者知道的密钥加密 etcd 数据，并不涉及使用变更准入 Webhook 来建立持久化驻留。虽然加密数据可能是一种安全措施，但它并未利用变更准入 Webhook 的特定功能在系统中建立持久化。

---

### T3-Q49（单选）

**题目**：在 Pod 的 securityContext 中设置 readOnlyRootFilesystem: true 的主要安全收益是什么？

- a. 它阻止容器写入挂载的持久卷（PersistentVolume）。
- b. 它阻止 Pod 被删除。
- c. 它加密容器镜像。
- d. 它阻止攻击者在容器内下载恶意脚本或修改系统二进制文件。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 在 Pod 的 securityContext 中设置 readOnlyRootFilesystem: true 并不能专门阻止容器写入挂载的持久卷。该设置针对的是容器的根文件系统，而不是外部存储卷。
- b: 在 Pod 的 securityContext 中设置 readOnlyRootFilesystem: true 并不能阻止 Pod 被删除。该设置侧重于容器的根文件系统权限，而不是整个 Pod 的删除。
- c: 在 Pod 的 securityContext 中设置 readOnlyRootFilesystem: true 不会加密容器镜像。该设置与容器的文件系统权限有关，而不是镜像本身的加密。
- d: 此选项正确，因为设置 readOnlyRootFilesystem: true 可以阻止攻击者在容器内下载恶意脚本或修改系统二进制文件。通过将根文件系统设为只读，增加了一层针对未授权更改的安全防护。

---

# KCSA Practice Test 4 · Kubernetes 安全基础 题目讲解材料

> 来源：KCSA Practice Test 中文题库（Kubernetes Security Fundamentals）。本组共 **27 题**，每题含题干、选项、正确答案、逐项解析与知识点详解。

## 本组题目清单

- T4-Q02：如果没有 NetworkPolicy 选中某个 Pod，默认行为是什么？
- T4-Q05：即使容器处于容器命名空间内，以 UID 0 运行容器的主要安全风险是什么？
- T4-Q06：开发人员需要仅在 payment 命名空间内查看 Secrets，以排查应用程序故障。哪种 Kubernetes 对象组合能提供限制最严格且最合适的访问权限？
- T4-Q07：你正在保护敏感的 production 命名空间，并希望确保除非有特定规则允许，否则 Pod 无法与集群内外的任何对象通信。推荐的第一步是什么？
- T4-Q08：你需要强制执行一项策略，禁止特定命名空间中的任何 Pod 以 root 身份运行、使用主机网络或挂载主机路径。 应该为该命名空间应用哪个标签？
- T4-Q10：Kubernetes 中 Pod 安全标准（PSS）的主要目的是什么？
- T4-Q13：为什么建议尽可能以非 root 用户运行 Kubernetes 工作负载？
- T4-Q14：在独立的 Kubernetes 命名空间中运行工作负载的主要安全优势是什么？
- T4-Q19：为什么不应默认认为 Kubernetes Secrets 是完全安全的？
- T4-Q29：RoleBinding 可以引用 ClusterRole 吗？
- T4-Q30：为了加固 Web 服务器，防止攻击者在运行时向应用程序目录注入恶意脚本，你应该设置哪个 securityContext 字段？
- T4-Q31：开发人员尝试将带有 privileged: true 的 Pod 部署到严格执行 Restricted 安全配置档的命名空间中。 Kubernetes 会如何处…
- T4-Q32：当你将 Pod 部署到启用了 Istio 服务网格的命名空间时，无需手动配置，Envoy Sidecar 容器就会自动添加到你的 Pod 规范中。哪种 Kube…
- T4-Q33：为了遵守要求所有进程以 UID 为 1000 的服务账号而非默认 root 身份运行的安全策略，必须在 Pod 清单中显式定义哪个 securityContex…
- T4-Q34：你已经成功部署了 NetworkPolicy 对象来限制命名空间中的流量，但你注意到所有 Pod 之间仍然可以不受限制地相互通信。 通常是什么限制导致了这种失效…
- T4-Q35：为了实现严格的后端防火墙规则，使数据库 Pod 仅接受来自带有 role: frontend 标签的 Pod 的连接，必须在 NetworkPolicy 的 i…
- T4-Q38：在 Pod 中设置 hostPID: true 的具体危险是什么？
- T4-Q45：节点授权器（Node Authorizer）的实现最能体现哪项安全原则？
- T4-Q46：哪项安全上下文设置可以缓解攻击者修改容器文件系统以安装恶意软件的风险？
- T4-Q48：容器可以直接绑定到节点上的 80 端口。 哪项设置使这成为可能？
- T4-Q49：一个没有 hostPID: true 的 Pod 尝试使用 ps aux 列出宿主进程。 它会看到什么？
- T4-Q50：容器在容器内将自己的应用进程视为 PID 1。 哪个 Linux 命名空间负责此行为？
- T4-Q52：在评估不同安全漏洞的潜在影响时，以下哪种场景是对手对 Kubernetes 集群发起高影响拒绝服务（DoS）攻击的最有效途径？
- T4-Q53：开发人员删除了绑定到某个 PV 的 PVC，该 PV 的 reclaimPolicy 设置为 Retain。PV 的最终状态是什么？
- T4-Q54：在 Kubernetes 中，当持久卷（PersistentVolume，PV）在其绑定的持久卷声明（PersistentVolumeClaim，PVC）被删除…
- T4-Q55：在 Kubernetes 中，为什么将 system:masters 组分配给个人用户客户端证书用于日常操作本身就存在危险？
- T4-Q58：如果发生安全漏洞，且攻击者使用了绑定到 system:masters 的证书，为什么与标准 RBAC 角色相比，取证分析和修复会困难得多？

---

## 逐题内容

### T4-Q02（单选）

**题目**：如果没有 NetworkPolicy 选中某个 Pod，默认行为是什么？

- a. 显式拒绝所有流量，要求用户使用白名单规则显式允许连接。
- b. 仅允许来自 `kube-system` 命名空间的流量，以确保监控工具能够访问该 Pod。
- c. 仅允许来自同一命名空间的流量，默认阻止所有跨命名空间通信。
- d. 默认允许从任意源到任意目的地的所有流量（Ingress 和 Egress）。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 错误。K8s 默认是开放的。
- b: 错误。
- c: 错误。那需要特定的策略。
- d: 正确。在没有*任何*策略选中该 Pod 的情况下，Kubernetes 允许一切流量。这就是为什么加固的第一步通常是应用“默认拒绝”（Default Deny）策略来“覆盖”所有 Pod。

**知识点详解**：Kubernetes 的默认立场是“连通性优先于安全性”。它假定你希望一切立即正常工作。你必须通过定义策略来显式选择启用“安全性”。

---

### T4-Q05（单选）

**题目**：即使容器处于容器命名空间内，以 UID 0 运行容器的主要安全风险是什么？

- a. 没有风险，因为容器是完美隔离的。
- b. 容器会消耗更多内存。
- c. 如果容器逃逸到宿主系统，该进程可能在宿主节点上拥有 root 权限。
- d. 容器无法访问网络。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 虽然 Linux 命名空间（PID、Mount、Network 等）提供了隔离，但它们并不是“完美”的安全边界。历史上出现过许多“容器逃逸”漏洞，攻击者可借此突破这些边界。
- b: 用户 ID 是一种安全属性，对资源消耗没有影响。以 root 运行的进程与以普通用户运行的同一进程占用的 RAM 和 CPU 数量相同。
- c: 在 Linux 中，内核对UID 0 的视角通常是全局的。如果以 UID 0 运行的进程成功突破容器（例如通过内核漏洞利用或错误配置的挂载），它就会带着在容器内同样的管理权限进入宿主系统——这使得接管整台物理或虚拟服务器变得轻而易举。
- d: 拥有 root 身份实际上会让网络绑定更容易，因为它允许进程绑定到特权端口（任何低于 1024 的端口，如 80 或 443）。限制 root 访问是为了限制损害，而不是限制连通性。

**知识点详解**：核心风险在于身份映射（Identity Mapping）。默认情况下，容器内的 UID 0 会被宿主 Linux 内核视为同一个 UID 0。如果攻击者“逃逸”出容器的隔离环境，内核会将其视为 root 用户，并允许其在宿主上执行任何操作。通过强制使用非 root 用户（例如 UID 5000），你可以确保即使发生逃逸，攻击者落到宿主上时也只是一个无特权用户，无权修改系统文件或访问其他用户的数据。

---

### T4-Q06（单选）

**题目**：开发人员需要仅在 payment 命名空间内查看 Secrets，以排查应用程序故障。哪种 Kubernetes 对象组合能提供限制最严格且最合适的访问权限？

- a. ClusterRole 和 ClusterRoleBinding
- b. Role 和 RoleBinding
- c. ClusterRole 和 RoleBinding
- d. Role 和 ClusterRoleBinding

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 这授予了集群中所有命名空间下 Secrets 的访问权限，对于仅限特定命名空间的任务而言，这违反了最小权限原则。
- b: Role 定义在特定命名空间内，RoleBinding 在同一命名空间内将其关联到用户，从而确保用户无法访问其他地方的 Secrets。
- c: 虽然 RoleBinding 可以将 ClusterRole 限制在单个命名空间内，但通常认为使用本地 Role 来管理本地权限是更好的实践，以保持清晰性。
- d: 

**知识点详解**：对于特定命名空间的任务，请始终使用 Role 和 RoleBinding，以确保爆炸半径被限制在该特定边界之内。

---

### T4-Q07（单选）

**题目**：你正在保护敏感的 production 命名空间，并希望确保除非有特定规则允许，否则 Pod 无法与集群内外的任何对象通信。推荐的第一步是什么？

- a. 从所有工作节点上移除 kube-proxy。
- b. 实施“拒绝所有（deny-all）”的 NetworkPolicy。
- c. 将 automountServiceAccountToken 字段设置为 false。
- d. 为每个 Pod 使用类型为 LoadBalancer 的 Service。

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 这会破坏集群中所有基于 Service 的网络，并不是流量隔离的标准安全实践。
- b: 通过创建一个选中所有 Pod 但不包含任何允许的入站（ingress）或出站（egress）规则的 NetworkPolicy，你可以确保建立一个默认阻止一切的“零信任（Zero Trust）”基线。
- c: 这会阻止 Pod 与 API Server 通信，但无法阻止 Pod 与其他 Pod 或互联网通信。
- d: 这管理的是外部入站流量，对 Pod 自身的内部隔离或出站能力没有影响。

**知识点详解**：默认拒绝所有（default-deny-all）策略是 Kubernetes 网络安全的基础，确保除非获得显式授权，否则不允许任何流量通过。

---

### T4-Q08（单选）

**题目**：你需要强制执行一项策略，禁止特定命名空间中的任何 Pod 以 root 身份运行、使用主机网络或挂载主机路径。
应该为该命名空间应用哪个标签？

- a. pod-security.kubernetes.io/enforce: baseline
- b. pod-security.kubernetes.io/enforce: restricted
- c. pod-security.kubernetes.io/warn: privileged
- d. security.kubernetes.io/mode: strict

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 这会阻止最“危险”的设置（如特权容器），但仍允许一些会被“restricted（受限）”配置档阻止的操作，例如以 root 身份运行。
- b: 这是最严格的内置 PSA 配置档。它执行“baseline（基线）”的所有规则以及额外的限制，包括强制以非 root 身份运行。
- c: 这仅在部署期间向用户发出警告，并不会实际阻止特权 Pod 运行。
- d: 对于内置的 Pod 安全准入（PSA）控制器而言，这不是有效的标签。

**知识点详解**：restricted 配置档是内置 PSA 控制器提供的最高安全级别，为命名空间执行最严格的隔离标准。

---

### T4-Q10（单选）

**题目**：Kubernetes 中 Pod 安全标准（PSS）的主要目的是什么？

- a. 为拓扑感知调度分配节点标签。
- b. 加密存储在容器镜像内的数据。
- c. 配置用于服务间查询的 DNS 策略。
- d. 对 Pod 规范强制执行基线（baseline）和受限（restricted）安全控制。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 节点标签和拓扑感知调度与 Kubernetes 调度器及节点亲和性规则相关（例如确保 Pod 运行在 zone-a）。它们控制 Pod 落在哪个节点上，而不是控制 Pod 配置中允许具有哪些安全设置。
- b: PSS 评估的是 Pod 对象定义（YAML）。它不检查容器镜像本身的二进制内容。镜像加密（例如 OCI 镜像加密）是独立的供应链问题，由容器运行时（如 containerd）和镜像仓库处理，发生在 Pod 启动之前。
- c: DNS 策略（如 ClusterFirst 或 Default）管理 Pod 如何解析域名。虽然这对连通性很重要，但 PSS 关注的是加强 Pod 的隔离性和权限级别（例如防止容器逃逸），而不是其网络名称解析策略。
- d: Pod 安全标准（PSS）定义了覆盖整个安全范围的三类策略（Privileged、Baseline、Restricted）。Pod 安全准入（PSA）控制器使用它们来校验 Pod 规范。例如，“Restricted（受限）”标准明确禁止 hostPath 卷、特权模式和以 root 身份运行，确保 Pod 在被接受之前达到最低的安全卫生要求。

**知识点详解**：Pod 安全标准（PSS）是已弃用的 PodSecurityPolicy（PSP）的继任者。它们提供了一种清晰、标准化的方式来回答这个问题：“这个 Pod 运行起来安全吗？”
1. Privileged（特权）：不受限制。（适用于 CNI 插件等系统组件）。
2. Baseline（基线）：最低程度的限制。（阻止已知的权限提升途径，如 hostNetwork，但允许大多数应用运行）。
3. Restricted（受限）：高度限制。（强制执行 runAsNonRoot、丢弃权能以及要求使用 seccomp 等最佳实践）。
通过命名空间标签应用这些标准（例如 pod-security.kubernetes.io/enforce: restricted），管理员可以立即锁定集群的大部分区域，以抵御常见的配置攻击。

---

### T4-Q13（单选）

**题目**：为什么建议尽可能以非 root 用户运行 Kubernetes 工作负载？

- a. 由于低权限执行，它会强制容器运行得更快。
- b. 它阻止容器被调度到某些节点上。
- c. 它会自动对所有系统调用应用 seccomp 过滤。
- d. 通过限制对文件系统和内核权能的访问，将容器被攻破的影响降至最低。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 以非 root 用户运行没有性能优势。Linux 内核根据优先级和资源可用性调度和执行进程，与进程关联的用户 ID（UID）无关。安全上下文不会影响 CPU 指令执行速度。
- b: Kubernetes 调度器根据资源可用性、节点亲和性、污点（taints）和容忍度（tolerations）来放置 Pod。容器进程的内部用户 ID（UID）不是调度指标。以 root 运行的 Pod 和以非 root 运行的 Pod 采用完全相同的调度逻辑。
- c: Seccomp（安全计算模式）和用户权限是两个独立的安全层。以非 root 用户运行会限制文件权限，而 Seccomp 限制的是系统调用。将用户更改为非 root 并不会自动启用 Seccomp 配置档；必须在 securityContext 中显式配置。
- d: 如果攻击者攻破了以 root（UID 0）运行的容器，他们就拥有广泛的权限来修改容器内的文件，并可能利用内核漏洞逃逸到宿主系统。以非 root 用户运行可确保即使应用程序被劫持，攻击者也无法修改系统文件或执行特权管理命令，从而显著限制“爆炸半径”。

**知识点详解**：以非 root 身份运行是 Kubernetes 中最基本的安全实践之一。它遵循最小权限原则。
默认情况下，许多容器镜像（如标准的 Docker Hub 镜像）以 root 身份运行。这很危险，原因如下：
文件系统访问：root 可以覆盖容器中的任何文件。
容器逃逸：许多容器逃逸漏洞（如 CVE-2019-5736）依赖于容器内的进程拥有 root 权限，从而覆盖 runc 或与宿主内核交互。
为强制执行这一点，你应该在 Pod 的 securityContext 中设置 runAsNonRoot: true 并指定特定的 runAsUser（例如 1000）。

---

### T4-Q14（单选）

**题目**：在独立的 Kubernetes 命名空间中运行工作负载的主要安全优势是什么？

- a. 确保不同命名空间中的 Pod 运行在不同的节点上。
- b. 保证命名空间之间严格的 CPU 和内存隔离。
- c. 默认加密集群内的 Pod 间流量。
- d. 提供逻辑边界，从而实现 RBAC 范围限制和策略隔离。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 命名空间是一种逻辑分组机制，而不是物理基础设施约束。默认情况下，Kubernetes 调度器可以将来自“dev”命名空间和“prod”命名空间的 Pod 放在完全相同的工作节点上。物理隔离需要节点亲和性规则、污点/容忍度或独立的节点池。
- b: 虽然可以对命名空间应用 ResourceQuota 来限制资源总消耗，但对运行中进程实际执行 CPU 和内存限制是在容器层面通过 Linux cgroups（控制组）完成的。命名空间本身只是 API 对象的标签/范围，而不是内核级资源控制器。
- c: Kubernetes 网络默认是扁平且未加密的。除非被 NetworkPolicy 阻止，否则不同命名空间中的 Pod 通常可以相互通信。加密（mTLS）通常由服务网格（如 Istio 或 Linkerd）或 CNI 插件提供，与 Pod 所在的命名空间无关。
- d: 这是命名空间的主要功能。它们允许你限定基于角色的访问控制（RBAC）的范围（例如“Alice 是命名空间 A 的管理员，但无权访问命名空间 B”），并有选择地应用安全策略（如 NetworkPolicy 或 Pod 安全标准）。这创建了一种“软多租户”模型，各团队可以独立工作而不会相互干扰资源。

---

### T4-Q19（单选）

**题目**：为什么不应默认认为 Kubernetes Secrets 是完全安全的？

- a. 它们以明文形式存储在 Pod 中
- b. RBAC 不支持它们
- c. 默认情况下它们仅经过 base64 编码
- d. 它们无法加密

**正确答案**：c

**逐项解析（选项反馈）**：
- a: Secrets 以文件或环境变量的形式挂载到 Pod 中，但 Kubernetes 本身并不会将其以明文形式存储在磁盘上。主要弱点在于其编码和访问方式，而不是简单的明文存储。
- b: Kubernetes Secrets 完全受 RBAC 策略管控。不安全的访问通常源于过于宽松的 RBAC，而不是缺乏 RBAC 支持。
- c: Base64 编码是可逆的，无法针对未授权访问提供真正的保护。如果没有静态加密和严格的访问控制，Secrets 很容易被泄露。
- d: Kubernetes 支持使用 KMS 提供方或内置加密机制对 Secrets 进行静态加密。加密必须显式配置，并非自动启用。

**知识点详解**：Kubernetes Secrets 的设计初衷是方便易用，而非默认提供强大的安全性。由于它们仅经过 base64 编码，任何能访问 API、etcd 或拥有配置错误的 RBAC 权限的人都可以轻松读取敏感值。为了妥善保护 Secrets，团队必须启用静态加密，通过 RBAC 限制访问，并在高风险环境中考虑使用外部密钥管理器。

---

### T4-Q29（单选）

**题目**：RoleBinding 可以引用 ClusterRole 吗？

- a. 可以，并且它将在整个集群范围内授予权限。
- b. 不可以，因为它们属于不同的 API 版本。
- c. 不可以，它必须引用 Role
- d. 可以，但它仅授予该特定命名空间内的权限。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 错误。要授予集群范围的权限，必须使用 ClusterRoleBinding。
- b: 错误。它们是兼容的。
- c: 错误。复用 ClusterRole 可以减少重复。
- d: 正确。这是一种常见模式。你只需定义一次“view” ClusterRole（全局定义），然后使用 RoleBinding 在“dev”命名空间中将其绑定给 Alice。Alice 将获得“view”权限，但仅限于“dev”命名空间。

---

### T4-Q30（单选）

**题目**：为了加固 Web 服务器，防止攻击者在运行时向应用程序目录注入恶意脚本，你应该设置哪个 securityContext 字段？

- a. runAsNonRoot: true
- b. privileged: false
- c. allowPrivilegeEscalation: false
- d. readOnlyRootFilesystem: true

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 将 `runAsNonRoot` 字段设置为 `true` 指定容器必须以非 root 用户运行。虽然这是一种良好的安全实践，但它并不能直接解决攻击者在运行时向应用程序目录注入恶意脚本的问题。
- b: 将 `privileged` 字段设置为 `false` 可确保容器不以特权模式运行，特权模式可能会提供对宿主系统的无限制访问。虽然这是一种良好的安全实践，但它并不能直接防止攻击者在运行时向应用程序目录注入恶意脚本。
- c: 将 `allowPrivilegeEscalation` 字段设置为 `false` 可阻止容器内的进程获得额外权限。虽然这对安全性很重要，但它并不能专门解决攻击者在运行时向应用程序目录注入恶意脚本的问题。
- d: 将 `readOnlyRootFilesystem` 字段设置为 `true` 可阻止对容器内根文件系统的任何写访问。这有助于保护应用程序目录不被试图在运行时注入恶意脚本的攻击者修改，因此是加固 Web 服务器的正确选择。

**知识点详解**：securityContext 定义了 Pod 或 Container 的权限和访问控制设置。限制文件系统是基本的“纵深防御（Defense in Depth）”策略。
readOnlyRootFilesystem: true：这是“锁定”设置。它阻止容器向根磁盘写入任何数据。如果攻击者获得访问权限，他们也无法修改二进制文件或配置文件。
runAsNonRoot: true：如果镜像尝试以 root 用户（UID 0）运行，确保容器绝不会启动。
allowPrivilegeEscalation: false：阻止子进程获得比父进程更高的权限（对于防止 setuid 二进制文件被滥用至关重要）。
privileged: false：确保容器无法直接访问宿主机的内核特性或硬件。

---

### T4-Q31（单选）

**题目**：开发人员尝试将带有 privileged: true 的 Pod 部署到严格执行 Restricted 安全配置档的命名空间中。
Kubernetes 会如何处理这次部署尝试？

- a. Pod 被调度，但容器崩溃。
- b. API Server 完全拒绝该请求。
- c. Pod 被部署，但在审计追踪中记录了警告。
- d. Pod 被部署，但 privileged 标志被静默忽略。

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 如果命名空间中的安全配置档严格执行 Restricted 策略，任何部署带有 privileged: true 的 Pod 的尝试都会导致 API Server 完全拒绝该请求。这意味着 Pod 不会被调度，容器也不会崩溃，因为它一开始就不会被允许运行。
- b: 这是正确选项。当开发人员尝试将带有 privileged: true 的 Pod 部署到严格执行 Restricted 安全配置档的命名空间时，Kubernetes 会通过完全拒绝该请求来处理这次部署尝试。这样做是为了通过禁止特权容器在受限环境中运行，来维护集群的安全性和完整性。
- c: 如果命名空间中的安全配置档严格执行 Restricted 策略，Kubernetes 将不会部署带有 privileged: true 的 Pod。因此，审计追踪中不会记录警告，因为请求被完全拒绝，Pod 不会被调度。
- d: 在严格执行 Restricted 安全配置档的命名空间中，Kubernetes 不允许部署带有 privileged: true 的 Pod。privileged 标志会被静默忽略，并且 Pod 不会被部署，从而确保没有特权容器在受限环境中运行。

**知识点详解**：Kubernetes 使用Pod 安全准入（PSA）来取代已弃用的 PodSecurityPolicy。它根据三个预定义的安全级别评估 Pod：
Privileged（特权）：“法外之地”。不受限制的策略，提供最广泛的权限级别。
Baseline（基线）：折中方案，在阻止已知权限提升的同时，允许默认（非特权）Pod 配置。
Restricted（受限）：深度加固。遵循要求非 root 用户、丢弃权能以及禁止主机命名空间等最佳实践。
准入模式：
Enforce（强制）：拒绝任何违反策略的 Pod。
Audit（审计）：允许 Pod，但在审计日志中添加条目。
Warn（警告）：允许 Pod，但向用户返回警告消息（例如在终端中）。

---

### T4-Q32（单选）

**题目**：当你将 Pod 部署到启用了 Istio 服务网格的命名空间时，无需手动配置，Envoy Sidecar 容器就会自动添加到你的 Pod 规范中。哪种 Kubernetes 机制执行了此修改？

- a. ValidatingAdmissionWebhook
- b. ResourceQuota
- c. MutatingAdmissionWebhook
- d. NodeRestriction

**正确答案**：c

**逐项解析（选项反馈）**：
- a: ValidatingAdmissionWebhook 负责根据特定标准校验并可能拒绝在 Kubernetes 集群中创建或更新资源的请求。它不会在启用了 Istio 服务网格的命名空间中自动向 Pod 规范添加 Sidecar 容器。
- b: ResourceQuota 是 Kubernetes 中用于限制命名空间内 Pod 可消耗资源数量的机制。它不具备为集成 Istio 服务网格而自动向 Pod 规范添加 Sidecar 容器的功能。
- c: MutatingAdmissionWebhook 是 Kubernetes 中在向启用了 Istio 服务网格的命名空间部署 Pod 时，自动修改 Pod 规范并添加 Envoy Sidecar 容器的机制。这使得 Istio 功能无需手动配置即可无缝集成。
- d: 这是一项限制 kubelet（节点代理）可在 API 中修改哪些内容的安全措施（例如防止节点修改其他节点的标签）；它不参与 Pod 注入。

**知识点详解**：准入控制器是插件，在请求通过认证之后、但在持久化到数据库（etcd）之前，拦截发往 Kubernetes API Server 的请求。

流程：API Server 分两个截然不同的阶段处理请求：

变更阶段（Mutating Phase）：修改请求。例如设置默认存储类、添加 Sidecar（Istio/Linkerd）或设置默认安全上下文。
校验阶段（Validating Phase）：检查最终对象。例如强制执行策略（OPA/Kyverno）、确保名称唯一或检查配额限制。
如果任一阶段中的任何控制器拒绝该请求，整个操作都会被拒绝。

---

### T4-Q33（单选）

**题目**：为了遵守要求所有进程以 UID 为 1000 的服务账号而非默认 root 身份运行的安全策略，必须在 Pod 清单中显式定义哪个 securityContext 字段？

- a. runAsUser
- b. runAsGroup
- c. fsGroup
- d. supplementalGroups

**正确答案**：a

**逐项解析（选项反馈）**：
- a: 必须在 Pod 清单中显式定义 securityContext 的 'runAsUser' 字段，以指定容器进程应在哪个 UID 下运行。这确保容器内的所有进程都以指定的 UID 为 1000 的服务账号运行，而不是默认的 root 用户。
- b: 在此场景中，securityContext 的 'runAsGroup' 字段不是正确选择。它用于指定容器进程应在哪个 GID 下运行，而不是 UID。因此，它无法满足以 UID 为 1000 的服务账号运行进程的要求。
- c: securityContext 的 'fsGroup' 字段用于指定 GID，使容器内所有运行的进程在文件系统上都能访问指定的组 ID。它与指定进程应在哪个 UID 下运行没有直接关系，因此不满足以 UID 为 1000 的服务账号运行进程的要求。
- d: securityContext 的 'supplementalGroups' 字段用于指定应应用于容器进程的附加组 ID。它没有解决以 UID 为 1000 的服务账号运行进程这一具体要求。因此，它不是此场景中遵守安全策略的正确选择。

**知识点详解**：控制谁来运行进程是容器安全的关键第一步。securityContext 允许对 Linux 自主访问控制（DAC）进行细粒度控制。
用户与组：
runAsUser：定义“我是谁？”（即 UID）。

runAsGroup：定义“我的主要团队是什么？”（即主 GID）。

存储访问：
fsGroup：定义“谁拥有共享文件？”Kubernetes 递归修改挂载卷的权限以匹配此 GID，以便容器可以对其进行读写。

作用范围：这些设置可以应用于 Pod 级别（适用于所有容器）或 Container 级别（覆盖 Pod 设置）。

---

### T4-Q34（单选）

**题目**：你已经成功部署了 NetworkPolicy 对象来限制命名空间中的流量，但你注意到所有 Pod 之间仍然可以不受限制地相互通信。
通常是什么限制导致了这种失效？

- a. NetworkPolicy 创建在了 kube-system 命名空间中
- b. NetworkPolicy 的 ingress 字段为空
- c. Pod 不具有 net-admin 权能。
- d. CNI 插件不支持 NetworkPolicy。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 在 kube-system 命名空间中创建 NetworkPolicy 不会对其他命名空间内的 Pod 通信产生任何影响。NetworkPolicy 是特定于命名空间的，只对部署该 NetworkPolicy 的同一命名空间内的 Pod 应用限制。在 kube-system 命名空间中创建 NetworkPolicy 不会影响其他命名空间中的 Pod 通信。
- b: 为空或缺失的 ingress 字段通常会阻止所有传入流量（默认拒绝），而不是允许一切自由通过。
- c: 网络策略由节点上的 Kubernetes 网络基础设施（CNI）执行，而不是由各个 Pod 内部的权能或许可来执行。
- d: CNI 插件负责在 Kubernetes 集群中实现 NetworkPolicy 并执行网络限制。如果所使用的 CNI 插件不支持 NetworkPolicy，NetworkPolicy 对象中定义的限制将不会被应用，导致 Pod 通信不受限制。

**知识点详解**：默认情况下，Kubernetes 使用“扁平网络”，这意味着所有 Pod 都可以不受限制地与所有其他 Pod 通信。NetworkPolicy 是改变这一状况的防火墙机制。

“执行者”：Kubernetes API Server 存储策略，但由 CNI 插件（容器网络接口）执行。
支持：Calico、Cilium、Weave Net、Antrea。
不支持：Flannel（标准版）、AWS VPC CNI（不带附加组件）。

---

### T4-Q35（单选）

**题目**：为了实现严格的后端防火墙规则，使数据库 Pod 仅接受来自带有 role: frontend 标签的 Pod 的连接，必须在 NetworkPolicy 的 ingress 部分定义哪个字段？

- a. namespaceSelector
- b. podSelector
- c. ipBlock
- d. serviceAccountSelector

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 该选择器根据标签匹配整个命名空间（例如允许来自“production”命名空间中任何 Pod 的流量）。它不按单个 Pod 的标签进行过滤。
- b: podSelector 字段用于定义一个选择器，指定允许哪些 Pod 向数据库 Pod 传入流量。在本例中，将 podSelector 设置为匹配带有 role: frontend 标签的 Pod，可确保只有带有该特定标签的 Pod 才能连接到数据库 Pod。
- c: ipBlock 字段用于定义允许传入流量的 CIDR 表示法的 IP 块。它不适合用于指定只有带有特定标签的 Pod 才能连接到数据库 Pod。
- d: serviceAccountSelector 字段用于定义一个选择器，指定允许哪些 ServiceAccount 传入流量。它不是用于定义只有带有特定标签的 Pod 才能连接到数据库 Pod 的合适字段。

**知识点详解**：NetworkPolicy 使用选择器来确定“允许谁？”在 ingress 或 egress 规则中，主要有三种将流量加入白名单的方式：
podSelector：“允许特定工作负载。”
场景：微服务之间的通信（例如前端 → 后端）。
namespaceSelector：“允许特定团队/环境。”
场景：允许 Monitoring 命名空间从 App 命名空间抓取指标。
ipBlock：“允许特定的外部 IP。”
场景：允许集群外的遗留数据库连接到该应用。

---

### T4-Q38（单选）

**题目**：在 Pod 中设置 hostPID: true 的具体危险是什么？

- a. 容器可以修改宿主文件权限。
- b. 容器会获得一个专用 IP 地址。
- c. 容器可以查看并终止宿主上的进程。
- d. 容器可以绕过 CPU 限制。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 在 Pod 中设置 hostPID: true 不会直接影响宿主文件权限。它主要影响宿主系统上运行进程的可见性和控制。
- b: 在 Pod 中设置 hostPID: true 不会为容器提供专用 IP 地址。此设置专门与容器的进程 ID 命名空间相关。
- c: 当在 Pod 中设置 hostPID: true 时，容器获得了可见性以及与宿主系统上运行进程交互的能力。这包括查看并可能终止进程的能力，从而构成安全风险。
- d: 在 Pod 中设置 hostPID: true 不会允许容器绕过 CPU 限制。此设置主要影响进程 ID 命名空间以及容器与宿主系统上进程的交互。

**知识点详解**：共享 PID 会破坏进程隔离。它允许容器窥探其邻居进程，或暗杀节点的系统代理进程。

---

### T4-Q45（单选）

**题目**：节点授权器（Node Authorizer）的实现最能体现哪项安全原则？

- a. 纵深防御
- b. 隐匿式安全
- c. 最小权限原则
- d. 职责分离

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 纵深防御是一项安全原则，涉及实施多层安全控制来保护资源。虽然节点授权器可能有助于纵深防御策略，但它并不是其实现所体现的主要原则。
- b: 隐匿式安全是一种安全实践，依赖隐藏漏洞或弱点来阻止攻击者。节点授权器的实现不符合这一原则，因为它侧重于基于权限控制访问，而不是隐藏信息。
- c: 这是节点授权器的核心目标。它确保 kubelet 仅拥有执行其工作所需的最低访问级别。通过将节点限制为只能查看调度在该特定节点上的 Pod 的 Secrets 和 ConfigMaps，它确保该实体拥有的权限不超过绝对必要的范围。
- d: 职责分离是一项安全原则，涉及在多个用户之间划分职责，以防止利益冲突并降低未授权操作的风险。虽然节点授权器可能通过控制访问在强制执行职责分离方面发挥作用，但它并不是其实现所体现的主要原则。

**知识点详解**：在 Kubernetes 安全语境下，最小权限原则（PoLP）旨在限制凭据被盗后的潜在“爆炸半径”。节点授权器为集群中最脆弱的部分——工作节点——自动化实现了这一点。通过从“每个节点都能看到一切”的模型转变为“节点只能看到自己特定工作负载”的模型，Kubernetes 在基础设施层面有效实现了 PoLP。

---

### T4-Q46（单选）

**题目**：哪项安全上下文设置可以缓解攻击者修改容器文件系统以安装恶意软件的风险？

- a. runAsUser: 1000
- b. capabilities: drop: [ALL]
- c. allowPrivilegeEscalation: false
- d. readOnlyRootFilesystem: true

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 'runAsUser: 1000' 设置指定容器进程应以哪个用户 ID 运行。虽然设置特定的用户 ID 可以增强安全性，但它并不能直接缓解攻击者修改容器文件系统以安装恶意软件的风险。
- b: 'capabilities: drop: [ALL]' 设置限制容器进程可使用的权能。虽然丢弃所有权能可以通过限制容器可执行的操作来增强安全性，但它并不能专门缓解攻击者修改容器文件系统以安装恶意软件的风险。
- c: 'allowPrivilegeEscalation: false' 设置控制容器内的进程能否获得额外权限。虽然此设置通过防止权限提升来增强安全性，但它并不能直接解决攻击者修改容器文件系统以安装恶意软件的风险。
- d: 'readOnlyRootFilesystem: true' 设置阻止对容器根文件系统的任何写操作，使其变为只读。这有效缓解了攻击者修改文件系统以安装恶意软件的风险，因为他们无法对根文件系统进行任何更改。

---

### T4-Q48（单选）

**题目**：容器可以直接绑定到节点上的 80 端口。

哪项设置使这成为可能？

- a. hostPID: true
- b. privileged: true
- c. hostNetwork: true
- d. shareProcessNamespace: true

**正确答案**：c

**逐项解析（选项反馈）**：
- a: `hostPID: true` 设置允许容器共享宿主系统的进程 ID 命名空间，但它并不能直接使容器绑定到节点上的 80 端口。此设置更多地与容器内的进程管理相关，而不是网络端口绑定。
- b: `privileged: true` 设置授予容器在宿主系统上的更高权限，但它并不会专门使容器绑定到节点上的 80 端口。此设置更多关乎整体系统访问和控制，而不是网络端口绑定。
- c: 此设置绕过容器隔离的网络栈，直接使用节点的网络。由于容器共享宿主的 IP，它可以直接绑定到节点的 80 端口。
- d: 这允许同一 Pod 内的容器查看彼此的进程并发送信号。它用于容器间通信，而不是宿主级网络。

---

### T4-Q49（单选）

**题目**：一个没有 hostPID: true 的 Pod 尝试使用 ps aux 列出宿主进程。
它会看到什么？

- a. 内核线程
- b. 仅其自身的容器进程
- c. 所有节点进程
- d. 完全看不到任何进程
- e. kube-apiserver 审计日志

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 内核线程是运行在内核空间的系统进程，不与任何特定用户或容器关联。没有 hostPID 的 Pod 在尝试使用 ps aux 列出宿主进程时，将无法查看内核线程。
- b: 没有 hostPID 的 Pod 在尝试使用 ps aux 列出宿主进程时，只能看到其自身的容器进程。该 Pod 与节点上运行的其他容器和系统进程是隔离的。
- c: 没有 hostPID 的 Pod 在尝试使用 ps aux 列出宿主进程时，将能看到所有节点进程。这是因为没有 hostPID 的 Pod 可以查看节点上运行的所有进程，包括其自身容器之外的进程。
- d: 没有 hostPID 的 Pod 在尝试使用 ps aux 列出宿主进程时，将完全看不到任何进程。没有 hostPID，Pod 就不具备查看节点上运行的任何进程所需的权限。
- e: kube-apiserver 审计日志是与 API Server 活动相关的特定日志，与节点上运行的进程无关。

---

### T4-Q50（单选）

**题目**：容器在容器内将自己的应用进程视为 PID 1。
哪个 Linux 命名空间负责此行为？

- a. Network 命名空间
- b. IPC 命名空间
- c. Mount 命名空间
- d. PID 命名空间

**正确答案**：d

**逐项解析（选项反馈）**：
- a: Network 命名空间负责隔离网络资源，如网络接口、IP 地址和路由表。它不控制容器内 PID 1 进程的行为。
- b: IPC 命名空间负责隔离进程间通信资源，如消息队列和共享内存段。它不控制容器内 PID 1 进程的行为。
- c: Mount 命名空间负责隔离进程所看到的文件系统挂载点。它不控制容器内 PID 1 进程的行为。
- d: PID 命名空间负责隔离进程所看到的进程 ID。该命名空间允许容器内的进程将自身视为 PID 1，这对于管理容器的生命周期和行为至关重要。

---

### T4-Q52（单选）

**题目**：在评估不同安全漏洞的潜在影响时，以下哪种场景是对手对 Kubernetes 集群发起高影响拒绝服务（DoS）攻击的最有效途径？

- a. 在单个容器化 Pod 内成功执行恶意代码。
- b. 获得对 default 命名空间中敏感 ConfigMap 的只读访问权限。
- c. 获得对底层工作节点操作系统的未授权访问。
- d. 利用配置错误的 NetworkPolicy 拦截两个 Pod 之间的流量。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 如果对手在 Pod 中执行代码，其影响通常受到 Linux 命名空间、cgroups 和资源限制的约束。他们可以导致该特定应用程序崩溃，但除非找到突破漏洞，否则他们会被“困”在容器内。
- b: 对 ConfigMap 的只读访问提供了信息（侦察），但不允许对手消耗 CPU/内存或删除 Pod。
- c: 一旦对手获得了对工作节点的访问权限，他们就可以：
耗尽宿主资源：消耗物理或虚拟机的全部 CPU/内存，导致 kubelet 故障，节点变为 NotReady。
破坏运行时：直接停止或删除容器运行时（例如 containerd 或 CRI-O），从而同时终止该宿主上运行的所有 Pod。
横向移动：访问本地卷、Secrets，并可能获取节点身份（kubeconfig）以攻击 API Server。
- d: 这种攻击仅限于两个 Pod 之间的特定网络路径。它不会威胁节点或集群控制平面的健康。

---

### T4-Q53（单选）

**题目**：开发人员删除了绑定到某个 PV 的 PVC，该 PV 的 reclaimPolicy 设置为 Retain。PV 的最终状态是什么？

- a. PV 会从基础设施中自动删除。
- b. PV 立即可供新的 PVC 绑定。
- c. PV 保持 Released 阶段，其数据保持完整。
- d. PV 转为 Failed 状态，直到手动清除数据。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 只有当 reclaimPolicy 设置为 Delete 时，PV 才会自动删除。使用 Retain 时，Kubernetes 不会移除 PV 或其底层存储。
- b: 处于 Released 状态的 PV 不会自动变为可复用。管理员必须手动清除数据并重置 PV，然后才能绑定到新的 PVC。
- c: 当绑定的 PVC 被删除且回收策略为 Retain 时，PV 会转为 Released 状态。底层数据会被保留，在复用之前需要手动清理。
- d: Kubernetes 不会在正常回收过程中将 PV 转为 Failed 状态。Failed 通常表示在配置或回收期间发生错误，而不是标准的 PVC 删除行为。

---

### T4-Q54（单选）

**题目**：在 Kubernetes 中，当持久卷（PersistentVolume，PV）在其绑定的持久卷声明（PersistentVolumeClaim，PVC）被删除后释放时，卷清理或保留的行为在哪里定义？

- a. 在 PersistentVolumeClaim 的 volumeMode 下
- b. 在 StorageClass 的 allowVolumeExpansion 下
- c. 在 PersistentVolume 的 persistentVolumeReclaimPolicy 下
- d. 在 Pod 规范的 volumeMounts 下

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 此字段决定卷应挂载为 Filesystem（格式化为 ext4/xfs）还是 Block 设备（原始存储）。它定义了应用如何与磁盘交互，但对声明删除后磁盘会发生什么没有影响。
- b: 这是一个布尔设置，仅用于启用或禁用用户在卷配置完成后调整其大小的能力。虽然 StorageClass 可以为其创建的 PV 设置默认回收策略，但此特定字段严格用于容量管理，而非清理。
- c: 这是显式管理 PVC 删除后存储生命周期的正确字段。它支持三种模式——Retain（保留数据）、Delete（擦除云盘/本地磁盘）或 Recycle（清除文件）——确保集群知道是保留还是销毁后端资产。
- d: 这是一种运行时配置，告诉 Kubernetes 将卷挂载到容器目录树中的哪个位置（例如 /var/lib/mysql）。它仅与 Pod 共存亡，对底层 PersistentVolume 的生命周期或保留没有任何控制。

---

### T4-Q55（单选）

**题目**：在 Kubernetes 中，为什么将 system:masters 组分配给个人用户客户端证书用于日常操作本身就存在危险？

- a. 每次用户登录时都需要手动刷新 API Server。
- b. 它将用户限制为只能查看 kube-system 命名空间内的资源。
- c. 它允许用户使用不安全的 HTTP 连接代替 HTTPS。
- d. 它绕过所有 RBAC 授权检查，使得无法限制用户的权限。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 当用户使用客户端证书进行认证时，Kubernetes 不需要重启或刷新 API Server。认证是动态处理的。
- b: system:masters 提供完整的集群范围管理权限，而不是限于命名空间或只读的访问。
- c: 通过客户端证书进行 Kubernetes API 认证始终使用 TLS；组成员身份对传输安全没有影响。
- d: system:masters 组映射到内置的 cluster-admin 角色，该角色绕过 RBAC 限制并授予对整个集群的无限制访问。

---

### T4-Q58（单选）

**题目**：如果发生安全漏洞，且攻击者使用了绑定到 system:masters 的证书，为什么与标准 RBAC 角色相比，取证分析和修复会困难得多？

- a. system:masters 组会自动加密所有审计日志。
- b. 这些证书每 15 分钟过期一次，不会留下攻击者的任何踪迹。
- c. Kubernetes API Server 不记录 system:masters 执行的操作。
- d. 不替换集群 CA 并生成一套新证书，就无法使用 RBAC 撤销或限制此组的权限。

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 审计日志加密是集群配置的选择，与 system:masters 等组成员身份无关。
- b: 客户端证书通常具有较长的有效期，且过期时间与取证可追溯性无关。
- c: 启用审计日志后，system:masters 发出的请求会像任何其他经过认证的用户一样受到完整审计。
- d: Kubernetes 无法“检查”证书是否已被吊销。因此，攻击者的证书在其自然到期日之前始终保持有效且完全授权。

为了阻止攻击者，你必须轮换集群 CA——这实际上相当于更换整个集群的“锁”——这就需要为每个节点、用户和控制平面组件重新签发证书。

---

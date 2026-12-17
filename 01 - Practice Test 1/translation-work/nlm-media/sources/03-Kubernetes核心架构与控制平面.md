# KCSA 03 Kubernetes核心架构与控制平面（Kubernetes Architecture & Control Plane）

> 来源：KCSA Practice Test 中文题库。本材料聚焦 **Kubernetes核心架构与控制平面** 知识域，共 28 道相关题目。

## 一、核心知识点

控制平面组件职责（`kube-apiserver`、`etcd`、`kube-controller-manager`、`kube-scheduler`）、`kubelet` 安全参数与静态 Pod（Static Pods）、`kube-proxy`（`iptables`/IPVS）、PKI 与 TLS 证书双向认证、原生认证协议（OIDC）、认证 vs 授权、准入控制（Admission Control / `ValidatingAdmissionWebhook` / Mutating 机制）

## 二、题库真题与解析

### 001-Q12（multiple-choice）

**题目**：Kubernetes 中的认证（Authentication）与授权（Authorization）有何区别？

- a. 认证决定请求是否被允许；授权验证身份。
- b. 认证验证身份（你是谁），授权检查你可以执行哪些操作。
- c. 两者执行相同的检查，只是执行时机不同。
- d. 授权仅在工作节点上执行。

**正确答案**：b

**选项解析**：
- a: 错误。此选项颠倒了定义。认证（AuthN）从不决定请求在权限上是否“被允许”，它只判断提供的凭据（如令牌或证书）是否有效且属于已知用户。它回答的是“这是谁？”，而不是“他们能执行此操作吗？”。
- b: 正确。这是根本区别。认证是第一道关卡，解析凭据以提取用户身份（例如 User: Alice, Group: Devs）。授权是第二道关卡，将该身份与策略（RBAC）进行核对，检查其是否拥有在资源上执行所请求操作的特定权限（动词）。
- c: 错误。它们是不同的逻辑步骤，具有不同的输入和输出。认证的输入是凭据，输出是 User/Group；授权的输入是 User/Group + 操作，输出是 Yes/No 决策。它们使用完全不同的模块（例如认证用 OIDC，授权用 RBAC/Node）。
- d: 错误。授权是控制平面（具体为 API Server）的功能。无论是用户通过 kubectl 发起的请求还是控制器发起的请求，对集群的每一个请求都会到达 API Server 并在那里进行授权。工作节点（kubelet）确实会为其自身的只读端口执行有限的本地授权检查，但主要的 RBAC 决策是集中进行的。

**知识点详解**：可以把访问 Kubernetes 集群想象成进入一栋高安全级别的办公楼。

认证（门禁卡）：你在闸机上刷卡。系统读取芯片并确认：“这是工程部的 Alice。”如果卡是假的，你就进不去。

授权（钥匙权限）：进入大楼后，你尝试打开服务器机房的门。系统查询数据库：“工程部的 Alice 有权进入服务器机房吗？”如果没有，门保持锁闭。

在 Kubernetes 中，如果不先通过认证确立身份，就无法进行授权。

---

### 001-Q13（multiple-choice）

**题目**：PKI 在 Kubernetes 集群安全中扮演什么角色？

- a. 管理跨节点的 Pod 重启计数。
- b. 提供用于认证、TLS 加密以及保护组件间通信路径的证书。
- c. 在推送到镜像仓库之前加密容器镜像。
- d. 按定时计划轮换 Secret。

**正确答案**：b

**选项解析**：
- a: 错误。Pod 重启和生命周期管理由节点上的 kubelet 和控制平面中的 ReplicaSet 控制器处理。PKI 严格来说是用于身份和加密的安全基础设施，与重启计数或容器健康状态等运行指标无关。
- b: 正确。PKI 是 Kubernetes 信任体系的支柱。它签发 X.509 证书，使组件（如 API Server、kubelet、etcd 和调度器）能够相互认证（双向 TLS，mTLS）并加密传输中的流量。没有正确配置的 PKI，这些组件就无法安全通信，集群实际上会陷入瘫痪。
- c: 错误。虽然加密密钥可用于镜像安全，但 Kubernetes 核心 PKI 是集群运行（控制平面通信）内部的机制。容器镜像加密通常由外部 CI/CD 工具、容器运行时（如 containerd）或镜像仓库侧设置处理，通常使用与集群根 CA 不同的密钥。
- d: 错误。虽然证书本身需要轮换（这是 PKI 的功能），但 Kubernetes PKI 不管理通用 Kubernetes Secret 对象（如数据库密码或 API 密钥）的轮换。Secret 轮换通常需要外部工具（如 Vault、用于入口证书的 Cert-Manager 或特定 Operator），而核心 PKI 负责系统组件身份。

**知识点详解**：Kubernetes 中的公钥基础设施（PKI）不仅仅用于通过 HTTPS 访问仪表盘，它从根本上决定了集群如何识别“谁是谁”。

当 API Server 与 kubelet 通信时，它会出示由集群 CA 签名的证书。kubelet 检查签名并确认：“好的，我信任你，我将运行这个 Pod。”这同样适用于：

Etcd 节点间通信：确保安全的数据一致性。

API Server  kubelet：指挥节点。

API Server  Controller Manager：安全的控制循环。

如果 PKI 配置错误或证书过期，集群组件将不再相互信任，导致控制平面完全故障。

---

### 001-Q14（multiple-choice）

**题目**：以下哪项最准确地描述了 Kubernetes 中的准入控制？

- a. 根据资源使用情况调度 Pod。
- b. 是授权之后的一个阶段，可在持久化之前修改或验证请求。
- c. 加密 API 流量。
- d. 路由集群内部网络流量。

**正确答案**：b

**选项解析**：
- a: 错误。调度是 kube-scheduler 的特定职责。调度器监视未调度的 Pod，并根据 CPU/内存可用性、污点和亲和性规则将其分配到节点。这发生在 API Server（及其准入控制器）已经接受 Pod 对象并将其持久化到 etcd 之后。
- b: 正确。准入控制是 API 请求流程中的第三道也是最后一道关卡（认证 -> 授权 -> 准入）。准入控制器拦截发往 Kubernetes API Server 的请求，并可在对象保存到集群数据库之前对其进行修改（变更准入，例如添加默认限制）或拒绝（验证准入，例如拒绝以 root 运行的 Pod）。
- c: 错误。传输中的数据加密由网络套接字层的 TLS（传输层安全）处理。虽然准入控制器是 API Server 进程的一部分，但它们操作的是请求的逻辑内容（JSON/YAML 对象），而不是连接本身的加密。
- d: 错误。Pod 与 Service 之间的流量路由由 CNI 插件（容器网络接口）和 kube-proxy（使用 iptables 或 IPVS）处理。准入控制器是对 API 操作强制执行策略的管理插件，不处理网络数据包或路由表。

**知识点详解**：可以把准入控制器看作集群的“合规官”。

认证（保安）：“你是谁？”（检查身份证件）

授权（经理）：“你被允许创建 Pod 吗？”（检查权限）

准入控制（合规）：“这个具体的 Pod 符合我们的安全规则吗？”

变更准入：“你忘记设置资源限制了，我为你添加一个默认值。”

验证准入：“你试图运行特权容器，这违反了公司策略。请求被拒绝。”

该机制使管理员无需修改应用程序代码，即可强制执行治理策略（如 Pod 安全标准、ResourceQuota 和镜像策略）。

---

### 001-Q29（multiple-choice）

**题目**：以下哪种认证协议受 Kubernetes API Server 原生支持，无需认证 Webhook 或认证代理即可集成？

- a. SAML
- b. Kerberos
- c. OpenID Connect (OIDC)
- d. LDAP

**正确答案**：c

**选项解析**：
- a: 要在 Kubernetes 中使用 SAML，通常需要使用充当桥梁的外部代理或服务（如 Dex），或者自定义认证 Webhook。
- b: Kubernetes API Server 不原生支持 Kerberos。虽然它在传统企业环境中很常见，但将其与 Kubernetes 集成通常需要专用代理或定制开发。
- c: OIDC 是 Kubernetes API Server 作为内置（in-tree）插件原生支持的主要现代协议。它允许 API Server 使用公钥验证外部身份提供商（如 Google、Okta 或 Azure AD）签发的 JSON Web Token（JWT），从而验证身份。
- d: 要使用 LDAP 进行用户认证，通常会使用认证 Webhook 或身份提供商（如 Dex 或 Keycloak），由它向目录服务“讲” LDAP，并向 Kubernetes“讲” OIDC。

**知识点详解**：在 Kubernetes 中，API Server 包含多个内置认证模块。虽然存在静态密码文件和 X.509 证书等传统方法，但 OpenID Connect（OIDC） 是用于外部身份集成的标准“现代”原生插件。SAML 和 LDAP 等其他企业协议被有意排除在核心代码库之外，以保持 API Server 轻量，要求用户改用 Webhook 或代理。

---

### 001-Q4（multiple-choice）

**题目**：一位 DevOps 工程师正在排查服务账户令牌未自动挂载到 Pod 内部的问题。 
哪个控制平面组件主要负责这些令牌的签名和生命周期管理？

- a. kube-scheduler。
- b. 容器运行时接口（CRI）插件。
- c. 使用 TokenController 的 kube-controller-manager。
- d. kube-proxy 代理。
- e. kube-apiserver

**正确答案**：c

**选项解析**：
- a: 调度器的唯一职责是监视尚未分配节点的新建 Pod，并为它们选择最合适的运行节点，与身份或令牌管理无关。
- b: CRI（如 containerd 或 CRI-O）负责在节点上拉取镜像以及启动/停止容器。它会使用 Kubernetes 提供的令牌，但不负责签名或管理这些令牌。
- c: 该组件运行TokenController，负责监视 ServiceAccount 的创建、生成关联的服务账户令牌，并管理其生命周期（包括删除）。
- d: 这是运行在每个节点上的网络代理，负责维护网络规则并为 Kubernetes Service 执行转发，与安全令牌签名完全无关。
- e: 虽然 API Server 在认证过程中会验证令牌并提供请求令牌的接口，但签名以及管理 ServiceAccount/Secret 关系的后台“繁重工作”是由 Controller Manager 处理的。

**知识点详解**：在 Kubernetes 中，服务账户为在 Pod 中运行的进程提供身份。当创建 Pod 时，它会自动分配一个 ServiceAccount（除非另有指定）。  
kube-controller-manager 是正确选项，因为它托管了 TokenController。这个特定的控制器循环是唯一承担“签名”职责的组件。

---

### 001-Q44（multiple-choice）

**题目**：Kubernetes 中的认证（Authentication）与授权（Authorization）有何区别？

- a. 认证决定请求是否被允许；授权验证身份。
- b. 认证验证身份（你是谁），授权检查你可以执行哪些操作。
- c. 两者执行相同的检查，只是执行时机不同。
- d. 授权仅在工作节点上执行。

**正确答案**：b

**选项解析**：
- a: 错误。此选项颠倒了定义。认证（AuthN）从不决定请求在权限上是否“被允许”，它只判断提供的凭据（如令牌或证书）是否有效且属于已知用户。它回答的是“这是谁？”，而不是“他们能执行此操作吗？”。
- b: 这是根本区别。认证是第一道关卡，解析凭据以提取用户身份（例如 User: Alice, Group: Devs）。授权是第二道关卡，将该身份与策略（RBAC）进行核对，检查其是否拥有在资源上执行所请求操作的特定权限（动词）。
- c: 错误。它们是不同的逻辑步骤，具有不同的输入和输出。认证的输入是凭据，输出是 User/Group；授权的输入是 User/Group + 操作，输出是 Yes/No 决策。它们使用完全不同的模块（例如认证用 OIDC，授权用 RBAC/Node）。
- d: 错误。授权是控制平面（具体为 API Server）的功能。无论是用户通过 kubectl 发起的请求还是控制器发起的请求，对集群的每一个请求都会到达 API Server 并在那里进行授权。工作节点（kubelet）确实会为其自身的只读端口执行有限的本地授权检查，但主要的 RBAC 决策是集中进行的。

---

### 001-Q47（multiple-choice）

**题目**：哪个 Kubernetes 组件负责在修改 API 对象之前验证并授权请求？

- a. Etcd
- b. API Server
- c. KubeProxy
- d. 调度器

**正确答案**：b

**选项解析**：
- a: Etcd 是所有集群数据的持久键值存储，纯粹作为数据库运行。它不包含认证 Kubernetes 用户或评估 RBAC 策略的逻辑，只是存储 API Server 写入的内容，并依赖 mTLS 来信任 API Server 的连接。
- b: kube-apiserver 是 Kubernetes 控制平面的中央“前门”和守门人。每一个请求（来自 kubectl、控制器或 kubelet）都必须经过它。在对象持久化到 etcd 之前，它会依次执行认证（你是谁？）、授权（你被允许吗？）和准入控制（此内容有效吗？）。
- c: kube-proxy 运行在工作节点上，负责通过管理网络规则（iptables/IPVS）来实现 Service。它处理 Pod 到 Pod 以及外部到 Pod 的流量路由，不位于控制平面 API 前端，与验证管理 API 请求无关。
- d: 调度器监视尚未分配节点的新建 Pod，并为其选择最佳节点。这发生在 API Server 已经验证、授权并持久化 Pod 对象之后。调度器信任 API Server，不会重新验证用户权限。

**知识点详解**：Kubernetes API Server 是集群安全模型的核心，是唯一直接与 Etcd 通信的组件。
每个请求的安全流水线为：
1. AuthN（认证）：验证令牌/证书。
2. AuthZ（授权）：检查 RBAC 规则（“用户 A 能删除 Pod B 吗？”）。
3. 准入控制：检查语义有效性和策略（“允许此镜像吗？有资源限制吗？”）
如果任何步骤失败，API Server 会拒绝请求，确保 Etcd 中的集群状态保持安全有效。

---

### 001-Q7（multiple-choice）

**题目**：某组织需要阻止部署任何缺少强制 securityContext 的 Pod。 
应在这些不合规的 API 请求被持久化之前，配置哪个 Kubernetes 组件来拦截并拒绝它们？

- a. Etcd 静态加密
- b. ValidatingAdmissionWebhook
- c. RBAC RoleBinding
- d. MutatingAdmissionWebhook

**正确答案**：b

**选项解析**：
- a: 该功能保护磁盘上存储的数据不被未授权方读取，无法检查或拒绝传入 API 请求的逻辑。
- b: ValidatingAdmissionWebhook 在请求通过认证和授权后拦截发往 API Server 的请求，并将请求对象发送到外部服务（如 OPA Gatekeeper 或 Kyverno），由后者根据特定策略进行检查。如果策略检查失败，Webhook 会拒绝该请求。
- c: RBAC 仅控制用户是否有权执行某项操作（如 create 或 patch），不会验证所创建资源的内部具体配置。
- d: 虽然这类 Webhook 也会拦截请求，但其主要功能是修改或“修补”请求（例如注入 Sidecar），而不是仅仅因为不合规就拒绝请求。

**知识点详解**：准入控制器充当 Kubernetes API 的最终“守门人”。

请求流程为：

认证：“你是谁？”（用户/令牌）

授权：“你被允许写入 Pod 吗？”（RBAC）

变更准入：“让我添加一些默认值。”（例如注入 Sidecar）

验证准入：“此配置安全吗？”（本题重点）

持久化：保存到 Etcd。

通过使用 ValidatingWebhook，你可以强制执行 RBAC 无法处理的复杂组织策略，例如“dev 环境不允许使用 LoadBalancer”或“容器镜像不得使用 :latest 标签”。

---

### 002-Q10（multiple-choice）

**题目**：在 Kubernetes API 请求生命周期中，“准入控制器”（Admission Controller）的主要作用是什么？

- a. 将网络流量路由到正确的 Pod。
- b. 认证用户的令牌。
- c. 拦截已认证的请求，并在写入 etcd 之前对其进行验证或变更（mutate）。
- d. 将 Pod 调度到工作节点。

**正确答案**：c

**选项解析**：
- a: 错误。路由流量是网络层（CNI 插件、kube-proxy、Ingress）的职责。准入控制器在 API 层运行，处理 JSON 对象定义，而非网络数据包。
- b: 错误。认证发生在请求到达 API Server 时的第一步。当请求到达准入控制器时，用户的身份已经过验证，RBAC 检查也已通过。
- c: 正确。准入控制器位于授权步骤与数据持久化到 etcd 之间。它们充当治理关卡，验证对象是否满足策略要求（例如“必须具有 Team 标签”）或变更对象（例如“注入 Sidecar”）。如果它们拒绝请求，对象就永远不会被创建。
- d: 错误。调度是在 Pod 对象成功创建并存储到 etcd 之后发生的异步过程。调度器监听新 Pod 并将其分配到节点；它不属于同步的 API 准入链。

**知识点详解**：准入控制是“策略引擎”钩子；安全团队可以在这里注入治理规则，无论提交者是谁，都能阻止不安全的配置。

---

### 002-Q2（multiple-choice）

**题目**：kubelet 的 anonymous-auth=false 标志的主要作用是什么？

- a. 防止未认证用户访问 kubelet API 端点。
- b. 防止 Pod 挂载 ServiceAccount 令牌。
- c. 阻止 kubelet 与 API Server 通信。
- d. 禁用只读端口 10255。

**正确答案**：a

**选项解析**：
- a: 正确。kubelet 暴露了一个 API（端口 10250），允许对节点及其 Pod 进行完全控制。默认情况下，某些配置可能允许对该 API 进行匿名（未认证）访问。将此标志设为 false 可强制要求每个请求都必须提供有效的持有者令牌（bearer token）或客户端证书。
- b: 错误。ServiceAccount 令牌的挂载由 kubelet 的卷管理器和 API Server 的准入控制处理。anonymous-auth 标志专门控制 kubelet 针对传入请求的 HTTP 服务器设置。
- c: 错误。此标志控制入站流量（发往 kubelet 的请求）。它不会阻止 kubelet 建立到 API Server 的出站连接以报告节点状态。
- d: 错误。只读端口（10255）是一个遗留的不安全端口，应通过其他标志（--read-only-port=0）禁用。anonymous-auth 专门应用于安全端口（10250）。

**知识点详解**：在 kubelet 上保持匿名认证处于启用状态，会使网络上的攻击者能够在没有凭据的情况下在 Pod 中远程执行命令或停止工作负载。

---

### 002-Q36（multiple-choice）

**题目**：在控制平面完全中断期间，系统工程师需要确保本地日志代理在特定工作节点上保持运行。 
哪个 kubelet 功能允许节点通过直接从本地磁盘读取清单文件来管理此工作负载，而不依赖 API Server？

- a. 将代理部署为 DaemonSet
- b. 利用静态 Pod 机制
- c. 配置 ReplicaSet 以实现高可用性
- d. 将工作负载作为一次性 Job 运行

**正确答案**：b

**选项解析**：
- a: DaemonSet 是由控制平面管理的集群范围控制器。如果 API Server 宕机或无法访问，kubelet 就无法接收创建或更新由 DaemonSet 管理的 Pod 的指令
- b: 静态 Pod 由特定节点上的 kubelet 直接管理。kubelet 监听指定的本地目录（通常是 /etc/kubernetes/manifests），并自动启动其中定义的任何 Pod。
- c: ReplicaSets 由 kube-controller-manager 管理。它们需要正常工作的 API Server 来监控期望状态并“执行”更改。它们无法在断连的节点上独立工作。
- d: 与 ReplicaSet 和 DaemonSet 非常相似，Job 是由控制平面管理的高级抽象。它用于运行直至完成的任务，无法由 kubelet 通过本地文件启动。

---

### 002-Q6（multiple-choice）

**题目**：kubelet 的哪项功能允许它直接从磁盘上的清单文件运行 Pod，从而绕过 API Server？

- a. DaemonSet。
- b. 静态 Pod。
- c. ReplicaSet。
- d. Job。

**正确答案**：b

**选项解析**：
- a: 错误。DaemonSet 是由控制平面中的 DaemonSet 控制器管理的标准 API 对象。API Server 存储其定义，调度器确保它们在节点上运行。它们不通过本地磁盘文件管理。
- b: 正确。静态 Pod 由特定节点上的 kubelet 守护进程直接管理。如果你将 Pod YAML 文件放入配置的清单目录（例如 /etc/kubernetes/manifests），kubelet 会自动启动它。这通常用于在 API 可用之前引导启动控制平面组件（etcd、apiserver）本身。
- c: 错误。ReplicaSet 是用于确保指定数量的 Pod 副本处于运行状态的标准 API 对象。它们完全依赖 API Server 和控制器管理器才能工作。
- d: 错误。Job 是专为批处理设计的标准 API 对象。它们提交给 API Server，并由 Job 控制器管理，而不是由节点上的本地文件管理。

**知识点详解**：静态 Pod 对引导启动很有用（在集群存在之前运行 etcd/apiserver），但它们可能是一个安全盲点，因为 API Server 无法直接删除或更新它们。

---

### 002-Q8（multiple-choice）

**题目**：哪个 Kubernetes 组件使用 iptables 或 IPVS 规则在工作节点上管理 Service 转发和负载均衡？

- a. kubelet。
- b. Ingress Controller。
- c. CoreDNS。
- d. kube-proxy。

**正确答案**：d

**选项解析**：
- a: 错误。kubelet 负责节点与容器运行时的交互（启动/停止 Pod）。虽然它确保 Pod 正在运行，但不会配置 Service 负载均衡所需的复杂网络路由规则。
- b: 错误。Ingress Controller 管理从外部进入集群的 HTTP/HTTPS 流量（L7 路由）。kube-proxy 管理集群内部 Service 之间的内部 TCP/UDP 流量路由（L4 路由）。
- c: 错误。CoreDNS 是集群的 DNS 服务器。它将 Service 名称（例如 my-app.default.svc.cluster.local）转换为 IP 地址。一旦 IP 解析完成，它不会处理该流量的数据包级路由或负载均衡。
- d: 正确。kube-proxy 在每个工作节点上运行。它监听 API Server 中 Service 和 Endpoints 的变化。当发生变化时，它会更新内核的网络表（使用 iptables 或 ipvs），确保发往虚拟 Service IP 的流量被透明地进行 NAT 转换并转发到健康的后端 Pod IP。

**知识点详解**：kube-proxy 是集群的“网络胶水”；如果它被攻陷，攻击者可以将 Service 流量重定向到恶意端点。

---

### 003-Q14（multiple-choice）

**题目**：在 Kubernetes API 请求流程中，准入控制器在哪个环节被调用来验证或变更资源请求？

- a. 在认证之后，但在授权之前。
- b. 在认证和授权都发生之前。
- c. 在认证和授权之后，但在持久化写入 etcd 之前。
- d. 仅在资源成功保存到 etcd 之后。

**正确答案**：c

**选项解析**：
- a: 这是错误的，因为 API Server 必须先验证你是否具有执行该操作的基本 RBAC 权限（授权），然后才会花费资源运行更复杂的准入逻辑。
- b: 如果真是这样，未认证的匿名用户就能触发复杂的准入逻辑或变更。“你是谁？”（AuthN）和“你能执行此操作吗？”（AuthZ）检查必须始终最先进行。
- c: 准入控制充当最后的把关者。它确保请求遵循集群级策略，并且甚至可以在请求被永久存入数据库之前修改（变更）该请求。
- d: 一旦数据进入 etcd，“事务”就完成了。准入控制器的设计目的就是在“坏”请求在到达存储层之前拦截或修正它们。

**知识点详解**：API Server 遵循严格的单向流水线：
认证：“你是你所声称的人吗？”（检查证书/令牌）。
授权：“你有权限执行此操作吗？”（检查 RBAC）。
准入控制：“你的请求安全且有效吗？”（先检查 Mutating 控制器，再检查 Validating 控制器）。
持久化写入：请求最终被写入 etcd。
如果请求在前三个步骤中的任何一步失败，都会被立即拒绝，永远不会到达 etcd。准入控制的独特之处在于，它是唯一能够实际修改（变更）请求的阶段——例如自动添加 Sidecar 容器或特定标签。

---

### 003-Q22（multiple-choice）

**题目**：云原生安全的 4Cs 模型中的 Cloud（云）层如何影响集群的安全态势？

- a. 它管理命名空间内的 Kubernetes RBAC 策略。
- b. 它提供基础性的基础设施安全，例如 IAM、VPC 边界和计算隔离。
- c. 它定义由集群应用的容器运行时配置文件。
- d. 它在命名空间级别强制执行 Pod 安全准入。

**正确答案**：b

**选项解析**：
- a: 错误。Kubernetes RBAC（基于角色的访问控制）是 Cluster（集群）层内部的机制。它定义了 Kubernetes API 资源（如 Pod 和 Secret）的权限。
- b: 正确。Cloud（云）层是安全栈的底座。它涉及供应商（AWS、GCP、Azure）提供的物理基础设施和托管服务。这包括保护虚拟私有云（VPC）网络、管理节点本身的身份与访问管理（IAM），以及确保运行 Kubernetes 节点的虚拟机之间的物理隔离。
- c: 错误。容器运行时配置文件（如 Seccomp 或 AppArmor）在 Container（容器）层或 Cluster（集群）层管理。虽然云提供商可能提供特定的 OS 镜像，但实际的运行时配置和配置文件执行由位于安全栈更高层的容器运行时接口（CRI）和 kubelet 处理。
- d: 错误。Pod 安全准入（PSA）是 Kubernetes API Server 的一项功能，明确属于 Cluster（集群）层。它根据预定义的标准评估 Pod 规范。云提供商的基础设施不会解析或执行这些 Kubernetes 内部配置。

**知识点详解**：云原生安全的 4Cs（Cloud、Cluster、Container、Code）遵循一种依赖模型：如果外层被攻破，就无法保护内层的安全。
如果你的 Cloud 安全失效（例如有人入侵了你的 AWS root 账户，或者你的 VPC 防火墙允许所有流量），那么无论你的 Kubernetes RBAC 或容器镜像多么安全都无济于事；攻击者已经控制了集群运行的硬件。
它设定了“信任边界”：谁能与节点通信？谁能访问控制平面 API？这些由 Cloud IAM 和 Cloud VPC 定义。

---

### 003-Q28（multiple-choice）

**题目**：在“托管式”Kubernetes 环境（EKS/AKS/GKE）中，哪项安全责任通常会完全转移给云提供商？

- a. 保护容器镜像和应用程序库的安全。
- b. 管理用于用户访问的 RBAC 策略。
- c. 为控制平面组件（API Server、etcd）打补丁并保护其安全。
- d. 为 Pod 间通信定义 NetworkPolicy。

**正确答案**：c

**选项解析**：
- a: 云提供商无法看到你选择在容器内运行的自定义代码或二进制文件。保护供应链、扫描镜像漏洞以及更新应用程序库仍然是用户独有的责任。
- b: 虽然云提供商管理底层的身份与访问管理（IAM）系统，但用户必须定义 Kubernetes RBAC 策略。由用户决定哪些 IAM 用户映射到哪些 Kubernetes 组，以及这些组拥有哪些权限。
- c: 在 EKS 或 GKE 等托管服务中，提供商完全抽象掉了控制平面基础设施。他们负责为主节点操作系统打补丁、保护 API Server 配置的安全，以及管理 etcd 加密和备份。
- d: 云提供商提供网络基础设施（VPC、CNI 插件），但默认不会定义安全规则。用户必须显式创建 NetworkPolicy 对象来限制 Pod 之间的流量。

---

### 003-Q30（multiple-choice）

**题目**：在 Kubernetes 中，公钥基础设施（PKI）用于什么？

- a. 用于监控和分析 Kubernetes 集群的性能指标。
- b. 用于自动扩缩容 Kubernetes 集群中的容器。
- c. 用于管理 Kubernetes 集群中的网络。
- d. 用于管理证书并确保 Kubernetes 集群中的安全通信。

**正确答案**：d

**选项解析**：
- a: 指标收集由 Metrics Server 和 Prometheus 等工具处理。
PKI 不执行监控或分析功能。
- b: 自动扩缩容由 Horizontal Pod Autoscaler（HPA）等组件处理。
PKI 在工作负载扩缩容决策中不起作用。
- c: 网络由 CNI 插件、kube-proxy 和 NetworkPolicy 管理。
PKI 支持安全通信，而非网络路由或连通性。
- d: Kubernetes 使用 PKI 签发和管理 X.509 证书。
这些证书实现了集群组件之间的双向 TLS（mTLS）。
PKI 确保了控制平面和工作节点之间的认证、加密与信任。

---

### 003-Q34（multiple-choice）

**题目**：某个仅有一个控制平面节点的 Kubernetes 集群遭受了拒绝服务攻击，API Server 被海量请求淹没。
团队计划迁移到高可用（HA）控制平面。
这一变化如何帮助缓解攻击？

- a. 通过实施网络分段将 API Server 与集群其余部分隔离，防止攻击扩散。
- b. 通过将工作负载分配到多个 API Server，减轻每个服务器的负载。
- c. 通过增加分配给 API Server 的资源，使其能够处理更多请求。
- d. 通过在 API Server 上实施速率限制和节流机制，限制允许的请求数量。

**正确答案**：b

**选项解析**：
- a: 
- b: 在 HA 模式下，多个 API Server 运行在负载均衡器之后。
传入的请求被分散到多个实例上，防止单个 API Server 成为瓶颈。
这提高了抵御请求洪水攻击的能力。
- c: 垂直扩展可以暂时提供帮助，但无法解决单点故障问题。
HA 专门通过副本复制和负载分配来缓解风险，而不仅仅是增加更多资源。
- d: 速率限制是一项重要的保护措施，但与 HA 模式无关。
HA 不会自动配置请求节流。

**知识点详解**：高可用的 Kubernetes 控制平面通过运行多个 API Server 实例并在它们之间分配传入流量，来缓解 API Server 被请求淹没的问题。
这消除了单点故障，并提高了抵御拒绝服务攻击的韧性。

---

### 003-Q38（multiple-choice）

**题目**：集群管理员使用 kubeadm 默认设置搭建了一个 Kubernetes 集群。
他们想了解在没有任何额外配置的情况下，哪些认证机制是开箱即用的。
默认启用的是哪种组合？

- a. OIDC、引导令牌（Bootstrap Token）和 ServiceAccount 令牌
- b. X.509 客户端证书、OIDC 和 ServiceAccount 令牌
- c. X.509 客户端证书、引导令牌（Bootstrap Token）和 ServiceAccount 令牌
- d. X.509 客户端证书、Webhook 认证和 ServiceAccount 令牌

**正确答案**：c

**选项解析**：
- a: OIDC 认证默认未启用。它需要显式配置外部身份提供商和 API Server 标志。
- b: 虽然 X.509 客户端证书和 ServiceAccount 令牌默认启用，但 OIDC 必须手动配置，不属于 kubeadm 的默认设置。
- c: X.509 客户端证书用于认证核心组件和管理员。引导令牌允许新节点安全加入集群。ServiceAccount 令牌用于认证集群内工作负载。在默认的 kubeadm 集群中，这三者都会自动启用。
- d: Webhook 认证是可选的，需要外部认证服务。kubeadm 默认不会启用它。

**知识点详解**：默认情况下，由 kubeadm 管理的 Kubernetes 集群会启用 X.509 客户端证书、引导令牌（Bootstrap Token）和 ServiceAccount 令牌进行认证。
更高级的机制（如 OIDC 或 Webhook 认证）需要显式配置。

---

### 003-Q45（multiple-choice）

**题目**：攻击者如何利用变更准入 Webhook（Mutating Admission Webhooks）建立持久化驻留？

- a. 在审计日志生成后立即将其删除。
- b. 阻止所有合法管理员登录。
- c. 向每个新创建的 Pod 自动注入恶意 Sidecar 容器。
- d. 使用只有他们自己知道的密钥加密 etcd 数据。

**正确答案**：c

**选项解析**：
- a: 在审计日志生成后立即将其删除，并不涉及使用变更准入 Webhook 来建立持久化驻留。该行为可能会妨碍对攻击者活动的取证分析和追踪，但与变更准入 Webhook 的使用没有直接关系。
- b: 阻止所有合法管理员登录，并不涉及使用变更准入 Webhook 来建立持久化驻留。该行为可能会阻止管理员访问系统，但它并未利用变更准入 Webhook 的能力来实现持久化。
- c: 向每个新创建的 Pod 自动注入恶意 Sidecar 容器，是攻击者利用变更准入 Webhook 建立持久化驻留的一种方法。通过在准入过程中注入恶意容器，攻击者可以确保其恶意代码与合法应用程序一起运行，从而保持对系统的访问和控制。
- d: 使用只有攻击者知道的密钥加密 etcd 数据，并不涉及使用变更准入 Webhook 来建立持久化驻留。虽然加密数据可能是一种安全措施，但它并未利用变更准入 Webhook 的特定功能在系统中建立持久化。

---

### 003-Q48（multiple-choice）

**题目**：为什么缺乏默认的 NetworkPolicy 被视为 DoS 风险？

- a. 它允许外部用户直接访问 etcd。
- b. 它迫使 API Server 路由所有流量。
- c. 被攻破的 Pod 可以扫描并淹没集群中的任何其他 Pod 或 Service。
- d. 它会禁用 DNS 解析。

**正确答案**：c

**选项解析**：
- a: 允许外部用户直接访问 etcd 确实会带来安全风险，但这与缺乏默认 NetworkPolicy 被视为 DoS 风险没有直接关系。
- b: 
- c: 在没有 NetworkPolicy 的情况下，被攻破的 Pod 可以扫描并淹没集群中的任何其他 Pod 或 Service，从而导致拒绝服务（DoS）攻击。这就是缺乏默认 NetworkPolicy 被视为 DoS 风险的原因。
- d: 禁用 DNS 解析会影响网络通信，但它与缺乏默认 NetworkPolicy 被视为 DoS 风险并无特定关联。

---

### 003-Q6（multiple-choice）

**题目**：在 Kubernetes API Server 上设置 --anonymous-auth=true 会产生什么影响？

- a. 它会自动向从特定内部 IP 范围连接的任何用户授予 'cluster-admin' ClusterRole。
- b. 它会完全关闭认证层，拒绝所有未携带特定引导令牌（Bootstrap Token）的请求。
- c. 它允许接受未认证的 HTTP 请求，并将其分配给用户 'system:anonymous' 和组 'system:unauthenticated'。
- d. 它允许 kubelet 在不向 API Server 出示有效 X.509 客户端证书的情况下进行注册。

**正确答案**：c

**选项解析**：
- a: 错误。授权（RBAC）是独立的。除非管理员愚蠢地将角色绑定给匿名用户，否则匿名用户通常只有非常受限的权限（或没有权限）。
- b: 错误。它扩大了访问范围（允许无认证访问），而不是关闭认证层。
- c: 正确。默认情况下，如果你不出示凭证，K8s 会拒绝你（401 Unauthorized）。启用此标志后，它会允许你进入（200 OK），但会将你标记为 'Anonymous'。随后由 RBAC 系统决定 'Anonymous' 能做什么（通常什么都做不了，但这是一种风险）。
- d: 错误。kubelet 注册由节点授权器（Node Authorizer）和引导令牌处理，而不是通用的匿名认证。

**知识点详解**：认证控制访问入口。启用匿名认证引入了“访客用户”的概念。如果你忘记锁定“访客”的权限（RBAC），网络上的任何人都可以查询你集群的公开端点。

---

### 004-Q11（multiple-choice）

**题目**：Kubernetes 的 ValidatingAdmissionWebhook 如何增强安全性？

- a. 通过加密整个 API Server。
- b. 通过在所有访问控制决策中取代 RBAC。
- c. 通过在持久化之前校验 API 请求，拒绝不安全的配置。
- d. 通过在部署后修改 Pod 规范。

**正确答案**：c

**选项解析**：
- a: API Server 的加密涉及使用 TLS（传输层安全协议）保护通信通道，以及对 etcd 中的数据进行静态加密。Webhook 本质上是包含逻辑的 HTTP 回调；它们不提供密码学服务，也不处理控制平面的底层加密协议。
- b: RBAC（基于角色的访问控制）和准入控制器服务于不同的目的。RBAC 回答“谁可以执行此操作？”（例如，Alice 可以创建 Pod 吗？）。准入控制器回答“此操作的内容是否有效？”（例如，Alice 创建的 Pod 安全吗？）。两者缺一不可，不能相互替代。
- c: ValidatingAdmissionWebhook 在发往 API Server 的请求通过认证和授权后进行拦截。它将请求对象发送到外部服务（如 OPA Gatekeeper 或 Kyverno），由该服务根据特定策略进行检查（例如“所有镜像必须来自 internal-registry.io”）。如果策略检查失败，webhook 会拒绝该请求，从而阻止不安全的对象被写入集群数据库（etcd）。
- d: 校验型 webhook 无法修改对象；它们只能接受或拒绝对象（只有变更型 webhook 才能修改）。准入控制严格发生在对象被持久化或部署之前。一旦 Pod 开始运行，直到收到更新请求之前，准入控制器都不会再参与其生命周期。

**知识点详解**：准入控制器充当 Kubernetes API 的最后一道“守门人”。
请求流程如下：
1. 认证（Authentication）：“你是谁？”（用户/令牌）
2. 授权（Authorization）：“你被允许写入 Pod 吗？”（RBAC）
3. 变更准入（Mutating Admission）：“让我添加一些默认值。”（例如注入 Sidecar 容器）。
4. 校验准入（Validating Admission）：“此配置安全吗？”（本题的重点）。
5. 持久化（Persistence）：保存到 etcd。
通过使用 ValidatingWebhook，你可以强制执行 RBAC 无法处理的复杂组织策略，例如“开发环境中不允许使用 LoadBalancer”或“容器镜像不得使用 :latest 标签”。

---

### 004-Q27（multiple-choice）

**题目**：为什么应当保护 kubelet 端点？

- a. 它们控制镜像拉取
- b. 它们管理网络策略
- c. 它们暴露了节点和 Pod 管理功能
- d. 它们调度工作负载

**正确答案**：c

**选项解析**：
- a: 镜像拉取由 kubelet 触发，但通过容器运行时和镜像仓库访问进行控制。保护 kubelet 端点主要不是为了镜像检索。
- b: NetworkPolicy 由 CNI 插件执行，而不是 kubelet。kubelet 不参与定义或管理网络分段规则。
- c: kubelet 端点提供了强大的 API，用于管理节点上的 Pod、执行命令和访问日志。如果缺乏保护，攻击者可以深度控制节点及其工作负载。
- d: 工作负载调度由控制平面中的 kube-scheduler 处理。kubelet 只运行分配给其所在节点的工作负载。

**知识点详解**：kubelet 是一个高权限组件，可直接控制节点上的 Pod 和容器。暴露或防护薄弱的 kubelet 端点可能让攻击者执行命令、获取 Secrets 或攻破整个节点。妥善的认证、授权和网络限制对于保护 kubelet API 至关重要。

---

### 004-Q32（multiple-choice）

**题目**：当你将 Pod 部署到启用了 Istio 服务网格的命名空间时，无需手动配置，Envoy Sidecar 容器就会自动添加到你的 Pod 规范中。哪种 Kubernetes 机制执行了此修改？

- a. ValidatingAdmissionWebhook
- b. ResourceQuota
- c. MutatingAdmissionWebhook
- d. NodeRestriction

**正确答案**：c

**选项解析**：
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

### 004-Q36（multiple-choice）

**题目**：你正在排查发送到 Service ClusterIP 的流量为何没有到达后端 Pod。你怀疑节点底层的包转发规则已损坏或未正确设置。
kube-proxy 如何在 Linux 系统中实现这种转发与映射？

- a. 通过更新 /etc/hosts
- b. 通过修补内核路由表
- c. 通过重启 CNI 插件
- d. 通过操作 iptables 或 IPVS

**正确答案**：d

**选项解析**：
- a: 更新 /etc/hosts 不是 kube-proxy 在 Linux 系统中实现转发与映射的方法。该文件通常用于静态主机名到 IP 地址的映射，与 kube-proxy 执行的动态路由和转发无关。
- b: kube-proxy 不是通过在 Linux 系统中修补内核路由表来实现转发与映射的。虽然内核路由表参与网络流量的路由，但 kube-proxy 使用 iptables 或 IPVS 等工具来管理特定于 Kubernetes Service 和 Pod 的路由与转发规则。
- c: 重启 CNI 插件不是 kube-proxy 在 Linux 系统中实现转发与映射的方式。容器网络接口（CNI）插件负责为容器设置网络，而 kube-proxy 专注于管理 Kubernetes 集群内的网络路由和服务发现。
- d: kube-proxy 通过操作 iptables 或 IPVS 在 Linux 系统中实现转发与映射。这些工具用于在 Kubernetes 集群中设置包转发、负载均衡和服务发现规则。通过配置这些工具，kube-proxy 确保流量被正确路由到后端 Pod。

**知识点详解**：kube-proxy 是负责实现 Kubernetes Service 抽象的组件。它运行在每个节点上，确保发往虚拟 Service IP 的流量被正确路由到健康的后端 Pod。
它目前以几种模式之一运行：
iptables（默认/标准）：使用 Linux 内核的包过滤框架。它安装数千条规则来分散流量（负载均衡）。它很稳定，但在超大规模（数千个 Service）下可能会变慢。
IPVS（IP 虚拟服务器）：使用内核级传输层负载均衡器。由于它使用哈希表而非线性规则列表，因此比 iptables 快得多且更具可扩展性，但需要加载特定的内核模块。

---

### 004-Q39（multiple-choice）

**题目**：API Server 使用什么向 etcd 认证自身？

- a. Bearer 令牌。
- b. 节点的 SSH 密钥。
- c. 由 etcd CA 签名的客户端证书。
- d. 用户名和密码。

**正确答案**：c

**选项解析**：
- a: 错误。etcd 通常使用证书，而不是 JWT。
- b: 节点的 SSH 密钥用于节点之间的安全通信，但通常不用于向 etcd 等服务进行认证。因此，它不是 API Server 向 etcd 认证自身的正确选择。
- c: 由 etcd CA 签名的客户端证书是正确选择，因为这是 etcd 认证的常用方法。API Server 使用此客户端证书向 etcd 证明其身份，确保两个服务之间的安全通信。
- d: 与使用客户端证书相比，使用用户名和密码进行服务器认证的安全性较低。在此情况下，API Server 需要更强大的方法向 etcd 认证自身，因此用户名和密码不是正确选择。

---

### 004-Q51（multiple-choice）

**题目**：当 kube-apiserver 向 kubelet 发起连接时，kube-apiserver 会向 kubelet 出示哪种类型的证书来认证自身？

- a. 服务器证书
- b. 中间证书
- c. 根证书
- d. 客户端证书

**正确答案**：d

**选项解析**：
- a: 服务器证书由连接的接收端用于向调用方证明其身份。在此场景中，kubelet（接收方）使用其服务器证书向 API Server 证明自己是合法节点。
- b: 中间证书充当根 CA 与最终证书之间的桥梁，以增强安全性。虽然它们是握手期间“信任链”的一部分，但它们并不是 API Server 的主要身份证书。
- c: 根证书（CA）是用于签发和验证集群中所有其他证书的可信机构。它不是由 API Server 用来标识自身的，而是由 kubelet 用来验证 API Server 的证书是否合法。
- d: 当 API Server 发起连接时，它在请求中充当“客户端”。它必须向 kubelet 出示客户端证书，以证明其拥有在该节点上访问日志或执行命令的授权权限。

---

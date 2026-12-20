# KCSA Practice Test 1 · Kubernetes 集群组件安全 题目讲解材料

> 来源：KCSA Practice Test 中文题库（Kubernetes Cluster Component Security）。本组共 **10 题**，每题含题干、选项、正确答案、逐项解析与知识点详解。

## 本组题目清单

- T1-Q04：一位 DevOps 工程师正在排查服务账户令牌未自动挂载到 Pod 内部的问题。 哪个控制平面组件主要负责这些令牌的签名和生命周期管理？
- T1-Q11：为什么生产集群中的 etcd 必须始终进行静态加密？
- T1-Q16：哪个准入控制器确保 kubelet 只能访问与其特定节点上运行的 Pod 关联的 Secret 和 ConfigMap？
- T1-Q25：哪个审计级别会记录请求元数据、请求体和响应体（完全可见性）？
- T1-Q29：以下哪种认证协议受 Kubernetes API Server 原生支持，无需认证 Webhook 或认证代理即可集成？
- T1-Q30：一位安全工程师正在审计集群，以确保如果某个特定节点被攻破，攻击者无法访问其他节点上 Pod 所属的 Secret。 节点授权器（Node Authorizer）…
- T1-Q38：攻击者成功获取并读取 etcd 集群中所有敏感数据（包括 Secret）的最有效方式是什么？
- T1-Q43：Kubernetes 管理员需要确保特定命名空间中的所有工作负载严格遵守 "Restricted" 安全配置文件，防止任何容器以 root 身份运行。 在不安装…
- T1-Q47：哪个 Kubernetes 组件负责在修改 API 对象之前验证并授权请求？
- T1-Q49：哪个 Kubernetes 审计配置设置有助于最小化日志中的敏感数据泄露？

---

## 逐题内容

### T1-Q04（单选）

**题目**：一位 DevOps 工程师正在排查服务账户令牌未自动挂载到 Pod 内部的问题。
哪个控制平面组件主要负责这些令牌的签名和生命周期管理？

- a. kube-scheduler。
- b. 容器运行时接口（CRI）插件。
- c. 使用 TokenController 的 kube-controller-manager。
- d. kube-proxy 代理。
- e. kube-apiserver

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 调度器的唯一职责是监视尚未分配节点的新建 Pod，并为它们选择最合适的运行节点，与身份或令牌管理无关。
- b: CRI（如 containerd 或 CRI-O）负责在节点上拉取镜像以及启动/停止容器。它会使用 Kubernetes 提供的令牌，但不负责签名或管理这些令牌。
- c: 该组件运行TokenController，负责监视 ServiceAccount 的创建、生成关联的服务账户令牌，并管理其生命周期（包括删除）。
- d: 这是运行在每个节点上的网络代理，负责维护网络规则并为 Kubernetes Service 执行转发，与安全令牌签名完全无关。
- e: 虽然 API Server 在认证过程中会验证令牌并提供请求令牌的接口，但签名以及管理 ServiceAccount/Secret 关系的后台“繁重工作”是由 Controller Manager 处理的。

**知识点详解**：在 Kubernetes 中，服务账户为在 Pod 中运行的进程提供身份。当创建 Pod 时，它会自动分配一个 ServiceAccount（除非另有指定）。 
kube-controller-manager 是正确选项，因为它托管了 TokenController。这个特定的控制器循环是唯一承担“签名”职责的组件。

---

### T1-Q11（单选）

**题目**：为什么生产集群中的 etcd 必须始终进行静态加密？

- a. 因为调度器性能取决于加密密钥。
- b. 因为如果禁用加密，etcd 会以明文存储 Secret 等敏感数据。
- c. 因为没有 etcd 加密，kubelet 就无法向控制平面认证。
- d. 因为 CSI 驱动程序的操作需要加密。

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 错误。Kubernetes 调度器的性能由算法效率和集群规模决定，而不是由其读取数据的存储格式决定。事实上，启用加密会在解密/加密操作时增加少量 CPU 开销，因此不会提升性能。
- b: 正确。默认情况下，Kubernetes 将所有集群数据（包括 Secret 对象，如密码、令牌、密钥）以明文形式（经 base64 编码，但未加密）存储在 etcd 中。如果攻击者获得 etcd 备份文件或控制平面节点的物理磁盘访问权限，就能轻松读取集群中的每一个 Secret。启用静态加密可确保这些数据在磁盘上不可读。
- c: 错误。kubelet 认证依赖客户端证书（PKI）或引导令牌与 API Server 通信，该认证过程发生在网络层（TLS）。API Server 随后以加密还是未加密格式将数据存储在 etcd 中，对 kubelet 完全透明。
- d: 错误。容器存储接口（CSI）驱动程序为 Pod 管理持久卷。虽然 CSI 驱动程序可能使用 Secret 来挂载存储（如 AWS EBS 密钥），但驱动程序本身的运行在技术并不要求 etcd 加密。驱动程序只是向 API Server 请求 Secret，并不关心该 Secret 在后端磁盘上如何存储。

**知识点详解**：Etcd 是 Kubernetes 集群的“大脑”，存储着整个系统的状态。

一个常见的误解是 Kubernetes Secret 默认就是安全的。事实并非如此，它们只是 base64 编码的字符串。

漏洞所在：如果你获取了未加密 etcd 的快照，就等于拿到了王国的钥匙。

防御措施：在 API Server 中配置 EncryptionConfiguration 资源。

这相当于告诉 API Server：“在写入 etcd 之前，使用 AES-CBC 或 Secretbox 加密这些数据。”

“从 etcd 读取时，再将其解密。”

这确保了即使物理介质被盗，数据依然安全。

---

### T1-Q16（单选）

**题目**：哪个准入控制器确保 kubelet 只能访问与其特定节点上运行的 Pod 关联的 Secret 和 ConfigMap？

- a. PodSecurity
- b. NodeRestriction（Node Authorizer，节点授权器）
- c. AlwaysPullImages
- d. LimitRanger

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 该控制器在命名空间级别强制执行特定的安全标准（Privileged、Baseline 或 Restricted）。它确保 Pod 不使用禁止的功能（如主机网络或 root 权限），但不管理 kubelet 特定的数据访问。
- b: 这是正确答案。它限制 kubelet 访问或修改对象的能力，确保其只能检索与当前调度到其自身节点上的 Pod 明确绑定的 Secret 和 ConfigMap。
- c: 该控制器会修改每个新建 Pod，将 ImagePullPolicy 设置为 Always。它强制 kubelet 每次都重新认证并从镜像仓库拉取容器镜像，防止使用可能未经授权的本地缓存镜像。
- d: 该控制器管理命名空间内的资源约束，自动为 Pod 分配默认的 CPU/内存 requests 和 limits，并确保其处于为该特定命名空间定义的最小和最大边界内。

**知识点详解**：NodeRestriction 准入控制器是一项关键的安全特性，实现了最小权限原则。通过将 kubelet 的访问权限限制为其正在运行的 Pod 所需的资源（如 Secret），它防止了单个被攻破的节点被用来窃取整个集群的敏感数据。

---

### T1-Q25（单选）

**题目**：哪个审计级别会记录请求元数据、请求体和响应体（完全可见性）？

- a. Metadata
- b. Request
- c. RequestResponse
- d. None

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 仅记录高级别请求信息，如用户、时间戳和资源。不包含请求体或响应体。
- b: 记录请求元数据和请求体。不记录响应体。
- c: 记录请求元数据、完整请求体和完整响应体。提供完全可见性，但会增加存储和敏感性风险。
- d: 完全禁用匹配请求的审计。不记录元数据、请求或响应详情。

**知识点详解**：在 Kubernetes 审计中，RequestResponse 是最详细的审计级别。
它捕获谁做了什么、发送了什么以及API Server 返回了什么。
由于它可能记录 Secret 和大型负载，因此应当谨慎且有选择地使用。

---

### T1-Q29（单选）

**题目**：以下哪种认证协议受 Kubernetes API Server 原生支持，无需认证 Webhook 或认证代理即可集成？

- a. SAML
- b. Kerberos
- c. OpenID Connect (OIDC)
- d. LDAP

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 要在 Kubernetes 中使用 SAML，通常需要使用充当桥梁的外部代理或服务（如 Dex），或者自定义认证 Webhook。
- b: Kubernetes API Server 不原生支持 Kerberos。虽然它在传统企业环境中很常见，但将其与 Kubernetes 集成通常需要专用代理或定制开发。
- c: OIDC 是 Kubernetes API Server 作为内置（in-tree）插件原生支持的主要现代协议。它允许 API Server 使用公钥验证外部身份提供商（如 Google、Okta 或 Azure AD）签发的 JSON Web Token（JWT），从而验证身份。
- d: 要使用 LDAP 进行用户认证，通常会使用认证 Webhook 或身份提供商（如 Dex 或 Keycloak），由它向目录服务“讲” LDAP，并向 Kubernetes“讲” OIDC。

**知识点详解**：在 Kubernetes 中，API Server 包含多个内置认证模块。虽然存在静态密码文件和 X.509 证书等传统方法，但 OpenID Connect（OIDC） 是用于外部身份集成的标准“现代”原生插件。SAML 和 LDAP 等其他企业协议被有意排除在核心代码库之外，以保持 API Server 轻量，要求用户改用 Webhook 或代理。

---

### T1-Q30（单选）

**题目**：一位安全工程师正在审计集群，以确保如果某个特定节点被攻破，攻击者无法访问其他节点上 Pod 所属的 Secret。
节点授权器（Node Authorizer）如何处理对 Secret 和 ConfigMap 的访问？

- a. 授予 kubelet 对 kube-system 命名空间中所有 Secret 的全局读取权限。
- b. 只要拥有 system:node ClusterRole，kubelet 就可以读取任何 Secret。
- c. 只有当 Secret 和 ConfigMap 挂载到当前已调度并运行在该 kubelet 所在节点上的 Pod 时，kubelet 才能读取它们。
- d. kubelet 无法读取 Secret；必须仅通过环境变量经 API Server 传递。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 授予对 kube-system 命名空间的全局访问权限将是一个巨大的安全漏洞。如果某个节点被攻破，攻击者就能窃取整个集群的管理员令牌和敏感凭据。
- b: 虽然 kubelet 属于 system:nodes 组，但节点授权器是一种位于 RBAC 之上的特殊授权模式。它特意忽略宽泛的权限，并基于节点身份强制进行“按需知密”检查。
- c: 这是节点授权器逻辑的核心。它执行基于图的检查，确保 kubelet（通过 system:node: 凭据标识）只能访问当前调度到该特定节点上的 Pod 明确需要的 Secret、ConfigMap 和卷。
- d: 这在技术上是不正确的。kubelet 必须能够从 API Server 读取 Secret 数据，以便拉取 imagePullSecrets 或将 Secret 卷挂载到其管理的容器文件系统中。

**知识点详解**：节点授权器（Node Authorizer）（通常与 NodeRestriction 准入控制器配对使用）旨在限制节点被攻破的“爆炸半径”。通过验证节点与其托管 Pod 之间的关系，Kubernetes 确保被攻破的 kubelet 无法进入 API Server 下载本属于运行在另一台服务器上 Pod 的 Secret。
这在基础设施层面强制执行了最小权限原则。

---

### T1-Q38（单选）

**题目**：攻击者成功获取并读取 etcd 集群中所有敏感数据（包括 Secret）的最有效方式是什么？

- a. 获取运行 etcd 的宿主机服务器的物理访问权限或 root 权限。
- b. 监控并捕获 API Server 与 etcd 之间的网络流量。
- c. 使用被攻破的 Pod 对 API Server 执行暴力破解攻击。
- d. 访问工作节点上的 kubelet API 以请求 etcd 快照。

**正确答案**：a

**逐项解析（选项反馈）**：
- a: 这是“最佳”且最彻底的方式。如果攻击者拥有宿主机的 root 访问权限，他们可以绕过所有 Kubernetes RBAC，直接从磁盘读取原始数据库文件，或在本地使用 etcdctl 而无需外部凭据。
- b: 虽然在没有 TLS 的情况下可能有效，但它只允许攻击者查看被请求时的数据，无法像直接访问宿主机那样一次性获取整个数据库。
- c: 这是效率最低的方法。与直接访问数据库相比，API Server 具有速率限制以及认证/授权层（RBAC），使得“获取全部”数据极其困难。
- d: kubelet 运行在工作节点上，没有获取或管理 etcd 快照的权限或网络路径。etcd 仅限于控制平面访问。

**知识点详解**：在安全领域，“物理访问即完全访问”。由于 etcd 将数据存储在简单的基于文件的数据库中（通常在 /var/lib/etcd），获得宿主机 root 访问权限的攻击者可以直接复制数据库文件。即使 API Server 通过 RBAC 得到了完美保护也无关紧要，因为攻击者不是在跟 API 对话，而是在直接读取磁盘。这就是为什么 KCSA 强调静态加密和宿主机级加固是 etcd 的主要防御措施。

---

### T1-Q43（单选）

**题目**：Kubernetes 管理员需要确保特定命名空间中的所有工作负载严格遵守 "Restricted" 安全配置文件，防止任何容器以 root 身份运行。
在不安装第三方软件的情况下，应使用哪种原生 Kubernetes 机制来强制执行此策略？

- a. 部署带有 Gatekeeper 的 Open Policy Agent (OPA)
- b. 配置内置的 PodSecurity 准入控制器
- c. 依赖外部云原生生态系统安全工具
- d. 使用默认的“零配置”强制执行模式

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 虽然 OPA/Gatekeeper 是强制执行策略的强大方式，但它是第三方工具。Pod 安全标准可以使用内置功能强制执行，因此安装外部框架不是原生实现这一特定目标的主要或最简单方式。
- b: 自 Kubernetes v1.23 起，PodSecurity 准入控制器默认启用。管理员只需向命名空间添加特定标签，即可强制执行三种 Pod 安全标准（Privileged、Baseline 和 Restricted）。
- c: 此说法是错误的，因为 Kubernetes 具有原生的内置解决方案。实施基本安全标准不需要外部工具。
- d: 虽然这些标准由 Kubernetes 定义，但默认并未强制执行。你必须使用强制级别明确标记命名空间（例如 pod-security.kubernetes.io/enforce: restricted），集群才会开始阻止不合规的 Pod。

**知识点详解**：Pod 安全标准（PSS）定义了三个不同的安全级别——Privileged、Baseline 和 Restricted——以简化集群安全。为了应用这些标准，Kubernetes 使用 PodSecurity 准入控制器。管理员无需编写复杂代码或安装外部插件，只需为命名空间添加标签。当用户尝试部署 Pod 时，准入控制器会根据标签中定义的级别检查 Pod 配置；如果检查失败（例如尝试在 "Restricted" 命名空间中运行特权容器），请求将被自动拒绝。

---

### T1-Q47（单选）

**题目**：哪个 Kubernetes 组件负责在修改 API 对象之前验证并授权请求？

- a. Etcd
- b. API Server
- c. KubeProxy
- d. 调度器

**正确答案**：b

**逐项解析（选项反馈）**：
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

### T1-Q49（单选）

**题目**：哪个 Kubernetes 审计配置设置有助于最小化日志中的敏感数据泄露？

- a. 完全禁用审计日志，避免在任何地方写入 Secret。
- b. 将审计策略级别设置为 Metadata
- c. 将审计日志写入 Pod 的 emptyDir，以实现安全加密访问。
- d. 启用详细 kubelet 日志，替代 API 审计日志。

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 虽然这在技术上防止了泄露，但它移除了所有取证能力。审计日志是集群的“黑匣子”，记录了每个用户和组件采取的每项操作。禁用它们几乎违反了所有安全合规标准（CIS、PCI-DSS、SOC2），因为你失去了检测攻击或调查事件的能力。
- b: Kubernetes 审计策略允许你定义记录内容的规则。你可以将审计级别设置为 Metadata（仅记录谁/什么/何时），而不是 RequestResponse（记录完整数据体）。具体来说，对于 Secret 或 ConfigMap 等敏感资源，你应配置策略省略 requestBody，以便实际 Secret 负载不会以明文形式出现在日志文件中。
- c: emptyDir 卷是临时的，其数据会在 Pod 被删除时删除。审计日志必须是持久且不可变的，以便进行取证分析。将其写入临时存储，会在 API Server 崩溃或节点重启时面临丢失关键安全证据的风险。
- d: kubelet 日志（在工作节点上）显示容器生命周期事件，但不捕获高级别的 API 意图（例如“用户 Alice 更新了 Deployment X”）。它们不能替代 API Server 审计日志。此外，详细日志通常会增加噪音，而无法提供审计所需的结构化安全上下文。

**知识点详解**：Kubernetes 审计日志按时间顺序记录由单个用户、管理员或系统组件触发的操作序列。
风险：如果你记录了 create Secret 请求的完整请求体，该请求内的密码/令牌将以明文形式写入日志文件。
修复方法：  为 secrets 资源设置 level: Metadata。
这确保你知道谁访问了 Secret 以及何时访问，而不会泄露 Secret 本身。

---

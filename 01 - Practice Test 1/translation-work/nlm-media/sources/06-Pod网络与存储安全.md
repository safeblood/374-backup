# KCSA 06 Pod网络与存储安全（Pod, Network & Storage Security）

> 来源：KCSA Practice Test 中文题库。本材料聚焦 **Pod网络与存储安全** 知识域，共 48 道相关题目。

## 一、核心知识点

PSS 三级标准（Privileged/Baseline/Restricted）与 PSA 命名空间标签、集群默认扁平网络、`NetworkPolicy`（默认拒绝、Ingress/Egress、`podSelector`、`namespaceSelector`、`ipBlock`）、CNI 插件兼容性（Flannel）、云元数据服务（`169.254.169.254`）、Service Mesh 严格 mTLS、Secrets 静态加密与卷挂载 vs 环境变量、PV/PVC `reclaimPolicy`（`Retain`/`Delete`）与 `Released` 状态

## 二、题库真题与解析

### 001-Q10（multiple-choice）

**题目**：Kubernetes 中 Pod 安全标准（PSS）的主要目的是什么？

- a. 分配节点标签以实现拓扑感知调度。
- b. 对 Pod 规范强制执行基线和受限安全控制。
- c. 配置服务间查询的 DNS 策略。
- d. 加密容器镜像内部存储的数据。

**正确答案**：b

**选项解析**：
- a: 错误。节点标签和拓扑感知调度与 Kubernetes 调度器和节点亲和性规则相关（例如确保 Pod 运行在 zone-a），它们控制 Pod 落在何处，而不是 Pod 配置中允许具有哪些安全设置。
- b: 正确。Pod 安全标准（PSS）定义了三种覆盖安全范围策略（Privileged、Baseline、Restricted），由 Pod 安全准入（PSA）控制器用于验证 Pod 规范。例如，"Restricted" 标准明确禁止 hostPath 卷、特权模式和以 root 运行，确保 Pod 在被接受前达到最低安全卫生标准。
- c: 错误。DNS 策略（如 ClusterFirst 或 Default）管理 Pod 如何解析域名。虽然对连接性很重要，但 PSS 关注的是加固 Pod 的隔离和权限级别（例如防止容器逃逸），而不是其网络域名解析策略。
- d: 错误。PSS 评估的是 Pod 对象定义（YAML），不检查容器镜像本身的二进制内容。镜像加密（如 OCI 镜像加密）是独立的供应链问题，由容器运行时（如 containerd）和镜像仓库在 Pod 启动之前处理。

**知识点详解**：Pod 安全标准（PSS）是已弃用的 PodSecurityPolicy（PSP）的继任者，提供了一种清晰、标准化的方式来回答：“这个 Pod 可以安全运行吗？”

Privileged：不受限制。（面向 CNI 插件等系统组件）

Baseline：最低限度限制。（阻止 hostNetwork 等已知权限提升，但允许大多数应用程序）

Restricted：高度限制。（强制执行最佳实践，如 runAsNonRoot、丢弃权能以及要求 seccomp）

通过命名空间标签应用这些标准（例如 pod-security.kubernetes.io/enforce: restricted），管理员可以立即将集群的大部分区域锁定，防范常见配置攻击。

---

### 001-Q11（multiple-choice）

**题目**：为什么生产集群中的 etcd 必须始终进行静态加密？

- a. 因为调度器性能取决于加密密钥。
- b. 因为如果禁用加密，etcd 会以明文存储 Secret 等敏感数据。
- c. 因为没有 etcd 加密，kubelet 就无法向控制平面认证。
- d. 因为 CSI 驱动程序的操作需要加密。

**正确答案**：b

**选项解析**：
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

### 001-Q19（multiple-choice）

**题目**：默认情况下，Kubernetes 集群中 Pod 之间的网络行为是什么？

- a. 拒绝所有流量（零信任）。
- b. 允许所有流量（扁平网络）。
- c. 仅允许同一命名空间内的流量。
- d. 仅允许到 API Server 的流量

**正确答案**：b

**选项解析**：
- a: Kubernetes 默认不采用“默认拒绝”姿态。虽然零信任是安全最佳实践，但需要手动实施 NetworkPolicy 来限制流量。
- b: 默认情况下，Kubernetes 使用扁平网络模型，所有 Pod 都可以相互通信。
这适用于跨命名空间通信，除非受到 NetworkPolicy 限制。
- c: 命名空间隔离默认不意味着网络隔离。除非有策略限制，否则不同命名空间中的 Pod 仍然可以通信。
- d: Pod 可以与任何其他 Pod 或外部服务通信，而不仅仅是 API Server。API Server 访问与默认 Pod 网络行为无关。

---

### 001-Q2（multiple-choice）

**题目**：Enterprise Corp 已决定实施 Pod 安全准入（PSA）“restricted”策略。这有助于缓解哪类风险？

- a. 对云服务商加密密钥的非受控访问。
- b. 因不安全的 Pod 配置（例如以 root 身份运行）导致的容器逃逸。
- c. 因缺少 OpenID Connect（OIDC）配置而导致 API Server 访问不安全。
- d. 不同命名空间中的 Pod 之间通信不安全。

**正确答案**：b

**选项解析**：
- a: PSA 是 Kubernetes 内部的机制。访问云加密密钥（如 AWS KMS）由云 IAM 角色或 Kubernetes Secret/CSI 驱动程序处理，而不是由 Pod 准入策略处理。
- b: “restricted”配置文件强制要求容器必须以非 root 用户运行，从而降低了被攻破的容器获取底层节点 root 访问权限的风险。
- c: OIDC 与认证：这涉及身份与访问管理（IAM），以及用户或服务如何向 Kubernetes API Server 证明自身身份。Pod 安全准入（PSA）是一种准入控制器，它不关心你是谁（认证），也不关心你被允许执行什么操作（授权/RBAC）；它只关心 Pod 在获准于集群上运行之前的配置形态。
- d: 这是一个网络相关问题。PSA 不关心流量，只关心 Pod 的配置。要阻止 Pod 之间互相通信，应使用 NetworkPolicy。

**知识点详解**：Pod 安全准入（PSA）是 Kubernetes 内置的准入控制器，用于强制执行 Pod 安全标准（PSS）中定义的安全标准。这些标准分为三个级别：

Privileged：不受限制；实际上允许已知的权限提升（用于系统控制器）。

Baseline：最低限度限制；防止已知的权限提升，但允许常见的容器配置。

Restricted：严格限制；遵循当前 Pod 加固的最佳实践（例如，必须以非 root 运行、无权能、严格的 seccomp 配置文件）。

通过应用“restricted”策略，你实际上是在“锁定”Pod，确保即使内部应用程序被攻破，攻击者进行横向移动或影响底层节点的能力也非常有限。

---

### 001-Q20（multiple-choice）

**题目**：在 NetworkPolicy 中，ingress 规则控制什么？

- a. 所选 Pod 的出站流量。
- b. 进入所选 Pod 的入站流量。
- c. 节点与互联网之间的流量。
- d. 到 Kubernetes API 的流量

**正确答案**：b

**选项解析**：
- a: 这描述的是 egress（出站）规则，用于管理 Pod 如何连接到外部目标或其他内部服务。
- b: 这是 ingress（入站）的正确功能，定义了哪些 CIDR 块、命名空间或 Pod 可以访问目标 Pod。
- c: NetworkPolicy 在 Pod 级别（第 3/4 层）运行，不管理宿主机级别或节点到互联网的路由。
- d: 如果 Pod 需要访问 API Server，通常通过特定的 egress 规则来管理对 API 的访问。

---

### 001-Q21（multiple-choice）

**题目**：以下哪项是服务网格的关键特性？

- a. 管理节点硬件。
- b. 为服务间安全通信提供 mTLS（双向 TLS）。
- c. 扫描容器镜像中的漏洞。
- d. 管理 RBAC 用户。

**正确答案**：b

**选项解析**：
- a: 服务网格运行在软件/应用层；管理物理或虚拟硬件是云服务商或 hypervisor（虚拟机管理程序）的职责。
- b: 这是核心特性之一；网格可以在无需修改应用程序代码的情况下，自动加密服务之间的流量，并使用证书验证身份。
- c: 该任务属于容器镜像仓库扫描器或 CI/CD 安全工具，它们检查的是镜像的文件系统，而不是实时网络流量。
- d: RBAC（基于角色的访问控制）管理 Kubernetes API 内的用户权限。

---

### 001-Q22（multiple-choice）

**题目**：如果你的 CNI 插件（如 Flannel）不支持 NetworkPolicy，当你创建 NetworkPolicy 对象时会发生什么？

- a. API Server 拒绝该对象。
- b. 策略被接受，但被忽略/未强制执行。
- c. 集群崩溃。
- d. 自动安装兼容的 CNI。

**正确答案**：b

**选项解析**：
- a: API Server 仅检查 NetworkPolicy 对象在语法上是否正确并符合 Kubernetes 模式。由于 NetworkPolicy 是 Kubernetes API 的标准组成部分，即使没有控制器来执行它，服务器也会验证并将其存储在 etcd 中。
- b: Kubernetes 遵循“控制器模式”，API Server 存储期望状态，由提供商（CNI）负责实现。如果 CNI 插件（如 Flannel）缺少将这些策略转换为防火墙规则的逻辑，该对象在系统中存在，但对流量没有任何影响。
- c: Kubernetes 被设计为解耦架构；特定功能控制器的故障或缺失不会影响核心系统的稳定性。Pod 将继续正常通信（通常处于“默认允许”状态），集群保持运行。
- d: Kubernetes 不管理或自动安装 CNI。安装或更改 CNI 是由管理员手动驱动的操作。

**知识点详解**：在 Kubernetes 中，NetworkPolicy 是一个声明式 API 对象。
如果你的 CNI 插件不支持 NetworkPolicy，Kubernetes 仍会接受该对象——但不会强制执行任何流量限制。
安全行为完全取决于 CNI 的能力，而不是 API Server。

---

### 001-Q33（multiple-choice）

**题目**：在安全审查期间，你发现 Pod 可以访问云服务商的内部节点元数据服务，以检索敏感的实例信息。 
管理员可以采取哪种方法来阻止来自 Pod 的此类流量？

- a. 在硬件防火墙层面为整台服务器阻止它
- b. 关闭节点元数据服务
- c. 使用 NetworkPolicy 阻止访问
- d. 使用准入控制器插件阻止

**正确答案**：c

**选项解析**：
- a: 底层工作节点可能需要访问节点元数据服务。更好的方法是在不需要访问的特定 Pod 上仅阻止该访问。
- b: 虽然高度安全，但这通常“矫枉过正”，并可能破坏集群本身。底层节点和各种系统代理（如 CNI 或 CSI 驱动程序）通常需要访问这些元数据才能正常工作，因此完全关闭它很可能导致节点故障。
- c: 这是正确的方法。通过定义 Kubernetes NetworkPolicy 并设置 egress 规则，你可以专门拒绝应用程序 Pod 到 169.254.169.254 IP 地址的流量，同时仍允许必要的系统流量通过。
- d: 准入控制器管理集群中什么可以被创建，而不是运行时流量如何流动。虽然你可以使用准入控制器强制所有 Pod 具有特定的 NetworkPolicy，但插件本身并不“阻止”网络流量，它只强制执行配置。

**知识点详解**：在云环境中，元数据服务提供敏感信息，包括节点身份与访问管理（IAM）角色的临时凭据。
为解决此问题，管理员使用NetworkPolicy，因为它们在集群内充当分布式防火墙。通过对特定命名空间或标签应用策略，你可以将应用程序 Pod“沙箱化”。
大多数安全加固的集群会实施“默认拒绝”的 egress 策略，然后仅明确允许必要的流量，从而有效切断所有非系统 Pod 到 169.254.169.254 的路由。

---

### 001-Q38（multiple-choice）

**题目**：攻击者成功获取并读取 etcd 集群中所有敏感数据（包括 Secret）的最有效方式是什么？

- a. 获取运行 etcd 的宿主机服务器的物理访问权限或 root 权限。
- b. 监控并捕获 API Server 与 etcd 之间的网络流量。
- c. 使用被攻破的 Pod 对 API Server 执行暴力破解攻击。
- d. 访问工作节点上的 kubelet API 以请求 etcd 快照。

**正确答案**：a

**选项解析**：
- a: 这是“最佳”且最彻底的方式。如果攻击者拥有宿主机的 root 访问权限，他们可以绕过所有 Kubernetes RBAC，直接从磁盘读取原始数据库文件，或在本地使用 etcdctl 而无需外部凭据。
- b: 虽然在没有 TLS 的情况下可能有效，但它只允许攻击者查看被请求时的数据，无法像直接访问宿主机那样一次性获取整个数据库。
- c: 这是效率最低的方法。与直接访问数据库相比，API Server 具有速率限制以及认证/授权层（RBAC），使得“获取全部”数据极其困难。
- d: kubelet 运行在工作节点上，没有获取或管理 etcd 快照的权限或网络路径。etcd 仅限于控制平面访问。

**知识点详解**：在安全领域，“物理访问即完全访问”。由于 etcd 将数据存储在简单的基于文件的数据库中（通常在 /var/lib/etcd），获得宿主机 root 访问权限的攻击者可以直接复制数据库文件。即使 API Server 通过 RBAC 得到了完美保护也无关紧要，因为攻击者不是在跟 API 对话，而是在直接读取磁盘。这就是为什么 KCSA 强调静态加密和宿主机级加固是 etcd 的主要防御措施。

---

### 001-Q43（multiple-choice）

**题目**：Kubernetes 管理员需要确保特定命名空间中的所有工作负载严格遵守 "Restricted" 安全配置文件，防止任何容器以 root 身份运行。 
在不安装第三方软件的情况下，应使用哪种原生 Kubernetes 机制来强制执行此策略？

- a. 部署带有 Gatekeeper 的 Open Policy Agent (OPA)
- b. 配置内置的 PodSecurity 准入控制器
- c. 依赖外部云原生生态系统安全工具
- d. 使用默认的“零配置”强制执行模式

**正确答案**：b

**选项解析**：
- a: 虽然 OPA/Gatekeeper 是强制执行策略的强大方式，但它是第三方工具。Pod 安全标准可以使用内置功能强制执行，因此安装外部框架不是原生实现这一特定目标的主要或最简单方式。
- b: 自 Kubernetes v1.23 起，PodSecurity 准入控制器默认启用。管理员只需向命名空间添加特定标签，即可强制执行三种 Pod 安全标准（Privileged、Baseline 和 Restricted）。
- c: 此说法是错误的，因为 Kubernetes 具有原生的内置解决方案。实施基本安全标准不需要外部工具。
- d: 虽然这些标准由 Kubernetes 定义，但默认并未强制执行。你必须使用强制级别明确标记命名空间（例如 pod-security.kubernetes.io/enforce: restricted），集群才会开始阻止不合规的 Pod。

**知识点详解**：Pod 安全标准（PSS）定义了三个不同的安全级别——Privileged、Baseline 和 Restricted——以简化集群安全。为了应用这些标准，Kubernetes 使用 PodSecurity 准入控制器。管理员无需编写复杂代码或安装外部插件，只需为命名空间添加标签。当用户尝试部署 Pod 时，准入控制器会根据标签中定义的级别检查 Pod 配置；如果检查失败（例如尝试在 "Restricted" 命名空间中运行特权容器），请求将被自动拒绝。

---

### 002-Q13（multiple-choice）

**题目**：在“Pod 安全标准”（PSS）背景下，“Baseline”配置代表什么？

- a. 最严格的策略，要求只读根文件系统。
- b. 一种限制最小的策略，在允许常见容器配置的同时，防止已知的权限提升。
- c. 允许不受限制的特权容器的策略。
- d. 禁用所有网络的策略。

**正确答案**：b

**选项解析**：
- a: 错误。'Restricted' 配置是加固策略。它要求只读根文件系统、丢弃所有权能，并以非 root 用户运行。它最安全，但也最难采用。
- b: 正确。'Baseline' 配置旨在易于采用。它阻止已知的权限提升（如 hostPath、hostNetwork 和特权容器），但允许常见的容器行为（如以 root 身份运行）。它在通用工作负载的安全性与兼容性之间取得了平衡。
- c: 错误。'Privileged' 配置是敞开的大门。它允许不受限制的访问，实际上禁用了安全检查。这只适用于可信的基础设施组件（如 CNI 插件），不适用于通用工作负载。
- d: 错误。PSS 控制 Pod 的安全上下文（权限、访问控制）。它不会禁用网络；网络限制由 NetworkPolicy 处理。

**知识点详解**：Baseline 是通用集群推荐的起点，在安全默认设置与易用性/兼容性之间取得了平衡。

---

### 002-Q22（multiple-choice）

**题目**：你正在部署一个微服务应用，其中 Service A 必须通过内部网络与 Service B 通信。 
使用 Istio 等服务网格，你可以启用哪项功能来确保这些 Pod 之间的所有流量都经过加密和认证？

- a. 内核隔离
- b. RBAC 管理
- c. 磁盘加密
- d. mTLS（双向 TLS）

**正确答案**：d

**选项解析**：
- a: 这是底层容器运行时或操作系统安全问题（例如使用 gVisor 或 Kata Containers）。服务网格运行在应用/网络层，而不是操作系统内核层。
- b: 
- c: 这是存储级安全功能（静态数据）。服务网格管理网络流量（传输中的数据），不处理数据在物理或虚拟驱动器上的加密方式。
- d: 服务网格使用 Sidecar 代理自动处理服务之间的“握手”。这确保客户端和服务器都验证彼此的证书，在不更改应用代码的情况下提供传输中的加密。

**知识点详解**：服务网格（如 Istio 或 Linkerd）充当服务间通信的专用基础设施层。对于学习者，请记住服务网格安全的这三大支柱：
可观测性：你可以获得谁在与谁通信的清晰视图。
认证（mTLS）：网格自动向每个 Pod 颁发证书。这将“明文”通信转变为加密流量，防止集群内的“中间人”攻击。
授权：一旦通过 mTLS 证明了身份，网格就可以实施细粒度策略（例如，“允许 Service A 向 Service B 发起 GET 请求，但不允许 POST”）。

---

### 002-Q27（multi-select）

**题目**：云原生架构师正在实施服务网格（如 Istio 或 Linkerd）来管理复杂的微服务架构。 
以下哪些结果代表了此实施的主要战略优势？（选择所有适用项）

- a. 通过集成的指标、日志记录和分布式追踪实现可观测性
- b. 在所有服务间调用中普遍降低网络延迟
- c. 降低集群管理所需的操作复杂性和专业知识要求
- d. 默认使用双向 TLS（mTLS）强化“零信任”模型

**正确答案**：a, d

**选项解析**：
- a: 
- b: 实际上，服务网格会引入少量延迟，因为每个请求都必须经过额外的代理（Sidecar）。虽然为了获得的功能这种权衡通常是值得的，但“降低延迟”并不是优势。
- c: 实施和维护服务网格实际上增加了操作开销。配置、更新和排查额外的控制平面及 Sidecar 代理故障需要专门的知识。
- d: 服务网格可以自动加密所有服务间流量，并使用证书验证身份，确保即使网络被攻破，数据仍然安全，未授权的服务也无法相互通信。

**知识点详解**：服务网格是专为处理服务间通信而设计的专用基础设施层。它的核心价值在于将应用的操作需求（安全性、可靠性和可观测性）与应用的实际代码解耦。 
通过使用“Sidecar”模式，它提供了一种在集群中一致管理流量的方式，无需开发人员修改任何一行应用代码即可实现 mTLS 加密和金丝雀部署等功能。

---

### 002-Q28（multiple-choice）

**题目**：安全审计员发现，生产应用通过环境变量接收其数据库凭据。 
以下哪种风险能证明建议将这些凭据迁移到卷挂载的 Secret 是合理的？

- a. 内部 Pod 间通信期间发生“中间人”攻击的可能性
- b. 凭据在应用崩溃日志和堆栈跟踪中泄露
- c. 集群范围的 DNS 污染和服务发现失败的风险增加
- d. 过度消耗控制平面 etcd 存储资源

**正确答案**：b

**选项解析**：
- a: 中间人攻击可通过网络加密（如 mTLS）来缓解。虽然环境变量存在安全风险，但它们影响的是单个 Pod 的“静态”或“内存中”状态，而不是两个不同 Pod 之间的数据传输。
- b: 许多 Web 框架和错误报告工具  会在发生未处理异常时捕获进程的整个“环境”。如果机密信息以环境变量存储，它很可能会包含在明文堆栈跟踪或错误日志中，而这些日志通常可被更广泛的开发人员群体访问，并存储在外部日志平台上。
- c: 用于注入机密信息的方法（环境变量与卷）对集群的 CoreDNS 或其解析服务名称的能力没有技术影响。
- d: 环境变量和卷挂载都从存储在 etcd 中的同一个 Kubernetes Secret 对象中提取数据。切换注入方法不会改变 etcd 数据库本身的存储占用。

---

### 002-Q3（multiple-choice）

**题目**：在 Kubernetes 网络中，不定义“默认拒绝”（Default Deny）NetworkPolicy 有什么风险？

- a. 默认情况下，所有 Pod 都可以与集群中的其他所有 Pod 通信。
- b. Pod 无法与互联网通信。
- c. API Server 无法连接到工作节点。
- d. 所有服务的 DNS 解析都会失败。

**正确答案**：a

**选项解析**：
- a: 正确。Kubernetes 默认采用“扁平网络”模型，这意味着任何 Pod 都可以发起与集群中任何其他 Pod 的连接，无论命名空间如何。如果没有“默认拒绝”策略，攻陷了一个简单前端 Web 服务器的攻击者就能立即扫描并攻击敏感的后端数据库或内部服务。
- b: 错误。对互联网的访问通常由集群的出站网关或 NAT 配置控制，而非仅由内部 NetworkPolicy 控制。虽然策略可以阻止互联网访问，但缺少策略并不会切断互联网连接。
- c: 错误。控制平面（API Server）与工作节点之间的通信通过基础设施网络（主机网络）进行。NetworkPolicy 主要管理 Pod 之间的通信（覆盖网络）。
- d: 错误。DNS 解析是一项默认启用的关键集群服务。NetworkPolicy 用于限制流量；没有策略意味着允许流量。因此，不定义策略反而能确保 DNS 完全正常工作。

**知识点详解**：“默认拒绝”策略是零信任网络的基础，确保仅允许明确列入白名单的流量。

---

### 002-Q32（multiple-choice）

**题目**：在 Kubernetes 网络中，不定义“默认拒绝”（Default Deny）NetworkPolicy 有什么风险？

- a. 默认情况下，所有 Pod 都可以与集群中的其他所有 Pod 通信。
- b. Pod 无法与互联网通信。
- c. API Server 无法连接到工作节点。
- d. 所有服务的 DNS 解析都会失败。

**正确答案**：a

**选项解析**：
- a: 正确。Kubernetes 默认采用“扁平网络”模型，这意味着任何 Pod 都可以发起与集群中任何其他 Pod 的连接，无论命名空间如何。如果没有“默认拒绝”策略，攻陷了一个简单前端 Web 服务器的攻击者就能立即扫描并攻击敏感的后端数据库或内部服务。
- b: 错误。对互联网的访问通常由集群的出站网关或 NAT 配置控制，而非仅由内部 NetworkPolicy 控制。虽然策略可以阻止互联网访问，但缺少策略并不会切断互联网连接。
- c: 错误。控制平面（API Server）与工作节点之间的通信通过基础设施网络（主机网络）进行。NetworkPolicy 主要管理 Pod 之间的通信（覆盖网络）。
- d: 错误。DNS 解析是一项默认启用的关键集群服务。NetworkPolicy 用于限制流量；没有策略意味着允许流量。因此，不定义策略反而能确保 DNS 完全正常工作。

---

### 002-Q33（multiple-choice）

**题目**：为什么在云环境中限制访问 Kubernetes“元数据服务”（例如 169.254.169.254）至关重要？

- a. 元数据服务包含整个 etcd 数据库备份。
- b. 元数据服务通常托管敏感的实例凭据，可能被攻陷的 Pod 窃取。
- c. 元数据服务控制 Kubernetes 调度器逻辑。
- d. 元数据服务存储容器镜像。

**正确答案**：b

**选项解析**：
- a: etcd 备份是关键数据，但它们通常存储在对象存储（如 S3）或本地磁盘卷上。它们不通过实例元数据 API 提供。
- b: 元数据服务允许云实例检索自己的配置，包括临时 IAM 凭据（角色）。如果攻陷的 Pod 能查询此 IP，它就能检索分配给底层工作节点的 IAM 凭据。这通常授予广泛的权限（如访问 S3 存储桶或 ECR），使攻击者能够从集群转向云账户。
- c: Kubernetes 调度器逻辑运行在控制平面（主节点）上。元数据服务是云服务商为虚拟机实例提供的实用工具。调度器不运行在元数据服务上，也不控制它。
- d: 容器镜像存储在容器注册表（如 ECR、GCR 或 Docker Hub）中。元数据服务提供基于文本的配置数据（userdata、IP、区域、IAM 密钥），而不是容器镜像的二进制存储。

---

### 002-Q37（multiple-choice）

**题目**：严格 mTLS  模式在 Istio  等服务网格中有什么安全优势？

- a. 确保服务之间的所有流量都经过加密和认证，拒绝任何明文连接。
- b. 加密存储在持久卷（PersistentVolume）上的数据。
- c. 强制所有服务使用 HTTP/2 协议。
- d. 充当防火墙，阻止外部互联网访问。

**正确答案**：a

**选项解析**：
- a: 正确。双向 TLS（mTLS）确保两件事：加密（机密性）和身份验证（真实性）。在“Strict”模式下，代理会拒绝任何未提供有效客户端证书的连接。这有效阻止了未授权的内部流量，因为即使被攻陷的 Pod 也无法与服务通信，除非它持有有效的签名身份证书。
- b: 持久卷是存储资源。静态数据（存储）加密由存储提供商或磁盘加密处理。服务网格运行在网络层（第 7 层），而非存储层。
- c: 虽然服务网格经常利用 HTTP/2（和 gRPC）来提高性能和多路复用能力，但切换到“Strict”模式是一项安全决策，而非协议优化。协议是载体；mTLS 是护甲。
- d: 错误。控制外部互联网访问是出站网关或防火墙的职责。严格 mTLS 专注于网格内部的 East-West 流量（服务到服务），确保内部微服务仅通过加密证明相互信任。

---

### 002-Q42（multiple-choice）

**题目**：集群管理员希望锁定一个命名空间，使 Pod 不接受任何入站流量，除非稍后明确允许。
哪个 NetworkPolicy 配置能正确实施该命名空间中所有入站流量的默认拒绝？

- a. podSelector: {}, policyTypes: ["Ingress"]
- b. podSelector: {}, policyTypes: ["Egress"]
- c. podSelector: { matchLabels: { app: "deny" } }, policyTypes: ["Ingress"]
- d. podSelector: {}, policyTypes: ["Ingress", "Egress"]

**正确答案**：a

**选项解析**：
- a: 空的 podSelector 匹配命名空间中的所有 Pod。定义 Ingress 而不带任何允许规则，将使所有入站流量处于默认拒绝状态。
- b: 此配置仅影响出站流量。入站流量仍然完全开放。
- c: 只有带有 app=deny 标签的 Pod 受到保护。命名空间中的其他 Pod 仍会接受入站流量。
- d: 这为入站和出站都实施了默认拒绝。虽然有效，但范围比要求更广，并不代表仅限入站的默认拒绝。

**知识点详解**：命名空间范围的入站默认拒绝通过选择所有 Pod（使用 podSelector: {}）并指定 policyTypes: ["Ingress"] 而不定义任何 ingress 规则来实现。从那时起，所有入站流量都必须使用额外的 NetworkPolicy 显式允许。

---

### 002-Q43（multiple-choice）

**题目**：应仅允许带有 app=backend 标签的 Pod 发起指向带有 app=db 标签的 Pod 的出站连接。
必须阻止后端 Pod 的所有其他出站流量。
哪个策略能正确实施这一点？

- a. podSelector: { matchLabels: { app: db } }, policyTypes: ["Ingress"], ingress: [{ from: [{ podSelector: { matchLabels: { app: backend } } }] }]
- b. podSelector: { matchLabels: { app: backend } }, policyTypes: ["Egress"], egress: [{ to: [{ podSelector: { matchLabels: { app: db } } }] }]
- c. podSelector: {}, policyTypes: ["Egress"], egress: [{ to: [{ podSelector: { matchLabels: { app: db } } }] }]
- d. podSelector: { matchLabels: { app: backend } }, policyTypes: ["Ingress"]

**正确答案**：b

**选项解析**：
- a: 此策略控制到 db Pod 的入站流量，而不是后端 Pod 的出站流量。
虽然它限制了谁可以与数据库通信，但它不限制后端 Pod 的出站流量。
后端 Pod 仍然可以自由发起指向其他地方的连接。
- b: 该策略选中后端 Pod（使用 podSelector）。
policyTypes: ["Egress"] 确保出站流量规则得到执行。
egress.to.podSelector 显式仅允许到 db Pod 的流量。
由于没有其他出站规则，所有其他出站流量默认被拒绝
- c: 空的 podSelector 会将此规则应用于命名空间中的所有 Pod。
这会在无意中限制后端 Pod 之外的工作负载的出站流量。
虽然在功能上具有限制性，但它不符合仅针对后端 Pod 的要求。
- d: 此策略执行入站规则，而不是出站规则。
由于没有出站策略选中后端 Pod，它们的出站流量保持完全开放。
它未能满足控制后端出站流量的核心要求。

---

### 002-Q45（multiple-choice）

**题目**：安全团队希望确保在 dev 命名空间中创建的所有 Pod 都严格符合 Restricted Pod 安全标准，不合规的 Pod 必须在准入时被阻止。

哪个命名空间标签能正确实施此行为？

- a. pod-security.kubernetes.io/warn: restricted
- b. pod-security.policy: restricted
- c. pod-security.kubernetes.io/enforce: restricted
- d. pod-security.kubernetes.io/audit: restricted

**正确答案**：c

**选项解析**：
- a: warn 模式不会阻止不合规的 Pod。
它只生成警告，同时仍允许创建 Pod。
适用于迁移期间的可观测性，不适用于强制执行。
- b: Pod 安全准入控制器无法识别此标签。
它类似于已弃用的 PodSecurityPolicy 机制，该机制已不再受支持。
- c: enforce 模式会主动拒绝创建违反指定标准的 Pod。
使用 restricted 会应用最严格的 Pod 安全标准。
这保证了 dev 命名空间在准入时的合规性。
- d: audit 模式在审计日志中记录策略违规行为。
它不会阻止 Pod 被创建。
用于可观测性和事后分析。

**知识点详解**：要严格应用 Restricted Pod 安全标准并阻止不合规的工作负载，必须为命名空间添加标签
pod-security.kubernetes.io/enforce: restricted。
只有 enforce 模式提供硬性准入控制；warn 和 audit 是仅提供可见性的模式。

---

### 002-Q47（multiple-choice）

**题目**：平台团队正在评估不同的 Pod 安全标准（PSS）配置，希望兼顾安全性和易用性。
Baseline 配置代表什么？

- a. 最严格的策略，要求只读根文件系统。
- b. 一种限制最小的策略，在允许常见容器配置的同时，防止已知的权限提升。
- c. 允许不受限制的特权容器的策略。
- d. 禁用所有网络的策略。

**正确答案**：b

**选项解析**：
- a: Baseline 不强制要求只读根文件系统或最强的加固控制。
- b: Baseline 配置旨在阻止众所周知的危险行为（例如特权容器、主机网络）。
同时，它允许大多数标准容器用例，而无需大量重构。
它通常用作通用工作负载的默认安全基线。
- c: 允许不受限制的特权容器违背了 Pod 安全标准的目标。
即使在 Baseline 配置中，也明确禁止此类行为。
- d: Pod 安全标准不控制网络行为。
网络由 CNI 插件和 NetworkPolicy 管理，而不是 PSS 配置。

**知识点详解**：Baseline Pod 安全标准提供了均衡的安全级别：它防止常见且众所周知的权限提升技术，同时仍然支持大多数典型的容器化应用，而不会施加过多限制。

---

### 002-Q7（multiple-choice）

**题目**：使用服务网格（如 Istio 或 Linkerd）时，“Strict（严格）mTLS”模式有什么安全优势？

- a. 确保服务之间的所有流量都经过加密和认证，拒绝任何明文连接。
- b. 加密存储在持久卷（PersistentVolume）上的数据。
- c. 强制所有服务使用 HTTP/2 协议。
- d. 充当防火墙，阻止外部互联网访问。

**正确答案**：a

**选项解析**：
- a: 正确。双向 TLS（mTLS）确保两件事：加密（机密性）和身份验证（真实性）。在“Strict”模式下，代理会拒绝任何未提供有效客户端证书的连接。这有效阻止了未授权的内部流量，因为即使被攻陷的 Pod 也无法与服务通信，除非它持有有效的签名身份证书。
- b: 错误。持久卷是存储资源。静态数据（存储）加密由存储提供商或磁盘加密（LUKS/KMS）处理。服务网格运行在网络层（第 7 层），而非存储层。
- c: 错误。虽然服务网格经常利用 HTTP/2（和 gRPC）来提高性能和多路复用能力，但切换到“Strict”模式是一项安全决策，而非协议优化。协议是载体；mTLS 是护甲。
- d: 错误。控制外部互联网访问是出站网关或防火墙的职责。严格 mTLS 专注于网格内部的 East-West 流量（服务到服务），确保内部微服务仅通过加密证明相互信任。

**知识点详解**：服务网格抽象了 mTLS 的复杂性；“Strict”模式通过假定网络已被攻陷且仅信任经过加密验证的身份来实施零信任。

---

### 003-Q15（multiple-choice）

**题目**：你需要在某个敏感命名空间中实施“零信任”网络模型，默认阻止所有进出流量，任何通信都需要明确的允许规则。
哪种资源可以建立这一基线？

- a. 一个 PodSecurityPolicy，设置为 restricted
- b. 带有默认限制的 LimitRange。
- c. 一个 NetworkPolicy，具有空的 ingress 和 egress 列表。
- d. 一个 Service，类型为 ClusterIP: None。

**正确答案**：c

**选项解析**：
- a: 这管理的是 Pod 权限（例如 root 访问权限），而非网络。
- b: LimitRange 管理计算资源（CPU/内存），而非网络流量。
- c: 选中所有 Pod 但未列出任何规则的 NetworkPolicy 充当“默认拒绝”防火墙。
- d: 这会创建用于 DNS 发现的无头服务（Headless Service），而不是防火墙。

**知识点详解**：“默认拒绝”策略是加固命名空间的第一步。如果没有它，Kubernetes 默认允许所有流量（Any-Any）。

---

### 003-Q21（multiple-choice）

**题目**：某金融服务公司正在为其 Kubernetes 集群采用零信任架构。安全策略要求所有服务间通信都必须加密，但工程团队无法修改遗留微服务的源代码来添加 TLS 库。
服务网格的哪项能力专门用于解决这一问题？

- a. 服务网格加密配置
- b. 自动化双向 TLS（mTLS）
- c. 容器运行时接口（CRI）加密
- d. 第 7 层网络策略

**正确答案**：b

**选项解析**：
- a: 虽然“加密配置”是服务网格中的一项通用任务，但它并不是某个特定功能或协议的名称。这个干扰项描述的是目标，而不是机制。
- b: 自动化 mTLS 使服务网格（通过 Sidecar 代理）能够处理整个握手、证书管理和加密过程。由于这一切都发生在代理层，应用程序代码完全无需感知，也不需要修改。
- c: CRI（如 containerd 或 CRI-O）管理节点上容器的生命周期。它不负责集群中 Pod 之间的网络加密。
- d: 虽然第 7 层策略（某些服务网格或高级 CNI 提供）可以根据 HTTP 路径或请求头控制哪些服务允许相互通信，但它们本身并不提供零信任要求所需的加密。

---

### 003-Q23（multiple-choice）

**题目**：NetworkPolicy 如何支持 Kubernetes 集群内部的网络分段？

- a. 通过自动加密所有 Pod 间流量。
- b. 通过为每个 Pod 分配唯一的 ServiceAccount。
- c. 通过定义限制 Pod 通信路径的入口和出口规则。
- d. 通过取代 kube-proxy 进行流量转发。

**正确答案**：c

**选项解析**：
- a: NetworkPolicy 纯粹是一种防火墙机制（第 3/4 层）。它们控制连通性（允许/丢弃数据包），但不涉及有效载荷。流量加密（机密性）通常由服务网格（如 Istio 或 Linkerd）的 mTLS 或 CNI 加密功能（如 Cilium/Calico WireGuard）处理，而不是由 NetworkPolicy 资源本身处理。
- b: ServiceAccount 是用于对 Kubernetes API Server 进行认证和授权的身份资源（例如授予 Pod 读取 Secret 的权限）。虽然身份对安全至关重要，但分配 ServiceAccount 并不会限制网络数据包。除非被 NetworkPolicy 阻止，否则具有特定 ServiceAccount 的 Pod 仍可与集群中的任何其他 Pod 通信。
- c: NetworkPolicy 是在 Pod 级别定义防火墙规则的 Kubernetes 原生 API。它允许你创建“白名单”模型。例如，你可以编写一条策略规定“只有 Frontend Pod（入口源）才能通过 TCP 8080 端口与 Backend Pod（目标）通信”。一旦策略被选中，默认会丢弃所有其他流量，从而有效实现微分段。
- d: NetworkPolicy 由 CNI 插件（如 Calico、Cilium 或 Antrea）实现并执行规则。kube-proxy 负责 Service 发现和负载均衡（路由 ClusterIP 流量）。NetworkPolicy 不会取代 kube-proxy；相反，CNI 插件通常与 kube-proxy 并行安装 iptables 规则或 eBPF 程序，以过滤 kube-proxy 路由的流量。

---

### 003-Q25（multiple-choice）

**题目**：哪种隔离机制确保容器拥有独立的进程树，从而无法看到其他容器中运行的进程？

- a. RBAC 角色，仅管理 API 访问。
- b. Seccomp 过滤器，限制系统调用但不隔离进程。
- c. NetworkPolicy，限制跨 Pod 通信。
- d. PID 命名空间，隔离进程 ID 树。

**正确答案**：d

**选项解析**：
- a: 基于角色的访问控制（RBAC）是特定于 Kubernetes API 的授权机制。它决定用户或 ServiceAccount 可以对 Kubernetes 资源执行哪些操作（如删除 Pod 或查看 Secret），但无法控制 Linux 内核对进程可见性或隔离的处理。
- b: Seccomp（安全计算模式）充当系统调用的防火墙。虽然它限制了进程能执行的操作（例如阻止其发出特定的内核请求），但它并不会为系统进程创建独立的“视图”。它加固了攻击面，但并未隔离进程树本身。
- c: NetworkPolicy 本质上充当集群内部的防火墙，控制 Pod 之间的第 3 层和第 4 层流量。它们管理哪些 Pod 可以通过网络相互通信，但不影响容器内的进程能否“看到”或列出同一节点上其他容器中运行的进程。
- d: PID（进程 ID）命名空间是 Linux 内核的基础特性，使进程（如容器）能够拥有自己独立的进程 ID 视图。在新的 PID 命名空间内，容器的主进程将自己视为 PID 1，并且无法看到其他命名空间（如宿主机或其他容器）中的进程或与之交互。

---

### 003-Q26（multiple-choice）

**题目**：实施 Pod 安全准入（PSA）“restricted”策略主要有助于缓解哪类风险？

- a. 不受控地访问云提供商的加密密钥。
- b. 工作负载未授权访问 S3 存储桶。
- c. 工作负载通过权能或宿主命名空间进行权限提升。
- d. VPC 内部的 DNS 策略配置错误。

**正确答案**：c

**选项解析**：
- a: 该选项指的是云提供商的 IAM 和密钥管理服务（KMS）设置。PSA 在 Kubernetes 准入层验证 Pod 规范；它不管理或验证对外部云资源或加密密钥的访问，这些通常由 IAM 角色或特定的 CSI 驱动程序处理。
- b: 对 S3 等对象存储的访问由身份与访问管理（IAM）策略（例如 AWS 中的 IRSA 或 GKE 中的 Workload Identity）和网络策略管理。PSA 验证的是 Pod 自身的安全上下文（例如“我能以 root 运行吗？”），而不是 Pod 身份所拥有的外部权限。
- c: “restricted” PSA 策略是最高安全级别。它明确禁止 Pod 以特权访问运行、共享宿主的进程/网络命名空间或使用危险的 Linux 权能。这直接缓解了容器被攻破后逃逸到宿主节点或干扰其他工作负载的风险。
- d: DNS 策略和 VPC 配置属于网络范畴，通常由 CNI 插件、CoreDNS 或云提供商的网络设置管理。虽然 Pod 可以有 dnsPolicy 字段，但 PSA 关注的是 Pod 的安全上下文和隔离，而不是更广泛的网络路由或 DNS 解析基础设施。

---

### 003-Q3（multiple-choice）

**题目**：某团队将一个新的应用 Pod 部署到 Kubernetes 集群，但尚未为其定义任何 NetworkPolicy 资源。

默认情况下，该 Pod 将如何处理网络流量？

- a. 在配置明确的允许规则之前，默认阻止所有网络流量。
- b. 该 Pod 可以自由地从任意源发送和接收流量，也可以向任意目标发送流量。
- c. 该 Pod 仅接受来自同一命名空间内工作负载的流量，并阻止所有其他流量。
- d. 该 Pod 仅允许来自 kube-system 命名空间的流量，以支持集群服务。

**正确答案**：b

**选项解析**：
- a: 除非至少有一个 NetworkPolicy 选中该 Pod，否则 Kubernetes 不会实施默认拒绝模型。没有策略时，流量不受限制。
- b: 如果没有 NetworkPolicy 应用于某个 Pod，Kubernetes 默认允许所有入口（ingress）和出口（egress）流量。
- c: 命名空间的网络隔离不会自动发生。除非受到 NetworkPolicy 限制，否则允许跨命名空间流量。
- d: 没有内置规则将 Pod 通信限制在 kube-system 命名空间内。监控和系统访问也不会以这种方式强制执行。

**知识点详解**：在 Kubernetes 中，网络隔离是选择性启用的。未应用 NetworkPolicy 的 Pod 对入站和出站流量完全开放。只有明确选中某个 Pod 并定义了允许的通信路径后，NetworkPolicy 才会生效。

---

### 003-Q31（multiple-choice）

**题目**：某集群使用内置的 PodSecurity 准入控制器，为所有租户强制执行 Restricted Pod 安全标准。
尽管如此，某租户不仅拥有对自有命名空间及其命名空间级资源的完全 CRUD 权限，还成功启动了特权 Pod。
这种绕过是如何实现的？

- a. 租户角色的作用域意味着不可能发生权限提升。
- b. 通过修改 / 移除命名空间标签。
- c. 通过使用从其他命名空间读取 Secret 获得的高级别访问凭证。
- d. 通过删除运行在其命名空间中的 PodSecurity 准入控制器 Deployment。

**正确答案**：b

**选项解析**：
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

### 003-Q32（multiple-choice）

**题目**：安全团队正在审查在 Kubernetes 中以 privileged: true 运行容器的风险。
他们想弄清特权容器是否比普通容器获得了额外的 Kubernetes Secret 访问权限。
哪种说法正确描述了这一行为？

- a. 在集群内以 privileged: true 运行的容器可以访问该集群内使用的所有 Secret。
- b. 在命名空间内以 privileged: true 运行的容器可以访问该命名空间内使用的所有 Secret。
- c. 在节点上以 privileged: true 运行的容器可以访问同一网络中所有工作节点上使用的所有 Secret。
- d. 以 privileged: true 运行的容器与以 privileged: false 运行时相比，不会获得额外的 Secret 访问权限。

**正确答案**：d

**选项解析**：
- a: Kubernetes Secret 受 RBAC 和命名空间边界保护，而不是受容器特权级别保护。
privileged: true 不会授予集群范围 Secret 的 API 级访问权限。
- b: 即使在命名空间内，访问 Secret 也需要明确的 RBAC 权限。特权容器不会自动获得读取命名空间 Secret 的权限。
- c: 
- d: privileged: true 授予了广泛的宿主级权能，但它不会绕过 Kubernetes RBAC。Secret 访问由 API 授权管理，而不是由容器特权模式管理。

---

### 003-Q33（multiple-choice）

**题目**：某团队认为将敏感数据存储在 Kubernetes Secret 对象中默认就提供了加密。
然而，他们被告知，除非配置额外的防护措施，否则 Secret 提供的保护是有限的。

为什么默认的 Secret 数据 base64 处理被认为是不够的？

- a. Base64 编码容易受到暴力破解攻击。
- b. Base64 编码依赖于容易泄露的共享密钥。
- c. Base64 编码并未加密 Secret 的内容，只是对其进行了混淆。
- d. 并非所有 Secret 存储都支持 Base64 编码。

**正确答案**：c

**选项解析**：
- a: Base64 不是加密算法，因此暴力破解的概念并不适用。任何人都可以立即解码 base64 数据，无需猜测。
- b: Base64 完全不使用密钥。它是一种可逆的编码机制，而不是加密方案。
- c: Base64 只是将二进制数据转换为文本安全格式。任何有权访问该 Secret 的人都可以轻松解码数据。如果没有静态加密或外部 Secret 管理，Secret 就得不到保护。
- d: Base64 得到普遍支持，并广泛用于数据编码。兼容性问题并不是 Kubernetes Secret 的问题所在。

**知识点详解**：Kubernetes Secret 默认仅经过 base64 编码，并未加密。这仅提供了表面上的混淆，意味着真正的保护需要额外的控制措施，例如静态加密、RBAC 加固或外部 Secret 管理解决方案。

---

### 003-Q35（multiple-choice）

**题目**：某 Kubernetes 集群允许 Pod 不受任何限制地发送出站流量。

安全团队正在评估在没有 NetworkPolicy 或出口防火墙等出口控制的情况下运行工作负载的风险。

这种配置直接引入了哪种风险？

- a. 拒绝服务
- b. 数据外泄
- c. 攻击面扩大
- d. 未授权访问外部资源

**正确答案**：b

**选项解析**：
- a: 拒绝服务通常由资源耗尽或流量洪水引起。缺乏出口控制本身并不会导致 DoS。
- b: 如果没有出口限制，被攻破的 Pod 可以自由地向攻击者控制的外部端点发送数据。这使得攻击者能够轻而易举地窃取敏感信息，且不会被发现或阻止。
- c: 攻击面通常指暴露给攻击者的入站入口点。出口控制并不会直接减少暴露的入站接口。
- d: 最关键的影响是能够外泄数据，而不仅仅是访问外部系统。

**知识点详解**：没有出口控制时，被攻破的工作负载可以自由地与外部系统通信，这使得数据外泄成为 Kubernetes 集群中最严重且最直接的安全风险之一。

---

### 003-Q36（multiple-choice）

**题目**：开发人员从本地工作站使用 kubectl 访问多个 Kubernetes 集群。
连接 Kubernetes 集群所需的这些敏感信息默认存储在哪个目录中？

- a. /etc/kubernetes/
- b. $HOME/.kube
- c. /opt/kubernetes/secrets/
- d. $HOME/.config/kubernetes/

**正确答案**：b

**选项解析**：
- a: 此目录通常用于集群节点上的控制平面和 kubelet 配置。它不会在终端用户机器上存储客户端凭证。
- b: 默认情况下，Kubernetes 客户端凭证和集群访问详情存储在 ~/.kube/config 中。该文件可能包含令牌、客户端证书和集群端点。该目录一旦泄露，可能导致对集群的未授权访问。
- c: 这不是标准的 Kubernetes 目录。Kubernetes 默认不会将客户端凭证放在此路径中。
- d: 虽然某些应用程序使用 $HOME/.config，但 Kubernetes 默认不会将 kubeconfig 文件存储在这里。标准且预期的位置是 ~/.kube。

---

### 003-Q39（multiple-choice）

**题目**：在引入 Pod 安全标准（PSS）之前，Kubernetes 使用了一种早期机制来控制 Pod 级安全设置。由于可用性和可维护性问题，该早期功能后来被弃用并由 PSS 取代。
这个前身叫什么？

- a. 容器运行时安全
- b. Kubernetes 安全上下文
- c. 容器安全标准
- d. PodSecurityPolicy（PSP）

**正确答案**：d

**选项解析**：
- a: 这是一个通用概念，不是具体的 Kubernetes 功能。它并不代表 Pod 准入控制的内置策略机制。
- b: 安全上下文定义 Pod 或容器如何运行，而不是是否允许其运行。它们至今仍在使用，并未被 PSS 取代。
- c: 这不是官方的 Kubernetes 功能或策略框架。它只是一个基于名称相似性设置的干扰项。
- d: PodSecurityPolicy（PSP）是最初用于执行 Pod 安全规则的准入控制机制。由于复杂性和可用性差，它被弃用并最终由 Pod 安全标准（PSS）取代。

---

### 004-Q10（multiple-choice）

**题目**：Kubernetes 中 Pod 安全标准（PSS）的主要目的是什么？

- a. 为拓扑感知调度分配节点标签。
- b. 加密存储在容器镜像内的数据。
- c. 配置用于服务间查询的 DNS 策略。
- d. 对 Pod 规范强制执行基线（baseline）和受限（restricted）安全控制。

**正确答案**：d

**选项解析**：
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

### 004-Q19（multiple-choice）

**题目**：为什么不应默认认为 Kubernetes Secrets 是完全安全的？

- a. 它们以明文形式存储在 Pod 中
- b. RBAC 不支持它们
- c. 默认情况下它们仅经过 base64 编码
- d. 它们无法加密

**正确答案**：c

**选项解析**：
- a: Secrets 以文件或环境变量的形式挂载到 Pod 中，但 Kubernetes 本身并不会将其以明文形式存储在磁盘上。主要弱点在于其编码和访问方式，而不是简单的明文存储。
- b: Kubernetes Secrets 完全受 RBAC 策略管控。不安全的访问通常源于过于宽松的 RBAC，而不是缺乏 RBAC 支持。
- c: Base64 编码是可逆的，无法针对未授权访问提供真正的保护。如果没有静态加密和严格的访问控制，Secrets 很容易被泄露。
- d: Kubernetes 支持使用 KMS 提供方或内置加密机制对 Secrets 进行静态加密。加密必须显式配置，并非自动启用。

**知识点详解**：Kubernetes Secrets 的设计初衷是方便易用，而非默认提供强大的安全性。由于它们仅经过 base64 编码，任何能访问 API、etcd 或拥有配置错误的 RBAC 权限的人都可以轻松读取敏感值。为了妥善保护 Secrets，团队必须启用静态加密，通过 RBAC 限制访问，并在高风险环境中考虑使用外部密钥管理器。

---

### 004-Q2（multiple-choice）

**题目**：如果没有 NetworkPolicy 选中某个 Pod，默认行为是什么？

- a. 显式拒绝所有流量，要求用户使用白名单规则显式允许连接。
- b. 仅允许来自 `kube-system` 命名空间的流量，以确保监控工具能够访问该 Pod。
- c. 仅允许来自同一命名空间的流量，默认阻止所有跨命名空间通信。
- d. 默认允许从任意源到任意目的地的所有流量（Ingress 和 Egress）。

**正确答案**：d

**选项解析**：
- a: 错误。K8s 默认是开放的。
- b: 错误。
- c: 错误。那需要特定的策略。
- d: 正确。在没有*任何*策略选中该 Pod 的情况下，Kubernetes 允许一切流量。这就是为什么加固的第一步通常是应用“默认拒绝”（Default Deny）策略来“覆盖”所有 Pod。

**知识点详解**：Kubernetes 的默认立场是“连通性优先于安全性”。它假定你希望一切立即正常工作。你必须通过定义策略来显式选择启用“安全性”。

---

### 004-Q24（multiple-choice）

**题目**：如果没有为 etcd 启用静态加密，会发生什么？

- a. Pod 启动失败
- b. 服务网格 mTLS 将无法工作。
- c. RBAC 被禁用
- d. TLS 证书不会生成。
- e. Secrets 以明文形式存储

**正确答案**：e

**选项解析**：
- a: 即使禁用了静态加密，Pod 也能正常启动和运行。此设置影响的是存储中的数据保护，而不是工作负载的调度或执行。
- b: 服务网格 mTLS 在应用和 Sidecar 层面运行，独立于 etcd 存储加密。即使禁用了 etcd 静态加密，它仍能完全正常工作。
- c: RBAC 由 API Server 执行，完全独立于 etcd 加密设置。禁用加密不会改变授权行为。
- d: TLS 证书的生成和管理独立于 etcd 加密。无论此设置如何，集群通信安全都会持续发挥作用。
- e: 如果没有静态加密，Kubernetes 会将 Secrets 和其他敏感资源以可读的明文形式存储在 etcd 中。任何能访问 etcd 备份或磁盘数据的人都可以提取敏感信息。

**知识点详解**：etcd 是所有 Kubernetes 集群状态（包括 Secrets、ConfigMaps 和凭据）的可信事实源。如果未启用静态加密，敏感数据将以明文存储，从而容易通过磁盘访问或备份泄露。启用静态加密是保护 Kubernetes 数据并满足安全与合规要求的关键控制措施。

---

### 004-Q31（multiple-choice）

**题目**：开发人员尝试将带有 privileged: true 的 Pod 部署到严格执行 Restricted 安全配置档的命名空间中。
Kubernetes 会如何处理这次部署尝试？

- a. Pod 被调度，但容器崩溃。
- b. API Server 完全拒绝该请求。
- c. Pod 被部署，但在审计追踪中记录了警告。
- d. Pod 被部署，但 privileged 标志被静默忽略。

**正确答案**：b

**选项解析**：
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

### 004-Q34（multiple-choice）

**题目**：你已经成功部署了 NetworkPolicy 对象来限制命名空间中的流量，但你注意到所有 Pod 之间仍然可以不受限制地相互通信。
通常是什么限制导致了这种失效？

- a. NetworkPolicy 创建在了 kube-system 命名空间中
- b. NetworkPolicy 的 ingress 字段为空
- c. Pod 不具有 net-admin 权能。
- d. CNI 插件不支持 NetworkPolicy。

**正确答案**：d

**选项解析**：
- a: 在 kube-system 命名空间中创建 NetworkPolicy 不会对其他命名空间内的 Pod 通信产生任何影响。NetworkPolicy 是特定于命名空间的，只对部署该 NetworkPolicy 的同一命名空间内的 Pod 应用限制。在 kube-system 命名空间中创建 NetworkPolicy 不会影响其他命名空间中的 Pod 通信。
- b: 为空或缺失的 ingress 字段通常会阻止所有传入流量（默认拒绝），而不是允许一切自由通过。
- c: 网络策略由节点上的 Kubernetes 网络基础设施（CNI）执行，而不是由各个 Pod 内部的权能或许可来执行。
- d: CNI 插件负责在 Kubernetes 集群中实现 NetworkPolicy 并执行网络限制。如果所使用的 CNI 插件不支持 NetworkPolicy，NetworkPolicy 对象中定义的限制将不会被应用，导致 Pod 通信不受限制。

**知识点详解**：默认情况下，Kubernetes 使用“扁平网络”，这意味着所有 Pod 都可以不受限制地与所有其他 Pod 通信。NetworkPolicy 是改变这一状况的防火墙机制。

“执行者”：Kubernetes API Server 存储策略，但由 CNI 插件（容器网络接口）执行。
支持：Calico、Cilium、Weave Net、Antrea。
不支持：Flannel（标准版）、AWS VPC CNI（不带附加组件）。

---

### 004-Q35（multiple-choice）

**题目**：为了实现严格的后端防火墙规则，使数据库 Pod 仅接受来自带有 role: frontend 标签的 Pod 的连接，必须在 NetworkPolicy 的 ingress 部分定义哪个字段？

- a. namespaceSelector
- b. podSelector
- c. ipBlock
- d. serviceAccountSelector

**正确答案**：b

**选项解析**：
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

### 004-Q40（multiple-choice）

**题目**：要强制执行 Restricted Pod 安全标准，并为命名空间 dev 应用 Enforce 模式，必须添加哪个标签？

- a. pod-security.kubernetes.io/warn: restricted
- b. pod-security.policy: restricted
- c. pod-security.kubernetes.io/enforce: restricted
- d. pod-security.kubernetes.io/audit: restricted

**正确答案**：c

**选项解析**：
- a: 标签“pod-security.kubernetes.io/warn: restricted”不是以 Enforce 模式强制执行 Restricted Pod 安全标准的正确标签。此标签通常用于就安全策略发出警告或通知，而不是强制执行策略。
- b: 错误。这是错误的标签键格式。
- c: 标签“pod-security.kubernetes.io/enforce: restricted”是以 Enforce 模式强制执行 Restricted Pod 安全标准的正确标签。通过将此标签应用到命名空间“dev”，将以 Enforce 模式强制执行 Restricted Pod 安全标准，确保命名空间中的所有 Pod 都遵守指定的安全限制。
- d: audit 模式仅记录违规行为。

---

### 004-Q52（multiple-choice）

**题目**：在评估不同安全漏洞的潜在影响时，以下哪种场景是对手对 Kubernetes 集群发起高影响拒绝服务（DoS）攻击的最有效途径？

- a. 在单个容器化 Pod 内成功执行恶意代码。
- b. 获得对 default 命名空间中敏感 ConfigMap 的只读访问权限。
- c. 获得对底层工作节点操作系统的未授权访问。
- d. 利用配置错误的 NetworkPolicy 拦截两个 Pod 之间的流量。

**正确答案**：c

**选项解析**：
- a: 如果对手在 Pod 中执行代码，其影响通常受到 Linux 命名空间、cgroups 和资源限制的约束。他们可以导致该特定应用程序崩溃，但除非找到突破漏洞，否则他们会被“困”在容器内。
- b: 对 ConfigMap 的只读访问提供了信息（侦察），但不允许对手消耗 CPU/内存或删除 Pod。
- c: 一旦对手获得了对工作节点的访问权限，他们就可以：
耗尽宿主资源：消耗物理或虚拟机的全部 CPU/内存，导致 kubelet 故障，节点变为 NotReady。
破坏运行时：直接停止或删除容器运行时（例如 containerd 或 CRI-O），从而同时终止该宿主上运行的所有 Pod。
横向移动：访问本地卷、Secrets，并可能获取节点身份（kubeconfig）以攻击 API Server。
- d: 这种攻击仅限于两个 Pod 之间的特定网络路径。它不会威胁节点或集群控制平面的健康。

---

### 004-Q53（multiple-choice）

**题目**：开发人员删除了绑定到某个 PV 的 PVC，该 PV 的 reclaimPolicy 设置为 Retain。PV 的最终状态是什么？

- a. PV 会从基础设施中自动删除。
- b. PV 立即可供新的 PVC 绑定。
- c. PV 保持 Released 阶段，其数据保持完整。
- d. PV 转为 Failed 状态，直到手动清除数据。

**正确答案**：c

**选项解析**：
- a: 只有当 reclaimPolicy 设置为 Delete 时，PV 才会自动删除。使用 Retain 时，Kubernetes 不会移除 PV 或其底层存储。
- b: 处于 Released 状态的 PV 不会自动变为可复用。管理员必须手动清除数据并重置 PV，然后才能绑定到新的 PVC。
- c: 当绑定的 PVC 被删除且回收策略为 Retain 时，PV 会转为 Released 状态。底层数据会被保留，在复用之前需要手动清理。
- d: Kubernetes 不会在正常回收过程中将 PV 转为 Failed 状态。Failed 通常表示在配置或回收期间发生错误，而不是标准的 PVC 删除行为。

---

### 004-Q54（multiple-choice）

**题目**：在 Kubernetes 中，当持久卷（PersistentVolume，PV）在其绑定的持久卷声明（PersistentVolumeClaim，PVC）被删除后释放时，卷清理或保留的行为在哪里定义？

- a. 在 PersistentVolumeClaim 的 volumeMode 下
- b. 在 StorageClass 的 allowVolumeExpansion 下
- c. 在 PersistentVolume 的 persistentVolumeReclaimPolicy 下
- d. 在 Pod 规范的 volumeMounts 下

**正确答案**：c

**选项解析**：
- a: 此字段决定卷应挂载为 Filesystem（格式化为 ext4/xfs）还是 Block 设备（原始存储）。它定义了应用如何与磁盘交互，但对声明删除后磁盘会发生什么没有影响。
- b: 这是一个布尔设置，仅用于启用或禁用用户在卷配置完成后调整其大小的能力。虽然 StorageClass 可以为其创建的 PV 设置默认回收策略，但此特定字段严格用于容量管理，而非清理。
- c: 这是显式管理 PVC 删除后存储生命周期的正确字段。它支持三种模式——Retain（保留数据）、Delete（擦除云盘/本地磁盘）或 Recycle（清除文件）——确保集群知道是保留还是销毁后端资产。
- d: 这是一种运行时配置，告诉 Kubernetes 将卷挂载到容器目录树中的哪个位置（例如 /var/lib/mysql）。它仅与 Pod 共存亡，对底层 PersistentVolume 的生命周期或保留没有任何控制。

---

### 004-Q7（multiple-choice）

**题目**：你正在保护敏感的 production 命名空间，并希望确保除非有特定规则允许，否则 Pod 无法与集群内外的任何对象通信。推荐的第一步是什么？

- a. 从所有工作节点上移除 kube-proxy。
- b. 实施“拒绝所有（deny-all）”的 NetworkPolicy。
- c. 将 automountServiceAccountToken 字段设置为 false。
- d. 为每个 Pod 使用类型为 LoadBalancer 的 Service。

**正确答案**：b

**选项解析**：
- a: 这会破坏集群中所有基于 Service 的网络，并不是流量隔离的标准安全实践。
- b: 通过创建一个选中所有 Pod 但不包含任何允许的入站（ingress）或出站（egress）规则的 NetworkPolicy，你可以确保建立一个默认阻止一切的“零信任（Zero Trust）”基线。
- c: 这会阻止 Pod 与 API Server 通信，但无法阻止 Pod 与其他 Pod 或互联网通信。
- d: 这管理的是外部入站流量，对 Pod 自身的内部隔离或出站能力没有影响。

**知识点详解**：默认拒绝所有（default-deny-all）策略是 Kubernetes 网络安全的基础，确保除非获得显式授权，否则不允许任何流量通过。

---

### 004-Q8（multiple-choice）

**题目**：你需要强制执行一项策略，禁止特定命名空间中的任何 Pod 以 root 身份运行、使用主机网络或挂载主机路径。
应该为该命名空间应用哪个标签？

- a. pod-security.kubernetes.io/enforce: baseline
- b. pod-security.kubernetes.io/enforce: restricted
- c. pod-security.kubernetes.io/warn: privileged
- d. security.kubernetes.io/mode: strict

**正确答案**：b

**选项解析**：
- a: 这会阻止最“危险”的设置（如特权容器），但仍允许一些会被“restricted（受限）”配置档阻止的操作，例如以 root 身份运行。
- b: 这是最严格的内置 PSA 配置档。它执行“baseline（基线）”的所有规则以及额外的限制，包括强制以非 root 身份运行。
- c: 这仅在部署期间向用户发出警告，并不会实际阻止特权 Pod 运行。
- d: 对于内置的 Pod 安全准入（PSA）控制器而言，这不是有效的标签。

**知识点详解**：restricted 配置档是内置 PSA 控制器提供的最高安全级别，为命名空间执行最严格的隔离标准。

---

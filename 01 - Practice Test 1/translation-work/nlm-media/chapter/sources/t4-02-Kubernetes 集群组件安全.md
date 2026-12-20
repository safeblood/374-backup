# KCSA Practice Test 4 · Kubernetes 集群组件安全 题目讲解材料

> 来源：KCSA Practice Test 中文题库（Kubernetes Cluster Component Security）。本组共 **6 题**，每题含题干、选项、正确答案、逐项解析与知识点详解。

## 本组题目清单

- T4-Q24：如果没有为 etcd 启用静态加密，会发生什么？
- T4-Q27：为什么应当保护 kubelet 端点？
- T4-Q36：你正在排查发送到 Service ClusterIP 的流量为何没有到达后端 Pod。你怀疑节点底层的包转发规则已损坏或未正确设置。 kube-proxy 如何…
- T4-Q39：API Server 使用什么向 etcd 认证自身？
- T4-Q40：要强制执行 Restricted Pod 安全标准，并为命名空间 dev 应用 Enforce 模式，必须添加哪个标签？
- T4-Q41：Kubernetes 生态系统通常建议在何处强制执行镜像签名校验？

---

## 逐题内容

### T4-Q24（单选）

**题目**：如果没有为 etcd 启用静态加密，会发生什么？

- a. Pod 启动失败
- b. 服务网格 mTLS 将无法工作。
- c. RBAC 被禁用
- d. TLS 证书不会生成。
- e. Secrets 以明文形式存储

**正确答案**：e

**逐项解析（选项反馈）**：
- a: 即使禁用了静态加密，Pod 也能正常启动和运行。此设置影响的是存储中的数据保护，而不是工作负载的调度或执行。
- b: 服务网格 mTLS 在应用和 Sidecar 层面运行，独立于 etcd 存储加密。即使禁用了 etcd 静态加密，它仍能完全正常工作。
- c: RBAC 由 API Server 执行，完全独立于 etcd 加密设置。禁用加密不会改变授权行为。
- d: TLS 证书的生成和管理独立于 etcd 加密。无论此设置如何，集群通信安全都会持续发挥作用。
- e: 如果没有静态加密，Kubernetes 会将 Secrets 和其他敏感资源以可读的明文形式存储在 etcd 中。任何能访问 etcd 备份或磁盘数据的人都可以提取敏感信息。

**知识点详解**：etcd 是所有 Kubernetes 集群状态（包括 Secrets、ConfigMaps 和凭据）的可信事实源。如果未启用静态加密，敏感数据将以明文存储，从而容易通过磁盘访问或备份泄露。启用静态加密是保护 Kubernetes 数据并满足安全与合规要求的关键控制措施。

---

### T4-Q27（单选）

**题目**：为什么应当保护 kubelet 端点？

- a. 它们控制镜像拉取
- b. 它们管理网络策略
- c. 它们暴露了节点和 Pod 管理功能
- d. 它们调度工作负载

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 镜像拉取由 kubelet 触发，但通过容器运行时和镜像仓库访问进行控制。保护 kubelet 端点主要不是为了镜像检索。
- b: NetworkPolicy 由 CNI 插件执行，而不是 kubelet。kubelet 不参与定义或管理网络分段规则。
- c: kubelet 端点提供了强大的 API，用于管理节点上的 Pod、执行命令和访问日志。如果缺乏保护，攻击者可以深度控制节点及其工作负载。
- d: 工作负载调度由控制平面中的 kube-scheduler 处理。kubelet 只运行分配给其所在节点的工作负载。

**知识点详解**：kubelet 是一个高权限组件，可直接控制节点上的 Pod 和容器。暴露或防护薄弱的 kubelet 端点可能让攻击者执行命令、获取 Secrets 或攻破整个节点。妥善的认证、授权和网络限制对于保护 kubelet API 至关重要。

---

### T4-Q36（单选）

**题目**：你正在排查发送到 Service ClusterIP 的流量为何没有到达后端 Pod。你怀疑节点底层的包转发规则已损坏或未正确设置。
kube-proxy 如何在 Linux 系统中实现这种转发与映射？

- a. 通过更新 /etc/hosts
- b. 通过修补内核路由表
- c. 通过重启 CNI 插件
- d. 通过操作 iptables 或 IPVS

**正确答案**：d

**逐项解析（选项反馈）**：
- a: 更新 /etc/hosts 不是 kube-proxy 在 Linux 系统中实现转发与映射的方法。该文件通常用于静态主机名到 IP 地址的映射，与 kube-proxy 执行的动态路由和转发无关。
- b: kube-proxy 不是通过在 Linux 系统中修补内核路由表来实现转发与映射的。虽然内核路由表参与网络流量的路由，但 kube-proxy 使用 iptables 或 IPVS 等工具来管理特定于 Kubernetes Service 和 Pod 的路由与转发规则。
- c: 重启 CNI 插件不是 kube-proxy 在 Linux 系统中实现转发与映射的方式。容器网络接口（CNI）插件负责为容器设置网络，而 kube-proxy 专注于管理 Kubernetes 集群内的网络路由和服务发现。
- d: kube-proxy 通过操作 iptables 或 IPVS 在 Linux 系统中实现转发与映射。这些工具用于在 Kubernetes 集群中设置包转发、负载均衡和服务发现规则。通过配置这些工具，kube-proxy 确保流量被正确路由到后端 Pod。

**知识点详解**：kube-proxy 是负责实现 Kubernetes Service 抽象的组件。它运行在每个节点上，确保发往虚拟 Service IP 的流量被正确路由到健康的后端 Pod。
它目前以几种模式之一运行：
iptables（默认/标准）：使用 Linux 内核的包过滤框架。它安装数千条规则来分散流量（负载均衡）。它很稳定，但在超大规模（数千个 Service）下可能会变慢。
IPVS（IP 虚拟服务器）：使用内核级传输层负载均衡器。由于它使用哈希表而非线性规则列表，因此比 iptables 快得多且更具可扩展性，但需要加载特定的内核模块。

---

### T4-Q39（单选）

**题目**：API Server 使用什么向 etcd 认证自身？

- a. Bearer 令牌。
- b. 节点的 SSH 密钥。
- c. 由 etcd CA 签名的客户端证书。
- d. 用户名和密码。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 错误。etcd 通常使用证书，而不是 JWT。
- b: 节点的 SSH 密钥用于节点之间的安全通信，但通常不用于向 etcd 等服务进行认证。因此，它不是 API Server 向 etcd 认证自身的正确选择。
- c: 由 etcd CA 签名的客户端证书是正确选择，因为这是 etcd 认证的常用方法。API Server 使用此客户端证书向 etcd 证明其身份，确保两个服务之间的安全通信。
- d: 与使用客户端证书相比，使用用户名和密码进行服务器认证的安全性较低。在此情况下，API Server 需要更强大的方法向 etcd 认证自身，因此用户名和密码不是正确选择。

---

### T4-Q40（单选）

**题目**：要强制执行 Restricted Pod 安全标准，并为命名空间 dev 应用 Enforce 模式，必须添加哪个标签？

- a. pod-security.kubernetes.io/warn: restricted
- b. pod-security.policy: restricted
- c. pod-security.kubernetes.io/enforce: restricted
- d. pod-security.kubernetes.io/audit: restricted

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 标签“pod-security.kubernetes.io/warn: restricted”不是以 Enforce 模式强制执行 Restricted Pod 安全标准的正确标签。此标签通常用于就安全策略发出警告或通知，而不是强制执行策略。
- b: 错误。这是错误的标签键格式。
- c: 标签“pod-security.kubernetes.io/enforce: restricted”是以 Enforce 模式强制执行 Restricted Pod 安全标准的正确标签。通过将此标签应用到命名空间“dev”，将以 Enforce 模式强制执行 Restricted Pod 安全标准，确保命名空间中的所有 Pod 都遵守指定的安全限制。
- d: audit 模式仅记录违规行为。

---

### T4-Q41（单选）

**题目**：Kubernetes 生态系统通常建议在何处强制执行镜像签名校验？

- a. 在容器运行时中。
- b. 在 CI 流水线中。
- c. 在准入控制器（ValidatingWebhook）中。
- d. 在 kubelet 中。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 在容器运行时中强制执行镜像签名校验在 Kubernetes 生态系统中并不常见。虽然容器运行时可以验证镜像签名，但通常建议在更高层级强制执行此校验，以获得更好的安全性和控制力。
- b: 在 CI 流水线中强制执行镜像签名校验在 Kubernetes 生态系统中并非常见建议。虽然在构建过程中确保镜像安全很重要，但 CI 流水线并不是 Kubernetes 生态系统中强制执行镜像签名校验的理想位置。
- c: 在 Kubernetes 生态系统中，通常建议在准入控制器（ValidatingWebhook）中强制执行镜像签名校验。准入控制器负责拦截发往 Kubernetes API Server 的请求，并可在允许创建或修改资源之前强制执行镜像签名校验等策略。
- d: 在 kubelet 中强制执行镜像签名校验在 Kubernetes 生态系统中并不常见。虽然 kubelet 负责管理各个节点上的容器，但它并不是在集群范围内强制执行镜像签名校验的推荐位置。

---

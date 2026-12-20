# KCSA Practice Test 3 · Kubernetes 集群组件安全 题目讲解材料

> 来源：KCSA Practice Test 中文题库（Kubernetes Cluster Component Security）。本组共 **3 题**，每题含题干、选项、正确答案、逐项解析与知识点详解。

## 本组题目清单

- T3-Q06：在 Kubernetes API Server 上设置 --anonymous-auth=true 会产生什么影响？
- T3-Q11：在节点授权器（Node Authorizer）模型下，kubelet 在什么情况下被允许读取特定的 Secret？
- T3-Q34：某个仅有一个控制平面节点的 Kubernetes 集群遭受了拒绝服务攻击，API Server 被海量请求淹没。 团队计划迁移到高可用（HA）控制平面。 这一变…

---

## 逐题内容

### T3-Q06（单选）

**题目**：在 Kubernetes API Server 上设置 --anonymous-auth=true 会产生什么影响？

- a. 它会自动向从特定内部 IP 范围连接的任何用户授予 'cluster-admin' ClusterRole。
- b. 它会完全关闭认证层，拒绝所有未携带特定引导令牌（Bootstrap Token）的请求。
- c. 它允许接受未认证的 HTTP 请求，并将其分配给用户 'system:anonymous' 和组 'system:unauthenticated'。
- d. 它允许 kubelet 在不向 API Server 出示有效 X.509 客户端证书的情况下进行注册。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 错误。授权（RBAC）是独立的。除非管理员愚蠢地将角色绑定给匿名用户，否则匿名用户通常只有非常受限的权限（或没有权限）。
- b: 错误。它扩大了访问范围（允许无认证访问），而不是关闭认证层。
- c: 正确。默认情况下，如果你不出示凭证，K8s 会拒绝你（401 Unauthorized）。启用此标志后，它会允许你进入（200 OK），但会将你标记为 'Anonymous'。随后由 RBAC 系统决定 'Anonymous' 能做什么（通常什么都做不了，但这是一种风险）。
- d: 错误。kubelet 注册由节点授权器（Node Authorizer）和引导令牌处理，而不是通用的匿名认证。

**知识点详解**：认证控制访问入口。启用匿名认证引入了“访客用户”的概念。如果你忘记锁定“访客”的权限（RBAC），网络上的任何人都可以查询你集群的公开端点。

---

### T3-Q11（单选）

**题目**：在节点授权器（Node Authorizer）模型下，kubelet 在什么情况下被允许读取特定的 Secret？

- a. 当该 Secret 位于 kube-system 命名空间时。
- b. 当该 kubelet 拥有 cluster-admin 角色时。
- c. 当调度到该 kubelet 所在节点的 Pod 引用了该 Secret 时。
- d. kubelet 默认对所有 Secret 拥有全局读取权限。

**正确答案**：c

**逐项解析（选项反馈）**：
- a: 命名空间的位置并不会自动授予 kubelet 访问权限。如果真是这样，任何被攻破的节点都可以窃取存储在 kube-system 中的关键全局凭证（如 cluster-admin 的 ServiceAccount 令牌）。
- b: 虽然从技术上讲，你可以使用 RBAC 为 kubelet 分配 cluster-admin 角色，但这违背了 Kubernetes 安全的每一项原则。节点授权器专门用于以基于身份的严格限制取代这种宽泛的权限。
- c: 节点授权器采用“基于图”的方法。它会检查 API，查看发起请求的 Node 与所请求的 Secret 之间是否存在直接关系。只有当分配给该节点的某个 Pod 确实需要该 Secret 才能运行时，才会建立这种关系。
- d: 在旧版 Kubernetes（1.7 之前）中，kubelet 拥有非常宽泛的访问权限。然而，在现代集群中，默认禁用该权限，以防止单个被攻破的节点获取整个集群的敏感数据。

**知识点详解**：节点授权器（Node Authorizer）对基础设施代理实施“按需知密”策略。它确保 kubelet 的权限严格绑定到其当前的工作负载。如果节点 A 正在运行 Pod X，它就能读取 Secret X；如果节点 B 未运行 Pod X，它就会被阻止读取 Secret X。该机制是防范 Kubernetes 集群内横向移动的最关键防御措施之一。

---

### T3-Q34（单选）

**题目**：某个仅有一个控制平面节点的 Kubernetes 集群遭受了拒绝服务攻击，API Server 被海量请求淹没。
团队计划迁移到高可用（HA）控制平面。
这一变化如何帮助缓解攻击？

- a. 通过实施网络分段将 API Server 与集群其余部分隔离，防止攻击扩散。
- b. 通过将工作负载分配到多个 API Server，减轻每个服务器的负载。
- c. 通过增加分配给 API Server 的资源，使其能够处理更多请求。
- d. 通过在 API Server 上实施速率限制和节流机制，限制允许的请求数量。

**正确答案**：b

**逐项解析（选项反馈）**：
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

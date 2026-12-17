---
title: "练习测试 4"
aliases:
  - "Practice Test 4"
tags:
  - KCSA
  - 云原生安全
  - 题库
pass_percent: 70
question_count: 58
source_file: "004 Practice Test 4.html"
---

# 练习测试 4

> [!info] 使用说明
> 本文件由题库 HTML 转换而来，保留原有 HTML 标签和代码格式。答案与解析默认折叠，展开即可核对。

## 第 1 题

**题型：** 单选  
**ID：** `147488889`

gVisor 的哪项架构特性提供了比标准容器更强的隔离性？

### 选项

**A.** 默认禁用容器的所有网络栈访问，要求显式配置套接字允许列表。

**B.** 使用基于硬件的可信平台模块（TPM）对容器的整个内存空间进行加密。

**C.** 在用户态内核（Sentry）中拦截系统调用，防止与宿主内核直接交互。

**D.** 在完整的 Type-1 虚拟机监视器（Hypervisor）虚拟机中运行容器，该虚拟机需要启用硬件虚拟化扩展。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 错误。gVisor 通过用户态网络栈（Netstack）支持网络功能，并不会将其禁用。
>
> **B：** 错误。内存加密（如 SGX）是另一种技术。gVisor 专注于系统调用隔离。
>
> **C：** 正确。gVisor 在用户态实现了一个内核。当应用发起系统调用时，由 gVisor 进行处理，从而将应用与真实的宿主内核隔离开来，并减小攻击面。
>
> **D：** 错误。这描述的是 Kata Containers 或 Firecracker（微型虚拟机，microVM）。gVisor 采用的是独特的应用内核方案，而非硬件虚拟化。
>
>
> **解析：** 标准容器共享宿主内核，形成了很大的攻击面。gVisor 在应用与宿主之间插入了一个“减震器”（即 Sentry），确保恶意系统调用只会让 Sentry 崩溃，而不会波及服务器。

## 第 2 题

**题型：** 单选  
**ID：** `147488891`

如果没有 NetworkPolicy 选中某个 Pod，默认行为是什么？

### 选项

**A.** 显式拒绝所有流量，要求用户使用白名单规则显式允许连接。

**B.** 仅允许来自 `kube-system` 命名空间的流量，以确保监控工具能够访问该 Pod。

**C.** 仅允许来自同一命名空间的流量，默认阻止所有跨命名空间通信。

**D.** 默认允许从任意源到任意目的地的所有流量（Ingress 和 Egress）。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 错误。K8s 默认是开放的。
>
> **B：** 错误。
>
> **C：** 错误。那需要特定的策略。
>
> **D：** 正确。在没有*任何*策略选中该 Pod 的情况下，Kubernetes 允许一切流量。这就是为什么加固的第一步通常是应用“默认拒绝”（Default Deny）策略来“覆盖”所有 Pod。
>
>
> **解析：** Kubernetes 的默认立场是“连通性优先于安全性”。它假定你希望一切立即正常工作。你必须通过定义策略来显式选择启用“安全性”。

## 第 3 题

**题型：** 单选  
**ID：** `147488893`

<p><strong>场景：</strong></p><p>在黑色星期五购物节期间，一名竞争对手雇佣僵尸网络，每秒向一家网店的结账 API 发送数百万个虚假请求。服务器不堪重负，内存耗尽，正常顾客无法购买任何商品。</p><p><strong>问题：</strong></p><p>哪种 STRIDE 威胁正在影响该业务？</p>

### 选项

**A.** 篡改（Tampering）

**B.** 抵赖（Repudiation）

**C.** 拒绝服务（Denial of Service）

**D.** 伪装（Spoofing）


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 篡改是指未经授权修改数据。虽然服务器的内存可能已经“占满”，但在该场景中并没有任何具体数据（如价格或客户记录）被修改或破坏；只是服务被迫停止。
>
> **B：** 这种威胁涉及用户因缺乏证据而否认自己执行过某个操作。僵尸网络并不是在试图“抵赖”自己的行为；它故意制造大量噪声和破坏，以搞垮系统。
>
> **C：** 拒绝服务（DoS）攻击旨在使服务或资源对其预期用户不可用。通过用数百万个虚假请求淹没结账 API，僵尸网络耗尽了服务器的资源（如内存和 CPU），导致系统崩溃或严重变慢，从而阻碍了正常顾客。
>
> **D：** 伪装是指盗用身份或假扮成他人。虽然机器人可能假装成“真实”顾客以绕过基本过滤器，但这里描述的<em>影响</em>——服务器不堪重负且顾客无法购买——正是拒绝服务的定义。
>
>
> **解析：** <p>在 STRIDE 框架中，<strong>拒绝服务（Denial of Service，DoS）</strong>对应字母“D”，代表对<strong>可用性（Availability）</strong>的威胁。无论是物理攻击（拔掉服务器电源）还是数字攻击（僵尸网络洪水），任何阻止合法用户访问系统的行为都明确属于这一类别。</p>

## 第 4 题

**题型：** 单选  
**ID：** `147488901`

<p>与使用节点授权器（Node Authorizer）相比，为什么仅使用 RBAC 通常被认为不足以限制 kubelet？</p>

### 选项

**A.** RBAC 无法处理证书轮换。

**B.** RBAC 需要外部身份提供方。

**C.** Linux 节点不支持 RBAC。

**D.** RBAC 角色通常过于宽泛（例如读取所有 Secrets），除非为每个工作节点手动管理复杂的范围限制。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 证书轮换由 kubelet 证书轮换功能和证书 API 处理。RBAC 纯粹用于在身份通过认证后授权其可以<em>执行</em>什么操作；它并不管理底层凭据。
>
> **B：** RBAC 可以与 Kubernetes 内部的 ServiceAccount 或 X.509 客户端证书完美配合工作。它不需要 OIDC、LDAP 或任何其他外部提供方即可运行。
>
> **C：** RBAC 是 Kubernetes API 的核心功能，无论底层操作系统（Linux 还是 Windows）是什么，其行为都完全相同。
>
> **D：** RBAC 是为“静态”权限设计的。要通过 RBAC 让 kubelet 访问 Secrets，你通常需要给它一个具有 <code>get</code> 或 <code>list</code> secrets 权限的角色。然而，RBAC 无法智能地判断“只允许该 kubelet 查看分配给它的 Pod 的 Secrets”。如果没有<strong>节点授权器（Node Authorizer）</strong>，每当 Pod 发生迁移时，你都必须为每个节点手动创建和更新数千个细粒度的角色/绑定，这根本无法管理。
>
>
> **解析：** <p>虽然 RBAC 非常适合人类用户和服务账号，但它是一个“机械”的权限系统——它只检查你是否拥有某项权限，而不检查你请求的<em>上下文</em>。节点授权器（Node Authorizer）则是一个“上下文感知”的授权器。它会实时检查节点名称（Node Name）以及 Pod 与 Secret 之间的归属关系。通过将两者结合，Kubernetes 确保 kubelet 既拥有所需的权限（通过 <code>system:node</code> 角色），又只能对其实际拥有的资源行使这些权限（通过节点授权器）。</p>

## 第 5 题

**题型：** 单选  
**ID：** `147488903`

<p>即使容器处于容器命名空间内，以 UID 0 运行容器的主要安全风险是什么？</p>

### 选项

**A.** 没有风险，因为容器是完美隔离的。

**B.** 容器会消耗更多内存。

**C.** 如果容器逃逸到宿主系统，该进程可能在宿主节点上拥有 root 权限。

**D.** 容器无法访问网络。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 虽然 Linux 命名空间（PID、Mount、Network 等）提供了隔离，但它们并不是“完美”的安全边界。历史上出现过许多“容器逃逸”漏洞，攻击者可借此突破这些边界。
>
> **B：** 用户 ID 是一种安全属性，对资源消耗没有影响。以 root 运行的进程与以普通用户运行的同一进程占用的 RAM 和 CPU 数量相同。
>
> **C：** 在 Linux 中，内核对<strong>UID 0</strong> 的视角通常是全局的。如果以 UID 0 运行的进程成功突破容器（例如通过内核漏洞利用或错误配置的挂载），它就会带着在容器内同样的管理权限进入宿主系统——这使得接管整台物理或虚拟服务器变得轻而易举。
>
> **D：** 拥有 root 身份实际上会让网络绑定更容易，因为它允许进程绑定到特权端口（任何低于 1024 的端口，如 80 或 443）。限制 root 访问是为了限制损害，而不是限制连通性。
>
>
> **解析：** <p>核心风险在于<strong>身份映射（Identity Mapping）</strong>。默认情况下，容器内的 UID 0 会被宿主 Linux 内核视为同一个 UID 0。如果攻击者“逃逸”出容器的隔离环境，内核会将其视为 root 用户，并允许其在宿主上执行任何操作。通过强制使用非 root 用户（例如 UID 5000），你可以确保即使发生逃逸，攻击者落到宿主上时也只是一个无特权用户，无权修改系统文件或访问其他用户的数据。</p>

## 第 6 题

**题型：** 单选  
**ID：** `147488905`

<p>开发人员需要仅在 <code>payment</code> 命名空间内查看 Secrets，以排查应用程序故障。哪种 Kubernetes 对象组合能提供限制最严格且最合适的访问权限？</p>

### 选项

**A.** ClusterRole 和 ClusterRoleBinding

**B.** Role 和 RoleBinding

**C.** ClusterRole 和 RoleBinding

**D.** Role 和 ClusterRoleBinding


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 这授予了集群中所有命名空间下 Secrets 的访问权限，对于仅限特定命名空间的任务而言，这违反了最小权限原则。
>
> **B：** Role 定义在特定命名空间内，RoleBinding 在同一命名空间内将其关联到用户，从而确保用户无法访问其他地方的 Secrets。
>
> **C：** 虽然 RoleBinding 可以将 ClusterRole 限制在单个命名空间内，但通常认为使用本地 Role 来管理本地权限是更好的实践，以保持清晰性。
>
> **D：** （无单独反馈）
>
>
> **解析：** <p>对于特定命名空间的任务，请始终使用 <strong>Role</strong> 和 <strong>RoleBinding</strong>，以确保爆炸半径被限制在该特定边界之内。</p>

## 第 7 题

**题型：** 单选  
**ID：** `147488907`

<p>你正在保护敏感的 <code>production</code> 命名空间，并希望确保除非有特定规则允许，否则 Pod 无法与集群内外的任何对象通信。推荐的第一步是什么？</p>

### 选项

**A.** 从所有工作节点上移除 kube-proxy。

**B.** 实施“拒绝所有（deny-all）”的 NetworkPolicy。

**C.** 将 <code>automountServiceAccountToken</code> 字段设置为 false。

**D.** 为每个 Pod 使用类型为 <code>LoadBalancer</code> 的 Service。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 这会破坏集群中所有基于 Service 的网络，并不是流量隔离的标准安全实践。
>
> **B：** 通过创建一个选中所有 Pod 但不包含任何允许的入站（ingress）或出站（egress）规则的 NetworkPolicy，你可以确保建立一个默认阻止一切的“零信任（Zero Trust）”基线。
>
> **C：** 这会阻止 Pod 与 API Server 通信，但无法阻止 Pod 与其他 Pod 或互联网通信。
>
> **D：** 这管理的是外部入站流量，对 Pod 自身的内部隔离或出站能力没有影响。
>
>
> **解析：** <p><strong>默认拒绝所有（default-deny-all）</strong>策略是 Kubernetes 网络安全的基础，确保除非获得显式授权，否则不允许任何流量通过。</p>

## 第 8 题

**题型：** 单选  
**ID：** `147488909`

<p>你需要强制执行一项策略，禁止特定命名空间中的任何 Pod 以 root 身份运行、使用主机网络或挂载主机路径。</p><p>应该为该命名空间应用哪个标签？</p>

### 选项

**A.** pod-security.kubernetes.io/enforce: baseline

**B.** pod-security.kubernetes.io/enforce: restricted

**C.** pod-security.kubernetes.io/warn: privileged

**D.** security.kubernetes.io/mode: strict


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 这会阻止最“危险”的设置（如特权容器），但仍允许一些会被“restricted（受限）”配置档阻止的操作，例如以 root 身份运行。
>
> **B：** 这是最严格的内置 PSA 配置档。它执行“baseline（基线）”的所有规则以及额外的限制，包括强制以非 root 身份运行。
>
> **C：** 这仅在部署期间向用户发出警告，并不会实际阻止特权 Pod 运行。
>
> **D：** 对于内置的 Pod 安全准入（PSA）控制器而言，这不是有效的标签。
>
>
> **解析：** <p><strong>restricted</strong> 配置档是内置 PSA 控制器提供的最高安全级别，为命名空间执行最严格的隔离标准。</p>

## 第 9 题

**题型：** 单选  
**ID：** `147488911`

<p>软件物料清单（SBOM）的主要目的是什么？</p>

### 选项

**A.** 管理集群的用户访问权限。

**B.** 监控命名空间中 Pod 的实时状态。

**C.** 计算云基础设施使用量并开具账单。

**D.** 列出镜像中包含的所有库和依赖项。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 这描述的是基于角色的访问控制（<strong>RBAC</strong>）或身份与访问管理（<strong>IAM</strong>）。SBOM 关注的是软件本身的内部组件，而不是拥有基础设施管理权限的外部用户。
>
> **B：** 这指的是 Kubernetes 集群的<strong>运行时状态</strong>，通过 Kubernetes API（例如 <code>kubectl get pods</code>）获取。而 SBOM 是镜像<em>内部</em>内容的静态清单，无论该镜像当前是否作为 Pod 运行。
>
> **C：** 尽管名称中有“Bill（账单）”一词，但这是一份技术文档，而非财务文档。云账单由<strong>成本管理</strong>工具处理，这些工具跟踪 CPU 和存储时长等资源消耗。
>
> **D：** 这是 SBOM 的主要功能，提供第三方库和模块的全面“配料表”。这种透明度使安全团队能够快速检查新发现的漏洞（CVE）是否影响其软件栈的任何部分。
>

## 第 10 题

**题型：** 单选  
**ID：** `147488913`

<p>Kubernetes 中 Pod 安全标准（PSS）的主要目的是什么？</p>

### 选项

**A.** 为拓扑感知调度分配节点标签。

**B.** 加密存储在容器镜像内的数据。

**C.** 配置用于服务间查询的 DNS 策略。

**D.** 对 Pod 规范强制执行基线（baseline）和受限（restricted）安全控制。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 节点标签和拓扑感知调度与 Kubernetes 调度器及节点亲和性规则相关（例如确保 Pod 运行在 zone-a）。它们控制 Pod 落在哪个节点上，而不是控制 Pod 配置中允许具有哪些安全设置。
>
> **B：** PSS 评估的是 Pod 对象定义（YAML）。它不检查容器镜像本身的二进制内容。镜像加密（例如 OCI 镜像加密）是独立的供应链问题，由容器运行时（如 containerd）和镜像仓库处理，发生在 Pod 启动之前。
>
> **C：** DNS 策略（如 ClusterFirst 或 Default）管理 Pod 如何解析域名。虽然这对连通性很重要，但 PSS 关注的是加强 Pod 的隔离性和权限级别（例如防止容器逃逸），而不是其网络名称解析策略。
>
> **D：** Pod 安全标准（PSS）定义了覆盖整个安全范围的三类策略（Privileged、Baseline、Restricted）。Pod 安全准入（PSA）控制器使用它们来校验 Pod 规范。例如，“Restricted（受限）”标准明确禁止 hostPath 卷、特权模式和以 root 身份运行，确保 Pod 在被接受之前达到最低的安全卫生要求。
>
>
> **解析：** <p>Pod 安全标准（PSS）是已弃用的 PodSecurityPolicy（PSP）的继任者。它们提供了一种清晰、标准化的方式来回答这个问题：“这个 Pod 运行起来安全吗？”</p><p>1. Privileged（特权）：不受限制。（适用于 CNI 插件等系统组件）。</p><p>2. Baseline（基线）：最低程度的限制。（阻止已知的权限提升途径，如 hostNetwork，但允许大多数应用运行）。</p><p>3. Restricted（受限）：高度限制。（强制执行 runAsNonRoot、丢弃权能以及要求使用 seccomp 等最佳实践）。</p><p>通过命名空间标签应用这些标准（例如 pod-security.kubernetes.io/enforce: restricted），管理员可以立即锁定集群的大部分区域，以抵御常见的配置攻击。</p>

## 第 11 题

**题型：** 单选  
**ID：** `147488915`

<p>Kubernetes 的 ValidatingAdmissionWebhook 如何增强安全性？</p>

### 选项

**A.** 通过加密整个 API Server。

**B.** 通过在所有访问控制决策中取代 RBAC。

**C.** 通过在持久化之前校验 API 请求，拒绝不安全的配置。

**D.** 通过在部署后修改 Pod 规范。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** API Server 的加密涉及使用 TLS（传输层安全协议）保护通信通道，以及对 etcd 中的数据进行静态加密。Webhook 本质上是包含逻辑的 HTTP 回调；它们不提供密码学服务，也不处理控制平面的底层加密协议。
>
> **B：** RBAC（基于角色的访问控制）和准入控制器服务于不同的目的。RBAC 回答“谁可以执行此操作？”（例如，Alice 可以创建 Pod 吗？）。准入控制器回答“此操作的内容是否有效？”（例如，Alice 创建的 Pod 安全吗？）。两者缺一不可，不能相互替代。
>
> **C：** ValidatingAdmissionWebhook 在发往 API Server 的请求通过认证和授权后进行拦截。它将请求对象发送到外部服务（如 OPA Gatekeeper 或 Kyverno），由该服务根据特定策略进行检查（例如“所有镜像必须来自 internal-registry.io”）。如果策略检查失败，webhook 会拒绝该请求，从而阻止不安全的对象被写入集群数据库（etcd）。
>
> **D：** 校验型 webhook 无法修改对象；它们只能接受或拒绝对象（只有变更型 webhook 才能修改）。准入控制严格发生在对象被持久化或部署之前。一旦 Pod 开始运行，直到收到更新请求之前，准入控制器都不会再参与其生命周期。
>
>
> **解析：** <p>准入控制器充当 Kubernetes API 的最后一道“守门人”。</p><p>请求流程如下：</p><p>1. 认证（Authentication）：“你是谁？”（用户/令牌）</p><p>2. 授权（Authorization）：“你被允许写入 Pod 吗？”（RBAC）</p><p>3. 变更准入（Mutating Admission）：“让我添加一些默认值。”（例如注入 Sidecar 容器）。</p><p>4. 校验准入（Validating Admission）：“此配置安全吗？”（本题的重点）。</p><p>5. 持久化（Persistence）：保存到 etcd。</p><p>通过使用 ValidatingWebhook，你可以强制执行 RBAC 无法处理的复杂组织策略，例如“开发环境中不允许使用 LoadBalancer”或“容器镜像不得使用 :latest 标签”。</p>

## 第 12 题

**题型：** 单选  
**ID：** `147488895`

<p><strong>场景：</strong></p><p>一名普通用户登录论坛。他们注意到 URL 中包含 role=user。他们手动将 URL 参数改为 role=admin 并重新加载页面，成功访问了管理控制面板。</p><p><strong>问题：</strong></p><p>根据 STRIDE&nbsp;模型，此安全漏洞是哪类威胁的经典示例：</p>

### 选项

**A.** 信息泄露（Information Disclosure）

**B.** 拒绝服务（Denial of Service）

**C.** 权限提升（Elevation of Privilege）

**D.** 伪装（Spoofing）


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 虽然用户最终可能会在管理面板中看到敏感数据，但从“user（普通用户）”角色转变为“admin（管理员）”角色的<em>行为</em>关乎权限和授权，而不仅仅是数据泄露。
>
> **B：** 这种威胁针对的是系统的可用性。修改 URL 参数以获取访问权限不会导致论坛崩溃，也不会阻止其他用户登录。
>
> **C：** 这是权限提升（Elevation of Privilege）的经典定义。当拥有低级别权限的用户在未经适当授权的情况下，设法获得更高权限用户（如管理员）的功能或数据时，就会发生这种情况。
>
> **D：** 伪装关乎身份（例如假扮成“John”）。在本例中，用户仍然以本人的身份登录，但他们将自己的<em>权利</em>扩展到了超出其被分配的范围。
>
>
> **解析：** <p>在 STRIDE 框架中，<strong>权限提升（Elevation of Privilege）</strong>代表对<strong>授权（Authorization）</strong>的威胁。当系统未能验证用户是否确实拥有执行其请求操作的权限时，就会发生这种情况。应用程序仅仅信任 URL 参数（<code>role=admin</code>），而没有在服务器端检查会话，从而允许普通用户将自己“提升”为更强大的角色。</p>

## 第 13 题

**题型：** 单选  
**ID：** `147488917`

<p>为什么建议尽可能以非 root 用户运行 Kubernetes 工作负载？</p>

### 选项

**A.** 由于低权限执行，它会强制容器运行得更快。

**B.** 它阻止容器被调度到某些节点上。

**C.** 它会自动对所有系统调用应用 seccomp 过滤。

**D.** 通过限制对文件系统和内核权能的访问，将容器被攻破的影响降至最低。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 以非 root 用户运行没有性能优势。Linux 内核根据优先级和资源可用性调度和执行进程，与进程关联的用户 ID（UID）无关。安全上下文不会影响 CPU 指令执行速度。
>
> **B：** Kubernetes 调度器根据资源可用性、节点亲和性、污点（taints）和容忍度（tolerations）来放置 Pod。容器进程的内部用户 ID（UID）不是调度指标。以 root 运行的 Pod 和以非 root 运行的 Pod 采用完全相同的调度逻辑。
>
> **C：** Seccomp（安全计算模式）和用户权限是两个独立的安全层。以非 root 用户运行会限制文件权限，而 Seccomp 限制的是系统调用。将用户更改为非 root 并不会自动启用 Seccomp 配置档；必须在 securityContext 中显式配置。
>
> **D：** 如果攻击者攻破了以 root（UID 0）运行的容器，他们就拥有广泛的权限来修改容器内的文件，并可能利用内核漏洞逃逸到宿主系统。以非 root 用户运行可确保即使应用程序被劫持，攻击者也无法修改系统文件或执行特权管理命令，从而显著限制“爆炸半径”。
>
>
> **解析：** <p>以非 root 身份运行是 Kubernetes 中最基本的安全实践之一。它遵循最小权限原则。</p><p>默认情况下，许多容器镜像（如标准的 Docker Hub 镜像）以 root 身份运行。这很危险，原因如下：</p><p>文件系统访问：root 可以覆盖容器中的任何文件。</p><p>容器逃逸：许多容器逃逸漏洞（如 CVE-2019-5736）依赖于容器内的进程拥有 root 权限，从而覆盖 runc 或与宿主内核交互。</p><p>为强制执行这一点，你应该在 Pod 的 securityContext 中设置 runAsNonRoot: true 并指定特定的 runAsUser（例如 1000）。</p>

## 第 14 题

**题型：** 单选  
**ID：** `147488919`

<p>在独立的 Kubernetes 命名空间中运行工作负载的主要安全优势是什么？</p>

### 选项

**A.** 确保不同命名空间中的 Pod 运行在不同的节点上。

**B.** 保证命名空间之间严格的 CPU 和内存隔离。

**C.** 默认加密集群内的 Pod 间流量。

**D.** 提供逻辑边界，从而实现 RBAC 范围限制和策略隔离。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 命名空间是一种逻辑分组机制，而不是物理基础设施约束。默认情况下，Kubernetes 调度器可以将来自“dev”命名空间和“prod”命名空间的 Pod 放在完全相同的工作节点上。物理隔离需要节点亲和性规则、污点/容忍度或独立的节点池。
>
> **B：** 虽然可以对命名空间应用 ResourceQuota 来限制资源总消耗，但对运行中进程实际执行 CPU 和内存限制是在容器层面通过 Linux cgroups（控制组）完成的。命名空间本身只是 API 对象的标签/范围，而不是内核级资源控制器。
>
> **C：** Kubernetes 网络默认是扁平且未加密的。除非被 NetworkPolicy 阻止，否则不同命名空间中的 Pod 通常可以相互通信。加密（mTLS）通常由服务网格（如 Istio 或 Linkerd）或 CNI 插件提供，与 Pod 所在的命名空间无关。
>
> **D：** 这是命名空间的主要功能。它们允许你限定基于角色的访问控制（RBAC）的范围（例如“Alice 是命名空间 A 的管理员，但无权访问命名空间 B”），并有选择地应用安全策略（如 NetworkPolicy 或 Pod 安全标准）。这创建了一种“软多租户”模型，各团队可以独立工作而不会相互干扰资源。
>

## 第 15 题

**题型：** 单选  
**ID：** `147488921`

<p>在 Kubernetes 环境中进行威胁建模的主要目的是什么？</p>

### 选项

**A.** 识别工作负载中的性能瓶颈

**B.** 了解潜在的攻击路径并降低安全风险

**C.** 自动化集群部署

**D.** 取代漏洞扫描工具


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 性能瓶颈（CPU 饥饿、内存压力、Pod 调度延迟等）通过以下方式处理：监控（Prometheus、metrics-server）、负载测试、性能剖析（Profiling）和容量规划。威胁建模关注的是安全威胁，而不是性能或效率问题。
>
> **B：** <ol><li><p>威胁建模是一项主动的安全演练，用于：</p><ul><li><p>识别谁可能发起攻击、可能攻击什么以及如何攻击</p></li><li><p>发现攻击路径，例如：</p><ul><li><p>被攻陷的 Pod → Kubernetes API → 集群范围访问</p></li><li><p>暴露的服务 → 横向移动 → 敏感后端</p></li></ul></li><li><p>评估与以下方面相关的风险：</p><ul><li><p>RBAC 配置错误</p></li><li><p>不安全的 ServiceAccount</p></li><li><p>过度的网络访问</p></li><li><p>薄弱的准入控制</p></li></ul></li></ul></li><li><p>根据发现的问题应用安全控制措施，以降低或消除风险。</p></li></ol>
>
> **C：** <ol><li><p>集群部署自动化通过以下方式实现：</p><ul><li><p>基础设施即代码（IaC）（Terraform、Pulumi）</p></li><li><p>Kubernetes 工具（Helm、Kustomize）</p></li><li><p>CI/CD 流水线</p></li></ul></li><li><p>威胁建模<strong>不会部署任何内容</strong>。</p></li><li><p>相反，它指明了部署期间<strong>应当存在哪些安全控制措施</strong>。</p></li></ol>
>
> **D：** <ol><li><p>漏洞扫描器：</p><ul><li><p>发现镜像、依赖项和主机中已知的 CVE</p></li><li><p>是被动响应且基于特征码的</p></li></ul></li><li><p>威胁建模：</p><ul><li><p>识别<strong>设计层面的风险</strong></p></li><li><p>在<strong>代码或基础设施尚不存在之前</strong>发现问题</p></li><li><p>涵盖扫描器无法检测的逻辑缺陷和滥用场景</p></li></ul></li></ol>
>
>
> **解析：** <p><strong>Kubernetes 环境中的威胁建模是一种结构化的方法，让你在攻击者行动之前先像攻击者一样思考。</strong></p><p>它帮助安全团队：</p><ul><li><p>梳理 Kubernetes 组件（Pod、Service、API Server 等）</p></li><li><p>识别信任边界和入口点</p></li><li><p>理解<strong>攻击者如何在集群中移动</strong></p></li><li><p>确定安全控制的优先级，例如：</p><ul><li><p>最小权限 RBAC</p></li><li><p>NetworkPolicy</p></li><li><p>Pod 安全标准</p></li><li><p>准入控制器</p></li><li><p>Secrets 管理</p></li></ul></li></ul>

## 第 16 题

**题型：** 单选  
**ID：** `147488923`

<p>哪种配置错误最常导致集群内部发生横向移动？</p>

### 选项

**A.** kubelet 被禁用

**B.** 只读根文件系统

**C.** 自动扩缩容被禁用

**D.** 过于宽松的网络策略


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 如果 kubelet 被禁用，Pod 将无法得到妥善管理或调度，通常会破坏节点功能。这影响的是可用性，而不是让攻击者能够在工作负载之间移动。
>
> **B：** 只读根文件系统是一种安全加固控制，用于限制容器内的文件系统写入。它减少攻击影响，而不是助长横向移动。
>
> **C：** 禁用自动扩缩容会影响工作负载在负载下的扩展方式，但不会影响网络访问或信任边界。它不会让攻击者更容易在集群内部横向移动。
>
> **D：** 过于宽松或缺失的 NetworkPolicy 允许整个集群中不受限制的 Pod 间通信。这使得被攻陷的 Pod 能够自由访问其他服务，从而让横向移动变得容易。
>
>
> **解析：** <p>Kubernetes 中的横向移动是指攻击者从一个被攻陷的 Pod 或 Service 转移到集群内的其他 Pod 或 Service。最常见的助长因素是薄弱或过于宽松的网络分段，即 Pod 之间可以自由通信。实施限制性的 NetworkPolicy 是限制爆炸半径并防止攻击者在集群内部扩散的最有效控制措施之一。</p>

## 第 17 题

**题型：** 单选  
**ID：** `147488925`

<p>为什么未经验证的容器镜像来源（provenance）是一种威胁？</p>

### 选项

**A.** 镜像可能过大

**B.** 镜像无法签名

**C.** 镜像无法扫描

**D.** 镜像可能包含恶意或被篡改的代码


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 镜像体积大影响启动时间和资源使用量，但其本身并不是安全威胁。镜像大小与信任或完整性没有直接关系。
>
> **B：** 从技术上讲，无论来源如何，镜像都可以签名。真正的风险在于未经验证镜像由谁创建以及如何构建，就盲目信任签名。
>
> **C：** 即使来源未经验证，仍然可以对镜像进行漏洞扫描。扫描能检测已知问题，但不能保证镜像未被恶意修改。
>
> **D：** 没有经验证的来源，就无法保证镜像由可信来源构建或未被篡改。攻击者可以向不可信镜像注入后门或恶意软件。
>
>
> **解析：** <p>容器镜像来源回答的问题是：<strong>“这个镜像来自哪里，我可以信任它吗？”</strong>来源未经验证意味着构建来源、流水线或完整性无法被信任，攻击者可借此引入绕过传统安全检查的恶意或被篡改代码。将来源验证与签名和策略执行相结合，对于保护容器供应链至关重要。</p>

## 第 18 题

**题型：** 单选  
**ID：** `147488927`

<p>基础设施即代码（IaC）如何降低 Kubernetes 安全风险？</p>

### 选项

**A.** 通过消除对 RBAC 的需求

**B.** 通过实现一致、可审计的配置

**C.** 通过防止运行时攻击

**D.** 通过自动扫描镜像


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 基础设施即代码并不会消除对 RBAC 的需求；它只是以声明式方式定义 RBAC 策略。仍然需要访问控制，并且必须对其进行妥善设计和执行。
>
> **B：** IaC 确保 Kubernetes 配置经过版本控制、可重复执行，并在部署前经过审查。这减少了配置错误，并为安全和合规提供了清晰的审计追踪。
>
> **C：** IaC 作用于构建和部署阶段，而非运行时。运行时攻击需要单独的控制措施，如运行时安全监控和入侵检测。
>
> **D：** 镜像扫描是 CI/CD 或镜像仓库的功能，而不是 IaC 的核心能力。虽然 IaC 可以集成扫描工具，但它本身并不执行扫描。
>
>
> **解析：** <p>基础设施即代码通过使基础设施<strong>可预测、可审查和可重复</strong>来降低 Kubernetes 安全风险。通过在代码中定义集群资源、策略和权限，团队可以最大限度地减少配置漂移，通过审查尽早发现安全问题，并保持强大的可审计性。IaC 增强了安全态势，但必须辅以运行时防护和供应链安全。</p>

## 第 19 题

**题型：** 单选  
**ID：** `147488929`

<p>为什么不应默认认为 Kubernetes Secrets 是完全安全的？</p>

### 选项

**A.** 它们以明文形式存储在 Pod 中

**B.** RBAC 不支持它们

**C.** 默认情况下它们仅经过 base64 编码

**D.** 它们无法加密


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** Secrets 以文件或环境变量的形式挂载到 Pod 中，但 Kubernetes 本身并不会将其以明文形式存储在磁盘上。主要弱点在于其编码和访问方式，而不是简单的明文存储。
>
> **B：** Kubernetes Secrets 完全受 RBAC 策略管控。不安全的访问通常源于过于宽松的 RBAC，而不是缺乏 RBAC 支持。
>
> **C：** Base64 编码是可逆的，无法针对未授权访问提供真正的保护。如果没有静态加密和严格的访问控制，Secrets 很容易被泄露。
>
> **D：** Kubernetes 支持使用 KMS 提供方或内置加密机制对 Secrets 进行静态加密。加密必须显式配置，并非自动启用。
>
>
> **解析：** <p>Kubernetes Secrets 的设计初衷是<strong>方便易用，而非默认提供强大的安全性</strong>。由于它们仅经过 base64 编码，任何能访问 API、etcd 或拥有配置错误的 RBAC 权限的人都可以轻松读取敏感值。为了妥善保护 Secrets，团队必须启用静态加密，通过 RBAC 限制访问，并在高风险环境中考虑使用外部密钥管理器。</p>

## 第 20 题

**题型：** 单选  
**ID：** `147488931`

<p>云原生环境中合规框架的主要目标是什么？</p>

### 选项

**A.** 提升应用性能

**B.** 取代安全测试工具

**C.** 消除所有安全风险

**D.** 强制执行一致的安全与监管控制


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 合规框架关注安全、治理和监管要求，而不是性能优化。性能调优通过监控和容量管理工具处理。
>
> **B：** 合规框架是对安全测试工具的补充，而非取代它们。工具帮助验证合规性，而框架提供规则和结构。
>
> **C：** 没有任何框架能消除所有安全风险；它们旨在将风险降低并管理到可接受的水平。即使在合规系统中，残余风险也始终存在。
>
> **D：** 合规框架定义了标准化控制措施，确保系统满足法律、监管和组织的安全要求。它们促进了云原生环境中的一致性、可审计性和问责制。
>
>
> **解析：** <p>在云原生环境中，合规框架提供了<strong>履行安全与监管义务的结构化方法</strong>。它们定义了所需的控制措施，指导实施并支持审计，确保组织在动态基础设施中一致地应用安全。合规性提升了信任与治理水平，但必须与测试、监控和威胁检测协同工作。</p>

## 第 21 题

**题型：** 单选  
**ID：** `147488933`

<p>哪个框架最适合将安全威胁映射到攻击者技术？</p>

### 选项

**A.** CIS 基准

**B.** NIST 800-53

**C.** MITRE ATT&amp;CK

**D.** ISO 27001


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** CIS 基准为系统加固提供了规范性的配置最佳实践。它们不关注将攻击者行为或技术进行映射。
>
> **B：** NIST 800-53 定义了用于合规和治理的安全与隐私控制。它不描述攻击者如何操作或将各种技术串联起来。
>
> **C：** MITRE ATT&amp;CK 是一个编目真实世界对手战术和技术的知识库。它专门用于在整个攻击生命周期中将威胁映射到攻击者行为。
>
> **D：** ISO 27001 是建立信息安全管理体系的管理框架。它关注流程和控制，而不是攻击者技术。
>
>
> **解析：** <p>将安全威胁映射到攻击者技术需要一个能建模<strong>对手实际行为方式</strong>的框架。MITRE ATT&amp;CK 提供了以威胁为中心的战术、技术和程序（TTP）结构化视图，使其在威胁建模、检测工程和事件响应中极具价值。其他框架侧重于合规或配置，而非对手行为。</p>

## 第 22 题

**题型：** 单选  
**ID：** `147488935`

<p>哪个框架提供针对 Kubernetes 的配置指导？</p>

### 选项

**A.** SOC 1 和 2

**B.** MITRE ATT&amp;CK

**C.** ISO 27701

**D.** CIS Kubernetes 基准


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** SOC 1 关注财务报告控制，而非技术基础设施安全。它不提供针对 Kubernetes 的安全配置。
>
> **B：** MITRE ATT&amp;CK 映射的是攻击者的战术和技术，而非提供配置指导。它解释攻击如何发生，而不是如何加固 Kubernetes 设置。
>
> **C：** ISO 27701 扩展了隐私管理控制，并不关注 Kubernetes 配置。它适用于组织和数据隐私层面，而非集群加固。
>
> **D：** CIS Kubernetes 基准提供了详细的、针对 Kubernetes 的加固与配置建议。它专注于保护集群组件、工作负载和控制平面设置。
>
>
> **解析：** <p>由于 Kubernetes 的复杂性及其共享责任模型，Kubernetes 安全需要<strong>特定于平台的加固指导</strong>。CIS Kubernetes 基准提供了专门针对 Kubernetes 组件的可操作的规范性控制措施，使其成为持续、有效保护集群的最相关框架。</p>

## 第 23 题

**题型：** 单选  
**ID：** `147488897`

<p><strong>场景：</strong></p><p>一名软件开发人员将干净的代码提交到代码仓库。然而，一名恶意内部人员访问了构建服务器，并在二进制文件部署到生产环境之前修改了编译后的二进制文件，植入了后门。</p><p><strong>问题：</strong></p><p>根据 STRIDE&nbsp;模型，编译后未经授权修改二进制文件是哪类威胁的示例：</p>

### 选项

**A.** 伪装（Spoofing）

**B.** 篡改（Tampering）

**C.** 抵赖（Repudiation）

**D.** 信息泄露（Information Disclosure）


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 伪装涉及身份盗用（例如恶意用户冒充开发人员登录）。虽然攻击者是在幕后行动，但这里的核心威胁是产品被篡改，而不是冒充某个人。
>
> **B：** 篡改是指未经授权修改数据或软件。通过修改编译后的二进制文件——改变代码的预期行为以植入后门——攻击者破坏了应用程序的<strong>完整性（Integrity）</strong>。
>
> **C：** 这种威胁涉及用户否认自己执行过某个操作。虽然内部人员可能会试图掩盖踪迹，但修改二进制文件这一具体行为是对文件本身的直接攻击，而不是审计追踪的失效。
>
> **D：** 这类威胁涉及窃取数据。虽然后门<em>最终</em>可能导致数据被盗，但场景中描述的行为是修改软件的逻辑，属于篡改威胁。
>
>
> **解析：** <p>在 STRIDE 框架中，<strong>篡改（Tampering）</strong>是指修改处于静态（如服务器上的二进制文件）或传输中的数据。这个具体场景属于“供应链攻击”，即源代码可能是干净的，但生成的可执行文件在到达最终用户之前遭到了“篡改”。这凸显了为什么文件哈希和代码签名等完整性检查在安全构建流程中至关重要。</p>

## 第 24 题

**题型：** 单选  
**ID：** `147488937`

<p>如果没有为 etcd 启用静态加密，会发生什么？</p>

### 选项

**A.** Pod 启动失败

**B.** 服务网格 mTLS 将无法工作。

**C.** RBAC 被禁用

**D.** TLS 证书不会生成。

**E.** Secrets 以明文形式存储


> [!success]- 答案与解析
> **正确答案：** E
>
> **选项反馈：**
>
> **A：** 即使禁用了静态加密，Pod 也能正常启动和运行。此设置影响的是存储中的数据保护，而不是工作负载的调度或执行。
>
> **B：** 服务网格 mTLS 在应用和 Sidecar 层面运行，独立于 etcd 存储加密。即使禁用了 etcd 静态加密，它仍能完全正常工作。
>
> **C：** RBAC 由 API Server 执行，完全独立于 etcd 加密设置。禁用加密不会改变授权行为。
>
> **D：** TLS 证书的生成和管理独立于 etcd 加密。无论此设置如何，集群通信安全都会持续发挥作用。
>
> **E：** 如果没有静态加密，Kubernetes 会将 Secrets 和其他敏感资源以可读的明文形式存储在 etcd 中。任何能访问 etcd 备份或磁盘数据的人都可以提取敏感信息。
>
>
> **解析：** <p>etcd 是所有 Kubernetes 集群状态（包括 Secrets、ConfigMaps 和凭据）的<strong>可信事实源</strong>。如果未启用静态加密，敏感数据将以明文存储，从而容易通过磁盘访问或备份泄露。启用静态加密是保护 Kubernetes 数据并满足安全与合规要求的关键控制措施。</p>

## 第 25 题

**题型：** 单选  
**ID：** `147488939`

<p>哪个 Kubernetes 组件直接与容器运行时交互？</p>

### 选项

**A.** kube-apiserver

**B.** kubelet

**C.** kube-scheduler

**D.** etcd


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** kube-apiserver 处理所有 API 请求，充当控制平面的前端。它不直接与工作节点上的容器运行时通信。
>
> **B：** kubelet 运行在每个节点上，使用容器运行时接口（CRI）直接与容器运行时通信。它负责启动、停止和监控容器。
>
> **C：** kube-scheduler 决定 Pod 应在哪个节点上运行，但不管理容器。它与容器运行时没有直接交互。
>
> **D：** etcd 是用于持久化集群状态的分布式键值存储。它不与容器或容器运行时交互。
>
>
> **解析：** <p>在 Kubernetes 中，容器生命周期管理发生在<strong>节点级别</strong>。kubelet 充当控制平面与容器运行时之间的桥梁，确保按照 Pod 规范创建和维护容器。其他组件专注于调度、状态存储或 API 处理，而不是与运行时交互。</p>

## 第 26 题

**题型：** 单选  
**ID：** `147488941`

<p>一个恶意工作负载假装成 kubelet 并尝试向集群注册。这属于哪个 STRIDE 类别？</p>

### 选项

**A.** 篡改（Tampering）

**B.** 信息泄露（Information Disclosure）

**C.** 抵赖（Repudiation）

**D.** 伪装（Spoofing）


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 篡改涉及未经授权修改数据或配置。在此场景中，攻击者是在冒充组件，而不是篡改数据。
>
> **B：** 信息泄露涉及未经授权访问敏感数据。所描述的场景侧重于身份欺骗，而不是数据暴露。
>
> **C：** 抵赖与因日志或审计不足而否认所执行的操作有关。它不涉及冒充系统组件。
>
> **D：** 当攻击者假装成合法实体时，就会发生伪装。恶意工作负载冒充 kubelet 是经典的身份伪装攻击。
>
>
> **解析：** <p>在 STRIDE 威胁模型中，<strong>伪装（spoofing）</strong>是指冒充用户、服务或系统组件等受信任的身份。在 Kubernetes 中，强认证（证书、节点身份验证）对于防止恶意工作负载冒充 kubelet 或其他控制平面组件并获得未授权访问至关重要。</p>

## 第 27 题

**题型：** 单选  
**ID：** `147488943`

<p>为什么应当保护 kubelet 端点？</p>

### 选项

**A.** 它们控制镜像拉取

**B.** 它们管理网络策略

**C.** 它们暴露了节点和 Pod 管理功能

**D.** 它们调度工作负载


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 镜像拉取由 kubelet 触发，但通过容器运行时和镜像仓库访问进行控制。保护 kubelet 端点主要不是为了镜像检索。
>
> **B：** NetworkPolicy 由 CNI 插件执行，而不是 kubelet。kubelet 不参与定义或管理网络分段规则。
>
> **C：** kubelet 端点提供了强大的 API，用于管理节点上的 Pod、执行命令和访问日志。如果缺乏保护，攻击者可以深度控制节点及其工作负载。
>
> **D：** 工作负载调度由控制平面中的 kube-scheduler 处理。kubelet 只运行分配给其所在节点的工作负载。
>
>
> **解析：** <p>kubelet 是一个高权限组件，可直接控制节点上的 Pod 和容器。暴露或防护薄弱的 kubelet 端点可能让攻击者执行命令、获取 Secrets 或攻破整个节点。妥善的认证、授权和网络限制对于保护 kubelet API 至关重要。</p>

## 第 28 题

**题型：** 单选  
**ID：** `147488899`

<p>STRIDE 中的字母“T”代表什么？</p>

### 选项

**A.** Targeting（定向）

**B.** Transmission（传输）

**C.** Trust（信任）

**D.** 篡改（Tampering）


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** STRIDE 代表 Spoofing（伪装）、Tampering（篡改）、Repudiation（抵赖）、Information disclosure（信息泄露）、Denial of service（拒绝服务）和 Elevation of privilege（权限提升）。
>
> **B：** STRIDE 代表 Spoofing（伪装）、Tampering（篡改）、Repudiation（抵赖）、Information disclosure（信息泄露）、Denial of service（拒绝服务）和 Elevation of privilege（权限提升）。
>
> **C：** STRIDE 代表 Spoofing（伪装）、Tampering（篡改）、Repudiation（抵赖）、Information disclosure（信息泄露）、Denial of service（拒绝服务）和 Elevation of privilege（权限提升）。
>
> **D：** STRIDE 代表 Spoofing（伪装）、Tampering（篡改）、Repudiation（抵赖）、Information disclosure（信息泄露）、Denial of service（拒绝服务）和 Elevation of privilege（权限提升）。
>
>
> **解析：** <p>STRIDE 代表 Spoofing（伪装）、Tampering（篡改）、Repudiation（抵赖）、Information disclosure（信息泄露）、Denial of service（拒绝服务）和 Elevation of privilege（权限提升）。</p>

## 第 29 题

**题型：** 单选  
**ID：** `147488945`

<p>RoleBinding 可以引用 ClusterRole 吗？</p>

### 选项

**A.** 可以，并且它将在整个集群范围内授予权限。

**B.** 不可以，因为它们属于不同的 API 版本。

**C.** 不可以，它必须引用 Role

**D.** 可以，但它仅授予该特定命名空间内的权限。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 错误。要授予集群范围的权限，必须使用 ClusterRoleBinding。
>
> **B：** 错误。它们是兼容的。
>
> **C：** 错误。复用 ClusterRole 可以减少重复。
>
> **D：** 正确。这是一种常见模式。你只需定义一次“view” ClusterRole（全局定义），然后使用 RoleBinding 在“dev”命名空间中将其绑定给 Alice。Alice 将获得“view”权限，但仅限于“dev”命名空间。
>

## 第 30 题

**题型：** 单选  
**ID：** `147488947`

<p>为了加固 Web 服务器，防止攻击者在运行时向应用程序目录注入恶意脚本，你应该设置哪个 <code>securityContext</code> 字段？</p>

### 选项

**A.** runAsNonRoot: true

**B.** privileged: false

**C.** allowPrivilegeEscalation: false

**D.** readOnlyRootFilesystem: true


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 将 `runAsNonRoot` 字段设置为 `true` 指定容器必须以非 root 用户运行。虽然这是一种良好的安全实践，但它并不能直接解决攻击者在运行时向应用程序目录注入恶意脚本的问题。
>
> **B：** 将 `privileged` 字段设置为 `false` 可确保容器不以特权模式运行，特权模式可能会提供对宿主系统的无限制访问。虽然这是一种良好的安全实践，但它并不能直接防止攻击者在运行时向应用程序目录注入恶意脚本。
>
> **C：** 将 `allowPrivilegeEscalation` 字段设置为 `false` 可阻止容器内的进程获得额外权限。虽然这对安全性很重要，但它并不能专门解决攻击者在运行时向应用程序目录注入恶意脚本的问题。
>
> **D：** 将 `readOnlyRootFilesystem` 字段设置为 `true` 可阻止对容器内根文件系统的任何写访问。这有助于保护应用程序目录不被试图在运行时注入恶意脚本的攻击者修改，因此是加固 Web 服务器的正确选择。
>
>
> **解析：** <p><code>securityContext</code> 定义了 Pod 或 Container 的权限和访问控制设置。限制文件系统是基本的“纵深防御（Defense in Depth）”策略。</p><ul><li><p><code><strong>readOnlyRootFilesystem: true</strong></code>：这是“锁定”设置。它阻止容器向根磁盘写入任何数据。如果攻击者获得访问权限，他们也无法修改二进制文件或配置文件。</p></li><li><p><code><strong>runAsNonRoot: true</strong></code>：如果镜像尝试以 root 用户（UID 0）运行，确保容器绝不会启动。</p></li><li><p><code><strong>allowPrivilegeEscalation: false</strong></code>：阻止子进程获得比父进程更高的权限（对于防止 <code>setuid</code> 二进制文件被滥用至关重要）。</p></li><li><p><code><strong>privileged: false</strong></code>：确保容器无法直接访问宿主机的内核特性或硬件。</p></li></ul>

## 第 31 题

**题型：** 单选  
**ID：** `147488949`

<p>开发人员尝试将带有 <code>privileged: true</code> 的 Pod 部署到严格执行 <strong>Restricted</strong> 安全配置档的命名空间中。</p><p>Kubernetes 会如何处理这次部署尝试？</p>

### 选项

**A.** Pod 被调度，但容器崩溃。

**B.** API Server 完全拒绝该请求。

**C.** Pod 被部署，但在审计追踪中记录了警告。

**D.** Pod 被部署，但 privileged 标志被静默忽略。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 如果命名空间中的安全配置档严格执行 Restricted 策略，任何部署带有 privileged: true 的 Pod 的尝试都会导致 API Server 完全拒绝该请求。这意味着 Pod 不会被调度，容器也不会崩溃，因为它一开始就不会被允许运行。
>
> **B：** 这是正确选项。当开发人员尝试将带有 privileged: true 的 Pod 部署到严格执行 Restricted 安全配置档的命名空间时，Kubernetes 会通过完全拒绝该请求来处理这次部署尝试。这样做是为了通过禁止特权容器在受限环境中运行，来维护集群的安全性和完整性。
>
> **C：** 如果命名空间中的安全配置档严格执行 Restricted 策略，Kubernetes 将不会部署带有 privileged: true 的 Pod。因此，审计追踪中不会记录警告，因为请求被完全拒绝，Pod 不会被调度。
>
> **D：** 在严格执行 Restricted 安全配置档的命名空间中，Kubernetes 不允许部署带有 privileged: true 的 Pod。privileged 标志会被静默忽略，并且 Pod 不会被部署，从而确保没有特权容器在受限环境中运行。
>
>
> **解析：** <p>Kubernetes 使用<strong>Pod 安全准入（PSA）</strong>来取代已弃用的 PodSecurityPolicy。它根据三个预定义的安全级别评估 Pod：</p><ol><li><p><strong>Privileged（特权）：</strong>“法外之地”。不受限制的策略，提供最广泛的权限级别。</p></li><li><p><strong>Baseline（基线）：</strong>折中方案，在阻止已知权限提升的同时，允许默认（非特权）Pod 配置。</p></li><li><p><strong>Restricted（受限）：</strong>深度加固。遵循要求非 root 用户、丢弃权能以及禁止主机命名空间等最佳实践。</p></li></ol><p><strong>准入模式：</strong></p><ul><li><p><strong>Enforce（强制）：</strong>拒绝任何违反策略的 Pod。</p></li><li><p><strong>Audit（审计）：</strong>允许 Pod，但在审计日志中添加条目。</p></li><li><p><strong>Warn（警告）：</strong>允许 Pod，但向用户返回警告消息（例如在终端中）。</p></li></ul>

## 第 32 题

**题型：** 单选  
**ID：** `147488951`

<p>当你将 Pod 部署到启用了 Istio 服务网格的命名空间时，无需手动配置，Envoy Sidecar 容器就会自动添加到你的 Pod 规范中。哪种 Kubernetes 机制执行了此修改？</p>

### 选项

**A.** ValidatingAdmissionWebhook

**B.** ResourceQuota

**C.** MutatingAdmissionWebhook

**D.** NodeRestriction


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** ValidatingAdmissionWebhook 负责根据特定标准校验并可能拒绝在 Kubernetes 集群中创建或更新资源的请求。它不会在启用了 Istio 服务网格的命名空间中自动向 Pod 规范添加 Sidecar 容器。
>
> **B：** ResourceQuota 是 Kubernetes 中用于限制命名空间内 Pod 可消耗资源数量的机制。它不具备为集成 Istio 服务网格而自动向 Pod 规范添加 Sidecar 容器的功能。
>
> **C：** MutatingAdmissionWebhook 是 Kubernetes 中在向启用了 Istio 服务网格的命名空间部署 Pod 时，自动修改 Pod 规范并添加 Envoy Sidecar 容器的机制。这使得 Istio 功能无需手动配置即可无缝集成。
>
> **D：** 这是一项限制 kubelet（节点代理）可在 API 中修改哪些内容的安全措施（例如防止节点修改其他节点的标签）；它不参与 Pod 注入。
>
>
> **解析：** <p>准入控制器是插件，在请求通过认证之后、但在持久化到数据库（etcd）之前，拦截发往 Kubernetes API Server 的请求。</p><p><br></p><ul><li><p><strong>流程：</strong>API Server 分两个截然不同的阶段处理请求：</p><p><br></p><ol><li><p><strong>变更阶段（Mutating Phase）：</strong>修改请求。例如设置默认存储类、添加 Sidecar（Istio/Linkerd）或设置默认安全上下文。</p></li><li><p><strong>校验阶段（Validating Phase）：</strong>检查最终对象。例如强制执行策略（OPA/Kyverno）、确保名称唯一或检查配额限制。</p></li></ol></li></ul><p>如果任一阶段中的任何控制器拒绝该请求，整个操作都会被拒绝。</p>

## 第 33 题

**题型：** 单选  
**ID：** `147488953`

<p>为了遵守要求所有进程以 UID 为 1000 的服务账号而非默认 root 身份运行的安全策略，必须在 Pod 清单中显式定义哪个 <code>securityContext</code> 字段？</p>

### 选项

**A.** runAsUser

**B.** runAsGroup

**C.** fsGroup

**D.** supplementalGroups


> [!success]- 答案与解析
> **正确答案：** A
>
> **选项反馈：**
>
> **A：** 必须在 Pod 清单中显式定义 securityContext 的 'runAsUser' 字段，以指定容器进程应在哪个 UID 下运行。这确保容器内的所有进程都以指定的 UID 为 1000 的服务账号运行，而不是默认的 root 用户。
>
> **B：** 在此场景中，securityContext 的 'runAsGroup' 字段不是正确选择。它用于指定容器进程应在哪个 GID 下运行，而不是 UID。因此，它无法满足以 UID 为 1000 的服务账号运行进程的要求。
>
> **C：** securityContext 的 'fsGroup' 字段用于指定 GID，使容器内所有运行的进程在文件系统上都能访问指定的组 ID。它与指定进程应在哪个 UID 下运行没有直接关系，因此不满足以 UID 为 1000 的服务账号运行进程的要求。
>
> **D：** securityContext 的 'supplementalGroups' 字段用于指定应应用于容器进程的附加组 ID。它没有解决以 UID 为 1000 的服务账号运行进程这一具体要求。因此，它不是此场景中遵守安全策略的正确选择。
>
>
> **解析：** <p>控制<em>谁</em>来运行进程是容器安全的关键第一步。<code>securityContext</code> 允许对 Linux 自主访问控制（DAC）进行细粒度控制。</p><ul><li><p><strong>用户与组：</strong></p><ul><li><p><code><strong>runAsUser</strong></code>：定义“我是谁？”（即 UID）。</p><p><br></p></li><li><p><code><strong>runAsGroup</strong></code>：定义“我的主要团队是什么？”（即主 GID）。</p><p><br></p></li></ul></li><li><p><strong>存储访问：</strong></p><ul><li><p><code><strong>fsGroup</strong></code>：定义“谁拥有共享文件？”Kubernetes 递归修改挂载卷的权限以匹配此 GID，以便容器可以对其进行读写。</p><p><br></p></li></ul></li><li><p><strong>作用范围：</strong>这些设置可以应用于 <strong>Pod 级别</strong>（适用于所有容器）或 <strong>Container 级别</strong>（覆盖 Pod 设置）。</p></li></ul>

## 第 34 题

**题型：** 单选  
**ID：** `147488955`

<p>你已经成功部署了 <code>NetworkPolicy</code> 对象来限制命名空间中的流量，但你注意到所有 Pod 之间仍然可以不受限制地相互通信。</p><p>通常是什么限制导致了这种失效？</p>

### 选项

**A.** NetworkPolicy 创建在了 kube-system 命名空间中

**B.** NetworkPolicy 的 ingress 字段为空

**C.** Pod 不具有 net-admin 权能。

**D.** CNI 插件不支持 NetworkPolicy。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 在 kube-system 命名空间中创建 NetworkPolicy 不会对其他命名空间内的 Pod 通信产生任何影响。NetworkPolicy 是特定于命名空间的，只对部署该 NetworkPolicy 的同一命名空间内的 Pod 应用限制。在 kube-system 命名空间中创建 NetworkPolicy 不会影响其他命名空间中的 Pod 通信。
>
> **B：** 为空或缺失的 ingress 字段通常会阻止<em>所有</em>传入流量（默认拒绝），而不是允许一切自由通过。
>
> **C：** 网络策略由节点上的 Kubernetes 网络基础设施（CNI）执行，而不是由各个 Pod 内部的权能或许可来执行。
>
> **D：** CNI 插件负责在 Kubernetes 集群中实现 NetworkPolicy 并执行网络限制。如果所使用的 CNI 插件不支持 NetworkPolicy，NetworkPolicy 对象中定义的限制将不会被应用，导致 Pod 通信不受限制。
>
>
> **解析：** <p>默认情况下，Kubernetes 使用“扁平网络”，这意味着所有 Pod 都可以不受限制地与所有其他 Pod 通信。<code>NetworkPolicy</code> 是改变这一状况的防火墙机制。</p><p><br></p><ul><li><p><strong>“执行者”：</strong>Kubernetes API Server 存储策略，但由 <strong>CNI 插件</strong>（容器网络接口）执行。</p><ul><li><p><em>支持：</em>Calico、Cilium、Weave Net、Antrea。</p></li><li><p><em>不支持：</em>Flannel（标准版）、AWS VPC CNI（不带附加组件）。</p></li></ul></li></ul>

## 第 35 题

**题型：** 单选  
**ID：** `147488957`

<p>为了实现严格的后端防火墙规则，使数据库 Pod 仅接受来自带有 <code>role: frontend</code> 标签的 Pod 的连接，必须在 <code>NetworkPolicy</code> 的 ingress 部分定义哪个字段？</p>

### 选项

**A.** namespaceSelector

**B.** podSelector

**C.** ipBlock

**D.** serviceAccountSelector


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 该选择器根据标签匹配<em>整个命名空间</em>（例如允许来自“production”命名空间中任何 Pod 的流量）。它不按单个 Pod 的标签进行过滤。
>
> **B：** podSelector 字段用于定义一个选择器，指定允许哪些 Pod 向数据库 Pod 传入流量。在本例中，将 podSelector 设置为匹配带有 role: frontend 标签的 Pod，可确保只有带有该特定标签的 Pod 才能连接到数据库 Pod。
>
> **C：** ipBlock 字段用于定义允许传入流量的 CIDR 表示法的 IP 块。它不适合用于指定只有带有特定标签的 Pod 才能连接到数据库 Pod。
>
> **D：** serviceAccountSelector 字段用于定义一个选择器，指定允许哪些 ServiceAccount 传入流量。它不是用于定义只有带有特定标签的 Pod 才能连接到数据库 Pod 的合适字段。
>
>
> **解析：** <p>NetworkPolicy 使用<strong>选择器</strong>来确定“允许谁？”在 <code>ingress</code> 或 <code>egress</code> 规则中，主要有三种将流量加入白名单的方式：</p><ol><li><p><code><strong>podSelector</strong></code>：“允许特定工作负载。”</p><ul><li><p><em>场景：</em>微服务之间的通信（例如前端 → 后端）。</p></li></ul></li><li><p><code><strong>namespaceSelector</strong></code>：“允许特定团队/环境。”</p><ul><li><p><em>场景：</em>允许 Monitoring 命名空间从 App 命名空间抓取指标。</p></li></ul></li><li><p><code><strong>ipBlock</strong></code>：“允许特定的外部 IP。”</p><ul><li><p><em>场景：</em>允许集群外的遗留数据库连接到该应用。</p></li></ul></li></ol>

## 第 36 题

**题型：** 单选  
**ID：** `147488959`

<p>你正在排查发送到 Service ClusterIP 的流量为何没有到达后端 Pod。你怀疑节点底层的包转发规则已损坏或未正确设置。</p><p><code>kube-proxy</code> 如何在&nbsp;Linux 系统中实现这种转发与映射？</p>

### 选项

**A.** 通过更新 /etc/hosts

**B.** 通过修补内核路由表

**C.** 通过重启 CNI 插件

**D.** 通过操作 iptables 或 IPVS


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 更新 /etc/hosts 不是 kube-proxy 在 Linux 系统中实现转发与映射的方法。该文件通常用于静态主机名到 IP 地址的映射，与 kube-proxy 执行的动态路由和转发无关。
>
> **B：** kube-proxy 不是通过在 Linux 系统中修补内核路由表来实现转发与映射的。虽然内核路由表参与网络流量的路由，但 kube-proxy 使用 iptables 或 IPVS 等工具来管理特定于 Kubernetes Service 和 Pod 的路由与转发规则。
>
> **C：** 重启 CNI 插件不是 kube-proxy 在 Linux 系统中实现转发与映射的方式。容器网络接口（CNI）插件负责为容器设置网络，而 kube-proxy 专注于管理 Kubernetes 集群内的网络路由和服务发现。
>
> **D：** kube-proxy 通过操作 iptables 或 IPVS 在 Linux 系统中实现转发与映射。这些工具用于在 Kubernetes 集群中设置包转发、负载均衡和服务发现规则。通过配置这些工具，kube-proxy 确保流量被正确路由到后端 Pod。
>
>
> **解析：** <p><code>kube-proxy</code> 是负责实现 <strong>Kubernetes Service</strong> 抽象的组件。它运行在每个节点上，确保发往虚拟 Service IP 的流量被正确路由到健康的后端 Pod。</p><p>它目前以几种模式之一运行：</p><ul><li><p><strong>iptables（默认/标准）：</strong>使用 Linux 内核的包过滤框架。它安装数千条规则来分散流量（负载均衡）。它很稳定，但在超大规模（数千个 Service）下可能会变慢。</p></li><li><p><strong>IPVS（IP 虚拟服务器）：</strong>使用内核级传输层负载均衡器。由于它使用哈希表而非线性规则列表，因此比 iptables 快得多且更具可扩展性，但需要加载特定的内核模块。</p></li></ul>

## 第 37 题

**题型：** 单选  
**ID：** `147488961`

<p>CIS Kubernetes 基准的主要目的是什么？</p>

### 选项

**A.** 衡量集群的性能。

**B.** 提供安全配置最佳实践清单。

**C.** 审计运行集群的成本。

**D.** 测试 etcd 的故障转移能力。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** CIS Kubernetes 基准的主要目的不是衡量集群的性能，而是专注于安全配置最佳实践，以确保 Kubernetes 环境的安全。
>
> **B：** 此选项正确，因为 CIS Kubernetes 基准提供了安全配置最佳实践清单。它帮助组织遵循行业标准指南，评估并改善其 Kubernetes 集群的安全态势。
>
> **C：** CIS Kubernetes 基准的设计目的不是审计运行集群的成本。它的主要重点是安全实践，并确保集群经过安全加固配置，以防止潜在的安全漏洞。
>
> **D：** 测试 etcd 的故障转移能力不是 CIS Kubernetes 基准的主要目的。虽然故障转移能力对高可用性很重要，但该基准主要关注 Kubernetes 集群的安全配置最佳实践。
>
>
> **解析：** <p><strong>CIS Kubernetes 基准</strong>是一套保护 Kubernetes 集群的全面建议。它本身不是一个软件工具，而是一份冗长的 PDF 文档，详细列出了具体的标志和设置。</p><p>由于手动检查数百项设置非常繁琐，大多数工程师会使用一个名为 <code><strong>kube-bench</strong></code> 的开源工具。它作为 Pod 运行，对照 CIS 基准扫描节点，并生成通过/失败（Pass/Fail）报告。</p>

## 第 38 题

**题型：** 单选  
**ID：** `147488963`

<p>在 Pod 中设置 <code>hostPID: true</code> 的具体危险是什么？</p>

### 选项

**A.** 容器可以修改宿主文件权限。

**B.** 容器会获得一个专用 IP 地址。

**C.** 容器可以查看并终止宿主上的进程。

**D.** 容器可以绕过 CPU 限制。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 在 Pod 中设置 hostPID: true 不会直接影响宿主文件权限。它主要影响宿主系统上运行进程的可见性和控制。
>
> **B：** 在 Pod 中设置 hostPID: true 不会为容器提供专用 IP 地址。此设置专门与容器的进程 ID 命名空间相关。
>
> **C：** 当在 Pod 中设置 hostPID: true 时，容器获得了可见性以及与宿主系统上运行进程交互的能力。这包括查看并可能终止进程的能力，从而构成安全风险。
>
> **D：** 在 Pod 中设置 hostPID: true 不会允许容器绕过 CPU 限制。此设置主要影响进程 ID 命名空间以及容器与宿主系统上进程的交互。
>
>
> **解析：** <p>共享 PID 会破坏进程隔离。它允许容器窥探其邻居进程，或暗杀节点的系统代理进程。</p>

## 第 39 题

**题型：** 单选  
**ID：** `147488965`

<p>API Server 使用什么向 etcd 认证自身？</p>

### 选项

**A.** Bearer 令牌。

**B.** 节点的 SSH 密钥。

**C.** 由 etcd CA 签名的客户端证书。

**D.** 用户名和密码。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 错误。etcd 通常使用证书，而不是 JWT。
>
> **B：** 节点的 SSH 密钥用于节点之间的安全通信，但通常不用于向 etcd 等服务进行认证。因此，它不是 API Server 向 etcd 认证自身的正确选择。
>
> **C：** 由 etcd CA 签名的客户端证书是正确选择，因为这是 etcd 认证的常用方法。API Server 使用此客户端证书向 etcd 证明其身份，确保两个服务之间的安全通信。
>
> **D：** 与使用客户端证书相比，使用用户名和密码进行服务器认证的安全性较低。在此情况下，API Server 需要更强大的方法向 etcd 认证自身，因此用户名和密码不是正确选择。
>

## 第 40 题

**题型：** 单选  
**ID：** `147488967`

<p>要强制执行 <code>Restricted</code> Pod 安全标准，并为命名空间 <code>dev</code> 应用 <code>Enforce</code> 模式，必须添加哪个标签？</p>

### 选项

**A.** pod-security.kubernetes.io/warn: restricted

**B.** pod-security.policy: restricted

**C.** pod-security.kubernetes.io/enforce: restricted

**D.** pod-security.kubernetes.io/audit: restricted


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 标签“pod-security.kubernetes.io/warn: restricted”不是以 Enforce 模式强制执行 Restricted Pod 安全标准的正确标签。此标签通常用于就安全策略发出警告或通知，而不是强制执行策略。
>
> **B：** 错误。这是错误的标签键格式。
>
> **C：** 标签“pod-security.kubernetes.io/enforce: restricted”是以 Enforce 模式强制执行 Restricted Pod 安全标准的正确标签。通过将此标签应用到命名空间“dev”，将以 Enforce 模式强制执行 Restricted Pod 安全标准，确保命名空间中的所有 Pod 都遵守指定的安全限制。
>
> **D：** <code>audit</code> 模式仅记录违规行为。
>

## 第 41 题

**题型：** 单选  
**ID：** `147488969`

<p>Kubernetes 生态系统通常建议在何处强制执行镜像签名校验？</p>

### 选项

**A.** 在容器运行时中。

**B.** 在 CI 流水线中。

**C.** 在准入控制器（ValidatingWebhook）中。

**D.** 在 kubelet 中。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 在容器运行时中强制执行镜像签名校验在 Kubernetes 生态系统中并不常见。虽然容器运行时可以验证镜像签名，但通常建议在更高层级强制执行此校验，以获得更好的安全性和控制力。
>
> **B：** 在 CI 流水线中强制执行镜像签名校验在 Kubernetes 生态系统中并非常见建议。虽然在构建过程中确保镜像安全很重要，但 CI 流水线并不是 Kubernetes 生态系统中强制执行镜像签名校验的理想位置。
>
> **C：** 在 Kubernetes 生态系统中，通常建议在准入控制器（ValidatingWebhook）中强制执行镜像签名校验。准入控制器负责拦截发往 Kubernetes API Server 的请求，并可在允许创建或修改资源之前强制执行镜像签名校验等策略。
>
> **D：** 在 kubelet 中强制执行镜像签名校验在 Kubernetes 生态系统中并不常见。虽然 kubelet 负责管理各个节点上的容器，但它并不是在集群范围内强制执行镜像签名校验的推荐位置。
>

## 第 42 题

**题型：** 单选  
**ID：** `147488971`

<p><strong>场景：</strong></p><p>一名攻击者坐在咖啡馆里，设置了一个名为“Free Coffee Shop Wi-Fi”的 Wi-Fi 热点。顾客以为这是合法网络便连接上去，使攻击者能够拦截他们的流量。</p><p><strong>问题：</strong></p><p>根据 STRIDE 模型，伪装成合法实体（店家的路由器）属于：</p>

### 选项

**A.** 篡改（Tampering）

**B.** 拒绝服务（Denial of Service）

**C.** 伪装（Spoofing）

**D.** 权限提升（Elevation of Privilege）


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 篡改是指未经授权修改数据或系统。在此场景中，攻击者并未修改任何数据或系统，而是假装成合法实体来拦截流量，因此篡改不是正确选项。
>
> **B：** 拒绝服务涉及破坏或阻止对资源或服务的访问。此场景中的攻击者并未拒绝访问资源，而是冒充合法实体来拦截流量，因此拒绝服务不是正确选项。
>
> **C：** 伪装涉及冒充合法实体来欺骗个人或系统。在此案例中，攻击者假装成咖啡馆的路由器以拦截流量，这符合伪装的概念。因此，伪装是正确选项。
>
> **D：** 权限提升是指获得比原本预期更高的访问级别或权限。此场景中的攻击者并未获得更高的权限，而是假装成合法实体来拦截流量，因此权限提升不是正确选项。
>
>
> **解析：** <p>在 STRIDE 框架中，<strong>伪装（Spoofing）</strong>是指任何涉及实体声称自己是某种其并非之物的威胁。它可以适用于人（身份盗用）、IP 地址（IP 伪装），或者如本例中的基础设施（伪造的接入点）。其目标是获得受害者或系统的信任，以绕过最初的安全屏障。</p>

## 第 43 题

**题型：** 单选  
**ID：** `147488973`

<p>攻击者发送了一封看似来自公司 CEO 的电子邮件，诱骗员工透露密码。这属于哪种威胁？</p>

### 选项

**A.** 伪装（Spoofing）

**B.** 篡改（Tampering）

**C.** 信息泄露（Information Disclosure）

**D.** 抵赖（Repudiation）


> [!success]- 答案与解析
> **正确答案：** A
>
> **选项反馈：**
>
> **A：** 此场景中的正确威胁是伪装，因为攻击者冒充公司 CEO，以诱骗员工透露敏感信息（如密码）。这类攻击涉及伪造发件人身份，以获取对信息的未授权访问。
>
> **B：** 篡改是指未经授权修改或变更数据或系统。在此场景中，攻击者并未操纵或更改任何数据；相反，他们假装成他人来欺骗员工。因此，在此语境下篡改不是正确威胁。
>
> **C：** 信息泄露涉及未经授权泄露机密或敏感信息。虽然攻击者最终可能通过伪装攻击获取密码等敏感信息，但攻击的主要目标并不是披露信息，而是欺骗员工。因此，在此场景中信息泄露不是正确威胁。
>
> **D：** 抵赖是指否认已经发生的行为或事件。在此场景中，攻击者并未否认任何行为或事件；相反，他们通过冒充公司 CEO 主动进行欺骗活动。因此，在此语境下抵赖不是正确威胁。
>
>
> **解析：** <p>当你看到攻击者“看似来自”或“冒充”可信来源的场景时——无论是电子邮件地址、网站还是网络 IP——核心威胁就是<strong>伪装（Spoofing）</strong>。请记住，Spoofing 是 STRIDE 中的“S”，专门针对<strong>真实性（Authenticity）</strong>。这里攻击者的目标是打破员工对 CEO 身份的信任，以绕过安全控制（例如员工自身的常识判断）。</p>

## 第 44 题

**题型：** 单选  
**ID：** `147488975`

<p>攻击者利用配置错误的 S3 存储桶下载了 50,000 条客户信用卡号码列表。</p><p>这属于哪个 STRIDE 类别？</p>

### 选项

**A.** 伪装（Spoofing）

**B.** 权限提升（Elevation of Privilege）

**C.** 拒绝服务（Denial of Service）

**D.** 信息泄露（Information Disclosure）


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 伪装是指冒充合法用户或系统以获得未授权访问的行为。在此场景中，攻击者并未假装成他人，而是利用配置错误来访问敏感信息。
>
> **B：** 权限提升涉及对本应受限的资源或能力获得未授权访问。在此案例中，攻击者并未提升自己的权限，而只是访问并下载了敏感信息。
>
> **C：** 拒绝服务涉及破坏或阻止对资源或服务的访问。所描述的场景并未涉及破坏 S3 存储桶或任何相关服务的可用性。
>
> **D：** 信息泄露是指敏感数据遭到未授权暴露。在此案例中，攻击者能够下载客户信用卡号码列表，这显然属于信息泄露类别。
>
>
> **解析：** <p><strong>信息泄露（Information Disclosure）</strong>直接违反了<strong>机密性（Confidentiality）</strong>这一安全属性。在云存储（如 S3 存储桶）语境下，如果本应私有的数据变得可访问——无论是通过黑客攻击还是简单的配置错误——都会被归类为信息泄露，因为数据的保密性已遭到破坏。</p>

## 第 45 题

**题型：** 单选  
**ID：** `147488979`

<p>节点授权器（Node Authorizer）的实现最能体现哪项安全原则？</p>

### 选项

**A.** 纵深防御

**B.** 隐匿式安全

**C.** 最小权限原则

**D.** 职责分离


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 纵深防御是一项安全原则，涉及实施多层安全控制来保护资源。虽然节点授权器可能有助于纵深防御策略，但它并不是其实现所体现的主要原则。
>
> **B：** 隐匿式安全是一种安全实践，依赖隐藏漏洞或弱点来阻止攻击者。节点授权器的实现不符合这一原则，因为它侧重于基于权限控制访问，而不是隐藏信息。
>
> **C：** 这是节点授权器的核心目标。它确保 kubelet 仅拥有执行其工作所需的<strong>最低访问级别</strong>。通过将节点限制为只能查看调度<em>在该特定节点上</em>的 Pod 的 Secrets 和 ConfigMaps，它确保该实体拥有的权限不超过绝对必要的范围。
>
> **D：** 职责分离是一项安全原则，涉及在多个用户之间划分职责，以防止利益冲突并降低未授权操作的风险。虽然节点授权器可能通过控制访问在强制执行职责分离方面发挥作用，但它并不是其实现所体现的主要原则。
>
>
> **解析：** <p>在 Kubernetes 安全语境下，<strong>最小权限原则（PoLP）</strong>旨在限制凭据被盗后的潜在“爆炸半径”。<strong>节点授权器</strong>为集群中最脆弱的部分——工作节点——自动化实现了这一点。通过从“每个节点都能看到一切”的模型转变为“节点只能看到自己特定工作负载”的模型，Kubernetes 在基础设施层面有效实现了 PoLP。</p>

## 第 46 题

**题型：** 单选  
**ID：** `147488981`

<p>哪项安全上下文设置可以缓解攻击者修改容器文件系统以安装恶意软件的风险？</p>

### 选项

**A.** <code>runAsUser: 1000</code>

**B.** <code>capabilities: drop: [ALL]</code>

**C.** <code>allowPrivilegeEscalation: false</code>

**D.** <code>readOnlyRootFilesystem: true</code>


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 'runAsUser: 1000' 设置指定容器进程应以哪个用户 ID 运行。虽然设置特定的用户 ID 可以增强安全性，但它并不能直接缓解攻击者修改容器文件系统以安装恶意软件的风险。
>
> **B：** 'capabilities: drop: [ALL]' 设置限制容器进程可使用的权能。虽然丢弃所有权能可以通过限制容器可执行的操作来增强安全性，但它并不能专门缓解攻击者修改容器文件系统以安装恶意软件的风险。
>
> **C：** 'allowPrivilegeEscalation: false' 设置控制容器内的进程能否获得额外权限。虽然此设置通过防止权限提升来增强安全性，但它并不能直接解决攻击者修改容器文件系统以安装恶意软件的风险。
>
> **D：** 'readOnlyRootFilesystem: true' 设置阻止对容器根文件系统的任何写操作，使其变为只读。这有效缓解了攻击者修改文件系统以安装恶意软件的风险，因为他们无法对根文件系统进行任何更改。
>

## 第 47 题

**题型：** 单选  
**ID：** `147488977`

<p>STRIDE 中的字母“S”代表什么？</p>

### 选项

**A.** Security（安全）

**B.** 伪装（Spoofing）

**C.** Snooping（窥探）

**D.** Segmentation（分段）


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** STRIDE 中的“S”不代表 Security（安全）。虽然安全性是 STRIDE 模型的一个重要方面，但它由该缩写词中的其他字母表示。
>
> **B：** STRIDE 中的“S”代表 Spoofing（伪装）。伪装是指冒充用户或系统以获得未授权访问的行为，这是网络安全中的常见威胁。
>
> **C：** Snooping（窥探）不是 STRIDE 中“S”所代表的词。Snooping 通常指未经授权访问数据或信息，但它不是 STRIDE 中“S”所涵盖的特定威胁类别。
>
> **D：** Segmentation（分段）不是 STRIDE 中“S”的正确对应词。分段是指将网络划分为更小的部分以提高安全性，但它不是 STRIDE 中“S”所针对的特定威胁类别。
>
>
> **解析：** <p>STRIDE 代表 <strong>S</strong>poofing（伪装）、<strong>T</strong>ampering（篡改）、<strong>R</strong>epudiation（抵赖）、<strong>I</strong>nformation disclosure（信息泄露）、<strong>D</strong>enial of service（拒绝服务）和 <strong>E</strong>levation of privilege（权限提升）。</p>

## 第 48 题

**题型：** 单选  
**ID：** `147491017`

<p>容器可以直接绑定到节点上的 80 端口。</p><p><br>哪项设置使这成为可能？</p>

### 选项

**A.** hostPID: true

**B.** privileged: true

**C.** hostNetwork: true

**D.** shareProcessNamespace: true


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** `hostPID: true` 设置允许容器共享宿主系统的进程 ID 命名空间，但它并不能直接使容器绑定到节点上的 80 端口。此设置更多地与容器内的进程管理相关，而不是网络端口绑定。
>
> **B：** `privileged: true` 设置授予容器在宿主系统上的更高权限，但它并不会专门使容器绑定到节点上的 80 端口。此设置更多关乎整体系统访问和控制，而不是网络端口绑定。
>
> **C：** 此设置绕过容器隔离的网络栈，直接使用节点的网络。由于容器共享宿主的 IP，它可以直接绑定到节点的 80 端口。
>
> **D：** 这允许同一 Pod 内的容器查看彼此的进程并发送信号。它用于容器间通信，而不是宿主级网络。
>

## 第 49 题

**题型：** 单选  
**ID：** `147491153`

<p>一个没有 <code>hostPID: true</code> 的 Pod 尝试使用 <code>ps aux</code> 列出宿主进程。<br>它会看到什么？</p>

### 选项

**A.** 内核线程

**B.** 仅其自身的容器进程

**C.** 所有节点进程

**D.** 完全看不到任何进程

**E.** kube-apiserver 审计日志


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 内核线程是运行在内核空间的系统进程，不与任何特定用户或容器关联。没有 hostPID 的 Pod 在尝试使用 ps aux 列出宿主进程时，将无法查看内核线程。
>
> **B：** 没有 hostPID 的 Pod 在尝试使用 ps aux 列出宿主进程时，只能看到其自身的容器进程。该 Pod 与节点上运行的其他容器和系统进程是隔离的。
>
> **C：** 没有 hostPID 的 Pod 在尝试使用 ps aux 列出宿主进程时，将能看到所有节点进程。这是因为没有 hostPID 的 Pod 可以查看节点上运行的所有进程，包括其自身容器之外的进程。
>
> **D：** 没有 hostPID 的 Pod 在尝试使用 ps aux 列出宿主进程时，将完全看不到任何进程。没有 hostPID，Pod 就不具备查看节点上运行的任何进程所需的权限。
>
> **E：** kube-apiserver 审计日志是与 API Server 活动相关的特定日志，与节点上运行的进程无关。
>

## 第 50 题

**题型：** 单选  
**ID：** `147491301`

<p>容器在容器内将自己的应用进程视为 PID 1。</p><p>哪个 Linux 命名空间负责此行为？</p>

### 选项

**A.** Network 命名空间

**B.** IPC 命名空间

**C.** Mount 命名空间

**D.** PID&nbsp;命名空间


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** Network 命名空间负责隔离网络资源，如网络接口、IP 地址和路由表。它不控制容器内 PID 1 进程的行为。
>
> **B：** IPC 命名空间负责隔离进程间通信资源，如消息队列和共享内存段。它不控制容器内 PID 1 进程的行为。
>
> **C：** Mount 命名空间负责隔离进程所看到的文件系统挂载点。它不控制容器内 PID 1 进程的行为。
>
> **D：** PID 命名空间负责隔离进程所看到的进程 ID。该命名空间允许容器内的进程将自身视为 PID 1，这对于管理容器的生命周期和行为至关重要。
>

## 第 51 题

**题型：** 单选  
**ID：** `147491307`

<p>当 <code>kube-apiserver</code> 向 <code>kubelet</code> 发起连接时，<code>kube-apiserver</code> 会向 <code>kubelet</code> 出示哪种类型的证书来认证自身？</p>

### 选项

**A.** 服务器证书

**B.** 中间证书

**C.** 根证书

**D.** 客户端证书


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 服务器证书由连接的接收端用于向调用方证明其身份。在此场景中，kubelet（接收方）使用其服务器证书向 API Server 证明自己是合法节点。
>
> **B：** 中间证书充当根 CA 与最终证书之间的桥梁，以增强安全性。虽然它们是握手期间“信任链”的一部分，但它们并不是 API Server 的主要身份证书。
>
> **C：** 根证书（CA）是用于签发和验证集群中所有其他证书的可信机构。它不是由 API Server 用来标识自身的，而是由 kubelet 用来验证 API Server 的证书是否合法。
>
> **D：** 当 API Server 发起连接时，它在请求中充当“客户端”。它必须向 kubelet 出示客户端证书，以证明其拥有在该节点上访问日志或执行命令的授权权限。
>

## 第 52 题

**题型：** 单选  
**ID：** `147491485`

<p>在评估不同安全漏洞的潜在影响时，以下哪种场景是对手对 Kubernetes 集群发起高影响拒绝服务（DoS）攻击的最有效途径？</p>

### 选项

**A.** 在单个容器化 Pod 内成功执行恶意代码。

**B.** 获得对 default 命名空间中敏感 ConfigMap 的只读访问权限。

**C.** 获得对底层工作节点操作系统的未授权访问。

**D.** 利用配置错误的 NetworkPolicy 拦截两个 Pod 之间的流量。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 如果对手在 Pod 中执行代码，其影响通常受到 Linux 命名空间、cgroups 和资源限制的约束。他们可以导致该特定应用程序崩溃，但除非找到突破漏洞，否则他们会被“困”在容器内。
>
> **B：** 对 ConfigMap 的只读访问提供了信息（侦察），但不允许对手消耗 CPU/内存或删除 Pod。
>
> **C：** <p>一旦对手获得了对工作节点的访问权限，他们就可以：</p><ol><li><p>耗尽宿主资源：消耗物理或虚拟机的全部 CPU/内存，导致 <code>kubelet</code> 故障，节点变为 <code>NotReady</code>。</p></li><li><p>破坏运行时：直接停止或删除容器运行时（例如 <code>containerd</code> 或 <code>CRI-O</code>），从而同时终止该宿主上运行的所有 Pod。</p></li><li><p>横向移动：访问本地卷、Secrets，并可能获取节点身份（kubeconfig）以攻击 API Server。</p></li></ol>
>
> **D：** 这种攻击仅限于两个 Pod 之间的特定网络路径。它不会威胁节点或集群控制平面的健康。
>

## 第 53 题

**题型：** 单选  
**ID：** `147491499`

<p>开发人员删除了绑定到某个 PV 的 PVC，该 PV 的 <code>reclaimPolicy</code> 设置为 <code>Retain</code>。PV 的最终状态是什么？</p>

### 选项

**A.** PV 会从基础设施中自动删除。

**B.** PV 立即可供新的 PVC 绑定。

**C.** PV 保持 <code>Released</code> 阶段，其数据保持完整。

**D.** PV 转为 <code>Failed</code> 状态，直到手动清除数据。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 只有当 <code>reclaimPolicy</code> 设置为 <code>Delete</code> 时，PV 才会自动删除。使用 <code>Retain</code> 时，Kubernetes 不会移除 PV 或其底层存储。
>
> **B：** 处于 Released 状态的 PV 不会自动变为可复用。管理员必须手动清除数据并重置 PV，然后才能绑定到新的 PVC。
>
> **C：** 当绑定的 PVC 被删除且回收策略为 <code>Retain</code> 时，PV 会转为 <strong>Released</strong> 状态。底层数据会被保留，在复用之前需要手动清理。
>
> **D：** Kubernetes 不会在正常回收过程中将 PV 转为 Failed 状态。<code>Failed</code> 通常表示在配置或回收期间发生错误，而不是标准的 PVC 删除行为。
>

## 第 54 题

**题型：** 单选  
**ID：** `147491511`

<p>在 Kubernetes 中，当持久卷（PersistentVolume，PV）在其绑定的持久卷声明（PersistentVolumeClaim，PVC）被删除后释放时，卷清理或保留的行为在哪里定义？</p>

### 选项

**A.** 在 PersistentVolumeClaim 的 <code>volumeMode</code> 下

**B.** 在 StorageClass 的 <code>allowVolumeExpansion</code> 下

**C.** 在 PersistentVolume 的 <code>persistentVolumeReclaimPolicy</code> 下

**D.** 在 Pod 规范的 <code>volumeMounts</code> 下


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 此字段决定卷应挂载为 Filesystem（格式化为 ext4/xfs）还是 Block 设备（原始存储）。它定义了应用如何与磁盘交互，但对声明删除后磁盘会发生什么没有影响。
>
> **B：** 这是一个布尔设置，仅用于启用或禁用用户在卷配置完成后调整其大小的能力。虽然 <code>StorageClass</code> 可以为其创建的 PV <em>设置</em>默认回收策略，但此特定字段严格用于容量管理，而非清理。
>
> **C：** 这是显式管理 PVC 删除后存储生命周期的正确字段。它支持三种模式——Retain（保留数据）、Delete（擦除云盘/本地磁盘）或 Recycle（清除文件）——确保集群知道是保留还是销毁后端资产。
>
> **D：** 这是一种运行时配置，告诉 Kubernetes 将卷挂载到容器目录树中的哪个位置（例如 <code>/var/lib/mysql</code>）。它仅与 Pod 共存亡，对底层 PersistentVolume 的生命周期或保留没有任何控制。
>

## 第 55 题

**题型：** 单选  
**ID：** `147491517`

<p>在 Kubernetes 中，为什么将 <code>system:masters</code> 组分配给个人用户客户端证书用于日常操作本身就存在危险？</p>

### 选项

**A.** 每次用户登录时都需要手动刷新 API Server。

**B.** 它将用户限制为只能查看 <code>kube-system</code> 命名空间内的资源。

**C.** 它允许用户使用不安全的 HTTP 连接代替 HTTPS。

**D.** 它绕过所有 RBAC 授权检查，使得无法限制用户的权限。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 当用户使用客户端证书进行认证时，Kubernetes 不需要重启或刷新 API Server。认证是动态处理的。
>
> **B：** <code>system:masters</code> 提供完整的集群范围管理权限，而不是限于命名空间或只读的访问。
>
> **C：** 通过客户端证书进行 Kubernetes API 认证始终使用 TLS；组成员身份对传输安全没有影响。
>
> **D：** <code>system:masters</code> 组映射到内置的 <code>cluster-admin</code> 角色，该角色绕过 RBAC 限制并授予对整个集群的无限制访问。
>

## 第 56 题

**题型：** 单选  
**ID：** `147491317`

<p>在现代 CI/CD 流水线中，安全团队通常同时使用静态代码分析和漏洞扫描。</p><p>以下哪项最准确地描述了这两种方法之间的主要区别？</p>

### 选项

**A.** 静态代码分析通过在沙箱中执行应用程序来识别漏洞，而漏洞扫描在不执行的情况下检查源代码。

**B.** 静态代码分析仅用于 Terraform 等基础设施即代码（IaC）文件，而漏洞扫描专用于应用程序二进制文件。

**C.** 静态代码分析提供针对主动攻击的实时防护，而漏洞扫描是仅在设计阶段执行的时点检查。

**D.** 静态代码分析专注于识别应用程序源代码中的安全缺陷和逻辑错误，而漏洞扫描识别操作系统软件包、依赖项或容器镜像中的已知弱点（CVE）。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 这是错误的，因为静态代码分析从不执行应用程序；它扫描的是原始源代码或配置文件。涉及在沙箱或测试环境中运行代码以查找缺陷的分析称为动态分析（DAST）。
>
> **B：** 这是错误的，因为两种工具的适用范围都很广且相互重叠。静态代码分析用于源代码和基础设施即代码（如 Terraform/YAML），而漏洞扫描针对容器镜像、二进制文件和第三方依赖项。
>
> **C：** 这是错误的，因为两者都是主动扫描技术，而不是防御保护工具。针对主动攻击的实时防护是运行时安全（如 Falco）或 Web 应用防火墙（WAF）的职责。
>
> **D：** 静态代码分析&nbsp; 检查你编写的自定义代码，以发现硬编码机密信息或不安全语法等逻辑缺陷。漏洞扫描则对照已知漏洞（CVE）数据库检查第三方库和操作系统软件包。
>

## 第 57 题

**题型：** 单选  
**ID：** `147488983`

<p>在威胁建模演练中识别“信任边界”的主要目的是什么？</p>

### 选项

**A.** 记录哪些开发人员是可信的。

**B.** 确定使用哪个云提供商。

**C.** 计算安全漏洞的代价。

**D.** 精确定位数据在不同权限或安全级别的域之间流动的位置，明确指出必须在哪里应用安全控制（如认证）。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 在威胁建模演练中识别“信任边界”并不是记录哪些开发人员可信。它更侧重于理解数据在不同安全域之间的流动位置，并确保采取适当的安全控制措施。
>
> **B：** 在威胁建模演练中识别“信任边界”与确定使用哪个云提供商无关。它侧重于理解并保护不同安全域之间的数据流，以增强系统的整体安全态势。
>
> **C：** 在威胁建模演练中识别“信任边界”不是计算安全漏洞的代价。它更侧重于理解并保护不同安全域之间的数据流，以防止漏洞事件发生。
>
> **D：** 在威胁建模演练中识别“信任边界”的主要目的是精确定位数据在不同权限或安全级别之间转换的位置。这有助于明确指出需要在哪里实施认证机制等安全控制措施，以保护数据流。
>

## 第 58 题

**题型：** 单选  
**ID：** `147491531`

<p>如果发生安全漏洞，且攻击者使用了绑定到 <code>system:masters</code> 的证书，为什么与标准 RBAC 角色相比，取证分析和修复会困难得多？</p>

### 选项

**A.** <code>system:masters</code> 组会自动加密所有审计日志。

**B.** 这些证书每 15 分钟过期一次，不会留下攻击者的任何踪迹。

**C.** Kubernetes API Server 不记录 <code>system:masters</code> 执行的操作。

**D.** 不替换集群 CA 并生成一套新证书，就无法使用 RBAC 撤销或限制此组的权限。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 审计日志加密是集群配置的选择，与 <code>system:masters</code> 等组成员身份无关。
>
> **B：** 客户端证书通常具有较长的有效期，且过期时间与取证可追溯性无关。
>
> **C：** 启用审计日志后，<code>system:masters</code> 发出的请求会像任何其他经过认证的用户一样受到完整审计。
>
> **D：** Kubernetes 无法“检查”证书是否已被吊销。因此，攻击者的证书在其自然到期日之前始终保持有效且完全授权。<br><br>为了阻止攻击者，你必须轮换集群 CA——这实际上相当于更换整个集群的“锁”——这就需要为每个节点、用户和控制平面组件重新签发证书。
>

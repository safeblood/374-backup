---
title: "练习测试 1"
aliases:
  - "Practice Test 1"
tags:
  - KCSA
  - 云原生安全
  - 题库
pass_percent: 70
question_count: 50
source_file: "001 Practice Test 1.html"
---

# 练习测试 1

> [!info] 使用说明
> 本文件由题库 HTML 转换而来，保留原有 HTML 标签和代码格式。答案与解析默认折叠，展开即可核对。

## 第 1 题

**题型：** 单选  
**ID：** `147485813`

<p>在云原生环境的 4Cs 安全模型中，哪个特定层级负责加固 Kubernetes 控制平面，包括 API Server 和分布式数据存储（etcd）等组件？</p>

### 选项

**A.** Cloud 层

**B.** Code 层

**C.** Container 层

**D.** Cluster 层


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** Cloud 层是安全栈的基础，关注云服务商（如 AWS、Azure 或 Google Cloud）提供的底层基础设施的安全，负责物理安全、硬件隔离，但不负责具体的 Kubernetes 控制平面组件。
>
> **B：** Code 层是该模型最内层的层级，关注实际应用程序逻辑的安全性，确保源代码中不存在漏洞或缺陷（如 SQL 注入）。
>
> **C：** Container 层位于 Cluster 层与 Code 层之间，负责应用程序的打包（容器镜像）和运行时环境。该层的安全涉及镜像签名、基础镜像漏洞扫描和运行时隔离，但不管理 Kubernetes 的管理组件（如 API Server）。
>
> **D：** Cluster 层负责 Kubernetes 编排平台的安全配置与运行，具体包括保护 API Server、etcd（键值存储）、调度器等控制平面组件，以及管理集群内的 NetworkPolicy 和 RBAC。
>
>
> **解析：** 云原生安全的 4Cs 代表了一种“纵深防御”方法，每一层都建立在外部层的安全基础之上。如果容器被攻破，就无法完全保护代码的安全；如果集群被攻破，就无法保护容器的安全。
> 
> Cloud：基础设施底座（硬件/云服务商）。
> 
> Cluster：编排平台（Kubernetes/控制平面）。
> 
> Container：应用程序打包（Docker/镜像）。
> 
> Code：逻辑（应用程序/库）。
> 
> 由于题目特别询问了 API Server 和 etcd——它们是管理 Kubernetes 状态的核心管理组件——因此该职责严格归属于 Cluster 层。

## 第 2 题

**题型：** 单选  
**ID：** `147485815`

<p>Enterprise Corp 已决定实施 Pod 安全准入（PSA）“restricted”策略。这有助于缓解哪类风险？</p>

### 选项

**A.** 对云服务商加密密钥的非受控访问。

**B.** 因不安全的 Pod 配置（例如以 root 身份运行）导致的容器逃逸。

**C.** 因缺少 OpenID Connect（OIDC）配置而导致 API Server 访问不安全。

**D.** 不同命名空间中的 Pod 之间通信不安全。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** PSA 是 Kubernetes 内部的机制。访问云加密密钥（如 AWS KMS）由云 IAM 角色或 Kubernetes Secret/CSI 驱动程序处理，而不是由 Pod 准入策略处理。
>
> **B：** “restricted”配置文件强制要求容器必须以非 root 用户运行，从而降低了被攻破的容器获取底层节点 root 访问权限的风险。
>
> **C：** OIDC 与认证：这涉及身份与访问管理（IAM），以及用户或服务如何向 Kubernetes API Server 证明自身身份。Pod 安全准入（PSA）是一种准入控制器，它不关心你是<em>谁</em>（认证），也不关心你被允许执行<em>什么</em>操作（授权/RBAC）；它只关心 Pod 在获准于集群上运行之前的<em>配置形态</em>。
>
> **D：** 这是一个网络相关问题。PSA 不关心流量，只关心 Pod 的配置。要阻止 Pod 之间互相通信，应使用 NetworkPolicy。
>
>
> **解析：** Pod 安全准入（PSA）是 Kubernetes 内置的准入控制器，用于强制执行 Pod 安全标准（PSS）中定义的安全标准。这些标准分为三个级别：
> 
> Privileged：不受限制；实际上允许已知的权限提升（用于系统控制器）。
> 
> Baseline：最低限度限制；防止已知的权限提升，但允许常见的容器配置。
> 
> Restricted：严格限制；遵循当前 Pod 加固的最佳实践（例如，必须以非 root 运行、无权能、严格的 seccomp 配置文件）。
> 
> 通过应用“restricted”策略，你实际上是在“锁定”Pod，确保即使内部应用程序被攻破，攻击者进行横向移动或影响底层节点的能力也非常有限。

## 第 3 题

**题型：** 单选  
**ID：** `147485817`

<p>一位 DevOps 工程师正在加固生产环境的 Kubernetes 集群，决定将应用程序从标准基础镜像迁移到极简镜像（Distroless）。 </p><p>这种迁移的主要安全优势是什么？</p>

### 选项

**A.** 允许在运行时动态安装软件包，以提高灵活性。

**B.** 自动强制执行 PSA（Pod 安全准入）restricted 配置文件。

**C.** 仅包含应用程序和运行时库，从而最小化攻击面。

**D.** 内置只读文件系统，可覆盖容器安全上下文。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 极简镜像缺少软件包管理器（如 <code>apt</code> 或 <code>yum</code>），这实际上阻止了攻击者在获得访问权限后下载恶意工具。
>
> **B：** Pod 安全准入（PSA）是 Kubernetes 集群级控制机制，用于管理 Pod 规范（例如防止 root 访问）。使用 Distroless 镜像不会配置集群的准入控制器；如果未单独应用 PSA，Distroless 容器仍可能被配置为不安全的运行方式（例如以 root 运行）。
>
> **C：** Distroless 镜像精简到了运行应用程序所需的最低限度，仅包含应用程序二进制文件及其运行时依赖项（如 Python 或 Java 运行时），并移除了所有非必需的 OS 级工具（shell、编辑器等）。这大幅减少了潜在漏洞（CVE）的数量，并清除了攻击者可能用于横向移动的工具。
>
> **D：** 虽然这些镜像通常用于“只读”环境，但文件系统行为是由容器运行时或 Pod 的安全上下文定义的，而不是由镜像本身定义的。
>
>
> **解析：** <p>在 Kubernetes 世界中，容器中的每一个多余文件都可能成为黑客的潜在武器。标准镜像之所以“臃肿”，是因为它们包含了完整的操作系统环境（如 shell 和软件包管理器），而你的代码在运行时很少真正用到这些环境。</p><p>通过切换到<strong>极简（仅含应用）镜像</strong>，你遵循了<strong>最小权限原则</strong>，为容器提供运行所需的绝对最低限度内容。如果攻击者设法利用你的应用程序漏洞，他们会发现自己身处一个“贫瘠”的环境中：没有 <code>/bin/sh</code> 来执行命令，没有 <code>curl</code> 来下载恶意软件，也没有软件包管理器来安装新工具。这极大地缩小了工作负载的“攻击面”。</p>

## 第 4 题

**题型：** 单选  
**ID：** `147485819`

<p>一位 DevOps 工程师正在排查服务账户令牌未自动挂载到 Pod 内部的问题。 </p><p>哪个控制平面组件主要负责这些令牌的签名和生命周期管理？</p>

### 选项

**A.** kube-scheduler。

**B.** 容器运行时接口（CRI）插件。

**C.** 使用 TokenController 的 kube-controller-manager。

**D.** kube-proxy 代理。

**E.** kube-apiserver


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 调度器的唯一职责是监视尚未分配节点的新建 Pod，并为它们选择最合适的运行节点，与身份或令牌管理无关。
>
> **B：** CRI（如 containerd 或 CRI-O）负责在节点上拉取镜像以及启动/停止容器。它会使用 Kubernetes 提供的令牌，但不负责签名或管理这些令牌。
>
> **C：** 该组件运行<strong>TokenController</strong>，负责监视 ServiceAccount 的创建、生成关联的服务账户令牌，并管理其生命周期（包括删除）。
>
> **D：** 这是运行在每个节点上的网络代理，负责维护网络规则并为 Kubernetes Service 执行转发，与安全令牌签名完全无关。
>
> **E：** 虽然 API Server 在认证过程中会<em>验证</em>令牌并提供请求令牌的接口，但签名以及管理 ServiceAccount/Secret 关系的后台“繁重工作”是由 Controller Manager 处理的。
>
>
> **解析：** <p>在 Kubernetes 中，服务账户为在 Pod 中运行的进程提供身份。当创建 Pod 时，它会自动分配一个 ServiceAccount（除非另有指定）。&nbsp; </p><p><code><strong>kube-controller-manager</strong></code> 是正确选项，因为它托管了 <strong>TokenController</strong>。这个特定的控制器循环是唯一承担“签名”职责的组件。</p>

## 第 5 题

**题型：** 单选  
**ID：** `147485821`

<p>一位平台工程师负责托管一个多租户应用程序，其中“开发（Development）”和“QA”团队共享同一个 Kubernetes 集群。 </p><p>以下哪项描述了将这些团队放入独立命名空间的主要安全优势？</p>

### 选项

**A.** 确保来自不同团队的 Pod 在物理上被调度到不同的工作节点上。

**B.** 提供内核级安全沙箱，防止容器突破攻击。

**C.** 自动为命名空间之间的所有流量启用 mTLS 加密。

**D.** 提供逻辑边界，支持 RBAC 作用域划分和策略隔离。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 命名空间是虚拟集群，而非物理集群。默认情况下，Kubernetes 调度器在为 Pod 分配节点时不会考虑命名空间；来自不同命名空间的 Pod 经常并排运行在同一硬件上。
>
> **B：** 这需要使用提供容器沙箱功能的运行时/技术来实现，例如 gVisor / Firecracker。
>
> **C：** Kubernetes 默认不会对 Pod 间流量进行加密。虽然命名空间有助于组织流量，但加密通常需要配置服务网格（如 Istio 或 Linkerd）或特定的 CNI（如 Cilium）。
>
> **D：** 这是命名空间的主要功能。它允许你限定 RBAC 规则的作用域（例如，“Alice 在命名空间 A 中是管理员，但无权访问命名空间 B”），并有选择地应用安全策略（如 NetworkPolicy 或 Pod 安全标准）。这形成了一种“软多租户”模型，团队可以独立工作而不会相互干扰资源。
>
>
> **解析：** <p>在 KCSA 考试语境下，区分<strong>逻辑隔离</strong>与<strong>物理/运行时隔离</strong>至关重要。命名空间提供<strong>逻辑隔离</strong>，这是实施 <strong>RBAC</strong>（谁能做什么）和 <strong>NetworkPolicy</strong>（什么能与什么通信）的前提。 </p>

## 第 6 题

**题型：** 单选  
**ID：** `147485823`

<p>一位安全工程师正在为生产集群配置 Pod 安全标准策略，强制要求所有应用程序容器必须在其安全上下文中指定非 root 用户。 </p><p>这一要求的主要安全收益是什么？</p>

### 选项

**A.** 通过减少低权限进程的内核开销来优化容器执行速度

**B.** 防止容器被调度到某些节点上。

**C.** 确保容器运行时对容器文件系统内的所有静态数据进行加密。

**D.** 通过限制对文件系统和内核权能的访问，最小化容器被攻破的影响。


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 以非 root 用户运行是一种安全边界，而非性能优化。在标准 Linux 环境中，root 进程与非 root 进程之间的“执行速度”没有可衡量的差异。
>
> **B：** 调度通常由污点（Taints）、容忍度（Tolerations）和节点亲和性（Node Affinity）处理。容器进程的内部用户 ID（UID）不是调度指标。
>
> **C：** 静态数据加密由存储提供商或卷插件处理。以非 root 用户运行仅控制进程权限，不会触发自动文件系统加密。
>
> **D：** 如果攻击者在容器内获得远程代码执行（RCE）能力，非 root 用户身份会阻止他们轻易修改系统文件、安装恶意软件包或利用可能导致整个节点被攻破的管理员级内核权能。
>
>
> **解析：** <p>在 Kubernetes 中，<strong>最小权限原则</strong>是核心安全支柱。默认情况下，许多容器镜像以 <code>root</code> 用户（UID 0）运行。一旦漏洞被利用，攻击者就会继承这些 root 权限。 </p><p>强制工作负载以<strong>非 root 用户</strong>运行，可确保即使应用程序被攻破，攻击者的“爆炸半径”也会受到限制，并且无法在容器内执行安装软件包等特权操作。</p>

## 第 7 题

**题型：** 单选  
**ID：** `147485825`

<p>某组织需要阻止部署任何缺少强制 <code>securityContext</code> 的 Pod。 </p><p>应在这些不合规的 API 请求被持久化之前，配置哪个 Kubernetes 组件来拦截并拒绝它们？</p>

### 选项

**A.** Etcd 静态加密

**B.** ValidatingAdmissionWebhook

**C.** RBAC RoleBinding

**D.** MutatingAdmissionWebhook


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 该功能保护磁盘上存储的数据不被未授权方读取，无法检查或拒绝传入 API 请求的逻辑。
>
> **B：** ValidatingAdmissionWebhook 在请求通过认证和授权后拦截发往 API Server 的请求，并将请求对象发送到外部服务（如 OPA Gatekeeper 或 Kyverno），由后者根据特定策略进行检查。如果策略检查失败，Webhook 会拒绝该请求。
>
> **C：** RBAC 仅控制用户是否有权执行某项操作（如 <code>create</code> 或 <code>patch</code>），不会验证所创建资源的内部具体配置。
>
> **D：** 虽然这类 Webhook 也会拦截请求，但其主要功能是<em>修改</em>或“修补”请求（例如注入 Sidecar），而不是仅仅因为不合规就拒绝请求。
>
>
> **解析：** 准入控制器充当 Kubernetes API 的最终“守门人”。
> 
> 请求流程为：
> 
> 认证：“你是谁？”（用户/令牌）
> 
> 授权：“你被允许写入 Pod 吗？”（RBAC）
> 
> 变更准入：“让我添加一些默认值。”（例如注入 Sidecar）
> 
> 验证准入：“此配置安全吗？”（本题重点）
> 
> 持久化：保存到 Etcd。
> 
> 通过使用 ValidatingWebhook，你可以强制执行 RBAC 无法处理的复杂组织策略，例如“dev 环境不允许使用 LoadBalancer”或“容器镜像不得使用 :latest 标签”。

## 第 8 题

**题型：** 单选  
**ID：** `147485827`

为容器镜像生成 SBOM（软件物料清单）的主要目的是什么？

### 选项

**A.** 无需重新部署即可自动修补运行中容器内的软件包。

**B.** 强制执行微服务之间的运行时网络策略。

**C.** 列出所有软件包和组件，以便追踪已知漏洞和供应链来源。

**D.** 通过在镜像仓库中缓存层元数据来加快镜像拉取速度。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** SBOM 是一种清单产物（类似配料表），是一份被动文档，告诉你软件内部包含什么。它不具备修改代码、修补二进制文件或与运行中容器交互的主动能力。
>
> **B：** 网络策略由 Kubernetes NetworkPolicy 资源或服务网格配置定义，用于控制流量。SBOM 纯粹是关于软件组件（库、OS 软件包）的元数据，与网络或防火墙规则无关。
>
> **C：** 这是 SBOM 的核心定义。它提供镜像内每个库、模块和依赖项（直接和传递依赖）的机器可读列表。安全团队利用这份列表，无需手动扫描每个运行中的容器，即可快速回答“我们是否受 Log4j 影响？”等问题，并验证软件的来源。
>
> **D：** 镜像拉取速度通过容器镜像仓库中的层缓存、内容寻址存储和压缩算法（如 zstd）来优化。
>
>
> **解析：** 在现代软件供应链安全中，容器的“黑盒”特性是一种风险。你拉取一个像 node:14 这样的镜像，但你知道里面究竟安装了哪个版本的 openssl 或 glibc 吗？
> 
> SBOM（软件物料清单）解决了这个透明度问题。
> 
> 它在构建时生成（使用 syft 或 trivy 等工具）。
> 
> 它与镜像一起存储（通常由 cosign 签名）。
> 
> 它由扫描器（如 grype）消费，用于将组件与 CVE 数据库进行匹配。
> 
> 没有 SBOM，漏洞管理是被动且缓慢的；有了 SBOM，漏洞管理则是主动且精准的。

## 第 9 题

**题型：** 单选  
**ID：** `147485829`

<p>某 DevOps 团队需要确保生产环境中运行的容器镜像与其 CI/CD 流水线构建的镜像完全一致，且未被篡改。 </p><p>哪种实践能最直接地确保这些镜像的完整性，防止其被篡改？</p>

### 选项

**A.** 使用 Cosign 等工具对镜像进行签名，并在准入控制器中验证签名。

**B.** 以 root 身份运行容器，以提高跨节点兼容性。

**C.** 将凭据以明文形式存储在流水线变量中，以便快速访问。

**D.** 使用包含更多调试工具的大型基础镜像。


> [!success]- 答案与解析
> **正确答案：** A
>
> **选项反馈：**
>
> **A：** 通过在构建时对镜像进行加密签名，这建立了一条“信任链”。随后，Kyverno 或 Gatekeeper 等工具可以在允许 Pod 启动之前，使用公钥验证该签名，确保仅运行受信任的代码。
>
> **B：** 以 root 身份运行是重大安全风险，会扩大攻击面。它对镜像来源验证（核实镜像来自何处）没有影响，并且违反了最小权限原则。
>
> **C：** 这是重大的安全反模式，会损害安全性，而不是验证镜像的来源或安全性。
>
> **D：** 较大的镜像（包含 <code>curl</code> 或 <code>netcat</code> 等工具）会在容器被攻破时增大“爆炸半径”。安全最佳实践建议使用最小化基础镜像（如 Distroless）以减少漏洞。
>
>
> **解析：** <p>在安全的软件供应链中，验证镜像的<strong>完整性</strong>可确保部署到集群中的制品未被篡改，这通过<strong>加密签名与验证</strong>工作流实现。</p><p>1. <strong>签名（构建时）：</strong>CI/CD 流水线构建并扫描镜像后，<strong>Cosign</strong> 等工具会使用私钥（或通过 OIDC 进行无密钥签名）生成签名。该签名与镜像一同存储在容器镜像仓库中。</p><p><strong>2. 验证（准入）：</strong>在 Kubernetes 集群内部，<strong>准入控制器</strong>（如 Kyverno、Policy Reporter 或 OPA/Gatekeeper）会拦截 <code>CREATE</code> 或 <code>UPDATE</code> Pod 请求。</p><p><strong>3. 执行：</strong>控制器获取公钥，并针对镜像摘要（SHA-256）验证签名。如果签名无效或缺失，准入控制器会拒绝部署，防止未经授权或恶意的代码在环境中执行。</p>

## 第 10 题

**题型：** 单选  
**ID：** `147485831`

Kubernetes 中 Pod 安全标准（PSS）的主要目的是什么？

### 选项

**A.** 分配节点标签以实现拓扑感知调度。

**B.** 对 Pod 规范强制执行基线和受限安全控制。

**C.** 配置服务间查询的 DNS 策略。

**D.** 加密容器镜像内部存储的数据。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 错误。节点标签和拓扑感知调度与 Kubernetes 调度器和节点亲和性规则相关（例如确保 Pod 运行在 zone-a），它们控制 Pod 落在何处，而不是 Pod 配置中允许具有哪些安全设置。
>
> **B：** 正确。Pod 安全标准（PSS）定义了三种覆盖安全范围策略（Privileged、Baseline、Restricted），由 Pod 安全准入（PSA）控制器用于验证 Pod 规范。例如，&quot;Restricted&quot; 标准明确禁止 hostPath 卷、特权模式和以 root 运行，确保 Pod 在被接受前达到最低安全卫生标准。
>
> **C：** 错误。DNS 策略（如 ClusterFirst 或 Default）管理 Pod 如何解析域名。虽然对连接性很重要，但 PSS 关注的是加固 Pod 的隔离和权限级别（例如防止容器逃逸），而不是其网络域名解析策略。
>
> **D：** 错误。PSS 评估的是 Pod 对象定义（YAML），不检查容器镜像本身的二进制内容。镜像加密（如 OCI 镜像加密）是独立的供应链问题，由容器运行时（如 containerd）和镜像仓库在 Pod 启动之前处理。
>
>
> **解析：** Pod 安全标准（PSS）是已弃用的 PodSecurityPolicy（PSP）的继任者，提供了一种清晰、标准化的方式来回答：“这个 Pod 可以安全运行吗？”
> 
> Privileged：不受限制。（面向 CNI 插件等系统组件）
> 
> Baseline：最低限度限制。（阻止 hostNetwork 等已知权限提升，但允许大多数应用程序）
> 
> Restricted：高度限制。（强制执行最佳实践，如 runAsNonRoot、丢弃权能以及要求 seccomp）
> 
> 通过命名空间标签应用这些标准（例如 pod-security.kubernetes.io/enforce: restricted），管理员可以立即将集群的大部分区域锁定，防范常见配置攻击。

## 第 11 题

**题型：** 单选  
**ID：** `147485833`

为什么生产集群中的 etcd 必须始终进行静态加密？

### 选项

**A.** 因为调度器性能取决于加密密钥。

**B.** 因为如果禁用加密，etcd 会以明文存储 Secret 等敏感数据。

**C.** 因为没有 etcd 加密，kubelet 就无法向控制平面认证。

**D.** 因为 CSI 驱动程序的操作需要加密。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 错误。Kubernetes 调度器的性能由算法效率和集群规模决定，而不是由其读取数据的存储格式决定。事实上，启用加密会在解密/加密操作时增加少量 CPU 开销，因此不会提升性能。
>
> **B：** 正确。默认情况下，Kubernetes 将所有集群数据（包括 Secret 对象，如密码、令牌、密钥）以明文形式（经 base64 编码，但未加密）存储在 etcd 中。如果攻击者获得 etcd 备份文件或控制平面节点的物理磁盘访问权限，就能轻松读取集群中的每一个 Secret。启用静态加密可确保这些数据在磁盘上不可读。
>
> **C：** 错误。kubelet 认证依赖客户端证书（PKI）或引导令牌与 API Server 通信，该认证过程发生在网络层（TLS）。API Server 随后以加密还是未加密格式将数据存储在 etcd 中，对 kubelet 完全透明。
>
> **D：** 错误。容器存储接口（CSI）驱动程序为 Pod 管理持久卷。虽然 CSI 驱动程序可能使用 Secret 来挂载存储（如 AWS EBS 密钥），但驱动程序本身的运行在技术并不要求 etcd 加密。驱动程序只是向 API Server 请求 Secret，并不关心该 Secret 在后端磁盘上如何存储。
>
>
> **解析：** Etcd 是 Kubernetes 集群的“大脑”，存储着整个系统的状态。
> 
> 一个常见的误解是 Kubernetes Secret 默认就是安全的。事实并非如此，它们只是 base64 编码的字符串。
> 
> 漏洞所在：如果你获取了未加密 etcd 的快照，就等于拿到了王国的钥匙。
> 
> 防御措施：在 API Server 中配置 EncryptionConfiguration 资源。
> 
> 这相当于告诉 API Server：“在写入 etcd 之前，使用 AES-CBC 或 Secretbox 加密这些数据。”
> 
> “从 etcd 读取时，再将其解密。”
> 
> 这确保了即使物理介质被盗，数据依然安全。

## 第 12 题

**题型：** 单选  
**ID：** `147485835`

Kubernetes 中的认证（Authentication）与授权（Authorization）有何区别？

### 选项

**A.** 认证决定请求是否被允许；授权验证身份。

**B.** 认证验证身份（你是谁），授权检查你可以执行哪些操作。

**C.** 两者执行相同的检查，只是执行时机不同。

**D.** 授权仅在工作节点上执行。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 错误。此选项颠倒了定义。认证（AuthN）从不决定请求在权限上是否“被允许”，它只判断提供的凭据（如令牌或证书）是否有效且属于已知用户。它回答的是“这是谁？”，而不是“他们能执行此操作吗？”。
>
> **B：** 正确。这是根本区别。认证是第一道关卡，解析凭据以提取用户身份（例如 User: Alice, Group: Devs）。授权是第二道关卡，将该身份与策略（RBAC）进行核对，检查其是否拥有在资源上执行所请求操作的特定权限（动词）。
>
> **C：** 错误。它们是不同的逻辑步骤，具有不同的输入和输出。认证的输入是凭据，输出是 User/Group；授权的输入是 User/Group + 操作，输出是 Yes/No 决策。它们使用完全不同的模块（例如认证用 OIDC，授权用 RBAC/Node）。
>
> **D：** 错误。授权是控制平面（具体为 API Server）的功能。无论是用户通过 kubectl 发起的请求还是控制器发起的请求，对集群的每一个请求都会到达 API Server 并在那里进行授权。工作节点（kubelet）确实会为其自身的只读端口执行有限的本地授权检查，但主要的 RBAC 决策是集中进行的。
>
>
> **解析：** 可以把访问 Kubernetes 集群想象成进入一栋高安全级别的办公楼。
> 
> 认证（门禁卡）：你在闸机上刷卡。系统读取芯片并确认：“这是工程部的 Alice。”如果卡是假的，你就进不去。
> 
> 授权（钥匙权限）：进入大楼后，你尝试打开服务器机房的门。系统查询数据库：“工程部的 Alice 有权进入服务器机房吗？”如果没有，门保持锁闭。
> 
> 在 Kubernetes 中，如果不先通过认证确立身份，就无法进行授权。

## 第 13 题

**题型：** 单选  
**ID：** `147485837`

PKI 在 Kubernetes 集群安全中扮演什么角色？

### 选项

**A.** 管理跨节点的 Pod 重启计数。

**B.** 提供用于认证、TLS 加密以及保护组件间通信路径的证书。

**C.** 在推送到镜像仓库之前加密容器镜像。

**D.** 按定时计划轮换 Secret。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 错误。Pod 重启和生命周期管理由节点上的 kubelet 和控制平面中的 ReplicaSet 控制器处理。PKI 严格来说是用于身份和加密的安全基础设施，与重启计数或容器健康状态等运行指标无关。
>
> **B：** 正确。PKI 是 Kubernetes 信任体系的支柱。它签发 X.509 证书，使组件（如 API Server、kubelet、etcd 和调度器）能够相互认证（双向 TLS，mTLS）并加密传输中的流量。没有正确配置的 PKI，这些组件就无法安全通信，集群实际上会陷入瘫痪。
>
> **C：** 错误。虽然加密密钥可用于镜像安全，但 Kubernetes 核心 PKI 是集群运行（控制平面通信）内部的机制。容器镜像加密通常由外部 CI/CD 工具、容器运行时（如 containerd）或镜像仓库侧设置处理，通常使用与集群根 CA 不同的密钥。
>
> **D：** 错误。虽然证书本身需要轮换（这是 PKI 的功能），但 Kubernetes PKI 不管理通用 Kubernetes Secret 对象（如数据库密码或 API 密钥）的轮换。Secret 轮换通常需要外部工具（如 Vault、用于入口证书的 Cert-Manager 或特定 Operator），而核心 PKI 负责系统组件身份。
>
>
> **解析：** Kubernetes 中的公钥基础设施（PKI）不仅仅用于通过 HTTPS 访问仪表盘，它从根本上决定了集群如何识别“谁是谁”。
> 
> 当 API Server 与 kubelet 通信时，它会出示由集群 CA 签名的证书。kubelet 检查签名并确认：“好的，我信任你，我将运行这个 Pod。”这同样适用于：
> 
> Etcd 节点间通信：确保安全的数据一致性。
> 
> API Server &lt;-&gt; kubelet：指挥节点。
> 
> API Server &lt;-&gt; Controller Manager：安全的控制循环。
> 
> 如果 PKI 配置错误或证书过期，集群组件将不再相互信任，导致控制平面完全故障。

## 第 14 题

**题型：** 单选  
**ID：** `147485839`

以下哪项最准确地描述了 Kubernetes 中的准入控制？

### 选项

**A.** 根据资源使用情况调度 Pod。

**B.** 是授权之后的一个阶段，可在持久化之前修改或验证请求。

**C.** 加密 API 流量。

**D.** 路由集群内部网络流量。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 错误。调度是 kube-scheduler 的特定职责。调度器监视未调度的 Pod，并根据 CPU/内存可用性、污点和亲和性规则将其分配到节点。这发生在 API Server（及其准入控制器）已经接受 Pod 对象并将其持久化到 etcd 之后。
>
> **B：** 正确。准入控制是 API 请求流程中的第三道也是最后一道关卡（认证 -&gt; 授权 -&gt; 准入）。准入控制器拦截发往 Kubernetes API Server 的请求，并可在对象保存到集群数据库之前对其进行修改（变更准入，例如添加默认限制）或拒绝（验证准入，例如拒绝以 root 运行的 Pod）。
>
> **C：** 错误。传输中的数据加密由网络套接字层的 TLS（传输层安全）处理。虽然准入控制器是 API Server 进程的一部分，但它们操作的是请求的逻辑内容（JSON/YAML 对象），而不是连接本身的加密。
>
> **D：** 错误。Pod 与 Service 之间的流量路由由 CNI 插件（容器网络接口）和 kube-proxy（使用 iptables 或 IPVS）处理。准入控制器是对 API 操作强制执行策略的管理插件，不处理网络数据包或路由表。
>
>
> **解析：** 可以把准入控制器看作集群的“合规官”。
> 
> 认证（保安）：“你是谁？”（检查身份证件）
> 
> 授权（经理）：“你被允许创建 Pod 吗？”（检查权限）
> 
> 准入控制（合规）：“这个具体的 Pod 符合我们的安全规则吗？”
> 
> 变更准入：“你忘记设置资源限制了，我为你添加一个默认值。”
> 
> 验证准入：“你试图运行特权容器，这违反了公司策略。请求被拒绝。”
> 
> 该机制使管理员无需修改应用程序代码，即可强制执行治理策略（如 Pod 安全标准、ResourceQuota 和镜像策略）。

## 第 15 题

**题型：** 单选  
**ID：** `147485841`

<p>在托管 Kubernetes 集群（如 EKS）的共享责任模型中，谁负责控制平面组件（API Server、etcd）的安全？&nbsp; </p>

### 选项

**A.** 客户

**B.** 云服务商

**C.** DevOps 工程师

**D.** 第三方供应商


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 客户负责云<strong>“之中”</strong>（in the cloud）的安全，包括工作节点、容器镜像、网络策略以及集群内的 RBAC（基于角色的访问控制）设置。
>
> **B：** 云服务商管理云<strong>“本身”</strong>（of the cloud）的安全；他们承担控制平面的繁重工作，包括修补、扩缩容，以及对 API Server 和 <code>etcd</code> 数据库进行物理保护。
>
> **C：** 虽然 DevOps 工程师负责实施安全配置（如 Pod 安全标准），但他们无权直接访问托管控制平面的底层基础设施，也不对此负责。
>
> **D：** 第三方供应商提供外部工具（如监控或安全扫描器），但不负责云平台提供的核心 Kubernetes 基础设施。
>
>
> **解析：** <p>托管 Kubernetes 的<strong>共享责任模型</strong>遵循明确的分界线：</p><p><br></p><ol><li><p><strong>云服务商：</strong>拥有<strong>控制平面</strong>。他们确保 API Server 高可用、<code>etcd</code> 得到备份和加密，并确保运行这些组件的底层实例已修补漏洞。</p><p><br></p></li><li><p><strong>客户：</strong>拥有<strong>数据平面</strong>。包括工作节点（EC2 实例）、容器运行时，以及在 Pod 内运行的实际代码。</p></li></ol>

## 第 16 题

**题型：** 单选  
**ID：** `147485843`

<p>哪个准入控制器确保 kubelet 只能访问与其特定节点上运行的 Pod 关联的 Secret 和 ConfigMap？&nbsp; </p>

### 选项

**A.** PodSecurity

**B.** NodeRestriction（Node Authorizer，节点授权器）

**C.** AlwaysPullImages

**D.** LimitRanger


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 该控制器在命名空间级别强制执行特定的安全标准（Privileged、Baseline 或 Restricted）。它确保 Pod 不使用禁止的功能（如主机网络或 root 权限），但不管理 kubelet 特定的数据访问。
>
> **B：** 这是正确答案。它限制 kubelet 访问或修改对象的能力，确保其只能检索与当前调度到其自身节点上的 Pod 明确绑定的 <strong>Secret</strong> 和 <strong>ConfigMap</strong>。
>
> **C：** 该控制器会修改每个新建 Pod，将 <code>ImagePullPolicy</code> 设置为 <code>Always</code>。它强制 kubelet 每次都重新认证并从镜像仓库拉取容器镜像，防止使用可能未经授权的本地缓存镜像。
>
> **D：** 该控制器管理命名空间内的资源约束，自动为 Pod 分配默认的 CPU/内存 requests 和 limits，并确保其处于为该特定命名空间定义的最小和最大边界内。
>
>
> **解析：** <p><strong>NodeRestriction</strong> 准入控制器是一项关键的安全特性，实现了<strong>最小权限原则</strong>。通过将 kubelet 的访问权限限制为其正在运行的 Pod 所需的资源（如 Secret），它防止了单个被攻破的节点被用来窃取整个集群的敏感数据。</p>

## 第 17 题

**题型：** 单选  
**ID：** `147485845`

<p>什么特性允许你为特定 Pod 选择不同的容器运行时（如 gVisor 或 Kata）？&nbsp; </p>

### 选项

**A.** RuntimeClass

**B.** PodSecurityPolicy

**C.** PriorityClass

**D.** 准入控制器（Admission&nbsp;Controllers）


> [!success]- 答案与解析
> **正确答案：** A
>
> **选项反馈：**
>
> **A：** <code>RuntimeClass</code> 让你可以选择 Pod 应使用的<strong>容器运行时</strong>（例如 runc、gVisor 或 Kata Containers）。你只需定义一次运行时，然后在 Pod 规范中使用 <code>runtimeClassName</code> 引用它。
>
> **B：** <code>PodSecurityPolicy</code>（现已弃用）控制<strong>安全相关设置</strong>，如权限提升、主机访问和卷类型。它<strong>不</strong>允许选择或更改容器运行时。
>
> **C：** <code>PriorityClass</code> 定义集群资源紧张时 Pod 的<strong>调度优先级</strong>。<br>它影响<strong>哪些 Pod 先被调度或驱逐</strong>，而不是容器的运行方式。
>
> **D：** 这些是在对象持久化之前拦截发往 Kubernetes API Server 请求的插件。虽然它们可以验证或修改请求，但它们属于宽泛的架构组件，而不是用于选择运行时的特定功能。
>
>
> **解析：** <p>虽然默认运行时（如 containerd 或 cri-o）适用于大多数工作负载，但某些“不受信任”或高度敏感的应用程序需要更强的隔离。 </p><p><strong>RuntimeClass</strong> 充当桥梁：你为专用运行器（如 gVisor）定义一个 RuntimeClass 对象，然后在 Pod 的 YAML 中简单添加 <code>runtimeClassName: gvisor</code> 字段。这告诉 kubelet 使用该特定的沙箱配置，而不是标准的宿主机共享内核。</p>

## 第 18 题

**题型：** 单选  
**ID：** `147485847`

<p>在 Pod 中启用 <code>hostPID: true</code> 允许容器：&nbsp; </p>

### 选项

**A.** 共享宿主机进程 ID 命名空间并查看所有进程。

**B.** 使用宿主机的网络栈。

**C.** 挂载宿主机文件系统以进行写入。

**D.** 绕过 RBAC 控制


> [!success]- 答案与解析
> **正确答案：** A
>
> **选项反馈：**
>
> **A：** 通过启用 <code>hostPID</code>，容器突破了其隔离的进程视图，可以看到底层节点上运行的每一个进程，包括其他 Pod 中的进程和系统服务。
>
> **B：** 这是错误的；该功能由 <code>hostNetwork: true</code> 控制。虽然两者都是宿主机级特权，但网络栈管理的是 IP 地址和端口，而不是进程可见性。
>
> **C：** 访问宿主机文件系统由 <code>hostPath</code> 卷处理。虽然拥有宿主机 PID 访问权限的进程可能会找到与宿主机交互的方法，但它不会自动授予文件系统写入权限。
>
> **D：** RBAC（基于角色的访问控制）管理用户或服务账户能通过 Kubernetes API 执行什么操作。<code>hostPID</code> 是一项安全上下文设置，决定容器如何与 Linux 内核交互，而不是与 API Server 交互。
>

## 第 19 题

**题型：** 单选  
**ID：** `147485849`

<p>默认情况下，Kubernetes 集群中 Pod 之间的网络行为是什么？&nbsp; </p>

### 选项

**A.** 拒绝所有流量（零信任）。

**B.** 允许所有流量（扁平网络）。

**C.** 仅允许同一命名空间内的流量。

**D.** 仅允许到 API Server 的流量


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** Kubernetes 默认不采用“默认拒绝”姿态。虽然零信任是安全最佳实践，但需要手动实施 <strong>NetworkPolicy</strong> 来限制流量。
>
> **B：** 默认情况下，Kubernetes 使用<strong>扁平网络模型</strong>，所有 Pod 都可以相互通信。</p><p>这适用于<strong>跨命名空间</strong>通信，除非受到 NetworkPolicy 限制。
>
> **C：** 命名空间隔离默认<strong>不</strong>意味着网络隔离。除非有策略限制，否则不同命名空间中的 Pod 仍然可以通信。
>
> **D：** Pod 可以与<strong>任何其他 Pod 或外部服务</strong>通信，而不仅仅是 API Server。API Server 访问与默认 Pod 网络行为无关。
>

## 第 20 题

**题型：** 单选  
**ID：** `147485851`

<p>在 NetworkPolicy 中，ingress 规则控制什么？&nbsp; </p>

### 选项

**A.** 所选 Pod 的出站流量。

**B.** 进入所选 Pod 的入站流量。

**C.** 节点与互联网之间的流量。

**D.** 到 Kubernetes API 的流量


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 这描述的是 <strong>egress</strong>（出站）规则，用于管理 Pod 如何连接到外部目标或其他内部服务。
>
> **B：** 这是 <strong>ingress</strong>（入站）的正确功能，定义了哪些 CIDR 块、命名空间或 Pod 可以访问目标 Pod。
>
> **C：** NetworkPolicy 在 <strong>Pod 级别</strong>（第 3/4 层）运行，不管理宿主机级别或节点到互联网的路由。
>
> **D：** 如果 Pod 需要访问 API Server，通常通过特定的 egress 规则来管理对 API 的访问。
>

## 第 21 题

**题型：** 单选  
**ID：** `147485853`

<p>以下哪项是服务网格的关键特性？&nbsp; </p>

### 选项

**A.** 管理节点硬件。

**B.** 为服务间安全通信提供 mTLS（双向 TLS）。

**C.** 扫描容器镜像中的漏洞。

**D.** 管理 RBAC 用户。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 服务网格运行在软件/应用层；管理物理或虚拟硬件是云服务商或 hypervisor（虚拟机管理程序）的职责。
>
> **B：** 这是核心特性之一；网格可以在无需修改应用程序代码的情况下，自动加密服务之间的流量，并使用证书验证身份。
>
> **C：** 该任务属于容器镜像仓库扫描器或 CI/CD 安全工具，它们检查的是镜像的文件系统，而不是实时网络流量。
>
> **D：** RBAC（基于角色的访问控制）管理 Kubernetes API 内的用户权限。
>

## 第 22 题

**题型：** 单选  
**ID：** `147485855`

<p>如果你的 CNI 插件（如 Flannel）不支持 NetworkPolicy，当你创建 NetworkPolicy 对象时会发生什么？</p>

### 选项

**A.** API Server 拒绝该对象。

**B.** 策略被接受，但被忽略/未强制执行。

**C.** 集群崩溃。

**D.** 自动安装兼容的 CNI。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** API Server 仅检查 <code>NetworkPolicy</code> 对象在语法上是否正确并符合 Kubernetes 模式。由于 <code>NetworkPolicy</code> 是 Kubernetes API 的标准组成部分，即使没有控制器来执行它，服务器也会验证并将其存储在 <code>etcd</code> 中。
>
> **B：** Kubernetes 遵循“控制器模式”，API Server 存储期望状态，由提供商（CNI）负责实现。如果 CNI 插件（如 Flannel）缺少将这些策略转换为防火墙规则的逻辑，该对象在系统中存在，但对流量没有任何影响。
>
> **C：** Kubernetes 被设计为解耦架构；特定功能控制器的故障或缺失不会影响核心系统的稳定性。Pod 将继续正常通信（通常处于“默认允许”状态），集群保持运行。
>
> **D：** Kubernetes <strong>不</strong>管理或自动安装 CNI。安装或更改 CNI 是由管理员手动驱动的操作。
>
>
> **解析：** <p>在 <strong>Kubernetes</strong> 中，<code>NetworkPolicy</code> 是一个声明式 API 对象。</p><p>如果你的 CNI 插件<strong>不</strong>支持 NetworkPolicy，Kubernetes 仍会接受该对象——但<strong>不会强制执行任何流量限制</strong>。</p><p>安全行为完全取决于 CNI 的能力，而不是 API Server。</p>

## 第 23 题

**题型：** 单选  
**ID：** `147485857`

<p>Docker 中的“多阶段构建”（Multi-Stage Build）用于什么？&nbsp; </p>

### 选项

**A.** 通过使用更多缓存来加快构建过程。

**B.** 通过在最终镜像中丢弃构建工具和源代码，创建更小、更安全的镜像。

**C.** 在单个 Pod 中运行多个容器。

**D.** 同时编译多种语言的代码。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 虽然 Docker 确实使用层缓存来加快构建速度，但这是所有 Dockerfile 的基本特性，并非多阶段构建特有。在某些情况下，多阶段构建实际上会略微增加构建时间，因为它们需要在同一个文件中从新的基础镜像重新开始。
>
> **B：** 这是多阶段构建的主要目的。你使用一个阶段来编译代码（需要编译器或 SDK 等大型工具），然后仅将最终可执行文件复制到第二个极简阶段。这产生了一个微小、加固的生产镜像，仅包含运行应用程序严格必需的内容。
>
> **C：** 此选项描述的是 Kubernetes 概念（Sidecar），而非 Docker 构建技术。Dockerfile 始终生成单个镜像，然后用它运行单个容器。多阶段构建发生在<em>构建</em>阶段，而 Pod 是<em>运行时</em>编排概念。
>
> **D：** 虽然技术上你<em>可以</em>在不同阶段编译多种语言，但这不是该功能的预期用途。标准 Dockerfile 也可以通过安装不同的运行时来处理多种语言；多阶段构建专门用于将构建环境与运行环境分离。
>
>
> **解析：** <p>在传统的 Dockerfile 中，每条指令都会增加一层，你安装的所有内容（编译器、build-essentials、git）都会留在镜像中，即使运行应用程序并不需要它们。这会导致镜像“臃肿”，拉取缓慢，并带来更大的<strong>攻击面</strong>。</p><p>使用<strong>多阶段构建</strong>，过程被拆分为：</p><ol><li><p><strong>阶段 1（构建）：</strong>使用大型镜像（如 <code>golang:alpine</code> 或 <code>maven:3.8</code>）将源代码编译为二进制文件。</p></li><li><p><strong>阶段 2（生产）：</strong>使用微小、极简的镜像（如 <code>alpine</code> 或 <code>scratch</code>），只需从阶段 1 <strong>复制</strong>二进制文件，并丢弃其他所有内容。</p></li><li><p><br></p></li></ol>

## 第 24 题

**题型：** 单选  
**ID：** `147485859`

<p>哪种开源运行时安全工具通过监控系统调用，使用规则检测可疑行为（如容器内出现 shell）？&nbsp; </p>

### 选项

**A.** Prometheus

**B.** Falco

**C.** Grafana

**D.** Cert-Manager


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** Prometheus 是一个开源监控和告警工具包，专门收集<strong>指标</strong>（如 CPU 使用率或请求速率）。虽然它能在 Pod 内存飙升时发出警报，但无法“看到”单个系统调用，也无法检测用户是否在容器内打开了 shell。
>
> **B：** Falco 是 CNCF 云原生运行时安全标准。它使用内核模块或 <strong>eBPF</strong> 实时接入 Linux 系统调用流，并与可自定义的规则引擎进行比对，以检测未经授权的文件访问或意外的进程执行等可疑行为。
>
> **C：** Grafana 是一个强大的<strong>可视化</strong>与分析平台，用于从 Prometheus 或 Elasticsearch 等数据源创建仪表盘。它用于<em>展示</em>安全事件和趋势，但本身不执行系统调用或宿主机级事件的实际监控。
>
> **D：** Cert-Manager 是一个 Kubernetes 附加组件，用于自动化<strong>TLS 证书</strong>的管理和签发。其主要职责是确保你的服务拥有用于加密通信的有效证书，不参与监控进程行为或运行时安全威胁。
>
>
> **解析：** <p><strong>Falco</strong> 常被描述为 Kubernetes 节点的“安全摄像头”。当其他工具关注“外部”（如网络流量或 API 请求）时，Falco 通过监控 <strong>Linux 内核</strong>关注“内部”。</p><ol><li><p><strong>系统调用监控：</strong>每当进程想要执行某项操作（读取文件、打开网络套接字或启动 shell）时，都必须向内核发起<strong>系统调用</strong>。</p></li><li><p><strong>规则引擎：</strong>Falco 拦截这些调用，并根据基于 YAML 的规则库进行检查。例如，一条规则可能规定：<em>“如果 'nginx' 命名空间中的进程尝试写入 </em><code><em>/etc/shadow</em></code><em>，则触发 CRITICAL 告警。”</em></p></li><li><p><strong>实时告警：</strong>由于运行在内核级别，Falco 能对静态扫描器会遗漏的零日漏洞利用或配置漂移提供近乎即时的通知。</p></li></ol>

## 第 25 题

**题型：** 单选  
**ID：** `147485861`

<p>哪个审计级别会记录请求元数据、请求体和响应体（完全可见性）？&nbsp; </p>

### 选项

**A.** Metadata

**B.** Request

**C.** RequestResponse

**D.** None


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 仅记录高级别请求信息，如用户、时间戳和资源。<strong>不</strong>包含请求体或响应体。
>
> **B：** 记录请求元数据<strong>和请求体</strong>。<strong>不</strong>记录响应体。
>
> **C：** 记录请求元数据、<strong>完整请求体</strong>和<strong>完整响应体</strong>。提供完全可见性，但会增加存储和敏感性风险。
>
> **D：** 完全禁用匹配请求的审计。不记录元数据、请求或响应详情。
>
>
> **解析：** <p>在 <strong>Kubernetes</strong> 审计中，<strong>RequestResponse</strong> 是<strong>最详细的审计级别</strong>。</p><p>它捕获<strong>谁做了什么</strong>、<strong>发送了什么</strong>以及<strong>API Server 返回了什么</strong>。</p><p>由于它可能记录 Secret 和大型负载，因此应当<strong>谨慎</strong>且有选择地使用。</p>

## 第 26 题

**题型：** 单选  
**ID：** `147485863`

<p>在 STRIDE 模型中，“权限提升（Elevation of Privilege）”指的是：&nbsp; </p>

### 选项

**A.** 否认某项操作曾经发生。

**B.** 无权限用户获取管理员权限以破坏系统。

**C.** 用流量淹没网络。

**D.** 未经授权修改数据。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 这指的是<strong>抵赖（Repudiation）</strong>。当系统缺乏足够的日志或证据来证明特定用户执行了某项操作时就会发生，使用户能够声称自己对此不负责任。
>
> **B：** 这是<strong>权限提升（Elevation of Privilege）</strong>的定义。当用户利用漏洞或配置错误获取其不应拥有的权限时就会发生，实际上成为“root”或“admin”用户以完全控制系统。
>
> **C：** 这指的是<strong>拒绝服务（DoS）</strong>。其目标是通过耗尽系统资源（如 CPU、内存或网络带宽），使合法用户无法使用服务。
>
> **D：** 这指的是<strong>篡改（Tampering）</strong>。涉及未经授权的数据更改，例如修改配置文件、更改数据库条目，或在数据包跨网络传输时篡改它。
>
>
> **解析：** <p><strong>S</strong>poofing（欺骗）：冒充他人</p><p><strong>T</strong>ampering（篡改）：修改数据或代码完整性</p><p><strong>R</strong>epudiation（抵赖）：&nbsp; 声称你没有做过某事 </p><p><strong>I</strong>nformation Disclosure（信息泄露）：泄露私人数据</p><p><strong>D</strong>enial of Service（拒绝服务）：使系统崩溃或变慢 </p><p><strong>E</strong>levation of Privilege（权限提升）：获取未经授权的 "Root/Admin" 访问权限 </p>

## 第 27 题

**题型：** 单选  
**ID：** `147485865`

<p>有一个名为 "tmp-access" 的 ClusterRole</p><p>如果用户在 "dev" 命名空间中有一个关联到该 ClusterRole 的 RoleBinding，同时还有一个针对同一 ClusterRole 的 ClusterRoleBinding，该用户拥有哪些权限？ </p>

### 选项

**A.** 仅 "dev" 中的权限。

**B.** "dev" 命名空间中的权限，以及定义的集群范围权限。

**C.** ClusterRoleBinding 被忽略。

**D.** 系统抛出错误。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** <code>RoleBinding</code> 将权限限制在命名空间内，但不会覆盖其他绑定。如果还存在 <code>ClusterRoleBinding</code>，其权限仍然适用。
>
> **B：** Kubernetes 通过检查<em>是否有任何</em>策略允许该操作来评估 RBAC。<code>RoleBinding</code> 授予 "dev" 命名空间内的访问权限，而 <code>ClusterRoleBinding</code> 授予所有命名空间（包括 "dev"）和集群级资源的访问权限，结果是两者的并集。
>
> **C：** Kubernetes 绝不会因为存在另一个绑定而忽略有效的绑定。这两个对象由授权器独立处理；<code>ClusterRoleBinding</code> 实际上是两者中更强大的一个，因为它覆盖整个集群。
>
> **D：** 在 Kubernetes 中创建重叠或冗余的权限是完全合法的。API Server 会接受这两个对象而不会冲突，不过从管理角度来看，再保留本地的 <code>RoleBinding</code>，而 <code>ClusterRoleBinding</code> 已经覆盖了该命名空间，从管理角度看属于冗余。
>
>
> **解析：** <p>Kubernetes 授权器使用<strong>或（OR）</strong>逻辑（累加式），而不是<strong>限制性</strong>逻辑。当用户尝试执行某项操作时，系统会问：<em>“是否有任何绑定允许此操作？”</em></p><ol><li><p><strong>"dev" 中的 RoleBinding：</strong>仅在用户于 <code>dev</code> 命名空间内操作时，授予 ClusterRole 中定义的权限。</p></li><li><p><strong>ClusterRoleBinding：</strong>在集群的<strong>每个</strong>命名空间以及集群级资源（如 Node 或 PersistentVolume）上授予用户相同的权限。</p></li></ol><p>由于 <code>ClusterRoleBinding</code> 是全局的，用户实际上拥有集群范围的访问权限。"dev" 命名空间中的 <code>RoleBinding</code> 变得冗余但仍处于活动状态。这是将用户从本地团队角色过渡为更广泛管理员角色时的常见场景。</p>

## 第 28 题

**题型：** 单选  
**ID：** `147485867`

<p><strong>场景：</strong></p><p>一位数据库管理员将客户数据库备份到 U 盘。U 盘在出租车上遗失。拾到者将其插入电脑，由于文件未加密，能够读取所有客户姓名、地址和病史。</p><p><strong>问题：</strong></p><p>根据 STRIDE 模型，这种数据机密性的丧失被归类为：</p>

### 选项

**A.** 权限提升

**B.** 抵赖

**C.** 拒绝服务

**D.** 信息泄露


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 此类威胁涉及用户在系统内获取超出其应有范围的更高权限。由于拾到者没有绕过软件授权检查，只是读取了捡到的文件，因此不符合提升用户角色的特定技术定义。
>
> **B：** 抵赖是指用户否认自己执行了某项操作（例如“我从未做过那个备份”）。虽然管理员可能会惹上麻烦，但所描述的<em>主要安全失效</em>是数据本身的暴露，而不是缺乏针对管理员操作的审计追踪。
>
> **C：** DoS 涉及使合法用户无法使用系统或数据。在本例中，数据仍然可用（技术上在拾到者手中），但不再具有<strong>机密性</strong>。U 盘遗失是物理丢失，但此处 STRIDE 威胁的焦点在于数据暴露。
>
> **D：** 该类别直接针对<strong>机密性</strong>的破坏。由于数据库未加密，敏感信息（病史、地址）被泄露给了未授权人员。任何时候数据被不应看到它的人读取，都属于信息泄露。
>
>
> **解析：** <p>在 STRIDE 框架中，<strong>信息泄露</strong>是私人数据落入坏人之手的风险。这个场景说明威胁并不总是“黑客”攻击，也可能简单到只是一台遗失的未加密物理设备。为缓解此风险，组织会使用<strong>静态加密</strong>，确保即使物理介质丢失，数据依然不可读，从而防止泄露。</p>

## 第 29 题

**题型：** 单选  
**ID：** `147485873`

<p>以下哪种认证协议受 Kubernetes API Server 原生支持，无需认证 Webhook 或认证代理即可集成？</p>

### 选项

**A.** SAML

**B.** Kerberos

**C.** OpenID Connect (OIDC)

**D.** LDAP


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 要在 Kubernetes 中使用 SAML，通常需要使用充当桥梁的外部代理或服务（如 Dex），或者自定义认证 Webhook。
>
> **B：** Kubernetes API Server 不原生支持 Kerberos。虽然它在传统企业环境中很常见，但将其与 Kubernetes 集成通常需要专用代理或定制开发。
>
> **C：** OIDC 是 Kubernetes API Server 作为内置（in-tree）插件<strong>原生</strong>支持的主要现代协议。它允许 API Server 使用公钥验证外部身份提供商（如 Google、Okta 或 Azure AD）签发的 JSON Web Token（JWT），从而验证身份。
>
> **D：** 要使用 LDAP 进行用户认证，通常会使用<strong>认证 Webhook</strong> 或身份提供商（如 Dex 或 Keycloak），由它向目录服务“讲” LDAP，并向 Kubernetes“讲” OIDC。
>
>
> **解析：** <p>在 Kubernetes 中，API Server 包含多个<strong>内置</strong>认证模块。虽然存在静态密码文件和 X.509 证书等传统方法，但 <strong>OpenID Connect（OIDC）</strong> 是用于外部身份集成的标准“现代”原生插件。SAML 和 LDAP 等其他企业协议被有意排除在核心代码库之外，以保持 API Server 轻量，要求用户改用 Webhook 或代理。</p>

## 第 30 题

**题型：** 单选  
**ID：** `147485875`

<p>一位安全工程师正在审计集群，以确保如果某个特定节点被攻破，攻击者无法访问其他节点上 Pod 所属的 Secret。</p><p>节点授权器（Node Authorizer）如何处理对 Secret 和 ConfigMap 的访问？</p>

### 选项

**A.** 授予 kubelet 对 kube-system 命名空间中所有 Secret 的全局读取权限。

**B.** 只要拥有 system:node ClusterRole，kubelet 就可以读取任何 Secret。

**C.** 只有当 Secret 和 ConfigMap 挂载到当前已调度并运行在该 kubelet 所在节点上的 Pod 时，kubelet 才能读取它们。

**D.** kubelet 无法读取 Secret；必须仅通过环境变量经 API Server 传递。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 授予对 <code>kube-system</code> 命名空间的全局访问权限将是一个巨大的安全漏洞。如果某个节点被攻破，攻击者就能窃取整个集群的管理员令牌和敏感凭据。
>
> **B：** 虽然 kubelet 属于 <code>system:nodes</code> 组，但节点授权器是一种位于 RBAC 之上的特殊授权模式。它特意忽略宽泛的权限，并基于节点身份强制进行“按需知密”检查。
>
> **C：** 这是节点授权器逻辑的核心。它执行基于图的检查，确保 kubelet（通过 <code>system:node:&lt;node_name&gt;</code> 凭据标识）只能访问当前调度到<strong>该特定节点</strong>上的 Pod 明确需要的 Secret、ConfigMap 和卷。
>
> **D：** 这在技术上是不正确的。kubelet <em>必须</em>能够从 API Server 读取 Secret 数据，以便拉取 imagePullSecrets 或将 Secret 卷挂载到其管理的容器文件系统中。
>
>
> **解析：** <p><strong>节点授权器（Node Authorizer）</strong>（通常与 <strong>NodeRestriction</strong> 准入控制器配对使用）旨在限制节点被攻破的“爆炸半径”。通过验证节点与其托管 Pod 之间的关系，Kubernetes 确保被攻破的 kubelet 无法进入 API Server 下载本属于运行在另一台服务器上 Pod 的 Secret。</p><p>这在基础设施层面强制执行了<strong>最小权限原则</strong>。</p>

## 第 31 题

**题型：** 单选  
**ID：** `147485877`

<p>你正在审查一个 Pod 清单，看到以下配置：</p><pre class="prettyprint linenums">securityContext:
&nbsp; runAsUser: 0</pre><p>此配置对容器的执行意味着什么？ </p>

### 选项

**A.** 容器将以随机非 root 用户运行。

**B.** 容器将以 root 用户 ID（UID 0）运行。

**C.** 容器将被阻止运行，因为默认禁止 root。

**D.** 无论此设置如何，容器都将以容器镜像 Dockerfile 中定义的用户运行。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 只有在使用强制 <code>runAsNonRoot: true</code> 或指定不同 UID 范围的安全策略（如 Pod 安全准入）时才会发生这种情况。通过将 ID 显式设置为 0，你请求的恰恰是随机非 root 用户的反面。
>
> **B：** 在 Linux 中，<strong>UID 0</strong> 是 <strong>root</strong> 用户的标识符。通过将 <code>runAsUser: 0</code> 设置到 <code>securityContext</code> 中，你明确告诉 Kubernetes 以 root 权限启动容器进程，无论容器镜像指定了什么用户。
>
> **C：** Kubernetes 默认<strong>不</strong>阻止 root。虽然以非特权用户运行是最佳实践，但标准 Kubernetes 集群会允许带有 <code>runAsUser: 0</code> 的 Pod 运行，除非存在<strong>Pod 安全准入（PSA）</strong>策略或外部控制器（如 Kyverno 或 OPA）加以禁止。
>
> **D：** Kubernetes 清单中的 <code>securityContext</code> 会<strong>覆盖</strong> Dockerfile 中提供的 <code>USER</code> 指令。如果 Dockerfile 写的是 <code>USER 1000</code>，而清单写的是 <code>runAsUser: 0</code>，Pod 将以 root 运行。
>
>
> **解析：** <p>在 Kubernetes 中，<code>securityContext</code> 是为 Pod 或容器定义权限和访问控制的主要方式。设置 <strong>UID 0</strong> 是一种高风险配置，因为它赋予进程容器内的完全管理权限。如果攻击者逃逸出容器，拥有 root 权限会使其更容易攻破底层宿主机节点。</p>

## 第 32 题

**题型：** 单选  
**ID：** `147485879`

<p>你创建了一个名为 <code>k8s-apparmor-deny-write</code> 的配置文件，将其复制到工作节点，并使用适当的容器安全上下文将其应用到 Pod。</p><p>然而，在测试时你发现 Pod 内的应用程序仍然能够写入文件系统，这意味着<strong>AppArmor 配置文件未被强制执行。</strong></p><p>以下哪项是 AppArmor 配置文件未限制应用程序的最可能原因？</p>

### 选项

**A.** Pod 缺少与 apparmor 相关的必需注解。

**B.** API Server 上的 <code>AppArmor</code> 特性门控已禁用，阻止了安全配置文件的强制执行。

**C.** 容器以 <code>privileged: true</code> 运行，这会自动绕过所有 AppArmor 配置文件限制。

**D.** AppArmor 配置文件未加载到工作节点的 Linux 内核中。请重新加载配置文件


> [!success]- 答案与解析
> **正确答案：** D
>
> **选项反馈：**
>
> **A：** 自 Kubernetes v1.30 起，AppArmor 已从<strong>注解</strong>迁移为<strong>专用字段</strong>，置于 <code>securityContext</code> 中。虽然旧版本使用注解，但现代 KCSA 题目反映了向 <code>appArmorProfile</code> 字段的转变。
>
> **B：** （无单独反馈）
>
> **C：** （无单独反馈）
>
> **D：** 配置文件必须实际加载到 Pod 可能运行的<strong>每个工作节点</strong>的内核中（通常通过 <code>apparmor_parser -q /path/to/profile</code>）。如果文件只是“存在”于磁盘上，但尚未解析加载到内核中，容器运行时会忽略它或无法启动容器。
>

## 第 33 题

**题型：** 单选  
**ID：** `147485881`

<p>在安全审查期间，你发现 Pod 可以访问云服务商的内部节点元数据服务，以检索敏感的实例信息。 </p><p>管理员可以采取哪种方法来阻止来自 Pod 的此类流量？</p>

### 选项

**A.** 在硬件防火墙层面为整台服务器阻止它

**B.** 关闭节点元数据服务

**C.** 使用 NetworkPolicy 阻止访问

**D.** 使用准入控制器插件阻止


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 底层工作节点可能需要访问节点元数据服务。更好的方法是在不需要访问的特定 Pod 上仅阻止该访问。
>
> **B：** 虽然高度安全，但这通常“矫枉过正”，并可能破坏集群本身。底层节点和各种系统代理（如 CNI 或 CSI 驱动程序）通常需要访问这些元数据才能正常工作，因此完全关闭它很可能导致节点故障。
>
> **C：** 这是正确的方法。通过定义 Kubernetes <code>NetworkPolicy</code> 并设置 <code>egress</code> 规则，你可以专门拒绝应用程序 Pod 到 169.254.169.254 IP 地址的流量，同时仍允许必要的系统流量通过。
>
> **D：** 准入控制器管理集群中<em>什么</em>可以被创建，而不是运行时流量如何流动。虽然你可以使用准入控制器强制所有 Pod 具有特定的 NetworkPolicy，但插件本身并不“阻止”网络流量，它只强制执行配置。
>
>
> **解析：** <p>在云环境中，元数据服务提供敏感信息，包括节点身份与访问管理（IAM）角色的临时凭据。</p><p>为解决此问题，管理员使用<strong>NetworkPolicy</strong>，因为它们在集群内充当分布式防火墙。通过对特定命名空间或标签应用策略，你可以将应用程序 Pod“沙箱化”。</p><p>大多数安全加固的集群会实施“默认拒绝”的 egress 策略，然后仅明确允许必要的流量，从而有效切断所有非系统 Pod 到 169.254.169.254 的路由。</p>

## 第 34 题

**题型：** 单选  
**ID：** `147485883`

<p>当配置 Pod 通过 <code>imagePullSecrets</code> 使用私有容器镜像时，为了让 Pod 成功启动，该 Secret 中存储的凭据所需的最低访问级别是什么？</p>

### 选项

**A.** 管理员（Administrator）

**B.** 读写（Read-Write）

**C.** 只读（Read）

**D.** 以上皆非（None of the&nbsp;Above）


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 这提供了对镜像仓库的完全控制，包括删除仓库或管理用户。这是重大安全风险，提供的权力远超 kubelet 运行 Pod 所需的范围。
>
> **B：** 这允许下载和上传镜像。虽然技术上可以拉取镜像，但它违反了“最小权限原则”，因为被攻破的 Pod 不应有权修改或推送镜像。
>
> **C：** 这是所需的最低权限。它允许 kubelet 进行认证并下载启动容器所需的镜像层，而不允许对仓库进行任何修改。
>
> **D：** （无单独反馈）
>
>
> **解析：** <p>在 Kubernetes 安全中，你应始终遵循<strong>最小权限原则</strong>。由于 kubelet 的唯一职责是拉取镜像以运行它，因此只需要<strong>读取/拉取（Read/Pull）</strong>权限。提供<strong>写入</strong>或<strong>管理员</strong>凭据会产生安全漏洞，被攻破的节点或容器可能会覆盖你的生产镜像或删除整个镜像仓库。</p>

## 第 35 题

**题型：** 单选  
**ID：** `147485871`

<p>STRIDE 中的 'R' 代表什么？</p>

### 选项

**A.** 冗余（Redundancy）

**B.** 抵赖（Repudiation）

**C.** 可靠性（Reliability）

**D.** 复制（Replication）


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** STRIDE 代表 Spoofing（欺骗）、Tampering（篡改）、Repudiation（抵赖）、Information Disclosure（信息泄露）、Denial of Service（拒绝服务）和 Elevation of Privilege（权限提升）。
>
> **B：** STRIDE 代表 Spoofing（欺骗）、Tampering（篡改）、Repudiation（抵赖）、Information Disclosure（信息泄露）、Denial of Service（拒绝服务）和 Elevation of Privilege（权限提升）。
>
> **C：** STRIDE 代表 Spoofing（欺骗）、Tampering（篡改）、Repudiation（抵赖）、Information Disclosure（信息泄露）、Denial of Service（拒绝服务）和 Elevation of Privilege（权限提升）。
>
> **D：** STRIDE 代表 Spoofing（欺骗）、Tampering（篡改）、Repudiation（抵赖）、Information Disclosure（信息泄露）、Denial of Service（拒绝服务）和 Elevation of Privilege（权限提升）。STRIDE 代表 Spoofing（欺骗）、Tampering（篡改）、Repudiation（抵赖）、Information Disclosure（信息泄露）、Denial of Service（拒绝服务）和 Elevation of Privilege（权限提升）。
>
>
> **解析：** <p>STRIDE 代表 Spoofing（欺骗）、Tampering（篡改）、Repudiation（抵赖）、Information Disclosure（信息泄露）、Denial of Service（拒绝服务）和 Elevation of Privilege（权限提升）。</p>

## 第 36 题

**题型：** 单选  
**ID：** `147485885`

<p>使用容器在同一宿主机上运行多个应用程序时，关于应用程序更新和维护的主要运维收益是什么？</p>

### 选项

**A.** 内核定制

**B.** 硬件抽象

**C.** 隔离与解耦

**D.** 自动代码调试


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 容器共享宿主机 Linux 内核，而不是为每个应用提供定制内核。虽然这使它们轻量，但也意味着你无法轻松在同一宿主机上的不同容器中运行不同的内核版本。
>
> **B：** 这主要是虚拟机（VM）的收益，虚拟机抽象了物理硬件。容器抽象的是操作系统，关注应用程序环境而非底层裸金属。
>
> **C：** 由于容器运行在隔离的命名空间中，你可以更新一个应用程序的容器（包括其依赖项和库），而不会影响或破坏同一节点上运行的其他应用程序容器。
>
> **D：** 容器化为代码运行提供了一致的环境，但它不会自动发现或修复应用程序代码本身的缺陷；这仍然需要开发人员介入和测试工具。
>
>
> **解析：** <p>此处强调的最大收益是<strong>隔离性</strong>。在传统的“裸金属”或单操作系统部署中，为一个应用更新库（如 Python 或 OpenSSL）可能会意外破坏依赖旧版本的其他应用。容器将应用程序与其特定依赖项打包在一起。这<strong>解耦</strong>了应用程序之间以及应用程序与宿主机 OS 之间的关系，允许对单个服务进行“金丝雀”更新或回滚，而不会在系统其余部分产生任何“吵闹的邻居”效应或依赖冲突。</p>

## 第 37 题

**题型：** 单选  
**ID：** `147485887`

<p>哪两个信任级别不同的组件之间的通信会跨越信任边界？</p>

### 选项

**A.** 容器到容器

**B.** kubelet 到 API Server

**C.** 命名空间到命名空间

**D.** kube-proxy 到容器运行时


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 同一 Pod 内的容器共享相同的网络命名空间和 IPC。默认情况下它们通常具有高度相互信任，因此这是较弱的安全边界。
>
> **B：** 由于工作节点在物理上是分离的且可能更脆弱，kubelet 必须使用 TLS 证书向 API Server 证明其身份。该边界确保被攻破的节点无法轻易冒充另一个节点的身份。
>
> **C：** 命名空间提供了一种对资源进行分组的逻辑方式，但它们本身并不是“硬”安全边界。如果没有 NetworkPolicy 或 RBAC，流量和资源访问通常可以跨越命名空间边界。
>
> **D：** kube-proxy 主要管理网络规则（如 iptables）来路由 Service 流量。它通常不作为集群内身份验证或认证的主要信任边界。
>
>
> **解析：** <p><strong>信任边界</strong>是系统从一种信任级别切换到另一种信任级别的位置。在 Kubernetes 中，“控制平面”是最受信任的区域，而“工作节点”由于运行最终用户代码而被视为信任度较低。因此，节点上的 <strong>kubelet</strong> 与控制平面上的 <strong>API Server</strong> 之间的连接是一条主要边界。Kubernetes 通过<strong>节点授权</strong>和 <strong>TLS 引导</strong>来保护这一边界，确保节点只能访问其绝对需要的信息（如自身的 Pod），而不能访问更多。</p>

## 第 38 题

**题型：** 单选  
**ID：** `147485889`

<p>攻击者成功获取并读取 etcd 集群中所有敏感数据（包括 Secret）的最有效方式是什么？</p>

### 选项

**A.** 获取运行 etcd 的宿主机服务器的物理访问权限或 root 权限。

**B.** 监控并捕获 API Server 与 etcd 之间的网络流量。

**C.** 使用被攻破的 Pod 对 API Server 执行暴力破解攻击。

**D.** 访问工作节点上的 kubelet API 以请求 etcd 快照。


> [!success]- 答案与解析
> **正确答案：** A
>
> **选项反馈：**
>
> **A：** 这是“最佳”且最彻底的方式。如果攻击者拥有宿主机的 root 访问权限，他们可以绕过所有 Kubernetes RBAC，直接从磁盘读取原始数据库文件，或在本地使用 <code>etcdctl</code> 而无需外部凭据。
>
> **B：** 虽然在没有 TLS 的情况下可能有效，但它只允许攻击者查看<em>被请求时</em>的数据，无法像直接访问宿主机那样一次性获取整个数据库。
>
> **C：** 这是效率最低的方法。与直接访问数据库相比，API Server 具有速率限制以及认证/授权层（RBAC），使得“获取全部”数据极其困难。
>
> **D：** kubelet 运行在工作节点上，没有获取或管理 etcd 快照的权限或网络路径。etcd 仅限于控制平面访问。
>
>
> **解析：** <p>在安全领域，“物理访问即完全访问”。由于 etcd 将数据存储在简单的基于文件的数据库中（通常在 <code>/var/lib/etcd</code>），获得<strong>宿主机 root 访问权限</strong>的攻击者可以直接复制数据库文件。即使 API Server 通过 RBAC 得到了完美保护也无关紧要，因为攻击者不是在跟 API 对话，而是在直接读取磁盘。这就是为什么 KCSA 强调<strong>静态加密</strong>和<strong>宿主机级加固</strong>是 etcd 的主要防御措施。</p>

## 第 39 题

**题型：** 单选  
**ID：** `147485891`

<p>Linux 命名空间如何具体促进同一工作节点上运行的 Pod 的隔离与安全性？</p>

### 选项

**A.** 限制 Pod 可消耗的 CPU 和内存量。

**B.** 为每个 Pod 提供文件系统、网络和进程 ID 等系统资源的独立视图。

**C.** 加密容器可写层内存储的数据。

**D.** 允许 Pod 运行与宿主机不同的 Linux 内核版本。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 这是<strong>控制组（cgroups）</strong>的职责。命名空间提供“隔离”（你能看到什么），而 cgroups 提供“计量”或“限流”（你能使用多少）。
>
> **B：** 命名空间确保一个 Pod 中的进程无法看到另一个 Pod 的进程、网络接口或文件。它营造出一种错觉，仿佛该 Pod 是操作系统上唯一运行的东西。
>
> **C：** 命名空间不处理加密。容器内的数据安全通过文件系统权限、静态加密或专用存储驱动程序来管理。
>
> **D：** 容器<strong>共享</strong>宿主机内核。只有虚拟机（VM）才允许每个实例拥有完全不同的内核。
>
>
> **解析：** <p><strong>命名空间</strong>是容器的“墙壁”。它们将一组系统资源封装在抽象层中，使命名空间内的进程看起来拥有自己独立的资源实例。例如：</p><ul><li><p><strong>PID 命名空间：</strong>应用程序认为自己的进程 ID 是 <code>1</code>。</p></li><li><p><strong>NET 命名空间：</strong>应用程序认为自己拥有专用 IP 和 eth0。</p></li><li><p><strong>MNT 命名空间：</strong>应用程序只能看到自己的根文件系统，而看不到宿主机的 <code>/etc</code> 或 <code>/root</code>。</p></li></ul><p>通过为每个 Pod 分离这些命名空间，Kubernetes 确保一个容器被攻破不会立即让攻击者“看到”或与同一节点上的其他应用程序交互。</p>

## 第 40 题

**题型：** 单选  
**ID：** `147485893`

<p>你明确删除了 "dev" 命名空间中的一个 <code>RoleBinding</code>，以撤销用户的 edit 访问权限。然而，用户在该命名空间中仍能立即创建和删除 Pod。 </p><p>最可能的原因是什么？ </p>

### 选项

**A.** 需要重启 API Server。

**B.** 用户绑定到了授予相同权限的 ClusterRoleBinding。

**C.** 用户正在使用缓存的令牌。

**D.** RBAC 已禁用。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** Kubernetes RBAC 是动态且实时的。对 Role 或 Binding 的更改会立即生效，无需重启控制平面。
>
> **B：** RBAC 权限是<strong>累加式</strong>的。如果用户通过 <code>ClusterRoleBinding</code> 被授予权限，他们将在<em>所有</em>命名空间中拥有这些权限。删除命名空间特定的 <code>RoleBinding</code> 不会覆盖更广泛的集群级访问权限。
>
> **C：** 虽然认证令牌验证身份，但<em>授权</em>（RBAC）会针对每一个 API 请求对照数据库进行检查。不存在删除后仍持续存在的长期权限规则缓存。
>
> **D：** 虽然有可能，但在你正在积极管理 Binding 的标准设置中不太可能。
>
>
> **解析：** <p>Kubernetes 使用<strong>累加式</strong>权限模型（仅允许，Allow-only），没有“拒绝”规则。</p><ul><li><p><strong>逻辑：</strong><code>Total Access = (Permissions from RoleBindings) + (Permissions from ClusterRoleBindings)</code></p></li><li><p><strong>RoleBinding：</strong>在<em>特定</em>命名空间内授予权限。</p></li><li><p><strong>ClusterRoleBinding：</strong>在整个集群范围（<strong>所有</strong>命名空间）内授予权限。</p></li></ul>

## 第 41 题

**题型：** 单选  
**ID：** `147485895`

<p>为了防止恶意行为者向你的软件注入恶意软件的“中间人”攻击，你需要对容器镜像进行加密签名。 </p><p>哪种工具允许你对 blob 进行签名，并在其被允许在集群中运行之前进行验证？</p>

### 选项

**A.** Cosign

**B.** Falco

**C.** Cert-Manager

**D.** Kube-bench


> [!success]- 答案与解析
> **正确答案：** A
>
> **选项反馈：**
>
> **A：** Cosign 允许我们对容器镜像（和其他制品）进行签名，并将签名直接存储在 OCI 镜像仓库中镜像旁边，使准入控制器能够轻松进行验证。
>
> **B：** Falco 是一种<strong>运行时</strong>安全工具。它监控系统调用（像安全摄像头一样），在容器已经开始运行<em>之后</em>检测可疑活动，但它不对镜像本身进行签名或验证。
>
> **C：** Cert-Manager 是用于签发和续订 X.509 证书（例如用于 HTTPS/TLS ingress 或 mTLS）的自动化工具。它关注网络加密身份，而不是制品完整性/签名。
>
> **D：** kube-bench 是一种审计工具，根据 CIS 基准配置标准检查你的集群节点，在软件供应链中没有作用。
>
>
> **解析：** <p>在安全的供应链中，“信任”必须被证明，而不是被假设。镜像签名确保两件事：<strong>完整性</strong>（内容未改变）和<strong>来源</strong>（它来自受信任的来源）。</p><ul><li><p><strong>问题：</strong>没有签名，任何能访问你镜像仓库的人都可以用恶意版本覆盖 <code>myapp:v1</code>，而 Kubernetes 会毫无怨言地拉取它。</p></li><li><p><strong>解决方案（Sigstore/Cosign）：</strong></p><ol><li><p><strong>签名：</strong>CI/CD 流水线使用私钥（或无密钥 OIDC 身份）对镜像摘要进行签名。</p><p><br></p></li><li><p><strong>验证：</strong>准入控制器（如 <strong>Kyverno</strong> 或 <strong>OPA Gatekeeper</strong>）在允许 Pod 启动之前，使用公钥检查签名。如果签名缺失或无效，部署将被阻止。</p></li></ol></li></ul>

## 第 42 题

**题型：** 单选  
**ID：** `147485897`

<p>在安全审计期间，监控工具标记了一个可疑事件：运行中容器内的进程正试图修改内核参数并访问宿主机的 <code>/etc/shadow</code> 文件。 </p><p>此场景最可能表明哪种安全威胁？</p>

### 选项

**A.** 容器化系统资源耗尽

**B.** 静态容器镜像中的已知漏洞

**C.** 容器突破或逃逸尝试

**D.** 违反已定义的 Kubernetes NetworkPolicy

**E.** Pod 水平自动扩缩容逻辑中的错误


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 资源耗尽（如 OOM kill）是指容器消耗过多 CPU 或内存，导致性能问题，而不是未经授权访问宿主机级文件的尝试。
>
> **B：** 虽然漏洞（如 CVE）可能是<em>原因</em>或入口点，但进程试图越出其沙箱的特定行为才是实际发生的安全事件。
>
> **C：** 当进程绕过容器运行时提供的隔离屏障（命名空间、cgroups 等）以直接与宿主机 OS 交互时，就发生了“突破”，这通常会导致整个系统被攻破。
>
> **D：** NetworkPolicy 控制 Pod 或端点之间的流量。访问宿主机本地文件系统是文件系统/内核隔离问题，而非网络层问题。
>
> **E：** 自动扩缩容故障涉及集群无法根据负载扩缩副本数量，与进程试图在宿主机上获取 root 权限无关。
>
>
> **解析：** <p><strong>容器突破</strong>是云原生环境中最严重的安全事件之一。它代表了本应使容器化应用程序与宿主机保持分离的<strong>隔离边界</strong>的失效。这通常由错误配置（如以 <code>--privileged</code> 模式运行容器）、挂载敏感的宿主机路径（如 <code>/var/run/docker.sock</code>）或利用内核漏洞引起。防止突破需要“纵深防御”方法，包括使用非 root 用户、AppArmor/Seccomp 配置文件，以及保持宿主机内核修补更新。</p>

## 第 43 题

**题型：** 单选  
**ID：** `147485899`

<p>Kubernetes 管理员需要确保特定命名空间中的所有工作负载严格遵守 "Restricted" 安全配置文件，防止任何容器以 root 身份运行。 </p><p>在不安装第三方软件的情况下，应使用哪种原生 Kubernetes 机制来强制执行此策略？</p>

### 选项

**A.** 部署带有 Gatekeeper 的 Open Policy Agent (OPA)

**B.** 配置内置的 PodSecurity 准入控制器

**C.** 依赖外部云原生生态系统安全工具

**D.** 使用默认的“零配置”强制执行模式


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 虽然 OPA/Gatekeeper 是强制执行策略的强大方式，但它是<strong>第三方工具</strong>。Pod 安全标准可以使用内置功能强制执行，因此安装外部框架不是原生实现这一特定目标的主要或最简单方式。
>
> **B：** 自 Kubernetes v1.23 起，<strong>PodSecurity 准入控制器</strong>默认启用。管理员只需向命名空间添加特定标签，即可强制执行三种 Pod 安全标准（Privileged、Baseline 和 Restricted）。
>
> **C：** 此说法是错误的，因为 Kubernetes 具有原生的内置解决方案。实施基本安全标准不需要外部工具。
>
> **D：** 虽然这些标准由 Kubernetes 定义，但默认并未强制执行。你必须使用强制级别明确标记命名空间（例如 <code>pod-security.kubernetes.io/enforce: restricted</code>），集群才会开始阻止不合规的 Pod。
>
>
> **解析：** <p><strong>Pod 安全标准（PSS）</strong>定义了三个不同的安全级别——<strong>Privileged</strong>、<strong>Baseline</strong> 和 <strong>Restricted</strong>——以简化集群安全。为了应用这些标准，Kubernetes 使用 <strong>PodSecurity 准入控制器</strong>。管理员无需编写复杂代码或安装外部插件，只需为命名空间添加标签。当用户尝试部署 Pod 时，准入控制器会根据标签中定义的级别检查 Pod 配置；如果检查失败（例如尝试在 "Restricted" 命名空间中运行特权容器），请求将被自动拒绝。</p>

## 第 44 题

**题型：** 单选  
**ID：** `147485901`

<p>Kubernetes 中的认证（Authentication）与授权（Authorization）有何区别？</p>

### 选项

**A.** 认证决定请求是否被允许；授权验证身份。

**B.** 认证验证身份（你是谁），授权检查你可以执行哪些操作。

**C.** 两者执行相同的检查，只是执行时机不同。

**D.** 授权仅在工作节点上执行。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 错误。此选项颠倒了定义。认证（AuthN）从不决定请求在权限上是否“被允许”，它只判断提供的凭据（如令牌或证书）是否有效且属于已知用户。它回答的是“这是谁？”，而不是“他们能执行此操作吗？”。
>
> **B：** 这是根本区别。认证是第一道关卡，解析凭据以提取用户身份（例如 User: Alice, Group: Devs）。授权是第二道关卡，将该身份与策略（RBAC）进行核对，检查其是否拥有在资源上执行所请求操作的特定权限（动词）。
>
> **C：** 错误。它们是不同的逻辑步骤，具有不同的输入和输出。认证的输入是凭据，输出是 User/Group；授权的输入是 User/Group + 操作，输出是 Yes/No 决策。它们使用完全不同的模块（例如认证用 OIDC，授权用 RBAC/Node）。
>
> **D：** 错误。授权是控制平面（具体为 API Server）的功能。无论是用户通过 kubectl 发起的请求还是控制器发起的请求，对集群的每一个请求都会到达 API Server 并在那里进行授权。工作节点（kubelet）确实会为其自身的只读端口执行有限的本地授权检查，但主要的 RBAC 决策是集中进行的。
>

## 第 45 题

**题型：** 单选  
**ID：** `147485869`

<p><strong>场景：</strong></p><p>一名攻击者成功入侵了一台服务器。在离开之前，他们运行了一个脚本来清除系统的事件日志。安全团队现在无法记录攻击者何时进入以及访问了哪些文件。</p><p><strong>问题：</strong> </p><p>根据 STRIDE 模型，攻击者清除系统日志属于哪个类别：</p>

### 选项

**A.** 抵赖

**B.** 欺骗

**C.** 权限提升

**D.** 拒绝服务


> [!success]- 答案与解析
> **正确答案：** A
>
> **选项反馈：**
>
> **A：** 抵赖是指用户执行了某项操作，然后由于没有任何证据可以证明而予以否认的威胁。通过清除事件日志，攻击者故意制造了一种其行为无法被追踪或证明的局面，从而破坏了系统的<strong>不可抵赖性</strong>属性。
>
> **B：** 欺骗涉及冒充他人以获取访问权限。虽然攻击者可能使用了欺骗手段<em>进入</em>服务器，但<strong>清除日志</strong>这一特定行为是为了销毁操作历史，而不是销毁执行操作时使用的身份。
>
> **C：** 当用户获取超出其应有范围的更多权限时会发生这种威胁。清除日志是“后渗透”清理活动；它不会授予攻击者新权限，只是掩盖了他们已经滥用的权限。
>
> **D：** 虽然在技术上清除日志使<em>日志数据</em>不可用，但在 STRIDE 语境下，删除审计追踪的主要目的是逃避问责。因此，它被专门归类为抵赖，而不是一般的服务中断。
>

## 第 46 题

**题型：** 单选  
**ID：** `147485903`

<p>哪种机制有助于隔离容器进程，使其无法查看或交互宿主机 OS 进程？</p>

### 选项

**A.** 使用 hostPID: true 来限制可见性。

**B.** PID 命名空间，用于隔离容器与宿主机之间的进程 ID 视图。

**C.** 以 privileged:true 访问权限运行容器，以限制对宿主机进程的访问

**D.** 在容器内直接挂载宿主机文件系统路径。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 在 Pod 规范中设置 hostPID: true 会显式禁用 PID 命名空间隔离，将容器直接附加到宿主机的进程树上。这意味着容器可以看到并可能向宿主机节点上运行的每个进程发送信号（杀死进程），这是严重的安全风险，而不是加固特性。
>
> **B：** PID 命名空间是负责限定进程 ID 范围的 Linux 内核特性。在新的 PID 命名空间内（容器的默认设置），第一个进程被分配 PID 1。它无法看到父命名空间（宿主机）或兄弟命名空间（其他容器）。这确保了容器内的 ps aux 仅列出其自身的进程。
>
> **C：** 特权模式（privileged: true）有效地移除了大多数隔离边界，授予容器几乎与宿主机 root 用户相同的权能，包括访问宿主机设备和覆盖内核保护的能力。这极大地增加了宿主机被攻破的风险，而不是隔离进程。
>
> **D：** 挂载宿主机路径（通过 hostPath 卷）破坏了文件系统隔离，但并不直接控制进程可见性。虽然它将宿主机上的敏感数据和二进制文件暴露给容器，但专门隐藏运行中进程的机制是 PID 命名空间，而不是文件系统挂载。
>

## 第 47 题

**题型：** 单选  
**ID：** `147485905`

<p>哪个 Kubernetes 组件负责在修改 API 对象之前验证并授权请求？</p>

### 选项

**A.** Etcd

**B.** API Server

**C.** KubeProxy

**D.** 调度器


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** Etcd 是所有集群数据的持久键值存储，纯粹作为数据库运行。它不包含认证 Kubernetes 用户或评估 RBAC 策略的逻辑，只是存储 API Server 写入的内容，并依赖 mTLS 来信任 API Server 的连接。
>
> **B：** kube-apiserver 是 Kubernetes 控制平面的中央“前门”和守门人。每一个请求（来自 kubectl、控制器或 kubelet）都必须经过它。在对象持久化到 etcd 之前，它会依次执行认证（你是谁？）、授权（你被允许吗？）和准入控制（此内容有效吗？）。
>
> **C：** kube-proxy 运行在工作节点上，负责通过管理网络规则（iptables/IPVS）来实现 Service。它处理 Pod 到 Pod 以及外部到 Pod 的流量路由，不位于控制平面 API 前端，与验证管理 API 请求无关。
>
> **D：** 调度器监视尚未分配节点的新建 Pod，并为其选择最佳节点。这发生在 API Server 已经验证、授权并持久化 Pod 对象之后。调度器信任 API Server，不会重新验证用户权限。
>
>
> **解析：** <p>Kubernetes API Server 是集群安全模型的核心，是唯一直接与 Etcd 通信的组件。</p><p>每个请求的安全流水线为：</p><p>1. AuthN（认证）：验证令牌/证书。</p><p>2. AuthZ（授权）：检查 RBAC 规则（“用户 A 能删除 Pod B 吗？”）。</p><p>3. 准入控制：检查语义有效性和策略（“允许此镜像吗？有资源限制吗？”）</p><p>如果任何步骤失败，API Server 会拒绝请求，确保 Etcd 中的集群状态保持安全有效。</p>

## 第 48 题

**题型：** 单选  
**ID：** `147485907`

<p>哪一步最能确保被攻破的容器无法轻易在宿主机上持久化？</p>

### 选项

**A.** 授予容器 CAP_SYS_ADMIN 以改善功能。

**B.** 避免挂载宿主机文件系统并使用只读根文件系统；隔离宿主机命名空间并限制卷挂载。

**C.** 允许容器以 privileged:true 运行，以限制特权宿主机访问。

**D.** 使用 hostPath 限制对底层宿主机的访问。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** CAP_SYS_ADMIN 常被称为“新 root”，因为它授予了广泛的系统权限，包括挂载文件系统和修改内核参数的能力。授予此权能使攻击者更容易突破容器或修改宿主机以建立持久化。
>
> **B：** 此方法严格强制执行隔离。通过将容器根文件系统设为只读，攻击者无法在容器内安装 rootkit 或修改启动脚本。通过禁止 hostPath 挂载，他们无法向宿主机 OS 写入恶意文件（如 cron 任务），从而在容器被删除后依然存活。
>
> **C：** 以 privileged: true 运行容器会有效禁用容器运行时的隔离特性。容器进程几乎以与宿主机上 root 进程相同的访问权限运行，使其能够轻松修改宿主机系统服务、安装驱动程序或在宿主机文件系统上隐藏恶意软件。
>
> **D：** hostPath 可以为容器提供对节点磁盘的直接写入权限。如果被攻破，攻击者可以利用此通道向宿主机写入可执行文件，在容器生命周期之外实现持久化。
>
>
> **解析：** <p>持久化是攻击者的关键目标。一旦进入容器，他们希望确保即使容器重启或被删除，自己仍能留在里面。</p><p>为防止这种情况，你必须强制执行不可变性和严格隔离：</p><p>只读根文件系统：防止攻击者更改容器本身（“我无法把恶意软件下载到 /bin”）。</p><p>无宿主机挂载：防止攻击者触碰宿主机（“我无法在宿主机上向 /etc/cron.hourly 写入脚本”）。</p><p><br></p><p>通过组合这些设置（最好通过 Pod 安全标准），你可以确保被攻破的容器仍是一个临时的、孤立的事件，而不是对节点的永久入侵。</p>

## 第 49 题

**题型：** 单选  
**ID：** `147485909`

<p>哪个 Kubernetes 审计配置设置有助于最小化日志中的敏感数据泄露？</p>

### 选项

**A.** 完全禁用审计日志，避免在任何地方写入 Secret。

**B.** 将审计策略级别设置为 Metadata

**C.** 将审计日志写入 Pod 的 emptyDir，以实现安全加密访问。

**D.** 启用详细 kubelet 日志，替代 API 审计日志。


> [!success]- 答案与解析
> **正确答案：** B
>
> **选项反馈：**
>
> **A：** 虽然这在技术上防止了泄露，但它移除了所有取证能力。审计日志是集群的“黑匣子”，记录了每个用户和组件采取的每项操作。禁用它们几乎违反了所有安全合规标准（CIS、PCI-DSS、SOC2），因为你失去了检测攻击或调查事件的能力。
>
> **B：** Kubernetes 审计策略允许你定义记录内容的规则。你可以将审计级别设置为 Metadata（仅记录谁/什么/何时），而不是 RequestResponse（记录完整数据体）。具体来说，对于 Secret 或 ConfigMap 等敏感资源，你应配置策略省略 requestBody，以便实际 Secret 负载不会以明文形式出现在日志文件中。
>
> **C：** emptyDir 卷是临时的，其数据会在 Pod 被删除时删除。审计日志必须是持久且不可变的，以便进行取证分析。将其写入临时存储，会在 API Server 崩溃或节点重启时面临丢失关键安全证据的风险。
>
> **D：** kubelet 日志（在工作节点上）显示容器生命周期事件，但不捕获高级别的 API 意图（例如“用户 Alice 更新了 Deployment X”）。它们不能替代 API Server 审计日志。此外，详细日志通常会增加噪音，而无法提供审计所需的结构化安全上下文。
>
>
> **解析：** <p>Kubernetes 审计日志按时间顺序记录由单个用户、管理员或系统组件触发的操作序列。</p><p>风险：如果你记录了 create Secret 请求的完整请求体，该请求内的密码/令牌将以明文形式写入日志文件。</p><p>修复方法：&nbsp; 为 secrets 资源设置 level: Metadata。</p><p>这确保你知道谁访问了 Secret 以及何时访问，而不会泄露 Secret 本身。</p>

## 第 50 题

**题型：** 单选  
**ID：** `147485911`

<p>哪种实践最直接改善 CI/CD 中的镜像来源验证？</p>

### 选项

**A.** 允许组织以 root 身份运行容器，以提高跨节点兼容性。

**B.** 提供将凭据以明文形式存储在流水线变量中以供快速访问的方法。

**C.** 使用 Cosign 等工具对镜像进行签名，并在准入控制器中验证签名。

**D.** 允许客户使用包含更多调试工具的大型基础镜像。


> [!success]- 答案与解析
> **正确答案：** C
>
> **选项反馈：**
>
> **A：** 以 root 身份运行是一种危险的安全实践，会增加容器逃逸和宿主机被攻破的风险。它严格来说是一种运行时配置选择，与软件制品本身的供应链历史、来源或验证完全没有关系。
>
> **B：** 这是重大的安全反模式。虽然最初可能会加快流水线设置速度，但它会将敏感密钥暴露给任何能访问 CI 日志或配置的人。这破坏了安全性，对验证流水线生成的构建制品的完整性或来源毫无帮助。
>
> **C：** 镜像来源（Image Provenance）意味着证明镜像来自何处以及由谁构建。在 CI 构建过程中使用私钥（借助 Cosign 等工具）对容器镜像进行签名，你就创建了一个加密封印。随后，准入控制器（如 Kyverno 或 Gatekeeper）可以在允许 Pod 启动之前使用公钥验证此签名，确保仅运行受信任的代码。
>
> **D：** 使用“大型”镜像（如完整 OS 发行版）实际上会通过增加攻击面（更多已安装软件包 = 更多潜在 CVE）损害安全性。它不提供任何证明镜像作者或构建时间戳（来源）的机制，只是把更多软件塞进容器。
>

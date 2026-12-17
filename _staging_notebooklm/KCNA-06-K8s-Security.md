# KCNA · K8s Security（K8s 安全）

> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。
> 本域包含 11 张原子知识卡片、41 道真题（含全部 4 个选项的逐项解析）。

## 第一部分：原子知识卡片

### Pod Security Admission (PSA) and PSS

# Pod Security Admission (PSA) and PSS · Pod 安全准入（PSA）与 Pod 安全标准（PSS）

> [!abstract] 一句话定义
> Pod Security Standards（PSS）定义了三级 Pod 安全基线，而内置准入控制器 Pod Security Admission（PSA）通过命名空间标签在 Pod 创建/更新时执行告警、审计或强制拦截。

## 核心要点
- **PSS 三级安全标准**（约束严格程度从低到高：`Privileged -> Baseline -> Restricted`）：

  | 级别 | 定位与核心约束 |
  |---|---|
  | `Privileged` | 最宽松，几乎不施加安全控制，允许所有 capabilities 与提权，适用于系统级高权限负载。 |
  | `Baseline` | 默认基线（中等限制），允许 root 运行，但阻止已知提权风险（禁特权容器、限制宿主机命名空间与危险 capabilities），兼容大多数常见工作负载。 |
  | `Restricted` | 最严格，强制安全最佳实践：要求非 root 运行、禁止提权、禁止 hostPath/host 网络、默认丢弃所有 capabilities、强制 seccomp，并推荐只读根文件系统。 |

- **PSA 三种执行模式**（通过命名空间 Label 配置）：
  - `enforce`：拒绝（拦截）违反标准的 Pod 创建/更新。
  - `warn`：允许创建，但向用户返回可见警告（如 `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`）。
  - `audit`：将违规记录写入审计日志，不产生创建时警告或拦截。
- **配置命令**：`kubectl label --overwrite ns production pod-security.kubernetes.io/enforce=restricted`（必须使用 `label` 且作用于 `ns`，配合 `--overwrite` 覆盖已有标签）。
- **历史演进**：旧的 `PodSecurityPolicy`（PSP）已在 K8s v1.21 弃用并于 **v1.25 移除**，当前最佳实践是内置 PSA 配合命名空间标签，或由 Kyverno/OPA 等策略工具接替。

```bash
# 强制 restricted 标准（拦截违规 Pod）
kubectl label --overwrite ns production pod-security.kubernetes.io/enforce=restricted
# 仅告警 baseline 违规
kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **级别顺序与特征误区**：严格程度为 `Privileged -> Baseline -> Restricted`；允许 root 运行的是 Baseline，强制非 root 的是 Restricted；Audit 属于执行模式而非安全级别。
> - **配置命令误区**：必须使用 `kubectl label` 作用于 `ns`，`kubectl annotate` 无效；不存在独立的 `PodSecurityAdmission` 配置资源；`MutatingWebhookConfiguration` 需自定义开发；`ResourceQuota` 管资源配额与对象数量；`NetworkPolicy` 管网络流量，无法限制容器提权；`kube-bench` 检查节点 OS 配置；OpenShift 的 SecurityContextConstraints（SCC）不属于标准 Kubernetes 内置控制。
> - **废弃提醒**：PSP 已在 v1.25 移除，不应作为当前最佳实践。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Namespaces]] — PSA 通过命名空间标签对命名空间内的 Pod 统一生效。
- **相关概念**：[[Kubernetes Security Context]] — PSS 在准入层强制要求的非 root、seccomp、capabilities 等字段正是通过 Pod `securityContext` 配置的。
- **进阶补充**：[[Open Policy Agent (OPA)]] — 在内置 PSA 之外提供更灵活的自定义策略校验。
- **易混对比**：[[Kubernetes RBAC]] — RBAC 控制谁能操作 API，PSA/PSS 控制 Pod 能以何种安全姿态运行。
- **框架定位**：[[Cloud Native Security 4C's Framework]] — PSA/PSS 属于 Clusters（集群编排）与 Containers（容器运行时配置）层的安全控制。

## 相关题目（共 11 题）
- [[05 - KCNA Practice Exam 5#Question 45|Exam 5 Q45]]：考查为命名空间设置 baseline 违规告警的命令——`kubectl label --overwrite ns <name> pod-security.kubernetes.io/warn=baseline`。
- [[05 - KCNA Practice Exam 5#Question 47|Exam 5 Q47]]：考查在全集群范围普遍强制非特权 Pod 执行的最佳配置——启用 PSA 并在命名空间应用 `enforce=restricted`。
- [[04 - KCNA Practice Exam 4#Question 43|Exam 4 Q43]]：考查使用内置控制在 `production` 命名空间启用 Baseline 安全基线的方法——打 PSA enforce 标签。
- [[04 - KCNA Practice Exam 4#Question 45|Exam 4 Q45]]：考查 Baseline 安全标准的定义特征——允许 root 但阻止已知提权风险，兼顾安全性与常见负载兼容性。
- [[01 - KCNA Practice Exam 1#Question 24|Exam 1 Q24]]：考查为命名空间内违反 baseline 的 Pod 生成警告的 `kubectl label` 命令写法。
- [[01 - KCNA Practice Exam 1#Question 26|Exam 1 Q26]]：考查多租户命名空间应用 Restricted 级别后的特征——强制非 root、禁止提权、限制 capabilities 等。
- [[01 - KCNA Practice Exam 1#Question 28|Exam 1 Q28]]：考查在命名空间内强制 Restricted 安全标准应配置的 Kubernetes 资源——带 PSA 标签的命名空间（Namespace）。
- [[01 - KCNA Practice Exam 1#Question 59|Exam 1 Q59]]：考查跨所有命名空间直接阻止高权限 Pod 的最佳实践——Pod Security Admission 配合 Restricted 命名空间标签。
- [[02 - KCNA Practice Exam 2#Question 44|Exam 2 Q44]]：考查 Baseline Pod 安全标准的主要特征——中等限制、缓解已知提权风险且兼容典型负载。
- [[02 - KCNA Practice Exam 2#Question 46|Exam 2 Q46]]：考查 Kubernetes 安全配置文件/策略工具的主要功能——在 Pod 级强制安全设置（注意 PSP 已在 v1.25 移除）。
- [[03 - KCNA Practice Exam 3#Question 47|Exam 3 Q47]]：考查 Pod 安全标准从最低到最高强制约束的递进顺序——`Privileged -> Baseline -> Restricted`。

### Kubernetes Secrets

# Kubernetes Secrets · Kubernetes Secret 敏感信息管理

> [!abstract] 一句话定义
> Kubernetes Secret 是专门用于存储密码、API 密钥、TLS 证书等敏感数据的资源对象，支持通过卷挂载或环境变量注入 Pod，并可配合静态加密与 RBAC 保障安全。

## 核心要点
- **创建命令**：`kubectl create secret` 用于初始化专用 Secret 对象（如存储密码、API 密钥、证书及符合 HIPAA 要求的敏感患者 ID）：
  - 通用敏感信息：`kubectl create secret generic db-secret --from-literal=password=...`
  - TLS 证书：`kubectl create secret tls my-tls --cert=server.crt --key=server.key`，映射到 Secret 的 `tls.crt` 和 `tls.key` 字段。
- **安全消费方式**：支持以卷（Volume）或环境变量（`secretKeyRef`）形式安全挂载到 Pod，供应用、Ingress TLS 终止等标准机制引用。
- **默认存储编码（高频考点）**：Secret 存入 etcd 前默认仅进行 **Base64 编码**（将二进制数据安全表示为 ASCII 文本）。Base64 是**可逆编码而非加密**——默认情况下 Secret 在 etcd 中实际上是未加密（unencrypted）存储的，能访问 etcd 或具备相应 API 权限的人均可读取明文。
- **生产加固**：如需静态加密（encryption at rest），必须显式配置 **EncryptionConfiguration**（如 AES-256 或 KMS 等外部加密工具），并结合最小权限 RBAC 限制 Secret 的读取权限。

```bash
# 创建 TLS Secret
kubectl create secret tls my-tls --cert=server.crt --key=server.key
# 创建通用 Secret
kubectl create secret generic app-cred --from-literal=apikey=s3cr3t
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **命令混淆**：`kubectl create configmap` 存明文非敏感配置；`kubectl create serviceaccount` 定义 Pod 身份；`kubectl create token` 生成临时 SA 令牌而不创建持久存储对象；`kubectl base64 secret` 和 `kubectl create tls-secret` 不是合法命令。
> - **TLS 参数误区**：`secret generic` 搭配 `--tls-cert`/`--tls-key` 无效；TLS 类型必须使用 `--cert` 和 `--key` 而非 `--file`。
> - **加密误区**：Base64 ≠ 加密（默认未使用 AES-256 或集群密钥加密）；RSA 是非对称加密算法，SHA-256 是单向哈希算法，`ETCD-KV` 是存储后端而非编码方式，均不是默认的 Secret 编码方式。

## 知识图谱关联
- **易混对比**：[[ConfigMap]] — ConfigMap 存储非敏感配置，Secret 存储敏感数据并支持静态加密配置。
- **相关概念**：[[etcd]] — Secret 对象最终持久化在 etcd 中，默认仅经 Base64 编码。
- **进阶应用**：[[cert-manager]] — cert-manager 自动签发并续期 TLS 证书，将其写入 Secret 供应用与 Ingress 引用。
- **访问控制**：[[Kubernetes RBAC]] — 通过 Role/RoleBinding 最小化限制对 Secret 的 get/list/watch 权限。
- **相关概念**：[[Immutable ConfigMaps and Secrets]] — 通过 `immutable: true` 防止敏感凭据被意外篡改。

## 相关题目（共 7 题）
- [[03 - KCNA Practice Exam 3#Question 10|Exam 3 Q10]]：考查管理认证凭据时用于初始化专用敏感数据对象的命令是 `kubectl create secret`。
- [[03 - KCNA Practice Exam 3#Question 29|Exam 3 Q29]]：考查在医疗应用中为满足 HIPAA 合规存放加密敏感标识应使用 Secret 资源。
- [[03 - KCNA Practice Exam 3#Question 31|Exam 3 Q31]]：考查 Secret 存入 etcd 前默认应用的数据转换是可逆的 Base64 编码而非加密。
- [[03 - KCNA Practice Exam 3#Question 33|Exam 3 Q33]]：考查用于生成存储机密信息新资源的 kubectl 命令是 `kubectl create secret`。
- [[04 - KCNA Practice Exam 4#Question 47|Exam 4 Q47]]：考查敏感数据写入 etcd 前 Kubernetes 默认应用的编码方式是 Base64。
- [[04 - KCNA Practice Exam 4#Question 49|Exam 4 Q49]]：考查 Secret 默认仅以 Base64 编码未加密存储，需额外配置静态加密才能保护明文。
- [[02 - KCNA Practice Exam 2#Question 50|Exam 2 Q50]]：考查创建 `tls` 类型 Secret 的标准命令及参数（`kubectl create secret tls ... --cert --key`）。

### Kubernetes RBAC

# Kubernetes RBAC · Kubernetes 基于角色的访问控制（RBAC）

> [!abstract] 一句话定义
> Kubernetes RBAC（基于角色的访问控制）是内置的授权机制，通过 Role/ClusterRole 定义 API 权限，再通过 RoleBinding/ClusterRoleBinding 将权限精确授予用户、组或 ServiceAccount。

## 核心要点
- **核心模型**：通过 `Role`（命名空间级权限规则）与 `RoleBinding`（在单个命名空间内将 Role 绑定到 user、group 或 ServiceAccount），以及 `ClusterRole`（集群级权限规则）与 `ClusterRoleBinding`（在全集群范围绑定主体）实现细粒度 API 授权。
- **作用域对比**：

  | 维度 | Role / RoleBinding | ClusterRole / ClusterRoleBinding |
  |---|---|---|
  | 作用范围 | 仅限所在单个命名空间内的资源 | 集群范围（可访问 Node 等集群级资源或跨命名空间资源） |
  | 绑定主体 | 用户、组、ServiceAccount | 用户、组、ServiceAccount |

- **灵活复用**：以 **`RoleBinding` 绑定 `ClusterRole`** 可以将集群级定义的权限限制在**特定命名空间**内生效，便于跨命名空间复用通用权限模板；而 `ClusterRoleBinding` 始终是全集群授权。
- **最小权限原则**：RBAC 是可用于落实最小权限原则（principle of least privilege）的机制，而非自动保证安全——管理员必须只授予完成工作所必需的窄范围权限并定期审计；仅使用 ClusterRoles 反而容易扩大权限范围。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **作用域误区**：Role 不能管理集群级资源（如 Node）；ClusterRole 定义本身不会无条件给所有命名空间授权，具体取决于绑定方式。
> - **主体误区**：Role 和 ClusterRole 都可通过相应 Binding 绑定用户、组或 ServiceAccount，区别仅在**作用域**而非主体类型（并非 Role 只用于用户、ClusterRole 只用于 ServiceAccount）。
> - **最小权限误区**：误以为 RBAC 自动取代最小权限原则，或误以为只用 ClusterRoles 就能保证最小权限（实则集群级权限更宽泛）；RBAC 管控的是 Kubernetes API 访问权限，与 Pod 网络通信无关。
> - **授权模式混淆**：ABAC 基于用户属性（如组、组织角色）；Node 授权仅控制节点相关资源访问；Webhook 授权依赖外部服务，无内置细粒度规则；给所有 ServiceAccount 绑定 `cluster-admin` 会扩大权限风险。

## 知识图谱关联
- **基础依赖**：[[Kubernetes ServiceAccounts]] — Pod 工作负载身份通过 RBAC 绑定获得访问 API Server 的权限。
- **相关概念**：[[Kubernetes API Server]] — RBAC 是 API Server 最核心的内置授权模式（Authorization Mode）。
- **身份认证**：[[OpenID Connect (OIDC)]] — OIDC 负责“你是谁”（认证），RBAC 负责“你能做什么”（授权）。
- **易混对比**：[[ResourceQuota]] — RBAC 控制 API 操作权限，ResourceQuota 限制命名空间的资源消耗配额。
- **安全协同**：[[Kubernetes Secrets]] — 通过 RBAC 最小化限制对敏感 Secret 的读取权限。

## 相关题目（共 5 题）
- [[05 - KCNA Practice Exam 5#Question 63|Exam 5 Q63]]：考查 Role（命名空间级）与 ClusterRole（集群级）在 RBAC 中的作用域差异。
- [[04 - KCNA Practice Exam 4#Question 64|Exam 4 Q64]]：考查 RBAC 与最小权限原则的关系——RBAC 是实现最小权限的机制，但需管理员精确授予窄范围权限。
- [[03 - KCNA Practice Exam 3#Question 61|Exam 3 Q61]]：考查在单个命名空间内将 Role 权限链接到特定主体（如 ServiceAccount）的机制是 RoleBinding。
- [[02 - KCNA Practice Exam 2#Question 63|Exam 2 Q63]]：考查为 Pod/Secret 等命名空间资源授权时 Role 与 ClusterRole 的区别（含 RoleBinding 复用 ClusterRole 限定命名空间）。
- [[01 - KCNA Practice Exam 1#Question 63|Exam 1 Q63]]：考查以对集群内不同资源执行操作提供细粒度控制著称的内置授权模式是 RBAC。

### OpenID Connect (OIDC)

# OpenID Connect (OIDC) · OpenID Connect（OIDC）身份认证

> [!abstract] 一句话定义
> OpenID Connect（OIDC）是构建在 OAuth 2.0 授权框架之上的标准身份认证协议，使 Kubernetes 能够对接外部身份提供方（IdP）验证用户身份。

## 核心要点
- **协议定位**：OIDC 全称 OpenID Connect，是在 **OAuth 2.0** 授权框架之上构建的身份认证层（Authentication Layer）。
- **与 JWT 的关系**：常通过 **JWT（JSON Web Token，即 ID Token）** 传递用户身份声明（claims）；JWT 是紧凑、URL 安全且经过数字签名的令牌，可验证防篡改。
- **在 K8s 中的作用**：API Server 通过配置 OIDC issuer 与客户端参数验证用户提交的 ID Token，利用外部身份提供方（如 Google、Azure AD、Okta）识别集群用户身份，随后将已认证的用户信息交由授权模块（如 RBAC）判定其操作权限。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **缩写展开误区**：`Open Identity Connectivity`、`Object Identity and Configuration`、`Operational Identity Coordination` 均为虚构展开词。
> - **协议混淆**：OIDC 底层协议是 OAuth 2.0，不是 SSH、SAML（基于 XML 的协议）或 Kerberos（票据认证）。
> - **JWT 误区**：JWT 不是 YAML 配置、系统日志或镜像 manifest。
> - **职责混淆**：OIDC 仅负责**身份认证**，不参与 Secret 静态加密（由 EncryptionConfiguration 负责）、Pod 调度（由 kube-scheduler 负责）或容器运行时环境配置（由 containerd/CRI-O 负责）。

## 知识图谱关联
- **相关概念**：[[Kubernetes API Server]] — API Server 通过 OIDC 配置验证 ID Token 完成外部用户认证。
- **进阶授权**：[[Kubernetes RBAC]] — OIDC 认证后的用户/组信息由 RBAC 进行权限授权。
- **易混对比**：[[Kubernetes ServiceAccounts]] — OIDC 认证集群外部人类用户，ServiceAccount 为 Pod 内应用提供内部身份。
- **架构关联**：[[Kubernetes Cluster Architecture]] — 认证与授权是 API Server 请求处理链路的前置环节。

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 20|Exam 1 Q20]]：考查 OIDC 缩写的正确展开——OpenID Connect。
- [[04 - KCNA Practice Exam 4#Question 15|Exam 4 Q15]]：考查 OIDC 集成到 Kubernetes 中的主要功能——对接外部身份提供方进行用户身份认证。
- [[02 - KCNA Practice Exam 2#Question 20|Exam 2 Q20]]：考查 JWT 的特征——紧凑、URL 安全且经数字签名、承载用户身份声明的令牌。
- [[02 - KCNA Practice Exam 2#Question 22|Exam 2 Q22]]：考查 OpenID Connect 构建其上的底层协议是 OAuth 2.0。

### Kubernetes ServiceAccounts

# Kubernetes ServiceAccounts · Kubernetes 服务账户（ServiceAccount）

> [!abstract] 一句话定义
> ServiceAccount 是为 Pod 内应用程序提供 Kubernetes API 认证身份的资源对象，其令牌通过 Projected Volume 自动挂载到 Pod 中供应用安全访问 API Server。

## 核心要点
- **默认账户**：当创建 Pod 未显式指定 `spec.serviceAccountName` 时，Kubernetes 会自动使用所在命名空间下系统预创建的 **`default`** ServiceAccount。
- **最小权限最佳实践**：当 Pod 内应用需要独立于用户凭据安全访问 Kubernetes API 时，最佳实践是创建专用 ServiceAccount，并通过 `RoleBinding` 绑定到仅含必需权限的 `Role`（最小权限原则）。
- **令牌挂载机制**：集群自动将包含 ServiceAccount Token 的 **projected volume** 挂载到 Pod 的固定路径 `/var/run/secrets/kubernetes.io/serviceaccount/token`，供容器内应用向 API Server 认证。
- **自动生命周期管理**：该令牌由 kubelet 在 Pod 初始化时预先配置并挂载，支持自动轮换与审计，避免了硬编码静态令牌或手动挂载 kubeconfig 凭据文件带来的泄露和轮换难题。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **名称误区**：`root` 和 `kube-admin` 并非默认 ServiceAccount 名称，默认账户叫 `default`。
> - **注入方式误区**：Token 不会作为 `KUBERNETES_SERVICE_ACCOUNT_TOKEN` 环境变量注入；Pod 无需主动请求控制平面获取；PVC 是用户申请的持久存储，不用于自动注入令牌。
> - **安全反模式**：把静态 Token 放进未加密的 ConfigMap、手动挂载长期 kubeconfig 卷，或图省事直接放宽 `default` SA 的权限，都违背最小权限原则与内置身份管理机制。

## 知识图谱关联
- **相关概念**：[[Kubernetes Pod]] — Pod 通过 `spec.serviceAccountName` 关联身份，令牌自动挂载到容器文件系统。
- **进阶授权**：[[Kubernetes RBAC]] — 通过 RoleBinding 将 ServiceAccount 与最小权限 Role 绑定，控制其 API 操作范围。
- **认证协同**：[[OpenID Connect (OIDC)]] — OIDC 面向外部用户身份认证，ServiceAccount 面向 Pod 内工作负载身份。
- **易混对比**：[[ConfigMap]] — 静态敏感 Token 不应硬编码在 ConfigMap 中，应使用自动轮换的 SA 令牌挂载。

## 相关题目（共 3 题）
- [[04 - KCNA Practice Exam 4#Question 11|Exam 4 Q11]]：考查 Pod 未指定 Service Account 时自动使用的默认账户是命名空间下的 `default` ServiceAccount。
- [[04 - KCNA Practice Exam 4#Question 13|Exam 4 Q13]]：考查 Pod 应用独立安全访问 K8s API 的最佳实践——创建专用 ServiceAccount 并绑定最小权限 Role。
- [[01 - KCNA Practice Exam 1#Question 18|Exam 1 Q18]]：考查 ServiceAccount 令牌通过 projected volume 自动挂载到 Pod 固定路径的机制。

### Open Policy Agent (OPA)

# Open Policy Agent (OPA) · 开放策略代理（OPA）

> [!abstract] 一句话定义
> Open Policy Agent（OPA）是 CNCF 开源的通用策略引擎，通过声明式 Rego 语言在 Kubernetes 中校验 API 请求并强制执行跨技术栈的统一策略。

## 核心要点
- **核心定位**：通用的策略即代码（Policy as Code）引擎，将策略决策与业务逻辑解耦，提供跨技术栈统一声明与强制执行策略的能力（如准入控制、网络策略校验）。
- **策略语言**：使用声明式语言 **Rego** 编写策略规则。
- **在 K8s 中的应用**：可与 Kubernetes 集成验证 API 请求，通常通过**准入 Webhook（如 OPA Gatekeeper）**在全集群范围校验和拦截违规 API 请求（例如拦截不合规的 Pod 创建）。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **职责混淆**：负载均衡与流量管理由 Ingress Controller 或 Service Mesh 负责；持久化存储由 PV/StatefulSet/PVC 负责；监控日志由 Prometheus/Grafana/Fluentd 负责——OPA 不是服务网格、监控或存储管理工具。

## 知识图谱关联
- **相关概念**：[[Pod Security Admission (PSA) and PSS]] — PSA 提供内置安全基线，OPA/Kyverno 提供可编程的自定义策略准入控制。
- **相关概念**：[[Kubernetes API Server]] — OPA 通过准入 Webhook 机制接入 API Server 请求链路。
- **安全协同**：[[Kubernetes RBAC]] — RBAC 负责标准 API 授权，OPA 负责复杂的上下文策略校验。
- **供应链安全**：[[Secure Container Image Building]] — OPA 可在准入阶段强制校验镜像来源与构建安全策略。

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 22|Exam 1 Q22]]：考查 OPA 在 Kubernetes 中的正确描述——通用策略引擎，可集成验证 API 请求并在全集群执行策略。
- [[02 - KCNA Practice Exam 2#Question 24|Exam 2 Q24]]：考查 OPA 的主要用途——使用 Rego 语言编写策略并通过准入控制等机制校验和强制执行策略。

### Cloud Native Security 4C's Framework

# Cloud Native Security 4C's Framework · 云原生安全 4C 框架

> [!abstract] 一句话定义
> 云原生安全 4C's 框架按安全边界从外到内、范围从最广到最具体，依次划分为 Cloud（云）、Clusters（集群）、Containers（容器）和 Code（代码）四个层次。

## 核心要点
- **正确层级顺序**（由外到内 / 范围由最广到最具体）：**Cloud -> Clusters -> Containers -> Code**。
- **各层职责**：
  - **Cloud**：底层云基础设施安全（物理、网络、虚拟化基础）。
  - **Clusters**：Kubernetes 集群配置、组件与编排安全（如 API Server、RBAC、NetworkPolicy、PSA）。
  - **Containers**：镜像与容器运行时安全（如镜像漏洞扫描、安全构建、运行时检测）。
  - **Code**：容器内运行的应用程序代码安全（如依赖漏洞、代码审计、安全编码）。
- **层层依赖**：各层环环相扣，底层基础设施的漏洞会直接影响其上层的集群、容器和代码。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **顺序颠倒误区**：不要记成由内向外的 `Code -> Containers -> Clusters -> Cloud`，也不要打乱 Cloud 与 Clusters 的包含关系；官方 4C's 顺序是由外向内逐层聚焦。

## 知识图谱关联
- **相关概念**：[[Kubescape Security Posture Assessment]] — 针对 4C's 中 Clusters 层进行配置合规与安全态势评估。
- **相关概念**：[[Falco]] — 针对 Containers 层提供运行时安全监控。
- **相关概念**：[[Software Bill of Materials (SBOM)]] — 保障 Code 与 Containers 层的软件供应链组件透明度。
- **相关概念**：[[Pod Security Admission (PSA) and PSS]] — 属于 Clusters 与 Containers 层之间的准入安全控制。

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 12|Exam 3 Q12]]：考查云原生安全 4C's 框架的正确层级顺序——`Cloud -> Clusters -> Containers -> Code`。

### Falco

# Falco · Falco 运行时安全监控

> [!abstract] 一句话定义
> Falco 是 CNCF 开源的云原生运行时安全工具，通过监控系统调用（System Calls）实时检测容器和 Pod 内的权限提升、未授权访问等异常行为。

## 核心要点
- **核心定位**：专注于容器和 Pod 的**运行时安全监控（Runtime Security）**与异常行为检测。
- **工作原理**：通过内核模块或 eBPF 探针捕获系统调用（syscalls），结合规则引擎检测权限提升（privilege escalation）、未授权访问、容器逃逸或可疑 shell 执行，并实时告警。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **工具分类混淆**：`Istio` 是服务网格（流量管理与安全策略）；`Prometheus` 采集性能与监控指标；`Helm` 是应用包管理器——三者均不提供系统调用级的运行时安全检测。

## 知识图谱关联
- **框架定位**：[[Cloud Native Security 4C's Framework]] — Falco 守护 Containers 层的运行时安全。
- **易混对比**：[[Kubescape Security Posture Assessment]] — Falco 做运行时动态行为检测，Kubescape 做配置与合规静态态势评估。
- **策略协同**：[[Open Policy Agent (OPA)]] — OPA 负责准入期策略校验，Falco 负责运行期异常检测与告警。
- **易混对比**：[[Service Mesh]] — Service Mesh 治理微服务网络流量，Falco 监控系统调用级主机/容器行为。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 16|Exam 1 Q16]]：考查用于容器和 Pod 运行时安全监控与异常活动检测的安全工具是 Falco。

### Kubescape Security Posture Assessment

# Kubescape Security Posture Assessment · Kubescape 集群安全态势评估

> [!abstract] 一句话定义
> Kubescape 是一款开源 Kubernetes 安全态势评估工具，依据 NSA 与 CISA 安全指南扫描集群配置、漏洞与合规风险并输出分析报告。

## 核心要点
- **核心用途**：作为开源集群安全扫描器，专门根据 **NSA（美国国家安全局）和 CISA（网络安全与基础设施安全局）** 的 Kubernetes 安全加固指南评估集群安全态势。
- **检测能力**：扫描集群配置中的漏洞、错误配置（Misconfigurations）、RBAC 风险与合规问题，提供全面的风险分析报告与修复建议。
- **同类工具对比**：**Falco** 专注于云原生运行时威胁实时检测；**Aqua Security** 和 **Sysdig Secure** 均为商业安全平台。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **工具混淆**：不要将运行时的 Falco 或商业平台 Aqua Security、Sysdig Secure 误认为专门依据 NSA/CISA 基准做开源集群静态态势评估的工具。

## 知识图谱关联
- **框架定位**：[[Cloud Native Security 4C's Framework]] — Kubescape 主要覆盖 Clusters 与 Containers 配置层面的安全态势评估。
- **易混对比**：[[Falco]] — Kubescape 偏向配置/合规态势扫描，Falco 偏向系统调用级运行时异常检测。
- **基线协同**：[[Pod Security Admission (PSA) and PSS]] — Kubescape 可检查集群是否落实了 PSS 等安全基线配置。

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 14|Exam 3 Q14]]：考查专门根据 NSA 和 CISA 指南评估 Kubernetes 集群安全态势的开源工具是 Kubescape。

### Software Bill of Materials (SBOM)

# Software Bill of Materials (SBOM) · 软件物料清单（SBOM）

> [!abstract] 一句话定义
> 软件物料清单（SBOM）是记录软件全部组成成分、第三方依赖及其版本信息的结构化清单，用于提升软件供应链透明度并追踪已知漏洞。

## 核心要点
- **核心内容**：列出应用程序及容器镜像中包含的开源/第三方组件、库、版本及依赖关系，增强软件供应链透明度。
- **主要安全价值**：结合漏洞数据库和持续扫描，帮助组织快速**发现、评估并修复第三方组件中的已知漏洞（CVE）**，支持供应链风险追踪与修复。
- **常见格式与场景**：常见标准包括 SPDX、CycloneDX；常集成在镜像构建、制品库扫描与部署准入流程中。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **非安全收益误区**：SBOM 不直接降低软件许可成本（属于许可合规与财务管理问题），不直接提升应用运行性能，也不保证数据驻留合规（属于数据治理和地域存储策略）。

## 知识图谱关联
- **相关概念**：[[Secure Container Image Building]] — 在构建安全镜像时生成 SBOM 并扫描依赖漏洞。
- **相关概念**：[[Semantic Versioning]] — SBOM 记录组件的精确版本号，便于定位受漏洞影响的版本范围。
- **框架定位**：[[Cloud Native Security 4C's Framework]] — SBOM 主要保障 Code 与 Containers 层的供应链安全。
- **基础载体**：[[Container Runtimes (runc, containerd, CRI-O)]] — 容器镜像内的软件成分可通过 SBOM 进行透明化追踪。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 34|Exam 5 Q34]]：考查维护 SBOM 的主要安全收益——提供软件组成透明度，帮助发现、评估并修复第三方组件中的已知漏洞。

### cert-manager

# cert-manager · cert-manager TLS 证书自动化

> [!abstract] 一句话定义
> cert-manager 是 Kubernetes 生态中广泛使用的 TLS 证书生命周期自动化控制器，负责自动签发、续期证书并将证书与私钥存入 Kubernetes Secret。

## 核心要点
- **自动化机制**：作为集群控制器监听证书申请资源（如 `Certificate`、`Issuer`/`ClusterIssuer`），向 ACME（如 Let's Encrypt）或私有 CA 自动签发、续期和维护 TLS 证书。
- **交付方式**：将签发的证书及私钥保存为标准 `kubernetes.io/tls` 类型的 **Kubernetes Secret**（含 `tls.crt`、`tls.key` 字段）。
- **应用集成**：业务应用、Ingress 或其他资源通过标准 Secret 引用方式（卷挂载或环境变量）获得 TLS 材料；使用 Secret 而不是 ConfigMap，是因为证书和私钥属于敏感数据。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **机制混淆**：cert-manager 的核心交付机制是写入 Kubernetes Secret，而不是 ConfigMap、sidecar 注入或自定义证书 API；应用可通过 Secret 的卷挂载或环境变量等标准 Kubernetes 机制使用证书。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Secrets]] — cert-manager 将自动化签发的证书和私钥存储在 TLS Secret 中。
- **相关概念**：[[Ingress]] — Ingress 通过引用 cert-manager 生成的 TLS Secret 实现自动 HTTPS 证书续期。
- **易混对比**：[[ConfigMap]] — 证书与私钥属于敏感数据，应存入 Secret 而非 ConfigMap。
- **安全协同**：[[Kubernetes RBAC]] — 需限制对 cert-manager 生成的私钥 Secret 的访问权限。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 49|Exam 5 Q49]]：考查 cert-manager 实现 TLS 证书自动化的方式——自动签发和续期证书并保存到 Kubernetes Secret 供应用标准引用。

## 第二部分：真题与逐项解析

### 01 - KCNA Practice Exam 1 · Question 18
## Question 18

> [!question] Q18 · Container Orchestration / K8s Security
> In Kubernetes, through which mechanism is a service account token made accessible to a Pod?
>
> - [ ] A. As an environment variable named KUBERNETES_SERVICE_ACCOUNT_TOKEN
> - [ ] B. Via direct API requests to the Kubernetes control plane
> - [ ] C. A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token
> - [ ] D. Through a persistent volume claim storing service credentials

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes ServiceAccounts]]

> [!success]- Answer & Explanation
> **Correct Answer: C. A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token**
>
> - **A. As an environment variable named KUBERNETES_SERVICE_ACCOUNT_TOKEN** ❌ The correct answer is 'A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token'. This option is incorrect because Kubernetes does not automatically inject service account tokens as environment variables. Tokens are exclusively provided through file mounts.
> - **B. Via direct API requests to the Kubernetes control plane** ❌ The correct answer is 'A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token'. This option is incorrect because Pods do not retrieve tokens by making API requests. The token is pre-provisioned and mounted by the kubelet during Pod initialization.
> - **C. A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token** ✅ This is the correct answer. Kubernetes automatically mounts a projected volume containing the service account token at the fixed path /var/run/secrets/kubernetes.io/serviceaccount/token for Pods using a service account, as documented in Kubernetes official specifications.
> - **D. Through a persistent volume claim storing service credentials** ❌ The correct answer is 'A file containing the token is mounted at /var/run/secrets/kubernetes.io/serviceaccount/token'. This option is incorrect because persistent volume claims (PVCs) are user-provisioned storage resources and are not used for automatic service account token injection. Tokens are provided via Kubernetes-managed volumes.

### 01 - KCNA Practice Exam 1 · Question 20
## Question 20

> [!question] Q20 · Container Orchestration / K8s Security
> What does the acronym OIDC stand for in the context of authentication and authorization?
>
> - [ ] A. Open Identity Connectivity
> - [ ] B. Object Identity and Configuration
> - [ ] C. OpenID Connect
> - [ ] D. Operational Identity Coordination

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[OpenID Connect (OIDC)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. OpenID Connect**
>
> - **A. Open Identity Connectivity** ❌ The correct answer is `OpenID Connect`. This option is incorrect because it uses the phrase "Identity Connectivity" which is not a recognized term in the context of authentication and authorization. While it may sound plausible, it does not match the widely accepted definition of OIDC.
> - **B. Object Identity and Configuration** ❌ The correct answer is `OpenID Connect`. This option is incorrect because it introduces unrelated concepts such as "Object Identity" and "Configuration", which are not relevant to the OIDC acronym in this context. These terms might be applicable in other areas of technology, but they do not accurately represent OIDC.
> - **C. OpenID Connect** ✅ This is the correct answer. OpenID Connect (OIDC) is an authentication protocol that extends the OAuth 2.0 authorization framework to provide a standardized way for clients to verify the identity of users and obtain profile information from identity providers.
> - **D. Operational Identity Coordination** ❌ The correct answer is `OpenID Connect`. This option is incorrect because it uses the phrase "Operational Identity Coordination" which is not a recognized term in the context of authentication and authorization. While it may sound official, it does not match the widely accepted definition of OIDC.

### 01 - KCNA Practice Exam 1 · Question 22
## Question 22

> [!question] Q22 · Container Orchestration / K8s Security
> What statement is correct regarding the Open Policy Agent (OPA) in the context of Kubernetes?
>
> - [ ] A. OPA is primarily used for load balancing and traffic management in Kubernetes
> - [ ] B. Kubernetes can use OPA to validate requests and apply policies across the cluster
> - [ ] C. OPA is a tool for managing persistent storage in Kubernetes environments
> - [ ] D. It is a Kubernetes service mesh used for inter-service communication

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Open Policy Agent (OPA)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kubernetes can use OPA to validate requests and apply policies across the cluster**
>
> - **A. OPA is primarily used for load balancing and traffic management in Kubernetes** ❌ The correct answer is 'Kubernetes can use OPA to validate requests and apply policies across the cluster'. This option is incorrect because Open Policy Agent (OPA) is not primarily used for load balancing and traffic management in Kubernetes. Load balancing and traffic management are typically handled by other components, such as Ingress Controllers or Service Meshes.
> - **B. Kubernetes can use OPA to validate requests and apply policies across the cluster** ✅ This is the correct answer. The Open Policy Agent (OPA) is a policy engine that can be integrated with Kubernetes to validate requests and apply policies across the cluster. OPA provides a unified way to define and enforce policies across different layers of the stack, including network policies, admission control, and more.
> - **C. OPA is a tool for managing persistent storage in Kubernetes environments** ❌ The correct answer is 'Kubernetes can use OPA to validate requests and apply policies across the cluster'. This option is incorrect because Open Policy Agent (OPA) is not primarily used for managing persistent storage in Kubernetes environments. Persistent storage management is typically handled by other components, such as StatefulSets or Persistent Volumes.
> - **D. It is a Kubernetes service mesh used for inter-service communication** ❌ The correct answer is 'Kubernetes can use OPA to validate requests and apply policies across the cluster'. This option is incorrect because Open Policy Agent (OPA) is not a Kubernetes service mesh used for inter-service communication. Service meshes are typically used for traffic management, observability, and security between services, whereas OPA focuses on policy enforcement.

### 01 - KCNA Practice Exam 1 · Question 24
## Question 24

> [!question] Q24 · Container Orchestration / K8s Security
> Which kubectl command applies a label to generate warnings for Pods in a namespace that violate the baseline Pod Security Standards?
>
> - [ ] A. `kubectl annotate --overwrite ns example pod-security.kubernetes.io/warn=baseline`
> - [ ] B. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`
> - [ ] C. `kubectl label --overwrite cluster pod-security.kubernetes.io/enforce=baseline`
> - [ ] D. `kubectl apply -f pod-security-baseline-warning.yaml`

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`**
>
> - **A. `kubectl annotate --overwrite ns example pod-security.kubernetes.io/warn=baseline`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it uses `annotate` instead of `label`, and the Kubernetes Pod Security Admission controller specifically requires labels (not annotations) to configure warning modes for namespaces.
> - **B. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`** ✅ This is the correct answer. It uses the `label` command to apply the `pod-security.kubernetes.io/warn=baseline` label directly to a namespace, which is the standard method for configuring the Pod Security Admission controller to generate warnings for Pods violating baseline standards, as per Kubernetes documentation.
> - **C. `kubectl label --overwrite cluster pod-security.kubernetes.io/enforce=baseline`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it targets a `cluster` resource (which is invalid; namespaces are configured with `ns`), uses `enforce` (which blocks violating Pods) instead of `warn`, and does not apply to namespaces as required.
> - **D. `kubectl apply -f pod-security-baseline-warning.yaml`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it uses `apply` with a YAML file, which is an indirect method for defining resources, and the question specifically asks for a command that directly applies a label. The direct `label` command is the documented approach for this configuration.

### 01 - KCNA Practice Exam 1 · Question 26
## Question 26

> [!question] Q26 · Container Orchestration / K8s Security
> In a Kubernetes cluster, the security team has applied the Restricted Pod Security level to a multi-tenant namespace. Which set of characteristics best describes this policy?
>
> - [ ] A. Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions
> - [ ] B. Allows pods to run as root but blocks obvious privilege-escalation mechanisms while permitting most common application workloads
> - [ ] C. Places almost no limits on pod configuration, allowing privileged containers, host namespaces, and broad hostPath access
> - [ ] D. Focuses on recording policy violations in logs without stopping non-compliant pods from being created

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions**
>
> - **A. Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions** ✅ This is the correct answer. The Restricted policy enforces the most stringent security settings, including requiring pods to run as non-root, disallowing privilege escalation, blocking hostPath volumes and host networking, and enforcing seccomp profiles and capability restrictions, as defined in Kubernetes documentation for high-security workloads. It also mandates read-only root filesystems and dropping all capabilities by default.
> - **B. Allows pods to run as root but blocks obvious privilege-escalation mechanisms while permitting most common application workloads** ❌ The correct answer is 'Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions'. This option is incorrect because it describes the Baseline policy, which allows pods to run as root and only prevents known privilege-escalation vectors while supporting common applications, whereas the Restricted policy imposes stricter requirements like non-root execution and additional restrictions.
> - **C. Places almost no limits on pod configuration, allowing privileged containers, host namespaces, and broad hostPath access** ❌ The correct answer is 'Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions'. This option is incorrect because it describes the Privileged policy, which has minimal restrictions and permits privileged containers, host namespaces, and broad hostPath access, while the Restricted policy is designed for maximum security with extensive limitations.
> - **D. Focuses on recording policy violations in logs without stopping non-compliant pods from being created** ❌ The correct answer is 'Requires pods to run as non-root, disallows privilege escalation, blocks hostPath and host networking, and enforces seccomp and capability restrictions'. This option is incorrect because it describes an audit enforcement mode of Pod Security Admission, which logs violations but does not block pod creation, whereas the Restricted policy defines specific security standards and is not related to enforcement mechanisms.

### 01 - KCNA Practice Exam 1 · Question 28
## Question 28

> [!question] Q28 · Container Orchestration / K8s Security
> To enforce the Restricted profile of the Pod Security Standards across all pods in a namespace, which Kubernetes resource should be configured?
>
> - [ ] A. Create a ResourceQuota that limits the number of pods in the namespace.
> - [ ] B. Install a MutatingWebhookConfiguration that adds security contexts to pods.
> - [ ] C. Define a PodSecurityAdmission configuration that applies the Restricted profile to the namespace.
> - [ ] D. Apply a Label to the namespace that enables the Restricted profile.

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Apply a Label to the namespace that enables the Restricted profile.**
>
> - **A. Create a ResourceQuota that limits the number of pods in the namespace.** ❌ The correct answer is `Apply a Label to the namespace that enables the Restricted profile`. This option is incorrect because ResourceQuota controls compute resource usage and object counts, not security context enforcement for pods.
> - **B. Install a MutatingWebhookConfiguration that adds security contexts to pods.** ❌ The correct answer is `Apply a Label to the namespace that enables the Restricted profile`. This option is incorrect because MutatingWebhookConfiguration requires custom webhook development and is not the standard Kubernetes mechanism for enforcing Pod Security Standards profiles.
> - **C. Define a PodSecurityAdmission configuration that applies the Restricted profile to the namespace.** ❌ The correct answer is `Apply a Label to the namespace that enables the Restricted profile`. This option is incorrect because PodSecurityAdmission enforcement is configured through namespace labels, not a separate configuration resource.
> - **D. Apply a Label to the namespace that enables the Restricted profile.** ✅ This is the correct answer. Kubernetes enforces the Restricted profile via the built-in PodSecurity admission controller when the namespace is labeled with `pod-security.kubernetes.io/enforce: restricted`, as documented in official Kubernetes Pod Security Standards.

### 01 - KCNA Practice Exam 1 · Question 42
## Question 42

> [!question] Q42 · Container Orchestration / K8s Security
> A healthcare application requires Kubernetes Pods to run only on nodes tagged with `data-classification: confidential` to meet regulatory requirements. Which configuration ensures strict adherence to this policy?
>
> - [ ] A. Use a nodeSelector with the label `data-classification: confidential` in the Pod template
> - [ ] B. Set explicit resource requests and limits for CPU and memory in the Pod specification
> - [ ] C. Define Pod affinity rules to co-locate with existing Pods handling confidential data
> - [ ] D. Apply a PodDisruptionBudget to minimize disruptions on nodes with confidential data

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Node Selection and Node Affinity]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Use a nodeSelector with the label `data-classification: confidential` in the Pod template**
>
> - **A. Use a nodeSelector with the label `data-classification: confidential` in the Pod template** ✅ This is the correct answer. nodeSelector is a Kubernetes feature that enforces Pod scheduling exclusively on nodes with the specified label, providing strict adherence to node selection policies based on labels.
> - **B. Set explicit resource requests and limits for CPU and memory in the Pod specification** ❌ The correct answer is 'Use a nodeSelector with the label `data-classification: confidential` in the Pod template'. This option is incorrect because resource requests and limits manage compute resource allocation and scheduling based on availability, but they do not restrict Pod placement to nodes with specific labels.
> - **C. Define Pod affinity rules to co-locate with existing Pods handling confidential data** ❌ The correct answer is 'Use a nodeSelector with the label `data-classification: confidential` in the Pod template'. This option is incorrect because Pod affinity rules prioritize co-location with other Pods for locality, not enforcing node labels, and may allow scheduling on unlabeled nodes if affinity conditions are not strictly defined or met.
> - **D. Apply a PodDisruptionBudget to minimize disruptions on nodes with confidential data** ❌ The correct answer is 'Use a nodeSelector with the label `data-classification: confidential` in the Pod template'. This option is incorrect because a PodDisruptionBudget ensures availability during voluntary disruptions but does not control initial Pod scheduling or enforce node label-based restrictions.

### 01 - KCNA Practice Exam 1 · Question 44
## Question 44

> [!question] Q44 · Container Orchestration / K8s Security
> As Kubernetes has evolved, which API standardizes the configuration of L4 and L7 traffic management, including load balancing and TLS, while allowing for vendor-specific implementations?
>
> - [ ] A. Gateway API
> - [ ] B. NetworkPolicy
> - [ ] C. Service
> - [ ] D. Container Network Interface (CNI)

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Gateway API]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Gateway API**
>
> - **A. Gateway API** ✅ This is the correct answer. The Gateway API is a Kubernetes SIG-Network project that provides a standardized, extensible API for L4 and L7 traffic management (including load balancing, TLS termination, and routing), designed to support vendor-specific implementations through custom resources and controllers.
> - **B. NetworkPolicy** ❌ The correct answer is `Gateway API`. This option is incorrect because NetworkPolicy defines firewall rules for pod communication at L3/L4 and does not handle L7 traffic management, load balancing, or TLS configuration.
> - **C. Service** ❌ The correct answer is `Gateway API`. This option is incorrect because the Service API provides basic L4 load balancing but lacks native support for L7 features (e.g., HTTP routing) and TLS management, and is not designed for vendor-specific extensibility in traffic routing.
> - **D. Container Network Interface (CNI)** ❌ The correct answer is `Gateway API`. This option is incorrect because CNI is a plugin-based standard for configuring pod network interfaces and IP addressing, not an API for traffic management, load balancing, or TLS configuration at L4/L7.

### 01 - KCNA Practice Exam 1 · Question 63
## Question 63

> [!question] Q63 · Container Orchestration / K8s Security
> In Kubernetes, which authorization mode is known for offering detailed control over what specific actions can be performed on different resources within the cluster?
>
> - [ ] A. Role-Based Access Control (RBAC)
> - [ ] B. Attribute-Based Access Control (ABAC)
> - [ ] C. Node Authorization (Node)
> - [ ] D. Webhook Mode Authorization (Webhook)

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes RBAC]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Role-Based Access Control (RBAC)**
>
> - **A. Role-Based Access Control (RBAC)** ✅ This is the correct answer. Role-Based Access Control (RBAC) is a mode of authorization in Kubernetes that offers detailed control over what specific actions can be performed on different resources within the cluster. RBAC allows administrators to define roles that specify which actions can be taken on which resources, and then bind those roles to users or service accounts.
> - **B. Attribute-Based Access Control (ABAC)** ❌ The correct answer is `Role-Based Access Control (RBAC)`. This option is incorrect because Attribute-Based Access Control (ABAC) is a different authorization mode in Kubernetes. ABAC uses attributes associated with the user making the request, such as group membership or organizational role, to determine whether access should be granted.
> - **C. Node Authorization (Node)** ❌ The correct answer is `Role-Based Access Control (RBAC)`. This option is incorrect because Node Authorization (Node) is an authorization mode that specifically controls what actions can be taken on nodes within a cluster. While it does offer some control over node-related resources, it does not provide the same level of detailed control as RBAC.
> - **D. Webhook Mode Authorization (Webhook)** ❌ The correct answer is `Role-Based Access Control (RBAC)`. This option is incorrect because Webhook Mode Authorization (Webhook) is an authorization mode that uses an external webhook service to make authorization decisions. While it can be used to implement custom authorization logic, it does not provide the same level of built-in control as RBAC.

### 02 - KCNA Practice Exam 2 · Question 20
## Question 20

> [!question] Q20 · Container Orchestration / K8s Security
> Which statement best characterizes a JWT (JSON Web Token)?
>
> - [ ] A. A configuration file describing Kubernetes deployments
> - [ ] B. A cryptographically signed token that carries user identity claims
> - [ ] C. A file that stores system logs from Kubernetes components
> - [ ] D. A manifest describing the contents of a container image

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[OpenID Connect (OIDC)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A cryptographically signed token that carries user identity claims**
>
> - **A. A configuration file describing Kubernetes deployments** ❌ The correct answer is `A cryptographically signed token that carries user identity claims`. Kubernetes YAML files define resources, not tokens.
> - **B. A cryptographically signed token that carries user identity claims** ✅ This is the correct answer. JWTs are compact, URL-safe tokens commonly used in OIDC to transmit identity claims securely.
> - **C. A file that stores system logs from Kubernetes components** ❌ The correct answer is `A cryptographically signed token that carries user identity claims`. Logs record system activity but are not related to JWTs.
> - **D. A manifest describing the contents of a container image** ❌ The correct answer is `A cryptographically signed token that carries user identity claims`. Container image manifests describe image metadata, not user claims.

### 02 - KCNA Practice Exam 2 · Question 22
## Question 22

> [!question] Q22 · Container Orchestration / K8s Security
> OpenID Connect (OIDC) is an authentication layer built on top of which protocol?
>
> - [ ] A. SSH
> - [ ] B. OAuth 2.0
> - [ ] C. SAML
> - [ ] D. Kerberos

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[OpenID Connect (OIDC)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. OAuth 2.0**
>
> - **A. SSH** ❌ The correct answer is `OAuth 2.0`. SSH is a protocol for secure remote login, unrelated to OIDC.
> - **B. OAuth 2.0** ✅ This is the correct answer. OIDC extends the OAuth 2.0 framework by adding authentication and user identity features.
> - **C. SAML** ❌ The correct answer is `OAuth 2.0`. SAML is a separate identity protocol that uses XML, not JSON-based tokens.
> - **D. Kerberos** ❌ The correct answer is `OAuth 2.0`. Kerberos is a ticket-based authentication protocol, not the foundation of OIDC.

### 02 - KCNA Practice Exam 2 · Question 24
## Question 24

> [!question] Q24 · Container Orchestration / K8s Security
> In the context of Kubernetes, what is the primary use of the Open Policy Agent (OPA)?
>
> - [ ] A. For load balancing and traffic management
> - [ ] B. For validating and enforcing policies and requests
> - [ ] C. For monitoring and logging container performance
> - [ ] D. For managing persistent storage and volumes

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Open Policy Agent (OPA)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. For validating and enforcing policies and requests**
>
> - **A. For load balancing and traffic management** ❌ The correct answer is `For validating and enforcing policies and requests`. This option is incorrect because Open Policy Agent (OPA) is not primarily used for load balancing and traffic management in Kubernetes. Load balancing and traffic management are typically handled by other components such as Ingress Controllers or Service Meshes.
> - **B. For validating and enforcing policies and requests** ✅ This is the correct answer. The primary use of Open Policy Agent (OPA) in Kubernetes is to validate and enforce policies and requests. OPA acts as a policy engine that allows administrators to define and enforce custom policies across their cluster, ensuring that only authorized requests are allowed to proceed.
> - **C. For monitoring and logging container performance** ❌ The correct answer is `For validating and enforcing policies and requests`. This option is incorrect because Open Policy Agent (OPA) is not primarily used for monitoring and logging container performance in Kubernetes. Monitoring and logging are typically handled by other components such as Prometheus, Grafana, or Fluentd.
> - **D. For managing persistent storage and volumes** ❌ The correct answer is `For validating and enforcing policies and requests`. This option is incorrect because Open Policy Agent (OPA) is not primarily used for managing persistent storage and volumes in Kubernetes. Persistent storage and volume management are typically handled by other components such as StatefulSets or Persistent Volume Claims.

### 02 - KCNA Practice Exam 2 · Question 44
## Question 44

> [!question] Q44 · Container Orchestration / K8s Security
> What is the primary characteristic of the Baseline Pod Security Standard in Kubernetes?
>
> - [ ] A. The most stringent policy that disallows privilege escalation and enforces non-root operation
> - [ ] B. A lenient policy that allows all capabilities but isolates host namespaces
> - [ ] C. The most relaxed policy that enables unrestricted privileges and host access
> - [ ] D. An intermediate approach that mitigates known privilege escalations while facilitating typical workloads

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: D. An intermediate approach that mitigates known privilege escalations while facilitating typical workloads**
>
> - **A. The most stringent policy that disallows privilege escalation and enforces non-root operation** ❌ The correct answer is 'An intermediate approach that mitigates known privilege escalations while facilitating typical workloads'. This option is incorrect because it describes the Restricted Pod Security Standard, which is the most stringent level, enforcing non-root operation and disallowing privilege escalation, whereas Baseline is less restrictive and does not enforce non-root by default.
> - **B. A lenient policy that allows all capabilities but isolates host namespaces** ❌ The correct answer is 'An intermediate approach that mitigates known privilege escalations while facilitating typical workloads'. This option is incorrect because Baseline does not allow all capabilities; it restricts behaviors like host namespace sharing to prevent risks, but it is not lenient and is distinct from the Privileged standard which permits broader access.
> - **C. The most relaxed policy that enables unrestricted privileges and host access** ❌ The correct answer is 'An intermediate approach that mitigates known privilege escalations while facilitating typical workloads'. This option is incorrect because it describes the Privileged Pod Security Standard, which allows unrestricted privileges, whereas Baseline imposes restrictions to mitigate common vulnerabilities like privilege escalation.
> - **D. An intermediate approach that mitigates known privilege escalations while facilitating typical workloads** ✅ This is the correct answer. According to Kubernetes documentation, the Baseline Pod Security Standard is an intermediate level that prevents known privilege escalations and other common security risks while allowing typical application workloads to run with minimal constraints, balancing security and compatibility.

### 02 - KCNA Practice Exam 2 · Question 46
## Question 46

> [!question] Q46 · Container Orchestration / K8s Security
> Kubernetes Security Profiles, such as PodSecurityPolicies (PSP) and Kyverno, are essential for enforcing security standards in a Kubernetes environment. Which of the following best describes the primary function of these Kubernetes Security Profiles?
>
> - [ ] A. Orchestrating container deployment and scaling at the cluster level
> - [ ] B. Defining and enforcing security settings at the pod level
> - [ ] C. Managing node-level security configurations
> - [ ] D. Automating the deployment and management of network policies

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Defining and enforcing security settings at the pod level**
>
> - **A. Orchestrating container deployment and scaling at the cluster level** ❌ The correct answer is `Defining and enforcing security settings at the pod level`. This option is incorrect because orchestrating deployment and scaling is managed by Kubernetes controllers like Deployments or ReplicaSets, not by security profiles such as PSP or Kyverno.
> - **B. Defining and enforcing security settings at the pod level** ✅ This is the correct answer. Kubernetes Security Profiles like PodSecurityPolicies (PSP) and Kyverno are specifically designed to define and enforce security policies, such as restricting privileged access or enforcing read-only root filesystems, at the pod level to ensure compliance with security standards.
> - **C. Managing node-level security configurations** ❌ The correct answer is `Defining and enforcing security settings at the pod level`. This option is incorrect because node-level security configurations are handled by the kubelet, node operating system settings, or tools like kube-bench, not by pod-focused security profiles like PSP or Kyverno.
> - **D. Automating the deployment and management of network policies** ❌ The correct answer is `Defining and enforcing security settings at the pod level`. This option is incorrect because network policies are managed through Kubernetes NetworkPolicy resources, and while Kyverno can assist with policy automation, the primary function of security profiles like PSP and Kyverno is enforcing pod-level security settings, not specifically network policies.

### 02 - KCNA Practice Exam 2 · Question 48
## Question 48

> [!question] Q48 · Container Orchestration / K8s Security
> For a Kubernetes cluster hosting independent HTTP services needing centralized access, path-specific routing, and shared TLS termination, which resource manages these requirements?
>
> - [ ] A. ClusterIP Service
> - [ ] B. Ingress
> - [ ] C. NodePort Service
> - [ ] D. Service Mesh (e.g., Istio)

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Ingress]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Ingress**
>
> - **A. ClusterIP Service** ❌ The correct answer is `Ingress`. This option is incorrect because ClusterIP Service only provides internal cluster communication and does not support external access, path-based routing, or TLS termination.
> - **B. Ingress** ✅ This is the correct answer. Ingress is a Kubernetes resource specifically designed to provide centralized access, path-based routing, and shared TLS termination for HTTP/HTTPS services, as documented in Kubernetes official resources.
> - **C. NodePort Service** ❌ The correct answer is `Ingress`. This option is incorrect because NodePort Service exposes services on node-level ports but lacks path-based routing capabilities and shared TLS termination features.
> - **D. Service Mesh (e.g., Istio)** ❌ The correct answer is `Ingress`. This option is incorrect because while service meshes like Istio offer advanced routing and TLS, they are not built-in Kubernetes resources and introduce additional complexity beyond the core requirements specified.

### 02 - KCNA Practice Exam 2 · Question 50
## Question 50

> [!question] Q50 · Container Orchestration / K8s Security
> To securely store a TLS certificate and private key as a Kubernetes secret of type `tls`, which kubectl command should be used?
>
> - [ ] A. `kubectl create secret tls my-tls --cert=server.crt --key=server.key`
> - [ ] B. `kubectl create tls-secret my-tls --certificate=server.crt --private-key=server.key`
> - [ ] C. `kubectl create secret generic my-tls --tls-cert=server.crt --tls-key=server.key`
> - [ ] D. `kubectl create secret tls my-tls --file=server.crt --file=server.key`

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl create secret tls my-tls --cert=server.crt --key=server.key`**
>
> - **A. `kubectl create secret tls my-tls --cert=server.crt --key=server.key`** ✅ This is the correct answer. The `kubectl create secret tls` command is explicitly designed for TLS secrets, and the `--cert` and `--key` flags correctly specify the certificate and private key files as documented in Kubernetes official documentation.
> - **B. `kubectl create tls-secret my-tls --certificate=server.crt --private-key=server.key`** ❌ The correct answer is `kubectl create secret tls my-tls --cert=server.crt --key=server.key`. This option is incorrect because `kubectl create tls-secret` is not a valid command; the correct command structure uses `secret tls` as the resource type.
> - **C. `kubectl create secret generic my-tls --tls-cert=server.crt --tls-key=server.key`** ❌ The correct answer is `kubectl create secret tls my-tls --cert=server.crt --key=server.key`. This option is incorrect because `kubectl create secret generic` creates generic secrets, not TLS-type secrets, and the flags `--tls-cert`/`--tls-key` are invalid; TLS secrets require the dedicated `secret tls` command.
> - **D. `kubectl create secret tls my-tls --file=server.crt --file=server.key`** ❌ The correct answer is `kubectl create secret tls my-tls --cert=server.crt --key=server.key`. This option is incorrect because the `--file` flag is not used for TLS secrets; the command requires explicit `--cert` and `--key` flags to map files to the correct secret fields.

### 02 - KCNA Practice Exam 2 · Question 63
## Question 63

> [!question] Q63 · Container Orchestration / K8s Security
> In Kubernetes RBAC, how do Role and ClusterRole differ when you are granting permissions to namespaced resources such as Pods or Secrets?
>
> - [ ] A. A Role and a ClusterRole are identical for namespaced resources; only their names differ
> - [ ] B. A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings
> - [ ] C. A Role can only reference cluster-scoped resources, while a ClusterRole can only reference namespaced resources
> - [ ] D. A Role is for users and a ClusterRole is for service accounts

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes RBAC]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings**
>
> - **A. A Role and a ClusterRole are identical for namespaced resources; only their names differ** ❌ The correct answer is 'A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings'. This option is incorrect because Roles are scoped to a specific namespace and can only grant permissions within that namespace, while ClusterRoles are cluster-scoped and can define permissions for namespaced resources that are reusable across namespaces.
> - **B. A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings** ✅ This is the correct answer. According to Kubernetes RBAC documentation, a Role is namespaced and grants permissions only within a single namespace, whereas a ClusterRole is cluster-scoped and can be bound using RoleBindings in multiple namespaces to grant permissions for namespaced resources like Pods or Secrets across those namespaces.
> - **C. A Role can only reference cluster-scoped resources, while a ClusterRole can only reference namespaced resources** ❌ The correct answer is 'A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings'. This option is incorrect because Roles are designed for namespaced resources within a single namespace and cannot reference cluster-scoped resources, while ClusterRoles can reference both namespaced and cluster-scoped resources.
> - **D. A Role is for users and a ClusterRole is for service accounts** ❌ The correct answer is 'A Role is scoped to a single namespace, while a ClusterRole is cluster-scoped and can be reused across multiple namespaces via RoleBindings'. This option is incorrect because both Roles and ClusterRoles can be bound to users, groups, or service accounts via bindings; the difference lies in their scope, not the type of subject they are intended for.

### 03 - KCNA Practice Exam 3 · Question 10
## Question 10

> [!question] Q10 · Container Orchestration / K8s Security
> When managing authentication credentials in a Kubernetes cluster, which command initializes a dedicated object for securing this data?
>
> - [ ] A. `kubectl create configmap`
> - [ ] B. `kubectl create secret`
> - [ ] C. `kubectl create serviceaccount`
> - [ ] D. `kubectl create token`

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: B. `kubectl create secret`**
>
> - **A. `kubectl create configmap`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because ConfigMap is designed for storing non-sensitive configuration data in plain text and does not provide security mechanisms for authentication credentials.
> - **B. `kubectl create secret`** ✅ This is the correct answer. The `kubectl create secret` command initializes a Secret object, which is a dedicated Kubernetes resource specifically intended for storing and securing sensitive data like authentication credentials, such as passwords and tokens.
> - **C. `kubectl create serviceaccount`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because ServiceAccount creates an identity for pod processes but does not directly initialize an object for securing credential data; it may reference Secrets that contain tokens.
> - **D. `kubectl create token`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because `kubectl create token` generates a service account token for authentication but does not initialize a dedicated Kubernetes object; it typically produces ephemeral tokens rather than a persistent resource for securing data.

### 03 - KCNA Practice Exam 3 · Question 12
## Question 12

> [!question] Q12 · Container Orchestration / K8s Security
> In the context of Cloud Native Security, what is the correct order for the 4C's framework?
>
> - [ ] A. Cloud, Clusters, Containers, Code
> - [ ] B. Code, Containers, Clusters, Cloud
> - [ ] C. Clusters, Cloud, Containers, Code
> - [ ] D. Code, Clusters, Containers, Cloud

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Cloud Native Security 4C's Framework]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Cloud, Clusters, Containers, Code**
>
> - **A. Cloud, Clusters, Containers, Code** ✅ This is the correct answer. The 4C's framework in Cloud Native Security refers to a hierarchical structure that starts from the broadest scope and narrows down to the most specific one. It begins with `Cloud`, which represents the overall cloud infrastructure, followed by `Clusters`, which are groups of machines within the cloud. Next is `Containers`, which run on top of the clusters, and finally `Code`, which refers to the application code running inside the containers.
> - **B. Code, Containers, Clusters, Cloud** ❌ The correct answer is `Cloud, Clusters, Containers, Code`. This option is incorrect because it starts with `Code` instead of `Cloud`, reversing the hierarchical structure. Starting from the most specific element (code) would not provide a comprehensive security framework for cloud native applications.
> - **C. Clusters, Cloud, Containers, Code** ❌ The correct answer is `Cloud, Clusters, Containers, Code`. This option is incorrect because it places `Clusters` before `Cloud`, which does not make sense in the context of cloud computing. Cloud infrastructure encompasses multiple clusters, so starting with clusters instead of cloud would be a narrow and incomplete approach to security.
> - **D. Code, Clusters, Containers, Cloud** ❌ The correct answer is `Cloud, Clusters, Containers, Code`. This option is incorrect because it places `Clusters` before `Containers`, which does not follow the logical order of cloud native architecture. Containers run on top of clusters, so starting with clusters instead of placing them after cloud would disrupt the hierarchical structure.

### 03 - KCNA Practice Exam 3 · Question 14
## Question 14

> [!question] Q14 · Container Orchestration / K8s Security
> Which open-source tool is specifically designed for assessing the security posture of Kubernetes clusters according to NSA and CISA guidelines?
>
> - [ ] A. Falco
> - [ ] B. KubeScape
> - [ ] C. Aqua Security
> - [ ] D. Sysdig Secure

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubescape Security Posture Assessment]]

> [!success]- Answer & Explanation
> **Correct Answer: B. KubeScape**
>
> - **A. Falco** ❌ The correct answer is `KubeScape`. This option is incorrect because Falco is a cloud-native runtime security tool that detects and responds to threats in real-time, but it's not specifically designed for assessing the security posture of Kubernetes clusters according to NSA and CISA guidelines. While Falco can be used to monitor and secure Kubernetes environments, its primary focus is on detecting anomalies and intrusions at runtime.
> - **B. KubeScape** ✅ This is the correct answer. KubeScape is an open-source tool that is specifically designed to assess the security posture of Kubernetes clusters based on guidelines from the National Security Agency (NSA) and Cybersecurity and Infrastructure Security Agency (CISA). It provides a comprehensive risk assessment and identifies potential vulnerabilities in the cluster configuration.
> - **C. Aqua Security** ❌ The correct answer is `KubeScape`. This option is incorrect because Aqua Security is a commercial security platform that offers a range of features for securing cloud-native applications, including Kubernetes environments. While it does provide some compliance and vulnerability scanning capabilities, it's not an open-source tool specifically designed for assessing the security posture of Kubernetes clusters according to NSA and CISA guidelines.
> - **D. Sysdig Secure** ❌ The correct answer is `KubeScape`. This option is incorrect because Sysdig Secure is a commercial security platform that offers runtime security and monitoring capabilities for cloud-native applications, including Kubernetes environments. While it does provide some compliance and vulnerability scanning capabilities, it's not an open-source tool specifically designed for assessing the security posture of Kubernetes clusters according to NSA and CISA guidelines.

### 03 - KCNA Practice Exam 3 · Question 29
## Question 29

> [!question] Q29 · Container Orchestration / K8s Security
> When deploying a healthcare application on Kubernetes, which resource should host encrypted patient IDs to comply with HIPAA regulations?
>
> - [ ] A. PersistentVolume
> - [ ] B. Secret
> - [ ] C. ConfigMap
> - [ ] D. Label

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Secret**
>
> - **A. PersistentVolume** ❌ The correct answer is `Secret`. This option is incorrect because PersistentVolumes are designed for persistent storage of data like disk volumes, not for securely managing small sensitive items such as encrypted patient IDs, and they lack built-in encryption mechanisms for this purpose.
> - **B. Secret** ✅ This is the correct answer. Secrets are specifically designed to store sensitive information like encrypted patient IDs, and they support encryption at rest, access controls, and secure mounting in pods, which aligns with HIPAA requirements for protecting electronic protected health information (ePHI).
> - **C. ConfigMap** ❌ The correct answer is `Secret`. This option is incorrect because ConfigMaps are intended for non-sensitive configuration data, are stored in plain text by default, and do not provide encryption, making them non-compliant with HIPAA security rules for handling sensitive patient data.
> - **D. Label** ❌ The correct answer is `Secret`. This option is incorrect because labels are metadata used for object identification and selection, not for storing data values, and they are always visible in plain text, posing a significant security risk for HIPAA-protected information like patient IDs.

### 03 - KCNA Practice Exam 3 · Question 31
## Question 31

> [!question] Q31 · Container Orchestration / K8s Security
> In a Kubernetes cluster, Secrets are stored in etcd. What is the default transformation applied to the data of a data Secret before it is stored?
>
> - [ ] A. AES-256 encryption
> - [ ] B. Gzip compression
> - [ ] C. Base64 encoding
> - [ ] D. UTF-16 encoding

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Base64 encoding**
>
> - **A. AES-256 encryption** ❌ The correct answer is `Base64 encoding`. This option is incorrect because AES-256 encryption is not enabled by default; it requires explicit configuration for encryption at rest in etcd, which is an optional security feature.
> - **B. Gzip compression** ❌ The correct answer is `Base64 encoding`. This option is incorrect because gzip compression is not applied to Secrets by default in Kubernetes; base64 encoding is used for data representation without compression.
> - **C. Base64 encoding** ✅ This is the correct answer. Kubernetes stores Secrets in etcd with base64 encoding by default to safely represent binary data as ASCII text, ensuring compatibility with the key-value store and avoiding issues with special characters.
> - **D. UTF-16 encoding** ❌ The correct answer is `Base64 encoding`. This option is incorrect because UTF-16 encoding is not used; base64 encoding is the standard transformation for handling arbitrary binary data in Secrets, while UTF-16 is a character encoding not typically applied here.

### 03 - KCNA Practice Exam 3 · Question 33
## Question 33

> [!question] Q33 · Container Orchestration / K8s Security
> Which kubectl command is used to generate a new Kubernetes resource for storing confidential information?
>
> - [ ] A. `kubectl create configmap`
> - [ ] B. `kubectl create token`
> - [ ] C. `kubectl base64 secret`
> - [ ] D. `kubectl create secret`

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: D. `kubectl create secret`**
>
> - **A. `kubectl create configmap`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because ConfigMaps store non-confidential configuration data, not confidential information like passwords or tokens.
> - **B. `kubectl create token`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because `kubectl create token` generates temporary service account tokens and does not create a persistent Secret resource for storing confidential data.
> - **C. `kubectl base64 secret`** ❌ The correct answer is `kubectl create secret`. This option is incorrect because `kubectl base64 secret` is not a valid kubectl command. Secrets require base64 encoding for data fields, but the command to create them is `kubectl create secret`.
> - **D. `kubectl create secret`** ✅ This is the correct answer. The `kubectl create secret` command is used to generate Secrets, which are Kubernetes resources specifically designed for storing confidential information like passwords, API keys, and certificates.

### 03 - KCNA Practice Exam 3 · Question 47
## Question 47

> [!question] Q47 · Container Orchestration / K8s Security
> In the context of Kubernetes Pod Security Standards, which sequence progresses from the lowest to highest security enforcement?
>
> - [ ] A. Privileged, Baseline, Restricted
> - [ ] B. Restricted, Privileged, Baseline
> - [ ] C. Baseline, Restricted, Privileged
> - [ ] D. Restricted, Baseline, Privileged

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Privileged, Baseline, Restricted**
>
> - **A. Privileged, Baseline, Restricted** ✅ This is the correct answer. Kubernetes Pod Security Standards define Privileged as the least restrictive level with no enforced security controls, Baseline as an intermediate level that prevents known privilege escalations, and Restricted as the most restrictive level enforcing best practices, so this sequence progresses from lowest to highest security enforcement as per official Kubernetes documentation.
> - **B. Restricted, Privileged, Baseline** ❌ The correct answer is `Privileged, Baseline, Restricted`. This option is incorrect because it starts with Restricted, which is the highest security level, and ends with Baseline, which is intermediate, failing to represent a progression from low to high security as defined in Kubernetes Pod Security Standards.
> - **C. Baseline, Restricted, Privileged** ❌ The correct answer is `Privileged, Baseline, Restricted`. This option is incorrect because it begins with Baseline, which is not the lowest security level (Privileged is lower), and ends with Privileged, the lowest level, so it does not order the levels from low to high security enforcement according to Kubernetes documentation.
> - **D. Restricted, Baseline, Privileged** ❌ The correct answer is `Privileged, Baseline, Restricted`. This option is incorrect because it starts with Restricted, the highest security level, and ends with Privileged, the lowest, which reverses the intended progression from low to high security enforcement in Kubernetes Pod Security Standards.

### 03 - KCNA Practice Exam 3 · Question 49
## Question 49

> [!question] Q49 · Container Orchestration / K8s Security
> In Kubernetes security, what differentiates Security Contexts from Security Policies (Like PodSecurityPolicies or Kyverno) in terms of their scope and focus?
>
> - [ ] A. Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level.
> - [ ] B. Security Policies are designed for individual containers, whereas Security Contexts apply to entire pods.
> - [ ] C. Security Contexts provide more fine-grained control over network policies compared to Security Policies.
> - [ ] D. Security Policies primarily focus on container resource limits, while Security Contexts handle pod-level access control.

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Security Context]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level.**
>
> - **A. Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level.** ✅ This is the correct answer. 'Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level'. This distinction highlights the different scopes and focuses between these two Kubernetes security mechanisms. Security Contexts are utilized to define specific security attributes for containers or pods during their execution, directly influencing how they run within a node. On the other hand, Security Policies (such as PodSecurityPolicies or Kyverno) operate at a higher level, defining rules that govern what is allowed in terms of pod creation and behaviour across the cluster, thereby enforcing security standards at the control plane level rather than individual container runtime settings. The incorrect options misinterpret these distinctions by either confusing the levels at which each operates or inaccurately describing their primary functions.
> - **B. Security Policies are designed for individual containers, whereas Security Contexts apply to entire pods.** ❌ The correct answer is 'Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level'. This distinction highlights the different scopes and focuses between these two Kubernetes security mechanisms. Security Contexts are utilized to define specific security attributes for containers or pods during their execution, directly influencing how they run within a node. On the other hand, Security Policies (such as PodSecurityPolicies or Kyverno) operate at a higher level, defining rules that govern what is allowed in terms of pod creation and behaviour across the cluster, thereby enforcing security standards at the control plane level rather than individual container runtime settings. The incorrect options misinterpret these distinctions by either confusing the levels at which each operates or inaccurately describing their primary functions.
> - **C. Security Contexts provide more fine-grained control over network policies compared to Security Policies.** ❌ The correct answer is 'Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level'. This distinction highlights the different scopes and focuses between these two Kubernetes security mechanisms. Security Contexts are utilized to define specific security attributes for containers or pods during their execution, directly influencing how they run within a node. On the other hand, Security Policies (such as PodSecurityPolicies or Kyverno) operate at a higher level, defining rules that govern what is allowed in terms of pod creation and behaviour across the cluster, thereby enforcing security standards at the control plane level rather than individual container runtime settings. The incorrect options misinterpret these distinctions by either confusing the levels at which each operates or inaccurately describing their primary functions.
> - **D. Security Policies primarily focus on container resource limits, while Security Contexts handle pod-level access control.** ❌ The correct answer is 'Security Contexts operate at the container runtime level, while Security Policies work at the cluster control plane level'. This distinction highlights the different scopes and focuses between these two Kubernetes security mechanisms. Security Contexts are utilized to define specific security attributes for containers or pods during their execution, directly influencing how they run within a node. On the other hand, Security Policies (such as PodSecurityPolicies or Kyverno) operate at a higher level, defining rules that govern what is allowed in terms of pod creation and behaviour across the cluster, thereby enforcing security standards at the control plane level rather than individual container runtime settings. The incorrect options misinterpret these distinctions by either confusing the levels at which each operates or inaccurately describing their primary functions.

### 03 - KCNA Practice Exam 3 · Question 61
## Question 61

> [!question] Q61 · Container Orchestration / K8s Security
> Within a Kubernetes cluster, which RBAC mechanism is specifically designed to link a set of permissions (defined in a Role) to a particular subject (like a service account) in a single namespace?
>
> - [ ] A. RoleBinding
> - [ ] B. ClusterRoleBinding
> - [ ] C. PodSecurityPolicy
> - [ ] D. ResourceQuota

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes RBAC]]

> [!success]- Answer & Explanation
> **Correct Answer: A. RoleBinding**
>
> - **A. RoleBinding** ✅ This is the correct answer. A RoleBinding grants the permissions defined in a Role to a specific subject (user, group, or service account) within a single namespace. It is the standard RBAC mechanism for linking namespace-scoped permissions to subjects, as documented in the Kubernetes RBAC documentation.
> - **B. ClusterRoleBinding** ❌ The correct answer is 'RoleBinding'. This option is incorrect because a ClusterRoleBinding grants permissions cluster-wide, not within a single namespace. It binds a ClusterRole to subjects across all namespaces, which exceeds the namespace-scoped requirement described in the question.
> - **C. PodSecurityPolicy** ❌ The correct answer is 'RoleBinding'. This option is incorrect because PodSecurityPolicy is used to control security-related aspects of pod specifications, such as restricting privileged containers or host networking. It is not part of RBAC and does not link permissions to subjects.
> - **D. ResourceQuota** ❌ The correct answer is 'RoleBinding'. This option is incorrect because ResourceQuota sets aggregate resource consumption limits within a namespace, such as CPU, memory, or object counts. It is a resource management mechanism, not an RBAC mechanism for granting permissions to subjects.

### 04 - KCNA Practice Exam 4 · Question 11
## Question 11

> [!question] Q11 · Container Orchestration / K8s Security
> When a Pod is created in Kubernetes without specifying a Service Account, which default Service Account is used?
>
> - [ ] A. root
> - [ ] B. kube-admin
> - [ ] C. default
> - [ ] D. system

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes ServiceAccounts]]

> [!success]- Answer & Explanation
> **Correct Answer: C. default**
>
> - **A. root** ❌ The correct answer is `default`. This option is incorrect because `root` is not a valid Service Account in Kubernetes. In fact, using the root user or group is generally discouraged in containerized environments like Kubernetes.
> - **B. kube-admin** ❌ The correct answer is `default`. This option is incorrect because `kube-admin` is not a default Service Account in Kubernetes. While there may be a ClusterRoleBinding that grants admin privileges to a ServiceAccount named "kube-admin", this is not the default ServiceAccount used when none is specified.
> - **C. default** ✅ This is the correct answer. When a Pod is created in Kubernetes without specifying a Service Account, the `default` Service Account is used by default. This Service Account is automatically created and managed by the Kubernetes system, and it provides a basic set of credentials that can be used to authenticate with the API server.
> - **D. system** ❌ The correct answer is `default`. This option is incorrect because `system` is not a valid default Service Account in Kubernetes. While there may be other ServiceAccounts named "system" or similar, this is not the default one used when none is specified.

### 04 - KCNA Practice Exam 4 · Question 13
## Question 13

> [!question] Q13 · Container Orchestration / K8s Security
> When a pod-based application requires secure Kubernetes API access independent of user credentials, which method aligns with cluster security best practices?
>
> - [ ] A. Embed a static API token in a ConfigMap for the application to use.
> - [ ] B. Mount a pre-configured kubeconfig file with limited permissions as a volume.
> - [ ] C. Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role.
> - [ ] D. Modify the default service account's RBAC policies to grant broader access.

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes ServiceAccounts]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role.**
>
> - **A. Embed a static API token in a ConfigMap for the application to use.** ❌ The correct answer is 'Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role'. This option is incorrect because embedding a static API token in a ConfigMap is a security anti-pattern; ConfigMaps are not encrypted, tokens cannot be automatically rotated, and this approach bypasses Kubernetes' built-in identity and access management mechanisms.
> - **B. Mount a pre-configured kubeconfig file with limited permissions as a volume.** ❌ The correct answer is 'Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role'. This option is incorrect because mounting a kubeconfig file introduces manual credential management, making rotation and auditing difficult. Kubernetes natively provides ServiceAccount tokens that are automatically mounted and managed by the cluster, eliminating the need for external credential files.
> - **C. Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role.** ✅ This is the correct answer. Creating a dedicated ServiceAccount and binding it to a Role with only the required permissions follows the principle of least privilege. Kubernetes automatically mounts the ServiceAccount token into the pod, providing secure, auditable API access without hardcoded credentials or manual configuration.
> - **D. Modify the default service account's RBAC policies to grant broader access.** ❌ The correct answer is 'Associate a custom ServiceAccount with the pod and bind it to a least-privilege Role'. This option is incorrect because modifying the default service account affects all pods in the namespace that do not specify a custom ServiceAccount, violating the principle of least privilege and creating an unnecessarily broad attack surface.

### 04 - KCNA Practice Exam 4 · Question 15
## Question 15

> [!question] Q15 · Container Orchestration / K8s Security
> What is the main function of OpenID Connect (OIDC) when integrated with Kubernetes?
>
> - [ ] A. To handle encryption of secrets within etcd
> - [ ] B. To determine which nodes should run specific pods
> - [ ] C. To authenticate cluster users using an external identity provider
> - [ ] D. To configure container runtime environments

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[OpenID Connect (OIDC)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. To authenticate cluster users using an external identity provider**
>
> - **A. To handle encryption of secrets within etcd** ❌ The correct answer is `To authenticate cluster users using an external identity provider`. Encryption of secrets is managed by Kubernetes encryption providers, not OIDC.
> - **B. To determine which nodes should run specific pods** ❌ The correct answer is `To authenticate cluster users using an external identity provider`. Pod placement is handled by the Kubernetes scheduler, not OIDC.
> - **C. To authenticate cluster users using an external identity provider** ✅ This is the correct answer. OIDC enables Kubernetes to authenticate users via external identity providers (e.g., Google, Azure AD, Okta), allowing secure access to the cluster.
> - **D. To configure container runtime environments** ❌ The correct answer is `To authenticate cluster users using an external identity provider`. Runtime configuration is handled by the container runtime (e.g., containerd, CRI-O), not OIDC.

### 04 - KCNA Practice Exam 4 · Question 43
## Question 43

> [!question] Q43 · Container Orchestration / K8s Security
> To enforce the Baseline security profile for pods in the `production` namespace using Kubernetes built-in controls, what should a cluster administrator do?
>
> - [ ] A. Create a ValidatingWebhookConfiguration that checks for baseline compliance.
> - [ ] B. Label the namespace to enable the Pod Security Admission controller with the Baseline profile.
> - [ ] C. Deploy a DaemonSet that runs security scans on each node.
> - [ ] D. Apply a SecurityContextConstraint to the namespace.

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Label the namespace to enable the Pod Security Admission controller with the Baseline profile.**
>
> - **A. Create a ValidatingWebhookConfiguration that checks for baseline compliance.** ❌ The correct answer is 'Label the namespace to enable the Pod Security Admission controller with the Baseline profile'. This option is incorrect because ValidatingWebhookConfiguration requires custom code and external webhooks, while Kubernetes provides a built-in Pod Security Admission controller for this purpose without additional components.
> - **B. Label the namespace to enable the Pod Security Admission controller with the Baseline profile.** ✅ This is the correct answer. Kubernetes' built-in Pod Security Admission controller enforces the Baseline profile when the namespace is labeled with `pod-security.kubernetes.io/enforce: baseline`, as documented in official Kubernetes Pod Security Admission documentation.
> - **C. Deploy a DaemonSet that runs security scans on each node.** ❌ The correct answer is 'Label the namespace to enable the Pod Security Admission controller with the Baseline profile'. This option is incorrect because DaemonSets perform runtime node-level scans and are not a built-in admission controller for enforcing pod security standards during resource creation.
> - **D. Apply a SecurityContextConstraint to the namespace.** ❌ The correct answer is 'Label the namespace to enable the Pod Security Admission controller with the Baseline profile'. This option is incorrect because SecurityContextConstraints are specific to Red Hat OpenShift and not part of built-in Kubernetes controls, as confirmed by Kubernetes and OpenShift documentation.

### 04 - KCNA Practice Exam 4 · Question 45
## Question 45

> [!question] Q45 · Container Orchestration / K8s Security
> Which description best captures the defining features of the Baseline Pod Security Standard in Kubernetes?
>
> - [ ] A. The most lenient policy allowing unrestricted privileges and host system access
> - [ ] B. The strictest policy prohibiting privilege escalation and requiring non-root execution
> - [ ] C. A balanced approach that blocks known privilege escalations while accommodating common workloads
> - [ ] D. An unrestricted policy allowing all capabilities while isolating host namespaces

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: C. A balanced approach that blocks known privilege escalations while accommodating common workloads**
>
> - **A. The most lenient policy allowing unrestricted privileges and host system access** ❌ The correct answer is 'A balanced approach that blocks known privilege escalations while accommodating common workloads'. This option is incorrect because it describes the Privileged policy, which is the most lenient and allows full access, whereas Baseline imposes restrictions to prevent common security risks.
> - **B. The strictest policy prohibiting privilege escalation and requiring non-root execution** ❌ The correct answer is 'A balanced approach that blocks known privilege escalations while accommodating common workloads'. This option is incorrect because it describes the Restricted policy, which is the strictest level and enforces prohibitions like non-root execution, while Baseline is less restrictive and allows some privileges for compatibility.
> - **C. A balanced approach that blocks known privilege escalations while accommodating common workloads** ✅ This is the correct answer. The Baseline Pod Security Standard is defined as a moderate level that prevents known privilege escalations (e.g., disallowing privilege escalation) but permits common workloads to ensure broad applicability, as documented in Kubernetes official standards.
> - **D. An unrestricted policy allowing all capabilities while isolating host namespaces** ❌ The correct answer is 'A balanced approach that blocks known privilege escalations while accommodating common workloads'. This option is incorrect because Baseline restricts host namespace access and certain capabilities, and an unrestricted policy aligns with Privileged, not Baseline, which has specific limitations.

### 04 - KCNA Practice Exam 4 · Question 47
## Question 47

> [!question] Q47 · Container Orchestration / K8s Security
> As part of enhancing security for a Kubernetes-based application, a developer is reviewing how sensitive data from Secrets is prepared for storage in etcd. Which encoding method does Kubernetes apply to this data by default?
>
> - [ ] A. Base64
> - [ ] B. RSA
> - [ ] C. ETCD-KV
> - [ ] D. SHA256

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Base64**
>
> - **A. Base64** ✅ This is the correct answer. Kubernetes encodes Secret data in base64 by default before storing it in etcd, as documented in the official Kubernetes documentation. This encoding ensures that binary data can be safely stored and transmitted, but it is not encryption and does not provide confidentiality on its own.
> - **B. RSA** ❌ The correct answer is `Base64`. This option is incorrect because RSA is an asymmetric encryption algorithm, not an encoding method. Kubernetes does not apply encryption to Secrets by default; base64 encoding is used for storage, and encryption requires additional configuration such as enabling encryption at rest.
> - **C. ETCD-KV** ❌ The correct answer is `Base64`. This option is incorrect because `ETCD-KV` is not a recognized encoding method. etcd is the key-value store used by Kubernetes for storage, but Kubernetes specifically applies base64 encoding to Secret data before it is stored in etcd, as per the official documentation.
> - **D. SHA256** ❌ The correct answer is `Base64`. This option is incorrect because SHA256 is a cryptographic hashing algorithm, not an encoding method. Hashing is irreversible and used for data integrity, whereas Kubernetes requires the Secret data to be decoded for use, so base64 encoding is applied by default for storage in etcd.

### 04 - KCNA Practice Exam 4 · Question 49
## Question 49

> [!question] Q49 · Container Orchestration / K8s Security
> In Kubernetes, when using Secrets to store sensitive data, how is the data stored within the Secret by default?
>
> - [ ] A. Encrypted using a cluster-specific key
> - [ ] B. Compressed and encrypted using AES-256
> - [ ] C. Stored unencrypted in base64 encoding
> - [ ] D. Hashed using SHA-256

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes Secrets]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Stored unencrypted in base64 encoding**
>
> - **A. Encrypted using a cluster-specific key** ❌ The correct answer is `Stored unencrypted in base64 encoding`. This option is incorrect because Kubernetes Secrets do not use a cluster-specific key to encrypt data by default. While encryption at rest can be enabled using features like Encryption at Rest or third-party tools, this is not the default behaviour.
> - **B. Compressed and encrypted using AES-256** ❌ The correct answer is `Stored unencrypted in base64 encoding`. This option is incorrect because Kubernetes Secrets do not compress and encrypt data using AES-256 by default. While some external tools may provide encryption capabilities, this is not a built-in feature of Kubernetes Secrets.
> - **C. Stored unencrypted in base64 encoding** ✅ This is the correct answer. By default, Kubernetes stores Secret data in an unencrypted format within etcd, the distributed key-value store used by Kubernetes. The data is encoded in base64 to ensure it can be safely stored and transmitted as text. However, this means that anyone with access to the etcd database or the Kubernetes API can read the sensitive data.
> - **D. Hashed using SHA-256** ❌ The correct answer is `Stored unencrypted in base64 encoding`. This option is incorrect because Kubernetes Secrets do not hash data using SHA-256 by default. Hashing is a one-way process that would prevent the original data from being retrieved, which is not the desired behavior for Secrets where the original data needs to be accessible.

### 04 - KCNA Practice Exam 4 · Question 64
## Question 64

> [!question] Q64 · Container Orchestration / K8s Security
> Which statement best describes the relationship between Kubernetes RBAC and the principle of least privilege?
>
> - [ ] A. Kubernetes RBAC replaces the need for least privilege because roles are always secure by default
> - [ ] B. Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts
> - [ ] C. Kubernetes RBAC guarantees least privilege as long as you use only ClusterRoles and never namespace-scoped Roles
> - [ ] D. Kubernetes RBAC is primarily used for pod networking and therefore unrelated to least privilege

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes RBAC]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts**
>
> - **A. Kubernetes RBAC replaces the need for least privilege because roles are always secure by default** ❌ The correct answer is 'Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts'. This option is incorrect because RBAC does not automatically guarantee security; it must be configured correctly to implement least privilege
> - **B. Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts** ✅ This is the correct answer. Kubernetes RBAC provides the tools - Roles, ClusterRoles, and bindings - that allow administrators to define fine-grained permissions and assign only the necessary access to identities, thereby implementing least privilege when used properly
> - **C. Kubernetes RBAC guarantees least privilege as long as you use only ClusterRoles and never namespace-scoped Roles** ❌ The correct answer is 'Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts'. This option is incorrect because using only ClusterRoles does not ensure least privilege and can easily broaden scope beyond what is needed
> - **D. Kubernetes RBAC is primarily used for pod networking and therefore unrelated to least privilege** ❌ The correct answer is 'Kubernetes RBAC is a mechanism that can be configured to enforce least privilege by granting narrowly scoped permissions to users and ServiceAccounts'. This option is incorrect because RBAC controls API permissions, not pod networking, and is directly relevant to enforcing least privilege

### 05 - KCNA Practice Exam 5 · Question 32
## Question 32

> [!question] Q32 · Container Orchestration / K8s Security
> A company's security policy requires real-time vulnerability scanning on every physical and virtual machine in their hybrid cloud environment. Which Kubernetes resource ensures an identical security agent pod runs automatically on each cluster node, including new nodes added during auto-scaling events?
>
> - [ ] A. DaemonSet
> - [ ] B. StatefulSet
> - [ ] C. Deployment
> - [ ] D. ReplicaSet

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[DaemonSet]]

> [!success]- Answer & Explanation
> **Correct Answer: A. DaemonSet**
>
> - **A. DaemonSet** ✅ This is the correct answer. A DaemonSet ensures that a copy of a specific pod runs on every node in the cluster, including nodes added later through auto-scaling. This makes it the ideal resource for deploying node-level agents such as security scanners, log collectors, or monitoring agents that must be present on every machine in the cluster.
> - **B. StatefulSet** ❌ The correct answer is `DaemonSet`. This option is incorrect because a StatefulSet is designed for managing stateful applications that require stable network identities and persistent storage, such as databases. It does not guarantee that a pod runs on every node; instead, it manages a fixed number of replicas with ordered deployment and scaling.
> - **C. Deployment** ❌ The correct answer is `DaemonSet`. This option is incorrect because a Deployment manages a set of identical, stateless pod replicas and is designed for scalable applications. While you could set replicas to match the node count, a Deployment does not automatically schedule pods on new nodes added during auto-scaling events, nor does it guarantee one pod per node.
> - **D. ReplicaSet** ❌ The correct answer is `DaemonSet`. This option is incorrect because a ReplicaSet ensures that a specified number of pod replicas are running at any time, but it does not ensure one pod per node. The scheduler may place multiple replicas on the same node or skip nodes entirely, making it unsuitable for per-node agent deployment.

### 05 - KCNA Practice Exam 5 · Question 34
## Question 34

> [!question] Q34 · Container Orchestration / K8s Security
> Which of the following is a primary security benefit of maintaining a Software Bill of Materials (SBOM)?
>
> - [ ] A. It provides visibility into third-party components and their vulnerabilities.
> - [ ] B. It reduces the cost of software licensing.
> - [ ] C. It improves the performance of the application.
> - [ ] D. It ensures compliance with data residency requirements.

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Software Bill of Materials (SBOM)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. It provides visibility into third-party components and their vulnerabilities.**
>
> - **A. It provides visibility into third-party components and their vulnerabilities.** ✅ This is the correct answer. An SBOM enhances security by offering transparency into the software supply chain, enabling organizations to identify, assess, and remediate vulnerabilities in third-party components, as documented by authoritative sources like the U.S. Cybersecurity and Infrastructure Security Agency (CISA) and the National Telecommunications and Information Administration (NTIA).
> - **B. It reduces the cost of software licensing.** ❌ The correct answer is 'It provides visibility into third-party components and their vulnerabilities.' This option is incorrect because SBOMs are primarily focused on security risk management and component inventory, not cost reduction for licensing, which is a legal or financial issue addressed through other means like license compliance tools.
> - **C. It improves the performance of the application.** ❌ The correct answer is 'It provides visibility into third-party components and their vulnerabilities.' This option is incorrect because SBOMs are designed for security transparency and vulnerability tracking, not performance optimization, which relies on code efficiency, resource management, and other engineering practices unrelated to component listing.
> - **D. It ensures compliance with data residency requirements.** ❌ The correct answer is 'It provides visibility into third-party components and their vulnerabilities.' This option is incorrect because SBOMs address software composition and security risks, not data residency, which pertains to geographical data storage regulations and is managed through data governance policies, not SBOMs.

### 05 - KCNA Practice Exam 5 · Question 45
## Question 45

> [!question] Q45 · Container Orchestration / K8s Security
> To set a namespace-level alert for Pods that deviate from the Pod Security Standards' baseline requirements, which kubectl command should be used?
>
> - [ ] A. `kubectl label --overwrite ns example pod-security.kubernetes.io/enforce=baseline`
> - [ ] B. `kubectl annotate --overwrite ns example pod-security.kubernetes.io/warn=baseline`
> - [ ] C. `kubectl label --overwrite ns example pod-security.kubernetes.io/audit=baseline`
> - [ ] D. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: D. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`**
>
> - **A. `kubectl label --overwrite ns example pod-security.kubernetes.io/enforce=baseline`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it uses the `enforce` mode, which rejects pods that violate the policy rather than providing an alert.
> - **B. `kubectl annotate --overwrite ns example pod-security.kubernetes.io/warn=baseline`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it uses `annotate` instead of `label`. Pod Security Standards require labels on namespaces for configuration, as annotations are not recognized by the Pod Security Admission controller.
> - **C. `kubectl label --overwrite ns example pod-security.kubernetes.io/audit=baseline`** ❌ The correct answer is `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`. This option is incorrect because it uses `audit` mode, which records violations for auditing purposes but does not provide a user-facing warning or alert during pod creation.
> - **D. `kubectl label --overwrite ns example pod-security.kubernetes.io/warn=baseline`** ✅ This is the correct answer. The `warn` mode configures the Pod Security Admission to issue warnings for pods that violate the baseline policy, providing an alert without enforcing the policy.

### 05 - KCNA Practice Exam 5 · Question 47
## Question 47

> [!question] Q47 · Container Orchestration / K8s Security
> What is the recommended Kubernetes configuration to universally enforce non-privileged pod execution across every namespace?
>
> - [ ] A. Install a NetworkPolicy in each namespace that blocks all incoming and outgoing traffic
> - [ ] B. Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace
> - [ ] C. Implement a ClusterRoleBinding granting the cluster-admin ClusterRole to the system:serviceaccounts group
> - [ ] D. Set up a PodSecurityPolicy that forbids privileged containers and configure it as the default for all namespaces

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Pod Security Admission (PSA) and PSS]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace**
>
> - **A. Install a NetworkPolicy in each namespace that blocks all incoming and outgoing traffic** ❌ The correct answer is 'Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace'. This option is incorrect because NetworkPolicy controls network traffic flow and does not enforce pod security settings, such as preventing privileged container execution.
> - **B. Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace** ✅ This is the correct answer. The Pod Security Admission controller is the recommended Kubernetes mechanism for enforcing pod security standards, and applying the `enforce: restricted` label to namespaces ensures all pods must adhere to the restricted profile, which explicitly forbids privileged execution.
> - **C. Implement a ClusterRoleBinding granting the cluster-admin ClusterRole to the system:serviceaccounts group** ❌ The correct answer is 'Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace'. This option is incorrect because it grants excessive administrative privileges to all service accounts, potentially enabling privileged pod execution rather than preventing it.
> - **D. Set up a PodSecurityPolicy that forbids privileged containers and configure it as the default for all namespaces** ❌ The correct answer is 'Activate the Pod Security Admission controller and apply the label `pod-security.kubernetes.io/enforce: restricted` to every namespace'. This option is incorrect because PodSecurityPolicy is deprecated as of Kubernetes v1.21 and removed in v1.25; the Pod Security Admission controller is the current, supported replacement for enforcing pod security.

### 05 - KCNA Practice Exam 5 · Question 49
## Question 49

> [!question] Q49 · Container Orchestration / K8s Security
> What is the approach cert-manager employs to enable applications in a Kubernetes cluster to automate TLS certificates?
>
> - [ ] A. Storing certificates in ConfigMaps that applications access through volume mounts
> - [ ] B. Injecting certificates directly into application pods using sidecar containers
> - [ ] C. Exposing certificates via a custom API endpoint for dynamic retrieval by applications
> - [ ] D. By generating and maintaining Kubernetes Secrets with certificates that other resources reference

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[cert-manager]]

> [!success]- Answer & Explanation
> **Correct Answer: D. By generating and maintaining Kubernetes Secrets with certificates that other resources reference**
>
> - **A. Storing certificates in ConfigMaps that applications access through volume mounts** ❌ The correct answer is 'By generating and maintaining Kubernetes Secrets with certificates that other resources reference'. This option is incorrect because cert-manager does not use ConfigMaps for TLS certificates; it uses Secrets, as ConfigMaps are intended for non-sensitive data, while Secrets provide a secure mechanism for sensitive information like private keys and certificates.
> - **B. Injecting certificates directly into application pods using sidecar containers** ❌ The correct answer is 'By generating and maintaining Kubernetes Secrets with certificates that other resources reference'. This option is incorrect because cert-manager does not inject certificates via sidecar containers; its core functionality involves creating Secrets that applications or other resources (e.g., Ingress) can reference, and sidecar-based injection is not a standard or primary feature of cert-manager.
> - **C. Exposing certificates via a custom API endpoint for dynamic retrieval by applications** ❌ The correct answer is 'By generating and maintaining Kubernetes Secrets with certificates that other resources reference'. This option is incorrect because cert-manager does not provide a custom API endpoint for certificate retrieval; it relies on Kubernetes-native Secrets for storage, and applications access certificates through standard Kubernetes mechanisms like volume mounts or environment variables referencing these Secrets.
> - **D. By generating and maintaining Kubernetes Secrets with certificates that other resources reference** ✅ This is the correct answer. Cert-manager automates the issuance, renewal, and management of TLS certificates by creating and updating Kubernetes Secrets, which contain the certificate and private key; these Secrets can then be referenced directly by applications, Ingress resources, or other Kubernetes components for secure TLS communication.

### 05 - KCNA Practice Exam 5 · Question 51
## Question 51

> [!question] Q51 · Container Orchestration / K8s Security
> Which statement best describes a core difference between a Kubernetes ConfigMap and a Secret?
>
> - [ ] A. Both ConfigMaps and Secrets are intended only for storing sensitive data like passwords and API keys
> - [ ] B. A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster
> - [ ] C. A Secret can only be mounted as a volume, while a ConfigMap can only be exposed as environment variables
> - [ ] D. A ConfigMap is always encrypted at rest by default, while a Secret is always stored in plain text

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[ConfigMap]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster**
>
> - **A. Both ConfigMaps and Secrets are intended only for storing sensitive data like passwords and API keys** ❌ The correct answer is 'A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster'. This option is incorrect because ConfigMaps are explicitly designed for non-sensitive configuration data, such as configuration files or environment variables, not sensitive information like passwords or API keys.
> - **B. A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster** ✅ This is the correct answer. According to the official Kubernetes documentation, ConfigMaps are used for non-sensitive, plain-text configuration data, while Secrets are specifically for sensitive information like passwords or tokens, and Kubernetes provides additional security measures for Secrets, such as limiting exposure and supporting encryption at rest when enabled.
> - **C. A Secret can only be mounted as a volume, while a ConfigMap can only be exposed as environment variables** ❌ The correct answer is 'A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster'. This option is incorrect because both ConfigMaps and Secrets can be mounted as volumes or exposed as environment variables in Kubernetes pods, as per the official documentation, which describes multiple methods for using them.
> - **D. A ConfigMap is always encrypted at rest by default, while a Secret is always stored in plain text** ❌ The correct answer is 'A ConfigMap is intended for non-sensitive configuration data, while a Secret is intended for sensitive values that should be handled more securely by the cluster'. This option is incorrect because, by default, ConfigMaps are not encrypted at rest, and Secrets are stored as base64-encoded strings (not plain text) but are not encrypted unless encryption at rest is explicitly configured, as stated in the Kubernetes documentation.

### 05 - KCNA Practice Exam 5 · Question 63
## Question 63

> [!question] Q63 · Container Orchestration / K8s Security
> How do Roles and ClusterRoles differ in scope within Kubernetes RBAC?
>
> - [ ] A. Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability
> - [ ] B. Roles can only control cluster-scoped resources, but ClusterRoles manage all resource types across namespaces
> - [ ] C. A Role is bound exclusively to ServiceAccounts, whereas a ClusterRole can be bound to any subject
> - [ ] D. ClusterRoles inherently cover every namespace by default, whereas Roles need binding to each namespace individually

#kcna/container-orchestration/security

> [!tip] 知识图谱关联
> [[Kubernetes RBAC]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability**
>
> - **A. Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability** ✅ This is the correct answer. In Kubernetes RBAC, Roles are namespaced resources that grant permissions only within a single namespace, whereas ClusterRoles are cluster-scoped and can grant permissions that apply cluster-wide, including access to cluster-scoped resources (e.g., nodes) and namespaced resources across all namespaces.
> - **B. Roles can only control cluster-scoped resources, but ClusterRoles manage all resource types across namespaces** ❌ The correct answer is 'Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability'. This option is incorrect because Roles are designed for namespaced resources within a specific namespace and cannot control cluster-scoped resources. ClusterRoles can manage both cluster-scoped resources and namespaced resources across namespaces, but this misrepresents the scope of Roles.
> - **C. A Role is bound exclusively to ServiceAccounts, whereas a ClusterRole can be bound to any subject** ❌ The correct answer is 'Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability'. This option is incorrect because both Roles and ClusterRoles can be bound to various subjects, including ServiceAccounts, users, and groups, via RoleBindings or ClusterRoleBindings. The difference lies in scope, not subject binding, as defined in Kubernetes RBAC.
> - **D. ClusterRoles inherently cover every namespace by default, whereas Roles need binding to each namespace individually** ❌ The correct answer is 'Roles are limited to a specific namespace, while ClusterRoles have cluster-wide applicability'. This option is incorrect because ClusterRoles do not automatically cover every namespace; their scope depends on the binding (e.g., a ClusterRoleBinding grants cluster-wide permissions, while a RoleBinding with a ClusterRole is namespace-specific). Roles are inherently namespace-scoped and do not require binding to multiple namespaces.

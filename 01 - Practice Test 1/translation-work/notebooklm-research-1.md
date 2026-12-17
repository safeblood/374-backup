本报告严格依据当前笔记本中已导入的三套 KCSA 英文题库（`001_Practice_Test_1.md` 50 题、`002_Practice_Test_2.md` 50 题、`004_Practice_Test_4.md` 58 题，合计 **158 题**，其中 `002-Q27` 为唯一多选题 `multi-select`，其余 157 题为单选题 `multiple-choice`；注：第 3 套题库尚未导入当前笔记本，但本规范同样适用于后续全量四套 HTML 题库的简体中文翻译）。

---

### 1. 知识域地图（基于题库实际覆盖分布）

三套题库围绕 KCSA 考纲高度聚焦于 **7 大核心知识域**，以下为各域实际覆盖主题及代表性题号：

| 知识域 | 题库实际覆盖的核心主题 | 代表性题目与概念证据 |
| :--- | :--- | :--- |
| **1. 云原生安全基础** | 4Cs 安全模型、纵深防御（Defense in Depth）、共享责任模型（EKS/AKS/GKE）、STRIDE 威胁建模（S/T/R/I/D/E 六类案例）、信任边界（Trust Boundary）、软/硬多租户（Soft vs Hard Multi-tenancy）、攻击生命周期（Persistence）、合规框架与 MITRE ATT&CK | `001-Q1`（4Cs 中 Cluster 层负责 API Server/etcd）、`001-Q15` & `002-Q1`（托管集群控制平面责任转移）、`001-Q26/28/35/45` & `002-Q17/21/31` & `004-Q3/12/23/26/28/42/43/44/47`（STRIDE 全六维场景题）、`001-Q37` & `004-Q57`（信任边界）、`002-Q38`（软/硬多租户）、`004-Q20/21/22`（合规与威胁框架） |
| **2. 容器安全** | 极简镜像（Distroless）、Docker 多阶段构建（Multi-Stage Build）、Linux Namespaces（PID 等进程隔离）、Linux Capabilities（`CAP_SYS_ADMIN`）、AppArmor 内核加载与配置、沙箱运行时（gVisor 用户态内核 vs Kata/Firecracker microVM vs runC）、容器逃逸（Container Escape） | `001-Q3`（Distroless 缩减攻击面、无 `apt`/`yum`）、`001-Q23` & `002-Q16`（多阶段构建丢弃未复制的构建产物）、`001-Q39/46` & `004-Q50`（Linux Namespaces 与容器内 PID 1）、`002-Q12`（`CAP_SYS_ADMIN` 权限过大风险）、`001-Q32` & `002-Q41`（AppArmor 需加载至节点内核）、`001-Q17` & `002-Q5/14/35/48/49` & `004-Q1`（`RuntimeClass`、gVisor 与 Kata 的性能/隔离权衡）、`001-Q42` & `002-Q26`（容器逃逸访问 `/etc/shadow` 或 `/etc/kubernetes/pki`） |
| **3. Kubernetes 核心架构与控制平面** | 控制平面组件职责（`kube-apiserver`、`etcd`、`kube-controller-manager`、`kube-scheduler`）、`kubelet` 安全参数与静态 Pod（Static Pods）、`kube-proxy`（`iptables`/IPVS）、PKI 与 TLS 证书双向认证、原生认证协议（OIDC）、认证 vs 授权、准入控制（Admission Control / `ValidatingAdmissionWebhook` / Mutating 机制） | `001-Q4`（`kube-controller-manager` 签发与管理 ServiceAccount Token）、`001-Q12/44`（认证 vs 授权）、`001-Q13` & `004-Q39/51`（PKI、API Server 与 etcd/kubelet 双向证书认证）、`001-Q29`（原生支持 OIDC 无需 Webhook/Proxy）、`002-Q2` & `004-Q27`（kubelet `anonymous-auth=false` 与 10255 只读端口）、`002-Q6/36`（kubelet 从本地 `/etc/kubernetes/manifests` 启动静态 Pod）、`002-Q8` & `004-Q36`（`kube-proxy` 转发规则）、`001-Q7/14/47` & `002-Q10` & `004-Q11/32`（准入控制与 Webhook 拦截/Istio sidecar 自动注入） |
| **4. RBAC 与授权控制** | `Role` / `ClusterRole` / `RoleBinding` / `ClusterRoleBinding` 组合与权限并集评估、Node Authorizer 与 `NodeRestriction` 准入控制器、特权组 `system:masters` 绕过 RBAC 与取证难题、`imagePullSecrets` 最小权限 | `001-Q16/30` & `002-Q18` & `004-Q4/45`（Node Authorizer 与 `NodeRestriction` 限制 kubelet 仅读取本节点 Pod 关联的 Secret/ConfigMap/PV）、`001-Q27`（`RoleBinding` + `ClusterRoleBinding` 绑定同一 `ClusterRole` 取权限并集）、`001-Q40`（删除 `RoleBinding` 后仍可通过 `ClusterRoleBinding` 保留权限）、`002-Q11/44` & `004-Q6/29`（`RoleBinding` 引用 `ClusterRole` 实现命名空间级复用）、`002-Q25` & `004-Q55/58`（`system:masters` 硬编码超级管理员组绕过 RBAC） |
| **5. 安全上下文（SecurityContext）** | `runAsUser: 0`（UID 0 root 风险）与 `runAsUser: 1000`、`runAsNonRoot: true`、`readOnlyRootFilesystem: true`、`allowPrivilegeEscalation: false`、`privileged: true/false`、`capabilities: drop: [ALL]`、`hostPID: true`、`hostNetwork: true` | `001-Q6/31` & `002-Q19` & `004-Q5/13/33`（`runAsUser: 0` 与非 root 运行）、`001-Q18` & `002-Q20` & `004-Q38/49`（`hostPID: true` 暴露宿主机所有进程）、`002-Q4/29` & `004-Q48`（`hostNetwork: true` 绑定宿主机端口 80）、`001-Q32`（`privileged: true` 绕过 AppArmor）、`001-Q48` & `002-Q30` & `004-Q30/46`（`readOnlyRootFilesystem: true` 防止运行时篡改文件系统） |
| **6. Pod / 网络 / 存储安全** | PSS 三级标准（Privileged/Baseline/Restricted）与 PSA 命名空间标签、集群默认扁平网络、`NetworkPolicy`（默认拒绝、Ingress/Egress、`podSelector`、`namespaceSelector`、`ipBlock`）、CNI 插件兼容性（Flannel）、云元数据服务（`169.254.169.254`）、Service Mesh 严格 mTLS、Secrets 静态加密与卷挂载 vs 环境变量、PV/PVC `reclaimPolicy`（`Retain`/`Delete`）与 `Released` 状态 | `001-Q2/10/43` & `002-Q13/45/47` & `004-Q8/10/31/40`（PSS 与 PSA 标签 `pod-security.kubernetes.io/enforce: restricted`）、`001-Q19/20/22/33` & `002-Q3/32/33/42/43` & `004-Q2/7/34/35`（NetworkPolicy 语法、Flannel 忽略策略、阻断云元数据）、`001-Q21` & `002-Q7/22/27/37`（Istio/Linkerd 严格 mTLS）、`001-Q11/38` & `002-Q28` & `004-Q19/24/52`（etcd 静态加密、Secret 默认仅 Base64 编码、卷挂载优于环境变量）、`004-Q53/54`（`reclaimPolicy: Retain` 与 PV 进入 `Released` 状态） |
| **7. 供应链安全与审计监控** | SBOM（`syft`/`trivy`）、镜像签名与来源验证（`Cosign`/Sigstore、SLSA）、静态代码分析（SAST）vs 漏洞扫描、基础设施即代码（IaC）、Kubernetes 审计策略四级日志（`None`/`Metadata`/`Request`/`RequestResponse`）与外部存储（S3）、Falco 系统调用监控、CIS Benchmark 与 `kube-bench` | `001-Q8/9/41/50` & `002-Q34/46/50` & `004-Q9/17/41`（SBOM、Cosign 签名、准入阶段校验镜像、SLSA）、`004-Q56`（静态代码分析查源码逻辑 vs 漏洞扫描查已知 CVE）、`004-Q18`（IaC 降低配置漂移与人工失误）、`001-Q25/49` & `002-Q15/24/39/40`（审计级别与日志外发 S3）、`001-Q24`（Falco 系统调用监控）、`002-Q9` & `004-Q22/37`（CIS Benchmark 与 `kube-bench`） |

---

### 2. 翻译难点与保留策略

1. **命令与命令行参数（必须原样保留英文）**
   - 题库出现的 `kubectl`、`kubectl get pods`、`etcdctl`、`apparmor_parser -q /path/to/profile`、`ps aux`、`kube-bench`、`syft`、`trivy`、`--privileged`、`anonymous-auth=false` 等，若强行意译会导致实操失真。
   - **策略**：命令行、子命令、标志参数（flag）及路径（如 `/etc/kubernetes/pki`、`/etc/shadow`、`/var/lib/etcd`、`/etc/kubernetes/manifests`）全部保留英文原貌与 `<code>` 标签，仅在周围语境用中文说明其作用。

2. **YAML 字段名、API 对象与枚举状态（保留英文，按语境决定是否加中文注释）**
   - YAML 字段如 `securityContext`、`runAsUser`、`runAsNonRoot`、`readOnlyRootFilesystem`、`allowPrivilegeEscalation`、`privileged`、`hostPID`、`hostNetwork`、`podSelector`、`policyTypes`、`namespaceSelector`、`ipBlock`、`reclaimPolicy`、`runtimeClassName`、`imagePullSecrets`、`automountServiceAccountToken` 均对应 Kubernetes API Schema，**绝对不可翻译**。
   - 状态与枚举值如 `Retain`、`Delete`、`Released`、`Failed`、`NotReady`、`Always`、`Enforce`/`Warn`/`Audit`、`Privileged`/`Baseline`/`Restricted` 建议保留英文（首现时可在括号内附中文释义，如 `Retain（保留）`、`Released（已释放）`）。
   - 系统内置组与命名空间如 `system:masters`、`system:nodes`、`system:serviceaccounts`、`kube-system` **绝对保留英文**。

3. **标准缩写（保留英文缩写，首现给出中文全称或保留通用习惯）**
   - 高频缩写如 `RBAC`、`PSA`、`PSS`、`STRIDE`、`SBOM`、`CNI`、`CSI`、`CRI`、`OIDC`、`PKI`、`mTLS`、`CIS`、`OPA`、`SLSA`、`CVE`、`UID`、`GID`、`PID`、`PV`、`PVC`、`IaC`、`S3`。
   - **策略**：在中文技术语境中直接保留英文缩写；对于 `PSA`、`PSS`、`SBOM` 等，若原文题干已写全称（如 `Pod Security Admission (PSA)`），译为“Pod 安全准入（PSA）”或“软件物料清单（SBOM）”，后续直接用 `PSA`、`SBOM`。

4. **固定搭配与易误译英文表达**
   - **`at rest`（如 `encrypted at rest`）**：指数据静态存储在磁盘（如 etcd）时的加密，**必须译为“静态加密”**，切忌直译为“休息时加密”或“静止时加密”（见 `001-Q11`、`004-Q24`）。
   - **`Blast Radius`**：安全领域固定术语，译为**“爆炸半径”**或**“影响范围（爆炸半径）”**（见 `002-Q5/35`、`004-Q6`）。
   - **`Lateral Movement`**：安全领域固定术语，译为**“横向移动”**（见 `001-Q2/3`、`004-Q16`）。
   - **`Default Deny`**：网络策略术语，译为**“默认拒绝”**（见 `002-Q3/32/42`）。
   - **`Admission Control / Controller`**：译为**“准入控制 / 准入控制器”**（切忌译为“入院/录取控制”）。
   - **`Impersonation` vs `Spoofing` vs `Masquerading`**：在 `004-Q42` 中出现 `Masquerading as a legitimate entity`，对应 STRIDE 中的 `Spoofing（欺骗/伪装）`；而 RBAC 中的 `impersonate` 动词指“身份模拟/冒充”，需注意语境区分。
   - **`Union of both`（`001-Q27`）**：指 `RoleBinding` 与 `ClusterRoleBinding` 权限叠加，译为**“两者的并集”**，不可译为“联合/工会”。
   - **`Non-repudiation`（`001-Q35`）**：STRIDE 中的 R，规范译为**“不可抵赖性”**（或“抗抵赖性”）。

---

### 3. 术语规范草案（共 88 项）

> **重要说明**：以下译名为**本 KCSA 题库翻译项目内部统一规范**，旨在确保四套题库在题干、选项与解析中的术语高度一致，**并非声称其为所有中文 Kubernetes 资料的唯一译法**。

| 英文原词 | 推荐简体中文 | 是否保留英文/缩写 | 题库语境说明 |
| :--- | :--- | :--- | :--- |
| Kubernetes | Kubernetes | 保留英文 | 整个题库核心平台名称，不音译 |
| Cloud Native | 云原生 | 译为中文 | 用于 4Cs 模型、云原生安全等语境（`001-Q1`） |
| 4Cs security model | 4Cs 安全模型 | 保留 `4Cs` | 指 Cloud/Cluster/Container/Code 四层模型（`001-Q1`） |
| Defense in Depth | 纵深防御 | 译为中文 | 4Cs 与分层防护核心原则（`001-Q1`） |
| Shared Responsibility Model | 共享责任模型 | 译为中文 | 云厂商与用户在 EKS/AKS/GKE 中的责任划分（`001-Q15`、`002-Q1`） |
| Control Plane | 控制平面 | 译为中文 | 包含 API Server、etcd、Scheduler 等组件（`001-Q1/4`） |
| Worker Node | 工作节点 | 译为中文 | 运行业务 Pod 的节点（`001-Q32`、`002-Q8`） |
| API Server / `kube-apiserver` | API Server / `kube-apiserver` | 保留英文 | 核心控制平面组件，不译为“API 服务器”（`001-Q1`、`004-Q51`） |
| `etcd` | `etcd` | 保留英文 | 分布式键值存储，首现可注“分布式键值存储”（`001-Q1/11`） |
| `kube-controller-manager` | `kube-controller-manager` | 保留英文 | 负责签发与管理 ServiceAccount Token 等（`001-Q4`） |
| `kube-scheduler` | `kube-scheduler` | 保留英文 | 负责将 Pod 调度到节点的控制平面组件（`001-Q1`） |
| `kubelet` | `kubelet` | 保留英文 | 节点代理组件，注意大小写与 `<code>` 一致（`001-Q16`、`002-Q2`） |
| `kube-proxy` | `kube-proxy` | 保留英文 | 管理节点 iptables/IPVS 服务转发规则（`002-Q8`、`004-Q36`） |
| `kubectl` | `kubectl` | 保留英文 | Kubernetes 命令行工具（`002-Q24`） |
| `etcdctl` | `etcdctl` | 保留英文 | etcd 命令行客户端（`001-Q38`） |
| `kube-bench` | `kube-bench` | 保留英文 | CIS Benchmark 自动化检测工具（`004-Q37`） |
| `apparmor_parser` | `apparmor_parser` | 保留英文 | 将 AppArmor 配置文件加载至内核的命令（`001-Q32`） |
| `ps aux` | `ps aux` | 保留英文 | 查看进程列表的 Linux 命令（`001-Q46`、`004-Q49`） |
| `syft` / `trivy` | `syft` / `trivy` | 保留英文 | 生成 SBOM 与镜像漏洞扫描工具（`001-Q8`） |
| `Cosign` | `Cosign` | 保留英文 | 容器镜像与制品签名/验签工具（`001-Q41`） |
| Pod | Pod | 保留英文 | Kubernetes 最小调度单元，中文不加“们” |
| Namespace | 命名空间（`Namespace`） | 中文为主，YAML/API 上下文保留英文 | 如 `dev` 命名空间、`payment` 命名空间（`001-Q5`、`004-Q6`） |
| Container | 容器 | 译为中文 | 指运行中的应用容器（`001-Q3`） |
| Container Image | 容器镜像 | 译为中文 | 打包后的应用镜像（`001-Q3/9`） |
| Distroless image | Distroless 镜像（极简镜像） | 保留 `Distroless` | 不含 shell 与包管理器的极简基础镜像（`001-Q3`） |
| Multi-Stage Build | 多阶段构建 | 译为中文 | Dockerfile 中缩减最终镜像体积与攻击面的构建方式（`001-Q23`、`002-Q16`） |
| Static Pod | 静态 Pod | 译为中文（`Pod` 保留） | kubelet 直接从本地清单文件启动的 Pod（`002-Q6/36`） |
| Sidecar container | Sidecar 容器（边车容器） | 保留 `Sidecar` 或加括号 | Istio 自动注入的 Envoy 代理容器（`004-Q32`） |
| ServiceAccount | `ServiceAccount`（服务账号） | 保留英文，首现可注中文 | 题库中高频 API 对象，建议统一保留 `ServiceAccount`（`001-Q4`） |
| Secret | `Secret` | 保留英文 | 存储敏感信息的 API 对象，区分于泛指的“秘密/机密”（`001-Q30`、`004-Q19`） |
| ConfigMap | `ConfigMap` | 保留英文 | 存储非敏感配置的 API 对象（`001-Q16/30`） |
| PersistentVolume (PV) | `PersistentVolume`（PV） | 保留英文与缩写 | 持久卷对象（`004-Q53/54`） |
| PersistentVolumeClaim (PVC) | `PersistentVolumeClaim`（PVC） | 保留英文与缩写 | 持久卷声明对象（`004-Q53/54`） |
| StorageClass | `StorageClass` | 保留英文 | 动态存储类对象（`004-Q54`） |
| `reclaimPolicy` / `persistentVolumeReclaimPolicy` | `reclaimPolicy` / `persistentVolumeReclaimPolicy` | 保留英文 | PV 回收策略字段，不可翻译（`004-Q53/54`） |
| `Retain` / `Delete` | `Retain`（保留）/ `Delete`（删除） | 保留英文，可附中文 | `reclaimPolicy` 枚举值（`004-Q53/54`） |
| `Released` | `Released`（已释放） | 保留英文，可附中文 | PVC 删除后 `Retain` 策略下 PV 的状态（`004-Q53`） |
| Role | `Role` | 保留英文 | 命名空间级 RBAC 角色对象（`004-Q6`） |
| ClusterRole | `ClusterRole` | 保留英文 | 集群级 RBAC 角色对象（`001-Q27`、`002-Q44`） |
| RoleBinding | `RoleBinding` | 保留英文 | 命名空间级角色绑定对象（`001-Q27/40`） |
| ClusterRoleBinding | `ClusterRoleBinding` | 保留英文 | 集群级角色绑定对象（`001-Q27`） |
| RBAC | RBAC（基于角色的访问控制） | 保留英文缩写 | 首现可注中文全称，后续用 `RBAC`（`001-Q12`） |
| `system:masters` | `system:masters` | 保留英文 | 硬编码超级管理员组，绕过所有 RBAC 检查（`002-Q25`、`004-Q55/58`） |
| `system:nodes` | `system:nodes` | 保留英文 | 节点所属用户组（`002-Q25`、`004-Q4`） |
| Node Authorizer | Node Authorizer（节点授权器） | 保留英文，可附中文 | 限制 kubelet 仅访问本节点所需资源（`001-Q30`、`002-Q18`、`004-Q4`） |
| `NodeRestriction` | `NodeRestriction` | 保留英文 | 限制 kubelet 修改权限的准入控制器（`001-Q16`） |
| Principle of Least Privilege | 最小权限原则 | 译为中文 | 贯穿 RBAC、镜像、Node Authorizer 的核心原则（`001-Q3/6/16/34`） |
| Authentication | 认证（身份验证） | 译为中文 | 确认“你是谁”（`001-Q12/44`） |
| Authorization | 授权 | 译为中文 | 确认“你能做什么”（`001-Q12/44`） |
| OIDC (OpenID Connect) | OIDC（OpenID Connect） | 保留英文缩写 | API Server 原生支持的认证协议（`001-Q2/29`） |
| PKI (Public Key Infrastructure) | PKI（公钥基础设施） | 保留英文缩写 | 集群内部证书签发与双向 TLS 基础（`001-Q13`） |
| mTLS (Mutual TLS) | 双向 TLS（mTLS） | 保留 `mTLS` | Service Mesh（Istio/Linkerd）服务间认证加密（`002-Q7/22/37`） |
| Admission Control / Controller | 准入控制 / 准入控制器 | 译为中文 | 在持久化到 etcd 前拦截并校验/变更请求（`001-Q7/14/47`、`002-Q10`） |
| `ValidatingAdmissionWebhook` | `ValidatingAdmissionWebhook` | 保留英文 | 自定义校验型准入 Webhook（`004-Q11`） |
| Pod Security Standards (PSS) | Pod 安全标准（PSS） | 保留 `Pod` 与 `PSS` | 定义 Privileged/Baseline/Restricted 三级标准（`001-Q10`、`002-Q13/47`） |
| Pod Security Admission (PSA) | Pod 安全准入（PSA） | 保留 `Pod` 与 `PSA` | 内置执行 PSS 的准入控制器（`001-Q2/43`） |
| `Privileged` / `Baseline` / `Restricted` | `Privileged`（特权）/ `Baseline`（基线）/ `Restricted`（受限） | 保留英文，首现附中文 | PSS 三个安全级别（`001-Q2`、`002-Q13`、`004-Q31`） |
| `Enforce` / `Warn` / `Audit` | `Enforce`（强制）/ `Warn`（告警）/ `Audit`（审计） | 保留英文，首现附中文 | PSA 命名空间标签的三种执行模式（`002-Q45`、`004-Q40`） |
| `securityContext` | `securityContext` | 保留英文 | Pod 或容器级安全配置字段（`001-Q6/31`、`004-Q30/33`） |
| `runAsUser` | `runAsUser` | 保留英文 | 指定运行进程 UID 的字段（`001-Q31`、`004-Q33`） |
| `runAsNonRoot` | `runAsNonRoot` | 保留英文 | 强制容器以非 root 用户运行的字段（`001-Q6`） |
| `readOnlyRootFilesystem` | `readOnlyRootFilesystem` | 保留英文 | 将容器根文件系统设为只读的字段（`002-Q30`、`004-Q30/46`） |
| `allowPrivilegeEscalation` | `allowPrivilegeEscalation` | 保留英文 | 禁止子进程获取高于父进程权限的字段（`001-Q2`） |
| `privileged: true` | `privileged: true` | 保留英文 | 特权模式开关，会绕过 AppArmor 等限制（`001-Q32`、`004-Q31`） |
| `capabilities: drop: [ALL]` | `capabilities: drop: [ALL]` | 保留英文 | 丢弃全部 Linux 权能的配置（`004-Q46`） |
| `CAP_SYS_ADMIN` | `CAP_SYS_ADMIN` | 保留英文 | 权限极广的高危 Linux Capability（`002-Q12`） |
| `hostPID: true` | `hostPID: true` | 保留英文 | 共享宿主机 PID 命名空间（`001-Q18`、`002-Q20`、`004-Q38/49`） |
| `hostNetwork: true` | `hostNetwork: true` | 保留英文 | 共享宿主机网络命名空间（`002-Q4/29`、`004-Q48`） |
| `hostPath` | `hostPath` | 保留英文 | 挂载宿主机目录到 Pod 的高危卷类型（`001-Q48`、`004-Q8`） |
| `RuntimeClass` / `runtimeClassName` | `RuntimeClass` / `runtimeClassName` | 保留英文 | 为 Pod 指定沙箱容器运行时的对象与字段（`001-Q17`、`002-Q14/48`） |
| gVisor / Kata Containers / runC | gVisor / Kata Containers / runC | 保留英文 | 常见容器运行时（用户态内核/microVM/标准 OCI 运行时）（`002-Q5/35/49`、`004-Q1`） |
| Linux Namespaces | Linux Namespaces（命名空间） | 保留 `Linux Namespaces` | 建议保留英文以区分 Kubernetes `Namespace`（`001-Q39/46`、`004-Q50`） |
| AppArmor | AppArmor | 保留英文 | Linux 强制访问控制机制（`001-Q32`、`002-Q41`） |
| `NetworkPolicy` | `NetworkPolicy` | 保留英文 | 控制 Pod 出入站流量的 API 对象（`001-Q20/22`、`002-Q42/43`） |
| `podSelector` / `namespaceSelector` / `ipBlock` | `podSelector` / `namespaceSelector` / `ipBlock` | 保留英文 | `NetworkPolicy` 中的选择器与网段字段（`002-Q42/43`、`004-Q35`） |
| `policyTypes` / `Ingress` / `Egress` | `policyTypes` / `Ingress`（入站）/ `Egress`（出站） | 字段保留英文 | 控制网络策略方向的字段与枚举（`002-Q42/43`） |
| Default Deny | 默认拒绝 | 译为中文 | 阻断所有未显式允许流量的安全基线（`002-Q3/32/42`） |
| CNI (Container Network Interface) | CNI（容器网络接口） | 保留 `CNI` | 如 Flannel 不支持 `NetworkPolicy`（`001-Q22`、`004-Q34`） |
| Service Mesh | 服务网格（Service Mesh） | 译为中文，可附英文 | 如 Istio、Linkerd（`001-Q21`、`002-Q7/22/27`） |
| Metadata Server (`169.254.169.254`) | 云元数据服务（Metadata Server） | 中文为主，可附英文 | 云上实例敏感凭证接口（`001-Q33`、`002-Q33`） |
| Encrypted at rest | 静态加密 | 译为中文 | 对存储于 etcd 中的数据进行磁盘加密（`001-Q11`、`004-Q24`） |
| Blast Radius | 爆炸半径 | 译为中文 | 发生安全事件时的最大受影响范围（`002-Q5/35`、`004-Q6`） |
| Lateral Movement | 横向移动 | 译为中文 | 攻击者突破单点后向集群内其他组件渗透（`001-Q2/3`、`004-Q16`） |
| Container Escape | 容器逃逸 | 译为中文 | 进程突破容器隔离访问宿主机资源（`001-Q2/42`、`002-Q26`、`004-Q5`） |
| STRIDE Model | STRIDE 威胁模型 | 保留 `STRIDE` | 欺骗/篡改/抵赖/信息泄露/拒绝服务/权限提升（`001-Q26/28/35/45`） |
| Spoofing / Tampering / Repudiation | 欺骗（Spoofing）/ 篡改（Tampering）/ 抵赖（Repudiation） | 中文为主，括号附英文 | 建议首现附英文，便于对齐 STRIDE 首字母（`001-Q35`、`002-Q17/31`） |
| Information Disclosure / Denial of Service (DoS) / Elevation of Privilege | 信息泄露 / 拒绝服务（DoS）/ 权限提升 | 中文为主，保留 `DoS` | 对应 STRIDE 中 I / D / E（`001-Q26/28`、`004-Q3/12`） |
| Trust Boundary | 信任边界 | 译为中文 | 不同信任级别组件之间的边界（`001-Q37`、`004-Q57`） |
| SBOM (Software Bill of Materials) | 软件物料清单（SBOM） | 保留 `SBOM` | 列出镜像内所有软件包与依赖组件（`001-Q8`、`002-Q50`、`004-Q9`） |
| Image Provenance | 镜像来源（可信来源） | 译为中文 | 验证镜像构建出处与未被篡改（`001-Q50`、`004-Q17`） |
| SLSA | SLSA | 保留英文缩写 | 软件供应链完整性框架（`002-Q34`） |
| Audit Policy (`None`/`Metadata`/`Request`/`RequestResponse`) | 审计策略（级别保留英文） | 中文+保留级别英文 | 四级审计日志详细程度（`001-Q25/49`、`002-Q15/40`） |
| Falco | Falco | 保留英文 | 基于系统调用的开源运行时安全监控工具（`001-Q24`） |
| CIS Kubernetes Benchmark | CIS Kubernetes 基准（Benchmark） | 保留 `CIS` | 集群安全配置基线指南（`002-Q9`、`004-Q22/37`） |
| Infrastructure as Code (IaC) | 基础设施即代码（IaC） | 保留 `IaC` | 通过代码化模板减少人工配置错误（`004-Q18`） |

---

### 4. 一致性规则

1. **题干、选项与解析的翻译风格**
   - **题干（Question）**：采用简洁、客观的书面技术中文。对于带 `Use Case:` / `Question:` 结构的场景题（如 `001-Q28`、`002-Q17/31`、`004-Q3/12/23/42`），统一将 `<strong>Use Case:</strong>` 译为 `<strong>场景：</strong>`，`<strong>Question:</strong>` 译为 `<strong>问题：</strong>`。
   - **选项（Options）**：保持与题干句式对等（如题干问“主要原因是什么？”，选项统一用“因为…… / 用于…… / 能够……”）。若选项为纯 YAML 片段或命令（如 `002-Q42/43`），**原样保留英文代码**，不做任何翻译。
   - **解析与选项反馈（Feedback & Explanation）**：保持第二人称“你”或客观陈述一致，语言流畅自然；HTML 标签（`<p>`、`<code>`、`<pre>`、`<strong>`、`<em>`、`<ol>`/`<li>`）必须完整保留结构，不得破坏标签闭合。

2. **代码、命令、字段名、资源名与缩写的保留规则**
   - 凡是被 `<code>...</code>` 或 `<pre>...</pre>` 包裹的内容，**一律原样保留**，不翻译其中的键名、值或路径。
   - 英文技术词与中文之间**建议加半角空格**（如“在 `dev` 命名空间中”、“启用 `hostPID: true`”），或紧贴标点时不加空格，全库保持同一排版习惯。
   - API 资源对象名（`Pod`、`Secret`、`ConfigMap`、`NetworkPolicy`、`Role`、`ClusterRole`、`RoleBinding`、`ClusterRoleBinding`、`ServiceAccount`）统一保留英文首字母大写形式。

3. **单复数处理**
   - 英文复数形式（`Pods`、`Secrets`、`ConfigMaps`、`Nodes`、`Containers`）在译为中文时**不加“们”**，直接译为“Pod”、“Secret”、“ConfigMap”、“节点”、“容器”；若上下文明确强调数量复数（如“all Pods”、“multiple namespaces”），通过中文限定词“所有 Pod”、“多个命名空间”体现，而非保留英文复数后缀 `-s`（专有名词如 `Kata Containers`、`Linux Namespaces` 除外）。

4. **情态动词（May / Should / Must / Can）语气规范**
   - **`Must`**：表示强制要求、合规底线或必然结果，统一译为**“必须”**（如 `001-Q6` `must specify a non-root user` → “必须指定非 root 用户”；`002-Q43` `must be blocked` → “必须被阻断”）。
   - **`Should`**：表示最佳实践、安全建议或预期行为，统一译为**“应当”**或**“应该”**（如 `001-Q11` `Why should etcd always be encrypted at rest` → “为什么应当始终对 etcd 进行静态加密”；`004-Q19` → “为什么不应默认将 Secret 视为绝对安全”）。
   - **`May`**：表示潜在风险、可能性或部分支持，统一译为**“可能”**或**“可能会”**（如 `001-Q25` `Because it may log secrets` → “因为它可能会记录 Secret”；`004-Q5` `the process may have root privileges` → “该进程可能会拥有宿主机上的 root 权限”）。切忌将 `may` 译为“必须”或“一定”，以免夸大或曲解技术事实。

---

### 5. 高风险翻译陷阱清单（可能直接改变答案含义）

以下陷阱均来自题库真实题目，翻译时必须逐字核对逻辑：

1. **否定词与缺失词（漏译或错译将直接反转正误）**
   - **证据**：`001-Q7`（`lacks a mandatory securityContext`，“缺少强制的 `securityContext`”）；`001-Q22`（`does not support Network Policies`，“不支持网络策略”）；`002-Q3` & `002-Q32`（`what is the risk of not defining a “Default Deny” NetworkPolicy?`，“**未**定义‘默认拒绝’ `NetworkPolicy` 的风险是什么？”）；`002-Q42`（`unless explicitly permitted later`，“除非后续显式允许”）；`004-Q49`（`A Pod without hostPID: true`，“**未**设置 `hostPID: true` 的 Pod”）。
   - **风险**：将 `not defining` 漏译成“定义”，或把 `without` 漏译，会导致整题逻辑完全相反。

2. **限定词与极值词（`only` / `least` / `all` / `entirely` / `strictly`）**
   - **证据**：`001-Q16` & `001-Q30`（`can only access secrets...`，“**仅**能访问……”）；`001-Q19`（选项区分 `All traffic`“所有流量” vs `Only traffic within the same namespace`“**仅**同一命名空间内的流量”）；`001-Q27`（干扰项 `Only permissions in "dev"`，“**仅**拥有 `dev` 中的权限”）；`002-Q1`（`transferred entirely to the Cloud Provider`，“**完全**转移给云厂商”）；`002-Q43`（`should only be allowed to... All other egress traffic... must be blocked`，“**仅**允许……**所有其他**出站流量必须被阻断”）；`004-Q6`（`only within the payment namespace` 与 `the most restrictive`，“**仅**在 `payment` 命名空间内”及“限制最严格”）。
   - **风险**：漏译 `only` 或把 `least`（最小/最少，如 `least privilege` 最小权限、`least efficient` 效率最低）译偏，会直接导致干扰项与正确答案混淆。

3. **读/写与管理权限边界**
   - **证据**：`001-Q34` 探讨 `imagePullSecrets` 的最小权限，解析明确指出只需拉取（pull/read）权限，而不能拥有修改或推送（`modify or push images`）权限；`002-Q11` 考查“仅查看日志（`view logs`）”的命名空间权限；`004-Q6` 考查“仅查看 Secret（`view Secrets`）”。
   - **风险**：中文翻译时不可将 `view` / `read` / `pull` 模糊译为“管理”或“操作”，否则会与写权限（`create`/`patch`/`update`/`push`）混淆。

4. **RBAC 对象与命名空间作用域**
   - **证据**：`001-Q27`（`RoleBinding` 绑定 `ClusterRole` 于 `dev` 命名空间 + 同时存在 `ClusterRoleBinding` 绑定同一 `ClusterRole` → 结果是 `dev` 权限**与**集群级权限的并集）；`002-Q44` & `004-Q29`（`RoleBinding` 引用 `ClusterRole` 时，权限**仅限**该 `RoleBinding` 所在的单个命名空间）；`004-Q6`（区分 `Role + RoleBinding` 与 `ClusterRole + RoleBinding`、`ClusterRole + ClusterRoleBinding`）。
   - **风险**：若错误翻译“绑定”、“作用域”或把 `RoleBinding` 译成中文“角色绑定”而失去与 `ClusterRoleBinding` 的视觉区分，极易导致读者误判作用域。

5. **命令、子命令与配置标志（Flags）**
   - **证据**：`002-Q2`（`kubelet's anonymous-auth=false flag`，`false` 表示**禁用**匿名认证）；`001-Q32`（`apparmor_parser -q /path/to/profile` 加载配置至内核）；`004-Q49`（`ps aux` 查看进程）；`001-Q23` 选项提及 `--privileged`。
   - **风险**：切忌在翻译周围文本时误写标志方向（例如把 `anonymous-auth=false` 解释成“开启匿名认证”）。

6. **YAML 层级、缩进与空对象语义**
   - **证据**：`001-Q31` 包含 `<pre>` 代码块 `securityContext:\n  runAsUser: 0`（注意原文缩进处含非断行空格 `\xa0`，翻译 HTML 时**严禁破坏 `<pre>` 内的缩进与换行**）；`002-Q42` 中 `podSelector: {}` 表示“匹配命名空间内**所有** Pod”，而 `policyTypes: ["Ingress"]` 与 `policyTypes: ["Ingress", "Egress"]` 是核心区分点；`002-Q43` 中 `egress: [{ to: [{ podSelector: ... }] }]` 与选项 a 中的 `ingress: [{ from: ... }]` 方向完全相反。
   - **风险**：YAML 块中的 `to` / `from`、`Ingress` / `Egress`、`{}`（空选择器匹配全部）绝不能误改或漏复制。

7. **引号与 HTML 强调标签（`<em>` / `<strong>`）**
   - **证据**：`001-Q27` Feedback b 中的 `if <em>any</em> policy allows the action`（强调“**任何**策略允许即可”）；`002-Q15` 题干中的 `track *what* data was changed`（强调追踪“**什么**数据被修改”）；`002-Q43` Feedback a 中的 `who can talk <em>to</em> the database`（强调方向“**向**数据库发起通信”）；`004-Q31` 中的 `<strong>Restricted</strong>`（强调特指 PSS 的 `Restricted` 级别，而非泛指“受限”）。
   - **风险**：翻译 HTML 时应保留 `<em>` 与 `<strong>` 对关键限定词、方向词或专有级别名称的强调位置，避免将其移位或删除导致语义重点丢失。

---

💡 下一步我可以基于这套《术语规范草案》与《一致性规则》，先选取第 1 套题库的前 5 题做一次完整 HTML/Markdown 试译校对，验证标签保留与术语落地效果；你也可以把第 3 套题库导入当前笔记本，我再帮你核对是否有新增的命令或术语需要补充进规范表。

## NotebookLM references


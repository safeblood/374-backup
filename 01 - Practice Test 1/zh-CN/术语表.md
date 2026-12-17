# KCSA HTML 题库中文翻译术语与风格规范

> 本规范依据 NotebookLM 对题库的深入研究和本地原文分析制定，仅用于本项目的四套练习测试，不宣称是所有中文 Kubernetes 资料的唯一译法。

## 1. 必须保留的英文与代码

以下内容不得翻译、改写、调整大小写或重新格式化：

- 命令、子命令、参数与路径：`kubectl`、`etcdctl`、`kube-bench`、`apparmor_parser`、`ps aux`、`syft`、`trivy`、`Cosign`、`--privileged`、`anonymous-auth=false`、`/etc/kubernetes/pki`、`/etc/shadow`、`/var/lib/etcd`、`/etc/kubernetes/manifests` 等。
- YAML/API 字段：`securityContext`、`runAsUser`、`runAsNonRoot`、`readOnlyRootFilesystem`、`allowPrivilegeEscalation`、`privileged`、`capabilities`、`hostPID`、`hostNetwork`、`hostPath`、`runtimeClassName`、`podSelector`、`namespaceSelector`、`ipBlock`、`policyTypes`、`reclaimPolicy`、`persistentVolumeReclaimPolicy`、`imagePullSecrets`、`automountServiceAccountToken`、`appArmorProfile` 等。
- 枚举值、标签、资源名与内置组：`Retain`、`Delete`、`Released`、`Always`、`Enforce`、`Warn`、`Audit`、`Privileged`、`Baseline`、`Restricted`、`Ingress`、`Egress`、`system:masters`、`system:nodes`、`system:serviceaccounts`、`kube-system` 等。
- `<code>...</code>` 和 `<pre>...</pre>` 的完整内部内容（包括空白、换行、缩进、非断行空格和 YAML 层级）必须逐字保留。
- 产品、组件、协议和缩写：Kubernetes、Pod、`API Server`/`kube-apiserver`、`etcd`、`kubelet`、`kube-proxy`、`kube-scheduler`、`kube-controller-manager`、`ServiceAccount`、`Secret`、`ConfigMap`、`Role`、`ClusterRole`、`RoleBinding`、`ClusterRoleBinding`、`NetworkPolicy`、`RuntimeClass`、containerd、CRI-O、runc、gVisor、Kata Containers、Firecracker、AppArmor、Seccomp、Falco、Istio、Linkerd、Envoy、Flannel、Flannel 之外的 CNI 产品名、EKS、AKS、GKE、AWS、S3、RBAC、PSS、PSA、PSP、STRIDE、SBOM、SLSA、CIS、CVE、OIDC、PKI、TLS、mTLS、CNI、CRI、CSI、OCI、UID、GID、PID、PV、PVC、IaC、MITRE ATT&CK。

泛指而非 API 对象的普通词仍需翻译，例如普通 `role` 可译为“角色”，泛指的 `image` 译为“镜像”，泛指的 `secrets` 根据语境译为“机密信息”或“敏感信息”。

## 2. 核心术语唯一映射

| 英文 | 统一简体中文 |
|---|---|
| Cloud Native | 云原生 |
| 4Cs security model | 4Cs 安全模型 |
| Defense in Depth | 纵深防御 |
| Shared Responsibility Model | 共享责任模型 |
| Control Plane | 控制平面 |
| Worker Node | 工作节点 |
| Container Image | 容器镜像 |
| Distroless image | Distroless 镜像 |
| Multi-Stage Build | 多阶段构建 |
| Static Pod | 静态 Pod |
| Sidecar container | Sidecar 容器 |
| PersistentVolume / PV | 持久卷（`PersistentVolume`/PV） |
| PersistentVolumeClaim / PVC | 持久卷声明（`PersistentVolumeClaim`/PVC） |
| Node Authorizer | 节点授权器（Node Authorizer） |
| Principle of Least Privilege / least privilege | 最小权限原则 / 最小权限 |
| Authentication | 认证 |
| Authorization | 授权 |
| Admission Control / Controller | 准入控制 / 准入控制器 |
| Pod Security Standards (PSS) | Pod 安全标准（PSS） |
| Pod Security Admission (PSA) | Pod 安全准入（PSA） |
| security context（概念） | 安全上下文 |
| Linux Capabilities / capability | Linux 权能（Capabilities）/ 权能 |
| Default Deny | 默认拒绝 |
| Service Mesh | 服务网格 |
| Metadata Server | 元数据服务 |
| Encrypted at rest / encryption at rest | 静态加密 |
| Blast Radius | 爆炸半径 |
| Lateral Movement | 横向移动 |
| Container Escape | 容器逃逸 |
| STRIDE threat model | STRIDE 威胁模型 |
| Spoofing | 欺骗（冒充/伪装，按语境） |
| Tampering | 篡改 |
| Repudiation | 抵赖 |
| Non-repudiation | 不可抵赖性 |
| Information Disclosure | 信息泄露 |
| Denial of Service (DoS) | 拒绝服务（DoS） |
| Elevation of Privilege | 权限提升 |
| Impersonation / impersonate（本题库 STRIDE 语境） | 冒充 / 伪装 |
| Trust Boundary | 信任边界 |
| Software Bill of Materials (SBOM) | 软件物料清单（SBOM） |
| Image Provenance | 镜像来源 |
| Supply Chain | 供应链 |
| Audit Policy / audit log | 审计策略 / 审计日志 |
| Static Code Analysis | 静态代码分析 |
| Vulnerability Scanning | 漏洞扫描 |
| Infrastructure as Code (IaC) | 基础设施即代码（IaC） |
| CIS Kubernetes Benchmark | CIS Kubernetes 基准 |
| Soft / Hard Multi-tenancy | 软 / 硬多租户 |
| Workload | 工作负载 |
| Attack Surface | 攻击面 |
| Root Cause | 根本原因 |
| Read-only | 只读 |

## 3. 特殊表达

- `Use Case:` → `场景：`
- `Question:` → `问题：`
- `union of both`（权限语境）→ `两者的并集`
- `only` → `仅/只`，不得遗漏；`all` → `所有`；`least` → `最小/最少`，按语境保留。
- `must` → `必须`；`should` → `应当`或`应该`；`may` → `可能`，不得加强为“必须”。
- `not`、`without`、`lack`、`unless`、`never`、`cannot` 等否定与条件必须逐一核对。
- `view/read/pull` 与 `create/update/patch/delete/push/manage` 的权限边界必须明确，不得笼统译成“管理”。
- 英文复数资源名译为中文时不加“们”，如“所有 Pod”“多个 Secret”“节点”。

## 4. HTML 与翻译风格

- 只翻译用户可见文本：`title`、`description`（如有）、`prompt.question`、`prompt.answers`、`prompt.feedbacks`、`prompt.explanation`。不翻译 `id`、`assessment_type`、`correct_response` 或元数据字段。
- 保留原有 HTML 标签、标签顺序、嵌套和强调位置。`<strong>Use Case:</strong>` 等只翻译文字节点。
- 题干、选项和解析使用自然、客观、简洁的技术中文；不得改变答案逻辑，不擅自修正原文技术结论或明显笔误。
- 中文与英文技术标识之间保持可读间距；不要添加 Markdown 代码围栏到原本没有代码围栏的字符串。
- 重复或高度相似的题目使用相同译法。

## 5. 第 3 套题库补充术语

| 英文 | 统一简体中文 |
|---|---|
| `Sentry` | `Sentry`（gVisor 用户态内核，不译“哨兵”） |
| `TaintManager` | `TaintManager`（污点管理器） |
| Cluster Autoscaler | 集群自动扩容器（Cluster Autoscaler） |
| `strace` / `ptrace` | 保留英文；ptrace 权能可称“进程跟踪权能” |
| `fsGroup` | 保留字段名；解释为挂载卷的补充组 ID，不是运行用户 UID |
| `spec.nodeSelector` | 保留字段名；节点标签选择器 |
| Network Namespace / netns | 网络命名空间（`Network Namespace`/`netns`） |
| `--anonymous-auth=true` | 保留代码原貌；含义为启用匿名认证，注意与 `false` 区分 |
| `system:anonymous` / `system:unauthenticated` | 保留英文 |
| `kubeadm` | 保留英文 |
| Bootstrap Token | 引导令牌（Bootstrap Token） |
| X.509 Client Certificate | X.509 客户端证书 |
| Linux Security Module (LSM) | Linux 安全模块（LSM） |
| NSA/CISA Kubernetes Hardening Guidance | NSA/CISA Kubernetes 加固指南 |
| CIS Controls | CIS 控制项 |
| Headless Service | 无头服务（Headless Service） |
| Data Exfiltration | 数据外泄 |
| High Availability (HA) | 高可用（HA） |
| Rate Limiting / Throttling | 速率限制 / 节流 |
| Persistence（攻击语境） | 持久化驻留 / 持久化 |
| Persistence（写入 etcd） | 持久化写入 |
| Reverse Shell | 反向 Shell |
| Antrea / WireGuard / IRSA / Workload Identity | 保留英文原词 |
| Click-Ops | 界面点击式手工运维（Click-Ops） |
| Configuration Drift | 配置漂移 |
| Source of Truth | 可信事实源 |
| Shift security left | 安全左移 |
| Obfuscation | 混淆 / 编码混淆，不是加密 |
| Verbose Errors | 详细错误信息 |
| Image Signing / Attestation | 镜像签名 / 证明（Attestation） |
| Supply Chain Attack / Base Image | 供应链攻击 / 基础镜像 |
| Crypto-mining | 加密货币挖矿 |

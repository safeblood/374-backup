以下为基于当前笔记本中三套题库（`001_Practice_Test_1.md`、`002_Practice_Test_2.md`、`004_Practice_Test_4.md`，共 **158 题**）完成的第二遍**“术语与机器可执行性”专项审查 QA 清单**，可直接作为四位独立译者翻译前的校对基线。

---

### 1. 命令、组件、协议与缩写汇总及“绝不翻译”清单

| 类别 | 题库实际出现的条目（附频次/出处示例） | 翻译处理规则 |
| :--- | :--- | :--- |
| **CLI 命令与工具** | `kubectl`（6 次，含 `kubectl get pods`）、`etcdctl`（1 次，`001-Q38`）、`kube-bench`（3 次，`004-Q37`）、`apparmor_parser -q /path/to/profile`（1 次，`001-Q32`）、`ps aux`（2 次，`001-Q46`、`004-Q49`）、`syft` / `trivy`（`001-Q8`）、`Cosign`（`001-Q41`）、`apt` / `yum` / `curl` / `netcat` | **绝不能翻译**。命令、子命令、参数（如 `--privileged`、`anonymous-auth=false`）及路径（`/etc/kubernetes/pki`、`/etc/kubernetes/manifests`、`/var/lib/etcd`、`/etc/shadow`、`/var/run/docker.sock`、`/bin/sh`）必须原样保留在 `<code>` 标签内。 |
| **K8s 核心组件** | `kubelet`（88 次，含 `Kubelet`/`kubelet`）、`kube-apiserver`（9 次）/ API Server（121 次）、`etcd`（87 次）、`kube-proxy`（21 次）、`kube-scheduler`（5 次）、`kube-controller-manager`（3 次）、`kube-system`（8 次） | **绝不能翻译组件二进制名与系统命名空间**。`API Server` 建议统一保留英文；`kube-controller-manager`、`kube-scheduler`、`kube-proxy`、`kubelet`、`etcd` 均保留英文原名。 |
| **容器运行时与底层** | `containerd`（7 次）、`CRI-O`（3 次）、`runc` / `runC`（5 次）、`gVisor`、`Kata Containers`、`Firecracker`、`Envoy`、`AppArmor`（21 次）、`Seccomp`（8 次） | **绝不能翻译**。注意 `001-Q17` 出现小写 `cri-o`、`002-Q26` 出现 `runC`，翻译时保持原文代码/品牌拼写，中文叙述中统一写作 `CRI-O`、`runc`。 |
| **标准接口与架构缩写** | `RBAC`（87 次）、`CNI`（30 次，如 Flannel）、`CRI`（7 次）、`CSI`（5 次）、`OCI`（3 次）、`PSS`（16 次）、`PSA`（13 次）、`PV`（13 次）、`PVC`（7 次）、`PSP`（2 次，`PodSecurityPolicy`） | **绝不能译为纯中文替代缩写**。首次在题干或独立解析中出现时可附中文全称（如 `CNI（容器网络接口）`、`RBAC（基于角色的访问控制）`），后续一律保留英文缩写。 |
| **协议、认证与安全标准** | `mTLS`（24 次）、`TLS`（20 次）、`OIDC`（11 次）、`PKI`（12 次）、`HTTP`/`HTTPS`/`HTTP/2`、`gRPC`、`SAML`、`LDAP`、`IPVS`、`iptables`、`STRIDE`（49 次）、`SBOM`（18 次）、`CIS`（18 次）、`MITRE ATT&CK`（6 次）、`SLSA`（4 次）、`CVE`（4 次）、`IaC`、`OPA`（8 次） | **绝不能翻译缩写本身**。`mTLS` 译为 `双向 TLS（mTLS）` 或直接保留 `mTLS`；`STRIDE`、`SBOM`、`CIS`、`SLSA`、`OIDC`、`PKI` 均保留英文缩写。 |
| **YAML / API 字段与系统组** | `securityContext`、`runAsUser`、`runAsNonRoot`、`readOnlyRootFilesystem`、`allowPrivilegeEscalation`、`privileged`、`capabilities: drop: [ALL]`、`CAP_SYS_ADMIN`、`hostPID`、`hostNetwork`、`hostPath`、`RuntimeClass`、`runtimeClassName`、`appArmorProfile`、`NetworkPolicy`、`podSelector`、`namespaceSelector`、`ipBlock`、`policyTypes`、`Ingress`/`Egress`、`reclaimPolicy`、`persistentVolumeReclaimPolicy`、`Retain`/`Delete`/`Released`、`imagePullSecrets`、`automountServiceAccountToken`、`system:masters`、`system:nodes`、`system:serviceaccounts` | **绝不能翻译**。所有 YAML 键名、枚举值、标签键值对（如 `pod-security.kubernetes.io/enforce: restricted`、`app=backend`、`app=db`、`role: frontend`）及内置用户组必须 100% 保留英文。 |

---

### 2. Kubernetes 核心安全概念统一译名表（含首现附英文规则）

针对专项要求的全部核心概念，逐一核对题库上下文并确定统一译名：

| 英文概念 | 题库出现情况 | 推荐简体中文 | 首现是否附英文 | 语境区分与翻译注意事项 |
| :--- | :--- | :--- | :--- | :--- |
| **`Role` / `ClusterRole`** | `Role` 18 次、`ClusterRole` 19 次（`001-Q27`、`004-Q6`） | `Role` / `ClusterRole` | 直接保留英文（可首现注“命名空间级角色/集群级角色”） | 小写泛指的 `role`（27 次，如 `004-Q12` `role=user`、Cloud IAM roles）译为“角色”；作为 K8s RBAC 资源对象时**必须保留英文**。 |
| **`RoleBinding` / `ClusterRoleBinding`** | `RoleBinding` 26 次、`ClusterRoleBinding` 21 次（`001-Q27/40`、`002-Q44`） | `RoleBinding` / `ClusterRoleBinding` | 直接保留英文 | 保留英文可避免“角色绑定/集群角色绑定”在长句中模糊作用域边界。 |
| **`service account`** | `service account` 10 次、`ServiceAccount` 5 次、`Service Account` 1 次（`001-Q4`、`004-Q33`） | `ServiceAccount`（或“服务账号（`ServiceAccount`）”） | **是**，首现附英文 `ServiceAccount` | 题库混用大小写与空格，四位译者统一在指代 K8s 资源对象时写作 `ServiceAccount`。 |
| **`impersonation` / `impersonate`** | 共 14 次（`002-Q17/21`、`004-Q23/26/42/43/44/47`） | **冒充 / 伪装** | 仅在 `002-Q21` 干扰项 `Impersonation` 处保留或附英文 | **关键发现**：当前题库中 `impersonation` **全部用于 STRIDE 威胁模型的 Spoofing（欺骗/伪装）场景**（如冒充用户、冒充 kubelet、冒充 CEO），**未涉及** RBAC 的 `impersonate` 动词，切勿误译为 RBAC“身份模拟”。 |
| **`securityContext`** | `securityContext` 18 次、`security context` 7 次、`SecurityContext` 1 次（`001-Q6/31/32`、`004-Q30/33`） | 字段写 `securityContext`；概念写“安全上下文（`securityContext`）” | **是**，概念首现附英文 | YAML 字段语境严格保持驼峰 `securityContext`。 |
| **`capability` / `capabilities`** | `capabilities` 22 次、`capability` 8 次（`001-Q2`、`002-Q12`） | **Linux 权能（Capabilities）** / **权能** | **是**，首现附英文 `Capabilities` | 特指 Linux 内核权能（如 `CAP_SYS_ADMIN`、`capabilities: drop: [ALL]`），勿泛译为“能力/功能”。 |
| **`seccomp`** | `seccomp` 4 次、`Seccomp` 4 次（`001-Q2/10/42`、`004-Q10/13`） | `Seccomp`（首现可注“安全计算模式”） | 直接保留 `Seccomp` | `004-Q13` 原文已解释 `Seccomp (Secure Computing Mode)`，译为 `Seccomp（安全计算模式）`。 |
| **`AppArmor`** | `AppArmor` 19 次、`apparmor` 2 次（`001-Q32/42`、`002-Q41`） | `AppArmor` | 直接保留英文 | 配置文件译为“AppArmor 配置文件（profile）”。 |
| **`SELinux`** | **0 次（当前 3 套题库均未出现）** | `SELinux`（若第 3 套出现则保留英文） | 直接保留英文 | 经全库检索，当前 158 题中无 `SELinux` 一词，术语表无需强行扩写。 |
| **`admission`** | `Admission` 52 次、`admission` 26 次（`001-Q2/7/14`、`002-Q10`、`004-Q11`） | **准入**（准入控制 / 准入控制器） | **否**（`PSA`/`ValidatingAdmissionWebhook` 除外） | 切忌译为“接入/入院”。 |
| **`audit`** | `audit` 32 次、`Audit` 14 次、`auditing` 10 次（`001-Q25/49`、`002-Q15/24/39/40`） | **审计**（审计策略 / 审计日志） | 审计级别 `None`/`Metadata`/`Request`/`RequestResponse` 保留英文 | 注意区分动作“审计（auditing）”与配置对象“审计策略（Audit Policy）”。 |
| **`secrets`** | `Secrets` 35 次、`secrets` 17 次、`Secret` 12 次（`001-Q11/30/38`、`002-Q28`、`004-Q6/19`） | K8s 对象保留 `Secret`；泛指机密译“机密信息/敏感凭证” | 直接保留英文 `Secret` | 避免与英文普通名词“秘密”混淆；复数 `Secrets` 在中文里不加“们”。 |
| **`workload`** | `workloads` 32 次、`workload` 10 次（`001-Q43`、`002-Q36`、`004-Q13/14/26`） | **工作负载** | **否** | 固定对应 K8s 标准中文术语“工作负载”。 |
| **`image`** | `image` 90 次、`images` 61 次（`001-Q3/8/9/34/41`） | **镜像**（容器镜像） | **否** | 注意 `image provenance` 译为“镜像来源（可信来源）”，`imagePullSecrets` 保留英文。 |

---

### 3. 原文错误、过时说法、大小写不一致与语义含糊风险清单

> **铁律**：翻译时**不得擅自修改题目逻辑、选项或正确答案**，且**必须保持所有技术符号不变**；对下列原文瑕疵按规则处理并记录在案。

1. **原文拼写与语法错误（翻译时自然顺畅表达，不改变原意）**
   - **`001-Q2` 题干**：`This will helps mitigate which type of risk?`（多出 `-s` 的语法错误 `will helps`）→ 正常译为“这将有助于缓解哪类风险？”。
   - **`001-Q4` Feedback b**：`<p>he CRI (like containerd or CRI-O)...`（漏掉首字母 `T`，原文为 `he CRI`）→ 正常译为“CRI（如 `containerd` 或 `CRI-O`）……”。
   - **`001-Q32` Option d**：`...the AppArmor profile was not loaded into the Linux kernel on the worker node. Reload the profiles`（句末多出未加标点的祈使句残片 `Reload the profiles`）→ 翻译时保留其字面含义“重新加载配置文件”，切勿删改选项原意。
   - **`002-Q17` 题干**：`<p><strong>Question</strong></p>`（缺少冒号）、`002-Q39` 题干 `What is security risk of...`（缺冠词 `a`）、`004-Q23` 题干 `unauthorized modifying the binary`（语法混用）→ 按正常中文语序翻译即可。

2. **HTML 格式与排版隐患（机器可执行性高风险）**
   - **非断行空格（NBSP, `\xa0`）**：共在 **23 题**中检测到 `\xa0`，尤其 **`001-Q31`** 的 `<pre>` 代码块 `securityContext:\n\xa0 runAsUser: 0` 中包含 `\xa0` 缩进。**QA 要求**：翻译脚本与译者严禁改动 `<pre>` 和 `<code>` 内部的空白字符，防止破坏 YAML 缩进或 HTML 解析。
   - **重复题目**：全库存在 **3 组完全重复题干**：`001-Q12 == 001-Q44`、`002-Q3 == 002-Q32`、`001-Q10 == 004-Q10`。**QA 要求**：四位译者必须确保这 3 组重复题目的中文译文完全一致，避免同库不同译。

3. **过时说法与版本演进（按原文如实翻译，不擅自“纠错”）**
   - **`PodSecurityPolicy` (PSP)**：`001-Q10/17`、`002-Q45`、`004-Q10` 均提及已弃用/移除的 `PodSecurityPolicy (PSP)`（Kubernetes 1.25 已正式移除），题干与解析本身已标注其“deprecated（已弃用）”属性，译为“`PodSecurityPolicy`（PSP，已弃用）”。
   - **`kubelet` 只读端口 `10255`**：`002-Q2` Option d 提及 `Read-Only port 10255`，解析称其为“legacy insecure port（遗留的不安全端口）”，如实翻译即可。
   - **`AppArmor` 字段演进**：`001-Q32` Feedback a 提到“modern KCSA questions reflect the move to the `appArmorProfile` field”（对应 K8s 1.30+ GA 字段），而 Feedback b 提及 `AppArmor` feature gate，译者需如实保留 `appArmorProfile` 与 `AppArmor` 字样，不可自行改写技术结论。

4. **大小写与格式不统一（英文原文混用，中文译文需拉齐）**
   - **`etcd`**：原文混用 `etcd`（59）、`Etcd`（27）、`ETCD`（1，`002-Q28`）→ 中文统一写 **`etcd`**。
   - **`kubelet`**：原文混用 `Kubelet`（64）、`kubelet`（24）→ 中文统一写 **`kubelet`**（句首除外或全小写加代码样式）。
   - **`API server`**：原文混用 `API server`（73）、`API Server`（48）、`apiserver`（11）→ 中文统一写 **`API Server`**（命令行/二进制名处保留 `kube-apiserver`）。
   - **`kube-proxy` / `runc` / `CRI-O` / `Pod`**：原文混用 `kube-proxy`/`Kube-proxy`/`Kube-Proxy`、`runc`/`runC`、`CRI-O`/`cri-o`、`Pod`/`pod`、`NetworkPolicy`/`NetworkPolicies`/`Network Policies` → 中文叙述中统一规范为 **`kube-proxy`**、**`runc`**、**`CRI-O`**、**`Pod`**、**`NetworkPolicy`**（泛指网络策略时译“网络策略”）。

---

### 4. 最终术语表编辑原则（面向四位独立译者）

为保证四位独立译者产出的四套题库译文高度一致且可直接通过机器 QA，最终定稿术语表应遵循以下 **4 条编辑原则**：

1. **按“出现频次 × 误译/改答案风险”双维度排序**
   - **P0 级（高频 + 高风险，必须强制锁定）**：`RBAC`（87）、`Pod`（301）、`etcd`（87）、`kubelet`（88）、`API Server`（121）、`NetworkPolicy`（76）、`Secret`（74）、`securityContext`（27）、`Role`/`ClusterRole`/`RoleBinding`/`ClusterRoleBinding`（84）、`system:masters`（14）、`Node Authorizer`、`PSS`/`PSA`、`STRIDE`（49）、`mTLS`/`TLS`（44）。
   - **P1 级（中频 + 固定搭配，统一译法）**：`Control Plane`（控制平面）、`Least Privilege`（最小权限）、`Encrypted at rest`（静态加密）、`Blast Radius`（爆炸半径）、`Lateral Movement`（横向移动）、`Default Deny`（默认拒绝）、`RuntimeClass`、`gVisor`/`Kata Containers`、`AppArmor`/`Seccomp`、`SBOM`、`Audit Policy`。
   - **P2 级（低频专有名词，原样保留）**：`kube-bench`、`syft`、`trivy`、`Cosign`、`SLSA`、`apparmor_parser`、`etcdctl`、`169.254.169.254`。

2. **精简冗余，删除“无需规定”的通用词**
   - 删除纯通用英语词汇或业界无歧义词汇（如 `CPU`、`RAM`、`IP`、`URL`、`PDF`、`UI`、`GUI`、`USB`、`CEO`、`QA`、`AWS`/`EKS`/`GKE`/`AKS`、`Docker`、`Linux`、`S3`），避免术语表臃肿导致译者检索效率下降。
   - 删除当前题库**未实际出现**的术语（如 `SELinux`、`OPA Gatekeeper` 具体 CRD 名等），做到“题库有什么，表里锁什么”。

3. **补充此前易遗漏的高频/关键条目**
   - 确保补全题库中实际存在但初版易漏的条目：`NodeRestriction`（`001-Q16`）、`ValidatingAdmissionWebhook`（`004-Q11`）、`Static Pod`（`002-Q6/36`）、`Metadata Server`（`001-Q33`、`002-Q33`）、`reclaimPolicy` / `Retain` / `Delete` / `Released`（`004-Q53/54`）、`Static Code Analysis` vs `Vulnerability Scanning`（`004-Q56`）、`Soft vs Hard Multi-tenancy`（`002-Q38`）。

4. **机器可执行（Machine-Checkable）格式约束**
   - 术语表采用**唯一映射（1 对 1）**，禁止给出“A 或 B 均可”的模棱两可译法（例如“静态加密”不能同时允许“静止加密”）。
   - 翻译完成后可用正则脚本自动扫描 QA：检查所有 `<code>...</code>`、`<pre>...</pre>`、`\xa0` 数量是否与英文原文件完全一致；检查 `API Server`、`etcd`、`kubelet`、`ServiceAccount`、`RoleBinding`、`ClusterRoleBinding` 等锁定词是否被意外汉化；检查 3 组重复题干译文是否 100% 相同。

---

💡 下一步我可以为你直接生成一份**精简版机器可校验术语映射表（JSON/CSV 规格）**或一份**正则 QA 校验脚本逻辑说明**，方便你在四位译者交付 HTML 后一键跑自动化一致性检查。需要我继续输出哪一项？

## NotebookLM references


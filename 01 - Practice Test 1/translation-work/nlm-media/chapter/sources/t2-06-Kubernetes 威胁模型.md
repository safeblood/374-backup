# KCSA Practice Test 2 · Kubernetes 威胁模型 题目讲解材料

> 来源：KCSA Practice Test 中文题库（Kubernetes Threat Model）。本组共 **1 题**，每题含题干、选项、正确答案、逐项解析与知识点详解。

## 本组题目清单

- T2-Q23：Kubernetes 攻击生命周期的哪个阶段涉及“持久化”（Persistence）？

---

## 逐题内容

### T2-Q23（单选）

**题目**：Kubernetes 攻击生命周期的哪个阶段涉及“持久化”（Persistence）？

- a. 攻击者扫描开放端口。
- b. 攻击者安装后门（如 cron 作业或 Deployment），以便稍后重新获得访问权限。
- c. 攻击者窃取敏感文件。
- d. 攻击者使服务器崩溃

**正确答案**：b

**逐项解析（选项反馈）**：
- a: 这属于侦察（Reconnaissance）或发现（Discovery）阶段。它是用于查找漏洞的初始步骤，而不是维持访问权限的方法。
- b: 持久化是关于留在环境“内部”。通过创建 cron 作业、新的 Deployment 或流氓 SSH 密钥，攻击者确保即使其初始入口点被修复，他们仍有永久重新进入的途径。
- c: 
- d: 这可能属于拒绝服务。使服务器崩溃通常不利于持久化，因为这会引起注意，并可能破坏攻击者的访问权限。

**知识点详解**：复习攻击生命周期时（通常映射到 MITRE ATT&CK® for Containers 框架），可以将其视为一系列按时间顺序排列的步骤：
初始访问（Initial Access）：他们如何进入（例如，被攻陷的 UI 或泄露的 Kubeconfig）。
执行（Execution）：在容器内运行恶意代码。
持久化（Persistence）：建立“根基”。在 K8s 中，这通常意味着创建 Kubernetes Job、CronJob 或修改 DaemonSet，以便他们的代码始终在集群的某个地方运行。
权限提升（Privilege Escalation）：从标准用户转变为集群管理员（例如，利用存在漏洞的服务账户）。
横向移动（Lateral Movement）：从一个 Pod 跳到另一个 Pod，或从容器跳到底层节点。

---

请对当前题库做第二遍“术语与机器可执行性”专项审查，输出可直接用于翻译前 QA 的中文清单：
1. 汇总题库中所有 kubectl、kubelet、containerd、CRI、CSI、CNI、RBAC、TLS、OCI 等相关命令、组件、协议或缩写；说明哪些绝不能翻译。
2. 提取所有值得统一译名的 Kubernetes 安全概念，给出推荐中文与第一次出现时是否附英文。尤其检查 Role/ClusterRole、RoleBinding/ClusterRoleBinding、service account、impersonation、securityContext、capability、seccomp、AppArmor、SELinux、admission、audit、secrets、workload、image 等。
3. 找出题库原文中存在的错误、过时说法、大小写/拼写不一致或语义含糊处。翻译时不得擅自修正答案，但必须保持技术符号不变并单独列出风险。
4. 给出最终术语表的编辑原则：按题库使用频率和翻译风险排序，删除不必要术语，保留关键术语并补充任何遗漏。目标是让后续四个独立翻译者产出一致译文。
只使用题库内容；不要修改题目、选项或正确答案。
# KCNA · App Delivery（应用交付）

> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。
> 本域包含 12 张原子知识卡片、24 道真题（含全部 4 个选项的逐项解析）。

## 第一部分：原子知识卡片

### Argo CD ApplicationSet

# Argo CD ApplicationSet · Argo CD ApplicationSet

> [!abstract] 一句话定义
> ApplicationSet 是 Argo CD 的声明式控制器，通过模板与 generators 按集群、环境或目录等维度批量生成并管理多个 Application，实现规模化 GitOps 持续交付。

## 核心要点
- 在 Git 中维护一份 ApplicationSet 声明，控制器持续监控并按模板生成多个 Argo CD `Application`，无需逐个手工创建。
- 常用 `List`、`Git`、`Cluster` 等 generators 提供参数；也可用 Matrix 组合多个 generator 的维度，例如环境与目标集群。
- 每个生成的 Application 仍拥有独立同步、漂移检测、审计和健康状态能力，可将同一应用一致交付到多个受管集群。
- 多环境晋级通过更新或合并 Git 实现。与 Helm 组合时，生成的 Application 使用 `spec.source.helm` 复用同一 Chart，并引用不同 `values.yaml`，让 `dev`、`staging`、`prod` 使用不同参数。
- ApplicationSet 负责生成和管理 Application，Helm 负责 Chart 模板渲染；它不会替用户把渲染结果回写 Git，也不依赖开发机安装 Helm CLI。
- 普通 Application 的 `destination` 需要显式目标；跨集群、跨环境批量生成正是 ApplicationSet 的价值。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - CronJob 定时运行 `kubectl apply` 是命令式自动化，不具备 ApplicationSet 的声明式生成和持续调和能力。
> - Argo CD Project 用于应用分组与权限边界，cluster secret 用于集群认证，都不是持续同步的触发器。
> - 安装 controller 或手工创建单个 Application 不是“使用 ApplicationSet 部署多个应用”的答案；直接 `helm upgrade` 也会绕过 Argo CD 的 GitOps 状态管理。
> - “Helm generator”不能理解为 ApplicationSet 替代 Helm 渲染；核心仍是生成多个 Helm 应用定义并复用 Chart/values。

## 知识图谱关联
- **基础依赖**：[[GitOps]] — ApplicationSet 延续仓库驱动、自动同步和漂移检测原则。
- **相关概念**：[[Helm]] — 生成 Application 时可复用 Chart 并按环境选择 values。
- **相关概念**：[[Kubernetes Labels and Selectors]] — 集群与资源标签可作为生成和筛选目标的依据。
- **易混对比**：[[CronJob and Job]] — 定时执行命令不等同于声明式批量应用交付。

## 相关题目（共 6 题）
- [[01 - KCNA Practice Exam 1#Question 34|Exam 1 Q34]]：选择使用 ApplicationSet 实现持续部署的声明式配置方式。
- [[02 - KCNA Practice Exam 2#Question 37|Exam 2 Q37]]：理解单一 Chart 多 values 文件如何生成三套环境应用。
- [[02 - KCNA Practice Exam 2#Question 39|Exam 2 Q39]]：比较 ApplicationSet 与逐环境手工维护 Application 的规模化收益。
- [[04 - KCNA Practice Exam 4#Question 35|Exam 4 Q35]]：识别 Git 声明变更驱动自动同步的 ApplicationSet 配置要素。
- [[04 - KCNA Practice Exam 4#Question 37|Exam 4 Q37]]：选择无需人工干预即可跨受管集群一致部署的应用配置。
- [[05 - KCNA Practice Exam 5#Question 15|Exam 5 Q15]]：选择用 ApplicationSet 管理多个 Argo CD 应用的推荐方案。

### Helm

# Helm · Helm Kubernetes 包管理器

> [!abstract] 一句话定义
> Helm 是 Kubernetes 的应用包管理器，通过 Chart 封装模板、默认参数和依赖，并提供 Release 的安装、升级、回滚与卸载能力。

## 核心要点
- Chart 使用 Go templates 组合 Kubernetes manifests，把应用资源及可复用配置打包，减少手工维护大量 YAML 的工作，并支持依赖管理与可复现交付。
- Chart 目录中：`values.yaml` 保存默认配置；`Chart.yaml` 保存名称、版本、依赖等元数据；`templates/` 保存资源模板；`requirements.yaml` 是 Helm 2 的依赖文件，Helm 3 已弃用。
- 安装和升级时可使用 `--values`/`-f` 叠加 values 文件，或用 `--set` 覆盖单个值；同一份 Chart 因而能复用到多个环境。
- Release 是 Chart 在集群中的已安装实例。常用生命周期命令包括 `helm upgrade`、`helm rollback`、`helm history` 和 `helm uninstall`。
- Helm 3 标准卸载命令为 `helm uninstall <release>`，会删除该 Release 管理的资源；`helm rollback <release> <revision>` 只回退版本，`helm history` 仅查看历史。

```bash
helm upgrade --install api ./api-chart -f values-prod.yaml
helm rollback api 2
helm uninstall api
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 默认定制配置存放在 `values.yaml`，不是 `templates/service.yaml`、`Chart.yaml` 或旧的 `requirements.yaml`。
> - Helm 3 不用 `helm delete` 或 `helm delete --purge` 管理删除；`helm purge`、`helm destroy` 也不是有效的标准卸载命令。
> - `helm rollback` 不是卸载，`helm upgrade` 不是删除，`helm history` 不改变集群。
> - kubectl 是通用集群客户端，Docker Compose 面向多容器 Docker 应用，Kubernetes Dashboard 是 Web 界面；它们都不等同于 Helm 的包与 Release 管理。
> - Helm 不负责集群性能监控，也不是专门的网络策略编辑器。

## 知识图谱关联
- **基础依赖**：[[Kubernetes REST API and Manifests]] — Chart 模板最终渲染为 Kubernetes 资源清单。
- **相关概念**：[[Kustomize]] — 两者都能支持多环境配置，但参数化与补丁机制不同。
- **相关概念**：[[Argo CD ApplicationSet]] — 可生成复用同一 Chart 和不同 values 的多个应用。
- **易混对比**：[[GitOps]] — Helm 负责包与 Release，GitOps 工具负责仓库到集群的持续同步。

## 相关题目（共 5 题）
- [[02 - KCNA Practice Exam 2#Question 57|Exam 2 Q57]]：识别 Helm Chart 中保存默认且可定制配置的 `values.yaml`。
- [[03 - KCNA Practice Exam 3#Question 40|Exam 3 Q40]]：考查 Helm 的 Chart 包管理器定位。
- [[03 - KCNA Practice Exam 3#Question 42|Exam 3 Q42]]：选择 Helm 3 删除 Release 的命令。
- [[04 - KCNA Practice Exam 4#Question 57|Exam 4 Q57]]：区分 `helm uninstall` 与回滚、升级和历史查询命令。
- [[05 - KCNA Practice Exam 5#Question 58|Exam 5 Q58]]：识别用于安装和管理 Kubernetes 应用的 Helm。

### GitOps

# GitOps · GitOps 声明式交付

> [!abstract] 一句话定义
> GitOps 以版本控制的源代码仓库作为基础设施和应用期望状态的唯一权威来源，由自动化控制器持续将实际运行状态调和到声明式目标状态。

## 核心要点
- 将 Kubernetes manifests、Helm/Kustomize 配置及环境差异存入 Git，通过提交、评审和合并记录可追溯的变更过程。
- 调和控制器持续比较 Git 中的 `desired state` 与集群 `live state`，自动部署变更、检测漂移，并可按策略修复手工造成的差异。
- 交付流程自动化、可审计且一致；晋升环境通常通过修改或合并 Git 内容完成，而不是绕过仓库直接改集群。
- **Argo CD** 提供 Web UI 和多应用管理，**Flux** 以模块化控制器和 GitOps Toolkit 实现持续同步；两者都是 CNCF 生态中的 GitOps 持续交付工具。
- Git 保存与自动同步属于正确实践，而绕过流程手工执行 `kubectl` 修改生产资源违背 GitOps 原则并可能造成状态漂移。
- CI 负责频繁集成、构建和测试，CD 可泛指自动交付；持续交付本身并不必然以 Git 仓库为唯一事实来源。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - GitOps 不只是“把 YAML 放进 Git”，还包含声明式状态、自动同步与持续调和。
> - IaC 是更广的基础设施代码化方法；GitOps 特指以版本化仓库为权威状态并自动交付的运行模式。
> - Helm 是应用包管理器，Git 是版本控制工具；单独使用二者不会自动保持集群与仓库同步。
> - Jenkins X 偏流水线，Ansible 偏配置管理，Istio/Cilium 与 Prometheus/Fluent Bit 则分别承担网络、安全、监控或日志职责。

## 知识图谱关联
- **基础依赖**：[[Infrastructure as Code (IaC)]] — GitOps 常以代码化、声明式资源作为交付基础。
- **相关概念**：[[Argo CD ApplicationSet]] — 用生成器规模化创建和同步多个 Argo CD Application。
- **相关概念**：[[Flux and GitOps Toolkit]] — 提供 Flux 的持续同步能力与可组合 API。
- **易混对比**：[[CI-CD Pipelines and Jenkins]] — 流水线偏构建测试交付，不等同于持续状态调和。

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 36|Exam 1 Q36]]：识别以版本控制仓库为唯一权威来源的交付方法。
- [[03 - KCNA Practice Exam 3#Question 26|Exam 3 Q26]]：考查面向 Kubernetes GitOps 持续交付的 CNCF 工具。
- [[03 - KCNA Practice Exam 3#Question 54|Exam 3 Q54]]：识别能让集群自动与 Git 仓库同步的工具。
- [[05 - KCNA Practice Exam 5#Question 17|Exam 5 Q17]]：判断绕过 GitOps 流程直接修改集群的矛盾做法。

### Site Reliability Engineering (SRE)

# Site Reliability Engineering (SRE) · 站点可靠性工程（SRE）

> [!abstract] 一句话定义
> SRE（Site Reliability Engineering，站点可靠性工程）以软件工程方法自动化运维，通过可靠性目标、监控和事件响应在系统稳定性与迭代速度之间取得平衡。

## 核心要点
- SRE 角色关注系统可靠性、可用性和快速恢复，通常负责创建并执行事件管理流程，以缩短检测、缓解和恢复时间。
- 通过实施并持续调优健康监控、阈值与告警规则，在异常演变为重大故障前通知和处置问题。
- 使用 SLI（实际测量指标）、SLO（期望可靠性目标）和 SLA（对服务承诺及违约后果的协议）定义并管理服务等级。
- 强调自动化、错误预算思维和持续改进，避免把全部时间投入重复手工运维。
- 与云工程师、架构师、开发者及产品经理协作，但网络拓扑设计、前端 UI 开发和市场调研不是其核心职责；FinOps 的成本治理也与 SRE 的可靠性目标不同。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - SRE 是 Site Reliability Engineering，不是 Systematic Review Engineering、Software Runtime Environment 或 Service Resource Engineering。
> - DevOps 工程师更偏交付流程协作，云架构师偏系统设计，系统管理员偏日常安装配置；SLI/SLO/SLA 体系管理是 SRE 的典型职责。
> - 事件管理与告警调优属于可靠性工作，但成本优化、商业需求和市场研究应分别由相应角色负责。

## 知识图谱关联
- **基础依赖**：[[Cloud Native Observability]] — 日志、指标和链路追踪为健康度量与事件定位提供数据。
- **相关概念**：[[Prometheus]] — 支撑 SLI 计算、告警和可靠性趋势观测。
- **相关概念**：[[Deployment Rollout Monitoring]] — 发布进度与失败反馈是变更风险控制的一部分。
- **易混对比**：[[FinOps]] — FinOps 聚焦云成本与财务 ROI，SRE 聚焦可靠性工程。

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 33|Exam 1 Q33]]：识别负责建立并执行事件管理流程的 SRE 角色。
- [[02 - KCNA Practice Exam 2#Question 56|Exam 2 Q56]]：考查 SRE 的全称及自动化、持续改进的学科定位。
- [[03 - KCNA Practice Exam 3#Question 53|Exam 3 Q53]]：识别 SRE 的健康监控与告警阈值调优职责。
- [[04 - KCNA Practice Exam 4#Question 56|Exam 4 Q56]]：识别负责 SLA、SLI 和 SLO 管理的 SRE 角色。

### CI-CD Pipelines and Jenkins

# CI-CD Pipelines and Jenkins · CI/CD 流水线与 Jenkins

> [!abstract] 一句话定义
> CI/CD 流水线以自动化阶段编排构建、测试和交付过程，Jenkins 则是可通过插件驱动此类流水线的广泛使用的开源自动化服务器。

## 核心要点
- 流水线把构建、单元/集成测试、镜像打包、制品发布和部署等步骤标准化，减少手工操作并提高交付的一致性与效率。
- Jenkins 可编排这些阶段，并通过插件与版本库、容器构建工具、Kubernetes 及通知系统集成。
- CI 强调频繁合并代码并自动验证，CD 强调可重复、自动化的交付与发布；部署到生产后可以接入 GitOps 同步工具。
- Serverless 是运行与计费模型，微服务是架构风格；Kubernetes、Docker 和 Git 分别负责编排、容器打包和版本控制，都不等同于完整的构建—测试—部署自动化流水线。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Jenkins 是自动化服务器和流水线工具，不是代码仓库、容器运行时或集群编排器。
> - “自动交付”不一定代表每次变更都无条件发布到生产；持续交付与持续部署应依据发布审批和自动化策略区分。
> - 直接由流水线 `helm upgrade` 可以完成部署，但与 GitOps 的持续调和、漂移检测和审计机制并不相同。

## 知识图谱关联
- **基础依赖**：[[Continuous Integration (CI)]] — 流水线的构建、测试与频繁集成通常由 CI 阶段承担。
- **相关概念**：[[Docker Multistage Builds]] — 可在流水线的构建阶段生成精简、可复现的容器镜像。
- **相关概念**：[[Argo CD ApplicationSet]] — 接收流水线更新的 Git 声明并自动完成多应用同步。
- **易混对比**：[[GitOps]] — 持续状态调和不能简单等同于传统 CI/CD 流水线。

## 相关题目（共 2 题）
- [[02 - KCNA Practice Exam 2#Question 2|Exam 2 Q2]]：选择适合自动化构建、测试和部署的 CI/CD 流水线方法。
- [[02 - KCNA Practice Exam 2#Question 36|Exam 2 Q36]]：识别广泛用于自动化软件交付的 Jenkins。

### Argo Workflows

# Argo Workflows · Argo Workflows

> [!abstract] 一句话定义
> Argo Workflows 是运行于 Kubernetes 的工作流编排引擎，用声明式步骤图表达复杂并行任务、依赖关系及条件、循环和重试逻辑。

## 核心要点
- 使用 YAML 或 JSON 定义多步骤工作流，步骤和 DAG 可以表达顺序依赖、并行执行与复杂流程控制。
- 每个任务在 Kubernetes 中作为容器/Pod 运行，适合数据处理、CI、模型训练和多阶段批处理。
- 支持条件、循环、重试、超时与制品传递等能力，相比单个 Job 更适合复杂工作流。
- 它与 Argo CD 同属 Argo 项目生态，但前者编排计算工作流，后者负责 GitOps 应用交付。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Kubernetes Job 适合运行至完成的批任务，但不专长于复杂多步骤、并行和条件工作流。
> - Helm 是应用包管理器，Prometheus 是指标监控系统，均不承担工作流编排。
> - Argo Workflows 不是 Argo CD ApplicationSet 的别名，也不负责 Git 仓库持续同步。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Pod]] — 工作流任务通常以容器和 Pod 形式执行。
- **易混对比**：[[CronJob and Job]] — Job 面向运行至完成的单一或简单并行批任务。
- **相关概念**：[[Argo CD ApplicationSet]] — 同属 Argo 生态但分别负责工作流与应用交付。
- **易混对比**：[[Helm]] — Chart 管理应用安装，不编排复杂任务步骤。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 5|Exam 5 Q5]]：识别用于编排 Kubernetes 复杂并行工作流与批任务的 Argo Workflows。

### Blue-Green Deployment

# Blue-Green Deployment · 蓝绿部署（Blue-Green Deployment）

> [!abstract] 一句话定义
> 蓝绿部署通过并行维护旧版本与新版两套完整环境，在新版本验证后一次性切换流量，以实现接近零停机的发布和快速回切。

## 核心要点
- 通常 Blue 承载当前生产流量、Green 运行待发布版本；先在 Green 中完成独立验证，再把入口流量整体切到 Green。
- 若新版本出现严重问题，可将流量切回仍保留的 Blue，回滚路径清晰且通常无需重新发布。
- 核心机制是环境冗余和整体流量切换，而非按用户比例逐步灰度，也不是依赖应用运行时功能开关。
- 数据库结构变更、会话兼容和双环境数据一致性需要额外设计，蓝绿部署本身不会自动解决这些问题。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 自动扩缩容用于应对负载变化，不是蓝绿部署的定义特征。
> - Feature Flags 可在运行时开关功能，A/B Testing 用于比较功能效果，都不等同于双环境整体切换。
> - 蓝绿与金丝雀都支持渐进式风险控制，但金丝雀强调小流量逐步放大，蓝绿强调验证后的整体切换。

## 知识图谱关联
- **基础依赖**：[[Deployment]] — Kubernetes 工作负载可作为蓝绿环境的运行载体。
- **易混对比**：[[Canary Deployment]] — 金丝雀按小比例流量逐步验证，蓝绿通常整体切换。
- **相关概念**：[[Kubernetes Gateway API]] — 可配合网关与路由策略完成入口流量切换。
- **相关概念**：[[Site Reliability Engineering (SRE)]] — 通过指标验证发布并控制回滚风险。

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 19|Exam 3 Q19]]：识别零停机蓝绿部署中双环境验证后整体切换流量的特征。

### Canary Deployment

# Canary Deployment · 金丝雀发布（Canary Deployment）

> [!abstract] 一句话定义
> 金丝雀发布先让少量真实流量进入新版本，并依据错误率、延迟等指标逐步扩大比例，在控制爆炸半径的同时完成无停机升级。

## 核心要点
- 同时保留稳定版与 Canary 版本，通过流量分配把一小部分用户请求路由到新版本。
- 持续监控错误率、延迟、饱和度和业务指标；验证正常才逐步提高流量，异常则停止扩量或回退。
- 流量比例可通过 Service 路由、服务网格、Gateway API/Ingress 控制器或发布自动化工具实现，**不强制要求多个 Ingress Controller**。
- 目标是在最小化受影响用户范围的前提下尽早发现真实生产问题，而非向所有节点一次性并行全量更新。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 全集群重启或全量并行部署无法保留小范围验证能力。
> - A/B 测试侧重比较功能或用户体验，多 Ingress 也不是 Canary 的必要条件。
> - 蓝绿部署通常验证后整体切流量，Canary 则强调“小流量 + 指标驱动 + 逐步扩量”。

## 知识图谱关联
- **易混对比**：[[Blue-Green Deployment]] — 通过双环境整体切换而非持续小比例灰度。
- **相关概念**：[[Rolling Update and Rollback]] — Kubernetes 原生滚动更新并不自动提供按业务指标控制的金丝雀策略。
- **相关概念**：[[Service Mesh]] — 可提供细粒度流量切分、指标采集和自动回滚支撑。
- **相关概念**：[[Kubernetes Gateway API]] — 可参与南北向入口的流量路由。

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 20|Exam 4 Q20]]：识别成功金丝雀发布所需的少量流量验证与逐步扩量能力。

### Continuous Integration (CI)

# Continuous Integration (CI) · 持续集成（CI）

> [!abstract] 一句话定义
> 持续集成是开发者频繁将代码变更合并到共享仓库，并由自动化构建和测试持续验证代码库质量与集成正确性的实践。

## 核心要点
- “Integration（集成）”特别强调把多位开发者的变更频繁合入共享代码库，而不是长期维护难以合并的孤立分支。
- 每次或频繁提交触发自动构建、静态检查和测试，以便尽早发现代码冲突、集成缺陷和功能回归。
- 小批量、频繁集成缩短反馈周期，降低后期一次性大规模合并的风险。
- CI 关注代码库的持续验证；把各交付阶段无缝串联属于更广的持续交付，自动把制品发布到目标环境则更偏持续部署。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 不要把 CI 与 CD 的流水线编排或生产自动发布混为一谈。
> - “最终产品功能合并”不是 CI 的独特定义；核心是频繁代码集成和自动化验证。
> - CI 成功通过测试并不必然意味着已经完成部署。

## 知识图谱关联
- **基础依赖**：[[CI-CD Pipelines and Jenkins]] — 自动化服务器负责触发并编排 CI 构建测试。
- **相关概念**：[[GitOps]] — CI 可更新 Git 中的发布版本，再由 GitOps 控制器完成交付。
- **易混对比**：[[Traditional CI-CD Pipeline]] — 流水线包含 CI 之外的交付、部署等更广阶段。

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 18|Exam 4 Q18]]：考查 CI 中“集成”对频繁合并代码到共享仓库的强调。

### Flux and GitOps Toolkit

# Flux and GitOps Toolkit · Flux 与 GitOps Toolkit

> [!abstract] 一句话定义
> Flux 是基于 GitOps Toolkit 构建的 CNCF GitOps 持续交付产品，而 GitOps Toolkit 提供可组合的 API 与专用控制器，用于构建 GitOps 系统及自定义集成。

## 核心要点
- Flux 以 Git 为期望状态来源，通过持续同步控制器让 Kubernetes 集群状态向仓库声明收敛。
- GitOps Toolkit 将源管理、调和、通知等能力拆分为可组合 API 和工具，便于扩展 GitOps 系统，而不只是一套固定的流水线。
- Flux 与 Argo CD 都能实践 GitOps，但产品架构、控制器实现和运维界面不同，不能把二者混为一谈。
- 选择 Flux 时关注的是它自身的持续交付与模块化生态，而非简单等同于 Helm 或通用 CI 工具。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Argo CD 同样是声明式 GitOps 工具，但不是用 GitOps Toolkit 构建的。
> - Jenkins X、Spinnaker 等偏流水线式 CI/CD，不属于本题所指的 GitOps Toolkit 产品。
> - GitOps Toolkit 是构建可组合 GitOps 系统的组件体系，不是某个云厂商的托管服务。

## 知识图谱关联
- **基础依赖**：[[GitOps]] — Flux 与 Toolkit 都围绕声明式状态和持续调和展开。
- **易混对比**：[[Argo CD ApplicationSet]] — 代表 Argo 生态的批量应用交付，与 Flux 产品体系不同。
- **易混对比**：[[Traditional CI-CD Pipeline]] — 传统流水线不必然提供 Git 状态持续调和。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 19|Exam 5 Q19]]：识别基于 GitOps Toolkit 构建的 Flux 产品。

### Infrastructure as Code (IaC)

# Infrastructure as Code (IaC) · 基础设施即代码（IaC）

> [!abstract] 一句话定义
> IaC（Infrastructure as Code）是以代码定义、管理和供给基础设施的方法，使环境配置可版本化、可重复并可通过自动化流程交付。

## 核心要点
- 用声明式或命令式代码描述网络、计算、集群及中间件等基础设施，减少控制台手工操作带来的不一致与人工差错。
- 代码进入版本控制后可评审、审计、回滚和协作，并支持不同环境按统一基线重复构建。
- 自动化工具负责计划、供给和变更，持续改进与配置漂移治理可进一步保证实际状态符合代码定义。
- 在 Kubernetes 交付中，IaC 常负责集群与底层资源，应用清单、GitOps 工具则负责集群内工作负载，两者可组合但范围不同。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - IaC 是 **Infrastructure as Code**，不是 Internet and Connectivity、Integrated Application Control 或 Information and Compliance。
> - IaC 不等同于 GitOps：GitOps 强调以版本化仓库为声明式状态的唯一事实来源并由工具持续调和，范围比 IaC 更聚焦。
> - 把资源写成脚本或清单只是形式之一；能否版本控制、重复执行和自动化管理，才是 IaC 的核心价值。

## 知识图谱关联
- **基础依赖**：[[GitOps]] — 常以 Git 中的 IaC 和应用声明驱动自动调和。
- **相关概念**：[[Platform Engineers]] — 负责建设并维护可供开发者使用的底层平台。
- **易混对比**：[[Helm]] — Helm 管理 Kubernetes 应用包，不是通用基础设施供给工具。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 31|Exam 1 Q31]]：考查 IaC 的英文全称及其在云原生与 DevOps 中的含义。

### Kustomize

# Kustomize · Kustomize 多环境配置管理

> [!abstract] 一句话定义
> Kustomize 通过 base、overlays 和 patches 在不修改公共基础清单的情况下叠加环境特定变更，是 Kubernetes 原生的无模板配置定制工具。

## 核心要点
- `base` 保存可复用的基础资源清单，`overlays` 为开发、预生产和生产等环境引用 base 并叠加差异。
- 可通过 patches、资源替换、公共标签/注解和名称前缀等定制最终清单，通常以 JSON Patch 或战略合并补丁表达增量修改。
- 渲染结果可使用 `kubectl kustomize` 预览，或通过 `kubectl apply -k` 直接应用，便于评审和保持声明式工作流。
- 与 Helm 相比，Kustomize 不依赖 Go templates 和 values 参数替换；它通过“公共 base + 环境 overlay”组织差异。
- 两者都原生支持多环境部署，选型重点是无模板补丁机制还是可复用 Chart 的参数化包管理。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 不要颠倒机制：Helm 主要用 values 参数化模板，Kustomize 主要用 overlays 和 patches，而非手动给 Helm 打补丁。
> - Kustomize 的 overlay 需要显式定义，并非自动发现环境；base 被复用时也不应直接为每个环境复制修改。
> - Kustomize 与 Helm 都能渲染多环境清单，但 Kustomize 不是 Chart 包管理器。

## 知识图谱关联
- **基础依赖**：[[Kubernetes REST API and Manifests]] — overlays 最终组合并定制标准 YAML 清单。
- **相关概念**：[[Helm]] — 以 values 和 Go templates 实现另一种多环境配置方式。
- **相关概念**：[[GitOps]] — base/overlay 可纳入 Git，由同步工具持续应用。
- **易混对比**：[[Argo CD ApplicationSet]] — ApplicationSet 负责批量生成应用，Kustomize 负责单份清单的环境定制。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 56|Exam 1 Q56]]：区分 Helm 的 values 模板替换与 Kustomize 的 overlay/补丁机制。

## 第二部分：真题与逐项解析

### 01 - KCNA Practice Exam 1 · Question 31
## Question 31

> [!question] Q31 · Cloud Native App Delivery / App Delivery
> What does IaC stand for in the context of cloud computing and DevOps?
>
> - [ ] A. Internet and Connectivity
> - [ ] B. Infrastructure as Code
> - [ ] C. Integrated Application Control
> - [ ] D. Information and Compliance

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Infrastructure as Code (IaC)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Infrastructure as Code**
>
> - **A. Internet and Connectivity** ❌ The correct answer is `Infrastructure as Code`. This option is incorrect because it refers to a completely unrelated concept. Internet and Connectivity (IaC) does not relate to cloud computing or DevOps in this context.
> - **B. Infrastructure as Code** ✅ This is the correct answer. Infrastructure as Code (IaC) is a key concept in cloud computing and DevOps that involves managing and provisioning infrastructure through code, rather than manual processes. IaC allows for version control, repeatability, and automation of infrastructure configurations.
> - **C. Integrated Application Control** ❌ The correct answer is `Infrastructure as Code`. This option is incorrect because it refers to a different concept altogether. Integrated Application Control (IaC) does not relate to the management of infrastructure in cloud computing or DevOps.
> - **D. Information and Compliance** ❌ The correct answer is `Infrastructure as Code`. This option is incorrect because it refers to a completely unrelated concept. Information and Compliance (IaC) does not relate to cloud computing or DevOps in this context.

### 01 - KCNA Practice Exam 1 · Question 33
## Question 33

> [!question] Q33 · Cloud Native App Delivery / App Delivery
> In a cloud-native environment, which persona is typically responsible for the creation and execution of an incident management procedure?
>
> - [ ] A. DevOps Engineer
> - [ ] B. Cloud Architect
> - [ ] C. Site Reliability Engineer (SRE)
> - [ ] D. Security Analyst

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Site Reliability Engineering (SRE)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Site Reliability Engineer (SRE)**
>
> - **A. DevOps Engineer** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a DevOps Engineer is primarily responsible for ensuring the smooth operation of development and operations teams, but they may not be directly involved in incident management procedures. While they might contribute to the creation and execution of such procedures, it's not their primary responsibility.
> - **B. Cloud Architect** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a Cloud Architect is responsible for designing and building cloud computing systems, but they may not be directly involved in incident management procedures. Their focus is on the overall architecture and design of the system, rather than the operational aspects.
> - **C. Site Reliability Engineer (SRE)** ✅ This is the correct answer. A Site Reliability Engineer (SRE) is typically responsible for ensuring the reliability and uptime of a cloud-native environment. As part of this role, they are often involved in creating and executing incident management procedures to minimize downtime and ensure rapid recovery in case of an outage or other incidents.
> - **D. Security Analyst** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a Security Analyst is primarily responsible for identifying and mitigating security threats, but they may not be directly involved in incident management procedures. While they might contribute to the creation and execution of such procedures from a security perspective, it's not their primary responsibility.

### 01 - KCNA Practice Exam 1 · Question 34
## Question 34

> [!question] Q34 · Cloud Native App Delivery / App Delivery
> What configuration approach enables continuous deployment of applications using an Argo CD ApplicationSet?
>
> - [ ] A. Configuring periodic kubectl apply commands through a CronJob resource
> - [ ] B. Setting up Application resources individually for each target cluster environment
> - [ ] C. By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations
> - [ ] D. Creating a Helm chart that installs the ApplicationSet controller with default settings

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations**
>
> - **A. Configuring periodic kubectl apply commands through a CronJob resource** ❌ The correct answer is 'By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations'. This option is incorrect because it relies on imperative, scheduled commands rather than Argo CD's declarative GitOps model. ApplicationSet automates deployments natively without requiring manual kubectl operations or CronJobs.
> - **B. Setting up Application resources individually for each target cluster environment** ❌ The correct answer is 'By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations'. This option is incorrect because manually creating individual Application resources negates the purpose of ApplicationSet, which dynamically generates and manages multiple applications from a single template based on defined generators (e.g., cluster lists, Git directories).
> - **C. By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations** ✅ This is the correct answer. ApplicationSet enables continuous deployment by declaratively defining applications in a YAML manifest stored in Git. Argo CD automatically monitors the Git repository, detects changes to the ApplicationSet or application configurations, and dynamically generates/syncs Application resources across target environments without manual intervention.
> - **D. Creating a Helm chart that installs the ApplicationSet controller with default settings** ❌ The correct answer is 'By specifying the ApplicationSet in a YAML definition connected to a Git repo holding application configurations'. This option is incorrect because installing the ApplicationSet controller is a prerequisite, not the deployment method. Continuous deployment requires defining actual ApplicationSet resources linked to application manifests in Git, not just installing the controller.

### 01 - KCNA Practice Exam 1 · Question 36
## Question 36

> [!question] Q36 · Cloud Native App Delivery / App Delivery
> What is the name of the infrastructure and application delivery approach that uses version-controlled source repositories as the authoritative source for declarative management?
>
> - [ ] A. Continuous Deployment
> - [ ] B. GitOps
> - [ ] C. Infrastructure as Code
> - [ ] D. Continuous Integration

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[GitOps]]

> [!success]- Answer & Explanation
> **Correct Answer: B. GitOps**
>
> - **A. Continuous Deployment** ❌ The correct answer is `GitOps`. This option is incorrect because Continuous Deployment automates the release of applications to production but does not inherently use version control as the authoritative source for declarative management of both infrastructure and application state.
> - **B. GitOps** ✅ This is the correct answer. GitOps is an operational approach that uses source version control, such as Git, as the single source of truth for declarative infrastructure and application state, enabling automated, auditable, and consistent deployments.
> - **C. Infrastructure as Code** ❌ The correct answer is `GitOps`. This option is incorrect because Infrastructure as Code (IaC) involves defining infrastructure through code, often stored in version control, but it is a broader practice not exclusively focused on using version control as the source of truth for declarative application and infrastructure delivery like GitOps.
> - **D. Continuous Integration** ❌ The correct answer is `GitOps`. This option is incorrect because Continuous Integration (CI) focuses on merging code changes frequently and running automated tests, but it does not specifically leverage version control as the source of truth for declarative infrastructure and application state management.

### 01 - KCNA Practice Exam 1 · Question 56
## Question 56

> [!question] Q56 · Cloud Native App Delivery / App Delivery
> What is a fundamental difference in how Helm and Kustomize handle environment-specific configurations?
>
> - [ ] A. Helm uses a patching mechanism to overlay changes, while Kustomize uses value substitution in templates.
> - [ ] B. Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.
> - [ ] C. Helm requires manual patching for each environment, while Kustomize automatically generates environment-specific manifests.
> - [ ] D. Kustomize is limited to single-environment deployments, whereas Helm supports multi-environment deployments natively.

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Kustomize]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.**
>
> - **A. Helm uses a patching mechanism to overlay changes, while Kustomize uses value substitution in templates.** ❌ The correct answer is 'Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.'. This option is incorrect because it reverses the roles; Helm uses value substitution in templates with value files, not patching, while Kustomize uses a patching mechanism via overlays to modify configurations.
> - **B. Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.** ✅ This is the correct answer. Kustomize uses overlays with patches (e.g., JSON patches) to apply environment-specific changes directly to base configurations without modifying them, while Helm parameterizes templates using value files to substitute variables for different environments.
> - **C. Helm requires manual patching for each environment, while Kustomize automatically generates environment-specific manifests.** ❌ The correct answer is 'Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.'. This option is incorrect because Helm does not require manual patching; it generates manifests using value files for templating, and Kustomize requires explicit patch definitions in overlays rather than automatic generation.
> - **D. Kustomize is limited to single-environment deployments, whereas Helm supports multi-environment deployments natively.** ❌ The correct answer is 'Kustomize allows defining environment-specific patches without altering the base, whereas Helm uses value files to parameterize templates.'. This option is incorrect because Kustomize supports multi-environment deployments through overlays for different environments, and Helm also natively supports multiple environments using separate value files.

### 02 - KCNA Practice Exam 2 · Question 2
## Question 2

> [!question] Q2 · Cloud Native App Delivery / App Delivery
> What is particularly beneficial for automating the building, testing, and deployment of software applications, ensuring consistent and efficient delivery processes?
>
> - [ ] A. Serverless Architectures
> - [ ] B. Microservices
> - [ ] C. CI/CD Pipelines
> - [ ] D. Container Orchestration

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[CI-CD Pipelines and Jenkins]]

> [!success]- Answer & Explanation
> **Correct Answer: C. CI/CD Pipelines**
>
> - **A. Serverless Architectures** ❌ The correct answer is `CI/CD Pipelines`. This option is incorrect because Serverless Architectures primarily focus on providing a cost-effective and scalable way to run applications without managing servers. While they can be part of an automated delivery process, they don't specifically address building, testing, and deployment automation.
> - **B. Microservices** ❌ The correct answer is `CI/CD Pipelines`. This option is incorrect because Microservices are an architectural style that structures an application as a collection of small services. They can make it easier to develop and deploy individual components, but they don't directly automate the delivery process.
> - **C. CI/CD Pipelines** ✅ This is the correct answer. CI/CD Pipelines (Continuous Integration/Continuous Deployment) are specifically designed for automating the building, testing, and deployment of software applications. By integrating code changes into a central repository frequently, running automated tests, and deploying to production environments automatically, CI/CD Pipelines ensure consistent and efficient delivery processes.
> - **D. Container Orchestration** ❌ The correct answer is `CI/CD Pipelines`. This option is incorrect because Container Orchestration tools like Kubernetes manage the deployment, scaling, and management of containers. While they can be part of an automated delivery process, their primary focus is on container management rather than automating the entire delivery pipeline.

### 02 - KCNA Practice Exam 2 · Question 37
## Question 37

> [!question] Q37 · Cloud Native App Delivery / App Delivery
> Your team has a single Helm chart for a web API, with separate values files for `dev`, `staging`, and `prod`. You want Argo CD to manage three Applications (one per environment), all generated from a single Git definition, and you want to promote changes simply by updating Git. How does using an ApplicationSet with a Helm generator help achieve this?
>
> - [ ] A. It allows you to define one Application that automatically switches between values files based on pod annotations
> - [ ] B. It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment
> - [ ] C. It converts your Helm chart into plain YAML and stores it back into Git for each environment
> - [ ] D. It enables Argo CD to ignore Git and pull the Helm chart directly from a running cluster

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment**
>
> - **A. It allows you to define one Application that automatically switches between values files based on pod annotations** ❌ The correct answer is 'It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment'. This option is incorrect because ApplicationSet generates multiple Applications, not a single one, and pod annotations are unrelated to Argo CD Application configuration or values file selection.
> - **B. It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment** ✅ This is the correct answer. ApplicationSet with a Helm generator enables defining a single template that uses generators (e.g., list generator) to produce multiple Argo CD Applications, each specifying a different Helm values file (e.g., values-dev.yaml, values-staging.yaml, values-prod.yaml) for environment-specific deployments, allowing Git-based promotion through updates to values files.
> - **C. It converts your Helm chart into plain YAML and stores it back into Git for each environment** ❌ The correct answer is 'It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment'. This option is incorrect because ApplicationSet does not convert Helm charts to plain YAML or modify Git repositories; it dynamically generates Applications in Argo CD without altering source control.
> - **D. It enables Argo CD to ignore Git and pull the Helm chart directly from a running cluster** ❌ The correct answer is 'It lets you define one ApplicationSet template and generate three Applications by referencing the different Helm values files for each environment'. This option is incorrect because Argo CD strictly follows GitOps principles and always sources configurations from Git; ApplicationSet does not allow pulling Helm charts from a running cluster.

### 02 - KCNA Practice Exam 2 · Question 39
## Question 39

> [!question] Q39 · Cloud Native App Delivery / App Delivery
> Why would a platform team use an Argo CD ApplicationSet with a Helm generator instead of defining separate Argo CD Applications for each cluster environment manually?
>
> - [ ] A. To completely replace Helm and render raw Kubernetes manifests without using charts
> - [ ] B. To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment
> - [ ] C. To allow Argo CD to install and manage the Helm CLI on all developer laptops
> - [ ] D. To ensure that Helm charts can only be deployed to a single cluster at a time

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment**
>
> - **A. To completely replace Helm and render raw Kubernetes manifests without using charts** ❌ The correct answer is 'To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment'. This option is incorrect because ApplicationSet with a Helm generator does not replace Helm as a templating engine; it orchestrates Helm chart deployments via Argo CD, not raw manifest rendering without charts
> - **B. To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment** ✅ This is the correct answer. ApplicationSet with a Helm generator lets you define one template and multiple sets of values (e.g. per cluster, region, or environment), and Argo CD will generate a separate Application object for each combination, reducing duplication and simplifying multi-environment management
> - **C. To allow Argo CD to install and manage the Helm CLI on all developer laptops** ❌ The correct answer is 'To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment'. This option is incorrect because ApplicationSet runs inside the cluster and has nothing to do with installing Helm CLI on developer machines
> - **D. To ensure that Helm charts can only be deployed to a single cluster at a time** ❌ The correct answer is 'To dynamically create multiple Argo CD Applications from a single Helm chart using different values per environment'. This option is incorrect because ApplicationSet with a Helm generator is specifically designed to support many applications and clusters, not restrict deployments to a single cluster

### 02 - KCNA Practice Exam 2 · Question 56
## Question 56

> [!question] Q56 · Cloud Native App Delivery / App Delivery
> In the field of IT operations and software development, SRE stands for a discipline that emphasizes automation, continuous improvement, and a balanced approach to system reliability and features. What does SRE stand for?
>
> - [ ] A. Systematic Review Engineering
> - [ ] B. Software Runtime Environment
> - [ ] C. Site Reliability Engineering
> - [ ] D. Service Resource Engineering

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Site Reliability Engineering (SRE)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Site Reliability Engineering**
>
> - **A. Systematic Review Engineering** ❌ The correct answer is `Site Reliability Engineering`. This option is incorrect because it refers to a completely different concept, Systematic Review Engineering, which does not relate to IT operations or software development. Systematic reviews are actually a research methodology used in various fields.
> - **B. Software Runtime Environment** ❌ The correct answer is `Site Reliability Engineering`. This option is incorrect because Software Runtime Environment is not a recognized term in the field of IT operations and software development that matches the description provided. A runtime environment typically refers to the environment in which a program or application runs, but it does not encompass the principles of automation, continuous improvement, and balanced approach to system reliability.
> - **C. Site Reliability Engineering** ✅ This is the correct answer. Site Reliability Engineering (SRE) is indeed a discipline that emphasizes automation, continuous improvement, and a balanced approach to system reliability and features. SRE combines software engineering and operations expertise to ensure high levels of system reliability, efficiency, and adaptability.
> - **D. Service Resource Engineering** ❌ The correct answer is `Site Reliability Engineering`. This option is incorrect because Service Resource Engineering does not match the description provided. While service resource management is an important aspect of IT operations, it does not specifically relate to the principles of automation, continuous improvement, and balanced approach to system reliability mentioned in the question.

### 02 - KCNA Practice Exam 2 · Question 57
## Question 57

> [!question] Q57 · Cloud Native App Delivery / App Delivery
> Within a Helm chart structure, which file holds the default configuration settings that users can be customized during a helm upgrade operation?
>
> - [ ] A. templates/service.yaml
> - [ ] B. values.yaml
> - [ ] C. Chart.yaml
> - [ ] D. requirements.yaml

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Helm]]

> [!success]- Answer & Explanation
> **Correct Answer: B. values.yaml**
>
> - **A. templates/service.yaml** ❌ The correct answer is `values.yaml`. This option is incorrect because templates/service.yaml is a Kubernetes manifest template for a Service resource and does not store customizable configuration values.
> - **B. values.yaml** ✅ This is the correct answer. The values.yaml file contains default configuration parameters for a Helm chart, which users can override during helm upgrade using --set or --values flags.
> - **C. Chart.yaml** ❌ The correct answer is `values.yaml`. This option is incorrect because Chart.yaml stores metadata about the chart (name, version, dependencies) and does not contain customizable application settings.
> - **D. requirements.yaml** ❌ The correct answer is `values.yaml`. This option is incorrect because requirements.yaml (deprecated in Helm 3) declares chart dependencies and does not hold customizable configuration values for the application.

### 03 - KCNA Practice Exam 3 · Question 40
## Question 40

> [!question] Q40 · Cloud Native App Delivery / App Delivery
> What is Helm in the context of Kubernetes?
>
> - [ ] A. A visualization tool for Kubernetes resources
> - [ ] B. A performance monitoring solution for containers
> - [ ] C. A package manager that simplifies deployment of applications in Kubernetes
> - [ ] D. A network policy editor for Kubernetes clusters

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Helm]]

> [!success]- Answer & Explanation
> **Correct Answer: C. A package manager that simplifies deployment of applications in Kubernetes**
>
> - **A. A visualization tool for Kubernetes resources** ❌ The correct answer is 'a package manager that simplifies deployment of applications in Kubernetes'. This option is incorrect because Helm is not primarily a visualization tool. While it does provide some visual cues and charts, its main purpose is to manage and simplify the deployment of applications on Kubernetes.
> - **B. A performance monitoring solution for containers** ❌ The correct answer is 'a package manager that simplifies deployment of applications in Kubernetes'. This option is incorrect because Helm is not focused on performance monitoring. It's true that Helm can help with rolling updates and rollbacks, which might indirectly affect performance, but its primary function is to manage the lifecycle of applications, not monitor their performance.
> - **C. A package manager that simplifies deployment of applications in Kubernetes** ✅ This is the correct answer. Helm is indeed a package manager for Kubernetes that simplifies the deployment of applications. It provides a way to define, install, and upgrade complex applications using a templating engine called Go templates. With Helm, users can create reproducible builds and manage dependencies between different components of an application.
> - **D. A network policy editor for Kubernetes clusters** ❌ The correct answer is 'a package manager that simplifies deployment of applications in Kubernetes'. This option is incorrect because Helm is not primarily a network policy editor. While it does provide some networking-related features, such as support for ingress resources, its main purpose is to manage the lifecycle of applications on Kubernetes, not edit network policies.

### 03 - KCNA Practice Exam 3 · Question 42
## Question 42

> [!question] Q42 · Cloud Native App Delivery / App Delivery
> In Helm, which command is utilized for removing a release from the cluster?
>
> - [ ] A. `helm uninstall <release>`
> - [ ] B. `helm purge <release>`
> - [ ] C. `helm delete <release>`
> - [ ] D. `helm destroy <release>`

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Helm]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `helm uninstall <release>`**
>
> - **A. `helm uninstall <release>`** ✅ This is the correct answer. Helm v3 uses `helm uninstall <release>` to remove a release, as stated in the official Helm documentation.
> - **B. `helm purge <release>`** ❌ The correct answer is `helm uninstall <release>`. This option is incorrect because `helm purge` is not a valid command; in Helm v2, the `--purge` flag was an option for `helm delete`, but Helm v3 replaced it with `helm uninstall`.
> - **C. `helm delete <release>`** ❌ The correct answer is `helm uninstall <release>`. This option is incorrect because `helm delete` was the command in Helm v2, but Helm v3 deprecated it in favor of `helm uninstall` for release removal.
> - **D. `helm destroy <release>`** ❌ The correct answer is `helm uninstall <release>`. This option is incorrect because Helm does not have a `destroy` command; the official documentation specifies `helm uninstall` as the correct command.

### 03 - KCNA Practice Exam 3 · Question 53
## Question 53

> [!question] Q53 · Cloud Native App Delivery / App Delivery
> As a Site Reliability Engineer (SRE), which task would typically fall under your purview, especially in the context of ensuring system reliability?
>
> - [ ] A. Configuring network topology for cloud infrastructure
> - [ ] B. Implementing and fine-tuning thresholds and alerts for monitoring system health
> - [ ] C. Developing frontend interfaces for cloud-native applications
> - [ ] D. Conducting market research to inform product development

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Site Reliability Engineering (SRE)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Implementing and fine-tuning thresholds and alerts for monitoring system health**
>
> - **A. Configuring network topology for cloud infrastructure** ❌ The correct answer is 'Implementing and fine-tuning thresholds and alerts for monitoring system health'. This option is incorrect because configuring network topology is typically a task that falls under the purview of a Cloud Engineer or Network Architect, not an SRE. While SREs may need to collaborate with these teams, their primary focus is on ensuring system reliability, not designing network infrastructure.
> - **B. Implementing and fine-tuning thresholds and alerts for monitoring system health** ✅ This is the correct answer. As an SRE, implementing and fine-tuning thresholds and alerts for monitoring system health is a critical task that falls under your purview. This involves setting up monitoring tools to detect anomalies and alert teams to potential issues before they become incidents, ensuring system reliability and uptime.
> - **C. Developing frontend interfaces for cloud-native applications** ❌ The correct answer is 'Implementing and fine-tuning thresholds and alerts for monitoring system health'. This option is incorrect because developing frontend interfaces is typically a task that falls under the purview of a Software Engineer or Frontend Developer, not an SRE. While SREs may need to collaborate with these teams, their primary focus is on ensuring system reliability, not building user interfaces.
> - **D. Conducting market research to inform product development** ❌ The correct answer is 'Implementing and fine-tuning thresholds and alerts for monitoring system health'. This option is incorrect because conducting market research is typically a task that falls under the purview of a Product Manager or Market Researcher, not an SRE. While SREs may need to provide input on system reliability and performance, they are not responsible for conducting market research.

### 03 - KCNA Practice Exam 3 · Question 54
## Question 54

> [!question] Q54 · Cloud Native App Delivery / App Delivery
> Which cloud-native tools enable Kubernetes clusters to be automatically synchronised with Git repositories?
>
> - [ ] A. Jenkins X & Ansible
> - [ ] B. Helm & Git
> - [ ] C. Argo CD & Flux
> - [ ] D. Istio & Cilium

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[GitOps]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Argo CD & Flux**
>
> - **A. Jenkins X & Ansible** ❌ The correct answer is `Argo CD & Flux`. This option is incorrect because Jenkins X and Ansible are not specifically designed to synchronize Kubernetes clusters with Git repositories. Jenkins X is a CI/CD tool that automates the build, test, and deployment of applications, while Ansible is an automation tool for configuration management and application deployment.
> - **B. Helm & Git** ❌ The correct answer is `Argo CD & Flux`. This option is incorrect because Helm is a package manager for Kubernetes, but it does not provide automatic synchronization with Git repositories. Git is a version control system that manages code changes, but it does not have built-in functionality to synchronize with Kubernetes clusters.
> - **C. Argo CD & Flux** ✅ This is the correct answer. Argo CD and Flux are cloud-native tools that enable Kubernetes clusters to be automatically synchronized with Git repositories. Argo CD is a declarative continuous delivery tool for Kubernetes that automates the deployment of applications from Git repositories. Flux is an open-source tool that synchronizes Kubernetes resources with Git repositories, allowing for automated deployment and management of applications.
> - **D. Istio & Cilium** ❌ The correct answer is `Argo CD & Flux`. This option is incorrect because Istio and Cilium are not designed to synchronize Kubernetes clusters with Git repositories. Istio is a service mesh platform that provides traffic management, security, and observability features for microservices-based applications. Cilium is an open-source networking and security platform for containerized environments.

### 04 - KCNA Practice Exam 4 · Question 35
## Question 35

> [!question] Q35 · Cloud Native App Delivery / App Delivery
> Which Argo CD configuration element enables continuous deployment when using ApplicationSets?
>
> - [ ] A. A Kubernetes CronJob that periodically runs kubectl apply commands
> - [ ] B. Direct modification of Deployment resources in cluster memory
> - [ ] C. Git repository references in the ApplicationSet spec triggering automatic syncs
> - [ ] D. A custom operator watching ConfigMap changes for deployment updates

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Git repository references in the ApplicationSet spec triggering automatic syncs**
>
> - **A. A Kubernetes CronJob that periodically runs kubectl apply commands** ❌ The correct answer is 'Git repository references in the ApplicationSet spec triggering automatic syncs'. This option is incorrect because using a CronJob with kubectl apply is a manual, imperative approach that does not leverage Argo CD's GitOps model. It introduces scheduling delays, lacks drift detection, and bypasses the declarative reconciliation loop that Argo CD provides.
> - **B. Direct modification of Deployment resources in cluster memory** ❌ The correct answer is 'Git repository references in the ApplicationSet spec triggering automatic syncs'. This option is incorrect because directly modifying resources in cluster memory is an imperative, non-GitOps approach. Changes made this way are not tracked in version control, cannot be audited, and will be overwritten by Argo CD's reconciliation process.
> - **C. Git repository references in the ApplicationSet spec triggering automatic syncs** ✅ This is the correct answer. Argo CD ApplicationSets use Git repository references as their source of truth. When changes are pushed to the referenced Git repositories, the ApplicationSet controller detects the updates and automatically triggers synchronisation, enabling continuous deployment across multiple applications or clusters in a declarative, GitOps-native manner.
> - **D. A custom operator watching ConfigMap changes for deployment updates** ❌ The correct answer is 'Git repository references in the ApplicationSet spec triggering automatic syncs'. This option is incorrect because a custom operator watching ConfigMaps is not a standard Argo CD mechanism. Argo CD's ApplicationSet controller is purpose-built for this functionality, and using ConfigMaps as a deployment trigger does not follow the GitOps principle of Git as the single source of truth.

### 04 - KCNA Practice Exam 4 · Question 37
## Question 37

> [!question] Q37 · Cloud Native App Delivery / App Delivery
> In an Argo CD environment, which setup allows a new appliction to be consistently deployed across all managed clusters without manual intervention?
>
> - [ ] A. Define an Argo CD Project with cluster-scoped permissions and auto-sync enabled
> - [ ] B. Set up a SyncPolicy with automated triggers on the cluster-secret resource
> - [ ] C. Implement a single Application resource using a wildcard destination for all clusters
> - [ ] D. Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions**
>
> - **A. Define an Argo CD Project with cluster-scoped permissions and auto-sync enabled** ❌ The correct answer is 'Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions'. This option is incorrect because Argo CD Projects manage application groupings and permissions but do not inherently enable multi-cluster deployment automation. Auto-sync applies to individual applications, not cluster-wide rollouts.
> - **B. Set up a SyncPolicy with automated triggers on the cluster-secret resource** ❌ The correct answer is 'Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions'. This option is incorrect because SyncPolicy automates application syncing but cannot target cluster-secret resources as triggers. Cluster secrets manage authentication and do not inherently coordinate deployments across multiple clusters.
> - **C. Implement a single Application resource using a wildcard destination for all clusters** ❌ The correct answer is 'Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions'. This option is incorrect because Argo CD Application resources require explicit cluster destinations and do not support wildcards for multi-cluster deployment. Attempting this would violate Argo CD's design constraints.
> - **D. Configure an ApplicationSet resource linked to a Git repository storing the microservice's Kubernetes definitions** ✅ This is the correct answer. ApplicationSet is an Argo CD feature designed for multi-cluster deployments, using generators to automatically create Application resources per cluster. Linking to a Git repository ensures consistent, declarative definitions are deployed without manual intervention across all specified clusters.

### 04 - KCNA Practice Exam 4 · Question 56
## Question 56

> [!question] Q56 · Cloud Native App Delivery / App Delivery
> In a cloud-native environment, which persona is typically responsible for managing Service Level Agreements (SLAs), Service Level Indicators (SLIs), and Service Level Objectives (SLOs)?
>
> - [ ] A. DevOps Engineer
> - [ ] B. Cloud Architect
> - [ ] C. Site Reliability Engineer (SRE)
> - [ ] D. System Administrator

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Site Reliability Engineering (SRE)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Site Reliability Engineer (SRE)**
>
> - **A. DevOps Engineer** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a DevOps Engineer typically focuses on ensuring the smooth operation of software systems, from development to deployment. While they may be involved in discussions around SLAs, SLIs, and SLOs, they are not typically responsible for managing them.
> - **B. Cloud Architect** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a Cloud Architect is primarily concerned with designing and building cloud computing systems. They may provide input on the architecture of systems that require SLAs, SLIs, and SLOs, but they are not typically responsible for managing these agreements.
> - **C. Site Reliability Engineer (SRE)** ✅ This is the correct answer. A Site Reliability Engineer (SRE) is a role that originated at Google and is specifically focused on ensuring the reliability and uptime of complex software systems. Managing SLAs, SLIs, and SLOs is a key part of this role, as it involves defining and measuring service level objectives, identifying indicators of service health, and agreeing on service levels with stakeholders.
> - **D. System Administrator** ❌ The correct answer is `Site Reliability Engineer (SRE)`. This option is incorrect because a System Administrator typically focuses on the day-to-day management of computer systems, including installation, configuration, and maintenance. While they may be involved in ensuring system uptime and performance, they are not typically responsible for managing SLAs, SLIs, and SLOs.

### 04 - KCNA Practice Exam 4 · Question 57
## Question 57

> [!question] Q57 · Cloud Native App Delivery / App Delivery
> In Helm, which command is the standard and recommended way to uninstall a release from a cluster?
>
> - [ ] A. `helm rollback`
> - [ ] B. `helm upgrade`
> - [ ] C. `helm history`
> - [ ] D. `helm uninstall`

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Helm]]

> [!success]- Answer & Explanation
> **Correct Answer: D. `helm uninstall`**
>
> - **A. `helm rollback`** ❌ The correct answer is `helm uninstall`. This option is incorrect because helm rollback reverts a release to a previous revision. It does not remove the release from the cluster; instead, it restores a previously deployed version of the chart's resources.
> - **B. `helm upgrade`** ❌ The correct answer is `helm uninstall`. This option is incorrect because helm upgrade is used to update an existing release to a new version of a chart or with new configuration values. It modifies rather than removes a release.
> - **C. `helm history`** ❌ The correct answer is `helm uninstall`. This option is incorrect because helm history displays the revision history of a release, showing past deployments, upgrades, and rollbacks. It is a read-only informational command that does not modify or remove any resources.
> - **D. `helm uninstall`** ✅ This is the correct answer. The helm uninstall command is the standard and recommended way to remove a release from a Kubernetes cluster. It deletes all of the resources associated with the last release of the chart, effectively cleaning up the deployed application and its related Kubernetes objects.

### 05 - KCNA Practice Exam 5 · Question 5
## Question 5

> [!question] Q5 · Cloud Native App Delivery / App Delivery
> In the realm of Kubernetes, which tool is specifically designed for orchestrating and managing complex parallel workflows and batch jobs?
>
> - [ ] A. Kubernetes Jobs
> - [ ] B. Helm
> - [ ] C. Prometheus
> - [ ] D. Argo Workflows

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo Workflows]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Argo Workflows**
>
> - **A. Kubernetes Jobs** ❌ The correct answer is `Argo Workflows`. This option is incorrect because Kubernetes Jobs are a built-in resource in Kubernetes that allows you to run batch processing workloads, but they are not specifically designed for orchestrating and managing complex parallel workflows. While Jobs can be used for simple batch processing tasks, they lack the advanced features and flexibility needed for complex workflows.
> - **B. Helm** ❌ The correct answer is `Argo Workflows`. This option is incorrect because Helm is a package manager for Kubernetes that allows you to easily install and manage applications on your cluster. While Helm provides a way to template and manage deployments, it does not provide workflow management capabilities.
> - **C. Prometheus** ❌ The correct answer is `Argo Workflows`. This option is incorrect because Prometheus is a monitoring system and time series database that provides insights into the performance of your Kubernetes cluster. While Prometheus can be used to monitor workflows, it does not provide workflow management capabilities.
> - **D. Argo Workflows** ✅ This is the correct answer. Argo Workflows is an open-source tool specifically designed for orchestrating and managing complex parallel workflows and batch jobs on Kubernetes. It provides a flexible way to define workflows using YAML or JSON files and supports features like conditional logic, loops, and retries.

### 05 - KCNA Practice Exam 5 · Question 15
## Question 15

> [!question] Q15 · Cloud Native App Delivery / App Delivery
> What is the recommended approach for setting up continuous deployment of multiple applications using Argo CD?
>
> - [ ] A. Creating a separate Application resource for each application and managing them individually.
> - [ ] B. Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration.
> - [ ] C. Using a custom script to update Application resources whenever changes occur in the source repository.
> - [ ] D. Deploying applications using Helm charts with the `helm upgrade` command in a CI pipeline.

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Argo CD ApplicationSet]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration.**
>
> - **A. Creating a separate Application resource for each application and managing them individually.** ❌ The correct answer is 'Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration'. This option is incorrect because managing individual Application resources becomes cumbersome and error-prone at scale, contradicting Argo CD's automation principles for multiple applications.
> - **B. Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration.** ✅ This is the correct answer. ApplicationSet is an official Argo CD feature designed to manage multiple applications declaratively using generators (e.g., Git, lists, clusters), enabling centralized configuration, reduced duplication, and automated synchronization across environments.
> - **C. Using a custom script to update Application resources whenever changes occur in the source repository.** ❌ The correct answer is 'Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration'. This option is incorrect because custom scripts introduce maintenance overhead and violate Argo CD's GitOps principles by bypassing its built-in reconciliation and declarative management capabilities.
> - **D. Deploying applications using Helm charts with the `helm upgrade` command in a CI pipeline.** ❌ The correct answer is 'Defining an ApplicationSet that uses a generator to target multiple applications from a single configuration'. This option is incorrect because it circumvents Argo CD entirely, abandoning GitOps benefits like automated drift detection, audit trails, and declarative state management in favor of imperative CI-driven deployments.

### 05 - KCNA Practice Exam 5 · Question 17
## Question 17

> [!question] Q17 · Cloud Native App Delivery / App Delivery
> In a GitOps-based Kubernetes environment, which action contradicts the methodology's core principles?
>
> - [ ] A. Manually applying cluster changes using kubectl commands
> - [ ] B. Storing all Kubernetes manifests in a version-controlled Git repository
> - [ ] C. Automatically synchronizing deployments with updates from the Git repo
> - [ ] D. Implementing declarative configuration for infrastructure as code

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[GitOps]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Manually applying cluster changes using kubectl commands**
>
> - **A. Manually applying cluster changes using kubectl commands** ✅ This is the correct answer. GitOps core principles mandate that all cluster changes originate from a version-controlled Git repository to ensure automation, auditability, and consistency; manual changes bypass this, causing state drift and violating the automated reconciliation process.
> - **B. Storing all Kubernetes manifests in a version-controlled Git repository** ❌ The correct answer is `Manually applying cluster changes using kubectl commands`. This option is incorrect because storing manifests in Git is a foundational GitOps principle, as Git serves as the single source of truth for declarative configurations.
> - **C. Automatically synchronizing deployments with updates from the Git repo** ❌ The correct answer is `Manually applying cluster changes using kubectl commands`. This option is incorrect because automatic synchronization is a core GitOps mechanism, using tools like Argo CD or Flux to continuously align the cluster state with the Git repository without human intervention.
> - **D. Implementing declarative configuration for infrastructure as code** ❌ The correct answer is `Manually applying cluster changes using kubectl commands`. This option is incorrect because declarative configuration is a key GitOps tenet, enabling infrastructure management through code-defined desired states in Git.

### 05 - KCNA Practice Exam 5 · Question 19
## Question 19

> [!question] Q19 · Cloud Native App Delivery / App Delivery
> Which product is built using the GitOps Toolkit, a set of composable APIs and specialised tools for building GitOps-based continuous delivery systems?
>
> - [ ] A. Argo CD
> - [ ] B. Jenkins X
> - [ ] C. Flux
> - [ ] D. Spinnaker

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Flux and GitOps Toolkit]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Flux**
>
> - **A. Argo CD** ❌ The correct answer is `Flux`. This option is incorrect because Argo CD is a declarative, continuous delivery tool that uses GitOps principles, but it is not built using the GitOps Toolkit. While Argo CD does provide a similar functionality to Flux, they are distinct products with different architectures and design centers.
> - **B. Jenkins X** ❌ The correct answer is `Flux`. This option is incorrect because Jenkins X is a CI/CD solution that provides a pipeline-based approach to continuous delivery, but it is not built using the GitOps Toolkit. Jenkins X does provide some GitOps-like features, but its underlying architecture is based on traditional pipelines rather than GitOps principles.
> - **C. Flux** ✅ This is the correct answer. Flux is indeed built using the GitOps Toolkit, which provides a set of composable APIs and specialized tools for building GitOps-based continuous delivery systems. The GitOps Toolkit allows developers to create custom workflows and integrations with other tools, making it an ideal choice for building complex continuous delivery pipelines.
> - **D. Spinnaker** ❌ The correct answer is `Flux`. This option is incorrect because Spinnaker is a multi-cloud continuous delivery platform that provides a pipeline-based approach to continuous delivery, but it is not built using the GitOps Toolkit. While Spinnaker does provide some features similar to Flux, such as automated deployment and rollback, its underlying architecture is based on traditional pipelines rather than GitOps principles.

### 05 - KCNA Practice Exam 5 · Question 57
## Question 57

> [!question] Q57 · Cloud Native App Delivery / App Delivery
> Which Kubernetes component is responsible for translating service names to IP addresses within the cluster network?
>
> - [ ] A. CoreDNS
> - [ ] B. kube-proxy
> - [ ] C. Ingress Controller
> - [ ] D. Container Network Interface (CNI) plugin

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Kubernetes Service Discovery and CoreDNS]]

> [!success]- Answer & Explanation
> **Correct Answer: A. CoreDNS**
>
> - **A. CoreDNS** ✅ This is the correct answer. CoreDNS is the default DNS server in Kubernetes that resolves service names to their cluster IP addresses for internal service discovery, as documented in the official Kubernetes DNS-based service discovery.
> - **B. kube-proxy** ❌ The correct answer is `CoreDNS`. This option is incorrect because kube-proxy manages network rules for routing traffic to pods based on IP addresses and load balancing, but it does not handle DNS resolution or translate service names to IPs, as per Kubernetes networking documentation.
> - **C. Ingress Controller** ❌ The correct answer is `CoreDNS`. This option is incorrect because an Ingress Controller manages external access to services, such as HTTP/HTTPS routing from outside the cluster, and does not perform internal DNS-based service name to IP translation, according to Kubernetes Ingress documentation.
> - **D. Container Network Interface (CNI) plugin** ❌ The correct answer is `CoreDNS`. This option is incorrect because CNI plugins are responsible for configuring pod networking, including IP address assignment and network connectivity between pods, but they do not handle DNS resolution or service discovery, as stated in the Kubernetes network model documentation.

### 05 - KCNA Practice Exam 5 · Question 58
## Question 58

> [!question] Q58 · Cloud Native App Delivery / App Delivery
> What tool is commonly used for installing and managing applications in a Kubernetes cluster?
>
> - [ ] A. Docker Compose
> - [ ] B. Helm
> - [ ] C. Kubernetes Dashboard
> - [ ] D. Kubectl

#kcna/cloud-native-app-delivery/app-delivery

> [!tip] 知识图谱关联
> [[Helm]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Helm**
>
> - **A. Docker Compose** ❌ The correct answer is `Helm`. This option is incorrect because Docker Compose is primarily used for defining and running multi-container Docker applications, not specifically for installing and managing applications in a Kubernetes cluster. While it can be used to deploy applications to a Kubernetes cluster, it's not the most commonly used tool for this purpose.
> - **B. Helm** ✅ This is the correct answer. Helm is a package manager for Kubernetes that simplifies the process of installing and managing applications in a Kubernetes cluster. It provides a way to easily install, upgrade, and manage applications using pre-configured packages called charts.
> - **C. Kubernetes Dashboard** ❌ The correct answer is `Helm`. This option is incorrect because Kubernetes Dashboard is a web-based user interface for managing Kubernetes resources, but it's not specifically designed for installing and managing applications in a Kubernetes cluster. While it can be used to deploy applications, it's more focused on providing a general overview of the cluster and its resources.
> - **D. Kubectl** ❌ The correct answer is `Helm`. This option is incorrect because Kubectl is a command-line tool for interacting with a Kubernetes cluster, but it's not specifically designed for installing and managing applications. While it can be used to deploy applications using YAML or JSON files, it requires more manual effort and doesn't provide the same level of package management as Helm.

# KCNA · Cloud Native Ecosystem（云原生生态）

> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。
> 本域包含 14 张原子知识卡片、27 道真题（含全部 4 个选项的逐项解析）。

## 第一部分：原子知识卡片

### CNCF Community Roles and Governance

# CNCF Community Roles and Governance · CNCF 社区角色与治理

> [!abstract] 一句话定义
> CNCF 采用开放、社区驱动的治理机制，以 TOC、项目维护者、SIG 与 Ambassador 等角色分别承担技术监督、项目维护、领域协作和公众布道。

## 核心要点
- **项目治理**定义决策方式、维护者权限、冲突解决和贡献者参与机制，不负责组织财务，也不托管用户生产集群或审批商业服务商。
- 组内冲突通常通过公开讨论与社区投票等共识流程解决，而非依赖中央权威、负责人单方决定或自动化系统。
- **SIG（Special Interest Group）**围绕特定技术领域组织讨论、协作与决策，拥有自己的 charter 和领导层；不是 Service Implementation Guide。
- **CNCF Ambassador** 是官方认可的社区推广者，负责本地 Meetup/研讨会、会议演讲、宣传项目价值和指导新贡献者。
- **TOC**负责高层技术治理与项目监督，**Maintainers**负责具体项目代码与技术维护，**Security TAG Lead**聚焦安全最佳实践；End User Awardee 是荣誉奖项而非日常角色。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 举办 workshop、组织 meetup 和指导首次贡献属于 Ambassador 的典型活动，不是 TOC 或 Maintainers 的核心职责。
> - Security TAG Lead 偏安全领域指导，Project Review Committee Member 偏新项目准入和成熟度评审，不应与 Ambassador 混淆。
> - 基金会层面的法律财务由 Linux Foundation 支持体系处理，项目治理关注社区如何共同决策。

## 知识图谱关联
- **基础依赖**：[[Cloud Native Computing Foundation (CNCF)]] — 社区角色和治理都服务于 CNCF 托管项目生态。
- **相关概念**：[[Cloud Native Community Collaboration]] — Meetup 和研讨会体现社区协作与知识分享。
- **相关概念**：[[Kubernetes Community Days (KCD)]] — 社区主导活动可成为 Ambassador 推广云原生的场景。
- **相关概念**：[[Site Reliability Engineering (SRE)]] — 生产角色与开源治理角色是不同维度的职责划分。

## 相关题目（共 6 题）
- [[01 - KCNA Practice Exam 1#Question 21|Exam 1 Q21]]：根据 meetup、演讲和新人指导识别 CNCF Ambassador。
- [[02 - KCNA Practice Exam 2#Question 26|Exam 2 Q26]]：理解项目治理对决策、权限和冲突解决的作用。
- [[02 - KCNA Practice Exam 2#Question 28|Exam 2 Q28]]：考查 SIG 的 Special Interest Group 全称。
- [[03 - KCNA Practice Exam 3#Question 22|Exam 3 Q22]]：识别 CNCF 社区通过讨论与投票解决冲突的治理方式。
- [[03 - KCNA Practice Exam 3#Question 24|Exam 3 Q24]]：根据 Envoy 贡献者指导和行业宣讲识别 Ambassador。
- [[04 - KCNA Practice Exam 4#Question 34|Exam 4 Q34]]：根据 workshops、演讲和新人辅导识别 CNCF Ambassador。

### Cloud Native Computing Foundation (CNCF)

# Cloud Native Computing Foundation (CNCF) · 云原生计算基金会（CNCF）

> [!abstract] 一句话定义
> CNCF 是 Linux Foundation 旗下于 2015 年成立的中立开源基金会，通过托管、治理和标准化推动 Kubernetes、Prometheus、Envoy 等云原生技术生态。

## 核心要点
- CNCF 全称 **Cloud Native Computing Foundation**，中文为云原生计算基金会，不是容器网络或集群合规类的虚构组织。
- 托管项目经历三个官方成熟度阶段：**Sandbox**（早期探索）、**Incubating**（采用度和贡献者增长）、**Graduated**（广泛生产采用且社区可持续）。
- Kubernetes、Prometheus 和 Envoy 都是 Graduated 项目的代表；成熟度反映项目与社区状态，不等于每次版本都没有缺陷。
- Technical Oversight Committee（TOC）负责托管项目的技术指导、监督、成熟度推进和治理决策，项目维护者承担具体项目的日常开发维护。
- Linux Foundation 提供中立组织、财务和后勤支持，OSI 主要推动开源及许可证认证；它们不替代 CNCF TOC 的技术治理职责。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - CNCF 三阶段不是 Alpha/Beta/Stable；后者常用于 Kubernetes API 成熟度或特性门控。
> - Proposal/Active/Archived 也不是 CNCF 官方项目晋级路径。
> - TOC 做生态技术治理，Maintainers 做具体项目维护，不能把项目日常运维或用户集群运营都归给 CNCF。
> - CNCF 不是虚构的 Container Network Coordination Forum、Centralized Network Configuration Federation 或 Cluster Node Compliance Foundation。

## 知识图谱关联
- **相关概念**：[[CNCF Community Roles and Governance]] — 具体说明 TOC、Maintainers、SIG 与 Ambassador 的职责。
- **相关概念**：[[Cloud Native Architecture Pillars]] — 云原生生态共同支撑微服务、容器和自动化交付。
- **相关概念**：[[Kubernetes Community Days (KCD)]] — 社区活动促进 CNCF 技术与用户交流。
- **易混对比**：[[Open Container Initiative (OCI)]] — OCI 聚焦容器格式与运行时标准，CNCF 是更广泛的云原生项目基金会。

## 相关题目（共 4 题）
- [[01 - KCNA Practice Exam 1#Question 19|Exam 1 Q19]]：考查 CNCF 的 Sandbox、Incubating、Graduated 三个成熟度阶段。
- [[04 - KCNA Practice Exam 4#Question 36|Exam 4 Q36]]：识别推动 Kubernetes 等云原生技术发展的 CNCF。
- [[05 - KCNA Practice Exam 5#Question 12|Exam 5 Q12]]：识别负责 CNCF 托管项目技术治理的 TOC。
- [[05 - KCNA Practice Exam 5#Question 14|Exam 5 Q14]]：考查 CNCF 的英文全称。

### Envoy Proxy

# Envoy Proxy · Envoy 高性能代理

> [!abstract] 一句话定义
> Envoy 是 CNCF 毕业的高性能 L4/L7 开源代理，常作为服务网格数据平面处理微服务间流量、负载均衡、韧性与可观测性。

## 核心要点
- 提供服务发现、负载均衡、路由、超时、重试和熔断（circuit breaking）等能力，可处理四层和七层流量。
- 常作为 **Sidecar** 随应用 Pod 部署，与 Istio 等控制平面配合，将流量管理从业务代码中解耦。
- 可生成访问日志和链路追踪数据，并转发给 Jaeger、Zipkin 等后端；Envoy 本身不负责聚合 Span 或提供分布式追踪 UI。
- Envoy 于 2018 年成为 CNCF Graduated 项目，也可用于 API 网关和 ingress 等场景，但核心定位是通用高性能代理。
- Kubernetes 的 Pod 调度由 kube-scheduler 负责，集群 DNS 服务发现通常由 CoreDNS 提供，均不是 Envoy 的控制平面职责。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Envoy 是毕业项目而非孵化项目；其成熟度与核心流量代理定位应分开记忆。
> - Prometheus 负责指标采集和告警，Grafana 负责可视化，Fluentd 负责日志采集，都不是本题所指的流量代理。
> - Envoy 可以输出追踪数据，但不能替代 Jaeger/Zipkin 的 Span 聚合与链路查询能力。
> - “只能用作 API 网关”或“负责调度与服务发现”都缩小或混淆了它的职责。

## 知识图谱关联
- **基础依赖**：[[Service Mesh]] — Envoy 常作为服务网格的数据平面代理。
- **相关概念**：[[Sidecar Pattern]] — 以同 Pod 代理方式接管应用出入站流量。
- **相关概念**：[[Distributed Tracing]] — Envoy 可产生 Span，需配合后端完成端到端分析。
- **易混对比**：[[Prometheus]] — Prometheus 管指标监控，Envoy 管网络流量。

## 相关题目（共 2 题）
- [[01 - KCNA Practice Exam 1#Question 51|Exam 1 Q51]]：识别用于微服务间流量管理的轻量级代理 Envoy。
- [[04 - KCNA Practice Exam 4#Question 32|Exam 4 Q32]]：综合判断 Envoy 的毕业项目、L4/L7 数据平面代理及追踪边界。

### Cloud Anomaly Detection

# Cloud Anomaly Detection · 云异常检测（Cloud Anomaly Detection）

> [!abstract] 一句话定义
> 云异常检测通过持续监控和分析云环境中的系统与活动数据识别异常行为模式，以同时辅助安全威胁发现和云成本异常治理。

## 核心要点
- 使用基线、规则或机器学习分析访问、资源、网络与费用等数据，识别偏离正常模式的活动。
- 异常既可能意味着账号盗用、异常数据外传或加密挖矿，也可能反映资源消耗突增、闲置浪费或错误配置。
- 检测结果可与告警、响应和成本优化联动，从单一监控数据走向安全与运营治理。
- 其价值在于识别“异常”，而不是简单设定资源分配方案或直接承诺降低成本。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - Cloud Cost Reduction 只关注降本，Cloud Resource Allocation 只关注资源分配，Cloud Service Efficiency 只关注效率。
> - 只有异常检测能同时覆盖异常活动、安全威胁与成本优化这三个考点要素。
> - 异常检测不是无条件阻断所有异常，仍需结合误报分析和响应流程。

## 知识图谱关联
- **基础依赖**：[[Cloud Native Observability]] — 日志、指标和事件等遥测为异常分析提供输入。
- **相关概念**：[[FinOps]] — 异常费用和资源消耗可进入成本优化流程。
- **相关概念**：[[Falco]] — 代表运行时安全检测，与更广泛的云活动异常分析形成互补。
- **易混对比**：[[Kubernetes NetworkPolicy]] — 网络策略执行访问控制，不负责识别跨维度异常模式。

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 54|Exam 4 Q54]]：选择通过识别异常活动同时应对安全威胁与成本优化的方法。

### Cloud Native Architecture Pillars

# Cloud Native Architecture Pillars · 云原生架构四大支柱

> [!abstract] 一句话定义
> 按 KCNA 教学模型，云原生架构的四大支柱是微服务、容器、DevOps 和 CI/CD，它们共同支持可独立交付、可移植且快速可靠的应用迭代。

## 核心要点
- **Microservices（微服务）**：将应用拆分为可独立开发、测试、部署和扩展的业务服务。
- **Containers（容器）**：以轻量、可移植的方式打包应用及依赖，为一致交付和编排提供基础。
- **DevOps**：通过开发与运维协作、自动化和共同责任缩短反馈周期。
- **CI/CD**：自动完成构建、测试、交付与部署，提升发布频率、一致性和可靠性。
- 四者相互支撑但不能互相替代；该教学模型中的支柱不是任意云技术或管理方法的集合。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 虚拟机虽常用于云环境，但不属于本题的四大支柱。
> - Serverless 是部署与运行模型，Agile 是开发方法，Big Data 是技术领域，不能替换四支柱中的对应项。
> - 微服务数量和容器使用本身不会自动保证高韧性，仍需容错、观测和发布工程配合。

## 知识图谱关联
- **基础依赖**：[[Containers vs Virtual Machines]] — 理解容器为何成为轻量可移植交付单元。
- **相关概念**：[[Dockerfile]] — 将应用构建为容器镜像的具体方式。
- **相关概念**：[[CI-CD Pipelines and Jenkins]] — 实现 CI/CD 自动交付的工具与流程。
- **相关概念**：[[Microservices Resiliency]] — 微服务拆分带来的关键质量属性是故障隔离与韧性。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 30|Exam 5 Q30]]：识别微服务、容器、DevOps 与 CI/CD 四个支柱。

### Cloud Native Community Collaboration

# Cloud Native Community Collaboration · 云原生社区协作与交流

> [!abstract] 一句话定义
> 云原生社区协作通过 KubeCon、Meetup 等活动促进经验与创意分享、建立职业连接，并增强开发者和团队之间的合作与凝聚力。

## 核心要点
- 技术会议和本地聚会为实践者提供交流真实案例、学习生态工具与建立同行网络的机会。
- 社区互动有助于新人入门、跨团队知识传播和共同问题讨论，形成超越单一厂商或组织的协作关系。
- 其价值主要是知识分享、人脉和社区建设，而不是简单用结构化教程提升编码能力。
- 跨组织技术标准化依赖正式治理、提案和规范流程；线下聚会可以促成讨论，但不能直接保证标准一致。
- 活动本身通常不会直接降低生产环境运营成本，成本优化仍需专门的架构和 FinOps 实践。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - “聚会能直接确保跨组织标准化”夸大了非正式交流的作用。
> - 协作聚会的核心不是生产降本，也不是单纯以教程提高个人编码技能。
> - 社区活动与项目治理互补：前者促进交流，后者负责正式决策与标准流程。

## 知识图谱关联
- **相关概念**：[[CNCF Community Roles and Governance]] — 社区协作需与正式治理机制区分。
- **相关概念**：[[Kubernetes Community Days (KCD)]] — 社区主导、地域性强的典型协作活动。
- **相关概念**：[[Cloud Native Computing Foundation (CNCF)]] — 为开源项目和社区提供中立生态。
- **易混对比**：[[Site Reliability Engineering (SRE)]] — 可靠性工程关注生产系统，不等于社区交流活动。

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 30|Exam 2 Q30]]：选择协作聚会促进创意经验分享和社区连接的核心价值。

### CloudEvents Specification

# CloudEvents Specification · CloudEvents 事件规范

> [!abstract] 一句话定义
> CloudEvents 是 CNCF 托管的开放事件描述规范，以统一格式和属性表达事件数据，提高不同系统、应用与云厂商之间的事件互操作性。

## 核心要点
- 规范定义标准化事件属性，如 `id`、`source`、`type`、`time`，并可携带应用自定义 `data` 和扩展属性。
- 生产者和消费者可围绕统一格式集成，减少不同厂商事件格式造成的转换与耦合。
- 可结合 HTTP、消息队列等传输方式交付事件，规范重点是事件数据如何描述，而不是限定底层传输协议。
- CloudEvents 适用于事件驱动架构、云服务和自动化集成，也可与事件驱动扩缩容等系统配合。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - CloudEvents 不是云厂商提供的虚拟活动管理服务，也不是事件存储产品。
> - 它描述事件格式，不定义跨云网络通信协议，也不替代消息代理的持久化和投递保证。
> - 遥测中的 Events 是系统状态变化信号；CloudEvents 是让这类事件数据具备通用描述格式的标准。

## 知识图谱关联
- **相关概念**：[[Cloud Native Observability]] — Events 是可观测性遥测信号之一，CloudEvents 提供统一描述。
- **相关概念**：[[Kubernetes Autoscaling (HPA, VPA, CA, KEDA)]] — 事件可成为事件驱动自动扩缩的输入。
- **相关概念**：[[CNCF Community Roles and Governance]] — CloudEvents 作为 CNCF 生态项目依赖开放社区治理。
- **易混对比**：[[Kubernetes Annotations]] — Kubernetes 对象是资源元数据，不是 CloudEvents 事件。

## 相关题目（共 1 题）
- [[03 - KCNA Practice Exam 3#Question 50|Exam 3 Q50]]：识别 CloudEvents 是以统一格式描述事件数据的开放标准。

### FinOps

# FinOps · 云成本运营（FinOps）

> [!abstract] 一句话定义
> FinOps（Financial Operations）是协作式云成本运营实践，通过支出可视化、成本分摊和持续优化提升云资源的投资回报。

## 核心要点
- 核心职责包括优化云成本、管理财务资源、解释云账单，并让工程、财务和业务团队共享支出责任。
- 通过按团队、命名空间或工作负载分摊成本，识别闲置、过度配置和异常消耗，推动预算与优化措施落地。
- 目标是优化单位业务价值对应的云成本，而不是单纯追求最低账单。
- 与平台、SRE 和开发团队协作实施资源调整，同时避免以损害可靠性和性能为代价削减支出。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - DevOps 侧重开发运维协作，SysOps 负责系统日常可用性、性能与安全，NetOps 专注网络基础设施运维。
> - FinOps 关注成本与财务 ROI，SRE 关注可靠性和服务等级；两者可能共享指标但目标不同。
> - Kubernetes Cost Monitoring 工具能提供数据，FinOps 则是组织、流程与持续优化实践。

## 知识图谱关联
- **相关概念**：[[Kubernetes Cost Monitoring (KubeCost)]] — 提供 Kubernetes 成本分摊和优化数据。
- **易混对比**：[[Site Reliability Engineering (SRE)]] — FinOps 优化成本，SRE 管理系统可靠性。
- **相关概念**：[[Platform Engineers]] — 将成本护栏和优化能力嵌入内部平台。
- **相关概念**：[[Serverless Architecture]] — 按用量计费模式可结合 FinOps 做用量与支出优化。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 2|Exam 1 Q2]]：识别主要关注云成本优化与财务管理的 FinOps 角色。

### Kubernetes Community Days (KCD)

# Kubernetes Community Days (KCD) · Kubernetes 社区日（KCD）

> [!abstract] 一句话定义
> KCD 是由社区组织、强调本地或区域参与的 Kubernetes 活动，以社区主导的技术分享为主，区别于大型商业会议常见的厂商主题演讲和产品推广。

## 核心要点
- 地域性和社区主导内容是 KCD 的关键特征，便于本地开发者、用户和贡献者面对面交流。
- 内容通常围绕真实使用经验、开源项目和社区实践，而不是以厂商 keynote 或产品营销为核心。
- KCD 一般开放注册，并非仅限受邀者，也不要求参与者必须只使用某个特定 CNCF 项目。
- 活动可以线上或线下举办；形式不是最本质的区别，社区组织方式和区域参与更重要。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - `invite-only` 混淆了开放社区活动与受限邀请活动。
> - 大型商业会议中的厂商主题演讲和产品介绍不能直接作为 KCD 的典型特征。
> - 单纯把 KCD 描述成虚拟活动，也忽略了其地域社区与社区主导的核心定位。

## 知识图谱关联
- **相关概念**：[[Cloud Native Community Collaboration]] — KCD 是促进知识分享与同行连接的具体社区形式。
- **相关概念**：[[CNCF Community Roles and Governance]] — Ambassador 可通过社区活动推广技术并辅导新人。
- **基础依赖**：[[Cloud Native Computing Foundation (CNCF)]] — KCD 服务于更广泛的 Kubernetes 与云原生社区生态。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 10|Exam 5 Q10]]：比较 KCD 的社区主导、区域参与特点与大型商业会议。

### Lightweight Kubernetes Distributions (k3s)

# Lightweight Kubernetes Distributions (k3s) · 轻量级 Kubernetes 发行版（k3s）

> [!abstract] 一句话定义
> k3s 是经 CNCF 认证的轻量级 Kubernetes 发行版，以单一二进制、低资源占用和简便安装著称，适合 IoT、边缘计算及资源受限环境。

## 核心要点
- 通过打包和精简组件降低部署与资源开销，同时保持与标准 Kubernetes 的兼容性和 CNCF 认证。
- 单一二进制简化了安装、升级和节点引导，适合快速构建小规模或边缘集群。
- 默认使用轻量的数据存储选择，也可按高可用需求采用外部数据库等架构。
- 适用于 IoT、边缘、开发测试和资源有限节点；选择发行版仍需评估高可用、网络和生态需求。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - OpenShift 是面向企业级场景的平台，组件和运维体系更重；EKS 是 AWS 托管 Kubernetes 服务，并非本题所指的轻量本地发行版。
> - Docker Swarm 是容器编排工具，不是 Kubernetes 发行版。
> - “轻量”不等于功能残缺或不受支持，k3s 仍可通过 CNCF 一致性认证。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Cluster Architecture]] — k3s 简化安装，但仍提供 Kubernetes 控制平面与节点能力。
- **相关概念**：[[Container Runtime Interface (CRI)]] — 发行版仍需通过标准接口对接容器运行时。
- **相关概念**：[[Cloud Native Computing Foundation (CNCF)]] — CNCF 认证确认其符合 Kubernetes 一致性要求。
- **易混对比**：[[Containers vs Virtual Machines]] — 轻量发行版与容器/虚拟机资源抽象是不同层次，不能混淆。

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 55|Exam 2 Q55]]：识别资源需求低、安装简便且适合 IoT/边缘的 k3s。

### Microservices Resiliency

# Microservices Resiliency · 微服务云原生架构的韧性（Resiliency）

> [!abstract] 一句话定义
> 微服务云原生架构通过服务解耦和故障隔离，使单个服务异常时其他服务仍可运行，从而增强系统面对故障的容错与快速恢复能力。

## 核心要点
- **Resiliency（韧性）**强调系统在组件故障、延迟或异常情况下仍能维持关键能力，并从中恢复。
- 服务边界与独立部署可以限制局部故障的爆炸半径，避免单点问题轻易拖垮整个应用。
- 重试、超时、熔断、限流和优雅降级等机制可进一步加强韧性，服务网格和客户端库可提供部分支持。
- 独立服务也支持更快的开发与迭代，但这是附加收益；服务增多通常会增加监控、日志、测试和编排复杂度。
- 微服务并不天然保证高性能或简化管理，设计不当还会引入分布式事务、网络延迟和运维负担。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 不要把“更快开发迭代”这一次要收益当作微服务最核心的质量保障。
> - 服务数量增加通常让管理更复杂，而非自动简化。
> - 高性能不是微服务天然保证；局部故障隔离与恢复能力才对应本题的韧性。

## 知识图谱关联
- **基础依赖**：[[Cloud Native Architecture Pillars]] — 微服务是云原生架构教学模型的支柱之一。
- **相关概念**：[[Service Mesh]] — 可提供流量管理、重试、熔断和遥测等韧性支撑。
- **相关概念**：[[Envoy Proxy]] — 作为数据平面代理为服务间调用提供流量控制和观测。
- **相关概念**：[[Site Reliability Engineering (SRE)]] — 用 SLO、监控和事件响应验证系统韧性。

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 30|Exam 4 Q30]]：识别微服务通过解耦和故障隔离保障的系统韧性。

### Platform Engineers

# Platform Engineers · 平台工程师（Platform Engineers）

> [!abstract] 一句话定义
> Platform Engineers 负责设计、构建和维护可扩展、安全、可靠的内部平台，使应用开发者能够高效部署、运行和管理服务。

## 核心要点
- 将集群、网络、存储、CI/CD、观测和开发者自助能力整合为标准化平台。
- 通过抽象复杂基础设施降低应用团队的使用门槛，同时实施安全、可靠性和合规护栏。
- 平台接口和自动化应具备可扩展性，减少重复工单，让开发者自助完成常见交付任务。
- 与开发团队、SRE、安全和 FinOps 等角色协作，但平台工程师的核心产品是可持续演进的平台能力。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 系统管理员更偏维护现有设施，DevOps 工程师更偏开发运维流程协作，网络工程师专注路由与交换等设施。
> - 平台工程师不只是“集群管理员”，还负责面向开发者的自助服务与平台产品体验。
> - 成本优化是 FinOps 的核心，平台工程师可提供成本护栏和资源自助能力。

## 知识图谱关联
- **基础依赖**：[[Infrastructure as Code (IaC)]] — 以代码化方式构建和复制平台基础设施。
- **相关概念**：[[GitOps]] — 可通过声明式交付实现平台与应用的自动化管理。
- **易混对比**：[[Site Reliability Engineering (SRE)]] — SRE 聚焦可靠性工程，平台工程聚焦开发者平台能力。
- **相关概念**：[[FinOps]] — 平台与成本团队可共同提供资源治理和支出优化。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 8|Exam 1 Q8]]：识别建设维护底层平台、赋能开发者的 Platform Engineers。

### Semantic Versioning

# Semantic Versioning · 语义化版本（SemVer）

> [!abstract] 一句话定义
> 语义化版本以 `MAJOR.MINOR.PATCH` 三段数字表达兼容性变化，并可附加预发布或构建元数据，帮助使用者判断升级影响。

## 核心要点
- 标准核心格式为 `MAJOR.MINOR.PATCH`，例如 `1.2.3`。
- **MAJOR** 增加表示不兼容的 API/行为变更，**MINOR** 增加表示向后兼容的新功能，**PATCH** 增加表示向后兼容的缺陷修复。
- 预发布版本可在核心版本后附加连字符标签，例如 `1.2.0-beta`；构建元数据可写作 `1.2.0+build.5`。
- 版本号应表达变更语义，而不是仅按发布日期随意递增；使用者可据此制定依赖升级与回滚策略。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - `1.2` 缺少 PATCH，不能作为本题要求的标准三段式 SemVer 示例。
> - `1.2-beta` 同样缺少完整核心版本，标准写法应是 `1.2.0-beta`。
> - `VersionOne` 不是数字核心版本；版本名称或构建编号不能替代 MAJOR.MINOR.PATCH。

## 知识图谱关联
- **相关概念**：[[Software Bill of Materials (SBOM)]] — 组件版本是识别依赖和供应链风险的重要信息。
- **相关概念**：[[Dockerfile]] — 镜像标签可包含语义版本，但 `latest` 不等于不可变版本。
- **相关概念**：[[Rolling Update and Rollback]] — 明确版本语义有助于选择升级和回滚目标。
- **相关概念**：[[Helm]] — Chart 与应用的版本字段应配合发布和依赖管理使用。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 53|Exam 5 Q53]]：从选项中识别符合 `MAJOR.MINOR.PATCH` 的有效语义版本。

### Serverless Architecture

# Serverless Architecture · Serverless 无服务器架构

> [!abstract] 一句话定义
> Serverless 让开发者无需管理底层服务器即可构建和运行应用与服务，由云厂商负责基础设施托管，并按实际用量而非预分配容量计费。

## 核心要点
- 云厂商负责服务器供给、操作系统维护、扩缩容和底层可用性等基础设施工作。
- 函数即服务（FaaS）是常见实现，也包含按请求或事件自动运行的托管服务。
- 计费通常基于调用次数、执行时长或实际资源消耗，闲置时成本可显著降低。
- 开发者仍需处理代码、依赖、超时、冷启动、权限和观测等应用层问题，“无服务器”不等于完全没有服务器。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - 微服务、SOA 是应用拆分或架构风格，容器化是打包运行方式；它们本身不意味着免基础设施管理或按用量计费。
> - Serverless 与微服务可以组合，但不是同义词。
> - Serverless 不是没有服务器，而是服务器运维责任主要由云厂商承担。

## 知识图谱关联
- **相关概念**：[[FinOps]] — 按用量计费需要持续观测和优化云支出。
- **易混对比**：[[Containers vs Virtual Machines]] — 容器和虚拟机涉及不同资源抽象，不直接定义 Serverless 的托管计费模型。
- **相关概念**：[[Container Runtimes (runc, containerd, CRI-O)]] — 底层运行时与 Serverless 的应用托管模式属于不同层级。

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 52|Exam 1 Q52]]：识别免底层基础设施管理并按用量计费的 Serverless 模式。

## 第二部分：真题与逐项解析

### 01 - KCNA Practice Exam 1 · Question 2
## Question 2

> [!question] Q2 · Cloud Native Architecture / Cloud Native Ecosystem
> In the context of cloud native environments, which persona primarily focuses on optimizing cloud costs and financial management?
>
> - [ ] A. DevOps
> - [ ] B. SysOps
> - [ ] C. FinOps
> - [ ] D. NetOps

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[FinOps]]

> [!success]- Answer & Explanation
> **Correct Answer: C. FinOps**
>
> - **A. DevOps** ❌ The correct answer is `FinOps`. This option is incorrect because DevOps primarily focuses on bridging the gap between development and operations teams, ensuring smooth collaboration and delivery of software applications. While cost optimization might be a consideration, it's not their primary focus.
> - **B. SysOps** ❌ The correct answer is `FinOps`. This option is incorrect because SysOps (Systems Operations) typically deals with the day-to-day management of IT systems, infrastructure, and applications. Their main concern is ensuring system uptime, performance, and security, rather than financial management or cost optimization.
> - **C. FinOps** ✅ This is the correct answer. FinOps (Financial Operations) is a relatively new persona that has emerged in cloud native environments. They are primarily responsible for optimizing cloud costs, managing financial resources, and ensuring that the organization gets the best possible return on investment from its cloud spending. FinOps teams work closely with other stakeholders to identify areas of cost optimization, implement cost-saving measures, and develop strategies for financial management.
> - **D. NetOps** ❌ The correct answer is `FinOps`. This option is incorrect because NetOps (Network Operations) focuses primarily on managing network infrastructure, ensuring network uptime, performance, and security. While they might be involved in discussions around cloud costs, their primary concern is the smooth operation of network services, rather than financial management or cost optimization.

### 01 - KCNA Practice Exam 1 · Question 8
## Question 8

> [!question] Q8 · Cloud Native Architecture / Cloud Native Ecosystem
> In a cloud-native organisation, which role is primarily responsible for building and maintaining the underlying platform infrastructure, enabling application developers to deploy and run their services efficiently?
>
> - [ ] A. System Administrators
> - [ ] B. DevOps Engineers
> - [ ] C. Platform Engineers
> - [ ] D. Network Engineers

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Platform Engineers]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Platform Engineers**
>
> - **A. System Administrators** ❌ The correct answer is `Platform Engineers`. This option is incorrect because System Administrators typically focus on managing and maintaining existing infrastructure, rather than building and designing new platforms. While they may be involved in some aspects of platform maintenance, their primary role is not to enable application developers to deploy and run services efficiently.
> - **B. DevOps Engineers** ❌ The correct answer is `Platform Engineers`. This option is incorrect because DevOps Engineers are primarily responsible for bridging the gap between development and operations teams, ensuring smooth deployment and operation of applications. While they may work closely with platform engineers, their primary focus is not on building and maintaining the underlying platform infrastructure.
> - **C. Platform Engineers** ✅ This is the correct answer. Platform Engineers are primarily responsible for designing, building, and maintaining the underlying platform infrastructure in a cloud-native organisation. Their role enables application developers to deploy and run their services efficiently, by providing a scalable, secure, and reliable platform.
> - **D. Network Engineers** ❌ The correct answer is `Platform Engineers`. This option is incorrect because Network Engineers typically focus on designing, implementing, and managing network infrastructure, such as routers, switches, and firewalls. While they may be involved in some aspects of platform infrastructure, their primary role is not to enable application developers to deploy and run services efficiently.

### 01 - KCNA Practice Exam 1 · Question 19
## Question 19

> [!question] Q19 · Cloud Native Architecture / Cloud Native Ecosystem
> What are the three maturity stages a project passes through within the Cloud Native Computing Foundation (CNCF)?
>
> - [ ] A. Sandbox, Incubating, Graduated
> - [ ] B. Alpha, Beta, Stable
> - [ ] C. Proposal, Active, Archived
> - [ ] D. Development, Production, Legacy

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Computing Foundation (CNCF)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Sandbox, Incubating, Graduated**
>
> - **A. Sandbox, Incubating, Graduated** ✅ This is the correct answer. The CNCF defines three maturity levels for its hosted projects: Sandbox (early-stage projects with minimal adoption requirements), Incubating (projects that have demonstrated growing adoption, a healthy contributor base, and adherence to CNCF governance), and Graduated (projects that have reached widespread adoption, documented production use, and a strong, sustainable community). Examples of Graduated projects include Kubernetes, Prometheus, and Envoy.
> - **B. Alpha, Beta, Stable** ❌ The correct answer is `Sandbox, Incubating, Graduated`. This option is incorrect because Alpha, Beta, and Stable are maturity levels used for Kubernetes API resources and feature gates, not for CNCF project lifecycle stages. While related to the cloud-native ecosystem, these terms describe the readiness of individual Kubernetes features rather than the maturity of CNCF-hosted projects.
> - **C. Proposal, Active, Archived** ❌ The correct answer is `Sandbox, Incubating, Graduated`. This option is incorrect because Proposal, Active, and Archived are not the official CNCF project maturity stages. While projects can be archived if they become inactive, the progression path for healthy CNCF projects follows the Sandbox, Incubating, and Graduated model as defined by the CNCF Technical Oversight Committee.
> - **D. Development, Production, Legacy** ❌ The correct answer is `Sandbox, Incubating, Graduated`. This option is incorrect because Development, Production, and Legacy are general software lifecycle terms, not CNCF-specific maturity stages. The CNCF uses its own well-defined framework of Sandbox, Incubating, and Graduated to evaluate and categorise the maturity of open-source cloud-native projects within its ecosystem.

### 01 - KCNA Practice Exam 1 · Question 21
## Question 21

> [!question] Q21 · Cloud Native Architecture / Cloud Native Ecosystem
> A cloud native professional spends their time organizing local meetups to demonstrate CNCF project usage, giving talks at conferences to promote cloud native technologies, and mentoring new contributors in the community. Based on these activities, which CNCF role is this individual most likely fulfilling?
>
> - [ ] A. Project Maintainers
> - [ ] B. CNCF Ambassador
> - [ ] C. Technical Oversight Committee (TOC)
> - [ ] D. Special Interest Group (SIG)

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: B. CNCF Ambassador**
>
> - **A. Project Maintainers** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because Project Maintainers focus on the technical maintenance, code contributions, and governance of specific CNCF projects, not on community evangelism activities like organizing meetups or giving talks.
> - **B. CNCF Ambassador** ✅ This is the correct answer. CNCF Ambassadors are community leaders explicitly tasked with promoting cloud native technologies through activities such as organizing local meetups, speaking at conferences, and mentoring new contributors, as defined in the CNCF Ambassador program documentation.
> - **C. Technical Oversight Committee (TOC)** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because the Technical Oversight Committee handles high-level technical governance, project approvals, and standards for CNCF, not direct community engagement like meetups or mentoring.
> - **D. Special Interest Group (SIG)** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because Special Interest Groups are focused on collaborative work in specific technical areas, such as security or networking, and do not primarily involve community promotion activities like organizing meetups or giving talks.

### 01 - KCNA Practice Exam 1 · Question 23
## Question 23

> [!question] Q23 · Cloud Native Architecture / Cloud Native Ecosystem
> Which of the following is a CNCF project that focuses on providing monitoring and alerting capabilities in a cloud-native environment?
>
> - [ ] A. Envoy
> - [ ] B. Prometheus
> - [ ] C. Istio
> - [ ] D. Helm

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Prometheus]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Prometheus**
>
> - **A. Envoy** ❌ The correct answer is `Prometheus`. This option is incorrect because Envoy is a CNCF project that focuses on providing service proxy and communication capabilities in a cloud-native environment, not monitoring and alerting. Envoy is designed to make it easier to manage service discovery, traffic management, and security in microservices architectures.
> - **B. Prometheus** ✅ This is the correct answer. Prometheus is a CNCF project that provides monitoring and alerting capabilities in a cloud-native environment. It allows users to collect metrics from applications and services, store them in a time-series database, and define alerts based on those metrics. Prometheus is widely used in Kubernetes environments for monitoring and alerting.
> - **C. Istio** ❌ The correct answer is `Prometheus`. This option is incorrect because Istio is a CNCF project that focuses on providing service mesh capabilities in a cloud-native environment, not monitoring and alerting. Istio provides features such as traffic management, security, and observability for microservices architectures, but it does not provide the same level of monitoring and alerting capabilities as Prometheus.
> - **D. Helm** ❌ The correct answer is `Prometheus`. This option is incorrect because Helm is a CNCF project that focuses on providing package management capabilities in a cloud-native environment, specifically for Kubernetes. Helm allows users to easily install and manage applications on Kubernetes clusters, but it does not provide monitoring and alerting capabilities.

### 01 - KCNA Practice Exam 1 · Question 51
## Question 51

> [!question] Q51 · Cloud Native Architecture / Cloud Native Ecosystem
> In a Kubernetes environment, which software is widely used as a lightweight proxy to handle the traffic management between microservices?
>
> - [ ] A. Envoy
> - [ ] B. Prometheus
> - [ ] C. Grafana
> - [ ] D. Fluentd

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Envoy Proxy]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Envoy**
>
> - **A. Envoy** ✅ This is the correct answer. Envoy is a widely used, open-source, lightweight proxy that is designed to handle traffic management between microservices in a Kubernetes environment. It provides features such as service discovery, load balancing, and circuit breaking, making it an ideal choice for managing communication between microservices.
> - **B. Prometheus** ❌ The correct answer is `Envoy`. This option is incorrect because Prometheus is a monitoring system and time series database that is used to collect metrics from applications and services. While it can be used in conjunction with Envoy to monitor traffic management, it is not a proxy itself and does not handle traffic management between microservices.
> - **C. Grafana** ❌ The correct answer is `Envoy`. This option is incorrect because Grafana is a visualization tool that is used to create dashboards for monitoring and analytics. It is often used in conjunction with Prometheus to visualize metrics data, but it is not a proxy and does not handle traffic management between microservices.
> - **D. Fluentd** ❌ The correct answer is `Envoy`. This option is incorrect because Fluentd is a data collector that is used to collect and forward log data from applications and services. While it can be used in conjunction with Envoy to collect logs related to traffic management, it is not a proxy itself and does not handle traffic management between microservices.

### 01 - KCNA Practice Exam 1 · Question 52
## Question 52

> [!question] Q52 · Cloud Native Architecture / Cloud Native Ecosystem
> Which architectural pattern in cloud computing allows you to build and run applications and services without managing infrastructure, typically billed based on usage rather than pre-allocated capacity?
>
> - [ ] A. Microservices
> - [ ] B. Serverless
> - [ ] C. Containerization
> - [ ] D. Service-Oriented Architecture (SOA)

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Serverless Architecture]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Serverless**
>
> - **A. Microservices** ❌ The correct answer is `Serverless`. This option is incorrect because Microservices is an architectural pattern that structures an application as a collection of small, independent services. While microservices can be used in cloud computing, it does not specifically allow you to build and run applications without managing infrastructure.
> - **B. Serverless** ✅ This is the correct answer. Serverless architecture allows developers to write and deploy code without worrying about the underlying infrastructure. With serverless computing, the cloud provider manages the infrastructure, and the user only pays for the compute time consumed by their application or service.
> - **C. Containerization** ❌ The correct answer is `Serverless`. This option is incorrect because Containerization is a lightweight alternative to full machine virtualization that involves encapsulating an application and its dependencies into a single container. While containerization can be used in cloud computing, it does not specifically allow you to build and run applications without managing infrastructure.
> - **D. Service-Oriented Architecture (SOA)** ❌ The correct answer is `Serverless`. This option is incorrect because Service-Oriented Architecture (SOA) is a design pattern that structures an application as a collection of services that communicate with each other. While SOA can be used in cloud computing, it does not specifically allow you to build and run applications without managing infrastructure.

### 02 - KCNA Practice Exam 2 · Question 26
## Question 26

> [!question] Q26 · Cloud Native Architecture / Cloud Native Ecosystem
> In a CNCF project, what is the primary role of governance?
>
> - [ ] A. Define and document how project decisions are made and who has authority in the community
> - [ ] B. Manage the CNCF foundation's legal and financial obligations to its members
> - [ ] C. Operate the physical infrastructure of all Kubernetes clusters running the project in production
> - [ ] D. Decide which vendors are allowed to sell commercial support for the project

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Define and document how project decisions are made and who has authority in the community**
>
> - **A. Define and document how project decisions are made and who has authority in the community** ✅ This is the correct answer. Governance for a CNCF project focuses on how the community makes decisions, who has maintainer or lead roles, how conflicts are resolved, and how new contributors can participate, ensuring the project remains healthy, transparent, and sustainable
> - **B. Manage the CNCF foundation's legal and financial obligations to its members** ❌ The correct answer is 'Define and document how project decisions are made and who has authority in the community'. This option is incorrect because CNCF-level legal and financial responsibilities are handled by the Linux Foundation and CNCF organization, not by an individual project's governance model
> - **C. Operate the physical infrastructure of all Kubernetes clusters running the project in production** ❌ The correct answer is 'Define and document how project decisions are made and who has authority in the community'. This option is incorrect because governance does not operate users' production infrastructure; it may define policies around releases and support, but not run end-user clusters
> - **D. Decide which vendors are allowed to sell commercial support for the project** ❌ The correct answer is 'Define and document how project decisions are made and who has authority in the community'. This option is incorrect because governance does not control which vendors can offer commercial services; it focuses on project decision-making and community roles, not marketplace regulation

### 02 - KCNA Practice Exam 2 · Question 28
## Question 28

> [!question] Q28 · Cloud Native Architecture / Cloud Native Ecosystem
> What does "SIG" stand for in the context of Kubernetes projects?
>
> - [ ] A. Special Interest Group
> - [ ] B. Service Implementation Guide
> - [ ] C. System Integration Gateway
> - [ ] D. Security Inspection Group

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Special Interest Group**
>
> - **A. Special Interest Group** ✅ This is the correct answer. In the context of Kubernetes projects, "SIG" stands for Special Interest Group. These groups are a way to organize and structure the community around specific topics or areas of interest within the Kubernetes project. Each SIG has its own charter, goals, and leadership, and they provide a forum for discussion, collaboration, and decision-making.
> - **B. Service Implementation Guide** ❌ The correct answer is `Special Interest Group`. This option is incorrect because it suggests that "SIG" stands for Service Implementation Guide, which is not accurate in the context of Kubernetes projects. A service implementation guide would be a document or resource that provides guidance on implementing services within a Kubernetes cluster, but this is not what SIGs are about.
> - **C. System Integration Gateway** ❌ The correct answer is `Special Interest Group`. This option is incorrect because it suggests that "SIG" stands for System Integration Gateway, which is also not accurate in the context of Kubernetes projects. A system integration gateway would be a component or service that enables communication and data exchange between different systems or applications, but this has no relation to SIGs.
> - **D. Security Inspection Group** ❌ The correct answer is `Special Interest Group`. This option is incorrect because it suggests that "SIG" stands for Security Inspection Group, which is not accurate in the context of Kubernetes projects. While security is an important aspect of Kubernetes and there may be groups focused on security within the project, this is not what SIGs are about.

### 02 - KCNA Practice Exam 2 · Question 30
## Question 30

> [!question] Q30 · Cloud Native Architecture / Cloud Native Ecosystem
> What primary advantage do collaborative gatherings provide in the cloud-native community?
>
> - [ ] A. They ensure technology standardization across organizations
> - [ ] B. They improve individual coding abilities through structured tutorials
> - [ ] C. They foster teamwork by facilitating idea sharing and professional relationship building
> - [ ] D. They reduce operational costs by leveraging community resources

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Community Collaboration]]

> [!success]- Answer & Explanation
> **Correct Answer: C. They foster teamwork by facilitating idea sharing and professional relationship building**
>
> - **A. They ensure technology standardization across organizations** ❌ The correct answer is 'They foster teamwork by facilitating idea sharing and professional relationship building'. This option is incorrect because collaborative gatherings may involve discussions on standards, but they do not ensure standardization; that is primarily achieved through formal governance bodies, specifications, and organizational policies, not the gatherings themselves.
> - **B. They improve individual coding abilities through structured tutorials** ❌ The correct answer is 'They foster teamwork by facilitating idea sharing and professional relationship building'. This option is incorrect because while some gatherings might include workshops, their primary focus is not on structured tutorials for coding skills; instead, they emphasize community interaction, knowledge sharing, and networking, as documented in events like KubeCon by the Cloud Native Computing Foundation (CNCF).
> - **C. They foster teamwork by facilitating idea sharing and professional relationship building** ✅ This is the correct answer. Collaborative gatherings, such as conferences and meetups in the cloud-native community, are explicitly designed to facilitate idea exchange, professional networking, and teamwork, which drive innovation and community cohesion, as stated in the CNCF's official documentation and event descriptions.
> - **D. They reduce operational costs by leveraging community resources** ❌ The correct answer is 'They foster teamwork by facilitating idea sharing and professional relationship building'. This option is incorrect because while community resources can indirectly lead to cost efficiencies, gatherings themselves do not directly reduce operational costs; they often involve expenses for attendance and focus on collaboration rather than cost reduction, per authoritative sources like CNCF's event guidelines.

### 02 - KCNA Practice Exam 2 · Question 55
## Question 55

> [!question] Q55 · Cloud Native Architecture / Cloud Native Ecosystem
> Which Kubernetes distribution, known for its minimal resource requirements and ease of installation, is particularly well-suited for IoT and edge computing environments?
>
> - [ ] A. OpenShift
> - [ ] B. Docker Swarm
> - [ ] C. k3s
> - [ ] D. EKS

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Lightweight Kubernetes Distributions (k3s)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. k3s**
>
> - **A. OpenShift** ❌ The correct answer is `k3s`. This option is incorrect because OpenShift is a Kubernetes distribution that is more geared towards enterprise environments, requiring more resources and complex setup. It's not particularly well-suited for IoT and edge computing environments where minimal resource requirements are crucial.
> - **B. Docker Swarm** ❌ The correct answer is `k3s`. This option is incorrect because Docker Swarm is a container orchestration tool, but it's not a Kubernetes distribution. While it can be used in IoT and edge computing environments, it doesn't offer the same level of functionality as a full-fledged Kubernetes distribution like k3s.
> - **C. k3s** ✅ This is the correct answer. k3s is a lightweight, certified Kubernetes distribution that is specifically designed for resource-constrained environments such as IoT and edge computing. It has minimal resource requirements and is easy to install, making it an ideal choice for these types of environments.
> - **D. EKS** ❌ The correct answer is `k3s`. This option is incorrect because EKS (Elastic Container Service for Kubernetes) is a managed container service offered by AWS that allows users to run Kubernetes without having to manage the underlying infrastructure. While it can be used in IoT and edge computing environments, it's not particularly well-suited due to its reliance on cloud infrastructure and higher resource requirements.

### 03 - KCNA Practice Exam 3 · Question 22
## Question 22

> [!question] Q22 · Cloud Native Architecture / Cloud Native Ecosystem
> In the Cloud Native Computing Foundation (CNCF) groups, how are conflicts typically resolved?
>
> - [ ] A. Through a majority decision by a central authority
> - [ ] B. By discussion and voting
> - [ ] C. By deferring to the project lead's decision
> - [ ] D. Through automated conflict resolution systems

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: B. By discussion and voting**
>
> - **A. Through a majority decision by a central authority** ❌ The correct answer is `By discussion and voting`. This option is incorrect because CNCF groups are designed to be collaborative and community-driven, rather than relying on a central authority. In fact, the CNCF is known for its open governance model, which emphasizes transparency, inclusivity, and community participation.
> - **B. By discussion and voting** ✅ This is the correct answer. Conflicts in CNCF groups are typically resolved through discussion and voting among the community members. This approach allows for diverse perspectives to be heard and ensures that decisions reflect the collective wisdom of the community. By encouraging open discussion and collaborative decision-making, CNCF groups can find solutions that balance competing interests and priorities.
> - **C. By deferring to the project lead's decision** ❌ The correct answer is `By discussion and voting`. This option is incorrect because while project leads play an important role in guiding their respective projects, they do not have absolute authority to resolve conflicts unilaterally. In fact, the CNCF's governance model emphasizes collaboration and consensus-building among community members, rather than relying on a single individual's decision.
> - **D. Through automated conflict resolution systems** ❌ The correct answer is `By discussion and voting`. This option is incorrect because automated conflict resolution systems are not typically used in CNCF groups. While technology can facilitate communication and collaboration, human judgment and empathy are essential for resolving complex conflicts that require nuance and understanding.

### 03 - KCNA Practice Exam 3 · Question 24
## Question 24

> [!question] Q24 · Cloud Native Architecture / Cloud Native Ecosystem
> A contributor is organizing local meetups about cloud native security, mentoring new Envoy contributors, and presenting CNCF project benefits at industry panels. Which CNCF role do these activities exemplify?
>
> - [ ] A. CNCF Ambassador
> - [ ] B. CNCF Security TAG Lead
> - [ ] C. CNCF End User Awardee
> - [ ] D. CNCF Project Review Committee Member

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: A. CNCF Ambassador**
>
> - **A. CNCF Ambassador** ✅ This is the correct answer. CNCF Ambassadors are officially recognized for promoting cloud native technologies through community engagement activities such as organizing meetups, mentoring contributors on specific projects like Envoy, and presenting CNCF benefits at events, as documented on the CNCF website.
> - **B. CNCF Security TAG Lead** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because CNCF Security TAG Leads focus on providing technical guidance and developing security best practices for cloud native projects, not on broad community evangelism, mentoring, or organizing meetups, as per CNCF TAG documentation.
> - **C. CNCF End User Awardee** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because CNCF End User Awardee is an award given for significant contributions or leadership by end users, not an ongoing role with responsibilities like organizing meetups, mentoring, or presenting; it is a recognition, not a defined community role, based on CNCF award criteria.
> - **D. CNCF Project Review Committee Member** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because CNCF Project Review Committee Members are involved in evaluating new projects for CNCF inclusion based on governance and maturity criteria, not in community-focused activities like organizing meetups, mentoring contributors, or public presentations, according to the CNCF project proposal process.

### 03 - KCNA Practice Exam 3 · Question 26
## Question 26

> [!question] Q26 · Cloud Native Architecture / Cloud Native Ecosystem
> Which Cloud Native Computing Foundation (CNCF) project is specifically designed to provide GitOps-based continuous delivery for Kubernetes workloads?
>
> - [ ] A. Prometheus
> - [ ] B. Envoy
> - [ ] C. Argo CD
> - [ ] D. Fluent Bit

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[GitOps]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Argo CD**
>
> - **A. Prometheus** ❌ The correct answer is `Argo CD`. This option is incorrect because Prometheus is a monitoring and alerting toolkit focused on metrics collection and querying, not a GitOps continuous delivery tool for Kubernetes
> - **B. Envoy** ❌ The correct answer is `Argo CD`. This option is incorrect because Envoy is a high-performance service proxy and communication bus, not a GitOps controller that reconciles Kubernetes state from Git
> - **C. Argo CD** ✅ This is the correct answer. Argo CD is a CNCF project purpose-built for GitOps continuous delivery on Kubernetes, continuously comparing the desired state stored in Git with the live cluster state and automatically reconciling differences
> - **D. Fluent Bit** ❌ The correct answer is `Argo CD`. This option is incorrect because Fluent Bit is a log processor and forwarder for observability pipelines, not a GitOps solution for managing Kubernetes application deployments

### 03 - KCNA Practice Exam 3 · Question 50
## Question 50

> [!question] Q50 · Cloud Native Architecture / Cloud Native Ecosystem
> What are CloudEvents in the context of cloud computing?
>
> - [ ] A. A service provided by cloud providers for managing virtual events
> - [ ] B. A set of standards for describing event data in a common way
> - [ ] C. Cloud-based storage solutions for event-driven applications
> - [ ] D. Network protocols used for inter-cloud communication

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CloudEvents Specification]]

> [!success]- Answer & Explanation
> **Correct Answer: B. A set of standards for describing event data in a common way**
>
> - **A. A service provided by cloud providers for managing virtual events** ❌ The correct answer is `a set of standards for describing event data in a common way`. This option is incorrect because CloudEvents are not a service provided by cloud providers, but rather an open specification for describing event data. Virtual events are also not directly related to CloudEvents.
> - **B. A set of standards for describing event data in a common way** ✅ This is the correct answer. CloudEvents is indeed a set of standards for describing event data in a common way. It provides a standardized and interoperable format for expressing events, making it easier for different systems and applications to understand and process event data.
> - **C. Cloud-based storage solutions for event-driven applications** ❌ The correct answer is `a set of standards for describing event data in a common way`. This option is incorrect because CloudEvents are not cloud-based storage solutions, but rather a specification for event data. While event-driven applications may use CloudEvents, the two concepts are distinct.
> - **D. Network protocols used for inter-cloud communication** ❌ The correct answer is `a set of standards for describing event data in a common way`. This option is incorrect because CloudEvents are not network protocols used for inter-cloud communication. Instead, they provide a standardized format for expressing events that can be used across different systems and applications.

### 04 - KCNA Practice Exam 4 · Question 30
## Question 30

> [!question] Q30 · Cloud Native Architecture / Cloud Native Ecosystem
> The cloud-native architecture centered around microservices proves to be a strong system that ensures what key quality in software systems?
>
> - [ ] A. High performance
> - [ ] B. Resiliency
> - [ ] C. Rapid development
> - [ ] D. Simplified management

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Microservices Resiliency]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Resiliency**
>
> - **A. High performance** ❌ The correct answer is `Resiliency`. This option is incorrect because high performance is not the primary key quality ensured by cloud-native architecture centered around microservices. While microservices can lead to improved performance due to the ability to scale individual services, it's not the main benefit.
> - **B. Resiliency** ✅ This is the correct answer. Cloud-native architecture centered around microservices ensures resiliency as a key quality in software systems. With microservices, if one service experiences issues or goes down, other services can continue to operate independently, reducing the impact of failures and ensuring overall system uptime.
> - **C. Rapid development** ❌ The correct answer is `Resiliency`. This option is incorrect because rapid development is not the primary key quality ensured by cloud-native architecture centered around microservices. While microservices do enable faster development due to smaller codebases and independent deployment, it's a secondary benefit.
> - **D. Simplified management** ❌ The correct answer is `Resiliency`. This option is incorrect because simplified management is not the primary key quality ensured by cloud-native architecture centered around microservices. In fact, managing multiple microservices can add complexity, requiring additional tools and processes for monitoring, logging, and orchestration.

### 04 - KCNA Practice Exam 4 · Question 32
## Question 32

> [!question] Q32 · Cloud Native Architecture / Cloud Native Ecosystem
> Which statement best describes Envoy in a cloud-native microservices architecture?
>
> - [ ] A. A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service mesh architectures like Istio
> - [ ] B. A CNCF incubating project that provides a centralized API gateway for exposing microservices to external clients
> - [ ] C. A Kubernetes-native controller responsible for scheduling pods across nodes and managing service discovery
> - [ ] D. A distributed tracing backend that aggregates spans and provides a UI for visualizing microservice call graphs

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Envoy Proxy]]

> [!success]- Answer & Explanation
> **Correct Answer: A. A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service mesh architectures like Istio**
>
> - **A. A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service mesh architectures like Istio** ✅ This is the correct answer. Envoy is a CNCF graduated project (since November 2018) that functions as a high-performance network proxy, providing traffic management, load balancing, and observability for microservices. It is the standard data plane component in service meshes like Istio.
> - **B. A CNCF incubating project that provides a centralized API gateway for exposing microservices to external clients** ❌ The correct answer is 'A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service meshes'. This option is incorrect because Envoy is a CNCF graduated project, not incubating. While it can be used in API gateways (e.g., via Emissary-ingress), its primary role is a general-purpose proxy for service-to-service communication, not exclusively an API gateway.
> - **C. A Kubernetes-native controller responsible for scheduling pods across nodes and managing service discovery** ❌ The correct answer is 'A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service meshes'. This option is incorrect because Envoy is not a Kubernetes controller. Pod scheduling is handled by the Kubernetes scheduler, and service discovery is managed by kube-dns/coreDNS. Envoy operates as a proxy layer, separate from Kubernetes control plane functions.
> - **D. A distributed tracing backend that aggregates spans and provides a UI for visualizing microservice call graphs** ❌ The correct answer is 'A CNCF graduated project that acts as a dedicated high-speed proxy, widely used as the data plane in service meshes'. This option is incorrect because Envoy is not a tracing backend. It generates trace data and forwards it to dedicated tracing systems (e.g., Jaeger or Zipkin), but it does not aggregate spans or provide visualization UIs itself.

### 04 - KCNA Practice Exam 4 · Question 34
## Question 34

> [!question] Q34 · Cloud Native Architecture / Cloud Native Ecosystem
> A cloud native advocate is observed hosting workshops to demonstrate CNCF project usage, presenting at industry events to advocate for cloud native technologies, and guiding newcomers through their first contributions to the community. Based on these activities, which CNCF role is this individual most likely fulfilling?
>
> - [ ] A. Technical Oversight Committee (TOC)
> - [ ] B. Project Maintainers
> - [ ] C. Special Interest Group (SIG)
> - [ ] D. CNCF Ambassador

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[CNCF Community Roles and Governance]]

> [!success]- Answer & Explanation
> **Correct Answer: D. CNCF Ambassador**
>
> - **A. Technical Oversight Committee (TOC)** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because the TOC is responsible for technical governance, project oversight, and standards within CNCF, not for community-focused activities like workshops, event presentations, or onboarding newcomers.
> - **B. Project Maintainers** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because Project Maintainers focus on the development, code maintenance, and contribution management of specific CNCF projects, rather than broad advocacy, public speaking, or community mentorship.
> - **C. Special Interest Group (SIG)** ❌ The correct answer is `CNCF Ambassador`. This option is incorrect because SIGs are collaborative groups that address specific technical domains within CNCF, and while they may involve community interaction, the described activities are not the primary function of SIGs; the CNCF Ambassador role explicitly encompasses advocacy, education, and newcomer guidance.
> - **D. CNCF Ambassador** ✅ This is the correct answer. The CNCF Ambassador role is defined for individuals who actively promote cloud native technologies through workshops, public speaking at events, and mentoring new contributors, directly matching the observed activities as per CNCF's official program documentation.

### 04 - KCNA Practice Exam 4 · Question 36
## Question 36

> [!question] Q36 · Cloud Native Architecture / Cloud Native Ecosystem
> Which organization oversees the development and standardization of cloud-native technologies including Kubernetes?
>
> - [ ] A. Cloud Native Computing Foundation
> - [ ] B. Container Network Coordination Forum
> - [ ] C. Centralized Network Configuration Federation
> - [ ] D. Cluster Node Compliance Foundation

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Computing Foundation (CNCF)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Cloud Native Computing Foundation**
>
> - **A. Cloud Native Computing Foundation** ✅ This is the correct answer. The Cloud Native Computing Foundation (CNCF), part of the Linux Foundation, is the organization responsible for overseeing the development and standardization of cloud-native technologies, including Kubernetes, as stated in its official documentation and project listings.
> - **B. Container Network Coordination Forum** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because `Container Network Coordination Forum` is not a recognized organization; no such entity exists in the field of cloud-native technology standardization, and Kubernetes development is managed by CNCF.
> - **C. Centralized Network Configuration Federation** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because `Centralized Network Configuration Federation` is not a valid organization; it is not associated with any official standardization efforts for cloud-native technologies like Kubernetes, which are overseen by CNCF.
> - **D. Cluster Node Compliance Foundation** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because `Cluster Node Compliance Foundation` is not an existing organization; compliance and development for Kubernetes and cloud-native technologies are handled by CNCF, as per authoritative sources.

### 04 - KCNA Practice Exam 4 · Question 54
## Question 54

> [!question] Q54 · Cloud Native Architecture / Cloud Native Ecosystem
> In cloud computing, which approach is best suited for simultaneously managing security threats and optimising costs by identifying unusual activities?
>
> - [ ] A. Cloud Cost Reduction
> - [ ] B. Cloud Anomaly Detection
> - [ ] C. Cloud Resource Allocation
> - [ ] D. Cloud Service Efficiency

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Anomaly Detection]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Cloud Anomaly Detection**
>
> - **A. Cloud Cost Reduction** ❌ The correct answer is `Cloud Anomaly Detection`. This option is incorrect because it focuses solely on reducing costs, which does not necessarily involve managing security threats or identifying unusual activities. While cost reduction is an important aspect of cloud computing, it does not address the specific requirements mentioned in the question.
> - **B. Cloud Anomaly Detection** ✅ This is the correct answer. Cloud Anomaly Detection is a approach that involves monitoring and analyzing cloud-based systems to identify unusual patterns of activity that could indicate potential security threats. By detecting anomalies, organizations can take proactive measures to mitigate risks and optimize costs associated with managing security threats.
> - **C. Cloud Resource Allocation** ❌ The correct answer is `Cloud Anomaly Detection`. This option is incorrect because it focuses on allocating resources within the cloud environment, which does not necessarily involve identifying unusual activities or managing security threats. While resource allocation is an important aspect of cloud computing, it does not address the specific requirements mentioned in the question.
> - **D. Cloud Service Efficiency** ❌ The correct answer is `Cloud Anomaly Detection`. This option is incorrect because it focuses on optimizing the efficiency of cloud services, which does not necessarily involve managing security threats or identifying unusual activities. While service efficiency is an important aspect of cloud computing, it does not address the specific requirements mentioned in the question.

### 05 - KCNA Practice Exam 5 · Question 1
## Question 1

> [!question] Q1 · Cloud Native Architecture / Cloud Native Ecosystem
> In Kubernetes, which feature is effective for managing costs by allowing for the categorisation and organisation of resources?
>
> - [ ] A. Namespaces
> - [ ] B. Annotations
> - [ ] C. Labels
> - [ ] D. Taints and Tolerations

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Kubernetes Labels and Selectors]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Labels**
>
> - **A. Namespaces** ❌ The correct answer is `Labels`. This option is incorrect because Namespaces are primarily used to divide cluster resources between multiple users or projects, providing a way to isolate and manage resources. While they do provide some level of categorization, they are not as flexible or granular as Labels.
> - **B. Annotations** ❌ The correct answer is `Labels`. This option is incorrect because Annotations are used to attach arbitrary non-identifying metadata to objects, such as text notes or tags. They are not designed for categorizing or organizing resources in a way that would be effective for managing costs.
> - **C. Labels** ✅ This is the correct answer. Labels are key-value pairs attached to objects, such as pods or services, and provide a flexible way to categorize and organize resources. By using labels, you can select and manage groups of resources based on specific criteria, making it easier to manage costs by allocating resources to specific teams, projects, or environments.
> - **D. Taints and Tolerations** ❌ The correct answer is `Labels`. This option is incorrect because Taints and Tolerations are used to influence the scheduling of pods on nodes with specific properties. While they do provide a way to categorize nodes, they are not designed for managing costs by categorizing resources in the same way that Labels do.

### 05 - KCNA Practice Exam 5 · Question 10
## Question 10

> [!question] Q10 · Cloud Native Architecture / Cloud Native Ecosystem
> A platform team lead is evaluating events for her team's professional development. How do Kubernetes Community Days (KCDs) typically differ from large commercial Kubernetes conferences?
>
> - [ ] A. KCDs are community-driven events focused in a specific region or city
> - [ ] B. KCDs are invite-only events for users using CNCF projects
> - [ ] C. KCDs are sponsored events with vendor keynotes and product overviews
> - [ ] D. KCDs are virtual events that anyone can attend

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Kubernetes Community Days (KCD)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. KCDs are community-driven events focused in a specific region or city**
>
> - **A. KCDs are community-driven events focused in a specific region or city** ✅ This is the correct answer. Kubernetes Community Days are community-organized events that emphasize local or regional engagement, as defined by the Cloud Native Computing Foundation (CNCF), contrasting with large commercial conferences that are global and vendor-centric.
> - **B. KCDs are invite-only events for users using CNCF projects** ❌ The correct answer is `KCDs are community-driven events focused in a specific region or city`. This option is incorrect because KCDs are open-registration events accessible to all, not restricted to invitees or specific CNCF project users, per CNCF event policies.
> - **C. KCDs are sponsored events with vendor keynotes and product overviews** ❌ The correct answer is `KCDs are community-driven events focused in a specific region or city`. This option is incorrect because KCDs minimize commercial content in favor of community-led sessions, whereas large commercial conferences feature prominent vendor keynotes and product promotions.
> - **D. KCDs are virtual events that anyone can attend** ❌ The correct answer is `KCDs are community-driven events focused in a specific region or city`. This option is incorrect because KCDs are often in-person with regional focus, not exclusively virtual; large conferences also offer virtual access, so this is not a key differentiator.

### 05 - KCNA Practice Exam 5 · Question 12
## Question 12

> [!question] Q12 · Cloud Native Architecture / Cloud Native Ecosystem
> Who is responsible for the governance and operation of hosted projects under the Cloud Native Computing Foundation (CNCF)?
>
> - [ ] A. The individual project maintainers
> - [ ] B. The Linux Foundation
> - [ ] C. The CNCF Technical Oversight Committee
> - [ ] D. The Open Source Initiative

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Computing Foundation (CNCF)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. The CNCF Technical Oversight Committee**
>
> - **A. The individual project maintainers** ❌ The correct answer is `The CNCF Technical Oversight Committee`. This option is incorrect because while individual project maintainers may be responsible for the day-to-day maintenance and development of their respective projects, they do not have overall governance and operational responsibility for hosted projects under the CNCF. That responsibility lies with a higher governing body.
> - **B. The Linux Foundation** ❌ The correct answer is `The CNCF Technical Oversight Committee`. This option is incorrect because while the Linux Foundation provides financial and logistical support to the CNCF, it does not have direct governance or operational responsibility for hosted projects under the CNCF. The Linux Foundation's role is more focused on providing a neutral home for open-source projects.
> - **C. The CNCF Technical Oversight Committee** ✅ This is the correct answer. The CNCF Technical Oversight Committee (TOC) is responsible for the governance and operation of hosted projects under the CNCF. The TOC provides technical guidance, oversight, and decision-making for the projects hosted under the CNCF umbrella. It ensures that projects are aligned with the CNCF's mission and goals, and that they meet certain standards for quality, security, and community engagement.
> - **D. The Open Source Initiative** ❌ The correct answer is `The CNCF Technical Oversight Committee`. This option is incorrect because the Open Source Initiative (OSI) is a separate organization focused on promoting open-source software and providing a certification program for open-source licenses. While the OSI may provide guidance on open-source licensing and best practices, it does not have governance or operational responsibility for hosted projects under the CNCF.

### 05 - KCNA Practice Exam 5 · Question 14
## Question 14

> [!question] Q14 · Cloud Native Architecture / Cloud Native Ecosystem
> What does CNCF stand for in the context of cloud-native computing?
>
> - [ ] A. Cloud Native Computing Foundation
> - [ ] B. Comprehensive Network Computing Framework
> - [ ] C. Containerized Network Configuration Facility
> - [ ] D. Cloud Network Coordination Federation

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Computing Foundation (CNCF)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Cloud Native Computing Foundation**
>
> - **A. Cloud Native Computing Foundation** ✅ This is the correct answer. The CNCF stands for Cloud Native Computing Foundation, which is a non-profit organization that aims to promote and sustain the growth of cloud-native computing technologies. It was founded in 2015 by Google and other industry leaders to create a neutral home for open-source projects like Kubernetes.
> - **B. Comprehensive Network Computing Framework** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because Comprehensive Network Computing Framework does not match any known organization or concept related to cloud-native computing. While it may sound plausible, there is no evidence of such an entity existing in the industry.
> - **C. Containerized Network Configuration Facility** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because Containerized Network Configuration Facility does not accurately describe the CNCF's purpose or scope. While containerization and network configuration are related to cloud-native computing, this name does not match any known organization or project.
> - **D. Cloud Network Coordination Federation** ❌ The correct answer is `Cloud Native Computing Foundation`. This option is incorrect because Cloud Network Coordination Federation does not match any known organization or concept related to cloud-native computing. While it may sound similar, there is no evidence of such an entity existing in the industry.

### 05 - KCNA Practice Exam 5 · Question 28
## Question 28

> [!question] Q28 · Cloud Native Architecture / Cloud Native Ecosystem
> When categorizing cloud-native tools for microservices architectures, Istio is primarily identified as which type of technology?
>
> - [ ] A. Persistent Storage
> - [ ] B. Container Orchestration
> - [ ] C. CI/CD
> - [ ] D. Service Mesh

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Service Mesh]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Service Mesh**
>
> - **A. Persistent Storage** ❌ The correct answer is `Service Mesh`. This option is incorrect because Istio does not handle data storage; it is designed for managing service-to-service communication, security, and observability in microservices architectures.
> - **B. Container Orchestration** ❌ The correct answer is `Service Mesh`. This option is incorrect because container orchestration involves managing container lifecycles, scaling, and deployments, which is the role of tools like Kubernetes, while Istio functions as a service mesh on top of such orchestrators.
> - **C. CI/CD** ❌ The correct answer is `Service Mesh`. This option is incorrect because CI/CD (Continuous Integration/Continuous Deployment) pertains to automating build, test, and deployment processes, whereas Istio is focused on runtime aspects like traffic control and service security.
> - **D. Service Mesh** ✅ This is the correct answer. Istio is a service mesh that provides capabilities such as traffic management, service discovery, load balancing, and security for microservices, as documented by the Istio project and the Cloud Native Computing Foundation.

### 05 - KCNA Practice Exam 5 · Question 30
## Question 30

> [!question] Q30 · Cloud Native Architecture / Cloud Native Ecosystem
> What are the four pillars of Cloud Native Architecture?
>
> - [ ] A. Microservices, Containers, DevOps, CI/CD
> - [ ] B. Virtual Machines, Containers, DevOps, CI/CD
> - [ ] C. Microservices, Serverless, Agile, Containers
> - [ ] D. Containers, DevOps, Big Data, Serverless

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Cloud Native Architecture Pillars]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Microservices, Containers, DevOps, CI/CD**
>
> - **A. Microservices, Containers, DevOps, CI/CD** ✅ This is the correct answer. The four pillars of Cloud Native Architecture are indeed Microservices, Containers, DevOps, and CI/CD. Microservices refer to the design pattern that structures an application as a collection of small, independent services. Each microservice is responsible for a specific business capability and can be developed, tested, and deployed independently. Containers provide a lightweight and portable way to deploy applications, allowing for efficient use of resources and easy scaling. DevOps is a set of practices that combines software development (Dev) and IT operations (Ops) to improve the speed, quality, and reliability of software releases and deployments. CI/CD stands for Continuous Integration and Continuous Delivery/Deployment, which are practices that automate the build, test, and deployment of software applications, ensuring that changes are properly validated and deployed quickly and reliably.
> - **B. Virtual Machines, Containers, DevOps, CI/CD** ❌ The correct answer is `Microservices, Containers, DevOps, CI/CD`. This option is incorrect because Virtual Machines are not a pillar of Cloud Native Architecture. While virtual machines can be used in cloud environments, they are not as lightweight or portable as containers, which are specifically designed for cloud native applications.
> - **C. Microservices, Serverless, Agile, Containers** ❌ The correct answer is `Microservices, Containers, DevOps, CI/CD`. This option is incorrect because Serverless and Agile are not pillars of Cloud Native Architecture. While serverless computing can be used in cloud environments, it is a specific deployment model rather than a foundational pillar. Agile is a software development methodology that can be used with cloud native applications, but it is not a technical pillar.
> - **D. Containers, DevOps, Big Data, Serverless** ❌ The correct answer is `Microservices, Containers, DevOps, CI/CD`. This option is incorrect because Big Data and Serverless are not pillars of Cloud Native Architecture. While big data processing can be done in cloud environments, it is not a foundational pillar. As mentioned earlier, serverless computing is a specific deployment model rather than a technical pillar.

### 05 - KCNA Practice Exam 5 · Question 53
## Question 53

> [!question] Q53 · Cloud Native Architecture / Cloud Native Ecosystem
> Which of the following is a valid example of semantic versioning?
>
> - [ ] A. 1.2.3
> - [ ] B. 1.2
> - [ ] C. VersionOne
> - [ ] D. 1.2-beta

#kcna/cloud-native-architecture/ecosystem

> [!tip] 知识图谱关联
> [[Semantic Versioning]]

> [!success]- Answer & Explanation
> **Correct Answer: A. 1.2.3**
>
> - **A. 1.2.3** ✅ This is the correct answer. Semantic versioning follows a "MAJOR.MINOR.PATCH" format, where each of the numbers represents a specific level of change: MAJOR for incompatible changes, MINOR for backward-compatible new functionality, and PATCH for backward-compatible bug fixes. "1.2.3" perfectly fits this structure, making it a valid semantic version.
> - **B. 1.2** ❌ The correct answer is `1.2.3`. While "1.2" partially resembles a semantic version, it is incomplete because it is missing the PATCH version. A valid semantic version requires three numeric components.
> - **C. VersionOne** ❌ The correct answer is `1.2.3`. "VersionOne" is not a valid semantic version, as semantic versioning requires a numeric format (MAJOR.MINOR.PATCH), not a descriptive name or word.
> - **D. 1.2-beta** ❌ The correct answer is `1.2.3`. While "1.2-beta" looks like it could be part of a semantic versioning format, it is not valid in this context because it lacks the PATCH number and includes a prerelease label without the full "MAJOR.MINOR.PATCH" structure. Pre-release labels can be added after the PATCH version, but the core version still needs to be complete.

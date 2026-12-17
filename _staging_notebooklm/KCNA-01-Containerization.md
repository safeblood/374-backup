# KCNA · Containerization（容器化）

> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。
> 本域包含 11 张原子知识卡片、20 道真题（含全部 4 个选项的逐项解析）。

## 第一部分：原子知识卡片

### Container Runtime Interface (CRI)

# Container Runtime Interface (CRI) · 容器运行时接口（CRI）

> [!abstract] 一句话定义
> CRI 是 kubelet 与容器运行时之间的标准化 gRPC 接口，解耦 Kubernetes 与底层容器运行时，使 containerd、CRI-O 等运行时能以统一方式被调用。

## 核心要点
- **核心作用**：CRI 定义了 kubelet 与容器运行时交互的标准 API（基于 gRPC），本身不是执行代理，也不负责调度或网络负载均衡。
- **兼容范围**：containerd、CRI-O 均实现了 CRI；Kata Containers 也可通过兼容 CRI 的运行时层接入；VirtualBox 是虚拟机 Hypervisor，与 CRI 不兼容。
- **kubelet 的指挥与资源管控**：kubelet 解析 Pod 定义，通过 CRI 调用运行时创建、删除和管理容器；同时根据 Pod 的 `resources` 配置设置并维护 cgroups，直接监控和执行 CPU、内存资源边界，并向 API Server 汇报节点与 Pod 状态。
- **运行时故障的影响**：节点容器运行时不工作时，kubelet 无法启动新 Pod；但已运行的存量容器可能继续存活，不会立即全部终止。
- **节点与网络表现**：运行时故障通常导致节点变为 `NotReady`，控制平面不会自动删除该节点；跨节点网络由 CNI 和 kube-proxy 负责，不受容器运行时故障影响。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **VirtualBox 不兼容 CRI**：VirtualBox 是虚拟机 Hypervisor，不是容器运行时。
> - **CRI vs CNI vs 其他组件**：CRI 管容器运行时接口，CNI 管容器网络，Scheduler 管 Pod 调度，监控组件管指标采集。
> - **运行时故障 ≠ 存量 Pod 立即全灭**：新 Pod 无法启动、节点 NotReady，但运行中的容器通常不会立即被全部杀死，控制平面也不会自动删除节点。
> - **主次关系不可颠倒**：kubelet 读取 Pod 定义并通过 CRI 指挥运行时；kube-proxy、API Server、Scheduler 及控制平面的控制器均不是节点上的容器资源执行者。

## 知识图谱关联
- **基础依赖**：[[kubelet]] — kubelet 是 CRI 的客户端，负责解析 Pod 并通过 CRI 下发容器操作与 cgroups 限制
- **相关概念**：[[Container Runtimes (runc, containerd, CRI-O)]] — containerd 与 CRI-O 是 CRI 的主要实现
- **易混对比**：[[Container Network Interface (CNI)]] — CNI 负责容器网络接入，CRI 负责容器生命周期管理

## 相关题目（共 6 题）
- [[02 - KCNA Practice Exam 2#Question 1|Exam 2 Q1]]：与 Kubernetes CRI 不兼容的技术是虚拟机 Hypervisor（如 VirtualBox）。
- [[02 - KCNA Practice Exam 2#Question 7|Exam 2 Q7]]：CRI 的主要目的是标准化 kubelet 与容器运行时之间的交互接口。
- [[02 - KCNA Practice Exam 2#Question 9|Exam 2 Q9]]：节点容器运行时故障时，新 Pod 无法启动且节点通常 NotReady，但已运行容器不会立即全部终止。
- [[03 - KCNA Practice Exam 3#Question 20|Exam 3 Q20]]：与 CRI 交互的 Kubernetes 组件是节点上的 kubelet。
- [[03 - KCNA Practice Exam 3#Question 23|Exam 3 Q23]]：直接根据 Pod spec 设置并维护 cgroups、监控执行 CPU/内存边界的节点代理是 kubelet。
- [[03 - KCNA Practice Exam 3#Question 58|Exam 3 Q58]]：节点上按 Pod 定义负责运行容器的是容器运行时（由 kubelet 通过 CRI 调用）。

### Container Runtimes (runc, containerd, CRI-O)

# Container Runtimes (runc, containerd, CRI-O) · 容器运行时：runc、containerd 与 CRI-O

> [!abstract] 一句话定义
> 容器运行时是工作节点上直接负责创建、启动、停止和监控容器进程的软件组件，通过 CRI 接收 kubelet 指令，并在底层遵循 OCI 规范运行容器。

## 核心要点
- **节点上的直接执行者**：Container Runtime 直接负责运行容器并管理其生命周期；kubelet 只负责管理 Pod 并调用运行时，不直接执行容器进程。
- **runc**：OCI Runtime Specification 的官方参考实现（reference implementation），轻量、可移植，负责直接创建和启动容器。
- **containerd**：通用的高层容器运行时守护进程（daemon），支持 CRI，管理镜像与容器生命周期，内部同样调用 `runc` 等底层 OCI 运行时。
- **CRI-O**：专为 Kubernetes 设计的轻量级容器运行时，原生符合 Kubernetes CRI，底层通过 OCI 运行时运行容器。

| 运行时 | 核心定位 | 关键考点 |
| --- | --- | --- |
| runc | OCI 运行时规范的参考实现 | 底层直接创建/启动容器 |
| containerd | 通用高层容器运行时守护进程 | 支持 CRI，内部调用 runc |
| CRI-O | 专为 Kubernetes 设计的轻量级运行时 | 原生符合 CRI |
| Docker | 容器化平台/产品 | 使用 OCI 规范，非参考实现 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Docker 不是参考实现**：Docker 是采用 OCI 规范的容器平台，OCI 运行时规范的参考实现是 `runc`。
> - **containerd ≠ 专为 K8s 设计**：containerd 是通用容器运行时守护进程；专为 Kubernetes 设计且原生符合 CRI 的轻量级运行时是 CRI-O。
> - **kubelet 不直接运行容器**：kubelet 通过 CRI 指挥运行时，真正执行容器进程的是容器运行时。
> - **LXC 不符合 CRI**：LXC 是 Linux 内核隔离特性的用户空间接口，不是符合 CRI 的 Kubernetes 容器运行时。

## 知识图谱关联
- **基础依赖**：[[Open Container Initiative (OCI)]] — runc 实现 OCI 运行时规范，containerd 与 CRI-O 遵循 OCI 镜像和运行时标准
- **相关概念**：[[Container Runtime Interface (CRI)]] — kubelet 通过 CRI 调用 containerd 和 CRI-O 管理容器
- **易混对比**：[[kubelet]] — kubelet 是节点 Pod 管理代理，容器运行时是真正执行容器进程的组件

## 相关题目（共 3 题）
- [[01 - KCNA Practice Exam 1#Question 1|Exam 1 Q1]]：OCI 运行时规范的官方参考实现是 runc。
- [[01 - KCNA Practice Exam 1#Question 3|Exam 1 Q3]]：专为 Kubernetes 设计、符合 CRI 的轻量级容器运行时是 CRI-O。
- [[01 - KCNA Practice Exam 1#Question 38|Exam 1 Q38]]：Kubernetes 节点上直接负责运行容器的组件是容器运行时（如 containerd、CRI-O）。

### Dockerfile

# Dockerfile · Dockerfile 镜像构建

> [!abstract] 一句话定义
> Dockerfile 是包含基础镜像、依赖安装、文件复制、环境变量和启动命令等指令的文本构建配方，用于构建容器镜像；其中 `USER` 指令决定容器进程的运行身份。

## 核心要点
- **镜像构建配方**：Dockerfile 描述镜像构建过程，常见指令包括 `FROM`（基础镜像）、`COPY`/`ADD`（复制文件）、`RUN`（安装依赖）、`ENV`（环境变量）和 `CMD`/`ENTRYPOINT`（启动命令）。
- **构建与运行的关系**：Dockerfile 产出的镜像随后由容器运行时用来启动容器；运行时配置和网络/存储设置发生在容器运行阶段。
- **`USER` 指令与安全风险**：`USER` 指定容器启动后运行进程的用户身份。若省略 `USER`，容器默认以 `root` 身份运行，一旦应用存在漏洞被攻破，攻击者将获得容器内高权限，带来显著安全风险。
- **非 root 最佳实践**：在镜像中创建专用非特权用户并通过 `USER` 切换，同时在 Kubernetes 中配合 Pod Security Standards（PSS）的 Restricted 级别强制非 root 运行。

```dockerfile
FROM alpine:3.19
RUN addgroup -S app && adduser -S app -G app
USER app
CMD ["sleep", "infinity"]
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **多容器编排不是 Dockerfile 职责**：多容器部署自动化属于 Docker Compose 或 Kubernetes 编排。
> - **持久卷不属于 Dockerfile**：创建持久卷属于 Docker volumes 或 Kubernetes PV/PVC 管理。
> - **省略 USER 的真实风险是 root 高权限**：它不会影响默认网络配置、存储使用效率或容器水平扩展能力，这些分别由网络插件、镜像/卷管理和编排器负责。

## 知识图谱关联
- **基础依赖**：[[Open Container Initiative (OCI)]] — Dockerfile 构建出的镜像遵循 OCI 镜像格式标准
- **相关概念**：[[Docker Multistage Builds]] — 通过多个 FROM 阶段优化 Dockerfile 的镜像体积与安全性
- **易混对比**：[[Kubernetes Security Context]] — Dockerfile USER 在构建期设定默认用户，SecurityContext 在 K8s 运行期强制指定安全属性

## 相关题目（共 2 题）
- [[05 - KCNA Practice Exam 5#Question 9|Exam 5 Q9]]：Dockerfile 是定义基础镜像、文件复制、依赖安装和启动命令等镜像构建指令的配方文件。
- [[04 - KCNA Practice Exam 4#Question 6|Exam 4 Q6]]：Dockerfile 省略 USER 指令会使容器默认以 root 运行，应用被攻破后将带来高权限安全风险。

### Kubernetes Security Context

# Kubernetes Security Context · Kubernetes 安全上下文（SecurityContext）

> [!abstract] 一句话定义
> Kubernetes Security Context（`securityContext`）在 Pod 或容器级别定义工作负载的运行时安全属性，如运行用户、capabilities、只读根文件系统和 SELinux 标签。

## 核心要点
- **核心职能**：定义 Pod 或容器级别的安全执行设置，包括运行用户/组（`runAsUser`、`runAsGroup`、`runAsNonRoot`）、文件系统权限（`fsGroup`、`readOnlyRootFilesystem`）、Linux capabilities 及 SELinux 标签等，部分设置可作用于 Pod 内全部容器。
- **作用层级对比**：Security Context 作用于节点上的容器/Pod 执行与运行时层面；Security Policies（如 Kyverno 策略、OPA Gatekeeper，及已移除的 PodSecurityPolicy）作用于集群控制平面准入层，定义并强制全集群或命名空间遵守的安全规则。
- **历史演进**：PodSecurityPolicy（PSP）已在 Kubernetes 1.25 中移除，由 Pod Security Admission（PSA，实施 PSS）及 Kyverno、OPA Gatekeeper 等策略引擎接替。
- **职责边界**：网络隔离由 NetworkPolicy 负责；资源约束由 Requests、Limits 和 ResourceQuota 负责；节点防火墙与访问控制属于 Node Security。

| 维度 | Security Context | Security Policies（PSA / Kyverno / OPA） |
| --- | --- | --- |
| 作用范围 | 单个 Pod 或容器 | 集群或命名空间级准入控制 |
| 工作层面 | 节点运行时执行层 | 控制平面 API 准入层 |
| 典型配置 | `runAsNonRoot`、只读根文件系统 | 校验是否强制非 root、禁止特权容器 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **范围不可颠倒**：不是“策略只针对单个容器而 Context 针对整个集群”，恰好相反。
> - **网络与配额不归 Context 管**：NetworkPolicy 管 Pod 间流量隔离；Requests/Limits/ResourceQuota 管 CPU/内存资源总量；节点加固属于 Node Security。
> - **PSP 已废弃**：答题时若涉及新版 Kubernetes，应选 Pod Security Admission（PSS）而非 PodSecurityPolicy。

## 知识图谱关联
- **基础依赖**：[[Pod Security Admission (PSA) and PSS]] — PSA 在准入阶段校验 Pod 的 securityContext 是否符合 PSS 要求
- **相关概念**：[[Dockerfile]] — Dockerfile 的 USER 指令与运行期 securityContext 共同决定容器进程权限
- **易混对比**：[[Kubernetes NetworkPolicy]] — NetworkPolicy 管网络流量隔离，SecurityContext 管进程与文件系统安全属性

## 相关题目（共 2 题）
- [[05 - KCNA Practice Exam 5#Question 11|Exam 5 Q11]]：Security Context 的主要职能是定义 Pod 或容器级别的运行用户、权限和 SELinux 等安全设置。
- [[03 - KCNA Practice Exam 3#Question 49|Exam 3 Q49]]：Security Context 作用于节点容器运行时层，而 Security Policies 在控制平面准入阶段强制集群级安全规则。

### Linux cgroups vs Namespaces

# Linux cgroups vs Namespaces · Linux cgroups 与 Namespaces 隔离机制

> [!abstract] 一句话定义
> Linux Namespaces 隔离容器的系统资源视图，而 cgroups（控制组）负责限制、统计和隔离进程的 CPU、内存等资源用量，二者共同构成容器隔离的底层内核机制。

## 核心要点
- **cgroups（控制组）**：用于限制（limit）、统计（account）和隔离进程或进程组的 CPU、内存等资源用量，是 Kubernetes 实现容器资源配额与限制的底层内核机制（由 kubelet 根据 Pod `resources` 配置维护）。
- **Linux Namespaces**：隔离全局系统资源视图（如 PID、Network、Mount、UTS、User），让容器拥有独立的运行环境，但不直接限制资源用量。
- **Pod 内的 Network Namespace 共享**：同一 Pod 中的多个容器通常共享同一个 Linux Network namespace，因此共享同一 Pod IP 与端口空间，容器间可通过 `localhost` 或 Pod IP 直接通信（需注意端口冲突）。
- **其他命名空间的隔离**：同一 Pod 内各容器的 Mount namespace 和 User namespace 通常保持隔离，以提供独立的文件系统层级和用户 ID 映射。
- **其他 Linux 安全/网络机制**：SELinux 提供基于强制访问控制（MAC）的安全策略；iptables 用于报文过滤与 NAT，二者均不负责进程资源配额限制。

| 内核机制 | 核心作用 | 是否限制资源用量 |
| --- | --- | --- |
| cgroups | 限制与核算 CPU、内存等资源 | 是 |
| Namespaces | 隔离 PID、网络、挂载等系统视图 | 否 |
| SELinux | 强制访问控制（MAC）安全策略 | 否 |
| iptables | 网络报文过滤与 NAT | 否 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Namespaces ≠ 资源限制**：限制进程 CPU/内存用量的是 cgroups，namespaces 只隔离资源视图。
> - **SELinux / iptables 不管配额**：SELinux 管访问控制策略，iptables 管防火墙过滤与 NAT。
> - **Pod 内共享的是 Network namespace**：不是 User、Mount 或 UTS namespace；共享网络意味着可用 `localhost` 互通，但也意味着端口不能冲突。

## 知识图谱关联
- **基础依赖**：[[kubelet]] — kubelet 将 Pod 的 resources 配置转化为节点上的 cgroups 限制
- **相关概念**：[[Kubernetes Pod]] — 同一 Pod 内容器共享 Network namespace 与 Pod IP
- **易混对比**：[[ResourceQuota]] — ResourceQuota 是命名空间级配额对象，cgroups 是节点内核级资源限制机制

## 相关题目（共 2 题）
- [[04 - KCNA Practice Exam 4#Question 2|Exam 4 Q2]]：Kubernetes 用于隔离并限制进程或进程组资源用量的 Linux 特性是 cgroups。
- [[03 - KCNA Practice Exam 3#Question 18|Exam 3 Q18]]：同一 Pod 内的多个容器通常共享 Linux Network namespace，从而可通过 localhost 直接通信。

### Open Container Initiative (OCI)

# Open Container Initiative (OCI) · 开放容器倡议（OCI）

> [!abstract] 一句话定义
> OCI 是由 Linux Foundation 托管的开放标准组织，定义容器镜像格式、运行时规范和分发规范，以实现容器生态的厂商中立与跨平台可移植性。

## 核心要点
- **三大标准化领域**：OCI 规范覆盖容器镜像格式（Image Format）、运行时规范（Runtime Specification）和分发规范（Distribution Specification）。
- **各规范职责**：Image Format 定义通用镜像格式以跨运行时复用；Runtime Spec 定义创建和运行容器的通用接口（参考实现为 `runc`）；Distribution Spec 统一镜像在仓库间的推送、拉取与存储方式。
- **治理与定位**：OCI 由 Linux Foundation 托管，强调厂商中立和开放兼容，Docker 等产品在底层采用 OCI 规范。
- **与其他云原生接口的边界**：编排调度、容器网络接口（CNI）、容器存储接口（CSI）、云服务模型及虚拟化技术均不属于 OCI 的标准化范围。

| 概念 | 定位 | 与 OCI 的关系 |
| --- | --- | --- |
| OCI | 开放规范/标准 | 制定镜像、运行时、分发标准 |
| Docker | 容器化平台/产品 | 采用 OCI 规范，但本身不是标准 |
| Kubernetes | 容器编排系统 | 编排容器，不负责制定镜像标准 |
| CNCF | 云原生基金会 | 托管云原生项目，不等同于 OCI |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **Docker ≠ OCI**：Docker 是使用 OCI 规范的容器平台/产品，不是标准本身。
> - **Kubernetes ≠ OCI**：Kubernetes 是容器编排系统，不制定镜像与运行时规范。
> - **CNCF ≠ OCI**：CNCF 是托管和推动云原生项目的组织，OCI 则由 Linux Foundation 托管。
> - **范围混淆**：CNI（网络）、CSI（存储）、编排工具、云服务模型与虚拟化技术都不在 OCI 标准化范围内。

## 知识图谱关联
- **基础依赖**：[[Cloud Native Computing Foundation (CNCF)]] — OCI 所在的云原生开放标准与厂商中立生态背景
- **相关概念**：[[Container Runtimes (runc, containerd, CRI-O)]] — runc 是 OCI 运行时规范的官方参考实现
- **易混对比**：[[Container Network Interface (CNI)]] — CNI 标准化容器网络接入，OCI 标准化镜像、运行时与分发

## 相关题目（共 2 题）
- [[05 - KCNA Practice Exam 5#Question 13|Exam 5 Q13]]：提供容器镜像与运行时规范、确保容器生态一致性与兼容性的开放标准是 OCI。
- [[01 - KCNA Practice Exam 1#Question 5|Exam 1 Q5]]：OCI 规范标准化的三大领域是容器镜像格式、运行时和分发规范。

### Cloud Controller Manager (CCM)

# Cloud Controller Manager (CCM) · 云控制器管理器（CCM）

> [!abstract] 一句话定义
> Cloud Controller Manager（CCM）将 Kubernetes 与底层云厂商 API 集成，负责管理云负载均衡器、云节点等基础设施资源的生命周期。

## 核心要点
- **云厂商集成**：CCM 负责 Kubernetes 与底层公有云/私有云 API 的交互，管理 LoadBalancer、云节点等云资源的生命周期。
- **LoadBalancer 排障**：当 `type: LoadBalancer` 的 Service 长时间卡在 `pending` 状态时，通常应排查 CCM 的云凭证、配额或云厂商 API 供给错误。
- **组件职责分工**：kube-scheduler 只负责 Pod 节点选择；容器运行时只运行容器；kube-controller-manager 中的 Node Controller 负责节点注册与状态监控，不负责向云厂商申请创建负载均衡器。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **kube-scheduler 不管云服务**：它只给 Pod 选节点，不创建云负载均衡器。
> - **容器运行时不申请云资源**：它只负责在节点上运行容器。
> - **Node Controller ≠ CCM**：Node Controller 负责节点注册和状态监控；在托管公有云 K8s 中，创建云负载均衡器是 CCM 的职责。

## 知识图谱关联
- **基础依赖**：[[Kubernetes Cluster Architecture]] — CCM 是连接 Kubernetes 控制平面与云厂商基础设施的桥梁
- **相关概念**：[[kube-controller-manager]] — 内置控制器与 CCM 中云专用控制器（云节点、云路由、云负载均衡）的分工
- **易混对比**：[[Kubernetes Service]] — Service 声明 LoadBalancer 类型，CCM 负责实际向云厂商供给负载均衡器

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 3|Exam 2 Q3]]：托管公有云 Kubernetes 中 LoadBalancer 卡在 pending 状态，最应排查云控制器管理器（CCM）。

### Containers vs Virtual Machines

# Containers vs Virtual Machines · 容器与虚拟机架构对比

> [!abstract] 一句话定义
> 容器通过共享宿主机操作系统内核实现轻量级隔离，无需启动独立客户机 OS，因此在单台主机上比依赖 Hypervisor 的虚拟机具有更高的部署密度。

## 核心要点
- **高密度根因**：容器共享宿主机内核（host OS kernel），无需为每个工作负载启动独立的 OS 实例与系统进程，因此单主机部署密度（higher density）远高于虚拟机。
- **镜像内容差异**：容器镜像只打包应用及其依赖库，不包含独立的操作系统内核。
- **虚拟机架构**：VM 依赖 Hypervisor（如 KVM、Hyper-V）虚拟化硬件并运行独立的客户机操作系统，利用 Intel VT-x / AMD-V 等硬件辅助虚拟化扩展降低开销。
- **技术栈归属**：Hypervisor 属于虚拟机体系；containerd、runc 等属于容器运行时体系，虚拟机不依赖容器运行时。

| 维度 | 容器（Containers） | 虚拟机（Virtual Machines） |
| --- | --- | --- |
| 内核 | 共享宿主机 OS 内核 | 每个 VM 独立客户机内核 |
| 隔离层 | Namespaces + cgroups | Hypervisor + 硬件辅助虚拟化 |
| 镜像内容 | 应用与依赖库（无内核） | 完整客户机 OS + 应用 |
| 单机密度 | 高、启动快 | 相对较低、启动较慢 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **VT-x / AMD-V 属于虚拟机**：硬件辅助虚拟化扩展服务于 Hypervisor，不是容器实现高密度的原因。
> - **容器镜像不含独立内核**：把独立内核打包进镜像的是虚拟机镜像。
> - **Hypervisor ≠ containerd**：前者虚拟化硬件运行 VM，后者管理容器生命周期。

## 知识图谱关联
- **基础依赖**：[[Linux cgroups vs Namespaces]] — 容器共享宿主内核，依靠 namespaces 和 cgroups 实现隔离与资源限制
- **相关概念**：[[Sandboxed Container Runtimes (Kata Containers and gVisor)]] — 在容器轻量体验与虚拟机强隔离之间折中的运行时方案
- **易混对比**：[[Container Runtimes (runc, containerd, CRI-O)]] — 容器运行时管理容器进程，Hypervisor 管理虚拟机

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 4|Exam 4 Q4]]：容器相比虚拟机能在单主机实现更高部署密度的独特特性是共享宿主机操作系统内核。

### Docker Multistage Builds

# Docker Multistage Builds · Docker 多阶段构建与镜像瘦身

> [!abstract] 一句话定义
> 多阶段构建在 Dockerfile 中使用多个 `FROM` 划分构建与运行阶段，最终镜像仅拷贝运行所需产物，从而丢弃编译工具链和中间产物、大幅缩减镜像体积。

## 核心要点
- **核心机制**：早期阶段负责编译/构建，最终阶段使用轻量基础镜像，通过 `COPY --from=<stage>` 仅拷贝运行所需产物（如静态二进制文件）。
- **瘦身本质**：将构建环境与运行环境分离，不把编译器、构建依赖和中间文件写入最终镜像层。
- **无效手段**：减少环境变量（`ENV`）数量对镜像体积几乎没有影响，因为环境变量本身占用体积极小。
- **命令辨析**：不存在 `docker combine` 命令；`docker squash` 是构建后合并镜像层的技术，无法剔除已写入早期镜像层的构建期依赖。

```dockerfile
# 阶段 1：构建
FROM golang:1.22 AS builder
COPY . /src
RUN go build -o /app /src

# 阶段 2：运行（仅保留产物）
FROM alpine:3.19
COPY --from=builder /app /app
CMD ["/app"]
```

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **ENV 多少不影响体积**：减少环境变量不能有效缩减镜像大小。
> - **没有 `docker combine`**：这是臆造的干扰命令。
> - **`docker squash` 不是多阶段构建**：合并镜像层不会删除早期层中包含的编译工具和依赖，只有多阶段构建的跨阶段拷贝才能将其彻底排除在最终镜像之外。

## 知识图谱关联
- **基础依赖**：[[Dockerfile]] — 多阶段构建是 Dockerfile 中多 FROM 与 COPY --from 指令的组合应用
- **相关概念**：[[Secure Container Image Building]] — 多阶段构建是生产级安全镜像构建的核心最佳实践
- **易混对比**：[[CI-CD Pipelines and Jenkins]] — CI/CD 流水线编排构建发布流程，多阶段构建优化单次镜像产物

## 相关题目（共 1 题）
- [[02 - KCNA Practice Exam 2#Question 5|Exam 2 Q5]]：Docker 多阶段构建中，最终阶段仅拷贝运行所需产物、丢弃构建工具和依赖可有效缩减镜像体积。

### Sandboxed Container Runtimes (Kata Containers and gVisor)

# Sandboxed Container Runtimes (Kata Containers and gVisor) · 沙箱容器运行时（Kata Containers 与 gVisor）

> [!abstract] 一句话定义
> 沙箱容器运行时通过轻量级虚拟机（Kata Containers）或用户态内核（gVisor）增强容器隔离强度，弥补传统共享宿主内核运行时安全性较弱的不足。

## 核心要点
- **Kata Containers**：为每个容器（或 Pod）启动轻量级虚拟机（lightweight VM）来运行容器，结合虚拟化硬件边界提供接近 VM 的强隔离。
- **gVisor**：在用户态实现内核（user-space kernel，如 Sentry），拦截并处理应用的系统调用，为容器提供沙箱化隔离环境。
- **传统运行时的局限**：标准运行时（如 containerd、CRI-O、rkt、LXC、Docker）主要依赖宿主机共享内核的 namespaces 和 cgroups 进行隔离，隔离强度不及虚拟化或用户态内核方案。
- **接入方式**：沙箱运行时可通过兼容 Kubernetes CRI 的运行时层（如 CRI-O / containerd 配置 RuntimeClass）接入集群。

| 方案 | 隔离机制 | 安全强度 |
| --- | --- | --- |
| Kata Containers | 轻量级虚拟机硬件边界 | 强隔离 |
| gVisor | 用户态内核拦截系统调用 | 沙箱隔离 |
| containerd / CRI-O / LXC | 共享内核 namespaces + cgroups | 常规隔离 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **常规运行时不等于强隔离**：Docker、containerd、rkt、LXC 等共享宿主内核，不属于虚拟化强隔离方案。
> - **CRI-O ≠ Docker Swarm**：CRI-O 是符合 Kubernetes CRI 的常规容器运行时，Docker Swarm 是容器编排工具，二者均非沙箱隔离技术代表。

## 知识图谱关联
- **基础依赖**：[[Containers vs Virtual Machines]] — Kata 借助虚拟机强隔离，gVisor 在用户态模拟内核拦截系统调用
- **相关概念**：[[Container Runtime Interface (CRI)]] — 沙箱运行时通过兼容 CRI 的运行时层接入 Kubernetes
- **易混对比**：[[Container Runtimes (runc, containerd, CRI-O)]] — 常规运行时共享宿主内核，沙箱运行时提供增强安全隔离

## 相关题目（共 1 题）
- [[04 - KCNA Practice Exam 4#Question 8|Exam 4 Q8]]：以虚拟化或用户态内核提供更强安全隔离的沙箱运行时是 Kata Containers 与 gVisor。

### Secure Container Image Building

# Secure Container Image Building · 安全的容器镜像构建实践

> [!abstract] 一句话定义
> 安全的容器镜像构建通过精简基础镜像、多阶段分离、固定依赖版本与校验和、镜像签名验证及构建期漏洞扫描，最小化攻击面并防范供应链篡改。

## 核心要点
- **精简基础镜像**：使用小型基础镜像（small base images，如 distroless、alpine）减少镜像体积并最小化攻击面；避免使用完整 OS 镜像，也不要引入调试包（debug packages）抵消精简收益。
- **多阶段构建分离环境**：将编译/构建环境与生产运行环境分离，避免把编译工具链、构建依赖等非必要组件带入生产镜像。
- **依赖完整性与不可变性**：使用不可变标签或镜像摘要（digest）、固定依赖校验和（pinned dependency checksums）确保依赖完整可追溯；避免使用频繁变动的可变标签（如 `latest`）。
- **签名验证与左移扫描**：部署前验证镜像签名（如 Cosign）防止篡改镜像上线；将漏洞扫描前移到 CI/CD 构建阶段，而非仅依赖运行时检测。

| 实践 | 安全收益 |
| --- | --- |
| distroless / 小型基础镜像 | 减少攻击面、去除多余系统工具 |
| 多阶段构建 | 剥离编译器与构建依赖 |
| 固定 digest / 校验和 | 防止依赖被篡改、保证可复现 |
| 镜像签名验证 | 确保镜像来源可信且未被篡改 |
| CI 阶段漏洞扫描 | 将安全风险拦截在上线之前 |

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **可变标签风险高**：频繁更新的可变标签（如 `latest`）会导致部署不一致和不可追溯风险。
> - **精简镜像别带调试包**：包含调试工具会抵消 distroless 等最小化镜像的安全收益。
> - **扫描不能只在运行时**：漏洞扫描应前移到 CI/CD 构建阶段。
> - **完整 OS 与省略签名不可取**：完整 OS 扩大攻击面；省略签名验证会引入镜像篡改风险。

## 知识图谱关联
- **基础依赖**：[[Docker Multistage Builds]] — 多阶段构建避免将编译工具链带入生产镜像
- **相关概念**：[[Software Bill of Materials (SBOM)]] — 记录镜像依赖成分以支撑供应链安全审计
- **易混对比**：[[Falco]] — 安全镜像构建管供应链与静态防护，Falco 管容器运行时异常行为检测

## 相关题目（共 1 题）
- [[01 - KCNA Practice Exam 1#Question 9|Exam 1 Q9]]：生产环境安全高效的镜像构建策略是小基础镜像、多阶段构建、固定依赖校验和并在部署前验证镜像签名。

## 第二部分：真题与逐项解析

### 01 - KCNA Practice Exam 1 · Question 1
## Question 1

> [!question] Q1 · K8s Fundamentals / Containerization
> What is the reference implementation of the Open Container Initiative (OCI) runtime specification?
>
> - [ ] A. Docker
> - [ ] B. containerd
> - [ ] C. runc
> - [ ] D. CRI-O

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtimes (runc, containerd, CRI-O)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. runc**
>
> - **A. Docker** ❌ The correct answer is `runc`. This option is incorrect because Docker is a containerization platform that uses the OCI runtime specification, but it is not the reference implementation. Docker provides its own runtime environment, which is compatible with the OCI specification.
> - **B. containerd** ❌ The correct answer is `runc`. This option is incorrect because containerd is a container runtime developed by Docker, and while it does implement the OCI runtime specification, it is not the reference implementation. containerd is designed to be used as a daemon that manages containers on a host.
> - **C. runc** ✅ This is the correct answer. runc is the reference implementation of the Open Container Initiative (OCI) runtime specification. It is a lightweight, portable, and highly performant runtime environment for containers that implements the OCI runtime specification. runc provides a minimalistic and flexible way to run containers, making it an ideal choice as the reference implementation.
> - **D. CRI-O** ❌ The correct answer is `runc`. This option is incorrect because CRI-O (Container Runtime Interface - Open Container Initiative) is an implementation of the Kubernetes Container Runtime Interface (CRI) that uses the OCI runtime specification. While CRI-O does use the OCI runtime specification, it is not the reference implementation of the OCI runtime specification.

### 01 - KCNA Practice Exam 1 · Question 3
## Question 3

> [!question] Q3 · K8s Fundamentals / Containerization
> Which of the following is a lightweight container runtime specifically designed for Kubernetes, conforming to the Container Runtime Interface (CRI)?
>
> - [ ] A. Docker
> - [ ] B. containerd
> - [ ] C. CRI-O
> - [ ] D. LXC

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtimes (runc, containerd, CRI-O)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. CRI-O**
>
> - **A. Docker** ❌ The correct answer is `CRI-O`. This option is incorrect because Docker is a popular container runtime, but it's not specifically designed for Kubernetes or conforming to the Container Runtime Interface (CRI). While Docker can be used with Kubernetes, it's not optimized for this environment.
> - **B. containerd** ❌ The correct answer is `CRI-O`. This option is incorrect because containerd is a lightweight container runtime, but it's not specifically designed for Kubernetes. Although containerd does support CRI, it's more focused on being a general-purpose container runtime.
> - **C. CRI-O** ✅ This is the correct answer. CRI-O is a lightweight container runtime that's specifically designed for Kubernetes and conforms to the Container Runtime Interface (CRI). It provides a minimalistic approach to running containers in a Kubernetes environment, making it an ideal choice for this ecosystem.
> - **D. LXC** ❌ The correct answer is `CRI-O`. This option is incorrect because LXC (Linux Containers) is a userspace interface for the Linux kernel containment features. While LXC does provide containerization capabilities, it's not specifically designed for Kubernetes or conforming to CRI.

### 01 - KCNA Practice Exam 1 · Question 5
## Question 5

> [!question] Q5 · K8s Fundamentals / Containerization
> In the Open Container Initiative (OCI) Specification, which areas are standardised?
>
> - [ ] A. Container image format, runtime environment, and distribution
> - [ ] B. Container runtime and orchestration tools
> - [ ] C. Networking protocols and storage systems
> - [ ] D. Cloud services models and virtualization technologies

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Open Container Initiative (OCI)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Container image format, runtime environment, and distribution**
>
> - **A. Container image format, runtime environment, and distribution** ✅ This is the correct answer. The Open Container Initiative (OCI) Specification standardizes three main areas: container image format, runtime environment, and distribution. The OCI Image Format specification defines a common format for container images, ensuring that they can be used across different runtimes and platforms. The OCI Runtime specification defines a common interface for container runtimes, allowing them to work seamlessly with different images and environments. Finally, the OCI Distribution specification defines a common way for containers to be distributed and stored.
> - **B. Container runtime and orchestration tools** ❌ The correct answer is `container image format, runtime environment, and distribution`. This option is incorrect because it only mentions container runtime and orchestration tools, which are not the primary focus of the OCI Specification. While container runtimes and orchestration tools may use the OCI standards, they are not the main areas standardized by the specification.
> - **C. Networking protocols and storage systems** ❌ The correct answer is `container image format, runtime environment, and distribution`. This option is incorrect because it mentions networking protocols and storage systems, which are not part of the OCI Specification. Networking protocols and storage systems are important components of containerized environments, but they are not standardized by the OCI.
> - **D. Cloud services models and virtualization technologies** ❌ The correct answer is `container image format, runtime environment, and distribution`. This option is incorrect because it mentions cloud services models and virtualization technologies, which are not related to the OCI Specification. Cloud services models and virtualization technologies are broader concepts that may use containerization as one of their components, but they are not standardized by the OCI.

### 01 - KCNA Practice Exam 1 · Question 7
## Question 7

> [!question] Q7 · K8s Fundamentals / Containerization
> During the phase when container images are being downloaded for a Pod in Kubernetes, what state is the Pod typically in?
>
> - [ ] A. Running
> - [ ] B. Pending
> - [ ] C. Initializing
> - [ ] D. Completed

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Kubernetes Pod]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Pending**
>
> - **A. Running** ❌ The correct answer is `Pending`. This option is incorrect because when a Pod is in the Running state, it means that all containers within the Pod have been successfully started and are running. However, during the phase when container images are being downloaded, the Pod is not yet in this state.
> - **B. Pending** ✅ This is the correct answer. When a Pod is in the Pending state, it means that the Pod has been created but at least one of its containers is still waiting for resources to be allocated or is still downloading its image. This is typically the case when container images are being downloaded for a Pod.
> - **C. Initializing** ❌ The correct answer is `Pending`. This option is incorrect because Initializing is not a valid state for a Pod in Kubernetes. While there is an InitContainer resource that can be used to run initialization tasks, this does not correspond to a specific state of a Pod.
> - **D. Completed** ❌ The correct answer is `Pending`. This option is incorrect because when a Pod is in the Completed state (also known as Succeeded), it means that all containers within the Pod have successfully completed their execution. However, during the phase when container images are being downloaded, the Pod has not yet reached this state.

### 01 - KCNA Practice Exam 1 · Question 9
## Question 9

> [!question] Q9 · K8s Fundamentals / Containerization
> To enhance container security and efficiency in a production Kubernetes environment, which image build strategy aligns with industry best practices?
>
> - [ ] A. Use small base images in a multi-stage build with pinned dependency checksums
> - [ ] B. Use distroless images with frequently updated tags and debug packages included
> - [ ] C. Use full OS base images with automatic vulnerability scanning during runtime
> - [ ] D. Use multi-architecture images without signature verification for faster deployments

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Secure Container Image Building]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Use small base images in a multi-stage build with pinned dependency checksums**
>
> - **A. Use small base images in a multi-stage build with pinned dependency checksums** ✅ This is the correct answer. Small base images minimize the attack surface and reduce image size for efficiency, multi-stage builds separate build and runtime environments to exclude unnecessary components, and pinned dependency checksums ensure integrity by preventing supply chain attacks through verified, immutable dependencies.
> - **B. Use distroless images with frequently updated tags and debug packages included** ❌ The correct answer is 'Use small base images in a multi-stage build with pinned dependency checksums'. This option is incorrect because frequently updated tags can introduce inconsistencies and security risks by not using immutable references, and including debug packages increases the attack surface and size, negating the security benefits of distroless images.
> - **C. Use full OS base images with automatic vulnerability scanning during runtime** ❌ The correct answer is 'Use small base images in a multi-stage build with pinned dependency checksums'. This option is incorrect because full OS base images contain unnecessary packages that expand the attack surface and reduce efficiency, and vulnerability scanning should be performed during build time in CI/CD pipelines to prevent vulnerabilities from reaching production, not solely at runtime.
> - **D. Use multi-architecture images without signature verification for faster deployments** ❌ The correct answer is 'Use small base images in a multi-stage build with pinned dependency checksums'. This option is incorrect because skipping signature verification allows untrusted or tampered images to be deployed, compromising security, and while multi-architecture images improve compatibility, deployment speed should not override essential security measures.

### 02 - KCNA Practice Exam 2 · Question 1
## Question 1

> [!question] Q1 · K8s Fundamentals / Containerization
> Which of these technologies is incompatible with the Kubernetes Container Runtime Interface (CRI)?
>
> - [ ] A. Kata Containers
> - [ ] B. containerd
> - [ ] C. CRI-O
> - [ ] D. VirtualBox

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: D. VirtualBox**
>
> - **A. Kata Containers** ❌ The correct answer is `Virtualbox`. Kata Containers is a container runtime that is compatible with the Kubernetes Container Runtime Interface (CRI). It provides a secure and isolated environment for running containers.
> - **B. containerd** ❌ The correct answer is `Virtualbox`. containerd is a container runtime that is compatible with the Kubernetes Container Runtime Interface (CRI). It is designed to manage the complete lifecycle of containers, from creation to deletion.
> - **C. CRI-O** ❌ The correct answer is `Virtualbox`. CRI-O is an implementation of the Kubernetes Container Runtime Interface (CRI) and is therefore compatible with it. It provides a way for Kubernetes to interact with container runtimes that support the CRI.
> - **D. VirtualBox** ✅ This is the correct answer. VirtualBox is a virtualization platform that is not designed to work with containers or the Kubernetes Container Runtime Interface (CRI). While it can be used to create and manage virtual machines, it does not provide the necessary interfaces for managing containers in a Kubernetes environment.

### 02 - KCNA Practice Exam 2 · Question 3
## Question 3

> [!question] Q3 · K8s Fundamentals / Containerization
> In a managed public cloud Kubernetes service, which component is most closely associated with issues like a LoadBalancer being stuck in a pending state?
>
> - [ ] A. Cloud Controller Manager
> - [ ] B. Kubernetes Scheduler
> - [ ] C. Container Runtime
> - [ ] D. Node Controller

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Cloud Controller Manager (CCM)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Cloud Controller Manager**
>
> - **A. Cloud Controller Manager** ✅ This is the correct answer. The Cloud Controller Manager (CCM) is responsible for managing the lifecycle of cloud resources, such as LoadBalancers, Persistent Volumes, and Nodes. If a LoadBalancer is stuck in a pending state, it's likely due to an issue with the CCM not being able to properly provision or update the resource.
> - **B. Kubernetes Scheduler** ❌ The correct answer is `Cloud Controller Manager`. This option is incorrect because the Kubernetes Scheduler is responsible for scheduling Pods on available nodes, taking into account factors like resource availability and affinity. While the scheduler plays a critical role in managing workloads, it's not directly involved in managing cloud resources like LoadBalancers.
> - **C. Container Runtime** ❌ The correct answer is `Cloud Controller Manager`. This option is incorrect because the Container Runtime (e.g., Containerd) is responsible for running containers on a node. It's focused on executing the containerized application code and providing isolation guarantees. While issues with the container runtime can impact workload execution, they're not typically related to cloud resource management.
> - **D. Node Controller** ❌ The correct answer is `Cloud Controller Manager`. This option is incorrect because the Node Controller is responsible for managing the lifecycle of nodes in a Kubernetes cluster. It's focused on tasks like node registration, deregistration, and monitoring. While node-related issues can impact workload execution, they're not typically related to cloud resource management.

### 02 - KCNA Practice Exam 2 · Question 5
## Question 5

> [!question] Q5 · K8s Fundamentals / Containerization
> When creating containers using multistage builds in Docker, what technique can you employ to reduce the size of the final container image?
>
> - [ ] A. Minimise the number of environment variables used in the final stage
> - [ ] B. Merge multiple container images into a single image using the "docker combine" command
> - [ ] C. Use the "docker squash" command after building the container
> - [ ] D. Utilise multiple build stages to discard unnecessary build artifacts and dependencies

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Docker Multistage Builds]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Utilise multiple build stages to discard unnecessary build artifacts and dependencies**
>
> - **A. Minimise the number of environment variables used in the final stage** ❌ The correct answer is 'Utilise multiple build stages to discard unnecessary build artifacts and dependencies'. This option is incorrect because minimizing the number of environment variables used in the final stage does not directly impact the size of the container image. Environment variables are simply key-value pairs that do not occupy significant space in the container image.
> - **B. Merge multiple container images into a single image using the "docker combine" command** ❌ The correct answer is 'Utilise multiple build stages to discard unnecessary build artifacts and dependencies'. This option is incorrect because there is no such command as "docker combine". Docker does provide a way to merge multiple images, but it's not through a command called "combine".
> - **C. Use the "docker squash" command after building the container** ❌ The correct answer is 'Utilise multiple build stages to discard unnecessary build artifacts and dependencies'. This option is incorrect because while "docker squash" can be used to reduce the size of an image by squashing its layers, it's not a technique specifically employed during multistage builds. Additionally, using "docker squash" would require additional steps after building the container.
> - **D. Utilise multiple build stages to discard unnecessary build artifacts and dependencies** ✅ This is the correct answer. Multistage builds in Docker allow you to use multiple FROM statements in your Dockerfile. Each stage can be used to perform a specific task, such as building an application or installing dependencies. By utilizing multiple build stages, you can discard unnecessary build artifacts and dependencies at each stage, resulting in a smaller final container image.

### 02 - KCNA Practice Exam 2 · Question 7
## Question 7

> [!question] Q7 · K8s Fundamentals / Containerization
> What is the primary purpose of the Container Runtime Interface (CRI) in Kubernetes?
>
> - [ ] A. To provide a standard for implementing container runtimes compatible with Kubernetes
> - [ ] B. To manage networking and communication between containers
> - [ ] C. To schedule and distribute containers across nodes in the cluster
> - [ ] D. To monitor and log container performance and resource usage

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. To provide a standard for implementing container runtimes compatible with Kubernetes**
>
> - **A. To provide a standard for implementing container runtimes compatible with Kubernetes** ✅ This is the correct answer. The Container Runtime Interface (CRI) provides a standard interface between the kubelet and container runtimes, allowing different container runtimes to be used with Kubernetes. It defines a set of APIs that a container runtime must implement in order to be compatible with Kubernetes.
> - **B. To manage networking and communication between containers** ❌ The correct answer is 'To provide a standard for implementing container runtimes compatible with Kubernetes'. This option is incorrect because managing networking and communication between containers is the responsibility of the Container Network Interface (CNI), not CRI. While CRI does handle some network-related tasks, its primary purpose is to define the interface between the kubelet and container runtimes.
> - **C. To schedule and distribute containers across nodes in the cluster** ❌ The correct answer is 'To provide a standard for implementing container runtimes compatible with Kubernetes'. This option is incorrect because scheduling and distributing containers across nodes in the cluster is the responsibility of the Kubernetes scheduler. CRI does not handle scheduling or distribution tasks; it only provides an interface between the kubelet and container runtimes.
> - **D. To monitor and log container performance and resource usage** ❌ The correct answer is 'To provide a standard for implementing container runtimes compatible with Kubernetes'. This option is incorrect because monitoring and logging container performance and resource usage are handled by other components in the Kubernetes ecosystem, such as Prometheus and Grafana. CRI does not handle monitoring or logging tasks; it only provides an interface between the kubelet and container runtimes.

### 02 - KCNA Practice Exam 2 · Question 9
## Question 9

> [!question] Q9 · K8s Fundamentals / Containerization
> If the container runtime becomes non-functional on a Kubernetes node, what is the primary impact?
>
> - [ ] A. All existing pods on the node will immediately enter a terminated state
> - [ ] B. The kubelet loses its capability to initiate new pod execution
> - [ ] C. The Kubernetes control plane will automatically delete the affected node
> - [ ] D. Network connectivity between pods across different nodes will be disrupted

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: B. The kubelet loses its capability to initiate new pod execution**
>
> - **A. All existing pods on the node will immediately enter a terminated state** ❌ The correct answer is `The kubelet loses its capability to initiate new pod execution`. This option is incorrect because existing pods may continue running if their containers are still operational; termination requires the container runtime to stop containers, which is not possible if it is non-functional, and Kubernetes does not force immediate termination.
> - **B. The kubelet loses its capability to initiate new pod execution** ✅ This is the correct answer. The kubelet relies on the container runtime to create and start containers for pods. If the runtime is non-functional, the kubelet cannot execute new pods, as documented in Kubernetes architecture.
> - **C. The Kubernetes control plane will automatically delete the affected node** ❌ The correct answer is `The kubelet loses its capability to initiate new pod execution`. This option is incorrect because the control plane does not automatically delete nodes; it may mark the node as NotReady based on kubelet health checks, but deletion requires manual intervention or configured eviction policies.
> - **D. Network connectivity between pods across different nodes will be disrupted** ❌ The correct answer is `The kubelet loses its capability to initiate new pod execution`. This option is incorrect because network connectivity is managed by the CNI plugin and kube-proxy, which operate independently of the container runtime, so inter-node pod communication remains unaffected.

### 03 - KCNA Practice Exam 3 · Question 16
## Question 16

> [!question] Q16 · K8s Fundamentals / Containerization
> What kubectl command changes the container image to `nginx:mainline` for the nginx container in the webserver deployment without requiring recreation of the deployment?
>
> - [ ] A. `kubectl set image deployment/webserver nginx=nginx:mainline`
> - [ ] B. `kubectl rollout restart deployment/webserver`
> - [ ] C. `kubectl edit deployment/webserver`
> - [ ] D. `kubectl patch deployment/webserver --type merge -p '{"spec":{"containers":[{"name":"nginx","image":"nginx:mainline"}]}}'`

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[kubectl Basics and Inspection]]

> [!success]- Answer & Explanation
> **Correct Answer: A. `kubectl set image deployment/webserver nginx=nginx:mainline`**
>
> - **A. `kubectl set image deployment/webserver nginx=nginx:mainline`** ✅ This is the correct answer. The `kubectl set image` command directly updates the container image in the deployment's pod template. It triggers a rolling update without recreating the deployment object, replacing pods incrementally with the new image.
> - **B. `kubectl rollout restart deployment/webserver`** ❌ The correct answer is `kubectl set image deployment/webserver nginx=nginx:mainline`. This option is incorrect because it only restarts existing pods without modifying the container image. The image remains unchanged, and no update to `nginx:mainline` occurs.
> - **C. `kubectl edit deployment/webserver`** ❌ The correct answer is `kubectl set image deployment/webserver nginx=nginx:mainline`. This option is incorrect because it opens an interactive editor for manual changes, requiring user intervention to modify the image. It does not directly change the image via a single command and risks human error.
> - **D. `kubectl patch deployment/webserver --type merge -p '{"spec":{"containers":[{"name":"nginx","image":"nginx:mainline"}]}}'`** ❌ The correct answer is `kubectl set image deployment/webserver nginx=nginx:mainline`. This option is incorrect because the patch path is invalid. Containers are under `spec.template.spec.containers`, not `spec.containers`. This command would fail or produce unexpected results due to incorrect JSON structure.

### 03 - KCNA Practice Exam 3 · Question 18
## Question 18

> [!question] Q18 · K8s Fundamentals / Containerization
> In a Pod, which Linux namespace do containers usually share?
>
> - [ ] A. User namespace
> - [ ] B. Network namespace
> - [ ] C. Mount namespace
> - [ ] D. UTS namespace

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Linux cgroups vs Namespaces]]

> [!success]- Answer & Explanation
> **Correct Answer: B. Network namespace**
>
> - **A. User namespace** ❌ The correct answer is `Network namespace`. This option is incorrect because the user namespace is not typically shared among containers in a Pod. Instead, it's usually isolated to provide a separate user ID mapping for each container.
> - **B. Network namespace** ✅ This is the correct answer. Containers in a Pod usually share the same network namespace, which allows them to communicate with each other using localhost or the pod's IP address. This sharing of the network namespace enables containers to work together seamlessly and provides a simplified networking model.
> - **C. Mount namespace** ❌ The correct answer is `Network namespace`. This option is incorrect because the mount namespace is not typically shared among containers in a Pod. Instead, it's usually isolated to provide a separate file system hierarchy for each container.
> - **D. UTS namespace** ❌ The correct answer is `Network namespace`. This option is incorrect because the UTS (Unix Timesharing System) namespace is not typically shared among containers in a Pod. Instead, it's usually isolated to provide a separate hostname and domain name for each container.

### 03 - KCNA Practice Exam 3 · Question 20
## Question 20

> [!question] Q20 · K8s Fundamentals / Containerization
> Which Kubernetes component interacts with the Container Runtime Interface (CRI)?
>
> - [ ] A. Kubelet
> - [ ] B. Kube-Proxy
> - [ ] C. API Server
> - [ ] D. Scheduler

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Container Runtime Interface (CRI)]]

> [!success]- Answer & Explanation
> **Correct Answer: A. Kubelet**
>
> - **A. Kubelet** ✅ This is the correct answer. The Kubelet interacts with the Container Runtime Interface (CRI) to manage container runtime operations, such as creating and deleting containers. The CRI provides a standardized interface between the Kubernetes node agent (Kubelet) and the container runtime.
> - **B. Kube-Proxy** ❌ The correct answer is `Kubelet`. This option is incorrect because Kube-Proxy is responsible for managing network traffic and load balancing within the cluster, but it does not interact with the Container Runtime Interface (CRI).
> - **C. API Server** ❌ The correct answer is `Kubelet`. This option is incorrect because the API Server provides a RESTful interface for interacting with the Kubernetes cluster, but it does not directly interact with the Container Runtime Interface (CRI). Instead, it relies on other components like Kubelet to manage container runtime operations.
> - **D. Scheduler** ❌ The correct answer is `Kubelet`. This option is incorrect because the Scheduler is responsible for scheduling pods on available nodes within the cluster, but it does not interact with the Container Runtime Interface (CRI).

### 04 - KCNA Practice Exam 4 · Question 2
## Question 2

> [!question] Q2 · K8s Fundamentals / Containerization
> Which Linux feature is utilised by Kubernetes for container isolation, limits the resource usage of a process or a set of processes?
>
> - [ ] A. SELinux
> - [ ] B. iptables
> - [ ] C. cgroups
> - [ ] D. namespaces

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Linux cgroups vs Namespaces]]

> [!success]- Answer & Explanation
> **Correct Answer: C. cgroups**
>
> - **A. SELinux** ❌ The correct answer is `cgroups`. This option is incorrect because SELinux (Security-Enhanced Linux) is a Linux kernel security module that provides a mechanism for supporting access control security policies. While it does provide isolation and protection, it's not directly related to limiting resource usage.
> - **B. iptables** ❌ The correct answer is `cgroups`. This option is incorrect because iptables is a user-space utility program that allows the system administrator to configure the tables provided by the Linux kernel firewall. It's primarily used for network traffic filtering and doesn't relate to process or container isolation in terms of resource usage.
> - **C. cgroups** ✅ This is the correct answer. cgroups (control groups) is a Linux feature that provides a way to limit, account, and isolate the resource usage of a process or a set of processes running on a system. Kubernetes utilizes this feature for container isolation, ensuring that each container has its own isolated environment with limited resources.
> - **D. namespaces** ❌ The correct answer is `cgroups`. This option is incorrect because namespaces are another Linux feature used by Kubernetes to provide isolation between containers. However, they primarily isolate the global system resources such as process IDs, network stacks, and mount points, but don't directly limit resource usage like cgroups do.

### 04 - KCNA Practice Exam 4 · Question 4
## Question 4

> [!question] Q4 · K8s Fundamentals / Containerization
> To optimize resource utilization during a cloud migration, your team is debating containerization versus virtualization. Which characteristic uniquely enables containers to achieve higher density per host compared to virtual machines?
>
> - [ ] A. Containers leverage hardware-assisted virtualization extensions for direct CPU access, reducing emulation overhead
> - [ ] B. Each container bundles its own kernel dependencies, allowing finer-grained resource throttling than virtual machines
> - [ ] C. Containers share the host OS kernel, eliminating redundant operating system processes across workloads
> - [ ] D. Virtual machines require container runtime engines that add abstraction layers consuming additional memory

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Containers vs Virtual Machines]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Containers share the host OS kernel, eliminating redundant operating system processes across workloads**
>
> - **A. Containers leverage hardware-assisted virtualization extensions for direct CPU access, reducing emulation overhead** ❌ The correct answer is 'Containers share the host OS kernel, eliminating redundant operating system processes across workloads'. This option is incorrect because hardware-assisted virtualization extensions (like Intel VT-x or AMD-V) are primarily used by virtual machines to reduce emulation overhead, not uniquely by containers; containers rely on the host operating system for resource isolation without needing such extensions.
> - **B. Each container bundles its own kernel dependencies, allowing finer-grained resource throttling than virtual machines** ❌ The correct answer is 'Containers share the host OS kernel, eliminating redundant operating system processes across workloads'. This option is incorrect because while containers include application dependencies, the bundling does not enable higher density; the key factor is kernel sharing that reduces OS overhead. Resource throttling can be achieved with both containers and virtual machines through tools like cgroups and hypervisor settings.
> - **C. Containers share the host OS kernel, eliminating redundant operating system processes across workloads** ✅ This is the correct answer. Containers achieve higher density per host by sharing the host operating system kernel, which avoids the need for multiple redundant OS instances and processes, significantly reducing memory and CPU overhead compared to virtual machines that each require a separate OS.
> - **D. Virtual machines require container runtime engines that add abstraction layers consuming additional memory** ❌ The correct answer is 'Containers share the host OS kernel, eliminating redundant operating system processes across workloads'. This option is incorrect because virtual machines do not require container runtime engines; they use hypervisors (e.g., KVM, Hyper-V) for virtualization, while container runtimes (e.g., containerd) are specific to containers and not involved in VM operation.

### 04 - KCNA Practice Exam 4 · Question 6
## Question 6

> [!question] Q6 · K8s Fundamentals / Containerization
> In terms of security best practices for containerization, why is it considered a bad practice to omit the USER directive in a Dockerfile?
>
> - [ ] A. It causes the container to run with default network settings
> - [ ] B. It leads to inefficient use of container storage
> - [ ] C. The container will run as root which poses a security risk
> - [ ] D. It prevents the container from being scaled properly

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Dockerfile]]

> [!success]- Answer & Explanation
> **Correct Answer: C. The container will run as root which poses a security risk**
>
> - **A. It causes the container to run with default network settings** ❌ The correct answer is `The container will run as root which poses a security risk`. This option is incorrect because omitting the USER directive in a Dockerfile does not directly affect network settings. Network settings are typically configured through other means, such as Docker's networking features or the application's own configuration.
> - **B. It leads to inefficient use of container storage** ❌ The correct answer is `The container will run as root which poses a security risk`. This option is incorrect because omitting the USER directive does not inherently lead to inefficient use of container storage. Storage efficiency is more closely related to how the image is built, what data is stored within it, and how volumes are used.
> - **C. The container will run as root which poses a security risk** ✅ This is the correct answer. The USER directive in a Dockerfile specifies the user that the container will run as when it starts. If this directive is omitted, the container will default to running as root (the superuser), which poses significant security risks. Running as root means that any process within the container has full access to the system and can make changes or exploit vulnerabilities with elevated privileges.
> - **D. It prevents the container from being scaled properly** ❌ The correct answer is `The container will run as root which poses a security risk`. This option is incorrect because omitting the USER directive does not prevent a container from being scaled properly. Scaling containers typically involves orchestrating multiple instances of a container across different hosts, and this process is managed by container orchestration tools like Kubernetes.

### 04 - KCNA Practice Exam 4 · Question 8
## Question 8

> [!question] Q8 · K8s Fundamentals / Containerization
> Which of the following container runtimes are recognized for providing enhanced security features, such as stronger isolation through virtualization?
>
> - [ ] A. Docker and containerd
> - [ ] B. rkt and LXC
> - [ ] C. Kata Containers and gVisor
> - [ ] D. CRI-O and Docker Swarm

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Sandboxed Container Runtimes (Kata Containers and gVisor)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Kata Containers and gVisor**
>
> - **A. Docker and containerd** ❌ The correct answer is `Kata Containers and gVisor`. This option is incorrect because while Docker and containerd are popular container runtimes, they do not provide enhanced security features through virtualization. They rely on Linux kernel features such as namespaces and cgroups to provide isolation.
> - **B. rkt and LXC** ❌ The correct answer is `Kata Containers and gVisor`. This option is incorrect because rkt and LXC are also container runtimes that use Linux kernel features for isolation, but they do not provide the same level of virtualization-based security as Kata Containers and gVisor. Rkt has some additional security features, but it does not match the level of security provided by Kata Containers and gVisor.
> - **C. Kata Containers and gVisor** ✅ This is the correct answer. Kata Containers and gVisor are recognized for providing enhanced security features through virtualization. They use a combination of containerization and virtualization to provide stronger isolation between containers. Kata Containers uses a lightweight virtual machine (VM) to run each container, while gVisor uses a user-space kernel to provide a sandboxed environment for containers.
> - **D. CRI-O and Docker Swarm** ❌ The correct answer is `Kata Containers and gVisor`. This option is incorrect because CRI-O and Docker Swarm are not container runtimes that provide enhanced security features through virtualization. CRI-O is a container runtime interface that allows different container runtimes to be used with Kubernetes, while Docker Swarm is an orchestration tool for managing containers.

### 05 - KCNA Practice Exam 5 · Question 9
## Question 9

> [!question] Q9 · K8s Fundamentals / Containerization
> What is a Dockerfile in the context of containerization?
>
> - [ ] A. A configuration file that automates the deployment of multiple containers
> - [ ] B. A script used to create Docker volumes for persistent storage
> - [ ] C. A text document containing all the commands to build a Docker image
> - [ ] D. A runtime environment specification for Docker containers

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Dockerfile]]

> [!success]- Answer & Explanation
> **Correct Answer: C. A text document containing all the commands to build a Docker image**
>
> - **A. A configuration file that automates the deployment of multiple containers** ❌ The correct answer is `a text document containing all the commands to build a Docker image`. This option is incorrect because it describes a different concept. A configuration file that automates the deployment of multiple containers is more related to container orchestration tools like Kubernetes or Docker Compose, rather than a single Dockerfile.
> - **B. A script used to create Docker volumes for persistent storage** ❌ The correct answer is `a text document containing all the commands to build a Docker image`. This option is incorrect because it refers to Docker volumes, which are used for persistent storage in Docker containers. A Dockerfile is not related to creating Docker volumes, but rather to building images that can be used to create containers.
> - **C. A text document containing all the commands to build a Docker image** ✅ This is the correct answer. A Dockerfile is indeed a text document containing all the commands to build a Docker image. It's a recipe for creating an image, specifying the base image, copying files, installing dependencies, setting environment variables, and defining the command to run when the container starts.
> - **D. A runtime environment specification for Docker containers** ❌ The correct answer is `a text document containing all the commands to build a Docker image`. This option is incorrect because it refers to a runtime environment specification, which is more related to the configuration of a container at runtime. A Dockerfile is used to define the build process for an image, not the runtime environment.

### 05 - KCNA Practice Exam 5 · Question 11
## Question 11

> [!question] Q11 · K8s Fundamentals / Containerization
> Which function is primarily associated with Kubernetes Security Contexts?
>
> - [ ] A. Isolating pods from each other
> - [ ] B. Configuring container resource constraints
> - [ ] C. Implementing node level security measures
> - [ ] D. Defining container or pod level security settings

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Kubernetes Security Context]]

> [!success]- Answer & Explanation
> **Correct Answer: D. Defining container or pod level security settings**
>
> - **A. Isolating pods from each other** ❌ The correct answer is `Defining container or pod level security settings`. This option is incorrect because isolating pods from each other is primarily associated with Kubernetes Network Policies, not Security Contexts. Network Policies define rules for incoming and outgoing traffic to and from pods, whereas Security Contexts are used to define the security settings for a container or pod.
> - **B. Configuring container resource constraints** ❌ The correct answer is `Defining container or pod level security settings`. This option is incorrect because configuring container resource constraints is primarily associated with Kubernetes Resource Quotas and Limits. Resource Quotas and Limits define the amount of resources (such as CPU, memory, etc.) that can be allocated to a container or pod, whereas Security Contexts are used to define the security settings for a container or pod.
> - **C. Implementing node level security measures** ❌ The correct answer is `Defining container or pod level security settings`. This option is incorrect because implementing node-level security measures is primarily associated with Kubernetes Node Security and other node-specific configurations. Node Security involves securing the nodes themselves, such as configuring firewalls, access controls, etc., whereas Security Contexts are used to define the security settings for a container or pod.
> - **D. Defining container or pod level security settings** ✅ This is the correct answer. Kubernetes Security Contexts are primarily associated with defining container or pod level security settings. A Security Context defines the security settings for a container or pod, such as running a container as a specific user, setting file system permissions, and configuring SELinux labels. These settings can be applied to a single container or to all containers in a pod.

### 05 - KCNA Practice Exam 5 · Question 13
## Question 13

> [!question] Q13 · K8s Fundamentals / Containerization
> Which open standard provides a specification for container images and runtimes, ensuring consistency and compatibility in the container ecosystem?
>
> - [ ] A. Docker
> - [ ] B. Kubernetes
> - [ ] C. Open Container Initiative (OCI)
> - [ ] D. Cloud Native Computing Foundation (CNCF)

#kcna/k8s-fundamentals/containerization

> [!tip] 知识图谱关联
> [[Open Container Initiative (OCI)]]

> [!success]- Answer & Explanation
> **Correct Answer: C. Open Container Initiative (OCI)**
>
> - **A. Docker** ❌ The correct answer is `Open Container Initiative (OCI)`. This option is incorrect because while Docker does provide a format for container images and runtimes, it actually uses the Open Container Initiative (OCI) specification under the hood. Docker's image format and runtime are based on the OCI standard, but Docker itself is not an open standard.
> - **B. Kubernetes** ❌ The correct answer is `Open Container Initiative (OCI)`. This option is incorrect because Kubernetes is an open-source container orchestration system that automates the deployment, scaling, and management of containers. While Kubernetes does work with container images and runtimes, it does not provide a specification for them.
> - **C. Open Container Initiative (OCI)** ✅ This is the correct answer. The Open Container Initiative (OCI) provides a specification for container images and runtimes, ensuring consistency and compatibility in the container ecosystem. OCI defines a common format for container images and a runtime that can execute those images, allowing different tools and platforms to work together seamlessly. Many popular containerization platforms, including Docker, use the OCI specification.
> - **D. Cloud Native Computing Foundation (CNCF)** ❌ The correct answer is `Open Container Initiative (OCI)`. This option is incorrect because the Cloud Native Computing Foundation (CNCF) is an organization that hosts and promotes open-source projects related to cloud-native computing, including Kubernetes. While CNCF does provide a framework for building cloud-native applications, it does not provide a specification for container images and runtimes.

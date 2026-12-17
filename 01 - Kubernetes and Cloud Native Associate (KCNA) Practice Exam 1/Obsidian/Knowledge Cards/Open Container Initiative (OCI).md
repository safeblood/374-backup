---
title: "Open Container Initiative (OCI)"
aliases:
  - "开放容器倡议（OCI）"
  - "Open Container Initiative"
  - "Open Container Initiative (OCI) Specifications"
  - "OCI 开放容器规范"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 2
---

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

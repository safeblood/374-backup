---
title: "Dockerfile"
aliases:
  - "Dockerfile 镜像构建"
  - "Dockerfile 镜像构建文件"
  - "Dockerfile USER Directive"
  - "Dockerfile USER 指令与非 root 运行"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 2
---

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

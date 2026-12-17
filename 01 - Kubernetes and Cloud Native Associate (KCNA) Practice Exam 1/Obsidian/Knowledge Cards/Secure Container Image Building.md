---
title: "Secure Container Image Building"
aliases:
  - "安全的容器镜像构建实践"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 1
---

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

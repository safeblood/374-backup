---
title: "Software Bill of Materials (SBOM)"
aliases:
  - "软件物料清单（SBOM）"
  - "Software Bill of Materials (SBOM)"
  - "Software Bill of Materials"
tags:
  - kcna/knowledge-card
  - kcna/container-orchestration/security
domain: "Container Orchestration"
subtopic: "Container Orchestration / K8s Security"
question_count: 1
---

# Software Bill of Materials (SBOM) · 软件物料清单（SBOM）

> [!abstract] 一句话定义
> 软件物料清单（SBOM）是记录软件全部组成成分、第三方依赖及其版本信息的结构化清单，用于提升软件供应链透明度并追踪已知漏洞。

## 核心要点
- **核心内容**：列出应用程序及容器镜像中包含的开源/第三方组件、库、版本及依赖关系，增强软件供应链透明度。
- **主要安全价值**：结合漏洞数据库和持续扫描，帮助组织快速**发现、评估并修复第三方组件中的已知漏洞（CVE）**，支持供应链风险追踪与修复。
- **常见格式与场景**：常见标准包括 SPDX、CycloneDX；常集成在镜像构建、制品库扫描与部署准入流程中。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **非安全收益误区**：SBOM 不直接降低软件许可成本（属于许可合规与财务管理问题），不直接提升应用运行性能，也不保证数据驻留合规（属于数据治理和地域存储策略）。

## 知识图谱关联
- **相关概念**：[[Secure Container Image Building]] — 在构建安全镜像时生成 SBOM 并扫描依赖漏洞。
- **相关概念**：[[Semantic Versioning]] — SBOM 记录组件的精确版本号，便于定位受漏洞影响的版本范围。
- **框架定位**：[[Cloud Native Security 4C's Framework]] — SBOM 主要保障 Code 与 Containers 层的供应链安全。
- **基础载体**：[[Container Runtimes (runc, containerd, CRI-O)]] — 容器镜像内的软件成分可通过 SBOM 进行透明化追踪。

## 相关题目（共 1 题）
- [[05 - KCNA Practice Exam 5#Question 34|Exam 5 Q34]]：考查维护 SBOM 的主要安全收益——提供软件组成透明度，帮助发现、评估并修复第三方组件中的已知漏洞。

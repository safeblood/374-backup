---
title: "Semantic Versioning"
aliases:
  - "语义化版本（SemVer）"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-architecture/ecosystem
domain: "Cloud Native Architecture"
subtopic: "Cloud Native Architecture / Cloud Native Ecosystem"
question_count: 1
---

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

---
title: "kubectl apply"
aliases:
  - "kubectl apply 声明式配置管理"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/administration
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Administration"
question_count: 2
---

# kubectl apply · kubectl apply 声明式配置管理

> [!abstract] 一句话定义
> `kubectl apply -f` 根据 YAML/JSON 清单声明式地创建或更新集群资源，通过记录上次应用配置的注解进行三方合并，实现声明式状态管理。

## 核心要点
- **声明式创建与更新**：`kubectl apply -f manifest.yaml` 根据清单文件创建或更新资源，资源已存在时执行更新而非报错，同样支持自定义资源（CRD）。
- **三方合并机制**：依赖 `kubectl.kubernetes.io/last-applied-configuration` 注解记录上次配置，综合本地清单、上次 apply 注解和集群当前状态进行三方合并（three-way merge）。
- **状态跟踪缺陷**：若从 manifest 中移除了某些资源后重新 apply（尤其配合 `--prune` 清理机制时），可能不再跟踪或误删集群中仍需保留的资源。
- **版本一致性**：apply 支持 CRD，且资源跟踪行为在不同 Kubernetes 版本间保持一致，并非版本随机问题。

## 易错辨析（避坑指南）
> [!warning] 常见混淆
> - **create 不能更新**：`kubectl create -f` 只能创建新资源，若资源已存在会直接报错。
> - **非法命令**：`kubectl set -f` 和 `kubectl init -f` 不是用于应用清单文件的合法命令。
> - **误删风险来自状态跟踪**：从清单移除对象或不当使用 `--prune` 会导致对象失联或被清理，不是版本兼容问题。

## 知识图谱关联
- **基础依赖**：[[Kubernetes REST API and Manifests]] — apply 将声明式 YAML 清单转换为对 API Server 的创建与更新请求
- **相关概念**：[[GitOps]] — GitOps 工具以声明式方式持续同步集群期望状态
- **易混对比**：[[CustomResourceDefinition (CRD)]] — kubectl apply 同样支持 CRD 自定义资源的声明式管理

## 相关题目（共 2 题）
- [[03 - KCNA Practice Exam 3#Question 34|Exam 3 Q34]]：根据 manifest.yaml 创建或更新集群资源使用 `kubectl apply -f manifest.yaml`。
- [[03 - KCNA Practice Exam 3#Question 38|Exam 3 Q38]]：kubectl apply 在资源状态跟踪上的潜在缺陷是从清单移除资源（尤其配合 --prune）后可能失联或误删仍需保留的资源。

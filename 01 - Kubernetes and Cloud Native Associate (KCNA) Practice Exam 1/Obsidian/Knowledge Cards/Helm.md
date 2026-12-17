---
title: "Helm"
aliases:
  - "Helm Kubernetes 包管理器"
  - "Helm Chart Values and Structure"
  - "Helm Chart 的 values.yaml 与目录结构"
  - "Helm Package Manager"
  - "Helm Release Uninstallation"
  - "Helm 包管理器"
  - "Helm 卸载 Release（helm uninstall）"
tags:
  - kcna/knowledge-card
  - kcna/cloud-native-app-delivery/app-delivery
domain: "Cloud Native App Delivery"
subtopic: "Cloud Native App Delivery / App Delivery"
question_count: 5
---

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

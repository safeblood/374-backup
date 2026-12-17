---
title: "Docker Multistage Builds"
aliases:
  - "Docker 多阶段构建与镜像瘦身"
tags:
  - kcna/knowledge-card
  - kcna/k8s-fundamentals/containerization
domain: "K8s Fundamentals"
subtopic: "K8s Fundamentals / Containerization"
question_count: 1
---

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

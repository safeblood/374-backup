---
title: 16. 配置 Ansible 执行环境控制器执行环境
tags:
  - DO374/考题
  - 实操/配置Ansible执行环境控制器执行环境
---

# 16. 配置 Ansible 执行环境控制器执行环境

> [!info] 返回：[[DO374-考试总索引]] · 题库：[[01-阶段题库/题库总览]]

## 内容

在 Ansible automation controller 中使用 hub.lab.example.com/ee-user-supported:2.2 执行镜像
创建一个名为 DO374 custom user execution environment 的执行环境
如果在运行前镜像不存在，请先下载
[kiosk@foundation]
​ 🦊firefox 🌐 https://controller.lab.example.com
​ Administration / Execution Environments / Add
​ Name: DO374 custom user execution environment
​ Image: hub.lab.example.com/ee-user-supported:2.2
​ Pull: Only pull the image if not present
​ Organization: Default
​ Registry credential: Default Execution Environment Registry credential
​ Save

## 关联

- [[DO374-考试总索引]]

# 新题 · 网页上传 Collection 并批准（hub UI 手动发布）

> 🔁 **2026-12-09 考场回忆重建**（EX374K / AAP 2.6）：题目要求在 **hub 网页上**手动上传 collection，
> 并到 Approval 处**手动批准**，批准后 collection 出现在 Published 仓库。
> 对应老题 [[08-创建自定义Collection]] 的新版形态——**导航菜单和旧笔记不一样了**（新版是
> Automation Content → Namespaces 体系），按老笔记的菜单找会迷路。

## 题面要素（回忆版）

- 有一个构建好的 collection tarball（或题目让你先 build）
- 在 hub **网页**上传到指定 namespace → 选 Staging
- 到 **Approval** 面板批准 → 进 Published
- 评分以 Published 里可见为准

## 前置：namespace 与账号

- namespace：考试环境**已预建**（老 08 题步骤 0 的手动建 namespace 在新版考试不需要；
  本地模拟考场已把 rhel namespace 烤进 controller ovl 检查点 `rhel-ns`）
- 登录 hub 网页：以题面给的账号为准（本地 lab 是 admin/redhat，原题面 student/redhat123）

## 参考答案（AAP 2.5/2.6 官方 UI 流程）

🖥️ 浏览器打开 `https://hub.lab.example.com`（以题面 URL 为准）

### ① 上传

1. 左侧导航 **Automation Content → Namespaces** → 点题目指定的 namespace（如 `rhel`）
2. **Collections** 标签页 → **Upload collection**
3. **Browse** 选 tarball 文件
4. 仓库选项选 **Staging repos**（默认就是它；staging 带 `pipeline=staging` 标签，
   上传后进审批队列，搜索结果里看不到是**正常现象**）
5. **Upload collection**

### ② 批准

1. **Collections → Approval**（审批面板/approval dashboard）
2. 找到状态为 **Needs review** 的 collection
3. 点 **Approve** → 自动移入 **Published** 仓库

### ③ 验证（必须做！）

- UI：Collections 搜索该 collection，能搜到 = 已在 Published ✅
- CLI 验证：
  ```bash
  curl -sk -L https://hub.lab.example.com/api/galaxy/content/published/v3/plugin/ansible/content/published/collections/index/<namespace>/<name>/
  ```
  返回 200 + JSON = 评分视角可见

## 备选：CLI 上传（等价，也进 staging 也需批准）

```bash
# ansible.cfg 里配好 galaxy server + token（token 在 hub 网页
# Automation Content → API token management → Load token 获取；
# server 配置抄 Repo Management → published → CLI configuration）
ansible-galaxy collection publish <my_namespace>-<my_collection>-1.0.0.tar.gz
# publish 后一样要去网页 Approval 批准
```

## 考场易错点

| 坑 | 说明 |
| --- | --- |
| 只上传不批准 | 评分系统看 Published；停在 staging = 这题 0 分。**上传后必须走 Approval** |
| 批准后没验证 | 网页搜一下/CLI curl 一下确认，30 秒换安心 |
| tarball 命名 | 必须 `<namespace>-<name>-<version>.tar.gz`（`ansible-galaxy collection build` 产物天然合规，别改名） |
| 用 CLI publish 后找不着 | publish 和网页上传一样先进 staging，去 Approval 面板找 |
| 在 Staging 仓库里搜 collection | staging 的内容不出现在搜索页，只出现在 Approval 面板——搜不到不代表没传上 |

## 与老 08 题的对照

| 环节 | 老笔记（AAP 2.2/2.3 旧 UI） | 新版（AAP 2.5/2.6 UI，考试用这个） |
| --- | --- | --- |
| 上传入口 | Collections 页 Upload | **Automation Content → Namespaces → 选 ns → Collections 标签 → Upload collection** |
| namespace 创建 | 手动建（UI 或 API） | 考试已预建，不用建 |
| 批准入口 | Collections → Approval | Collections → Approval（位置类似，菜单层级变了） |
| staging 概念 | 一样 | 一样：staging 不可见，批准进 Published |

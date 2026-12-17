# KCSA 题库中文版

## 文件说明

- `001 Practice Test 1.html` 至 `004 Practice Test 4.html`：可交互的中文版练习测试，直接用浏览器打开。
- `obsidian/001 Practice Test 1.md` 至 `obsidian/004 Practice Test 4.md`：Obsidian 版本，包含 YAML Properties、题目 Heading 和默认折叠的答案/解析 Callout。
- `术语表.md`：NotebookLM 研究后确定的项目内部统一译名与保留英文规则。
- `研究报告.md`：题库知识域、翻译风险及术语审查摘要。

原始英文 HTML 和 PDF 均未修改。中文版只翻译题目、选项、反馈、解析和界面文字；题目 ID、题型、`correct_response`、代码块、YAML、命令、路径及 HTML 标签结构保持原样。PDF 没有同步翻译。

## 校验结果

- 题目总数：208（第 1、2、3 套各 50 题，第 4 套 58 题）。
- 中文 HTML：答案键、题型、选项/反馈数量、`<code>`/`<pre>` 内容、HTML 标签、NBSP 数量和 JavaScript 语法检查全部通过。
- Obsidian Markdown：4 个文件的 frontmatter、208 个题目 Heading、208 个答案 Callout 和原始内容保留检查全部通过。
- 第 4 套 Q46、Q49 存在原文自带的答案字母与反馈措辞矛盾，中文版按原样保留，未擅自修改答案。

详细机器校验记录见 `../translation-work/validation-report.json` 和 `../translation-work/obsidian-validation-report.json`。

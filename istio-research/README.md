# Istio 深度研究原材料（ft 视频）

本次交付的原材料落在 ft 仓库的新视频目录：

- `C:\Users\83773\ft\videos\standalone\istio\`（视频目录，阶段 research）
- NotebookLM 笔记本：`istio-video-deep-research-20261219`，ID `077d3533-4e65-44bc-bdab-d7a41b8605`
- 入口文件：`videos/standalone/istio/research/FACTS.md`、`MATERIALS.md`、`notebooklm-deep-research.md`、`notebooklm-verify-qa.md`、`materials/`

详见该视频目录的 `README.md`（简报 / 交接）与项目日志 `.workbuddy/memory/2026-12-19.md`。

- 实机实验回显：`videos/standalone/istio/research/lab/out_01_env.txt`–`out_13_retry_circuit_config.txt`（kind + Istio 1.32.2：minimal → ambient → waypoint + 配置探针）；集群 `kind-istio-lab` 仍在运行（含 Ambient/waypoint 现场），清理用 `lab/09_cleanup.sh`。

- Ambient `DISABLE` 核实笔记：`videos/standalone/istio/research/disable-ambient-verification.md`（官方文档说“不支持/被忽略”，源码 PR #45593 与实测为“等同 PERMISSIVE”）。

- 收官实验 E13–E16：`research/lab/out_15_retry_runtime.txt`–`out_18_original_dst.txt`（运行时重试/熔断/指标/原始目的地）；辅助脚本 `flaky_server.py`。

- 5 项缺口补齐笔记：`videos/standalone/istio/research/gap-verification-2026-12-19.md`。
- 制作进度：中文文案已确认（21:17），配音/九章场景/配乐/混音/封面完成；最终渲染中（447.1s，1080p60）。成片出来后跑 finish.js 与 check.js --final。
- 渲染与投稿（2026-12-20）：成片 `out/istio-zh-1080p60.mp4`（463.3s / 1080p60 / 40.6MB）；B 站草稿 draftId 4295725 cid 44601707200，9 段章节已写入并回读校验；标题/简介/封面/分区/声明经 bili-fix 复查通过，未发布，等策划者手动点投稿。

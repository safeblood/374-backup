# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Workspace Is

This is **not a Git repository or application codebase** — it is an **Obsidian study vault and NotebookLM media-generation pipeline** for the **CNCF Kubernetes and Cloud Native Associate (KCNA)** exam: 5 practice exams × 64 single-choice questions = **320 questions**, 75% pass mark.

- **No build, lint, or test suite exists.** Validation is structural: verify wikilinks resolve, `#kcna/...` tags match the taxonomy, and `build_kcna_domain_sources.py` exports all 320 questions across the 10 domain files.
- **No version control.** Backups are local snapshots (`.obsidian-backup-YYYYMMDD-HHMM/`, `.obsidian/plugins/*/*.bak-*`, `_staging_notebooklm/*.json`). Inspect before overwriting generated content or plugin state.
- **Canonical vault root:** `01 - Kubernetes and Cloud Native Associate (KCNA) Practice Exam 1/Obsidian/`. The root-level `Knowledge Cards/Container Runtime Interface (CRI).md` is an empty stray file — always create and edit cards under `Obsidian/Knowledge Cards/`.

## Directory Roles

- `01 - Kubernetes and Cloud Native Associate (KCNA) Practice Exam 1/`
  - Raw sources: `001`–`005 Kubernetes and Cloud Native Associate (KCNA) Practice Exam N.html` / `.pdf`
  - `Obsidian/`:
    - `00 - KCNA Practice Exams Index.md`: exam overview and per-domain question distribution
    - `00 - KCNA Knowledge Graph MOC.md`: **115** deduplicated atomic knowledge cards grouped into 10 `### <Domain> · <Subtopic>` sections
    - `KCNA Knowledge Graph.canvas`: Obsidian JSON Canvas graph (126 nodes, 201 edges)
    - `01`–`05 - KCNA Practice Exam N.md`: interactive exams with collapsed per-option explanations
    - `Knowledge Cards/`: 115 atomic concept cards
  - `.mellos/pages/kcna-knowledge-graph.json`: completed Mellos map documenting how the 115 cards, MOC, Canvas, and 320 exam backlinks were generated and validated.
- `_staging_notebooklm/`: Python 3 scripts and state files (`notebooks.json`, `gen_status.json`) that compile vault notes into 10 domain sources (`KCNA-01-...md` … `KCNA-10-...md`) and drive the `notebooklm` CLI.
- `KCNA 视频音频/<num>-<中文域>/`: downloaded NotebookLM explainer videos (`.mp4`) and deep-dive podcasts (`.m4a`). `*.tmp` files are in-progress downloads.
- `.agents/skills/termy-obsidian-context/SKILL.md`: when launched from the Termy Obsidian plugin, read the JSON at `TERMY_CONTEXT_PATH` for `vaultRoot`, `activeFile`, `openFiles`, and `selection` before answering note-dependent questions.
- `.obsidian/`, `.grimoire/`: local Obsidian and Grimoire (Codex sidebar chat) plugin state. **Never print or commit secrets:** `.grimoire/grimoire-settings.json` stores an API token in `providerConfigs.claude.environmentHash`.

## Domain Taxonomy (4 Exam Domains → 10 Subtopics)

All scripts, exam tags, MOC sections, and knowledge card frontmatter key off these 10 subtopics:

| # | MOC section suffix | Exam tag (`#kcna/...`) | Staged file (`KCNA-<#>-...`) |
|---|---|---|---|
| 01 | K8s Fundamentals · Containerization | `k8s-fundamentals/containerization` | `Containerization` |
| 02 | K8s Fundamentals · Core Concepts | `k8s-fundamentals/core-concepts` | `Core-Concepts` |
| 03 | K8s Fundamentals · Scheduling | `k8s-fundamentals/scheduling` | `Scheduling` |
| 04 | Container Orchestration · K8s Networking | `container-orchestration/networking` | `K8s-Networking` |
| 05 | Container Orchestration · K8s Storage | `container-orchestration/storage` | `K8s-Storage` |
| 06 | Container Orchestration · K8s Security | `container-orchestration/security` | `K8s-Security` |
| 07 | K8s Fundamentals · Administration | `k8s-fundamentals/administration` | `Administration` |
| 08 | Cloud Native App Delivery · App Delivery | `cloud-native-app-delivery/app-delivery` | `App-Delivery` |
| 09 | Cloud Native Architecture · Cloud Native Ecosystem | `cloud-native-architecture/ecosystem` | `Cloud-Native-Ecosystem` |
| 10 | Cloud Native Architecture · Observability | `cloud-native-architecture/observability` | `Observability` |

Exam domain weights: K8s Fundamentals 44%, Container Orchestration 28%, Cloud Native App Delivery 16%, Cloud Native Architecture 12%.

## Markdown Parsing Contracts (Fragile)

`_staging_notebooklm/build_kcna_domain_sources.py` relies on exact regex matches when aggregating content:

1. **MOC (`00 - KCNA Knowledge Graph MOC.md`)**: Keep `## 全部知识卡片` followed by `### <Domain> · <Subtopic>` headers containing the English subtopic string. Card filenames are extracted from `[[Card File Stem|Display Alias]]` wikilinks. If you rename a card file, update the MOC table, `KCNA Knowledge Graph.canvas`, and the exam `> [!tip] 知识图谱关联` backlinks together.
2. **Exams (`0N - KCNA Practice Exam N.md`)**:
   - Questions are split on `## Question <N>` and truncated at `\n---`. Keep the `---` separator between questions.
   - Every question block must include its bare `#kcna/<domain>/<subtopic>` tag line; otherwise it is silently skipped in the domain export.
   - Preserve the callout structure: `> [!question]`, `- [ ] A. ...` options, and collapsed `> [!success]- Answer & Explanation` with `✅`/`❌` analysis for all 4 options.
3. **Knowledge Cards**: UTF-8 Markdown with YAML frontmatter (`title`, `aliases`, `tags: [kcna/knowledge-card, kcna/<domain>/<subtopic>]`, `domain`, `subtopic`, `question_count`). Frontmatter is stripped via `^---\n.*?\n---\n`. Body sections: `一句话定义`, `核心要点`, `易错辨析（避坑指南）`, `知识图谱关联`, and `相关题目` (backlinks formatted as `[[0N - KCNA Practice Exam N#Question M|Exam N QM]]`).

## Commands: NotebookLM Source & Media Pipeline

Scripts hardcode the vault path (`D:/dive-into-kubernetes-and-cloud-native-associate-kcna-practice-exams`) and the CLI binary (`C:/Users/83773/AppData/Local/Programs/Python/Python314/Scripts/notebooklm.exe`):

```bash
# 1. Rebuild the 10 domain source files from MOC + Knowledge Cards + Exams
python _staging_notebooklm/build_kcna_domain_sources.py

# 2. Create notebooks and upload the 10 source files -> writes notebooks.json
#    WARNING: NOT idempotent. Only 01 has a hardcoded ID (a449df10); re-running creates duplicate 02-10 notebooks.
python _staging_notebooklm/setup_notebooks.py

# 3. Submit zh_Hans explainer video + deep-dive audio generation and download results -> writes gen_status.json
#    WARNING: NOT idempotent. Only 01 is skipped; re-running resubmits generation for 02-10.
python _staging_notebooklm/generate_all.py
```

- Before re-running `setup_notebooks.py` or `generate_all.py`, check `notebooks.json` and `gen_status.json` for existing notebook/task/artifact IDs and guard completed domains.
- `generate_all.py` uses per-domain Chinese prompts in `POINTS`, polls `notebooklm artifact list` every 15 seconds (12-minute timeout per artifact), and downloads finished media to `KCNA 视频音频/<num>-<zh>/`.

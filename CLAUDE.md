# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository overview

This workspace is an **Obsidian vault** (`.obsidian/`) for studying KCSA (Kubernetes and Cloud Native Security Associate) practice exams. The actual study content and tooling live in `01 - Practice Test 1/`:

- `001 Practice Test 1.html` – `004 Practice Test 4.html` (+ same-named PDFs): original English, self-contained offline quizzes (inline CSS/JS + embedded JSON question bank; 208 questions total).
- `zh-CN/`: Simplified Chinese interactive HTML quizzes, Obsidian Markdown exports (`obsidian/`), the canonical terminology table (`术语表.md`), and the research report (`研究报告.md`).
- `translation-work/`: Python 3 scripts for extracting, building, validating, and exporting translations, plus generating domain-based NotebookLM study media (`nlm-media/`).

There is **no package manager, build system, linter, or unit-test framework**, and the directory is not a Git repository. Validation is performed by the Python scripts in `translation-work/` and by opening the generated HTML files in a browser.

## Common commands

All pipeline commands below are run from `01 - Practice Test 1/translation-work/` using Python 3.14 (NotebookLM scripts hardcode `C:\Users\83773\AppData\Local\Programs\Python\Python314\...`). Validation scripts also require `node` on `PATH`.

```bash
cd "01 - Practice Test 1/translation-work"

# 1. Extract embedded quiz JSON from English HTML into research Markdown + sources/manifest.json
python extract_quizzes.py --source .. --out sources

# 2. Build localized Chinese standalone HTML into ../zh-CN/ from translated zh-json/*.json
python build_chinese.py --source .. --translations zh-json --out ../zh-CN

# 3. Validate Chinese HTML (answer keys, code blocks, HTML tags, NBSP, UI strings, node --check)
python validate_chinese.py --english .. --chinese ../zh-CN

# 4. Export Chinese quiz JSON to Obsidian Markdown (../zh-CN/obsidian/)
python export_obsidian.py --translations zh-json --out ../zh-CN/obsidian

# 5. Validate Obsidian Markdown (frontmatter, headings, collapsed callouts, raw content preservation)
python validate_obsidian.py --translations zh-json --markdown ../zh-CN/obsidian

# 6. Regenerate the 7 knowledge-domain Markdown sources for NotebookLM
python build_domain_sources.py

# 7. NotebookLM media pipeline (state tracked in nlm-media/state.json)
python run_domain_generation.py     # create notebooks + submit audio/video generation
python resume_domain_generation.py  # resubmit only missing tasks, reusing existing notebooks
python download_domain_media.py     # poll tasks and download completed mp4/m4a into nlm-media/{video,audio}/
```

`validate_chinese.py` writes `translation-work/validation-report.json`; `validate_obsidian.py` writes `translation-work/obsidian-validation-report.json`. Both exit with code 1 on failure. For browser checks on Windows, open a quiz directly with `cmd.exe /c start "" "zh-CN/001 Practice Test 1.html"`.

## Architecture and data flow

### Quiz engine (shared across HTML files)
Each HTML quiz is fully standalone. Its `<script>` has two parts:
1. `const quiz = {...};\n` on a single line (matched by `QUIZ_PATTERN = re.compile(r"const quiz = (.*?);\n", re.DOTALL)` across the pipeline).
2. A vanilla JS renderer (`main()`, `formatSingleQuestionData()`, `renderSingleQuestion()`, `submitButtonListener()`, `updateScore()`, `handleSelect()`). Grading compares the lowercased selected option-letter set exactly against `correct_response`; `"multi-select"` renders checkboxes, everything else renders radio buttons.

See `01 - Practice Test 1/CLAUDE.md` for the detailed embedded quiz schema and renderer rules. Any change to shared quiz behavior must be applied consistently across all four English HTML files, then propagated to `zh-CN/` via `build_chinese.py`.

### Translation pipeline (English HTML -> Chinese HTML & Obsidian)
- **English HTML and PDFs are immutable source artifacts.** Do not hand-edit them to fix translation issues; make content changes in `translation-work/zh-json/00N Practice Test N.json` and re-run steps 2–5 above.
- **`build_chinese.py`** validates that `id`, `assessment_type`, `correct_response`, question keys, and answer/feedback counts match the English source, replaces hardcoded English UI template fragments (failing if a fragment is missing), and swaps in the serialized Chinese JSON.
- **`export_obsidian.py`** converts Chinese quiz JSON into Obsidian-flavored Markdown with YAML frontmatter, `## 第 N 题` headings, and collapsed `> [!success]- 答案与解析` callouts. Raw HTML inside prompts/options is preserved intentionally.
- **`glossary.md`** (mirrored in `zh-CN/术语表.md`) is the authoritative terminology mapping. Preserve `<code>`/`<pre>` contents verbatim (including whitespace and `&nbsp;`), HTML tag order, Kubernetes API field names, and CLI flags. Duplicate English questions must receive identical Chinese translations. Do not silently "fix" known source-question inconsistencies (e.g. Test 4 Q46/Q49).

### Domain study media pipeline (`translation-work/nlm-media/`)
- **`build_domain_sources.py`** groups all 208 Chinese questions into 7 knowledge domains: Tests 1/2/4 come from the `| **...` table in `notebooklm-research-1.md`; Test 3 has no explicit mapping there and is classified by Chinese keyword scoring (`KW` dict).
- **`run_domain_generation.py` / `resume_domain_generation.py`** call the NotebookLM CLI (`--language zh_Hans`, audio `deep-dive/long`, video `explainer/classic`) and persist notebook IDs and task IDs to `nlm-media/state.json`.
- **`download_domain_media.py`** polls `state.json` and downloads artifacts. If a task is stuck in quota queue, `resume_domain07_video.py` or `wait_domain07_video.py` polls a single artifact to completion.
- **NotebookLM CLI quirk:** `notebooklm download <type> <path> --force` may ignore the requested filename and save the artifact under its own title in the current working directory; move/rename the downloaded file to `NN-<domain>.{mp4,m4a}` afterward if that happens.

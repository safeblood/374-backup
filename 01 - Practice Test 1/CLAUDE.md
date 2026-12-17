# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository overview

This is a self-contained, offline KCSA practice-exam collection. Each `NNN Practice Test N.html` file contains the complete quiz experience—inline CSS, embedded quiz JSON, and vanilla JavaScript—with no external scripts, stylesheets, images, network calls, or persistence. A same-named PDF is a separate static companion artifact, not something the HTML generates.

There is no package manager, build step, linter, automated test suite, or application server. Open an HTML file directly in a browser; on Windows from Git Bash, for example:

```bash
cmd.exe /c start "" "001 Practice Test 1.html"
```

Reload after edits. Verify both question interaction and browser-console output; there is no additional build verification to run.

## Shared architecture

All four HTML files currently use the same template; only their embedded quiz data differs. A shared behavior fix must therefore be applied to every file unless a deliberate divergence is intended.

The script has four parts:

1. `const quiz = ...` on line 366: the full question bank as a single large JSON line. Use a JSON-aware parser or regenerate this line carefully rather than reformatting the whole HTML document.
2. `main()` (invoked by `<body onload="main()">`): populates title/description and the fixed score bar, stores the question count, and renders every question.
3. `formatSingleQuestionData()` and `renderSingleQuestion()`: convert the export schema into forms and embed expected answers in each form's `data-correct` attribute.
4. `submitButtonListener()`, `updateScore()`, and `handleSelect()`: grade one question, retain `correct` and `incorrect` question-ID sets, update the fixed score display, and reveal per-option feedback.

Scoring counts answered questions by ID, not individual options. An answer is correct only when the selected letter set exactly equals `correct_response` (case-insensitively normalized to lowercase). `assessment_type: "multi-select"` renders checkboxes; other values render radio buttons. Resubmitting a question can move it between the correct and incorrect sets.

## Embedded quiz data contract

Each question has the shape used by the renderer:

- `id`: unique question identifier; also used to correlate input handlers and score sets.
- `assessment_type`: `"multi-select"` or `"multiple-choice"`.
- `correct_response`: array of option letters such as `["a"]` or `["a", "c"]`.
- `prompt.question`: HTML rendered into the page.
- `prompt.answers`: array of answer strings; option letters map by zero-based array index (`a`, `b`, `c`, ...).
- `prompt.feedbacks`: optional array aligned with `prompt.answers`.
- `prompt.explanation`: fallback feedback for a correct answer when its per-option feedback is absent.

Question text, answers, and feedback are interpolated through `innerHTML` and may contain markup such as `<strong>` and `<ul>`. The renderer strips double quotes before interpolation to protect its HTML attributes, but it is not an HTML sanitizer. `pass_percent` is displayed as supplied (currently `70`), while score is calculated as a percentage of the total number of questions.

The embedded answers and `data-correct` attributes are visible in browser developer tools. This is a study aid, not a secure or tamper-resistant assessment system.

## Editing content versus behavior

- For question-bank changes, edit only the `const quiz = ...` JSON in the relevant HTML file. Keep option indices, letter keys, feedback arrays, and `correct_response` aligned.
- The PDFs are not automatically synchronized with HTML edits; update or export them separately if the change is meant to appear there.
- For renderer changes, compare all four HTML files after editing so their shared template remains intentional and consistent.
- After structural changes, check that all questions render, single- and multi-select submissions work, feedback appears as expected, and the score bar reports the expected counts.

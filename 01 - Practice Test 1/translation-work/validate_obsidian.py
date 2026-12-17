#!/usr/bin/env python3
"""Validate Obsidian Markdown exports against their translated quiz JSON."""

import argparse
import json
import re
from pathlib import Path


SIMPLE_PARAGRAPH = re.compile(r"^\s*<p(?:\s[^>]*)?>(.*?)</p>\s*$", re.DOTALL)


def expected_content(text: str) -> str:
    match = SIMPLE_PARAGRAPH.match(text or "")
    return match.group(1).strip() if match else text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--translations", type=Path, required=True)
    parser.add_argument("--markdown", type=Path, required=True)
    args = parser.parse_args()

    errors: list[str] = []
    files_checked = 0
    questions_checked = 0
    for json_path in sorted(args.translations.glob("*.json")):
        markdown_path = args.markdown / f"{json_path.stem}.md"
        if not markdown_path.exists():
            errors.append(f"Missing Markdown: {markdown_path.name}")
            continue
        files_checked += 1
        quiz = json.loads(json_path.read_text(encoding="utf-8"))
        text = markdown_path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append(f"{markdown_path.name}: missing YAML frontmatter")
            continue
        frontmatter_end = text.find("\n---\n", 4)
        if frontmatter_end == -1:
            errors.append(f"{markdown_path.name}: unclosed YAML frontmatter")
            continue
        frontmatter = text[4:frontmatter_end]
        body = text[frontmatter_end + 5 :]
        questions = quiz.get("questions", [])
        questions_checked += len(questions)
        if f"question_count: {len(questions)}" not in frontmatter:
            errors.append(f"{markdown_path.name}: question_count mismatch")
        if "  - KCSA" not in frontmatter:
            errors.append(f"{markdown_path.name}: KCSA tag missing")
        headings = re.findall(r"^## 第 (\d+) 题$", body, re.MULTILINE)
        if headings != [str(index) for index in range(1, len(questions) + 1)]:
            errors.append(f"{markdown_path.name}: question headings are incomplete or unordered")
        callout_count = len(re.findall(r"^> \[!success\]- 答案与解析$", body, re.MULTILINE))
        if callout_count != len(questions):
            errors.append(f"{markdown_path.name}: answer callout count mismatch")
        if re.search(r"^- \*\*[A-Z]\.\*\*", body, re.MULTILINE):
            errors.append(f"{markdown_path.name}: legacy list-style options still present")
        for index, question in enumerate(questions, start=1):
            prompt = question.get("prompt", {})
            for label, value in [("question", prompt.get("question") or "")] + [
                (f"answer {chr(97 + i)}", answer)
                for i, answer in enumerate(prompt.get("answers") or [])
            ]:
                expected = expected_content(value) if label.startswith("answer") else value
                if expected and expected not in body:
                    errors.append(
                        f"{markdown_path.name} Q{index}: raw {label} HTML/text was not preserved"
                    )
            for label, value in [("explanation", prompt.get("explanation") or "")] + [
                (f"feedback {chr(97 + i)}", feedback)
                for i, feedback in enumerate(prompt.get("feedbacks") or [])
                if feedback
            ]:
                expected = expected_content(value)
                if expected and not all(line in body for line in expected.splitlines()):
                    errors.append(
                        f"{markdown_path.name} Q{index}: {label} content is incomplete"
                    )

    report = {
        "files_checked": files_checked,
        "questions_checked": questions_checked,
        "errors": errors,
        "ok": not errors,
    }
    report_path = Path(__file__).resolve().parent / "obsidian-validation-report.json"
    report_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Export translated KCSA quizzes to Obsidian-friendly Markdown."""

import argparse
import json
import re
from pathlib import Path

QUIZ_PATTERN = re.compile(r"const quiz = (.*?);\n", re.DOTALL)


def quote_yaml(value) -> str:
    return json.dumps(str(value), ensure_ascii=False)


def indent_callout(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\n", "\n> ")


SIMPLE_PARAGRAPH = re.compile(r"^\s*<p(?:\s[^>]*)?>(.*?)</p>\s*$", re.DOTALL)
COMPLEX_BLOCK = re.compile(
    r"</?(?:ul|ol|li|pre|div|table|blockquote|h[1-6])(?:\s[^>]*)?>", re.IGNORECASE
)


def inline_option(text: str) -> str:
    """Unwrap a single simple <p> so labels and answers stay on one line."""
    match = SIMPLE_PARAGRAPH.match(text or "")
    if match and not COMPLEX_BLOCK.search(match.group(1)):
        return match.group(1).strip()
    return text


def render_markdown(quiz: dict, source_name: str, english_title: str) -> str:
    test_number = re.search(r"(\d+)$", english_title)
    suffix = test_number.group(1) if test_number else english_title
    lines = [
        "---",
        f"title: {quote_yaml(quiz.get('title', english_title))}",
        "aliases:",
        f"  - {quote_yaml(english_title)}",
        "tags:",
        "  - KCSA",
        "  - 云原生安全",
        "  - 题库",
        f"pass_percent: {quiz.get('pass_percent', 70)}",
        f"question_count: {len(quiz.get('questions', []))}",
        f"source_file: {quote_yaml(source_name)}",
        "---",
        "",
        f"# {quiz.get('title', english_title)}",
        "",
        "> [!info] 使用说明",
        "> 本文件由题库 HTML 转换而来，保留原有 HTML 标签和代码格式。答案与解析默认折叠，展开即可核对。",
        "",
    ]

    for index, question in enumerate(quiz.get("questions", []), start=1):
        prompt = question.get("prompt", {})
        assessment = question.get("assessment_type")
        question_type = "多选" if assessment == "multi-select" else "单选"
        correct = [
            item.upper() for item in question.get("correct_response", [])
        ]
        lines.extend(
            [
                f"## 第 {index} 题",
                "",
                f"**题型：** {question_type}  ",
                f"**ID：** `{question.get('id')}`",
                "",
                prompt.get("question") or "",
                "",
                "### 选项",
                "",
            ]
        )
        for option_index, answer in enumerate(prompt.get("answers", [])):
            letter = chr(ord("A") + option_index)
            lines.append(f"**{letter}.** {inline_option(answer)}")
            lines.append("")
        lines.append("")

        answer_lines = [
            f"> [!success]- 答案与解析",
            f"> **正确答案：** {'、'.join(correct)}",
        ]
        feedbacks = prompt.get("feedbacks") or []
        if feedbacks:
            answer_lines.extend([">", "> **选项反馈：**", ">"])
            for option_index, feedback in enumerate(feedbacks):
                letter = chr(ord("A") + option_index)
                content = feedback if feedback else "（无单独反馈）"
                answer_lines.append(
                    f"> **{letter}：** {indent_callout(inline_option(content))}"
                )
                answer_lines.append(">")
        explanation = prompt.get("explanation")
        if explanation:
            answer_lines.extend(
                [
                    ">",
                    f"> **解析：** {indent_callout(explanation)}",
                ]
            )
        lines.extend(answer_lines)
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--translations", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    for path in sorted(args.translations.glob("*.json")):
        quiz = json.loads(path.read_text(encoding="utf-8"))
        english_title = quiz.get("title", path.stem)
        if str(english_title).startswith("练习测试"):
            english_title = f"Practice Test {english_title[-1]}"
        target = args.out / f"{path.stem}.md"
        target.write_text(
            render_markdown(quiz, f"{path.stem}.html", english_title),
            encoding="utf-8",
        )
        print(f"Exported {target} ({len(quiz.get('questions', []))} questions)")


if __name__ == "__main__":
    main()

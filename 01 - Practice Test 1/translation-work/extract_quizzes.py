#!/usr/bin/env python3
"""Extract embedded quiz JSON from standalone HTML quizzes to Markdown."""

import argparse
import hashlib
import html
import json
import re
from pathlib import Path

QUIZ_PATTERN = re.compile(r"const quiz = (.*?);\n", re.DOTALL)


def extract_quiz(path: Path) -> dict:
    source = path.read_text(encoding="utf-8")
    match = QUIZ_PATTERN.search(source)
    if not match:
        raise ValueError(f"Embedded quiz not found: {path}")
    return json.loads(match.group(1))


def as_text(value) -> str:
    if value is None:
        return ""
    return html.unescape(str(value))


def render_markdown(path: Path, quiz: dict) -> str:
    lines = [
        f"# {quiz.get('title', path.stem)}",
        "",
        f"Source file: `{path.name}`",
        f"Pass percent: {quiz.get('pass_percent')}",
        f"Question count: {len(quiz.get('questions', []))}",
        "",
        "## Questions",
        "",
    ]
    for index, question in enumerate(quiz.get("questions", []), start=1):
        prompt = question.get("prompt", {})
        correct = [str(item).lower() for item in question.get("correct_response", [])]
        lines.extend(
            [
                f"### Question {index}",
                "",
                f"ID: `{question.get('id')}`",
                f"Assessment type: `{question.get('assessment_type')}`",
                f"Correct response: `{json.dumps(correct)}`",
                "",
                f"Question: {as_text(prompt.get('question'))}",
                "",
                "Options:",
            ]
        )
        answers = prompt.get("answers", [])
        feedbacks = prompt.get("feedbacks") or []
        for option_index, answer in enumerate(answers):
            letter = chr(ord("a") + option_index)
            lines.append(f"- {letter}: {as_text(answer)}")
            if option_index < len(feedbacks) and feedbacks[option_index]:
                lines.append(f"  - Feedback {letter}: {as_text(feedbacks[option_index])}")
        if prompt.get("explanation"):
            lines.append(f"Explanation: {as_text(prompt.get('explanation'))}")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    manifest = []
    for path in sorted(args.source.glob("*.html")):
        quiz = extract_quiz(path)
        target = args.out / f"{path.stem}.md"
        target.write_text(render_markdown(path, quiz), encoding="utf-8")
        manifest.append(
            {
                "source": path.name,
                "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "research_source": target.name,
                "title": quiz.get("title"),
                "questions": len(quiz.get("questions", [])),
                "multi_select": sum(
                    item.get("assessment_type") == "multi-select"
                    for item in quiz.get("questions", [])
                ),
            }
        )
    (args.out / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    for item in manifest:
        print(
            f"{item['source']}: {item['questions']} questions, "
            f"{item['multi_select']} multi-select -> {item['research_source']}"
        )


if __name__ == "__main__":
    main()

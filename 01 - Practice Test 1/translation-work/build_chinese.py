#!/usr/bin/env python3
"""Build Chinese standalone HTML quizzes from translated quiz JSON files."""

import argparse
import json
import re
from pathlib import Path

QUIZ_PATTERN = re.compile(r"const quiz = (.*?);\n", re.DOTALL)


def load_quiz(path: Path) -> dict:
    match = QUIZ_PATTERN.search(path.read_text(encoding="utf-8"))
    if not match:
        raise ValueError(f"Embedded quiz not found: {path}")
    return json.loads(match.group(1))


def validate_translation(original: dict, translated: dict, label: str) -> None:
    if original.keys() != translated.keys():
        raise ValueError(f"{label}: top-level quiz keys changed")
    if len(original["questions"]) != len(translated["questions"]):
        raise ValueError(f"{label}: question count changed")
    for index, (source, target) in enumerate(
        zip(original["questions"], translated["questions"]), start=1
    ):
        where = f"{label} Q{index}"
        for key in ("id", "assessment_type", "correct_response"):
            if source.get(key) != target.get(key):
                raise ValueError(f"{where}: {key} changed")
        if source.keys() != target.keys():
            raise ValueError(f"{where}: question keys changed")
        source_prompt = source.get("prompt", {})
        target_prompt = target.get("prompt", {})
        if source_prompt.keys() != target_prompt.keys():
            raise ValueError(f"{where}: prompt keys changed")
        for key in ("answers", "feedbacks"):
            if len(source_prompt.get(key) or []) != len(target_prompt.get(key) or []):
                raise ValueError(f"{where}: {key} count changed")


def localize_template(html: str) -> str:
    replacements = {
        '<html lang="en">': '<html lang="zh-CN">',
        "<title>Quiz</title>": "<title>练习测试</title>",
        "Score: ": "得分：",
        '<span id="score-of"> of</span>': '<span id="score-of"> / </span>',
        ">Correct: <span": ">正确：<span",
        ">Incorrect: <span": ">错误：<span",
        ">Submit</button>": ">提交</button>",
        ">Placeholder</p>": ">反馈</p>",
        "Question ${rootIndex}:": "第 ${rootIndex} 题：",
        'alert("Please select an answer!")': 'alert("请选择答案！")',
    }
    for old, new in replacements.items():
        if old not in html:
            raise ValueError(f"Expected template fragment not found: {old}")
        html = html.replace(old, new, 1)
    return html


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--translations", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    for source_path in sorted(args.source.glob("*.html")):
        translation_path = args.translations / f"{source_path.stem}.json"
        translated = json.loads(translation_path.read_text(encoding="utf-8"))
        original = load_quiz(source_path)
        validate_translation(original, translated, source_path.name)
        html = localize_template(source_path.read_text(encoding="utf-8"))
        serialized = json.dumps(translated, ensure_ascii=False)
        html = QUIZ_PATTERN.sub(lambda _: f"const quiz = {serialized};\n", html, count=1)
        target = args.out / source_path.name
        target.write_text(html, encoding="utf-8")
        print(f"Built {target} ({len(translated['questions'])} questions)")


if __name__ == "__main__":
    main()

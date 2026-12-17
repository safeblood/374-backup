#!/usr/bin/env python3
"""Validate Chinese quiz structure, technical literals, HTML and JavaScript."""

import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

QUIZ_PATTERN = re.compile(r"const quiz = (.*?);\n", re.DOTALL)
CODE_PATTERN = re.compile(r"<(code|pre)(?:\s[^>]*)?>(.*?)</\1>", re.DOTALL)
TAG_PATTERN = re.compile(r"</?[a-zA-Z][^>]*>")
SCRIPT_PATTERN = re.compile(r"<script>(.*?)</script>", re.DOTALL)


def load_quiz(path: Path) -> dict:
    match = QUIZ_PATTERN.search(path.read_text(encoding="utf-8"))
    if not match:
        raise ValueError(f"Embedded quiz not found: {path}")
    return json.loads(match.group(1))


def translatable_strings(question: dict) -> list[str]:
    prompt = question.get("prompt", {})
    values = [prompt.get("question") or ""]
    values.extend(prompt.get("answers") or [])
    values.extend(prompt.get("feedbacks") or [])
    if prompt.get("explanation"):
        values.append(prompt["explanation"])
    return values


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--english", type=Path, required=True)
    parser.add_argument("--chinese", type=Path, required=True)
    args = parser.parse_args()

    errors: list[str] = []
    duplicate_translations: dict[str, list[str]] = {}
    total = 0
    for english_path in sorted(args.english.glob("*.html")):
        chinese_path = args.chinese / english_path.name
        if not chinese_path.exists():
            errors.append(f"Missing output: {chinese_path.name}")
            continue
        try:
            source = load_quiz(english_path)
            target = load_quiz(chinese_path)
        except Exception as exc:
            errors.append(str(exc))
            continue

        if source.keys() != target.keys():
            errors.append(f"{english_path.name}: top-level keys differ")
        if len(source["questions"]) != len(target["questions"]):
            errors.append(f"{english_path.name}: question count differs")
            continue

        for index, (left, right) in enumerate(
            zip(source["questions"], target["questions"]), start=1
        ):
            total += 1
            where = f"{english_path.name} Q{index}"
            for key in ("id", "assessment_type", "correct_response"):
                if left.get(key) != right.get(key):
                    errors.append(f"{where}: {key} changed")
            left_prompt = left.get("prompt", {})
            right_prompt = right.get("prompt", {})
            for key in ("answers", "feedbacks"):
                if len(left_prompt.get(key) or []) != len(right_prompt.get(key) or []):
                    errors.append(f"{where}: {key} count changed")
            left_strings = translatable_strings(left)
            right_strings = translatable_strings(right)
            if len(left_strings) != len(right_strings):
                errors.append(f"{where}: translatable string count changed")
                continue
            for string_index, (old, new) in enumerate(
                zip(left_strings, right_strings)
            ):
                old_code = CODE_PATTERN.findall(old)
                new_code = CODE_PATTERN.findall(new)
                if old_code != new_code:
                    errors.append(f"{where} string {string_index}: code/pre content changed")
                if TAG_PATTERN.findall(old) != TAG_PATTERN.findall(new):
                    errors.append(f"{where} string {string_index}: HTML tag sequence changed")
                if old.count("\xa0") != new.count("\xa0"):
                    errors.append(f"{where} string {string_index}: NBSP count changed")
            question_key = left_prompt.get("question") or ""
            duplicate_translations.setdefault(question_key, []).append(
                right_prompt.get("question") or ""
            )

        chinese_html = chinese_path.read_text(encoding="utf-8")
        for leftover in (
            "Score: ",
            ">Correct: <span",
            ">Incorrect: <span",
            ">Submit</button>",
            "Question ${rootIndex}:",
            "Please select an answer!",
        ):
            if leftover in chinese_html:
                errors.append(f"{chinese_path.name}: untranslated UI string {leftover!r}")
        script_match = SCRIPT_PATTERN.search(chinese_html)
        if not script_match:
            errors.append(f"{chinese_path.name}: script block missing")
        else:
            with tempfile.NamedTemporaryFile(
                mode="w", suffix=".js", encoding="utf-8", delete=False
            ) as handle:
                handle.write(script_match.group(1))
                temp_path = Path(handle.name)
            try:
                result = subprocess.run(
                    ["node", "--check", str(temp_path)],
                    capture_output=True,
                    text=True,
                )
                if result.returncode != 0:
                    errors.append(
                        f"{chinese_path.name}: JavaScript syntax error: {result.stderr.strip()}"
                    )
            finally:
                temp_path.unlink(missing_ok=True)

    for question, translations in duplicate_translations.items():
        if len(translations) > 1 and len(set(translations)) > 1:
            errors.append(
                f"Duplicate English question has inconsistent Chinese translations: {question[:100]}"
            )

    report = {"questions_checked": total, "errors": errors, "ok": not errors}
    report_path = Path(__file__).resolve().parent / "validation-report.json"
    report_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

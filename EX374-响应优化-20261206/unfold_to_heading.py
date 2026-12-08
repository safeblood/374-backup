"""Convert <details> wrappers (added by fold_answers.py) into a foldable '## 参考答案' heading."""
import sys
from pathlib import Path

base = Path(sys.argv[1])
done, skipped = [], []
for p in sorted(base.glob("*.md")):
    stem = p.stem
    if not (len(stem) > 3 and stem[:2].isdigit() and stem[2] == "-"):
        continue
    num = int(stem[:2])
    if not (1 <= num <= 17):
        continue
    lines = p.read_text(encoding="utf-8").split("\n")
    try:
        i = lines.index("<details>")
    except ValueError:
        skipped.append((p.name, "no details block"))
        continue
    if lines[i + 1] != "<summary>标准答案</summary>":
        skipped.append((p.name, "unexpected summary line"))
        continue
    lines[i : i + 2] = ["## 参考答案", ""]
    lines = [l for l in lines if l != "</details>"]
    while lines and lines[-1] == "":
        lines.pop()
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    done.append(p.name)

print(f"DONE ({len(done)}):")
for n in done:
    print(f"  {n}")
print("SKIPPED:")
for n, r in skipped:
    print(f"  {n}: {r}")

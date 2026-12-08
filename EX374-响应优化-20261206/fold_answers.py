"""Wrap solution sections (from first host marker to EOF) in <details> foldable blocks."""
import re
import sys
from pathlib import Path

base = Path(sys.argv[1])
# matches "**[user@host]**" and "**💻 [user@host]**" style markers
marker_re = re.compile(r"^\*\*.*\[[^\]]*@[^\]]*\]")

done, skipped = [], []
for p in sorted(base.glob("*.md")):
    stem = p.stem
    if not (len(stem) > 3 and stem[:2].isdigit() and stem[2] == "-"):
        continue
    num = int(stem[:2])
    if not (1 <= num <= 17):
        continue
    text = p.read_text(encoding="utf-8")
    if "<details>" in text:
        skipped.append((p.name, "already folded"))
        continue
    lines = text.split("\n")
    idx = next((i for i, l in enumerate(lines) if marker_re.search(l)), None)
    if idx is None:
        skipped.append((p.name, "no host marker"))
        continue
    out = (
        lines[:idx]
        + ["<details>", "<summary>标准答案</summary>", ""]
        + lines[idx:]
        + ["", "</details>", ""]
    )
    p.write_text("\n".join(out), encoding="utf-8")
    done.append((p.name, idx + 1))

print("DONE:")
for n, l in done:
    print(f"  {n} (fold from line {l})")
print("SKIPPED:")
for n, r in skipped:
    print(f"  {n}: {r}")

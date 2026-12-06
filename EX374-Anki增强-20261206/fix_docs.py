# -*- coding: utf-8 -*-
"""1) 修正 student123 → redhat123（4 个文件）；2) 题目-Obsidian 失效图片统一换 emoji。"""
from pathlib import Path

VAULT = Path(r"D:\C_Moved\Users\83773\Standard\Downloads\Compressed\闲鱼在售-个人RHCA笔记-20261007\374")

# --- 密码修正 ---
pw_files = [
    VAULT / "02-考题解法/02-创建用户.md",
    VAULT / "output/rhca-exam-review/EX374-抽认卡.json",
    VAULT / "output/rhca-exam-review/EX374-抽认卡.md",
    VAULT / "output/rhca-exam-review/EX374-速背解题指南.md",
]
for p in pw_files:
    t = p.read_text(encoding="utf-8")
    n = t.count("student123")
    if n:
        p.write_text(t.replace("student123", "redhat123"), encoding="utf-8")
    print(f"pw fix: {p.name} x{n}")

# --- 图片换 emoji ---
EMOJI = {
    "![](http://k8s.ruitong.cn:8080/Redhat/apps/virt-viewer.png)": "💻 ",
    "![](http://k8s.ruitong.cn:8080/Redhat/apps/fusion.png)": "🖥️ ",
}
DIAGRAM_OLD = "![AnsibleTower-Classroom-Architecture](http://k8s.ruitong.cn:8080/Redhat/DO374-RHAAP2.0-en-1-20220126/images/courseintro/Ansible-Classroom-Architecture.svg)"
DIAGRAM_NEW = "📊 *AnsibleTower 课堂架构图（原图托管已失效，以课程教材为准）*"

folder = VAULT / "考前辅导资料/题目-Obsidian"
total = 0
for p in sorted(folder.glob("*.md")):
    t = p.read_text(encoding="utf-8")
    orig = t
    for old, new in EMOJI.items():
        t = t.replace(old, new)
    t = t.replace(DIAGRAM_OLD, DIAGRAM_NEW)
    if t != orig:
        p.write_text(t, encoding="utf-8")
        changed = sum(orig.count(o) for o in list(EMOJI) + [DIAGRAM_OLD])
        total += changed
        print(f"img fix: {p.name} x{changed}")
print(f"done, images replaced: {total}")

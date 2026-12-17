# -*- coding: utf-8 -*-
"""从 KCNA Obsidian vault 构建 10 个考纲子主题的 NotebookLM 上传素材。"""
import re
from pathlib import Path

VAULT = Path(r"D:/dive-into-kubernetes-and-cloud-native-associate-kcna-practice-exams")
OBS = VAULT / "01 - Kubernetes and Cloud Native Associate (KCNA) Practice Exam 1" / "Obsidian"
CARDS = OBS / "Knowledge Cards"
MOC = OBS / "00 - KCNA Knowledge Graph MOC.md"
OUT = VAULT / "_staging_notebooklm"

# (编号, 域名英文, 中文名, MOC 小节关键子串, 完整题目标签)
DOMAINS = [
    ("01", "Containerization", "容器化", "Containerization", "kcna/k8s-fundamentals/containerization"),
    ("02", "Core Concepts", "核心概念", "Core Concepts", "kcna/k8s-fundamentals/core-concepts"),
    ("03", "Scheduling", "调度", "Scheduling", "kcna/k8s-fundamentals/scheduling"),
    ("04", "K8s Networking", "K8s 网络", "K8s Networking", "kcna/container-orchestration/networking"),
    ("05", "K8s Storage", "K8s 存储", "K8s Storage", "kcna/container-orchestration/storage"),
    ("06", "K8s Security", "K8s 安全", "K8s Security", "kcna/container-orchestration/security"),
    ("07", "Administration", "运维管理", "Administration", "kcna/k8s-fundamentals/administration"),
    ("08", "App Delivery", "应用交付", "App Delivery", "kcna/cloud-native-app-delivery/app-delivery"),
    ("09", "Cloud Native Ecosystem", "云原生生态", "Cloud Native Ecosystem", "kcna/cloud-native-architecture/ecosystem"),
    ("10", "Observability", "可观测性", "Observability", "kcna/cloud-native-architecture/observability"),
]

moc = MOC.read_text(encoding="utf-8")
moc_cards_part = moc.split("## 全部知识卡片", 1)[1]

# 按 ### 小节切分 MOC 卡片清单
sections = re.split(r"(?m)^###\s+", moc_cards_part)
card_map = {}  # 小节关键子串 -> [卡片文件名]
for sec in sections[1:]:
    header = sec.split("\n", 1)[0]
    names = re.findall(r"\[\[([^|\]]+?)(?:\\?\|[^\]]*)?\]\]", sec)
    for d in DOMAINS:
        if d[3] in header:
            card_map[d[3]] = names
            break

# 解析 5 套试卷，按标签收集题目块
exams = [OBS / f"{i:02d} - KCNA Practice Exam {i}.md" for i in range(1, 6)]
q_map = {d[4]: [] for d in DOMAINS}
for exam in exams:
    text = exam.read_text(encoding="utf-8")
    exam_label = exam.stem
    blocks = re.split(r"(?m)^## Question ", text)
    for b in blocks[1:]:
        block = "## Question " + b.split("\n---", 1)[0].strip()
        m = re.search(r"#(kcna/[\w-]+/[\w-]+)", block)
        if not m:
            continue
        tag = m.group(1)
        if tag in q_map:
            q_map[tag].append((exam_label, block))

OUT.mkdir(exist_ok=True)
report = []
for num, en, zh, key, tag in DOMAINS:
    card_names = card_map.get(key, [])
    questions = q_map.get(tag, [])
    parts = [
        f"# KCNA · {en}（{zh}）",
        "",
        f"> 数据来源：5 套 KCNA 官方风格模拟真题（共 320 题）跨卷去重整理。",
        f"> 本域包含 {len(card_names)} 张原子知识卡片、{len(questions)} 道真题（含全部 4 个选项的逐项解析）。",
        "",
        "## 第一部分：原子知识卡片",
        "",
    ]
    for name in card_names:
        f = CARDS / f"{name}.md"
        if not f.exists():
            parts.append(f"### {name}\n\n（卡片文件缺失）\n")
            continue
        body = f.read_text(encoding="utf-8")
        body = re.sub(r"^---\n.*?\n---\n", "", body, flags=re.S).strip()
        parts.append(f"### {name}\n")
        parts.append(body)
        parts.append("")
    parts.append("## 第二部分：真题与逐项解析\n")
    for exam_label, block in questions:
        parts.append(f"### {exam_label} · {block.splitlines()[0].replace('## Question', 'Question').strip()}")
        parts.append(block)
        parts.append("")
    out_file = OUT / f"KCNA-{num}-{en.replace(' ', '-')}.md"
    out_file.write_text("\n".join(parts), encoding="utf-8")
    report.append(f"{num} {en:24s} cards={len(card_names):2d} questions={len(questions):2d}  bytes={out_file.stat().st_size}")

print("\n".join(report))
print("TOTAL questions:", sum(len(q_map[d[4]]) for d in DOMAINS))

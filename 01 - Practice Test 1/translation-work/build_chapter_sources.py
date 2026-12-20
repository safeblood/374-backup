#!/usr/bin/env python3
"""按「试卷 × 章节」把中文题库切成题组，生成 NotebookLM 题目讲解视频用的 Markdown 材料。

输出：nlm-media/chapter/sources/{gid}-{zh}.md 与 nlm-media/chapter/manifest.json
未标注 section 的 6 题单独成组（x-00 综合练习题）。
"""
import json, re, html, os, glob

BASE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(BASE, "nlm-media", "chapter")
SRC = os.path.join(CH, "sources")
os.makedirs(SRC, exist_ok=True)

SECTIONS = [
    ("01", "Overview of Cloud Native Security", "云原生安全概览"),
    ("02", "Kubernetes Cluster Component Security", "Kubernetes 集群组件安全"),
    ("03", "Kubernetes Security Fundamentals", "Kubernetes 安全基础"),
    ("04", "Platform Security", "平台安全"),
    ("05", "Compliance and Security Frameworks", "合规与安全框架"),
    ("06", "Kubernetes Threat Model", "Kubernetes 威胁模型"),
]
SEC_ZH = {en: zh for _, en, zh in SECTIONS}
SEC_NO = {en: no for no, en, _ in SECTIONS}
TESTS = ["001", "002", "003", "004"]

def strip_html(s):
    s = html.unescape(s or "")
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"</p>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[ \t]+\n", "\n", s)
    return re.sub(r"\n{3,}", "\n\n", s).strip()

# load questions
groups = {}
unknown = []
for t in TESTS:
    fp = os.path.join(BASE, "zh-json", f"{t} Practice Test {int(t)}.json")
    data = json.load(open(fp, encoding="utf-8"))
    for i, q in enumerate(data["questions"], 1):
        qid = f"T{int(t)}-Q{i:02d}"
        sec = (q.get("section") or "").strip()
        if sec in SEC_ZH:
            gid = f"t{int(t)}-{SEC_NO[sec]}"
            groups.setdefault(gid, {"test": int(t), "sec_no": SEC_NO[sec], "sec_en": sec,
                                    "sec_zh": SEC_ZH[sec], "items": []})["items"].append((qid, q))
        else:
            unknown.append((qid, q, sec or "未标注"))
if unknown:
    groups["x-00"] = {"test": None, "sec_no": "00", "sec_en": "Mixed Practice (Unsectioned)",
                      "sec_zh": "综合练习题（未标章节）",
                      "items": [(qid, q) for qid, q, _ in unknown]}

manifest = []
for gid in sorted(groups, key=lambda g: (groups[g]["test"] or 9, groups[g]["sec_no"])):
    g = groups[gid]
    items = g["items"]
    tlabel = f"Practice Test {g['test']}" if g["test"] else "跨卷"
    head = [
        f"# KCSA {tlabel} · {g['sec_zh']} 题目讲解材料",
        "",
        f"> 来源：KCSA Practice Test 中文题库（{g['sec_en']}）。本组共 **{len(items)} 题**，"
        f"每题含题干、选项、正确答案、逐项解析与知识点详解。",
        "",
        "## 本组题目清单",
        "",
    ]
    for qid, q in items:
        t = strip_html(q["prompt"].get("question", ""))
        t = re.sub(r"\s+", " ", t)
        head.append(f"- {qid}：{t[:80]}{'…' if len(t) > 80 else ''}")
    head += ["", "---", "", "## 逐题内容", ""]

    body = []
    letters = "abcdefgh"
    for qid, q in items:
        p = q["prompt"]
        qtype = q.get("assessment_type", "multiple-choice")
        type_zh = {"multiple-choice": "单选", "multi-select": "多选"}.get(qtype, qtype)
        body += [f"### {qid}（{type_zh}）", "", "**题目**：" + strip_html(p.get("question", "")), ""]
        for i, a in enumerate(p.get("answers") or []):
            if i < len(letters):
                body.append(f"- {letters[i]}. {strip_html(a)}")
        body += ["", "**正确答案**：" + ", ".join(q.get("correct_response") or [])]
        fb = p.get("feedbacks") or []
        if fb:
            body += ["", "**逐项解析（选项反馈）**："]
            for i, f in enumerate(fb):
                if i < len(letters):
                    body.append(f"- {letters[i]}: {strip_html(f)}")
        if p.get("explanation"):
            body += ["", "**知识点详解**：" + strip_html(p["explanation"])]
        body += ["", "---", ""]

    out = os.path.join(SRC, f"{gid}-{g['sec_zh']}.md")
    open(out, "w", encoding="utf-8", newline="\n").write("\n".join(head + body))
    manifest.append({
        "gid": gid,
        "test": g["test"],
        "sec_no": g["sec_no"],
        "sec_en": g["sec_en"],
        "sec_zh": g["sec_zh"],
        "zh": f"{tlabel} {g['sec_zh']}",
        "questions": len(items),
        "qids": [q for q, _ in items],
        "file": out,
    })
    print(f"{gid}: {len(items):2d} 题  {os.path.getsize(out)//1024:4d} KB  {g['sec_zh']}")

json.dump(manifest, open(os.path.join(CH, "manifest.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print(f"TOTAL groups={len(manifest)} questions={sum(m['questions'] for m in manifest)}")

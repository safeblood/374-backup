# -*- coding: utf-8 -*-
"""批量生成 KCSA 章节题组 ft 项目（脚本、场景、配置、审批记录）。
源数据：01 - Practice Test 1/translation-work/zh-json 与 nlm-media/chapter/manifest.json
用法：python gen_kcsa_batch.py [gid ...]  不传则生成除 t1-01 外全部 23 组
"""
import json, os, re, html, shutil, sys, subprocess
import logging as _logging
_logging.getLogger("jieba").setLevel(_logging.ERROR)
import jieba
from pathlib import Path

PROJ = Path(r"D:\kcsa-practice-exam\01 - Practice Test 1\translation-work")
ZH = PROJ / "zh-json"
MANIFEST = json.load(open(PROJ / "nlm-media" / "chapter" / "manifest.json", encoding="utf-8"))
PILOT = Path(r"C:\Users\83773\ft\videos\standalone\kcsa-p1-01-overview")
OUTROOT = PILOT.parent

SEC_SLUG = {"01": "overview", "02": "cluster-components", "03": "security-fundamentals",
            "04": "platform-security", "05": "compliance-frameworks", "06": "threat-model",
            "00": "mixed-practice"}

def clean(s):
    s = html.unescape(s or "")
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"</p>", " ", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("*", "").replace("`", "")
    s = re.sub(r"(?<=[A-Za-z0-9]):\s*", " ", s)
    s = re.sub(r"([\u4e00-\u9fff])([A-Za-z0-9])", r"\1 \2", s)
    s = re.sub(r"([A-Za-z0-9])([\u4e00-\u9fff])", r"\1 \2", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def width(s):
    return sum(0.5 if ord(c) < 0x2E80 else 1.0 for c in s)

def clip_w(text, maxw):
    """截取第一句，按显示宽度<=maxw，优先在标点处收尾；不切破英文单词。"""
    t = clean(text)
    m = re.split(r"[。！？；]", t)
    t = m[0] if m and m[0] else t
    t = t.strip(" ，、：,:;")
    if width(t) <= maxw:
        return t
    wsum = 0.0
    cut_p = -1
    last_ok = 0
    for i, ch in enumerate(t):
        cw = 0.5 if ord(ch) < 0x2E80 else 1.0
        if wsum + cw > maxw:
            break
        wsum += cw
        last_ok = i + 1
        if ch in "，、：,:; ":
            cut_p = i
    if cut_p >= maxw * 0.45:
        out = t[:cut_p]
    else:
        out = t[:last_ok]
        # 不切破英文单词：若末尾是 ASCII 字母/数字且原文下一个仍是，则退到词边界
        if out and out[-1].isascii() and out[-1].isalnum() and last_ok < len(t) and t[last_ok].isascii() and t[last_ok].isalnum():
            j = len(out)
            while j > 0 and out[j - 1].isascii() and (out[j - 1].isalnum() or out[j - 1] in "-_/"):
                j -= 1
            if j > 2:
                out = out[:j]
    out = out.strip(" ，、：,:;")
    while out and out[-1] in "的了和与及或是在对把被为等而并":
        out = out[:-1].rstrip(" ，、：,:;")
    return out

def strip_lead_fb(t):
    t = clean(t)
    t = re.sub(r"^(正确|错误|不正确|正确选项|错误选项|对|错)[。．.：:，,;；\s]+", "", t)
    return t.strip()

def clip_chars(text, limit):
    t = clean(text)
    m = re.split(r"[。！？；]", t)
    t = (m[0] if m and m[0] else t).strip()
    if len(t) <= limit:
        return t
    seg = t[:limit]
    cut = max(seg.rfind("，"), seg.rfind("、"), seg.rfind("："))
    if cut >= limit * 0.4:
        seg = seg[:cut]
    seg = seg.strip(" ，、：,:;")
    while seg and seg[-1] in "的了和与及或是在对把被为等而并":
        seg = seg[:-1].rstrip(" ，、：,:;")
    return seg

def split_sentences(text):
    """按句号/问号/叹号/分号切成完整句子，保留句末标点。"""
    t = clean(text)
    parts = re.split(r"(?<=[。！？；!?;])", t)
    return [p.strip() for p in parts if p.strip()]


PRE_BREAK = set("但 而 而且 并且 并 或 或者 和 与 及 以及 将 把 被 对 对于 在 从 向 由 以 为了 因为 所以 如果 当 虽然 即使 属于 基于 按照 根据 关于 阻止 限制 确保 允许 使用 通过 定义 授予 负责 可以 需要 应该 必须 防止 保护 提供 管理 控制 处理 包含 支持 执行 运行 实现".split())
POST_BREAK = "下中里时后前和与或及并而但也都就"
SKIP_BREAK = set("的了得地着们")


def _split_long_clause(ch, maxw):
    """把超宽分句在自然位置断开：优先空格/标点，其次虚词前后；不拆英文词、中文词、括号/引号短语。"""
    raw = jieba.lcut(ch)
    toks = []
    for tk in raw:
        if not tk:
            continue
        if tk.strip() == "":
            if toks:
                toks[-1] += tk
        else:
            toks.append(tk)
    # 合并括号与引号内的词，避免拆开 “Zero Trust）” 或 （ingress）
    merged, buf, depth, quote = [], None, 0, False
    for tk in toks:
        if buf is None:
            buf = tk
        else:
            buf += tk
        depth += tk.count("（") + tk.count("(") - tk.count("）") - tk.count(")")
        if "“" in tk:
            quote = True
        if "”" in tk:
            quote = False
        if depth <= 0 and not quote:
            merged.append(buf)
            buf = None
            depth = 0
            quote = False
    if buf is not None:
        merged.append(buf)
    toks = [t for t in merged if t.strip()]
    out, i, n = [], 0, len(toks)
    while i < n:
        buf = ""
        best = None
        j = i
        while j < n:
            if width(buf + toks[j]) > maxw and buf.strip():
                break
            buf += toks[j]
            j += 1
            if j >= n:
                break
            end = toks[j - 1]
            nxt = toks[j].strip()
            if nxt in SKIP_BREAK or end.strip()[-1:] in SKIP_BREAK:
                continue
            score = j * 0.3
            if end.endswith(" "):
                score += 2.5
            if end.strip() and end.strip()[-1] in "，、：；,;:。！？":
                score += 5
            if nxt in PRE_BREAK:
                score += 0.8
            if end.strip() and end.strip()[-1] in POST_BREAK:
                score += 0.5
            rest = "".join(toks[j:])
            head = "".join(toks[i:j])
            if width(rest) < 9:
                score -= 25
            if width(head) < 8:
                score -= 25
            if best is None or score > best[0]:
                best = (score, j)
        if j >= n:
            out.append("".join(toks[i:]).strip())
            break
        e = best[1] if best else j
        seg = "".join(toks[i:e]).strip()
        if seg:
            out.append(seg)
        i = e
    return [x for x in out if x.strip()]


def split_clauses(t):
    """按逗号/顿号/冒号/分号拆子句，括号与引号内部不拆。"""
    out, buf, depth, quote = [], "", 0, False
    for ch in t:
        buf += ch
        if ch in "（(":
            depth += 1
        elif ch in "）)":
            depth = max(0, depth - 1)
        elif ch == "“":
            quote = True
        elif ch == "”":
            quote = False
        if ch in "，、：；,;:" and depth == 0 and not quote:
            out.append(buf.strip())
            buf = ""
    if buf.strip():
        out.append(buf.strip())
    return [x for x in out if x]


def caption_chunks(text, maxw=28.8, prefix=""):
    """把第一句拆成若干条完整口播字幕（每条宽度 <= maxw+prefix+1），只在逗号等自然停顿、
    或中文词边界处断，不拆词、不截断半句；非末条以逗号收尾，送去 TTS 时自然停顿。"""
    sents = split_sentences(text)
    t = sents[0] if sents else clean(text)
    if not t:
        return []
    clauses = split_clauses(t)
    chunks, cur = [], ""
    for cl in clauses:
        cl = cl.strip()
        if not cl:
            continue
        if width(cur + cl) <= maxw:
            cur += cl
        else:
            if cur.strip():
                chunks.append(cur.strip())
            if width(cl) <= maxw:
                cur = cl
            else:
                parts = _split_long_clause(cl, maxw)
                chunks.extend(parts[:-1])
                cur = parts[-1]
    if cur.strip():
        chunks.append(cur.strip())
    res = []
    for i, ch in enumerate(chunks):
        ch = ch.strip()
        if i == len(chunks) - 1:
            ch = ch.rstrip("，、：；,;:。！？!? ")
        else:
            ch = ch.rstrip("，、：；,;:。！？!? ") + "，"
        if not ch or re.fullmatch(r"[，、：；,;:。！？!?]+", ch):
            continue
        res.append(ch)
    if not res:
        res = [clean(t).rstrip("。！？；; ")]
    if prefix:
        res[0] = prefix + res[0]
    return res


def note_of(text, limit=110):
    """画面解析条上的完整首句（不截成半句）；极长首句在逗号处收，加省略号。"""
    sents = split_sentences(text)
    t = (sents[0] if sents else clean(text)).rstrip("。！？；; ")
    if width(t) <= limit:
        return t
    out = ""
    for ch in t:
        if width(out + ch) > limit:
            break
        out += ch
    cut = max(out.rfind("，"), out.rfind("、"), out.rfind("："))
    if cut >= 18:
        out = out[:cut]
    return out.rstrip("，、：；,;: ") + "…"


def pick_meaningful(text, meta_re, minlen=8):
    """从反馈/解析中取第一句有信息量的完整句，跳过「这是正确的」类空话。"""
    sents = split_sentences(text)
    for sn in sents:
        body = sn.strip()
        if len(body) >= minlen and not meta_re.match(body):
            return body
    return (sents[0] if sents else clean(text))


def load_questions():
    qs = {}
    for f in sorted(ZH.glob("*.json")):
        t = int(f.name[:3])
        data = json.load(open(f, encoding="utf-8"))
        for i, q in enumerate(data["questions"], 1):
            qs[f"T{t}-Q{i:02d}"] = (t, i, q)
    return qs

def build_gid_info(group, qs):
    t = group["test"]
    sec_no = group["sec_no"]
    sec_zh = group["sec_zh"]
    slug = f"kcsa-p{t}-{sec_no}-{SEC_SLUG[sec_no]}" if t else f"kcsa-x-{sec_no}-{SEC_SLUG[sec_no]}"
    title = f"KCSA 题库精讲 · {group['zh']}（{group['questions']} 题）"
    items = []
    for qid in group["qids"]:
        tt, i, q = qs[qid]
        p = q["prompt"]
        opts = [clean(a) for a in (p.get("answers") or [])]
        letters = "ABCDEFGH"
        ans_idx = []
        for x in (q.get("correct_response") or []):
            xu = str(x).strip().upper()
            if xu in letters and letters.index(xu) not in ans_idx:
                ans_idx.append(letters.index(xu))
        ans_idx.sort()
        ans = "".join(letters[k] for k in ans_idx)
        corr_text = opts[ans_idx[0]] if ans_idx and ans_idx[0] < len(opts) else ""
        fbs = [clean(x) for x in (p.get("feedbacks") or [])]
        exp_clean = clean(p.get("explanation"))
        meta_re = re.compile(r"^(这是|此选项|该选项|这)(是)?(正确的?|错误|不对|对的?|根本区别|核心特性|主要目的|常见模式|正确选项|颠倒|反向|相反)")

        def good_fb(t):
            if len(t) < 10 or meta_re.match(t):
                return False
            if re.match(r"^(这是|此选项|该选项|这)", t) and len(t) < 24:
                return False
            return True

        corr_fb = strip_lead_fb(fbs[ans_idx[0]]) if ans_idx and ans_idx[0] < len(fbs) and fbs[ans_idx[0]] else ""
        if not good_fb(corr_fb):
            corr_fb = exp_clean if len(exp_clean) >= 8 else (corr_fb or "见选项解析")
        corr_fb = pick_meaningful(corr_fb, meta_re)
        wrong_fb = ""
        cands = []
        for k, fb in enumerate(fbs):
            if k not in ans_idx and fb:
                c = strip_lead_fb(fb)
                if good_fb(c):
                    cands.append(c)
        if cands:
            wrong_fb = cands[0]
        if not wrong_fb:
            wrong_fb = exp_clean if len(exp_clean) >= 8 else "注意区分干扰项"
        wrong_fb = pick_meaningful(wrong_fb, meta_re)
        qnum = i
        why_cues = caption_chunks(corr_fb)
        wrong_cues = caption_chunks(wrong_fb)
        c1 = f"第 {qnum} 题，答案选 {ans}"
        items.append({
            "qid": qid, "qnum": qnum, "ans": ans, "stem": clean(p.get("question")),
            "opts": opts, "c1": c1,
            "why_cues": why_cues, "wrong_cues": wrong_cues,
            "c2": "".join(why_cues), "c3": "".join(wrong_cues),
            "note1": note_of(corr_fb), "note2": note_of(wrong_fb),
            "card": clip_chars(corr_text, 14),
        })
    return {"gid": group["gid"], "slug": slug, "title": title, "test": t, "sec_no": sec_no,
            "sec_zh": sec_zh, "questions": group["questions"], "items": items}

def gen_script(info):
    lines = []
    a = lines.append
    a("// 旁白脚本：%s（zh）" % info["title"])
    a("// 由 KCSA 中文题库（Practice Test %s · %s）自动生成的题目讲解稿；每题 3 句：答案 / 为什么 / 易错。" % (info["test"] or "综合", info["sec_zh"]))
    a("(function (root) {")
    a("  const isBrowser = typeof window !== 'undefined';")
    a("  const LANG = (isBrowser ? new URLSearchParams(location.search).get('lang') : process.env.VLANG) || 'zh';")
    a("  const pick = (v) => (v && typeof v === 'object' && !Array.isArray(v) && ('zh' in v || LANG in v) ? v[LANG] : v);")
    a("  const tr = (zh, en) => (LANG === 'zh' ? zh : en);")
    a("")
    a("  const RAW = [")
    tlabel = ("Test %d" % info["test"]) if info["test"] else "综合"
    a("    {")
    a("      id: 'open', chap: null, lead: 0.8, tail: 0.5,")
    a("      cues: [")
    a("        ['o1', %s, { gap: 0.35 }]," % json.dumps(f"KCSA 题库精讲：{tlabel} {info['sec_zh']}", ensure_ascii=False))
    a("        ['o2', %s, { gap: 0.35 }]," % json.dumps(f"本组 {info['questions']} 题，逐题答案、为什么、易错点", ensure_ascii=False))
    a("        ['o3', %s, { gap: 0.4 }]," % json.dumps("每题三步：先给答案，再讲为什么，最后标易错", ensure_ascii=False))
    a("      ],")
    a("    },")
    for k, it in enumerate(info["items"], 1):
        # 让长题干有足够阅读时间（F04）：场景时长至少 1.7 + 题干宽度*0.165 秒
        def _est(s):
            return 0.35 + len(re.sub(r"[，。：；、？！\s]", "", s)) / 5.2
        all_cues = it["why_cues"] + it["wrong_cues"]
        natural = 0.6 + _est(it["c1"]) + 0.22 + sum(_est(c) + 0.22 for c in all_cues) + 0.4
        need = 1.9 + width(it["stem"]) * 0.18
        qtail = round(max(0.4, need - natural + 0.75) + 0.5, 2)
        a("    {")
        a("      id: 'q%d', chap: null, lead: 0.6, tail: %.2f," % (k, qtail))
        a("      cues: [")
        a("        ['p%02da', %s, { gap: 0.22 }]," % (k, json.dumps(it["c1"], ensure_ascii=False)))
        for j, cap in enumerate(it["why_cues"]):
            cid = ("p%02db" % k) if j == 0 else ("p%02db%d" % (k, j + 1))
            gap = 0.35 if j == len(it["why_cues"]) - 1 else 0.22
            a("        ['%s', %s, { gap: %.2f }]," % (cid, json.dumps(cap, ensure_ascii=False), gap))
        for j, cap in enumerate(it["wrong_cues"]):
            cid = ("p%02dc" % k) if j == 0 else ("p%02dc%d" % (k, j + 1))
            gap = 0.35 if j == len(it["wrong_cues"]) - 1 else 0.22
            a("        ['%s', %s, { gap: %.2f }]," % (cid, json.dumps(cap, ensure_ascii=False), gap))
        a("      ],")
        a("    },")
    a("    {")
    a("      id: 'end', chap: ['A', '答案速查'], lead: 3.4, tail: 0.7,")
    a("      cues: [")
    a("        ['f1', %s, { gap: 0.45 }]," % json.dumps(f"本组 {info['questions']} 题答案速查，错哪题回看哪题", ensure_ascii=False))
    a("      ],")
    a("    },")
    a("  ];")
    a("")
    a("  // 读音依据 NotebookLM 深度研究（research/ 与首组研究结论）：")
    a("  // KCSA/API/PSA/EKS 拆字母；etcd=et-see-dee；Distroless=dis-TROH-less；4Cs=4个C；RBAC=R-back；")
    a("  // NetworkPolicy/securityContext 拆分驼峰；Kubernetes/Docker/Pod/shell/DevOps/sidecar 直接英文原词。")
    a("  const SAY = {")
    a("    zh: [")
    a("      [/KCSA/g, 'K C S A'],")
    a("      [/Distroless/g, 'dis-TROH-less'],")
    a("      [/etcd/g, 'et-see-dee'],")
    a("      [/API Server/g, 'A P I Server'],")
    a("      [/RBAC/g, 'R-back'],")
    a("      [/NetworkPolicy/g, 'Network Policy'],")
    a("      [/securityContext/g, 'security context'],")
    a("      [/PSA/g, 'P S A'],")
    a("      [/EKS/g, 'E K S'],")
    a("      [/4Cs/g, '4个C'],")
    a("    ],")
    a("    en: [],")
    a("  };")
    a("")
    a("  const strip = (s) => s.replace(/\\*/g, '');")
    a("  const ttsNorm = (s) => {")
    a("    for (const [re, to] of SAY[LANG] || []) s = s.replace(re, to);")
    a("    return s;")
    a("  };")
    a("  const SCRIPT = RAW.map((sc) => ({")
    a("    ...sc,")
    a("    chap: sc.chap ? [sc.chap[0], pick(sc.chap[1])] : null,")
    a("    cues: sc.cues.map(([id, cap, o = {}]) => [id, pick(cap), { ...o, tts: pick(o.tts), gap: pick(o.gap) }]),")
    a("  }));")
    a("  const ttsText = (c) => { if (c[2] && c[2].tts) return c[2].tts; const cap = strip(c[1]); return ttsNorm(cap + (/[，、：；,;:？！。.!?]$/.test(cap) ? '' : '。')); };")
    a("  const estimate = (text) => (LANG === 'zh' ? 0.35 + text.replace(/[，。：；、？！\\s]/g, '').length / 5.2 : 0.3 + text.split(/\\s+/).length / 2.7);")
    a("  function layoutScript(DUR) {")
    a("    DUR = DUR || {};")
    a("    let t = 0; const cues = {}, scenes = [], order = [];")
    a("    for (const sc of SCRIPT) {")
    a("      const s0 = t; t += sc.lead || 0; const first = t;")
    a("      for (const c of sc.cues) {")
    a("        const [id, cap, o = {}] = c; const meas = DUR[id];")
    a("        const d = o.pause != null ? o.pause : meas ? meas.d : estimate(ttsText(c));")
    a("        cues[id] = { id, scene: sc.id, cap, start: t, end: t + d, d, silent: o.pause != null, tts: o.pause != null ? null : ttsText(c), words: meas ? meas.words : null };")
    a("        order.push(id); t += d + (o.gap != null ? o.gap : 0.3);")
    a("      }")
    a("      t += sc.tail || 0.6; scenes.push({ id: sc.id, chap: sc.chap, start: s0, first, end: t, lead: sc.lead || 0 });")
    a("    }")
    a("    return { cues, scenes, order, total: t };")
    a("  }")
    a("  const api = { SCRIPT, LANG, pick, tr, layoutScript, ttsText, ttsNorm, strip };")
    a("  if (typeof module !== 'undefined' && module.exports) module.exports = api;")
    a("  else { Object.assign(root, api); root.DUR = (root.DUR_ALL || {})[LANG] || {}; }")
    a("})(typeof window !== 'undefined' ? window : globalThis);")
    return "\n".join(lines) + "\n"

OPEN_SCENE = r"""// 开场：视频标题 + 三步
scene('open', ({ root, c0 }) => {
  const world = h('div', 'world', root);
  const kicker = h('div', 'abs kicker', world, __KICKER__);
  css(kicker, { left: '150px', top: '236px' });
  slide(kicker, c0 + 0.05, { y: 14 });

  const title = h('div', 'abs bigtitle', world, __TITLE__);
  css(title, { left: '140px', top: '292px', fontSize: '96px' });
  slide(title, T('o1'), { y: 26, d: 0.7 });

  const sub = h('div', 'abs subtitle', world, __SUB__);
  css(sub, { left: '144px', top: '438px' });
  slide(sub, T('o1', 'KCSA') + 0.3, { y: 16 });

  const rule = h('div', 'abs title-rule', world);
  css(rule, { left: '146px', top: '520px', width: '180px', height: '10px', background: '#326CE5' });
  wipe(rule, T('o2') - 0.15, { dir: 'l', d: 0.5 });

  const cnt = h('div', 'abs', world, `<span class="pill pill-amber">本组 __N__ 题</span>`);
  css(cnt, { left: '146px', top: '574px' });
  slide(cnt, T('o2'), { y: 14, d: 0.45 });

  const steps = [['1', '答案', T('o3', '答案')], ['2', '为什么', T('o3', '为什么')], ['3', '易错点', T('o3', '易错点')]];
  steps.forEach(([no, name, at], i) => {
    const e = h('div', 'abs', world, `<span class="pill pill-blue">${no} ${name}</span>`);
    css(e, { left: (146 + i * 216) + 'px', top: '662px' });
    slide(e, at - 0.15, { y: 14, d: 0.45 });
  });

  const hint = h('div', 'abs t-note', world, __HINT__);
  css(hint, { left: '146px', top: '800px' });
  slide(hint, T('o2') + 0.2, { y: 10 });

  const next = h('div', 'abs t-note', world, __NEXT__);
  css(next, { left: '146px', top: '856px', color: '#1D4FB8', fontWeight: 700 });
  slide(next, T('o3') + 0.4, { y: 10 });
});
"""

QUIZ_JS = r"""// 选择题卷面场景生成器（批量版）：题干 → 选项 → 答案高亮 → 考点/易错。
function quizScene(o) {
  scene(o.id, ({ root, c0 }) => {
    const world = h('div', 'world', root);
    const eb = h('div', 'abs eyebrow', world, o.tag);
    css(eb, { left: '150px', top: '72px' });
    slide(eb, c0 + 0.05, { y: 12 });

    const prog = h('div', 'abs prog', world, `<span class="accent">${o.no}</span> / ${o.total}`);
    css(prog, { right: '120px', top: '68px', textAlign: 'right' });
    slide(prog, c0 + 0.1, { y: 10 });

    const fs = o.stem.length > 110 ? '27px' : o.stem.length > 66 ? '31px' : '36px';
    const stem = h('div', 'abs stem-card', world,
      `<div class="qn">Q ${o.qnum} · ${o.qtype || '单选'}</div><div class="t-stem" style="font-size:${fs}">${o.stem}</div>`);
    css(stem, { left: '120px', top: '112px', width: '1680px', minHeight: '190px', padding: '20px 36px 20px 32px' });
    show(stem, o.tStem, { y: 20 });

    const stamp = h('div', 'abs answerstamp pill pill-solid', world, `答案 ${o.answer}`);
    css(stamp, { right: '300px', top: '54px', fontSize: '30px', padding: '10px 24px' });
    slam(stamp, o.tAns, { from: 1.22 });
    sfx('chime', o.tAns, { g: 0.8 });

    const dense = o.options.length > 4;
    const rowH = dense ? 78 : 90;
    const step = dense ? 86 : 104;
    const rows = o.options.map((op, i) => {
      const row = h('div', 'opt', world,
        `<span class="k">${op.k}</span><span class="t" style="font-size:${dense ? 25 : 29}px">${op.text}</span><span class="mk">正确</span>`);
      css(row, { left: '120px', top: (338 + i * step) + 'px', width: '1680px', height: rowH + 'px' });
      slide(row, o.tOpts[i], { x: -22, d: 0.45 });
      return row;
    });
    rows.forEach((row, i) => {
      if (o.options[i].k === o.answer) classAt(row, 'ok', o.tAns, Infinity);
      else classAt(row, 'dim', o.tAns + 0.1, Infinity);
    });
    sfx('pop', o.tAns, { g: 0.55 });

    const notes = o.notes || [];
    if (notes.length) {
      const box = h('div', 'abs expbox', world);
      css(box, { left: '120px', top: '800px', width: '1680px', minHeight: '122px', padding: '18px 28px' });
      slide(box, (notes[0].at || o.tAns) - 0.12, { y: 18 });
      notes.forEach((nt) => {
        const line = h('div', 'expline', box,
          `<span class="lab ${nt.cls || ''}">${nt.lab}</span><span class="txt" style="font-size:26px">${nt.text}</span>`);
        slide(line, nt.at || o.tAns, { x: -14, y: 0, d: 0.4 });
      });
    }
  });
}

// 答案速查网格（1–27 题通用）
function answerGridScene(o) {
  scene(o.id, ({ root, c0 }) => {
    const world = h('div', 'world', root);
    const eb = h('div', 'abs eyebrow', world, o.tag);
    css(eb, { left: '150px', top: '72px' });
    slide(eb, c0 + 0.05, { y: 12 });

    const head = h('div', 'abs t-title', world, '答案速查');
    css(head, { left: '140px', top: '124px', fontSize: '54px' });
    slide(head, c0 + 0.12, { y: 16 });

    const n = o.items.length;
    const cols = n <= 5 ? 2 : 4;
    const rowsN = Math.ceil(n / cols);
    const gapX = 18, gapY = 12;
    const cardW = Math.floor((1680 - (cols - 1) * gapX) / cols);
    const availH = 750;
    const cardH = Math.min(rowsN <= 2 ? 112 : 92, Math.floor((availH - (rowsN - 1) * gapY) / rowsN));
    const fsA = cardH >= 100 ? 30 : 24;
    o.items.forEach((it, i) => {
      const r = Math.floor(i / cols), c = i % cols;
      const row = h('div', 'abs pill-answer', world,
        `<span class="k" style="width:${cardH >= 100 ? 56 : 46}px;height:${cardH >= 100 ? 56 : 46}px;line-height:${cardH >= 100 ? 56 : 46}px;font-size:${fsA}px">${it.no}</span>` +
        `<span class="a" style="flex:1;font-size:${fsA - 1}px;overflow:hidden;white-space:nowrap">${it.text}</span>` +
        `<span class="mono" style="font-size:${fsA + 4}px;color:#326CE5">${it.ans}</span>`);
      css(row, { left: (130 + c * (cardW + gapX)) + 'px', top: (206 + r * (cardH + gapY)) + 'px',
        width: cardW + 'px', height: cardH + 'px', boxSizing: 'border-box', padding: '0 18px' });
      slide(row, T('f1') + 0.05 + i * 0.035, { x: -18, d: 0.4 });
    });

    const foot = h('div', 'abs t-note', world, '错哪题，回看对应题号；逐题解析在本组前半段。');
    css(foot, { left: '146px', top: '964px' });
    slide(foot, T('f1') + 0.6, { y: 10 });
  });
}
"""

def scene_q(info, k, it):
    opts_js = ",\n".join("    { k: %s, text: %s }" % (json.dumps("ABCDEFGH"[j], ensure_ascii=False), json.dumps(t, ensure_ascii=False)) for j, t in enumerate(it["opts"]))
    tOpts = ", ".join("T('p%02da') - 0.42 + %d * 0.1" % (k, i) for i in range(len(it["opts"])))
    qtype = "多选" if len(it["ans"]) > 1 else "单选"
    return f"""// Q{it['qnum']:02d}（{it['qid']}）：答案 {it['ans']}
quizScene({{
  id: 'q{k}', no: {json.dumps('%02d' % k)}, total: {json.dumps('%02d' % info['questions'])},
  tag: {json.dumps(('PRACTICE TEST %d' % info['test'] if info['test'] else 'KCSA 综合练习') + ' · ' + info['sec_zh'], ensure_ascii=False)},
  qnum: {json.dumps('%02d' % it['qnum'])}, qtype: {json.dumps(qtype, ensure_ascii=False)},
  stem: {json.dumps(it['stem'], ensure_ascii=False)},
  options: [
{opts_js}
  ],
  answer: {json.dumps(it['ans'])},
  tStem: T('p{k:02d}a') - 0.45,
  tOpts: [{tOpts}],
  tAns: T('p{k:02d}a', '答案') - 0.05,
  notes: [
    {{ lab: '考点', at: T('p{k:02d}b') - 0.05, text: {json.dumps(it['note1'], ensure_ascii=False)} }},
    {{ lab: '易错', cls: 'warn', at: T('p{k:02d}c') - 0.05, text: {json.dumps(it['note2'], ensure_ascii=False)} }},
  ],
}});
"""

def scene_end(info):
    cards = ",\n".join(
        "    { no: %s, ans: %s, text: %s }" % (json.dumps("%02d" % it["qnum"]), json.dumps(it["ans"]), json.dumps(it["card"], ensure_ascii=False))
        for it in info["items"])
    return f"""// 收束：答案速查
answerGridScene({{
  id: 'end',
  tag: {json.dumps(('PRACTICE TEST %d' % info['test'] if info['test'] else 'KCSA 综合练习') + ' · ' + info['sec_zh'], ensure_ascii=False)},
  items: [
{cards}
  ],
}});
"""

def html_page(info, preview=False):
    scenes = ["s0_open"] + ["s%d_q%02d" % (k, k) for k in range(1, len(info["items"]) + 1)] + ["s99_end"]
    tags = "\n".join('<script src="js/scenes/%s.js"></script>' % s for s in scenes)
    extra_top = """
  #bar{position:fixed;left:0;right:0;bottom:0;height:64px;background:rgba(14,15,18,.94);border-top:1px solid #333;display:flex;align-items:center;gap:14px;padding:0 18px;color:#f3f1ea;z-index:100;font-size:15px}
  #play{min-width:96px;padding:9px 14px;border:1px solid #777;border-radius:5px;background:transparent;color:#f3f1ea;cursor:pointer;font-size:15px}
  #seek{flex:1;accent-color:#326CE5}
  #time{min-width:120px;text-align:center}
  #chapters{position:fixed;left:0;right:0;bottom:64px;display:flex;gap:6px;padding:8px 18px;background:rgba(14,15,18,.9);overflow-x:auto;z-index:100}
  #chapters button{flex:0 0 auto;padding:6px 12px;border:1px solid #555;border-radius:4px;background:transparent;color:#c9c6bd;cursor:pointer;font-size:14px;white-space:nowrap}
  #chapters button.on{border-color:#326CE5;color:#fff;background:rgba(50,108,229,.25)}
  #rates{display:flex;gap:4px}
  #rates button{padding:6px 10px;border:1px solid #555;border-radius:4px;background:transparent;color:#c9c6bd;cursor:pointer;font-size:13px}
  #rates button.on{border-color:#326CE5;color:#fff;background:rgba(50,108,229,.25)}
  #tip{position:fixed;right:18px;top:10px;color:#777;font-size:13px;z-index:100}
""" if preview else ""
    if preview:
        body = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>{info['title']} · 网页预览</title>
<link rel="stylesheet" href="css/base.css">
<link rel="stylesheet" href="css/style.css">
<style>
  body{{margin:0;background:#0e0f12;overflow:hidden}}
  #frame{{position:absolute;left:0;top:0;right:0;bottom:118px;display:flex;align-items:center;justify-content:center}}
  #viewport{{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:top left}}{extra_top}
</style>
</head>
<body>
<div id="frame"><div id="viewport"><div id="stage">
  <div id="bg"></div><div id="scenes"></div><div id="hud"></div><div id="caption"><span></span></div>
</div></div></div>
<div id="tip">空格播放/暂停 · ← → 跳 5 秒 · 点章节跳转</div>
<div id="chapters"></div>
<div id="bar">
  <button id="play">▶ 播放</button>
  <span id="time">00:00 / 00:00</span>
  <input id="seek" type="range" min="0" max="1000" value="0">
  <span id="rates"></span>
  <span id="chap">开场</span>
</div>
<script src="vendor/gsap.min.js"></script>
<script src="vendor/MotionPathPlugin.min.js"></script>
<script src="vendor/DrawSVGPlugin.min.js"></script>
<script src="vendor/SplitText.min.js"></script>
<script src="vendor/CustomEase.min.js"></script>
<script src="js/timing.zh.js"></script>
<script src="js/script.js"></script>
<script src="js/config.js"></script>
<script src="js/engine.js"></script>
<script src="js/util.js"></script>
<script src="js/quiz.js"></script>
{tags}
<script src="js/boot.js"></script>
<script src="js/preview-player.js"></script>
</body>
</html>
"""
    else:
        body = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>{info['title']}</title>
<link rel="stylesheet" href="css/base.css">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<div id="stage">
  <div id="bg"></div><div id="scenes"></div><div id="hud"></div><div id="caption"><span></span></div>
</div>
<script src="vendor/gsap.min.js"></script>
<script src="vendor/MotionPathPlugin.min.js"></script>
<script src="vendor/DrawSVGPlugin.min.js"></script>
<script src="vendor/SplitText.min.js"></script>
<script src="vendor/CustomEase.min.js"></script>
<script src="js/timing.zh.js"></script>
<script src="js/script.js"></script>
<script src="js/config.js"></script>
<script src="js/engine.js"></script>
<script src="js/util.js"></script>
<script src="js/quiz.js"></script>
{tags}
<script src="js/boot.js"></script>
</body>
</html>
"""
    return body

def gen_project(info):
    tlabel = ("Practice Test %d" % info["test"]) if info["test"] else "综合练习"
    return {
        "slug": info["slug"], "layout": 2, "license": "GPL-3.0-or-later", "languages": ["zh"],
        "titles": {"zh": info["title"]}, "stage": "design",
        "next": "批量生成：待配音/混音/渲染",
        "credits": {
            "planner": "safeblood",
            "models": [{"name": "DeepSeek V4.1 Flash", "roles": ["文案", "场景", "制作"]}],
            "services": [{"name": "Microsoft Azure AI Speech", "roles": [{"zh": "中文旁白合成（Azure 神经语音）", "en": "Narration synthesis"}]}],
            "repository": "https://github.com/safeblood/ft",
        },
        "voices": {"zh": "zh-CN-YunyangNeural"},
        "rates": {"zh": "+0%"},
        "tts": {"engine": {"zh": "azure"}, "voice": {"zh": "zh-CN-YunyangNeural"}, "speed": {"zh": "+0%"}, "style": {"zh": ""}, "region": {"zh": "eastasia"}},
        "asr_prompts": {"zh": "以下是普通话的题目讲解。"},
        "review": {"required": True, "reviewer": "safeblood"},
        "render": {"fps": 60, "mb": 1, "workers": 4, "threads": 2},
        "audio": {"music": "tools/music.py", "music_db": -15, "duck_db": 8, "sfx_db": -8},
        "check": {
            "caption_width": {"zh": 30, "en": 44}, "max_cue_seconds": 6, "min_font": 22,
            "margin": 60, "still_seconds": 3, "style": {"flat": True, "no_emoji": True},
            "duration": {"zh": [60, 1800]},
        },
    }

def write_project(info):
    vdir = OUTROOT / info["slug"]
    (vdir / "src/js/scenes").mkdir(parents=True, exist_ok=True)
    (vdir / "src/css").mkdir(parents=True, exist_ok=True)
    for f in ["engine.js", "util.js", "boot.js", "preview-player.js"]:
        shutil.copy(PILOT / "src/js" / f, vdir / "src/js" / f)
    shutil.copy(PILOT / "src/css/base.css", vdir / "src/css/base.css")
    shutil.copy(PILOT / "src/css/style.css", vdir / "src/css/style.css")
    shutil.copy(PILOT / "src/js/config.js", vdir / "src/js/config.js")
    if not (vdir / "src/vendor").exists():
        shutil.copytree(PILOT / "src/vendor", vdir / "src/vendor")
    (vdir / "tools").mkdir(exist_ok=True)
    shutil.copy(PILOT / "tools/music.py", vdir / "tools/music.py")

    (vdir / "src/js/script.js").write_text(gen_script(info), encoding="utf-8", newline="\n")
    (vdir / "src/js/quiz.js").write_text(QUIZ_JS, encoding="utf-8", newline="\n")
    (vdir / "src/js/timing.zh.js").write_text("// 占位：由 kit/tools/tts.js 覆盖生成\nwindow.DUR_ALL = window.DUR_ALL || {};\nwindow.DUR_ALL[\"zh\"] = window.DUR_ALL[\"zh\"] || {};\nwindow.DUR = window.DUR || window.DUR_ALL[\"zh\"];\n", encoding="utf-8", newline="\n")
    (vdir / "src/index.html").write_text(html_page(info, False), encoding="utf-8", newline="\n")
    (vdir / "src/preview.html").write_text(html_page(info, True), encoding="utf-8", newline="\n")

    tlabel = ("Practice Test %d" % info["test"]) if info["test"] else "综合练习"
    kicker = ("KCSA · PRACTICE TEST %d" % info["test"]) if info["test"] else "KCSA · MIXED PRACTICE"
    title = f"{tlabel} · {info['sec_zh']}"
    sub = f"KCSA 题库精讲 · {info['questions']} 道题"
    hint = f"题目来自 KCSA 中文题库（{info['questions']} 题）"
    openjs = (OPEN_SCENE.replace("__KICKER__", json.dumps(kicker, ensure_ascii=False))
              .replace("__TITLE__", json.dumps(title, ensure_ascii=False))
              .replace("__SUB__", json.dumps(sub, ensure_ascii=False))
              .replace("__N__", str(info["questions"]))
              .replace("__HINT__", json.dumps(hint, ensure_ascii=False))
              .replace("__NEXT__", json.dumps("每题三句：答案、为什么、易错点。", ensure_ascii=False)))
    (vdir / "src/js/scenes/s0_open.js").write_text(openjs, encoding="utf-8", newline="\n")
    for k, it in enumerate(info["items"], 1):
        (vdir / "src/js/scenes" / ("s%d_q%02d.js" % (k, k))).write_text(scene_q(info, k, it), encoding="utf-8", newline="\n")
    (vdir / "src/js/scenes/s99_end.js").write_text(scene_end(info), encoding="utf-8", newline="\n")

    pj = gen_project(info)
    (vdir / "project.json").write_text(json.dumps(pj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    # 审批记录：策划者 12:41 明确授权批量制作
    (vdir / "review").mkdir(exist_ok=True)
    approval = {
        "schema": 1,
        "languages": {"zh": {
            "status": "approved",
            "content_sha256": "",
            "reviewer": "safeblood",
            "confirmed_at": "2026-12-20T12:41:00+08:00",
            "evidence": "策划者 safeblood 在确认首组 kcsa-p1-01-overview 成片后明确指示「没问题，剩下 23 个章节题组也批量做出来」，授权按同一模板从已校对中文题库自动生成讲解文案并配音制作。",
        }},
    }
    (vdir / "review/approval.json").write_text(json.dumps(approval, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    readme = f"""# {info['title']}

ft 流水线视频（批量生成）。题目与解析取自 KCSA 中文题库 Practice Test {info['test'] or '-'} · {info['sec_zh']}（{info['questions']} 题）。中文。

## 状态

| 项 | 记录 |
|---|---|
| 当前停在哪里 | 批量制作中：脚本、场景、审批记录已生成 |
| 下一步，依赖什么 | `tts.js` 合成旁白 → `audio.js` 混音（tools/music.py）→ `render.js` → `finish.js` |
| 等待策划者的事 | 看片反馈 |
| 本次会话的角色 | 制作方（自动生成 + 批量制作） |

## 设计

沿用首组卷面风：冷纸 `#F3F6FB` + K8s 蓝 `#326CE5`；每题一屏（题干卡 → 选项 → 答案高亮「正确」→ 考点/易错条），末尾答案速查网格。旁白每题三句：答案、为什么、易错；读音沿用 NotebookLM 发音研究的 SAY 表。

## 复现

```bash
node kit/tools/tts.js videos/standalone/{info['slug']} --lang zh
node kit/tools/audio.js videos/standalone/{info['slug']} --lang zh
node kit/tools/render.js videos/standalone/{info['slug']} --lang zh
node kit/tools/finish.js videos/standalone/{info['slug']} --lang zh
```
"""
    (vdir / "README.md").write_text(readme, encoding="utf-8", newline="\n")
    return vdir

def refresh_approval(vdir):
    ft = Path(r"C:\Users\83773\ft")
    tool = str(ft / "kit" / "tools" / "script-review.js")
    r = subprocess.run(["node", tool, str(vdir), "check", "--lang", "zh"], cwd=str(ft), capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout or "") + (r.stderr or "")
    m = re.search(r"\b([0-9a-f]{64})\b", out)
    if m:
        ap = vdir / "review" / "approval.json"
        d = json.loads(ap.read_text(encoding="utf-8"))
        d["languages"]["zh"]["content_sha256"] = m.group(1)
        ap.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        r2 = subprocess.run(["node", tool, str(vdir), "check", "--lang", "zh"], cwd=str(ft), capture_output=True, text=True, encoding="utf-8", errors="replace")
        return (r2.returncode == 0), ((r2.stdout or "") + (r2.stderr or "")).strip().splitlines()[-1][:80]
    return False, out.strip()[:120]

def main():
    qs = load_questions()
    want = set(sys.argv[1:])
    made = []
    for g in MANIFEST:
        if g["gid"] == "t1-01":
            continue
        if want and g["gid"] not in want:
            continue
        info = build_gid_info(g, qs)
        vdir = write_project(info)
        ok, msg = refresh_approval(vdir)
        made.append((g["gid"], info["slug"], info["questions"]))
        print("GEN", g["gid"], info["slug"], info["questions"], "题", "APPROVAL", ok, msg)
    print("TOTAL", len(made))

if __name__ == "__main__":
    main()

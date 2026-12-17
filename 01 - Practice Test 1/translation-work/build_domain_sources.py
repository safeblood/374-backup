#!/usr/bin/env python3
"""从中文题库 JSON + 研究报告，按 7 大知识域生成 NotebookLM 专用 Markdown 材料。"""
import json, re, html, os

BASE = os.path.dirname(os.path.abspath(__file__))
ZH = os.path.join(BASE, 'zh-json')
OUT = os.path.join(BASE, 'nlm-media')
SRC_DIR = os.path.join(OUT, 'sources')
os.makedirs(SRC_DIR, exist_ok=True)

REPORT = open(os.path.join(BASE, 'notebooklm-research-1.md'), encoding='utf-8').read()

DOMAINS = [
    ('01', '云原生安全基础', 'Cloud Native Security Fundamentals'),
    ('02', '容器安全', 'Container Security'),
    ('03', 'Kubernetes核心架构与控制平面', 'Kubernetes Architecture & Control Plane'),
    ('04', 'RBAC与授权控制', 'RBAC & Authorization'),
    ('05', '安全上下文', 'Security Context'),
    ('06', 'Pod网络与存储安全', 'Pod, Network & Storage Security'),
    ('07', '供应链安全与审计监控', 'Supply Chain Security & Audit'),
]

rows = [l for l in REPORT.splitlines() if l.startswith('| **') and '|' in l][:7]
domain_qids = {}
for idx, line in enumerate(rows):
    qids = set()
    for m in re.finditer(r'\b(00[124])-Q(\d+(?:/\d+)*)', line):
        test, nums = m.group(1), m.group(2)
        for n in nums.split('/'):
            qids.add(f'{test}-Q{int(n)}')
    domain_qids[idx] = qids
    print(f'DOMAIN {idx+1}: {len(qids)} questions')

questions = {}
for f in sorted(os.listdir(ZH)):
    if not f.endswith('.json'):
        continue
    test = f[:3]
    data = json.load(open(os.path.join(ZH, f), encoding='utf-8'))
    for i, q in enumerate(data['questions'], 1):
        questions[f'{test}-Q{i}'] = q
print('Total questions loaded:', len(questions))

KW = {
    0: ['4cs','纵深防御','共享责任','stride','信任边界','多租户','mitre','合规','威胁建模','欺骗','篡改','抵赖','拒绝服务','权限提升'],
    1: ['distroless','多阶段构建','命名空间隔离','cap_sys_admin','apparmor','gvisor','kata','运行时','seccomp','容器逃逸','/etc/shadow','进程隔离','沙箱'],
    2: ['apiserver','api server','etcd','controller-manager','scheduler','kubelet','kube-proxy','静态 pod','pki','tls','oidc','认证','准入','webhook','证书','控制平面'],
    3: ['rbac','rolebinding','clusterrole','node authorizer','nodestriction','system:masters','serviceaccount','最小权限','授权','绑定','权限并集'],
    4: ['securitycontext','runasuser','runasnonroot','readonlyrootfilesystem','privilegeescalation','privileged','hostpid','hostnetwork','root 用户','非 root','文件系统'],
    5: ['networkpolicy','podsecurity','pss','psa','service mesh','mtls','istio','linkerd','secret','静态加密','cni','reclaimpolicy','持久卷','pv','pvc','元数据','169.254','网络策略','存储'],
    6: ['sbom','syft','trivy','cosign','sigstore','slsa','sast','iac','审计','falco','cis','kube-bench','供应链','镜像签名','漏洞扫描','基线'],
}
q3_domains = {}
for qid, q in questions.items():
    if not qid.startswith('003'):
        continue
    p = q['prompt']
    text = (p.get('question') or '') + ' ' + (p.get('explanation') or '') + ' ' + ' '.join(p.get('answers') or [])
    text = html.unescape(re.sub(r'<[^>]+>', ' ', text)).lower()
    scores = [(sum(2 for kw in kws if kw in text), di) for di, kws in KW.items()]
    scores.sort(reverse=True)
    if scores[0][0] > 0:
        q3_domains[qid] = scores[0][1]

def strip_html(s):
    s = html.unescape(s or '')
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'</p>', '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\n{3,}', '\n\n', s).strip()

manifest = []
for idx, (num, zh, en) in enumerate(DOMAINS):
    qids = sorted(domain_qids[idx] | {q for q, d in q3_domains.items() if d == idx})
    cells = [c.strip() for c in rows[idx].split('|')] if idx < len(rows) else []
    lines = [
        f'# KCSA {num} {zh}（{en}）',
        '',
        f'> 来源：KCSA Practice Test 中文题库。本材料聚焦 **{zh}** 知识域，共 {len(qids)} 道相关题目。',
        '',
        '## 一、核心知识点',
        '',
        strip_html(cells[2]) if len(cells) > 3 else '',
        '',
        '## 二、题库真题与解析',
        '',
    ]
    included = 0
    for qid in qids:
        q = questions.get(qid)
        if not q:
            continue
        included += 1
        p = q['prompt']
        letters = 'abcdefgh'
        lines += [f'### {qid}（{q.get("assessment_type","multiple-choice")}）', '',
                  '**题目**：' + strip_html(p.get('question','')), '']
        for i, a in enumerate(p.get('answers') or []):
            if i < len(letters):
                lines.append(f'- {letters[i]}. {strip_html(a)}')
        lines += ['', '**正确答案**：' + ', '.join(q.get('correct_response') or [])]
        fb = p.get('feedbacks') or []
        if fb:
            lines += ['', '**选项解析**：']
            for i, f in enumerate(fb):
                if i < len(letters):
                    lines.append(f'- {letters[i]}: {strip_html(f)}')
        if p.get('explanation'):
            lines += ['', '**知识点详解**：' + strip_html(p['explanation'])]
        lines += ['', '---', '']
    out = os.path.join(SRC_DIR, f'{num}-{zh}.md')
    open(out, 'w', encoding='utf-8').write('\n'.join(lines))
    manifest.append({'num': num, 'zh': zh, 'en': en, 'file': out, 'questions': included})
    print(f'WROTE {out} ({included} questions, {os.path.getsize(out)} bytes)')

json.dump(manifest, open(os.path.join(OUT, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('Done.')

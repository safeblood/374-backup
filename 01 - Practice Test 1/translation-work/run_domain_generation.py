#!/usr/bin/env python3
"""为 7 个知识域创建 NotebookLM 笔记本、导入材料、提交中文音视频生成任务。"""
import json, os, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'nlm-media')
NLM = r'C:\Users\83773\AppData\Local\Programs\Python\Python314\Scripts\notebooklm.exe'
STATE = os.path.join(OUT, 'state.json')

PROMPTS = {
 '01': ('云原生安全基础：4Cs 安全模型、纵深防御、共享责任模型、STRIDE 威胁建模、信任边界、软硬多租户、合规框架与 MITRE ATT&CK。',
        '中文 KCSA 教学视频：云原生安全基础。用图示讲解 4Cs 模型、纵深防御、共享责任、STRIDE 六维、信任边界与多租户。结合题库真题逐题解析。'),
 '02': ('容器安全：Distroless 极简镜像、Docker 多阶段构建、Linux Namespaces、Linux Capabilities、AppArmor、gVisor/Kata/runC 沙箱运行时与容器逃逸。',
        '中文 KCSA 教学视频：容器安全。讲解极简镜像、多阶段构建、Namespace/Capability 隔离、AppArmor、gVisor 与 Kata 取舍、容器逃逸风险。结合题库真题解析。'),
 '03': ('Kubernetes 核心架构与控制平面：kube-apiserver、etcd、controller-manager、scheduler、kubelet、kube-proxy、静态 Pod、PKI/TLS、OIDC、认证与授权、准入控制与 Webhook。',
        '中文 KCSA 教学视频：Kubernetes 架构与控制平面。用架构图讲清各组件职责、PKI 双向 TLS、认证与授权区别、准入控制流程。结合题库真题解析。'),
 '04': ('RBAC 与授权控制：Role/ClusterRole/RoleBinding/ClusterRoleBinding 组合与权限并集、Node Authorizer 与 NodeRestriction、system:masters、imagePullSecrets 最小权限。',
        '中文 KCSA 教学视频：RBAC 与授权控制。用关系图讲清四种 RBAC 对象的组合与作用域、权限并集、Node Authorizer 限制与 system:masters 风险。结合题库真题解析。'),
 '05': ('安全上下文 SecurityContext：runAsUser/runAsNonRoot、readOnlyRootFilesystem、allowPrivilegeEscalation、privileged、capabilities drop ALL、hostPID、hostNetwork。',
        '中文 KCSA 教学视频：SecurityContext 安全上下文。逐项讲解非 root 运行、只读根文件系统、权限提升、特权模式、Capabilities、hostPID/hostNetwork。结合题库真题解析。'),
 '06': ('Pod/网络/存储安全：PSS 三级标准与 PSA 命名空间标签、NetworkPolicy 默认拒绝与 Ingress/Egress、CNI 兼容性、服务网格 mTLS、云元数据服务、Secrets 静态加密与 PV/PVC 回收策略。',
        '中文 KCSA 教学视频：Pod、网络与存储安全。讲解 PSS/PSA、NetworkPolicy 语法与方向、默认拒绝、mTLS、元数据服务防护、Secret 加密与 PV 回收。结合题库真题解析。'),
 '07': ('供应链安全与审计监控：SBOM、Cosign/Sigstore 镜像签名、SLSA、SAST 与漏洞扫描、IaC、审计策略四级日志与外发、Falco 运行时监控、CIS Benchmark 与 kube-bench。',
        '中文 KCSA 教学视频：供应链安全与审计监控。讲解 SBOM、镜像签名验签、SLSA、SAST、IaC、审计日志级别、Falco 与 CIS 基线。结合题库真题解析。'),
}

def run(args):
    r = subprocess.run([NLM] + args, capture_output=True, text=True, encoding='utf-8', errors='replace')
    out = r.stdout or ''
    if r.returncode != 0:
        print('ERR', args[:3], r.stderr[-500:], file=sys.stderr)
        return None
    # 抓 JSON 块（CLI 会先打印 Matched: ... 行）
    i = out.find('{')
    if i < 0:
        print('NOJSON', out[-500:], file=sys.stderr)
        return None
    try:
        return json.loads(out[i:])
    except Exception as e:
        print('BADJSON', out[-500:], file=sys.stderr)
        return None

manifest = json.load(open(os.path.join(OUT, 'manifest.json'), encoding='utf-8'))
state = json.load(open(STATE, encoding='utf-8')) if os.path.exists(STATE) else {}

for m in manifest:
    num = m['num']
    if num in state and state[num].get('video_task') and state[num].get('audio_task'):
        print(f'SKIP domain {num}', flush=True)
        continue
    ap, vp = PROMPTS[num]
    if num == '01':
        st = {
          'notebook': '770b87f8-9f84-438e-b358-3b64d64dbfa0',
          'title': 'KCSA 01 云原生安全基础 · 分域视频音频 20261217',
          'audio_task': '7b487aba-8612-4fb0-8d44-634862f4658d',
          'video_task': '5c012a2b-ece5-4ff6-84cb-ed71dbd302a1',
        }
    else:
        title = f"KCSA {num} {m['zh']} · 分域视频音频 20261217"
        c = run(['create', title, '--json'])
        if not c: continue
        nb = c['notebook']['id']
        print(f'[{num}] created notebook {nb}', flush=True)
        a = run(['source', 'add', m['file'], '-n', nb, '--json'])
        if not a: continue
        # 等待 source ready
        run(['source', 'wait', a['source']['id'], '-n', nb, '--json'])
        au = run(['generate', 'audio', ap, '--format', 'deep-dive', '--length', 'long',
                  '--language', 'zh_Hans', '-n', nb, '--json'])
        vi = run(['generate', 'video', vp, '--format', 'explainer', '--style', 'classic',
                  '--language', 'zh_Hans', '-n', nb, '--json'])
        st = {
          'notebook': nb, 'title': title,
          'audio_task': (au or {}).get('task_id'),
          'video_task': (vi or {}).get('task_id'),
        }
    st['zh'] = m['zh']
    st['file'] = m['file']
    state[num] = st
    json.dump(state, open(STATE, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'[{num}] audio={st["audio_task"]} video={st["video_task"]}', flush=True)

json.dump(state, open(STATE, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('ALL SUBMITTED')

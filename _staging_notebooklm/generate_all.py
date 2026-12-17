# -*- coding: utf-8 -*-
"""逐域提交 KCNA 视频+音频生成，等待完成并下载。域01已手动提交，跳过生成但保留下载。"""
import json, subprocess, sys, time, re
from pathlib import Path

NB = r"C:/Users/83773/AppData/Local/Programs/Python/Python314/Scripts/notebooklm.exe"
STAGE = Path(r"D:/dive-into-kubernetes-and-cloud-native-associate-kcna-practice-exams/_staging_notebooklm")
OUT = STAGE / "output"
OUT.mkdir(exist_ok=True)
MEDIA = Path(r"D:/dive-into-kubernetes-and-cloud-native-associate-kcna-practice-exams/KCNA 视频音频")
MEDIA.mkdir(exist_ok=True)

# 每域考点提示（视频/音频共用要点）
POINTS = {
    "01": "OCI 标准、runc/containerd/CRI-O 三种容器运行时的区别、CRI 接口作用、Dockerfile 与多阶段构建、Linux cgroups 与 namespaces 隔离机制、容器安全上下文与沙箱运行时",
    "02": "Pod 与生命周期、Deployment/ReplicaSet、StatefulSet、DaemonSet、Job/CronJob、标签与选择器、命名空间、etcd、API Server、kubelet、控制器管理器、REST API 与 YAML 清单、资源配额与限制、健康检查探针、滚动更新与回滚、垃圾回收",
    "03": "节点选择与节点亲和性、HPA/VPA/CA/KEDA 自动伸缩体系、水平与垂直扩展、节点封锁与排空（cordon/drain）、kube-scheduler 调度器",
    "04": "Kubernetes Service 与服务发现、Gateway API、Ingress、NetworkPolicy、CoreDNS、Endpoints/EndpointSlice、Headless Service、CNI、Sidecar 模式、Service Mesh 与 SMI、kube-proxy、Pod 间通信、port-forward",
    "05": "PV 与 PVC 持久卷、CSI 容器存储接口、Ceph 统一存储、Rook 存储编排、临时存储（Ephemeral Storage）",
    "06": "Pod Security Admission 与 PSS、Secret 敏感信息管理、RBAC、OIDC 身份认证、ServiceAccount、OPA 策略、4C 安全框架、Falco 运行时安全、Kubescape 态势评估、SBOM、cert-manager",
    "07": "ConfigMap、kubectl 基础巡检命令（get/describe/apply/logs/exec/explain/port-forward）、集群规模上限、Annotations、Metrics Server",
    "08": "Argo CD 与 ApplicationSet、Helm 包管理、GitOps 与 Flux、SRE、CI/CD 流水线与 Jenkins、Argo Workflows、蓝绿部署与金丝雀发布、IaC、Kustomize、持续集成",
    "09": "CNCF 与社区治理、KCD、云原生架构四大支柱、Envoy 代理、CloudEvents 规范、FinOps、语义化版本、Serverless、k3s、微服务韧性、平台工程师、社区协作与云异常检测",
    "10": "云原生可观测性三大支柱、Prometheus 与四种指标类型、Grafana、分布式追踪与 OpenTelemetry、kube-state-metrics、KubeCost 成本监控、Deployment 滚动发布监控",
}
ZH = {"01":"容器化","02":"核心概念","03":"调度","04":"K8s 网络","05":"K8s 存储","06":"K8s 安全",
      "07":"运维管理","08":"应用交付","09":"云原生生态","10":"可观测性"}

def run(args, timeout=600):
    p = subprocess.run([NB] + args, capture_output=True, text=True, encoding="utf-8", timeout=timeout)
    return (p.stdout or "").strip(), (p.stderr or "").strip(), p.returncode

def parse_json(s):
    s = re.sub(r"^Matched:.*\n", "", s)
    m = re.search(r"[\{\[].*[\}\]]", s, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except Exception:
        return None

nbs = json.loads((STAGE / "notebooks.json").read_text(encoding="utf-8"))
status = {}

for nb in nbs:
    num, nid = nb["num"], nb["id"]
    pts = POINTS[num]
    vprompt = f"中文 KCNA 教学讲解视频：{ZH[num]}。讲解 {pts}。基于题库真题逐题解析，帮助考生理解并掌握考点。"
    aprompt = f"面向 KCNA 考生的中文深度讲解播客：系统讲清{ZH[num]}，包括 {pts}。结合题库真题解释每个选项为什么对或错。"
    rec = {"num": num, "zh": ZH[num], "id": nid}

    if num != "01":
        for kind, prompt, extra in [
            ("video", vprompt, ["--format", "explainer"]),
            ("audio", aprompt, ["--format", "deep-dive"]),
        ]:
            out, err, rc = run(["generate", kind, prompt, "-n", nid,
                                "--language", "zh_Hans", "--no-wait", "--retry", "3"] + extra + ["--json"])
            data = parse_json(out)
            tid = (data or {}).get("task_id")
            rec[f"{kind}_task"] = tid
            print(f"[{num}] {kind} submit -> {tid or ('ERR '+out[:120])}", flush=True)
    else:
        rec["video_task"] = "7b6cdad4-70f6-4efd-ad50-f8d159760ef8"
        rec["audio_task"] = "7bc30d0e-49a0-4c69-abfd-d9ac1c129624"
        print(f"[{num}] reuse existing tasks", flush=True)

    # 等待两个产物完成（用 artifact list 轮询，最多 ~12 分钟）
    for kind in ("video", "audio"):
        deadline = time.time() + 720
        while time.time() < deadline:
            out, err, rc = run(["artifact", "list", "-n", nid, "--json"])
            data = parse_json(out)
            arts = data if isinstance(data, list) else (data or {}).get("artifacts", [])
            target = None
            for a in arts:
                t = (a.get("type_id") or "").lower()
                if t == kind:
                    target = a; break
            if target and str(target.get("status", "")).lower() in ("completed", "complete", "ready"):
                rec[f"{kind}_artifact"] = target.get("id")
                rec[f"{kind}_title"] = target.get("title")
                print(f"[{num}] {kind} DONE id={target.get('id')}", flush=True)
                break
            time.sleep(15)
        else:
            rec[f"{kind}_artifact"] = None
            print(f"[{num}] {kind} timeout/not-done", flush=True)

    # 下载已完成的产物到独立目录
    d = MEDIA / f"{num}-{ZH[num]}"
    d.mkdir(exist_ok=True)
    for kind, ext in [("video", "mp4"), ("audio", "m4a")]:
        if not rec.get(f"{kind}_artifact"):
            continue
        out, err, rc = run(["download", kind, str(d / f"KCNA-{num}-{ZH[num]}.{ext}"),
                            "-n", nid, "-a", rec[f"{kind}_artifact"], "--force", "--json"], timeout=600)
        print(f"[{num}] {kind} download rc={rc} :: {out[:100] or err[:100]}", flush=True)

    status[num] = rec
    (STAGE / "gen_status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8")

print("ALL DONE")

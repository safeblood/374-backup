# -*- coding: utf-8 -*-
"""把 termy data.json 里的 CL260 预设整组替换为 EX374 预设。幂等。"""
import json
import shutil
from pathlib import Path

DATA = Path(r"D:\C_Moved\Users\83773\Standard\Downloads\Compressed\闲鱼在售-个人RHCA笔记-20261007\374\.obsidian\plugins\termy\data.json")
F0 = "root@172.25.254.250"
VMS = ["bastion", "git", "workstation", "hub", "controller",
       "servera", "serverb", "serverc", "serverf"]


def preset(pid, name, cmd, note="", icon="server", title=None):
    return {
        "id": f"preset-ex374-{pid}",
        "name": f"EX374 · {name}",
        "icon": icon,
        "actions": [{
            "id": f"action-ex374-{pid}",
            "type": "terminal-command",
            "value": cmd,
            "enabled": True,
            "note": note,
        }],
        "terminalTitle": title or f"EX374 · {name}",
        "showInStatusBar": True,
        "showInCommandPalette": True,
        "autoOpenTerminal": True,
        "runInNewTerminal": True,
    }


boot = "; ".join(f"rht-vmctl -y start {v}" for v in VMS)
stop = "; ".join(f"rht-vmctl -y stop {v}" for v in reversed(VMS))

new_presets = [
    preset("boot", "起机", f'ssh {F0} "{boot}; echo === 9 台已按顺序发起启动 ==="',
           note="会提示输入 foundation root 密码"),
    preset("shutdown", "关机", f'ssh {F0} "{stop}; echo === 全部关机 ==="',
           note="正常关机，不清答案；会提示输入 foundation root 密码"),
    preset("f0", "f0", f"ssh {F0}", note="foundation 宿主；会提示输入 root 密码"),
]
for vm in VMS:
    new_presets.append(
        preset(vm, vm, f'ssh -t {F0} "ssh -o StrictHostKeyChecking=no student@{vm}"',
               note="经 foundation 免密跳到 student@%s" % vm))
new_presets.append(
    preset("web-tunnel", "网页隧道",
           f"ssh -N -L 18443:172.25.250.5:443 -L 18444:172.25.250.6:443 -L 18445:172.25.250.7:443 {F0}",
           note="保持此终端开着；GitLab https://git.lab.example.com:18443 · Hub https://hub.lab.example.com:18444 · Controller https://controller.lab.example.com:18445（hosts 已映射 127.0.0.1）",
           icon="globe", title="EX374 · 网页隧道（保持开启）"))

data = json.loads(DATA.read_text(encoding="utf-8"))


def find_presets(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, list) and v and all(isinstance(i, dict) and "id" in i for i in v):
                if any(str(i.get("id", "")).startswith("preset-cl260") for i in v):
                    return v
            r = find_presets(v)
            if r is not None:
                return r
    elif isinstance(obj, list):
        for item in obj:
            r = find_presets(item)
            if r is not None:
                return r
    return None


presets = find_presets(data)
if presets is None:
    raise SystemExit("no preset list containing cl260 found")

kept = [p for p in presets if not str(p.get("id", "")).startswith("preset-cl260")]
removed = len(presets) - len(kept)
already = any(str(p.get("id", "")).startswith("preset-ex374") for p in presets)
if already:
    kept = [p for p in kept if not str(p.get("id", "")).startswith("preset-ex374")]
presets[:] = kept + new_presets

shutil.copy2(DATA, DATA.with_suffix(".json.bak-cl260"))
DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"removed cl260 presets: {removed}; added ex374 presets: {len(new_presets)}; total: {len(presets)}")

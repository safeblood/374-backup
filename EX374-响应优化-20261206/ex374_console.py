# -*- coding: utf-8 -*-
"""EX374 实验环境控制台 (PyQt6)

按钮式启动/预热/挂起，右侧实时显示 vmrun 与 foundation 上的命令回显。
不做任何 reset/restore，不修改快照，密码只在运行时读入进程环境。
"""
import os
import queue
import re
import ssl
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path

from PyQt6.QtCore import Qt, QThread, QTimer, pyqtSignal
from PyQt6.QtGui import QColor, QFont, QPalette
from PyQt6.QtWidgets import (
    QApplication, QCheckBox, QGridLayout, QLabel, QMainWindow,
    QMessageBox, QPlainTextEdit, QPushButton, QVBoxLayout, QWidget,
)

ROOT = Path(__file__).resolve().parent
RESET_SCRIPT = ROOT.parent / "reset-vm.sh"
ASKPASS = ROOT / "foundation-askpass.cmd"
VMRUN = r"C:\Program Files\VMware\VMware Workstation\vmrun.exe"
VMX = r"D:\虚拟机\do374\foundation.vmx"
FOUNDATION = "root@172.25.254.250"

ALL_VMS = ["bastion", "git", "workstation", "hub", "controller",
           "servera", "serverb", "serverc", "serverf"]
PROFILES = {
    "Tasks1To6":   {"label": "第 1-6 题",   "keep": ["bastion", "git", "workstation", "hub", "servera", "serverb", "serverc"], "web": ["GitLab", "Hub"]},
    "Tasks7To10":  {"label": "第 7-10 题",  "keep": ["bastion", "git", "workstation", "hub"], "web": ["GitLab", "Hub"]},
    "Tasks11To13": {"label": "第 11-13 题", "keep": ["bastion", "git", "workstation", "hub", "servera", "serverb", "serverc", "serverf"], "web": ["GitLab", "Hub"]},
    "Tasks14To17": {"label": "第 14-17 题", "keep": list(ALL_VMS), "web": ["GitLab", "Hub", "Controller"]},
    "Current":     {"label": "当前环境",     "keep": None, "web": ["GitLab", "Hub", "Controller"]},
}
WEB_URLS = {
    "GitLab": "https://git.lab.example.com:18443",
    "Hub": "https://hub.lab.example.com:18444",
    "Controller": "https://controller.lab.example.com:18445",
}
SSH_OPTS = ["-o", "StrictHostKeyChecking=no", "-o", "LogLevel=ERROR", "-o", "ConnectTimeout=8"]
_SSL_CTX = ssl.create_default_context()
_SSL_CTX.check_hostname = False
_SSL_CTX.verify_mode = ssl.CERT_NONE


def load_env():
    content = RESET_SCRIPT.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"sshpass -p\s+(\S+)", content)
    if not m:
        raise RuntimeError("无法从 reset-vm.sh 读取 foundation 凭据")
    env = dict(os.environ)
    env["EX374_FOUNDATION_PASS"] = m.group(1)
    env["SSH_ASKPASS"] = str(ASKPASS)
    env["SSH_ASKPASS_REQUIRE"] = "force"
    env["DISPLAY"] = "localhost:0"
    env.pop("NO_PROXY", None)
    env.pop("no_proxy", None)
    return env


def http_status(url, timeout=8):
    try:
        with _open(url, timeout) as resp:
            return resp.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def _open(url, timeout):
    ctx = _SSL_CTX
    https = urllib.request.HTTPSHandler(context=ctx)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), https)
    return opener.open(url, timeout=timeout)


class Worker(QThread):
    line = pyqtSignal(str)
    done = pyqtSignal(str)
    failed = pyqtSignal(str)
    service = pyqtSignal(str, bool)  # name, ready

    def __init__(self, action, open_browser=True):
        super().__init__()
        self.action = action          # ("start", profile) | ("warm",) | ("suspend",)
        self.open_browser = open_browser
        self.env = None
        self.proc = None
        self._cancel = False

    # ---------- 基础执行 ----------
    def say(self, text):
        self.line.emit(text)

    def _kill_proc(self):
        """整树强杀当前子进程（ssh/vmrun 可能带子进程，terminate 只杀直接子进程）。"""
        proc = self.proc
        if not proc:
            return
        try:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                           capture_output=True,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        except Exception:
            try:
                proc.kill()
            except Exception:
                pass

    def run_cmd(self, args, echo=None, timeout=None):
        """流式执行命令。输出由读线程推入队列，主循环每 0.5s 检查取消/超时，
        因此即使子进程无声挂死（无任何输出）也能按时超时或被取消。"""
        if echo:
            self.say(echo)
        try:
            self.proc = subprocess.Popen(
                args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                env=self.env, text=True, encoding="utf-8", errors="replace",
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        except FileNotFoundError as e:
            self.say(f"!! 命令不存在: {e}")
            return 127
        q = queue.Queue()

        def _reader(stream):
            try:
                for out_line in stream:
                    q.put(out_line)
            finally:
                q.put(None)  # EOF 标记

        reader = threading.Thread(target=_reader, args=(self.proc.stdout,), daemon=True)
        reader.start()
        deadline = time.time() + timeout if timeout else None
        try:
            while True:
                if self._cancel:
                    self.say("!! 已取消，正在终止子进程 ...")
                    self._kill_proc()
                    return 130
                if deadline and time.time() > deadline:
                    self.say(f"!! 命令超时（{timeout} 秒无结果），已强制终止")
                    self._kill_proc()
                    return 124
                try:
                    item = q.get(timeout=0.5)
                except queue.Empty:
                    continue
                if item is None:  # EOF：进程输出流已关闭
                    break
                self.say(item.rstrip("\n"))
            return self.proc.wait()
        finally:
            self.proc = None

    def capture(self, args, timeout=20):
        try:
            r = subprocess.run(args, capture_output=True, env=self.env, timeout=timeout,
                               text=True, encoding="utf-8", errors="replace",
                               creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            return r.returncode, (r.stdout or "") + (r.stderr or "")
        except Exception as e:
            return 1, str(e)

    def ssh_foundation(self, remote_cmd, echo=None, timeout=60):
        return self.run_cmd(["ssh", *SSH_OPTS, FOUNDATION, remote_cmd], echo=echo, timeout=timeout)

    def foundation_ok(self):
        rc, _ = self.capture(["ssh", *SSH_OPTS, FOUNDATION, "true"], timeout=15)
        return rc == 0

    def nested_ok(self, vm):
        rc, _ = self.capture(["ssh", *SSH_OPTS, FOUNDATION,
                              f"ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=5 student@{vm} true"],
                             timeout=25)
        return rc == 0

    def domstate(self, vm):
        rc, out = self.capture(["ssh", *SSH_OPTS, FOUNDATION, f"virsh domstate {vm}"], timeout=25)
        return out.strip().splitlines()[0] if out.strip() else "unknown"

    # ---------- 流程 ----------
    def ensure_foundation(self):
        self.say("$ vmrun list")
        rc, out = self.capture([VMRUN, "list"])
        for ln in out.strip().splitlines():
            self.say(ln)
        if VMX.lower() in out.lower():
            self.say("foundation 已在运行，无需启动。")
        else:
            self.say("启动/恢复 foundation（挂起恢复约 2-6 分钟，冷启动约 10 分钟）...")
            rc = self.run_cmd([VMRUN, "start", VMX, "nogui"], echo=f'$ vmrun start "{VMX}" nogui', timeout=900)
            if rc != 0:
                raise RuntimeError("vmrun start 失败")
        self.say("等待 foundation SSH ...")
        deadline = time.time() + 720
        n = 0
        while time.time() < deadline:
            if self._cancel:
                raise RuntimeError("已取消")
            if self.foundation_ok():
                self.say("foundation SSH is ready.")
                self.service.emit("foundation", True)
                return
            n += 1
            if n % 6 == 1:
                self.say(f"  ... 等待中（已 {n * 10} 秒）")
            time.sleep(10)
        raise RuntimeError("foundation SSH 12 分钟内未就绪")

    def converge(self, profile):
        keep = PROFILES[profile]["keep"]
        if keep is None:
            self.say("当前环境：不改变嵌套 VM。")
            return
        stop_list = [v for v in ALL_VMS if v not in keep]
        self.say(f"题组收敛：保留 [{', '.join(keep)}]")
        for vm in stop_list:
            state = self.domstate(vm)
            if state == "running":
                rc = self.ssh_foundation(f"rht-vmctl -y stop {vm}", echo=f"# rht-vmctl -y stop {vm}", timeout=300)
                if rc != 0:
                    self.say(f"!! 停止 {vm} 返回 {rc}，继续")
            else:
                self.say(f"# {vm} 已是 {state}，跳过停止")
        for vm in keep:
            state = self.domstate(vm)
            if state != "running":
                rc = self.ssh_foundation(f"rht-vmctl -y start {vm}", echo=f"# rht-vmctl -y start {vm}", timeout=300)
                if rc != 0:
                    raise RuntimeError(f"启动 {vm} 失败")
            else:
                self.say(f"# {vm} 已在运行，跳过启动")
        self.ssh_foundation("virsh list --name", echo="# virsh list --name")

    def wait_nested(self, profile):
        keep = PROFILES[profile]["keep"] or []
        targets = [v for v in keep if v == "workstation" or v.startswith("server")]
        for vm in targets:
            self.say(f"等待 {vm} SSH ...")
            deadline = time.time() + 600
            while time.time() < deadline:
                if self._cancel:
                    raise RuntimeError("已取消")
                if self.nested_ok(vm):
                    self.say(f"{vm} SSH is ready.")
                    break
                time.sleep(5)
            else:
                raise RuntimeError(f"{vm} SSH 10 分钟内未就绪")

    def warm_web(self, names):
        for name in names:
            url = WEB_URLS[name]
            self.say(f"等待 {name} ({url}) ...")
            deadline = time.time() + 720
            n = 0
            while time.time() < deadline:
                if self._cancel:
                    raise RuntimeError("已取消")
                code = http_status(url)
                if code in (200, 301, 302):
                    self.say(f"{name} is ready (HTTP {code}).")
                    self.service.emit(name, True)
                    break
                n += 1
                if n % 6 == 1:
                    self.say(f"  ... HTTP {code or 'timeout'}，继续等待")
                time.sleep(5)
            else:
                raise RuntimeError(f"{name} 12 分钟内未就绪")
            if self.open_browser:
                webbrowser.open(url)

    def do_suspend(self):
        rc = self.run_cmd([VMRUN, "suspend", VMX], echo=f'$ vmrun suspend "{VMX}"', timeout=900)
        if rc != 0:
            raise RuntimeError("挂起失败")
        for name in ["foundation", *WEB_URLS]:
            self.service.emit(name, False)
        self.say("已挂起，宿主资源已释放。")

    def run(self):
        try:
            self.env = load_env()
            kind = self.action[0]
            if kind == "suspend":
                self.do_suspend()
                self.done.emit("挂起完成")
                return
            if kind == "warm":
                self.ensure_foundation()
                self.warm_web(PROFILES["Current"]["web"])
                self.done.emit("网页预热完成")
                return
            profile = self.action[1]
            self.say(f"=== 启动题组：{PROFILES[profile]['label']} ===")
            self.ensure_foundation()
            self.converge(profile)
            self.wait_nested(profile)
            self.warm_web(PROFILES[profile]["web"])
            self.say("干净基线和既有快照未改变。")
            self.done.emit(f"{PROFILES[profile]['label']} 就绪")
        except Exception as e:
            self.failed.emit(str(e))


class StatusProbe(QThread):
    result = pyqtSignal(str, bool)

    def __init__(self, env):
        super().__init__()
        self.env = env

    def run(self):
        try:
            r = subprocess.run(["ssh", *SSH_OPTS, FOUNDATION, "true"],
                               capture_output=True, env=self.env, timeout=15,
                               creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            f_ok = r.returncode == 0
        except Exception:
            f_ok = False
        self.result.emit("foundation", f_ok)
        for name, url in WEB_URLS.items():
            code = http_status(url, timeout=6) if f_ok else 0
            self.result.emit(name, code in (200, 301, 302))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("EX374 实验环境控制台")
        self.resize(1000, 620)
        self.worker = None
        self.probe = None
        self.buttons = []

        central = QWidget()
        self.setCentralWidget(central)
        grid = QGridLayout(central)

        left = QVBoxLayout()
        self.status_labels = {}
        for key in ["foundation", "GitLab", "Hub", "Controller"]:
            lbl = QLabel(f"● {key}: 未知")
            lbl.setStyleSheet("color: gray; font-weight: bold;")
            self.status_labels[key] = lbl
            left.addWidget(lbl)
        left.addSpacing(12)
        for profile, cfg in PROFILES.items():
            if profile == "Current":
                continue
            btn = QPushButton(f"启动 {cfg['label']}")
            btn.clicked.connect(lambda _, p=profile: self.start_action(("start", p)))
            left.addWidget(btn)
            self.buttons.append(btn)
        btn_warm = QPushButton("只预热网页（不动 VM）")
        btn_warm.clicked.connect(lambda: self.start_action(("warm",)))
        left.addWidget(btn_warm)
        self.buttons.append(btn_warm)
        btn_susp = QPushButton("挂起整个环境")
        btn_susp.clicked.connect(self.confirm_suspend)
        left.addWidget(btn_susp)
        self.buttons.append(btn_susp)
        self.chk_browser = QCheckBox("就绪后打开浏览器")
        self.chk_browser.setChecked(True)
        left.addWidget(self.chk_browser)
        self.btn_cancel = QPushButton("取消当前任务")
        self.btn_cancel.setEnabled(False)
        self.btn_cancel.clicked.connect(self.cancel_action)
        left.addWidget(self.btn_cancel)
        left.addStretch(1)
        grid.addLayout(left, 0, 0)

        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)
        font = QFont("Consolas")
        font.setStyleHint(QFont.StyleHint.Monospace)
        self.log.setFont(font)
        pal = self.log.palette()
        pal.setColor(QPalette.ColorRole.Base, QColor(24, 24, 24))
        pal.setColor(QPalette.ColorRole.Text, QColor(220, 220, 220))
        self.log.setPalette(pal)
        grid.addWidget(self.log, 0, 1)
        grid.setColumnStretch(1, 1)

        self.append("EX374 控制台就绪。密码只在运行时读入内存，不写日志。")
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.probe_status)
        self.timer.start(15000)
        QTimer.singleShot(500, self.probe_status)

    def append(self, text):
        self.log.appendPlainText(text)

    def set_busy(self, busy):
        for b in self.buttons:
            b.setEnabled(not busy)
        self.btn_cancel.setEnabled(busy)

    def start_action(self, action):
        if self.worker and self.worker.isRunning():
            return
        try:
            env = load_env()
        except Exception as e:
            QMessageBox.critical(self, "凭据错误", str(e))
            return
        self.append("")
        self.worker = Worker(action, open_browser=self.chk_browser.isChecked())
        self.worker.line.connect(self.append)
        self.worker.service.connect(self.set_service)
        self.worker.done.connect(lambda msg: self.finish(f"√ {msg}"))
        self.worker.failed.connect(lambda msg: self.finish(f"× 失败：{msg}"))
        self.set_busy(True)
        self.worker.start()

    def finish(self, msg):
        self.append(msg)
        self.set_busy(False)
        self.probe_status()

    def cancel_action(self):
        if self.worker:
            self.worker._cancel = True  # worker 主循环 0.5s 内响应并整树终止子进程
            self.append("!! 正在取消 ...")

    def confirm_suspend(self):
        if QMessageBox.question(self, "确认", "挂起整套环境并释放宿主资源？") == QMessageBox.StandardButton.Yes:
            self.start_action(("suspend",))

    def set_service(self, name, ready):
        lbl = self.status_labels.get(name)
        if lbl:
            lbl.setText(f"● {name}: {'就绪' if ready else '未就绪'}")
            lbl.setStyleSheet(f"color: {'#2da44e' if ready else 'gray'}; font-weight: bold;")

    def probe_status(self):
        if self.probe and self.probe.isRunning():
            return
        if self.worker and self.worker.isRunning():
            return
        try:
            env = load_env()
        except Exception:
            return
        self.probe = StatusProbe(env)
        self.probe.result.connect(self.set_service)
        self.probe.start()


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--cli":
        env = load_env()
        os.environ.update(env)
        action = sys.argv[2]
        if action == "warm":
            act = ("warm",)
        elif action == "suspend":
            act = ("suspend",)
        else:
            act = ("start", action)
        w = Worker(act, open_browser=False)
        w.line.connect(print)
        w.service.connect(lambda n, r: print(f"[status] {n}={r}"))
        code = {"rc": 1}
        w.done.connect(lambda m: (print("OK:", m), code.update(rc=0)))
        w.failed.connect(lambda m: (print("FAIL:", m), code.update(rc=1)))
        w.run()  # 同步执行，便于命令行自测
        return code["rc"]
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())

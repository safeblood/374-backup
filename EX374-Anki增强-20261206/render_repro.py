# -*- coding: utf-8 -*-
"""本地复现 BMA 渲染：题03卡 Back 模板 + 字段值，Playwright 加载真实插件 JS/CSS。"""
import functools
import http.server
import json
import shutil
import threading
import urllib.request
from pathlib import Path

AC = "http://127.0.0.1:8765"
DIST = Path(r"C:\Users\83773\AppData\Roaming\Anki2\addons21\2100166052\dist")
WORK = Path("render_lab")
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def ac(action, **params):
    req = urllib.request.Request(
        AC,
        data=json.dumps({"action": action, "version": 6, "params": params}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with opener.open(req, timeout=30) as r:
        out = json.loads(r.read().decode("utf-8"))
    if out.get("error"):
        raise RuntimeError(out["error"])
    return out["result"]


note = ac("notesInfo", notes=[1796541675917])[0]  # 题14 copy file project 卡（带截图块）
f = note["fields"]
tpl_back = Path("tpl_Back.html").read_text(encoding="utf-8")
tpl_front = Path("tpl_Front.html").read_text(encoding="utf-8")


def fill(tpl):
    return (tpl.replace("{{Front}}", f["Front"]["value"])
               .replace("{{Back}}", f["Back"]["value"])
               .replace("{{Extra}}", f["Extra"]["value"])
               .replace("{{Tags}}", " ".join(note["tags"]))
               .replace("{{Difficulty}}", ""))


# Anki 在 Back 模板无 {{FrontSide}} 时自动前置问题面
html = fill(tpl_front) + '<hr id="answer">' + fill(tpl_back)

if WORK.exists():
    shutil.rmtree(WORK)
(WORK / "_addons/2100166052/dist").mkdir(parents=True)
for p in DIST.glob("*"):
    if p.is_file():
        shutil.copy2(p, WORK / "_addons/2100166052/dist" / p.name)
(WORK / "card.html").write_text(html, encoding="utf-8")

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(WORK))
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 18923), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()

from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page()
    errors = []
    page.on("console", lambda m: errors.append(f"{m.type}: {m.text[:200]}") if m.type in ("error", "warning") else None)
    page.goto("http://127.0.0.1:18923/card.html")
    page.wait_for_timeout(4000)
    info = page.evaluate("""() => {
      const out = {extras: [], anchors: [], bmaReview: document.body.className};
      document.querySelectorAll('a').forEach(a => out.anchors.push({href: a.getAttribute('href'), text: a.textContent.slice(0,50), visible: !!(a.offsetWidth||a.offsetHeight)}));
      // 找所有含 EXTRA 标签的区块
      document.querySelectorAll('*').forEach(el => {
        if (el.children.length===0 && el.textContent.trim()==='EXTRA') {
          const box = el.nextElementSibling;
          out.extras.push({labelParent: el.parentElement?.id || el.parentElement?.className?.toString().slice(0,60),
                           boxHtml: box ? box.innerHTML.slice(0,300) : null,
                           boxVisible: box ? !!(box.offsetWidth||box.offsetHeight) : null});
        }
      });
      const orig = document.getElementById('extra-card-basic');
      out.origExtra = orig ? {display: getComputedStyle(orig).display, html: orig.innerHTML.slice(0,200)} : null;
      return out;
    }""")
    page.screenshot(path="render_lab.png", full_page=True)
    browser.close()
srv.shutdown()
Path("render_lab_result.json").write_text(json.dumps({"info": info, "console": errors[:20]}, ensure_ascii=False, indent=1), encoding="utf-8")
print("done")

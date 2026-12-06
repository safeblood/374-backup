# -*- coding: utf-8 -*-
"""试验：把题09卡(1796542464857) Extra 的 markdown 链接换成原生 HTML 锚点，测试渲染器是否放行 obsidian://。"""
import json
import urllib.request

AC = "http://127.0.0.1:8765"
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


NOTE = 1796542464857
URL = "obsidian://open?vault=374&file=02-%E8%80%83%E9%A2%98%E8%A7%A3%E6%B3%95/ex374-%E8%80%83%E5%9C%BA%E5%AE%9E%E5%BD%95/09-%E6%9E%84%E5%BB%BA%E8%87%AA%E5%AE%9A%E4%B9%89%E6%89%A7%E8%A1%8C%E7%8E%AF%E5%A2%831"
LABEL = "02-考题解法/ex374-考场实录/09-构建自定义执行环境1"

cur = ac("notesInfo", notes=[NOTE])[0]["fields"]["Extra"]["value"]
html_link = f'来源：<a href="{URL}"><code>{LABEL}</code></a>。'
# 替换整段 来源 行（从“来源：”到本行结束）
import re
new = re.sub(r"来源：[^\n]*", html_link, cur, count=1)
ac("updateNoteFields", note={"id": NOTE, "fields": {"Extra": new}})
print("updated; new extra first line:")
print(new.splitlines()[0])

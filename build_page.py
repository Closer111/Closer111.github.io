# -*- coding: utf-8 -*-
import urllib.request
import markdown

SRC = "https://dpaste.org/LOcB5/raw"
req = urllib.request.Request(SRC, headers={"User-Agent": "Mozilla/5.0"})
md_text = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
body = markdown.markdown(md_text, extensions=["tables", "fenced_code", "toc"])
html_doc = '''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Home Assistant 全屋通知逻辑整改 · 完整评审包</title>
<style>
:root{color-scheme:dark}
body{margin:0;background:#0b1016;color:#dce5ee;font:15px/1.68 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",system-ui,sans-serif}
.container{max-width:1080px;margin:0 auto;padding:28px 22px 80px}
h1{font-size:28px;line-height:1.35;color:#fff;border-bottom:1px solid #2b3b4f;padding-bottom:12px}
h2{font-size:22px;color:#fff;border-bottom:1px solid #263241;padding-bottom:8px;margin-top:34px}
h3{font-size:18px;color:#c7e0ff;margin-top:26px}
h4{font-size:16px;color:#c7e0ff}
a{color:#8fc2ff;text-decoration:none}a:hover{text-decoration:underline}
blockquote{margin:14px 0;padding:12px 16px;border-left:3px solid #4f8cff;background:#111c2a;color:#b8c7d8;border-radius:0 10px 10px 0}
code{background:#1b2735;color:#ffd38a;padding:1px 5px;border-radius:4px;font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.9em;word-break:break-word}
pre{background:#0a1119;border:1px solid #263241;border-radius:10px;padding:14px;overflow:auto;max-height:760px;font:12.5px/1.55 ui-monospace,SFMono-Regular,Consolas,monospace;color:#cfdae7}
pre code{background:none;color:inherit;padding:0;white-space:pre-wrap;word-break:break-word}
table{width:100%;border-collapse:collapse;margin:14px 0;font-size:14px;display:block;overflow-x:auto}
th,td{border:1px solid #263241;padding:8px 10px;vertical-align:top;text-align:left}
th{background:#152130;color:#fff}
tr:nth-child(even) td{background:#0f1822}
ul,ol{padding-left:24px}
li{margin:5px 0}
hr{border:0;border-top:1px solid #263241;margin:36px 0}
.note{background:#132236;border:1px solid #31547c;border-radius:10px;padding:14px 16px;margin:14px 0;color:#cfe3ff}
</style></head><body><div class="container">
<div class="note"><strong>完整评审包（单页）</strong>：包含评审总览、全量通知清单、脚本变量推送补充清单、27 个自动化语义变更、完整整改后文件快照、关键 diff。无需登录，可直接把本页链接发给 DeepSeek / ChatGPT。</div>
''' + body + '''
</div></body></html>'''
open("index.html", "w", encoding="utf-8").write(html_doc)
print("wrote index.html", len(html_doc))

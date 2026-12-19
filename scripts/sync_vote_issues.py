#!/usr/bin/env python3
"""Update all [Vote] GitHub Issues with clean, unescaped Markdown bodies."""
import json
import os
import subprocess

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "SuiYueMengHen/latex-templates-hub"
cat_path = os.path.join(BASE, "catalog", "templates.json")
data = json.load(open(cat_path, encoding="utf-8"))

for tpl in data["templates"]:
    num = tpl.get("vote_issue_number")
    if not num:
        continue
    body = (
        f"喜欢 **{tpl['name_zh']}**（{tpl['name_en']}）吗？"
        f"请在本 Issue **首楼点击 👍 Reaction** 为它投票！\n\n"
        f"GitHub Pages 站点会通过 GitHub API 实时同步本 Issue 的 👍 数量并更新「🔥 投票榜」。\n\n"
        f"- 📖 [使用与 AI 编译指南 (`README.md`)]({tpl['readme_url']})\n"
        f"- 🖼️ [各模块截图与特点 (`README_SHOWCASE.md`)]({tpl['showcase_url']})\n"
        f"- 🌐 [在线可视化浏览与排行榜]({data['pages_url']})\n"
        f"- ⚙️ 编译引擎：`{tpl['engine']}` · 协议：`{tpl['license']}`\n"
    )
    p = subprocess.run(
        ["gh", "issue", "edit", str(num), "--repo", REPO, "--body", body],
        capture_output=True,
        text=True,
    )
    status = "OK" if p.returncode == 0 else f"FAIL: {p.stderr.strip()}"
    print(f"#{num:02d} {tpl['id']:36s} {status}")

#!/usr/bin/env python3
"""Ensure every template in catalog/templates.json has a clean, zero-emoji GitHub voting issue."""
import json
import os
import subprocess

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "SuiYueMengHen/latex-templates-hub"
cat_path = os.path.join(BASE, "catalog", "templates.json")
data = json.load(open(cat_path, encoding="utf-8"))

for tpl in data["templates"]:
    title = f"[Vote] {tpl['id']} — {tpl['name_zh']}"
    source_line = (
        "Original local template"
        if tpl["origin"] == "original"
        else f"[{tpl['upstream_url']}]({tpl['upstream_url']})"
    )
    body = (
        f"Upvote **{tpl['name_zh']}** ({tpl['name_en']}) by adding a `+1` reaction to the top post of this issue.\n\n"
        f"Vote counts are synced live to the GitHub Pages leaderboard.\n\n"
        f"- Build & AI Guide: [`README.md`]({tpl['readme_url']})\n"
        f"- Module Screenshots: [`README_SHOWCASE.md`]({tpl['showcase_url']})\n"
        f"- Gallery & Leaderboard: {data['pages_url']}\n"
        f"- Engine / License: `{tpl['engine']}` / `{tpl['license']}`\n"
        f"- Upstream Source: {source_line}\n"
    )
    num = tpl.get("vote_issue_number")
    if num:
        p = subprocess.run(
            ["gh", "issue", "edit", str(num), "--repo", REPO, "--title", title, "--body", body],
            capture_output=True, text=True,
        )
        print(f"EDIT #{num:02d} {tpl['id']:34s} {'OK' if p.returncode == 0 else 'FAIL'}", flush=True)
    else:
        p = subprocess.run(
            ["gh", "issue", "create", "--repo", REPO, "--title", title, "--body", body, "--label", "template-vote"],
            capture_output=True, text=True,
        )
        if p.returncode == 0:
            url = p.stdout.strip().splitlines()[-1]
            new_num = int(url.rstrip("/").split("/")[-1])
            tpl["vote_issue_number"] = new_num
            print(f"NEW  #{new_num:02d} {tpl['id']:34s} OK", flush=True)
        else:
            print(f"FAIL {tpl['id']}: {p.stderr.strip()}", flush=True)

with open(cat_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
with open(os.path.join(BASE, "docs", "data", "templates.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print("Done syncing all 39 voting issues.")

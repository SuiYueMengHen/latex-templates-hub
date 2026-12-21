#!/usr/bin/env python3
"""Read TeX Index locally or from Pages. Never execute template code."""
import argparse
import json
from pathlib import Path
import shutil
import ssl
import sys
import urllib.request

SITE = "https://suiyuemenghen.github.io/latex-templates-hub/"


def tls_context():
    context = ssl.create_default_context()
    # Some macOS Python distributions have no configured CA bundle.
    if (sys.platform == "darwin" and not context.get_ca_certs()
            and Path("/etc/ssl/cert.pem").is_file()):
        context.load_verify_locations(cafile="/etc/ssl/cert.pem")
    return context


def load(root):
    if root:
        return json.loads((root / "docs/data/entries.json").read_text(encoding="utf-8"))
    with urllib.request.urlopen(SITE + "data/entries.json", timeout=18, context=tls_context()) as r:
        return json.load(r)


def copy_template(root, item, target):
    if not root:
        raise ValueError("Use --root with a local clone to copy files")
    src = root / item["directory"]
    if (src.resolve() != src or root not in src.parents or src == root
            or not (src / item["entry"]).is_file() or ".." in Path(item["entry"]).parts
            or Path(item["entry"]).is_absolute()):
        raise ValueError("Invalid source directory or entry")
    dest = Path(target).expanduser().resolve()
    if dest.exists() or dest == src or src in dest.parents:
        raise ValueError("Choose a new destination outside the source template")
    paths = [src]
    if item["directory"].startswith("bundles/"):
        paths = [src / item["entry"].split("/")[0], src / "LICENSE"]
        paths.extend(p for p in [src / "packages", src / "README.md"] if p.exists())
    for p in paths:
        if p.is_symlink() or src not in (p.resolve(), *p.resolve().parents) or any(
                x.is_symlink() for x in p.rglob("*")):
            raise ValueError("Refusing symlinks or paths outside the template")
    if not (src / item["entry"]).resolve().is_relative_to(src):
        raise ValueError("Invalid entry")
    ignore = shutil.ignore_patterns(".git", ".github", ".claude", ".codex", ".agents", "GEMINI.md", "AGENTS.md", "CLAUDE.md", ".env", ".env.*", "*.aux", "*.log")
    dest.mkdir(parents=True, exist_ok=False)
    for p in paths:
        out = dest / p.relative_to(src)
        if p.is_dir():
            shutil.copytree(p, out, ignore=ignore, dirs_exist_ok=True)
        else:
            shutil.copy2(p, out)
    print(json.dumps(dict(folder=str(dest), entry=item["entry"], work_dir=item["work_dir"],
                          license=item["license"], upstream=item["upstream"]), ensure_ascii=False))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path)
    actions = cli.add_subparsers(dest="action", required=True)
    find = actions.add_parser("search")
    find.add_argument("query", nargs="?", default="")
    for arg in ("category", "engine", "license", "lang", "group"):
        find.add_argument("--"+arg)
    find.add_argument("--verified", action="store_true")
    find.add_argument("--json", action="store_true")
    find.add_argument("--limit", type=int, default=8)
    actions.add_parser("show").add_argument("id")
    cp = actions.add_parser("copy")
    cp.add_argument("id")
    cp.add_argument("target")
    a = cli.parse_args()
    here = Path(__file__).resolve()
    root = a.root.resolve() if a.root else next((p for p in here.parents
            if (p / "docs/data/entries.json").is_file() and (p / "catalog/templates.json").is_file()), None)
    items = load(root)
    if a.action != "search":
        row = next((x for x in items if x["id"] == a.id), None)
        if not row:
            cli.error("Unknown entry ID")
        if a.action == "copy":
            return copy_template(root, row, a.target)
        print(json.dumps(row, indent=2, ensure_ascii=False))
        return
    result = []
    terms = a.query.casefold().split()
    for row in items:
        if a.verified and row["status"] != "OK":
            continue
        if any(getattr(a,k) and row[k].casefold() != getattr(a,k).casefold()
               for k in ("category","engine","license","lang","group")):
            continue
        title = " ".join(row[k] for k in ("id","zh","en")).casefold()
        text = title + " " + " ".join(row[k] for k in ("keywords","engine","group","license","entry","upstream")).casefold()
        if all(word in text for word in terms):
            result.append((sum(w in title for w in terms), row["status"] == "OK", row))
    result.sort(key=lambda pair:pair[:2], reverse=True)
    rows = [x[2] for x in result[:max(0,a.limit)]]
    if a.json:
        print(json.dumps(rows, ensure_ascii=False))
    else:
        for row in rows:
            print("{id}  {zh}  {engine}  {license}  [{status}]".format(**row))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(str(exc))

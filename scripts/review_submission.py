#!/usr/bin/env python3
"""Materialize an owner's selected issue as data only. Never compile attachments."""
import argparse
import base64
import hashlib
import io
import json
from pathlib import Path
import re
import ssl
import stat
import sys
import subprocess
import unicodedata
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, HTTPSHandler, build_opener
import zipfile

REPO = "SuiYueMengHen/latex-templates-hub"
ROOT = Path(__file__).resolve().parents[1]
LIMIT = 8 * 1024 * 1024
FIELDS = {"title": 80, "author": 80, "origin": 20, "source": 300, "license": 80,
          "category": 24, "engine": 16, "entry": 160, "description": 600,
          "rights": 2, "sha256": 64, "kind": 3}
TEXT = {".tex", ".bib", ".bst", ".cls", ".sty", ".def", ".bbx", ".cbx", ".txt", ".csv", ".dat", ".md"}
ATTACHMENT = r"https://github\.com/user-attachments/files/[0-9]+/[\w.%+~-]+\.[zZ][iI][pP]"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def parse(body):
    blocks = re.findall(r'<!-- TEXINDEX1=([A-Za-z0-9+/=]+) -->', body)
    check(len(blocks) == 1, "Expected exactly one TeX Index draft")
    meta = json.loads(base64.b64decode(blocks[0], validate=True))
    check(isinstance(meta, dict), "Invalid draft")
    data = meta.pop("content", None)
    check(set(meta) == set(FIELDS), "Invalid fields")
    for k, limit in FIELDS.items():
        v = meta[k]
        check(isinstance(v, str) and len(v) <= limit and (k == "source" or v.strip()), "Invalid "+k)
        check(all((ch == "\n" and k == "description") or unicodedata.category(ch)[0] != 'C'
                  for ch in v), "Control character in "+k)
    check(meta["rights"] == "on", "No authorization declaration")
    check(meta["origin"] in {"original","adapted","third-party"}, "Invalid authorship")
    if meta["origin"] != "original" or meta["source"]:
        url = urlsplit(meta["source"])
        check(url.scheme == "https" and url.hostname and url.username is None and
              "\\" not in meta["source"] and " " not in meta["source"], "Require a public HTTPS source")
    check(meta["engine"] in {"XeLaTeX","LuaLaTeX","pdfLaTeX"}, "Invalid engine")
    check(meta["category"] in {"slides","thesis","books","papers","resumes","posters","notes",
                               "homework-exams","diagrams"}, "Invalid category")
    check(meta["entry"].lower().endswith(".tex"), "Expected a .tex entry")
    check(meta["kind"] in {"tex","zip"} and (meta["kind"] == "tex") == isinstance(data,str),
          "Invalid payload type")
    check(re.fullmatch("[0-9a-f]{64}",meta["sha256"]), "Invalid checksum")
    return meta, data


class GithubRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        url = urlsplit(newurl)
        host = url.hostname or ""
        check(url.scheme=="https" and url.username is None and url.port in (None,443)
              and (host.endswith(".githubusercontent.com") or
                   re.fullmatch(r"github-production-user-asset-[a-z0-9-]+\.s3[.-][a-z0-9.-]*amazonaws\.com",host)),
              "Non-GitHub redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def tls_context():
    context = ssl.create_default_context()
    # Some macOS Python distributions have no configured CA bundle.
    if (sys.platform == "darwin" and not context.get_ca_certs()
            and Path("/etc/ssl/cert.pem").is_file()):
        context.load_verify_locations(cafile="/etc/ssl/cert.pem")
    return context


def download(body):
    urls = re.findall(ATTACHMENT,body)
    check(len(urls)==1,"Attach exactly one .zip to the GitHub issue")
    opener = build_opener(GithubRedirects, HTTPSHandler(context=tls_context()))
    with opener.open(urls[0],timeout=30) as response:
        return response.read(LIMIT+1)


def safe_name(name):
    parts = name.split("/")
    check(0 < len(name) <= 200 and len(parts) <= 12 and all(
        p and p.strip()==p and not p.startswith((".", "-")) and not p.endswith(".")
        and not re.search(r'[\\:*?"<>|]', p)
        and all(unicodedata.category(ch)[0] != 'C' for ch in p)
        and p.casefold() not in {"agents.md","claude.md","gemini.md","skill.md","__macosx"}
        for p in parts), "Unsafe archive path")
    return unicodedata.normalize("NFC", name).casefold()


def unpack(meta, data):
    check(0 < len(data) <= LIMIT, "File too large or empty")
    check(hashlib.sha256(data).hexdigest()==meta["sha256"], "Checksum mismatch")
    files, keys = {}, set()

    def add(name, raw):
        key = safe_name(name)
        check(key not in keys, "Duplicate path")
        keys.add(key)
        ext = Path(key).suffix
        check(ext in TEXT | {".pdf",".jpg",".jpeg",".png"} or Path(key).name in
              {"license","copying","readme","notice"}, "Unsupported file type")
        if ext not in {".pdf",".jpg",".jpeg",".png"}:
            check(b"\0" not in raw, "Unexpected binary data")
            raw.decode("utf-8")
        files[name] = raw

    if meta["kind"]=="tex":
        add(meta["entry"], data)
    else:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            check(len(z.infolist()) <= 200, "Too many entries")
            remaining = 32 * 1024 * 1024
            for info in z.infolist():
                mode = stat.S_IFMT(info.external_attr >> 16)
                check(info.filename==info.orig_filename and not info.flag_bits & 1
                      and info.compress_type in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED)
                      and mode in (0,stat.S_IFDIR,stat.S_IFREG), "Encrypted file, link or special file")
                if info.is_dir():
                    safe_name(info.filename[:-1])
                    continue
                check(info.file_size<=remaining and info.file_size<=LIMIT, "Expansion limit exceeded")
                with z.open(info) as stream:
                    raw = stream.read(info.file_size+1)
                check(len(raw)==info.file_size, "Invalid size")
                remaining -= len(raw)
                add(info.filename,raw)
    check(meta["entry"] in files and files[meta["entry"]].strip(), "Missing entry")
    return files


def prepare(root, number, body):
    check(type(number) is int and number>0, "Invalid issue")
    meta, content = parse(body)
    files = unpack(meta, base64.b64decode(content,validate=True) if content else download(body))
    dest = root/"community"/f"issue-{number}"
    index = root/"docs/data/community.json"
    rows = json.loads(index.read_text(encoding="utf-8"))
    check(not any(r["issue"]==number for r in rows), "Already included")
    check(not dest.parent.is_symlink() and not index.is_symlink() and not dest.exists(), "Unsafe destination")
    dest.mkdir(parents=True,exist_ok=False)
    for name,raw in files.items():
        path = dest/"source"/name
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.open("xb") as f:
            f.write(raw)
    record = {"issue":number,**meta}
    (dest/"metadata.json").write_text(json.dumps(record,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    index.write_text(json.dumps([record]+rows,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Issue {number} staged for human review ({len(files)} files). No code executed.")


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("issue",type=int)
    args=cli.parse_args()
    check(args.issue>0,"Positive issue number required")
    item=json.loads(subprocess.check_output(["gh","api",f"repos/{REPO}/issues/{args.issue}"]))
    check("pull_request" not in item and item["state"]=="open" and item["number"]==args.issue,
          "Expected an open submission issue")
    prepare(ROOT,args.issue,item["body"])

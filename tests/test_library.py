import base64
import hashlib
import io
import json
from pathlib import Path
import stat
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile, ZipInfo

from scripts import library
from scripts import review_submission as review

ROOT = library.ROOT


def draft(content, kind="tex", **change):
    meta = dict(title="Demo", author="Example", origin="original", source="",
                license="MIT", category="slides", engine="XeLaTeX", entry="main.tex",
                description="Demo", rights="on", sha256=hashlib.sha256(content).hexdigest(), kind=kind)
    if kind == "tex":
        meta["content"] = base64.b64encode(content).decode()
    meta.update(change)
    return "<!-- TEXINDEX1="+base64.b64encode(json.dumps(meta).encode()).decode()+" -->"


def archive(names):
    buffer = io.BytesIO()
    with ZipFile(buffer,"w") as z:
        for name in names:
            z.writestr(name,b"text")
    return buffer.getvalue()


class TestCatalog(unittest.TestCase):
    def test_index(self):
        rows=json.loads((ROOT/"docs/data/entries.json").read_text())
        core=json.loads((ROOT/"catalog/templates.json").read_text())["templates"]
        self.assertEqual(len({x["id"] for x in rows}),len(rows))
        self.assertEqual(len({(x["directory"],x["entry"]) for x in rows}),len(rows))
        self.assertEqual([r["id"] for r in rows[:len(core)]],[t["id"] for t in core])
        self.assertEqual((ROOT/"docs/data/templates.json").read_bytes(),(ROOT/"catalog/templates.json").read_bytes())
        for row in rows:
            with self.subTest(id=row["id"]):
                self.assertTrue((ROOT/row["directory"]/row["entry"]).is_file())
                self.assertTrue((ROOT/row["directory"]/row["work_dir"]).is_dir())
                if row["preview"]:
                    self.assertTrue((ROOT/"docs"/row["preview"].removeprefix(library.WEB)).is_file())
                if row["status"]=="OK":
                    self.assertTrue(row["command"] and row["preview"])
                if row["group"] in library.FAMILIES:
                    with ZipFile(ROOT/"docs/downloads"/(row["id"]+".zip")) as z:
                        self.assertIn("LICENSE",z.namelist())
                        self.assertIn("README.md",z.namelist())
                        self.assertEqual(z.read(row["entry"]),(ROOT/row["directory"]/row["entry"]).read_bytes())


class TestSubmissions(unittest.TestCase):
    def test_ready_for_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            index=root/"docs/data/community.json"
            index.parent.mkdir(parents=True)
            index.write_text("[]")
            raw=br"\documentclass{article}"
            review.prepare(root,8,draft(raw))
            self.assertEqual((root/"community/issue-8/source/main.tex").read_bytes(),raw)
            with self.assertRaises(ValueError):
                review.prepare(root,8,draft(raw))
            data=archive(["main.tex","chapters/一.tex","LICENSE"])
            with patch.object(review,"download",return_value=data):
                review.prepare(root,9,draft(data,"zip"))
            self.assertEqual([i["issue"] for i in json.loads(index.read_text())],[9,8])

    def test_require_attribution_and_consent(self):
        for change in [dict(rights=""),dict(origin="adapted"),dict(license=" "),
                       dict(source="javascript:void(0)"),dict(entry="main.html")]:
            with self.assertRaises(ValueError):
                review.parse(draft(b"demo",**change))

    def test_reject_invalid_archive(self):
        link=ZipInfo("logo.png")
        link.external_attr=stat.S_IFLNK << 16
        for bad in ("../file.tex","/file.tex",".github/workflows/test.yml","run.sh",
                    "MAIN.tex","a\\b.tex",".git/config","folder/AGENTS.md",link):
            data=archive(["main.tex",bad])
            with self.assertRaises(ValueError):
                review.unpack(review.parse(draft(data,"zip"))[0],data)
        data=archive(["another.tex"])
        with self.assertRaises(ValueError):
            review.unpack(review.parse(draft(data,"zip"))[0],data)

    def test_reject_changed_file(self):
        with self.assertRaises(ValueError):
            review.unpack(review.parse(draft(b"given"))[0],b"changed")

<div align="center">

# TeX Index

**为下一篇论文、下一场答辩，找到合适的 LaTeX 起点。**

[打开模板库](https://suiyuemenghen.github.io/latex-templates-hub/)　·　[播放宣传片](https://suiyuemenghen.github.io/latex-templates-hub/?film=1)　·　[AI Skill](skills/tex-index/SKILL.md)　·　[分享模板](https://suiyuemenghen.github.io/latex-templates-hub/submit.html)　·　[English](#english)

[![TeX Index 宣传片，点击播放](docs/media/friday.jpg)](https://suiyuemenghen.github.io/latex-templates-hub/?film=1)

[观看 36 秒短片](https://suiyuemenghen.github.io/latex-templates-hub/?film=1)　·　[MP4 · 1080p](https://suiyuemenghen.github.io/latex-templates-hub/media/friday.mp4)　·　片中数据为拍摄时快照

**203** 套主模板　 /　 **628** 个独立入口　 /　 **610** 个有成功编译记录　 /　 **9** 个分类

</div>

## 从你要写的内容开始

[中文答辩](https://suiyuemenghen.github.io/latex-templates-hub/?q=中文+答辩)　·　[国家自然科学基金](https://suiyuemenghen.github.io/latex-templates-hub/?q=NSFC)　·　[英文简历](https://suiyuemenghen.github.io/latex-templates-hub/?cat=resumes&lang=en)　·　[卷积示意图](https://suiyuemenghen.github.io/latex-templates-hub/?q=卷积)　·　[只看编译通过](https://suiyuemenghen.github.io/latex-templates-hub/?ok=1)

在画廊按 `/` 搜索，可叠加语言、引擎、协议和合集筛选。点开预览可复制编译命令、分享当前文档或把需求交给 AI。收藏保存在本机浏览器。

| 分类 / Collection | 主模板 | 独立入口 | 仓库内浏览 |
|:---|---:|---:|:---|
| [演示文稿 (Beamer) · Beamer Slides](https://suiyuemenghen.github.io/latex-templates-hub/?cat=slides) | 33 | 61 | [目录](catalog/by-category/slides.md) |
| [学位论文 · Theses & Dissertations](https://suiyuemenghen.github.io/latex-templates-hub/?cat=thesis) | 32 | 76 | [目录](catalog/by-category/thesis.md) |
| [书籍与教材 · Books & Textbooks](https://suiyuemenghen.github.io/latex-templates-hub/?cat=books) | 19 | 28 | [目录](catalog/by-category/books.md) |
| [学术论文与预印本 · Papers & Preprints](https://suiyuemenghen.github.io/latex-templates-hub/?cat=papers) | 20 | 32 | [目录](catalog/by-category/papers.md) |
| [简历与 CV · Resumes & CVs](https://suiyuemenghen.github.io/latex-templates-hub/?cat=resumes) | 20 | 42 | [目录](catalog/by-category/resumes.md) |
| [学术海报 · Academic Posters](https://suiyuemenghen.github.io/latex-templates-hub/?cat=posters) | 19 | 21 | [目录](catalog/by-category/posters.md) |
| [笔记与讲义 · Notes & Handouts](https://suiyuemenghen.github.io/latex-templates-hub/?cat=notes) | 21 | 61 | [目录](catalog/by-category/notes.md) |
| [作业与试卷 · Homework & Exams](https://suiyuemenghen.github.io/latex-templates-hub/?cat=homework-exams) | 21 | 51 | [目录](catalog/by-category/homework-exams.md) |
| [科研绘图与 TikZ · Diagrams & TikZ](https://suiyuemenghen.github.io/latex-templates-hub/?cat=diagrams) | 18 | 256 | [目录](catalog/by-category/diagrams.md) |

### 从合集取出一个文档

[ChineseResearchLaTeX · 26](https://suiyuemenghen.github.io/latex-templates-hub/?group=cn-research) · [BIThesis · 7](https://suiyuemenghen.github.io/latex-templates-hub/?group=bithesis) · [HagenbergThesis · 14](https://suiyuemenghen.github.io/latex-templates-hub/?group=hagenberg) · [Eisvogel · 30](https://suiyuemenghen.github.io/latex-templates-hub/?group=eisvogel)

每个入口对应一个具体源文件。以上四个合集可单独下载文档及随附的共享依赖。其他合集也可按组筛选，例如 [Janosh 图解](https://suiyuemenghen.github.io/latex-templates-hub/?group=janosh-diagrams)、[LaTeX 绘图](https://suiyuemenghen.github.io/latex-templates-hub/?group=awesome-latex-drawing) 和 [简历变体](https://suiyuemenghen.github.io/latex-templates-hub/?group=latexcv)。

**计数方式**　主模板与 425 个额外示例、主题或语言版本按目录和入口文件去重。外部导航清单不计入。18 个入口需要检查环境或编译警告。成功记录只代表曾生成 PDF，提交前请检查字体、引用、版式及校方要求。投票按主模板统计。

## 交给 AI 选模板

把 [tex-index](skills/tex-index) 安装到支持 Agent Skills 的工具，或直接读取 [JSON 索引](https://suiyuemenghen.github.io/latex-templates-hub/data/entries.json)。在本仓库根目录也可以用 Python 3.9+ 离线查询。

```sh
npx skills add SuiYueMengHen/latex-templates-hub --skill tex-index
python3 skills/tex-index/scripts/tex_index.py search "卷积" --verified
python3 skills/tex-index/scripts/tex_index.py show bithesis--presentation-slide
python3 skills/tex-index/scripts/tex_index.py copy bithesis--presentation-slide ../my-slides
```

> 用 tex-index 给我挑三份支持中文的答辩模板，优先选择已用 XeLaTeX 编译通过的版本。对比封面、目录和许可，给出准确入口和预览链接。选定后复制到新目录，保留原作者署名。

## 分享与维护

通过 [投稿页](https://suiyuemenghen.github.io/latex-templates-hub/submit.html) 填写作者、来源、授权及编译信息，选择文件，再到 GitHub 确认公开提交。仓库所有者审查并合并后会显示在 [社区分享](https://suiyuemenghen.github.io/latex-templates-hub/submit.html#community)。[投稿与审核指南](CONTRIBUTING.md)

站点和整理脚本采用 [MIT](LICENSE)。模板、插图和品牌标识分别受原许可与使用条件约束。见 [上游、版本及改动](THIRD_PARTY_LICENSES.md)。编译前请先检查源码，在隔离环境中禁用 shell escape。

## English

Browse **203 template sets** and **628 distinct entry files** including variants and examples. [Search the gallery](https://suiyuemenghen.github.io/latex-templates-hub/?ui=en), check previews, filter by engine or license and open the exact source. **610** entries have a successful build on record. Check references and institutional rules before submitting. [Use the AI skill](skills/tex-index/SKILL.md) or [contribute a template](CONTRIBUTING.md). Each upstream project retains its own license.

"""Build one searchable record per document, keeping legacy IDs and vote targets stable."""
import json
import shlex
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
WEB = 'https://suiyuemenghen.github.io/latex-templates-hub/'
GIT = 'https://github.com/SuiYueMengHen/latex-templates-hub'
FAMILIES = {'cn-research':'ChineseResearchLaTeX','bithesis':'BIThesis','hagenberg':'HagenbergThesis','eisvogel':'Eisvogel'}
ENGINES = {'xelatex':'XeLaTeX','lualatex':'LuaLaTeX','pdflatex':'pdfLaTeX'}
SCHOOLS = dict(ahnu='安徽师范大学',cas='中国科学院',hit='哈尔滨工业大学',jlau='吉林农业大学',just='江苏科技大学',jxust='江西理工大学',nju='南京大学',nwu='西北大学',scu='四川大学',smu='南方医科大学',sysu='中山大学',ucas='中国科学院大学',xdu='西安电子科技大学',xmu='厦门大学')
NAMES = {'GDNSF_General':'广东省自然科学基金 · 面上项目','GDNSF_Regional_Young':'广东省联合基金 · 地区青年项目','GXNSF_General':'广西自然科学基金 · 面上项目','NSFC_General':'国家自然科学基金 · 面上项目','NSFC_Local':'国家自然科学基金 · 地区项目','NSFC_Young':'国家自然科学基金 · 青年项目','paper-sci-01':'SCI 论文投稿','paper-coverletter-01':'期刊投稿附信','graduate-thesis':'北京理工大学 · 研究生学位论文','undergraduate-thesis':'北京理工大学 · 本科毕业论文','undergraduate-thesis-en':'北京理工大学 · 本科英文论文','reading-report':'北京理工大学 · 读书报告','lab-report':'北京理工大学 · 实验报告','paper-translation':'北京理工大学 · 外文翻译','presentation-slide':'北京理工大学 · 毕业答辩','book':'书籍排版','beamer':'学术演示','beamer-theme-moloch':'Moloch 演示主题','watermark':'水印报告','columns':'分栏排版','title-page-green':'绿色封面','basic-example':'基础技术文档','language-chinese':'中文技术报告','language-japanese':'日文报告','language-german':'德文报告','table-of-contents':'自动目录','twoside':'双面排版','title-page-default':'默认封面','title-page-logo':'标志占位封面','title-page-background':'背景图封面','title-page-custom':'自定义封面','header-and-footer':'页眉与页脚','images-and-tables':'图表与表格','page-background':'页面背景','code-blocks-listings':'代码清单','code-blocks-without-listings':'代码高亮','github-alerts':'提示与警告框'}
TAGS = {'convolution':'卷积','neural':'神经网络','attention':'注意力','graph':'图论','network':'网络','bayes':'贝叶斯','transformer':'变换器','encoder':'编码器','lstm':'长短期记忆','gradient':'梯度','bandpass':'带通滤波器','bloch':'布洛赫球','lora':'低秩适配','flowchart':'流程图','resnet':'残差网络','regression':'回归','gan':'生成对抗','circuit':'电路','unet':'图像分割','lattice':'晶格','matrix':'矩阵','heat':'热力','tensor':'张量','quickstart':'快速上手','quantum':'量子','cheat':'速查表','resume':'简历','homework':'作业','exam':'试卷','poster':'海报'}
def external(family, name, filename):
    lang = 'en'
    title = NAMES.get(name, name.replace('-', ' '))
    cat = 'notes'
    if family=='cn-research':
        lang='zh'
        if name.startswith('thesis-'):
            _,school,degree=name.split('-')
            title=SCHOOLS[school]+' · '+dict(master='硕士论文',doctor='博士论文',postdoc='博士后报告',bachelor='本科论文')[degree]
            cat='thesis'
        elif name.startswith('cv'):
            cat='resumes'
            lang='zh' if filename=='main-zh.tex' else 'en'
            title='科研简历 · '+('中文' if lang=='zh' else '英文')
        elif name.startswith('paper'): cat,lang='papers','en'
        else: cat='homework-exams'
    if family=='bithesis':
        cat='thesis' if 'thesis' in name else 'slides' if 'slide' in name else 'homework-exams'
        lang='en' if name.endswith('-en') else 'zh'
    if family=='hagenberg':
        cat='thesis' if 'Thesis' in name else 'papers' if 'Article' in name else 'homework-exams'
        lang='de' if 'DE' in name or name=='HgbTermReport' else 'en'
        kind=next((v for k,v in [('Tutorial','论文教程'),('proposal','开题报告'),('Article','双栏论文'),('Internship','实习报告'),('Lab','实验报告'),('Term','课程报告'),('APA','APA 学位论文')] if k in name),'学位论文')
        title=kind+' · '+('德语' if lang=='de' else '英语')
    if family=='eisvogel':
        cat='slides' if name.startswith('beamer') else 'books' if name=='book' else 'notes'
        lang={'language-chinese':'zh','language-german':'de','language-japanese':'ja'}.get(name,'en')
    return cat,lang,FAMILIES[family]+' · '+title

def generate(catalog,report):
    data = json.loads((ROOT/'catalog/entry_sources.json').read_text())
    parents = {t['id']:t for t in catalog}
    rows=[]; used=set()
    def add(i,folder,entry,wd,cmd,zh,en,cat,lang,engine,license,upstream,commit,group,status,preview,pages,tags,author):
        if not (ROOT/folder/entry).is_file() or not (ROOT/folder/wd).is_dir():
            raise ValueError((folder,entry,wd))
        assert i not in used and (folder,entry) not in used,(i,entry)
        used.update([i,(folder,entry)])
        if group=='sjtubeamer':license='Apache-2.0 / CC BY-SA / VI restrictions'
        if group=='hagenberg':license='CC-BY-4.0 / CC-BY-SA-4.0'
        path=quote(folder+'/'+entry)
        extra=' '.join(v for k,v in TAGS.items() if k in (zh+' '+en+' '+entry).lower())
        rows.append(dict(id=i,directory=folder,entry=entry,work_dir=wd,command=cmd,zh=zh,en=en,category=cat,lang=lang,
            engine=engine,license=license,upstream=upstream or GIT,commit=commit,group=group,status=status,preview=WEB+preview if preview else '',
            pages=pages,keywords=' '.join(tags+[extra]).strip(),author=author,source=GIT+'/blob/main/'+path,link=WEB+'?id='+quote(i,safe='')))
    for i,t in parents.items():
        e=t['entry']
        if not (ROOT/i/e).is_file():e=t['work_dir']+'/'+e
        status=report.get(i,{}).get('status','UNKNOWN')
        command=t['compile_cmd'] if status=='OK' else ''
        add(i,i,e,t['work_dir'],command,t['name_zh'],t['name_en'],t['category'],t['lang'],t['engine'],t['license'],t['upstream_url'],t['upstream_commit'],t['slug'],status,t['cover_webp'],t['pages'],t['tags']+[t['tagline_zh'],t['tagline_en']],t['author'])
    for r in data:
        folder=r['parent']; entry=r['entry']; f=Path(entry); group=folder.split('/')[-1]
        if (folder,entry) in used:continue
        wd=str(f.parent); name=f.parent.name
        if group in FAMILIES:
            cat,lang,zh=external(group,name,f.name)
            en=FAMILIES[group]+' · '+name.replace('_',' ').replace('-',' ')+(' '+f.stem[-2:].upper() if name=='cv-01' else '')
            lic=r['license'];url=r['url'];sha=r['sha'];author=r['author'];tags=[FAMILIES[group],name]
        else:
            t=parents[folder];cat=t['category'];lang=t['lang']
            if f.stem.endswith('-en') or wd.startswith('src/en'):lang='en'
            if wd.startswith('src/nl'):lang='nl'
            if '/fr/' in entry:lang='fr'
            if 'chinese' in entry:lang='zh'
            if 'german' in entry:lang='de'
            if 'french' in entry:lang='fr'
            label=(wd if f.stem in ['main','figure','template'] else f.stem).replace('examples/','').replace('templates/','').replace('_',' ').replace('-',' ')
            if group=='open-cv':label=wd.split('/')[-1].upper()+' '+label
            if group=='concrete-beamer':label=label.removeprefix('demo c').capitalize()
            if group=='urinx-latex-ppt':label=label.title()
            if group=='moloch' and '/talk/' in entry:label='Talk · '+label
            if group=='sjtubeamer' and f.stem=='poster':cat='posters'
            if group=='whu-thesis':label='武汉大学 · 论文书脊'
            if group=='cuni-better-thesis' and f.stem=='abstract-cz':lang='cs'
            zh=label+' · '+group; en=zh
            lic=t['license'];url=t['upstream_url'];sha=t['upstream_commit'];author=t['author'];tags=[t['name_zh'],t['name_en']]
        cmd=shlex.join([r['engine'],'-no-shell-escape','-halt-on-error','paper.tex' if 'pandoc' in r else f.name])
        if r['texinputs']:
            tree='../packages' if group in FAMILIES else str(Path(*(['..']*len(f.parent.parts))))
            cmd='TEXINPUTS="'+tree+'//:" '+cmd
        if 'pandoc' in r:cmd=shlex.join(r['pandoc'])+' && '+cmd
        ok=r['rc']==0
        add(r['key'],folder,entry,wd,cmd if ok else '',zh,en,cat,lang,ENGINES[r['engine']],lic,url,sha,group,
            'OK' if ok else 'NEEDS_SETUP','assets/entries/'+r['key']+'.webp' if ok else '',r.get('pages',0) if ok else 0,tags,author)
    (ROOT/'docs/data/entries.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
    return rows

NOTES = {
    'bithesis': '需在 TeX 发行版中安装 BIThesis。保留示例源码，未打包学校标识、字体和 BIThesis 类文件。示例图、附件和个人信息已作替换。',
    'cn-research': '保留共用宏包和项目文件，使用示例图与可用字体代替部分原始资源，简历改用 fontawesome5。保留各文件中的第三方署名和许可。',
    'hagenberg': '包含文档、示例图及本地类文件，调整部分插图、字体与编译配置。hgbaiusage-cognisance.sty 中的表格文本另按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 许可，源自 [Gimpel 等](https://doi.org/10.17605/OSF.IO/VGXF7)，由 FH OÖ 改编。',
    'eisvogel': '需 Pandoc 和 TeX 发行版。保留 Markdown 源与分文件模板，部分图片、字体及背景改用示例资源。特殊字体演示需要自行安装相应字体。',
}


def build_bundles(rows):
    from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
    folder = ROOT/'docs/downloads'
    folder.mkdir(exist_ok=True)
    licenses = ['\n## 合集中的独立文档 / Bundled documents\n',
      '已收录项目的子文档沿用各自上游及文件头许可。适配包括字体回退、宏包兼容、示例插图及排版修复。'
      '其中 [SJTUBeamer](slides/sjtubeamer/UPSTREAM_README.md) 的包、示例与视觉标识分别适用不同条件，部分示例文件头另有限制。'
      '本次拆分的四个示例由 SJTUG 创作，TeX Index 调整字体并在缺失标识时采用示例图，请按文件及学校规定使用。\n']
    links = []
    for group, name in FAMILIES.items():
        items = [r for r in rows if r['group'] == group]
        record = items[0]
        base = ROOT/record['directory']
        url = record['upstream'] + '/tree/' + record['commit']
        notice = f"{record['author']} · [{name}]({url}) · {record['license']}"
        licenses.append(f"- {notice} · [许可及改动](bundles/{group}/README.md)\n  {NOTES[group]}")
        links.append(f"[{name} · {len(items)}]({WEB}?group={group})")
        heading = (f"# {name} · TeX Index\n\n{notice} · [LICENSE](LICENSE)\n\n{NOTES[group]}\n\n"
                   "这些文件是适配版，请按所在机构的最新要求核对。先审阅文件，在隔离环境中进入对应子目录执行命令。"
                   "有交叉引用时请重复运行，参考文献可能还需 Biber 或 BibTeX。保留相邻的 packages 目录（如有）。\n\n")
        sections = []
        for x in items:
            cmd = x['command']
            instructions = f"```sh\n{cmd}\n```" if cmd else '尚未通过编译验证，请先核对依赖。'
            part = (f"## {x['zh']}\n\n[{x['entry']}]({quote(x['entry'])}) · "
                    f"[详情]({x['link']}) · {x['engine']} · {x['status']}\n\n{instructions}\n")
            sections.append(part)
            sources = [base/'LICENSE']
            for d in [base/x['work_dir'], base/'packages']:
                sources.extend(p for p in sorted(d.rglob('*')) if p.is_file() and not p.name.startswith('.')
                               and not any(part.startswith('.') for part in p.relative_to(d).parts)
                               and p.suffix.lower() in {'.tex','.bib','.sty','.def','.cls','.bst','.latex','.beamer','.md',
                                 '.png','.pdf','.jpg','.c','.txt'})
            with ZipFile(folder/(x['id']+'.zip'), 'w') as z:
                for path in sources:
                    if path.is_symlink():
                        raise ValueError(path)
                    z.writestr(ZipInfo(str(path.relative_to(base))),path.read_bytes(),compress_type=ZIP_DEFLATED)
                z.writestr(ZipInfo('README.md'),(heading+part).encode(),compress_type=ZIP_DEFLATED)
        (base/'README.md').write_text(heading+'\n'.join(sections))
    return '\n'.join(licenses)+'\n', ' · '.join(links)


def publish_catalog(catalog, categories, report):
    rows = generate(catalog,report)
    credits, groups = build_bundles(rows)
    ok = sum(x['status']=='OK' for x in rows)
    n = len(rows)
    m = len(catalog)
    about = f"TeX Index · {m} 套 LaTeX 主模板 · {n} 个独立入口（含示例） · {ok} 个编译通过 | Beamer, theses, CVs, books & TikZ · AI Skill"
    (ROOT/'catalog/about.txt').write_text(about+'\n')
    directory = ROOT/'catalog/by-category'
    directory.mkdir(exist_ok=True)
    table = []
    for c in categories:
        key = c['id']
        items = [x for x in rows if x['category']==key]
        names = c['name_zh']+' · '+c['name_en']
        table.append(f"| [{names}]({WEB}?cat={key}) | {sum(x['category']==key for x in catalog)} | {len(items)} | [目录](catalog/by-category/{key}.md) |")
        content = [f"# {names}\n", "[TeX Index](../../README.md) · 点击名称查看详情，点击文件名查看源码。\n",
                   "| 名称 | 入口 | 引擎 | 编译 | 许可 |","|---|---|---|---|---|"]
        for x in items:
            name = x['zh'].replace('|','\\|')
            content.append(f"| [{name}]({x['link']}) | [`{x['entry']}`]({x['source']}) | {x['engine']} | {x['status']} | [{x['license']}]({x['upstream']}) |")
        (directory/(key+'.md')).write_text('\n'.join(content)+'\n')
    readme = f"""<div align="center">

# TeX Index

**为下一篇论文、下一场答辩，找到合适的 LaTeX 起点。**

[打开模板库]({WEB})　·　[播放宣传片]({WEB}?film=1)　·　[AI Skill](skills/tex-index/SKILL.md)　·　[分享模板]({WEB}submit.html)　·　[English](#english)

[![TeX Index 宣传片，点击播放](docs/media/friday.jpg)]({WEB}?film=1)

[观看 36 秒短片]({WEB}?film=1)　·　[MP4 · 1080p]({WEB}media/friday.mp4)　·　片中数据为拍摄时快照

**{m}** 套主模板　 /　 **{n}** 个独立入口　 /　 **{ok}** 个有成功编译记录　 /　 **{len(categories)}** 个分类

</div>

## 从你要写的内容开始

[中文答辩]({WEB}?q=中文+答辩)　·　[国家自然科学基金]({WEB}?q=NSFC)　·　[英文简历]({WEB}?cat=resumes&lang=en)　·　[卷积示意图]({WEB}?q=卷积)　·　[只看编译通过]({WEB}?ok=1)

在画廊按 `/` 搜索，可叠加语言、引擎、协议和合集筛选。点开预览可复制编译命令、分享当前文档或把需求交给 AI。收藏保存在本机浏览器。

| 分类 / Collection | 主模板 | 独立入口 | 仓库内浏览 |
|:---|---:|---:|:---|
{chr(10).join(table)}

### 从合集取出一个文档

{groups}

每个入口对应一个具体源文件。以上四个合集可单独下载文档及随附的共享依赖。其他合集也可按组筛选，例如 [Janosh 图解]({WEB}?group=janosh-diagrams)、[LaTeX 绘图]({WEB}?group=awesome-latex-drawing) 和 [简历变体]({WEB}?group=latexcv)。

**计数方式**　主模板与 {n-m} 个额外示例、主题或语言版本按目录和入口文件去重。外部导航清单不计入。{n-ok} 个入口需要检查环境或编译警告。成功记录只代表曾生成 PDF，提交前请检查字体、引用、版式及校方要求。投票按主模板统计。

## 交给 AI 选模板

把 [tex-index](skills/tex-index) 安装到支持 Agent Skills 的工具，或直接读取 [JSON 索引]({WEB}data/entries.json)。在本仓库根目录也可以用 Python 3.9+ 离线查询。

```sh
npx skills add SuiYueMengHen/latex-templates-hub --skill tex-index
python3 skills/tex-index/scripts/tex_index.py search "卷积" --verified
python3 skills/tex-index/scripts/tex_index.py show bithesis--presentation-slide
python3 skills/tex-index/scripts/tex_index.py copy bithesis--presentation-slide ../my-slides
```

> 用 tex-index 给我挑三份支持中文的答辩模板，优先选择已用 XeLaTeX 编译通过的版本。对比封面、目录和许可，给出准确入口和预览链接。选定后复制到新目录，保留原作者署名。

## 分享与维护

通过 [投稿页]({WEB}submit.html) 填写作者、来源、授权及编译信息，选择文件，再到 GitHub 确认公开提交。仓库所有者审查并合并后会显示在 [社区分享]({WEB}submit.html#community)。[投稿与审核指南](CONTRIBUTING.md)

站点和整理脚本采用 [MIT](LICENSE)。模板、插图和品牌标识分别受原许可与使用条件约束。见 [上游、版本及改动](THIRD_PARTY_LICENSES.md)。编译前请先检查源码，在隔离环境中禁用 shell escape。

## English

Browse **{m} template sets** and **{n} distinct entry files** including variants and examples. [Search the gallery]({WEB}?ui=en), check previews, filter by engine or license and open the exact source. **{ok}** entries have a successful build on record. Check references and institutional rules before submitting. [Use the AI skill](skills/tex-index/SKILL.md) or [contribute a template](CONTRIBUTING.md). Each upstream project retains its own license.
"""
    (ROOT/'README.md').write_text(readme)
    return credits

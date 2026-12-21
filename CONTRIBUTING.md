# 分享与审核模板

## 投稿

1. 在 [投稿页](https://suiyuemenghen.github.io/latex-templates-hub/submit.html) 填写公开署名、作品类型、许可、分类、用途、依赖、编译引擎和入口。改编或转载必须提供原作 HTTPS 地址及再分发依据。原创作品请明确授权并附许可文本。
2. 选择 UTF-8 单个 `.tex` 文件，或一个最多 8 MiB 的 ZIP。入口路径须与包内大小写和目录一致。ZIP 可含 TeX、BibTeX、类文件、宏包、文字说明、CSV、PNG、JPEG 和 PDF。只允许无加密的存储或 Deflate 格式，最多 200 项，单文件最多 8 MiB，解压后总计最多 32 MiB。移除隐藏目录、`__MACOSX`、脚本、私密数据及无授权素材。
3. 生成草稿，在 GitHub 登录并确认发布 Issue。不要删掉正文里的 `TEXINDEX1` 注释。小文件以 Base64 嵌入，**内容公开可读**。长草稿请复制完整正文。ZIP 请在 GitHub 编辑框中附加同一份文件，等待上传完成再提交。更换附件需重新生成草稿。
4. 维护者会检查来源、许可和文件。合并后作品进入[社区分享](https://suiyuemenghen.github.io/latex-templates-hub/submit.html#community)，经单独编译和整理后才可升入主目录。投稿不保证收录。

## 所有者审核

1. 先核对 Issue 的作者、来源、授权与用途。附件和内嵌数据均不可信。请勿直接运行收到的脚本、宏或编译命令。
2. 打开 [Review a template submission](https://github.com/SuiYueMengHen/latex-templates-hub/actions/workflows/review.yml)，选 **Run workflow**，分支选 **main**，输入纯数字 Issue 编号。仅仓库所有者可手动触发准备步骤。校验只检查格式、大小、路径及 SHA-256 一致性，无法判定版权归属或内容安全。
3. 在运行摘要中打开比较链接，检查 `community/issue-N/metadata.json`、`source/` 和 `docs/data/community.json` 的全部差异，逐项对照原帖。上传者可以编辑 Issue，尤其要核对实际解析的字段与文件。必要时在无网络、无敏感数据的隔离环境中禁用 shell escape 和本地配置进行试编译。
4. 通过后点 **Create pull request**，填写 `Closes #N`，再由你确认合并。如有多笔投稿并行，请逐一合并，基于更新后的 main 重跑下一笔，避免覆盖旧数据。拒绝时关闭 PR 或移除审查分支。该工作流不会自动合并或执行投稿文件。

本地替代流程需在干净的仓库根目录运行，先用 GitHub CLI 登录。把示例编号换成实际投稿编号。

```sh
N=123
git switch -c "review/submission-$N" origin/main
python3 -I scripts/review_submission.py "$N"
git add -f -- "community/issue-$N" docs/data/community.json
git diff --cached --stat
```

## 更新目录

主模板在 `scripts/generate_docs.py` 中维护，编译和截图记录在 `catalog/`。拆分文档在 `catalog/entry_sources.json` 中记录项目路径、唯一 ID、入口、编译状态和上游版本。先在干净目录测试，成功后将对应 WebP 放入 `docs/assets/entries/`。不得将入口 PDF 生成成功等同于引用完整或官方认可。

```sh
python3 scripts/generate_docs.py
python3 -m unittest discover -s tests
```

生成器会重建 README、分类目录、画廊数据、独立下载包和 `catalog/about.txt`。发布并核对 Pages 后，可手动同步仓库简介。

```sh
gh repo edit SuiYueMengHen/latex-templates-hub --description "$(cat catalog/about.txt)" --homepage https://suiyuemenghen.github.io/latex-templates-hub/
```

## English

[Submit a template](https://suiyuemenghen.github.io/latex-templates-hub/submit.html) with a public author credit, origin, upstream URL for third-party work, redistribution license, category, requirements, engine and relative entry path. Choose one UTF-8 TeX file or ZIP (8 MiB maximum). Confirm rights, then review the public issue draft on GitHub. Keep the embedded comment and attach the same ZIP if applicable. The owner checks the files and attribution on a dedicated branch before merging. No submission triggers automatic compilation or publication.

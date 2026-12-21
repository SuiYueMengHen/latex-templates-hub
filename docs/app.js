// TeX Index — Zero-emoji editorial gallery & live GitHub Issues voting client.

// Minimal monochrome Lucide-style inline SVG icons (stroke="currentColor").
const ICONS = {
  grid: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg>',
  list: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>',
  award: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/></svg>',
  shield: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
  presentation: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h20"/><path d="M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"/><path d="m7 21 5-5 5 5"/></svg>',
  graduation: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>',
  book: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
  "file-text": '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>',
  user: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>',
  layout: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="9" y1="21" x2="9" y2="9"/></svg>',
  edit: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>',
  "check-square": '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 11 12 14 22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>',
  layers: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
  search: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>',
  sun: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>',
  moon: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>',
  refresh: '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"/><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/></svg>',
  menu: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>',
  x: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
  "chevron-left": '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg>',
  "chevron-right": '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg>',
  "thumbs-up": '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 9V5a3 3 0 0 0-3-3l-4 9v11h11.28a2 2 0 0 0 2-1.7l1.38-9a2 2 0 0 0-2-2.3zM7 22H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3"/></svg>',
  copy: '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>',
  external: '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>',
  github: '<svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.3 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61-.546-1.385-1.335-1.755-1.335-1.755-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 21.795 24 17.295 24 12c0-6.63-5.37-12-12-12z"/></svg>',
  link: '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>',
  "rotate-ccw": '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="1 4 1 10 7 10"/><path d="M3.51 15a9 9 0 1 0 2.13-9.36L1 10"/></svg>',
  eye: '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>',
  terminal: '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="4 17 10 11 4 5"/><line x1="12" y1="19" x2="20" y2="19"/></svg>',
};

const icon = (name) => ICONS[name] || "";

const I18N = {
  zh: {
    brandSub: "开源模板档案库",
    navGallery: "模板画廊",
    navLeaderboard: "投票榜单",
    navSources: "来源与协议",
    navCollections: "合集与高校",
    colEyebrow: "Mega Collections & Global University Directory",
    colTitle: "超大集合仓库与国内外高校索引",
    colDesc: "点选合集，逐个查看其中的源文件。下方的导航清单和高校链接供继续查找，不计入收录数。",
    megaPanelTitle: "独立文档与外部索引",
    uniPanelTitle: "国内外高校学位论文外部索引",
    catSection: "分类索引",
    filterSection: "筛选条件",
    engineLabel: "编译引擎",
    langFieldLabel: "模板语言",
    licenseLabel: "开源协议",
    resetFilters: "重置筛选",
    searchPlaceholder: "搜用途、学校、引擎…",
    all: "全部",
    allEngines: "全部引擎",
    allLangs: "全部语言",
    langZh: "中文",
    langBi: "中英双语",
    langEn: "英文",
    allLicenses: "全部协议",
    sortLabel: "排序",
    sortVotes: "按票数",
    sortStars: "按星标",
    sortPages: "按页数",
    sortName: "按名称",
    heroEyebrow: "TeX Index  /  Open Source Library",
    heroTitle: "找到你的 LaTeX 模板",
    heroDesc: "从论文、答辩到一幅科研插图。试试搜索「中文 答辩」或「卷积」，打开预览即可查看准确的源文件。",
    kpiTpl: "收录模板",
    kpiBeamer: "Beamer 主题",
    kpiShots: "模块截图",
    kpiVotes: "累计票数",
    showing: (n, t) => `显示 ${n} / ${t} 个入口`,
    syncing: "同步中",
    synced: (n) => `${n} 条投票已同步`,
    syncFail: "离线模式",
    empty: "没有符合当前筛选条件的模板，请尝试调整关键词或重置筛选。",
    shots: (n) => `${n} 图`,
    inspect: "预览详情",
    statusOk: "编译通过",
    statusWarn: "待检查",
    original: "原创模板",
    upstreamLabel: "原始地址",
    voteTip: "前往 GitHub Issue 投票",
    lbEyebrow: "Community Ranking · GitHub Issues Reactions",
    lbTitle: "模板人气投票榜单",
    lbDesc: "点击投票，给跳转到的模板评论或原投票帖添加 +1 反应。专帖顶楼不计票。",
    lbPanelTitle: "综合排名",
    catPanelTitle: "分类分布",
    srcEyebrow: "Attribution & Open-Source Compliance",
    srcTitle: "来源地址与开源协议清单",
    srcDesc: "本仓库主体采用 MIT 协议；所有非原创模板均保留各自上游仓库地址、作者署名与原始开源协议。",
    colPreview: "预览",
    colName: "模板名称",
    colCat: "分类",
    colEngine: "引擎",
    colLicense: "协议",
    colPages: "页数",
    colSource: "原始地址",
    colVotes: "票数",
    colAuthor: "作者",
    colCommit: "Commit",
    colActions: "文档",
    compileCmd: "快速编译命令",
    copy: "复制",
    copied: "已复制编译命令",
    highlights: "核心特点",
    voteOnGh: "前往投票",
    guideBtn: "使用与 AI 指南",
    showcaseBtn: "模块截图 README",
    folderBtn: "源码目录",
    openFull: "原图",
    footerLeft: "TeX Index · 主体 MIT License · 非原创模板均保留原始仓库地址与协议",
    tplUnit: "套",
    pagesUnit: "页",
  },
  en: {
    brandSub: "Open-Source Archive",
    navGallery: "Gallery",
    navLeaderboard: "Leaderboard",
    navSources: "Sources & Licenses",
    navCollections: "Collections",
    colEyebrow: "Mega Collections & Global University Directory",
    colTitle: "Mega Collections & University Directory",
    colDesc: "Explore individual documents by collection. External directories and university links below are for reference only.",
    megaPanelTitle: "Document families and external indexes",
    uniPanelTitle: "Global & Chinese University Thesis Index",
    catSection: "Categories",
    filterSection: "Filters",
    engineLabel: "Engine",
    langFieldLabel: "Language",
    licenseLabel: "License",
    resetFilters: "Reset filters",
    searchPlaceholder: "Search templates…",
    all: "All",
    allEngines: "All engines",
    allLangs: "All languages",
    langZh: "Chinese",
    langBi: "Bilingual",
    langEn: "English",
    allLicenses: "All licenses",
    sortLabel: "Sort",
    sortVotes: "Most voted",
    sortStars: "GitHub stars",
    sortPages: "Page count",
    sortName: "Name",
    heroEyebrow: "TeX Index  /  Open Source Library",
    heroTitle: "Find your LaTeX template",
    heroDesc: "Search for a thesis, a slide deck or a single diagram. Try “Chinese Beamer” or “convolution” to open the exact source.",
    kpiTpl: "Templates",
    kpiBeamer: "Beamer Themes",
    kpiShots: "Screenshots",
    kpiVotes: "Total Votes",
    showing: (n, t) => `Showing ${n} of ${t} entries`,
    syncing: "Syncing",
    synced: (n) => `${n} templates synced`,
    syncFail: "Offline",
    empty: "No templates match your current filters. Try clearing your query or resetting filters.",
    shots: (n) => `${n} shots`,
    inspect: "Inspect",
    statusOk: "Verified",
    statusWarn: "Check setup",
    original: "Original",
    upstreamLabel: "Upstream",
    voteTip: "Vote via GitHub Issue reaction",
    lbEyebrow: "Community Ranking · GitHub Issues Reactions",
    lbTitle: "Community Vote Leaderboard",
    lbDesc: "Add a +1 reaction to the linked template comment or legacy issue. Reactions on the board itself do not count.",
    lbPanelTitle: "Ranking",
    catPanelTitle: "Category Breakdown",
    srcEyebrow: "Attribution & Open-Source Compliance",
    srcTitle: "Upstream Sources & Licenses",
    srcDesc: "Repository curation, scripts, and this site use the MIT License. All third-party templates retain their original upstream URLs, authors, and licenses.",
    colPreview: "Preview",
    colName: "Template",
    colCat: "Category",
    colEngine: "Engine",
    colLicense: "License",
    colPages: "Pages",
    colSource: "Upstream Source",
    colVotes: "Votes",
    colAuthor: "Author",
    colCommit: "Commit",
    colActions: "Docs",
    compileCmd: "Quick Compile Command",
    copy: "Copy",
    copied: "Compile command copied",
    highlights: "Key Highlights",
    voteOnGh: "Vote on GitHub",
    guideBtn: "Build & AI Guide",
    showcaseBtn: "Showcase README",
    folderBtn: "Source Folder",
    openFull: "Full PNG",
    footerLeft: "TeX Index · MIT License · Third-party templates keep original upstream URLs & licenses",
    tplUnit: "tpl",
    pagesUnit: "p",
  },
};

const state = {
  lang: localStorage.getItem("lth_lang") || "zh",
  theme: localStorage.getItem("lth_theme") || "light",
  view: "gallery",
  display: localStorage.getItem("lth_display") || "cards",
  category: "all",
  engine: "all",
  docLang: "all",
  license: "all",
  sort: "smart", group: "all", verified: false, saved: false,
  limit: 24, last: "", favorites: new Set(JSON.parse(localStorage.getItem("tex-saved") || "[]")),
  query: "",
  data: null,
  collections: null,
  votes: {},
  modalTpl: null,
  modalIdx: 0,
};

const $ = (id) => document.getElementById(id);
const tr = () => I18N[state.lang];

const ui = (zh, en) => state.lang === "zh" ? zh : en;
const launch = new URLSearchParams(location.search);
const featured = ["books/gaoxian-classical-mechanics","slides/thu-beamer-theme","resumes/billryan-resume",
  "bithesis--presentation-slide","cn-research--nsfc_general","diagrams/awesome-latex-drawing",
  "books/elegantbook","slides/moloch","eisvogel--book"];
const families = {bithesis:"BIThesis","cn-research":"ChineseResearchLaTeX",hagenberg:"HagenbergThesis",eisvogel:"Eisvogel"};
const fold = s => s.toLowerCase().normalize("NFKD").replace(/\p{M}/gu,"").replace(/[-_.\/]+/g," ");
const hasLang = (t,l) => t.lang === l || (t.lang === "bilingual" && ["zh","en"].includes(l)) ||
  t.lang.split("/").some(x => x.split("-")[0] === l);

function loadIndex(rows) {
  state.base = state.data.templates;
  const base = new Map(state.base.map(t=>[t.id,t]));
  state.groups = new Map();
  state.data.templates = rows.map(r=>{
    const parent = base.get(r.id);
    const cover = r.preview ? "assets/"+r.preview.split("/assets/")[1] : "assets/setup.svg";
    const folder = state.data.repo_url+"/tree/main/"+r.directory;
    const tpl = parent || {
      name_zh:r.zh, name_en:r.en, tagline_zh:r.entry, tagline_en:r.entry,
      description_zh:r.entry, description_en:r.entry,
      highlights_zh:["此入口与同一合集共享资源。请保留依赖和原始协议。","从仓库根目录执行命令，引用可能需要再次编译。"],
      highlights_en:["Keep shared files and upstream licenses.","Run from the repository root. References may require additional passes."],
      upstream_url:r.upstream, upstream_commit:r.commit,
      cover_webp:cover, previews:[{webp:cover,png:"docs/"+cover,label_zh:r.zh,label_en:r.en}],
      readme_url:folder.replace("/tree/main/","/blob/main/")+"/README.md",
      folder_url:folder+(r.work_dir==="." ? "" : "/"+encodeURI(r.work_dir)), showcase_url:r.source
    };
    state.groups.set(r.group,1+(state.groups.get(r.group)||0));
    const category = state.data.categories.find(c=>c.id===r.category);
    const title = fold([r.zh,r.en,r.entry].join(" "));
    const hay = fold([title,r.keywords,r.group,r.category,category.name_zh,category.name_en,r.author,r.engine,r.license,r.upstream,
      hasLang(r,"zh")?"中文 chinese":"",hasLang(r,"en")?"英文 english":"",
      {slides:"答辩 汇报 幻灯片 ppt presentation beamer",thesis:"毕业论文 学位论文 thesis",resumes:"简历 cv resume",posters:"海报 poster",diagrams:"示意图 插图 tikz diagram"}[r.category]||""].join(" "));
    return {...tpl,...r,extra:!parent,compile_status:r.status==="OK"?"verified":"check",title,hay};
  });
  for (const [key,prop] of [["cat","category"],["group","group"],["lang","docLang"],["engine","engine"],["license","license"]]) {
    const value=launch.get(key);
    if (state.data.templates.some(t=>t[prop==="docLang"?"lang":prop]===value)) state[prop]=value;
  }
  if(launch.get("ui")==="en") state.lang="en";
  state.verified = launch.get("ok")==="1";
  state.query = $("searchInput").value = launch.get("q")||"";
}

function updateUrl() {
  const p = new URLSearchParams();
  for (const [key,value] of Object.entries({cat:state.category,group:state.group,lang:state.docLang,engine:state.engine,license:state.license})) {
    if (value!=="all") p.set(key,value);
  }
  if(state.lang==="en") p.set("ui","en");
  if(state.query) p.set("q",state.query);
  if(state.verified) p.set("ok","1");
  if(state.modalTpl) p.set("id",state.modalTpl.id);
  if($("film").open) p.set("film","1");
  history.replaceState(null,"",location.pathname+(p.size?"?"+p:""));
}

function saveButton(tpl) {
  const on=state.favorites.has(tpl.id);
  return `<button class="btn" data-save="${tpl.id}" aria-pressed="${on}">${on?ui("已收藏","Saved"):ui("收藏","Save")}</button>`;
}

async function copyText(text) {
  try { await navigator.clipboard.writeText(text); toast(tr().copied); }
  catch { window.prompt(ui("请手动复制","Copy manually"),text); }
}

function showFilm() {
  $("film").showModal();
  updateUrl();
}

function startControls() {
  $("playFilm").onclick=()=>{showFilm(); $("film").querySelector("video").play().catch(()=>{});};
  $("endFilm").onclick=()=>$("film").close();
  $("film").onclose=()=>{$("film").querySelector("video").pause();updateUrl();};
  $("group").onchange=e=>{state.group=e.target.value; renderGallery();};
  for (const k of ["verified","saved"]) $(k).onclick=()=>{state[k]=!state[k];renderGallery();};
  $("clear").onclick=()=>$("resetFiltersBtn").click();
  $("more").onclick=()=>{state.limit+=24;renderGallery();};
  document.addEventListener("click",e=>{
    const b=e.target.closest("[data-save]");
    if(!b) return;
    const id=b.dataset.save, saved=state.favorites;
    if(saved.has(id)) saved.delete(id); else saved.add(id);
    localStorage.setItem("tex-saved",JSON.stringify([...saved]));
    renderGallery();
    if(state.modalTpl) renderModal();
  });
  if(launch.get("film")==="1") showFilm();
  else if(launch.get("id")) openModal(launch.get("id"));
}

function toast(msg) {
  const el = $("toast");
  el.textContent = msg;
  el.classList.remove("hidden");
  clearTimeout(toast._t);
  toast._t = setTimeout(() => el.classList.add("hidden"), 2000);
}

function hydrateStaticIcons() {
  document.querySelectorAll("[data-icon]").forEach((el) => {
    el.innerHTML = icon(el.dataset.icon);
  });
  $("sidebarClose").innerHTML = icon("x");
  $("menuBtn").innerHTML = icon("menu");
  $("refreshVotesBtn").innerHTML = icon("refresh");
  $("modeCards").innerHTML = icon("grid");
  $("modeList").innerHTML = icon("list");
  $("modalClose").innerHTML = icon("x");
}

function applyTheme() {
  document.documentElement.dataset.theme = state.theme;
  $("themeToggle").innerHTML = icon(state.theme === "dark" ? "sun" : "moon");
}

function applyI18n() {
  const t = tr();
  document.documentElement.lang = state.lang === "zh" ? "zh-CN" : "en";
  $("brandSub").textContent = t.brandSub;
  $("navGalleryLabel").textContent = t.navGallery;
  $("navLeaderboardLabel").textContent = t.navLeaderboard;
  $("navSourcesLabel").textContent = t.navSources;
  $("navCollectionsLabel").textContent = t.navCollections;
  $("colEyebrow").textContent = t.colEyebrow;
  $("colTitle").textContent = t.colTitle;
  $("colDesc").textContent = t.colDesc;
  $("megaPanelTitle").textContent = t.megaPanelTitle;
  $("uniPanelTitle").textContent = t.uniPanelTitle;
  $("catSectionLabel").textContent = t.catSection;
  $("filterSectionLabel").textContent = t.filterSection;
  $("engineLabel").textContent = t.engineLabel;
  $("langFieldLabel").textContent = t.langFieldLabel;
  $("licenseLabel").textContent = t.licenseLabel;
  $("resetFiltersBtn").innerHTML = `${icon("rotate-ccw")}<span>${t.resetFilters}</span>`;
  $("searchInput").placeholder = t.searchPlaceholder;
  $("langToggle").textContent = state.lang === "zh" ? "EN" : "ZH";
  $("sortLabel").textContent = t.sortLabel;
  $("heroEyebrow").textContent = t.heroEyebrow;
  $("heroTitle").textContent = t.heroTitle;
  $("heroDesc").textContent = t.heroDesc;
  $("lbEyebrow").textContent = t.lbEyebrow;
  $("lbTitle").textContent = t.lbTitle;
  $("lbDesc").textContent = t.lbDesc;
  $("lbPanelTitle").textContent = t.lbPanelTitle;
  $("catPanelTitle").textContent = t.catPanelTitle;
  $("srcEyebrow").textContent = t.srcEyebrow;
  $("srcTitle").textContent = t.srcTitle;
  $("srcDesc").textContent = t.srcDesc;
  $("footerLeft").textContent = t.footerLeft;

  const fillSelect = (id, pairs, cur) => {
    const sel = $(id);
    sel.innerHTML = pairs.map(([v, l]) => `<option value="${v}">${l}</option>`).join("");
    sel.value = cur;
  };
  fillSelect("engineFilter", [["all", t.allEngines], ["XeLaTeX", "XeLaTeX"], ["pdfLaTeX", "pdfLaTeX"], ["LuaLaTeX", "LuaLaTeX"]], state.engine);
  $("playFilm").textContent=ui("播放宣传片  /  0:36","Watch film  /  0:36");
  $("shareWork").textContent=ui("分享模板","Submit template");
  $("endFilm").textContent=ui("关闭","Close");
  $("filmName").textContent=ui("TeX Index  ·  片中数字为拍摄时快照","TeX Index  ·  Figures at time of filming");
  $("verified").textContent=ui("仅编译通过","Verified only");
  $("clear").textContent=t.resetFilters;
  const choices = k=>[...new Set(state.data.templates.map(x=>x[k]))].sort();
  const langs = {zh:t.langZh,en:t.langEn,bilingual:t.langBi,de:"Deutsch",ja:"日本語",fr:"Français",es:"Español"};
  fillSelect("langFilter", [["all",t.allLangs], ...choices("lang").map(x=>[x,langs[x]||x])],state.docLang);
  fillSelect("licenseFilter", [["all",t.allLicenses], ...choices("license").map(x=>[x,x])],state.license);
  fillSelect("group",[["all",ui("全部合集","All collections")], ...[...state.groups].filter(([,n])=>n>1).sort((a,b)=>b[1]-a[1]).map(([g,n])=>[g,(families[g]||g)+" · "+n])],state.group);
  fillSelect("sortSelect", [["smart",ui("推荐排序","Relevance")],["votes", t.sortVotes], ["stars", t.sortStars], ["pages", t.sortPages], ["name", t.sortName]], state.sort);
}

function voteInfo(tpl) {
  if (state.votes[tpl.id]) return state.votes[tpl.id];
  const n = tpl.vote_issue_number;
  const repo = state.data.repo_url;
  return {
    count: 0,
    issueNumber: n,
    issueUrl: tpl.vote_comment_id ? `${repo}/issues/66#issuecomment-${tpl.vote_comment_id}` : n ? `${repo}/issues/${n}` : `${repo}/issues?q=is%3Aissue+label%3Atemplate-vote+${encodeURIComponent(tpl.id)}`,
  };
}

function shortUpstream(url) {
  return url.replace(/^https?:\/\/github\.com\//, "");
}

function renderKPIs() {
  const t = tr();
  const list = state.data.templates;
  const stats = [[state.base.length,ui("主模板","Sets")],[list.length,ui("独立入口","Entries")],
    [list.filter(t=>t.status==="OK").length,t.statusOk],
    [list.reduce((n,t)=>n+(t.preview?t.previews.length:0),0),t.kpiShots]];
  $("kpiStrip").innerHTML=stats.map(([n,label])=>`<div class="kpi-cell"><strong>${n}</strong><span>${label}</span></div>`).join("");
}

function renderCategoryList() {
  const t = tr();
  const all = state.data.templates;
  const rows = [
    `<button class="cat-item ${state.category === "all" ? "active" : ""}" data-cat="all">
      <span class="cat-item-left">${icon("layers")}<span>${t.all}</span></span>
      <span class="count">${all.length}</span>
    </button>`,
  ];
  for (const c of state.data.categories) {
    const cnt = all.filter((x) => x.category === c.id).length;
    const label = state.lang === "zh" ? c.name_zh : c.name_en;
    rows.push(
      `<button class="cat-item ${state.category === c.id ? "active" : ""}" data-cat="${c.id}">
        <span class="cat-item-left">${icon(c.icon)}<span>${label}</span></span>
        <span class="count">${cnt}</span>
      </button>`
    );
  }
  $("categoryList").innerHTML = rows.join("");
  $("categoryList").querySelectorAll(".cat-item").forEach((b) => {
    b.addEventListener("click", () => {
      state.category = b.dataset.cat;
      switchView("gallery");
      renderCategoryList();
      renderGallery();
      closeMobileSidebar();
    });
  });
}

function getFiltered() {
  const words = fold(state.query).replace(/(中文|英文|答辩|简历|毕业论文|海报|汇报)/g," $1 ").trim().split(/\s+/).filter(Boolean);
  const list = state.data.templates.filter(x =>
    (state.category==="all" || x.category===state.category) &&
    (state.engine==="all" || x.engine===state.engine) &&
    (state.docLang==="all" || hasLang(x,state.docLang)) &&
    (state.license==="all" || x.license===state.license) &&
    (state.group==="all" || x.group===state.group) &&
    (!state.saved || state.favorites.has(x.id)) &&
    (!state.verified || x.status==="OK") &&
    words.every(w=>x.hay.includes(w)));
  const score=x=>words.filter(w=>x.title.includes(w)).length*4+(x.status==="OK"?2:0)+(x.extra?0:1);
  list.sort((a,b)=>{
    if (state.sort==="smart") {
      if (!words.length && state.category==="all" && state.group==="all") {
        const rank=x=>featured.includes(x.id)?featured.indexOf(x.id):featured.length;
        if(rank(a)!==rank(b)) return rank(a)-rank(b);
      }
      return score(b)-score(a);
    }
    if (state.sort === "votes") {
      const dv = voteInfo(b).count - voteInfo(a).count;
      return dv !== 0 ? dv : (b.stars || 0) - (a.stars || 0);
    }
    if (state.sort === "stars") return (b.stars || 0) - (a.stars || 0);
    if (state.sort === "pages") return (b.pages || 0) - (a.pages || 0);
    return (state.lang === "zh" ? a.name_zh : a.name_en).localeCompare(state.lang === "zh" ? b.name_zh : b.name_en);
  });
  return list;
}

function renderGallery() {
  const t = tr();
  const all = getFiltered();
  updateUrl();
  const signature = JSON.stringify([state.query,state.category,state.group,state.saved,state.verified,state.engine,state.license,state.docLang,state.sort,state.display]);
  if(signature!==state.last) state.limit=24;
  state.last=signature;
  const items=all.slice(0,state.limit);
  $("more").hidden=items.length>=all.length;
  $("more").textContent=ui("加载更多","Load more")+"  ·  "+items.length+" / "+all.length;
  $("saved").textContent=ui("我的收藏","Saved")+" · "+state.favorites.size;
  for(const k of ["verified","saved"]) $(k).setAttribute("aria-pressed",state[k]);
  const catMap = Object.fromEntries(state.data.categories.map((c) => [c.id, c]));
  $("resultCount").textContent = t.showing(all.length, state.data.templates.length);
  $("modeCards").classList.toggle("active", state.display === "cards");
  $("modeList").classList.toggle("active", state.display === "list");

  if (!items.length) {
    $("templateGrid").innerHTML = "";
    $("templateTableWrap").innerHTML = "";
    $("templateGrid").classList.add("hidden");
    $("templateTableWrap").classList.add("hidden");
    $("emptyState").textContent = t.empty;
    $("emptyState").classList.remove("hidden");
    return;
  }
  $("emptyState").classList.add("hidden");

  if (state.display === "cards") {
    $("templateTableWrap").classList.add("hidden");
    $("templateGrid").classList.remove("hidden");
    $("templateGrid").innerHTML = items.map((tpl) => {
      const cat = catMap[tpl.category];
      const title = state.lang === "zh" ? tpl.name_zh : tpl.name_en;
      const desc = state.lang === "zh" ? tpl.tagline_zh : tpl.tagline_en;
      const catLabel = state.lang === "zh" ? cat.name_zh : cat.name_en;
      const v = voteInfo(tpl);
      const statusCls = tpl.compile_status === "verified" ? "ok" : "warn";
      const statusTxt = tpl.compile_status === "verified" ? t.statusOk : t.statusWarn;
      const srcHtml = tpl.origin === "original"
        ? `<span>${t.original}</span>`
        : `${icon("link")}<a href="${tpl.upstream_url}" target="_blank" rel="noopener">${shortUpstream(tpl.upstream_url)}</a>`;

      return `
        <article class="specimen">
          <div class="specimen-stage" data-open="${tpl.id}">
            <div class="stage-top-meta">
              <span class="stage-tag">${icon(cat.icon)}<span>${catLabel}</span></span>
              <span class="stage-tag">${tpl.preview?t.shots(tpl.previews.length):ui("仅源码","Source only")}</span>
            </div>
            <img src="./${tpl.cover_webp}" alt="${title}" loading="lazy" />
            <span class="stage-hover-bar">${icon("eye")}<span>${t.inspect}</span></span>
          </div>
          <div class="specimen-body">
            <h3 class="specimen-title" data-open="${tpl.id}">${title}</h3>
            <p class="specimen-desc">${desc}</p>
            <div class="spec-meta-line">
              <span class="chip">${tpl.engine}</span>
              <span class="chip">${tpl.license}</span>
              <span class="chip ${statusCls}">${statusTxt}</span>
            </div>
            <div class="spec-source">${srcHtml}</div>
            <div class="spec-actions">
              <a class="btn vote-btn" ${tpl.extra?"hidden":""} href="${v.issueUrl}" target="_blank" rel="noopener" title="${t.voteTip}">
                ${icon("thumbs-up")}<span>${v.count}</span>
              </a>
              <div class="act-group">${saveButton(tpl)}
                <button class="btn" data-open="${tpl.id}">${t.inspect}</button>
                <a class="btn primary" href="${tpl.source}" target="_blank" rel="noopener">${ui("源码","Source")}</a>
              </div>
            </div>
          </div>
        </article>
      `;
    }).join("");
    $("templateGrid").querySelectorAll("[data-open]").forEach((el) => el.addEventListener("click", () => openModal(el.dataset.open)));
  } else {
    $("templateGrid").classList.add("hidden");
    $("templateTableWrap").classList.remove("hidden");
    $("templateTableWrap").innerHTML = `
      <table class="data-table">
        <thead>
          <tr>
            <th>${t.colPreview}</th>
            <th>${t.colName}</th>
            <th>${t.colCat}</th>
            <th>${t.colEngine}</th>
            <th>${t.colLicense}</th>
            <th>${t.colPages}</th>
            <th>${t.colSource}</th>
            <th>${t.colVotes}</th>
            <th>${t.colActions}</th>
          </tr>
        </thead>
        <tbody>
          ${items.map((tpl) => {
            const cat = catMap[tpl.category];
            const v = voteInfo(tpl);
            const title = state.lang === "zh" ? tpl.name_zh : tpl.name_en;
            const src = tpl.origin === "original"
              ? `<span class="mono">${t.original}</span>`
              : `<a class="ext-anchor" href="${tpl.upstream_url}" target="_blank" rel="noopener">${shortUpstream(tpl.upstream_url)}${icon("external")}</a>`;
            return `
              <tr>
                <td><img class="tbl-thumb" src="./${tpl.cover_webp}" alt="" data-open="${tpl.id}" loading="lazy"/></td>
                <td><span class="tbl-title" data-open="${tpl.id}">${title}</span></td>
                <td>${state.lang === "zh" ? cat.name_zh : cat.name_en}</td>
                <td class="mono">${tpl.engine}</td>
                <td class="mono">${tpl.license}</td>
                <td class="mono">${tpl.pages}</td>
                <td>${src}</td>
                <td>${tpl.extra?"—":""}<a class="btn vote-btn" ${tpl.extra?"hidden":""} href="${v.issueUrl}" target="_blank" rel="noopener">${icon("thumbs-up")}<span>${v.count}</span></a></td>
                <td>${saveButton(tpl)} <a class="btn" href="${tpl.source}" target="_blank" rel="noopener">${ui("源码","Source")}</a></td>
              </tr>
            `;
          }).join("")}
        </tbody>
      </table>
    `;
    $("templateTableWrap").querySelectorAll("[data-open]").forEach((el) => el.addEventListener("click", () => openModal(el.dataset.open)));
  }
}

function renderLeaderboard() {
  const t = tr();
  const catMap = Object.fromEntries(state.data.categories.map((c) => [c.id, c]));
  const sorted = [...state.base].sort((a, b) => {
    const dv = voteInfo(b).count - voteInfo(a).count;
    return dv !== 0 ? dv : (b.stars || 0) - (a.stars || 0);
  });
  const maxV = Math.max(1, ...sorted.map((x) => voteInfo(x).count));

  $("leaderboardList").innerHTML = sorted.map((tpl, i) => {
    const v = voteInfo(tpl);
    const cat = catMap[tpl.category];
    const title = state.lang === "zh" ? tpl.name_zh : tpl.name_en;
    const pct = Math.max(4, Math.round((v.count / maxV) * 100));
    const rank = String(i + 1).padStart(2, "0");
    return `
      <div class="lb-row ${i < 3 ? "top3" : ""}" data-open="${tpl.id}">
        <div class="lb-rank">${rank}</div>
        <img class="lb-thumb" src="./${tpl.cover_webp}" alt="" loading="lazy"/>
        <div class="lb-main">
          <strong>${title}</strong>
          <small>${state.lang === "zh" ? cat.name_zh : cat.name_en} / ${tpl.engine} / ${tpl.license}</small>
          <div class="lb-track"><div class="lb-fill" style="width:${pct}%"></div></div>
        </div>
        <a class="lb-vote-cell" href="${v.issueUrl}" target="_blank" rel="noopener" onclick="event.stopPropagation()">
          ${icon("thumbs-up")}<span>${v.count}</span>
        </a>
      </div>
    `;
  }).join("");
  $("leaderboardList").querySelectorAll("[data-open]").forEach((el) => el.addEventListener("click", () => openModal(el.dataset.open)));

  const maxCat = Math.max(1, ...state.data.categories.map((c) => state.base.filter((x) => x.category === c.id).length));
  $("categoryBreakdown").innerHTML = state.data.categories.map((c) => {
    const list = state.base.filter((x) => x.category === c.id);
    const votes = list.reduce((a, b) => a + voteInfo(b).count, 0);
    const pct = Math.round((list.length / maxCat) * 100);
    return `
      <div class="cb-item">
        <div class="cb-head">
          <span>${state.lang === "zh" ? c.name_zh : c.name_en}</span>
          <span class="mono">${list.length} ${t.tplUnit} / ${votes} votes</span>
        </div>
        <div class="cb-track"><div class="cb-fill" style="width:${pct}%"></div></div>
      </div>
    `;
  }).join("");
}

function renderCollections() {
  if (!state.collections) return;
  const t = tr();
  const mega = state.collections.mega_collections.filter(c=>!state.data.templates.some(r=>r.upstream===c.url));
  $("families").innerHTML=Object.entries(families).map(([g,name])=>`<a class="btn" href="?group=${g}">${name} · ${state.groups.get(g)}</a>`).join("");
  const unis = state.collections.university_directory || [];
  $("megaTableWrap").innerHTML = `
    <table class="data-table">
      <thead><tr><th>${t.colName}</th><th>${t.colLicense}</th><th>Stars</th><th>Size</th><th>${t.colSource}</th></tr></thead>
      <tbody>
        ${mega.map((c) => `
          <tr>
            <td><strong>${c.name}</strong><div style="font-size:12px;color:var(--ink-2)">${state.lang === "zh" ? c.desc_zh : c.desc_en}</div></td>
            <td class="mono">${c.license}</td>
            <td class="mono">${(c.stars || 0).toLocaleString()}</td>
            <td class="mono">${c.size_mb} MB</td>
            <td><a class="ext-anchor" href="${c.url}" target="_blank" rel="noopener">${c.repo}${icon("external")}</a></td>
          </tr>
        `).join("")}
      </tbody>
    </table>
  `;
  $("uniTableWrap").innerHTML = `
    <table class="data-table">
      <thead><tr><th>Region</th><th>University</th><th>${t.colLicense}</th><th>Stars</th><th>Note</th><th>${t.colSource}</th></tr></thead>
      <tbody>
        ${unis.map((u) => `
          <tr>
            <td class="mono">${u.region}</td>
            <td><strong>${u.university}</strong></td>
            <td class="mono">${u.license}</td>
            <td class="mono">${(u.stars || 0).toLocaleString()}</td>
            <td style="font-size:12.5px;color:var(--ink-2)">${u.note}</td>
            <td><a class="ext-anchor" href="${u.url}" target="_blank" rel="noopener">${u.repo}${icon("external")}</a></td>
          </tr>
        `).join("")}
      </tbody>
    </table>
  `;
}

function renderSources() {
  const t = tr();
  const catMap = Object.fromEntries(state.data.categories.map((c) => [c.id, c]));
  $("sourcesTableWrap").innerHTML = `
    <table class="data-table">
      <thead>
        <tr>
          <th>${t.colName}</th>
          <th>${t.colCat}</th>
          <th>${t.colAuthor}</th>
          <th>${t.colLicense}</th>
          <th>${t.colCommit}</th>
          <th>${t.colSource}</th>
          <th>${t.colActions}</th>
        </tr>
      </thead>
      <tbody>
        ${state.data.templates.map((tpl) => {
          const cat = catMap[tpl.category];
          const sha = tpl.origin === "original" ? "original" : (tpl.upstream_commit || "-").slice(0, 8);
          const src = tpl.origin === "original"
            ? `<span class="mono">${t.original}</span>`
            : `<a class="ext-anchor" href="${tpl.upstream_url}" target="_blank" rel="noopener">${tpl.upstream_url}${icon("external")}</a>`;
          return `
            <tr>
              <td><span class="tbl-title" data-open="${tpl.id}">${state.lang === "zh" ? tpl.name_zh : tpl.name_en}</span></td>
              <td>${state.lang === "zh" ? cat.name_zh : cat.name_en}</td>
              <td>${tpl.author}</td>
              <td class="mono">${tpl.license}</td>
              <td class="mono">${sha}</td>
              <td>${src}</td>
              <td><a class="btn" href="${tpl.source}" target="_blank" rel="noopener">${ui("源码","Source")}</a></td>
            </tr>
          `;
        }).join("")}
      </tbody>
    </table>
  `;
  $("sourcesTableWrap").querySelectorAll("[data-open]").forEach((el) => el.addEventListener("click", () => openModal(el.dataset.open)));
}

function openModal(id) {
  const tpl = state.data.templates.find((x) => x.id === id);
  if (!tpl) return;
  state.modalTpl = tpl; updateUrl();
  state.modalIdx = 0;
  renderModal();
  $("modalBackdrop").classList.remove("hidden");
  document.body.style.overflow = "hidden";
}
function closeModal() {
  state.modalTpl = null; updateUrl();
  $("modalBackdrop").classList.add("hidden");
  document.body.style.overflow = "";
}
function renderModal() {
  const tpl = state.modalTpl;
  if (!tpl) return;
  const t = tr();
  const title = state.lang === "zh" ? tpl.name_zh : tpl.name_en;
  const desc = state.lang === "zh" ? tpl.description_zh : tpl.description_en;
  const highlights = state.lang === "zh" ? tpl.highlights_zh : tpl.highlights_en;
  const cur = tpl.previews[state.modalIdx] || tpl.previews[0];
  const label = state.lang === "zh" ? cur.label_zh : cur.label_en;
  const v = voteInfo(tpl);
  const fullPng = tpl.extra?tpl.preview:`${state.data.repo_url}/blob/main/${cur.png}`;
  const path = tpl.directory+(tpl.work_dir==="."?"":"/"+tpl.work_dir);
  const cmd = tpl.command ? "cd '"+path.replaceAll("'","'\\''")+"' && "+tpl.command : ui("待检查编译环境，暂不提供命令。","Check dependencies first.");
  const archive = tpl.directory.startsWith("bundles/");
  const srcBox = tpl.origin === "original"
    ? `<div class="m-source-box">${icon("shield")}<span>${t.original} · ${tpl.author}</span></div>`
    : `<div class="m-source-box">${icon("link")}<span>${t.upstreamLabel}:</span><a href="${tpl.upstream_url}" target="_blank" rel="noopener">${tpl.upstream_url}</a>${icon("external")}</div>`;

  $("modalContent").innerHTML = `
    <div class="modal-grid">
      <div>
        <div class="gal-stage">
          <button class="gal-btn prev" id="galPrev" aria-label="Previous">${icon("chevron-left")}</button>
          <img src="./${cur.webp}" alt="${label}" />
          <button class="gal-btn next" id="galNext" aria-label="Next">${icon("chevron-right")}</button>
        </div>
        <div class="gal-meta">
          <span>${state.modalIdx + 1} / ${tpl.previews.length} · ${label}</span>
          <a class="ext-anchor" href="${fullPng}" target="_blank" rel="noopener">${t.openFull}${icon("external")}</a>
        </div>
        <div class="gal-thumbs">
          ${tpl.previews.map((p, i) => `
            <button class="gal-thumb ${i === state.modalIdx ? "active" : ""}" data-idx="${i}" title="${state.lang === "zh" ? p.label_zh : p.label_en}">
              <img src="./${p.webp}" alt="" loading="lazy"/>
            </button>
          `).join("")}
        </div>
      </div>

      <div class="m-info">
        <h2 id="modalTitle">${title}</h2>
        <p class="m-desc">${desc}</p>
        <div class="spec-meta-line">
          <span class="chip">${tpl.engine}</span>
          <span class="chip">${tpl.license}</span>
          <span class="chip">${tpl.pages||"—"} ${t.pagesUnit}</span>
          <span class="chip">${tpl.author}</span>
          <span class="chip">${tpl.status==="OK"?t.statusOk:t.statusWarn}</span>
        </div>

        ${srcBox}

        <div class="m-section">
          <h3>${t.compileCmd}</h3>
          <p class="m-desc">${ui("从仓库根目录运行。先检查源码和依赖。","From the repository root. Inspect dependencies first.")}</p>
          <div class="cmd-bar">
            <code id="commandText"></code>
            <button class="btn" id="copyCmdBtn" ${tpl.command?"":"hidden"}>${icon("copy")}<span>${t.copy}</span></button>
          </div>
        </div>

        <div class="m-section">
          <h3>${t.highlights}</h3>
          <ul class="m-highlights">${highlights.map((h) => `<li>${h}</li>`).join("")}</ul>
        </div>

        <div class="m-actions">
          ${saveButton(tpl)}
          <button class="btn" id="permalink">${ui("复制链接","Copy link")}</button>
          <button class="btn" id="prompt">${ui("复制 AI 提示词","AI prompt")}</button>
          <a class="btn primary" href="${tpl.source}" target="_blank" rel="noopener">${ui("入口源码","Source file")}</a>
          ${archive?`<a class="btn primary" href="./downloads/${tpl.id}.zip" download>${ui("下载此文档","Download")} ZIP</a>`:""}
          <a class="btn primary" ${tpl.extra?"hidden":""} href="${v.issueUrl}" target="_blank" rel="noopener">${icon("thumbs-up")}<span>${t.voteOnGh} (${v.count})</span></a>
          <a class="btn" href="${tpl.readme_url}" target="_blank" rel="noopener">${icon("terminal")}<span>${t.guideBtn}</span></a>
          <a class="btn" ${tpl.extra?"hidden":""} href="${tpl.showcase_url}" target="_blank" rel="noopener">${icon("eye")}<span>${t.showcaseBtn}</span></a>
          <a class="btn" href="${tpl.folder_url}" target="_blank" rel="noopener">${icon("external")}<span>${t.folderBtn}</span></a>
        </div>
      </div>
    </div>
  `;

  $("galPrev").addEventListener("click", () => {
    state.modalIdx = (state.modalIdx - 1 + tpl.previews.length) % tpl.previews.length;
    renderModal();
  });
  $("galNext").addEventListener("click", () => {
    state.modalIdx = (state.modalIdx + 1) % tpl.previews.length;
    renderModal();
  });
  $("modalContent").querySelectorAll(".gal-thumb").forEach((b) => {
    b.addEventListener("click", () => {
      state.modalIdx = Number(b.dataset.idx);
      renderModal();
    });
  });
  $("commandText").textContent=cmd;
  if (archive) {
    const note=document.createElement("p");
    note.className="m-desc";
    note.textContent=ui("独立 ZIP 解压后，进入 "+tpl.work_dir+" 目录，跳过命令最前面的 cd 步骤。请保留共享宏包并核对示例图和字体。",
      "After extracting the ZIP, enter "+tpl.work_dir+" and skip the initial cd. Keep shared packages and check images and fonts.");
    $("commandText").parentElement.after(note);
  }
  $("copyCmdBtn").onclick=()=>copyText(cmd);
  $("permalink").onclick=()=>copyText(tpl.link);
  $("prompt").onclick=()=>copyText(ui(
    `用 tex-index 获取「${title}」(${tpl.id})，入口 ${tpl.source}，引擎 ${tpl.engine}，许可 ${tpl.license}，验证状态 ${tpl.status}。先检查依赖与授权，保留署名，复制到新目录并按我的内容改写。不要执行来源不明的脚本。`,
    `Use tex-index to adapt ${title} (${tpl.id}). Entry ${tpl.source}, ${tpl.engine}, ${tpl.license}, build ${tpl.status}. Inspect dependencies and licenses. Keep attribution, copy into a fresh directory and avoid untrusted scripts.`));
  if(tpl.previews.length===1) $("modalContent").querySelectorAll(".gal-btn,.gal-thumbs").forEach(x=>x.hidden=true);
  if(!tpl.preview) $("modalContent").querySelector(".gal-meta").hidden=true;
}

async function fetchLiveVotes() {
  const t = tr();
  $("syncDot").classList.remove("live");
  $("syncText").textContent = t.syncing;
  try {
    const votes = {};
    const endpoint = `https://api.github.com/repos/${state.data.repo_owner}/${state.data.repo_name}/issues`;
    const readPages = async (path, field, key) => {
      const pending = new Map(state.data.templates.filter(t => Number.isInteger(t[field]))
        .map(t => [t[field], t]));
      for (let page = 1; pending.size; page++) {
        const res = await fetch(`${endpoint}${path}per_page=100&page=${page}`,
          { headers: { Accept: "application/vnd.github+json" } });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const items = await res.json();
        if (!Array.isArray(items)) throw new Error("Invalid vote data");
        for (const item of items) {
          const tpl = pending.get(item[key]);
          if (!tpl || item.pull_request) continue;
          const comment = field === "vote_comment_id";
          const number = comment ? 66 : item.number;
          const anchor = comment ? `#issuecomment-${item.id}` : "";
          votes[tpl.id] = {
            count: item.reactions?.["+1"] || 0, issueNumber: number,
            issueUrl: `https://github.com/${state.data.repo_owner}/${state.data.repo_name}/issues/${number}${anchor}`,
          };
          pending.delete(item[key]);
        }
        if (items.length < 100) break;
      }
      if (pending.size) throw new Error("Incomplete vote data");
    };
    await Promise.all([
      readPages("?labels=template-vote&state=all&", "vote_issue_number", "number"),
      readPages("/66/comments?", "vote_comment_id", "id"),
    ]);
    // A failed later page must never replace a complete leaderboard with partial data.
    state.votes = votes;
    const count = Object.keys(votes).length;
    $("syncDot").classList.add("live");
    $("syncText").textContent = t.synced(count);
    renderKPIs();
    renderGallery();
    if(state.view==="leaderboard") renderLeaderboard();
  } catch {
    $("syncText").textContent = t.syncFail;
  }
}

function switchView(view) {
  state.view = view;
  $("navGallery").classList.toggle("active", view === "gallery");
  $("navLeaderboard").classList.toggle("active", view === "leaderboard");
  $("navCollections").classList.toggle("active", view === "collections");
  $("navSources").classList.toggle("active", view === "sources");
  $("galleryView").classList.toggle("hidden", view !== "gallery");
  $("leaderboardView").classList.toggle("hidden", view !== "leaderboard");
  $("collectionsView").classList.toggle("hidden", view !== "collections");
  $("sourcesView").classList.toggle("hidden", view !== "sources");
  if (view === "leaderboard") renderLeaderboard();
  if (view === "collections") renderCollections();
  if (view === "sources") renderSources();
}

function closeMobileSidebar() {
  $("sidebar").classList.remove("open");
  $("sidebarBackdrop").classList.add("hidden");
}

async function init() {
  hydrateStaticIcons();
  applyTheme();
  const [res, colRes, index] = await Promise.all([fetch("./data/templates.json"), fetch("./data/collections.json"),fetch("./data/entries.json")]);
  state.data = await res.json();
  if (colRes.ok) state.collections = await colRes.json();
  loadIndex(await index.json());
  applyI18n();
  startControls();

  renderKPIs();
  renderCategoryList();
  renderGallery();


  $("navGallery").addEventListener("click", () => { switchView("gallery"); closeMobileSidebar(); });
  $("navLeaderboard").addEventListener("click", () => { switchView("leaderboard"); closeMobileSidebar(); });
  $("navCollections").addEventListener("click", () => { switchView("collections"); closeMobileSidebar(); });
  $("navSources").addEventListener("click", () => { switchView("sources"); closeMobileSidebar(); });
  $("brandHome").addEventListener("click", (e) => { e.preventDefault(); switchView("gallery"); });

  $("menuBtn").addEventListener("click", () => {
    $("sidebar").classList.add("open");
    $("sidebarBackdrop").classList.remove("hidden");
  });
  $("sidebarClose").addEventListener("click", closeMobileSidebar);
  $("sidebarBackdrop").addEventListener("click", closeMobileSidebar);

  $("modeCards").addEventListener("click", () => { state.display = "cards"; localStorage.setItem("lth_display", "cards"); renderGallery(); });
  $("modeList").addEventListener("click", () => { state.display = "list"; localStorage.setItem("lth_display", "list"); renderGallery(); });

  $("langToggle").addEventListener("click", () => {
    state.lang = state.lang === "zh" ? "en" : "zh";
    localStorage.setItem("lth_lang", state.lang);
    applyI18n();
    renderKPIs();
    renderCategoryList();
    renderGallery();
    switchView(state.view);
    if (state.modalTpl) renderModal();
  });

  $("themeToggle").addEventListener("click", () => {
    state.theme = state.theme === "dark" ? "light" : "dark";
    localStorage.setItem("lth_theme", state.theme);
    applyTheme();
  });

  $("searchInput").addEventListener("input", (e) => { state.query = e.target.value; switchView("gallery"); renderGallery(); });
  $("engineFilter").addEventListener("change", (e) => { state.engine = e.target.value; switchView("gallery"); renderGallery(); });
  $("langFilter").addEventListener("change", (e) => { state.docLang = e.target.value; switchView("gallery"); renderGallery(); });
  $("licenseFilter").addEventListener("change", (e) => { state.license = e.target.value; switchView("gallery"); renderGallery(); });
  $("sortSelect").addEventListener("change", (e) => { state.sort = e.target.value; renderGallery(); });
  $("resetFiltersBtn").addEventListener("click", () => {
    state.group="all"; state.saved=false; state.verified=false; switchView("gallery");
    state.category = "all"; state.engine = "all"; state.docLang = "all"; state.license = "all"; state.query = "";
    $("searchInput").value = "";
    applyI18n();
    renderCategoryList();
    renderGallery();
  });
  $("refreshVotesBtn").addEventListener("click", fetchLiveVotes);

  $("modalClose").addEventListener("click", closeModal);
  $("modalBackdrop").addEventListener("click", (e) => { if (e.target === $("modalBackdrop")) closeModal(); });

  document.addEventListener("keydown", (e) => {
    if (e.key === "/" && document.activeElement.tagName !== "INPUT" && !state.modalTpl) {
      e.preventDefault();
      $("searchInput").focus();
      return;
    }
    if (!state.modalTpl) return;
    if (e.key === "Escape") closeModal();
    if (e.key === "ArrowLeft") {
      state.modalIdx = (state.modalIdx - 1 + state.modalTpl.previews.length) % state.modalTpl.previews.length;
      renderModal();
    }
    if (e.key === "ArrowRight") {
      state.modalIdx = (state.modalIdx + 1) % state.modalTpl.previews.length;
      renderModal();
    }
  });

  fetchLiveVotes();
}

init().catch(err=>{
  console.error(err);
  $("heroDesc").textContent=ui("目录加载失败，请刷新页面重试。","Cannot load the index. Please refresh.");
});

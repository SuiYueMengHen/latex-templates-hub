const I18N = {
  zh: {
    brandSub: "精选开源模板库",
    tabBrowse: "模板库",
    tabLeaderboard: "🔥 投票榜",
    heroBadge: "MIT · 8 大分类 · 真实编译预览",
    heroTitle: "发现、预览并投票选出最实用的 LaTeX 模板",
    heroDesc:
      "收录全网高星开源模板与原创教材模板，每套均附 <strong>人类/AI 编译指南</strong> 与 <strong>多模块真实截图</strong>。投票数据实时同步自 GitHub Issues Reactions（👍）。",
    searchPlaceholder: "搜索模板名称、标签、作者、引擎...",
    allEngines: "全部引擎",
    allLangs: "全部语言",
    langZh: "中文",
    langBi: "中英双语",
    langEn: "英文",
    allLicenses: "全部协议",
    sortVotes: "按点赞票数",
    sortStars: "按 GitHub 星标",
    sortPages: "按示例页数",
    sortName: "按名称",
    allCats: "全部",
    statTpl: "精选模板",
    statCat: "分类",
    statShots: "模块截图",
    statVotes: "累计票数",
    showing: (n, total) => `当前显示 ${n} / ${total} 个模板`,
    syncing: "正在同步 GitHub 投票数据…",
    synced: (n) => `已同步 GitHub 实时票数（${n} 个投票 Issue）`,
    syncFail: "暂未连接到 GitHub API（显示本地缓存）",
    refresh: "刷新票数",
    empty: "没有找到匹配的模板，试试更换关键词或筛选条件。",
    shotsLabel: (n) => `${n} 张截图`,
    previewBtn: "查看详情",
    voteTitle: "前往 GitHub Issue 点 👍 为此模板投票",
    bookmarkSaved: "已收藏",
    bookmarkSave: "收藏",
    lbTitle: "🔥 模板人气点赞排行榜",
    lbSubtitle: "票数来自 GitHub Issues 的真实 👍 Reaction 计数，点击任意模板即可预览或投票。",
    catStatsTitle: "📊 分类分布与统计",
    catStatsSub: "按当前仓库收录模板与累计票数汇总",
    compileCmd: "快速编译命令",
    copy: "复制",
    copied: "已复制编译命令！",
    highlights: "核心特点",
    voteOnGh: "👍 在 GitHub 投票",
    guideBtn: "📖 使用/AI指南",
    showcaseBtn: "🖼️ 模块截图 README",
    folderBtn: "源码目录",
    upstreamBtn: "上游仓库",
    openFull: "查看大图 ↗",
    statusOk: "编译通过",
    statusWarn: "需额外宏包",
    votesUnit: "票",
    tplUnit: "套",
    pagesUnit: "页",
  },
  en: {
    brandSub: "Curated Open-Source Hub",
    tabBrowse: "Browse",
    tabLeaderboard: "🔥 Leaderboard",
    heroBadge: "MIT · 8 Categories · Verified Builds",
    heroTitle: "Discover, Preview & Vote on the Best LaTeX Templates",
    heroDesc:
      "Curated high-star open-source templates and original textbook styles. Every template includes a <strong>Human/AI Build Guide</strong> and <strong>real module screenshots</strong>. Votes sync live via GitHub Issues (👍).",
    searchPlaceholder: "Search templates, tags, authors, engines...",
    allEngines: "All Engines",
    allLangs: "All Languages",
    langZh: "Chinese",
    langBi: "Bilingual",
    langEn: "English",
    allLicenses: "All Licenses",
    sortVotes: "Most Voted",
    sortStars: "GitHub Stars",
    sortPages: "Page Count",
    sortName: "Name",
    allCats: "All",
    statTpl: "Templates",
    statCat: "Categories",
    statShots: "Screenshots",
    statVotes: "Total Votes",
    showing: (n, total) => `Showing ${n} of ${total} templates`,
    syncing: "Syncing live votes from GitHub…",
    synced: (n) => `Live votes synced (${n} GitHub vote issues)`,
    syncFail: "Could not reach GitHub API (showing cached data)",
    refresh: "Refresh",
    empty: "No templates match your filters. Try clearing your search.",
    shotsLabel: (n) => `${n} shots`,
    previewBtn: "Inspect",
    voteTitle: "React 👍 on GitHub Issue to vote for this template",
    bookmarkSaved: "Saved",
    bookmarkSave: "Save",
    lbTitle: "🔥 Community Vote Leaderboard",
    lbSubtitle: "Counts are fetched live from GitHub Issue 👍 reactions. Click any row to preview or vote.",
    catStatsTitle: "📊 Category Breakdown",
    catStatsSub: "Templates and cumulative votes per category",
    compileCmd: "Quick Compile Command",
    copy: "Copy",
    copied: "Compile command copied!",
    highlights: "Key Highlights",
    voteOnGh: "👍 Vote on GitHub",
    guideBtn: "📖 Human/AI Guide",
    showcaseBtn: "🖼️ Showcase README",
    folderBtn: "Source Folder",
    upstreamBtn: "Upstream Repo",
    openFull: "Open Full Image ↗",
    statusOk: "Build Verified",
    statusWarn: "Extra Pkg Needed",
    votesUnit: "votes",
    tplUnit: "tpl",
    pagesUnit: "p",
  },
};

const state = {
  lang: localStorage.getItem("lth_lang") || "zh",
  theme: localStorage.getItem("lth_theme") || "light",
  view: "browse",
  category: "all",
  engine: "all",
  docLang: "all",
  license: "all",
  sort: "votes",
  query: "",
  data: null,
  votes: {},        // templateId -> { count, issueUrl, issueNumber }
  bookmarks: new Set(JSON.parse(localStorage.getItem("lth_bookmarks") || "[]")),
  modalTpl: null,
  modalIdx: 0,
};

const $ = (id) => document.getElementById(id);
const t = () => I18N[state.lang];

function showToast(msg) {
  const el = $("toast");
  el.textContent = msg;
  el.classList.remove("hidden");
  clearTimeout(showToast._timer);
  showToast._timer = setTimeout(() => el.classList.add("hidden"), 2000);
}

function applyTheme() {
  document.documentElement.dataset.theme = state.theme;
  $("themeToggle").textContent = state.theme === "dark" ? "☀️" : "🌙";
}

function applyStaticI18n() {
  const tr = t();
  document.documentElement.lang = state.lang === "zh" ? "zh-CN" : "en";
  $("brandSub").textContent = tr.brandSub;
  $("tabBrowse").textContent = tr.tabBrowse;
  $("tabLeaderboard").textContent = tr.tabLeaderboard;
  $("heroBadge").textContent = tr.heroBadge;
  $("heroTitle").textContent = tr.heroTitle;
  $("heroDesc").innerHTML = tr.heroDesc;
  $("searchInput").placeholder = tr.searchPlaceholder;
  $("langToggle").textContent = state.lang === "zh" ? "EN" : "中";
  $("refreshVotesBtn").textContent = tr.refresh;
  $("lbTitle").textContent = tr.lbTitle;
  $("lbSubtitle").textContent = tr.lbSubtitle;
  $("catStatsTitle").textContent = tr.catStatsTitle;
  $("catStatsSub").textContent = tr.catStatsSub;

  const setOpts = (sel, pairs) => {
    const cur = sel.value;
    sel.innerHTML = pairs.map(([v, label]) => `<option value="${v}">${label}</option>`).join("");
    sel.value = cur;
  };
  setOpts($("engineFilter"), [["all", tr.allEngines], ["XeLaTeX", "XeLaTeX"], ["pdfLaTeX", "pdfLaTeX"], ["LuaLaTeX", "LuaLaTeX"]]);
  setOpts($("langFilter"), [["all", tr.allLangs], ["zh", tr.langZh], ["bilingual", tr.langBi], ["en", tr.langEn]]);
  setOpts($("licenseFilter"), [["all", tr.allLicenses], ["MIT", "MIT"], ["LPPL-1.3c", "LPPL-1.3c"], ["Apache-2.0", "Apache-2.0"], ["CC-BY-SA-4.0", "CC-BY-SA-4.0"]]);
  setOpts($("sortSelect"), [["votes", tr.sortVotes], ["stars", tr.sortStars], ["pages", tr.sortPages], ["name", tr.sortName]]);
}

function getVoteInfo(tpl) {
  const live = state.votes[tpl.id];
  if (live) return live;
  const issueNum = tpl.vote_issue_number;
  const baseRepo = state.data.repo_url;
  return {
    count: 0,
    issueNumber: issueNum,
    issueUrl: issueNum
      ? `${baseRepo}/issues/${issueNum}`
      : `${baseRepo}/issues?q=is%3Aissue+label%3Atemplate-vote+${encodeURIComponent(tpl.id)}`,
  };
}

function renderHeroStats() {
  const tr = t();
  const tpls = state.data.templates;
  const totalShots = tpls.reduce((a, b) => a + b.previews.length, 0);
  const totalVotes = tpls.reduce((a, b) => a + (getVoteInfo(b).count || 0), 0);
  $("heroStats").innerHTML = `
    <div class="stat-card"><strong>${tpls.length}</strong><span>${tr.statTpl}</span></div>
    <div class="stat-card"><strong>${state.data.categories.length}</strong><span>${tr.statCat}</span></div>
    <div class="stat-card"><strong>${totalShots}</strong><span>${tr.statShots}</span></div>
    <div class="stat-card"><strong>${totalVotes}</strong><span>${tr.statVotes}</span></div>
  `;
}

function renderCategoryPills() {
  const tr = t();
  const tpls = state.data.templates;
  const pills = [
    `<button class="pill ${state.category === "all" ? "active" : ""}" data-cat="all">${tr.allCats} <span class="cnt">${tpls.length}</span></button>`,
  ];
  for (const cat of state.data.categories) {
    const cnt = tpls.filter((x) => x.category === cat.id).length;
    const label = state.lang === "zh" ? cat.name_zh : cat.name_en;
    pills.push(
      `<button class="pill ${state.category === cat.id ? "active" : ""}" data-cat="${cat.id}">${cat.icon} ${label} <span class="cnt">${cnt}</span></button>`
    );
  }
  $("categoryPills").innerHTML = pills.join("");
  $("categoryPills").querySelectorAll(".pill").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.category = btn.dataset.cat;
      renderCategoryPills();
      renderGrid();
    });
  });
}

function filteredTemplates() {
  const q = state.query.trim().toLowerCase();
  const list = state.data.templates.filter((tpl) => {
    if (state.category !== "all" && tpl.category !== state.category) return false;
    if (state.engine !== "all" && tpl.engine !== state.engine) return false;
    if (state.docLang !== "all" && tpl.lang !== state.docLang) return false;
    if (state.license !== "all" && tpl.license !== state.license) return false;
    if (q) {
      const hay = [
        tpl.name_zh, tpl.name_en, tpl.tagline_zh, tpl.tagline_en,
        tpl.description_zh, tpl.description_en, tpl.author, tpl.engine,
        tpl.license, ...(tpl.tags || []),
      ].join(" ").toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  list.sort((a, b) => {
    if (state.sort === "votes") {
      const dv = getVoteInfo(b).count - getVoteInfo(a).count;
      if (dv !== 0) return dv;
      return (b.stars || 0) - (a.stars || 0);
    }
    if (state.sort === "stars") return (b.stars || 0) - (a.stars || 0);
    if (state.sort === "pages") return (b.pages || 0) - (a.pages || 0);
    const na = state.lang === "zh" ? a.name_zh : a.name_en;
    const nb = state.lang === "zh" ? b.name_zh : b.name_en;
    return na.localeCompare(nb);
  });
  return list;
}

function renderGrid() {
  const tr = t();
  const items = filteredTemplates();
  const catMap = Object.fromEntries(state.data.categories.map((c) => [c.id, c]));
  $("resultCount").textContent = tr.showing(items.length, state.data.templates.length);

  if (!items.length) {
    $("templateGrid").innerHTML = "";
    $("emptyState").textContent = tr.empty;
    $("emptyState").classList.remove("hidden");
    return;
  }
  $("emptyState").classList.add("hidden");

  $("templateGrid").innerHTML = items.map((tpl) => {
    const cat = catMap[tpl.category];
    const title = state.lang === "zh" ? tpl.name_zh : tpl.name_en;
    const desc = state.lang === "zh" ? tpl.tagline_zh : tpl.tagline_en;
    const catLabel = state.lang === "zh" ? cat.name_zh : cat.name_en;
    const v = getVoteInfo(tpl);
    const statusCls = tpl.compile_status === "verified" ? "ok" : "warn";
    const statusTxt = tpl.compile_status === "verified" ? tr.statusOk : tr.statusWarn;
    const starTxt = tpl.stars > 0 ? `⭐ ${tpl.stars.toLocaleString()}` : (state.lang === "zh" ? "原创" : "Original");

    return `
      <article class="card" data-id="${tpl.id}">
        <div class="card-preview" data-open="${tpl.id}">
          <span class="cat-chip">${cat.icon} ${catLabel}</span>
          <img src="./${tpl.cover_webp}" alt="${title}" loading="lazy" />
          <span class="shot-count">${tr.shotsLabel(tpl.previews.length)}</span>
        </div>
        <div class="card-body">
          <h3 class="card-title" data-open="${tpl.id}">${title}</h3>
          <p class="card-desc">${desc}</p>
          <div class="meta-row">
            <span class="badge engine">${tpl.engine}</span>
            <span class="badge">${tpl.license}</span>
            <span class="badge ${statusCls}">${statusTxt}</span>
            <span class="badge">${starTxt}</span>
          </div>
          <div class="card-actions">
            <a class="btn vote-btn" href="${v.issueUrl}" target="_blank" rel="noopener" title="${tr.voteTitle}">
              👍 <span>${v.count}</span>
            </a>
            <div class="action-group">
              <button class="btn" data-open="${tpl.id}">${tr.previewBtn}</button>
              <a class="btn primary" href="${tpl.readme_url}" target="_blank" rel="noopener">README</a>
            </div>
          </div>
        </div>
      </article>
    `;
  }).join("");

  $("templateGrid").querySelectorAll("[data-open]").forEach((el) => {
    el.addEventListener("click", () => openModal(el.dataset.open));
  });
}

function renderLeaderboard() {
  const tr = t();
  const catMap = Object.fromEntries(state.data.categories.map((c) => [c.id, c]));
  const sorted = [...state.data.templates].sort((a, b) => {
    const dv = getVoteInfo(b).count - getVoteInfo(a).count;
    return dv !== 0 ? dv : (b.stars || 0) - (a.stars || 0);
  });
  const maxVotes = Math.max(1, ...sorted.map((tpl) => getVoteInfo(tpl).count));

  $("leaderboardList").innerHTML = sorted.map((tpl, i) => {
    const medal = i === 0 ? "🥇" : i === 1 ? "🥈" : i === 2 ? "🥉" : `#${i + 1}`;
    const v = getVoteInfo(tpl);
    const title = state.lang === "zh" ? tpl.name_zh : tpl.name_en;
    const cat = catMap[tpl.category];
    const pct = Math.max(6, Math.round((v.count / maxVotes) * 100));
    return `
      <div class="lb-row" data-open="${tpl.id}">
        <div class="lb-rank">${medal}</div>
        <img class="lb-thumb" src="./${tpl.cover_webp}" alt="${title}" loading="lazy" />
        <div class="lb-info">
          <strong>${title}</strong>
          <small>${cat.icon} ${state.lang === "zh" ? cat.name_zh : cat.name_en} · ${tpl.engine} · ${tpl.license}</small>
          <div class="lb-bar-wrap"><div class="lb-bar" style="width:${pct}%"></div></div>
        </div>
        <div class="lb-votes">👍 ${v.count}</div>
      </div>
    `;
  }).join("");

  $("leaderboardList").querySelectorAll("[data-open]").forEach((el) => {
    el.addEventListener("click", () => openModal(el.dataset.open));
  });

  // Category breakdown
  const maxCat = Math.max(1, ...state.data.categories.map((c) => state.data.templates.filter((x) => x.category === c.id).length));
  $("categoryBreakdown").innerHTML = state.data.categories.map((c) => {
    const list = state.data.templates.filter((x) => x.category === c.id);
    const votes = list.reduce((a, b) => a + getVoteInfo(b).count, 0);
    const pct = Math.round((list.length / maxCat) * 100);
    return `
      <div class="cat-bar-item">
        <div class="cat-bar-head">
          <span>${c.icon} ${state.lang === "zh" ? c.name_zh : c.name_en}</span>
          <span>${list.length} ${tr.tplUnit} · 👍 ${votes}</span>
        </div>
        <div class="cat-bar-track"><div class="cat-bar-fill" style="width:${pct}%"></div></div>
      </div>
    `;
  }).join("");
}

function openModal(id) {
  const tpl = state.data.templates.find((x) => x.id === id);
  if (!tpl) return;
  state.modalTpl = tpl;
  state.modalIdx = 0;
  renderModal();
  $("modalBackdrop").classList.remove("hidden");
  document.body.style.overflow = "hidden";
}

function closeModal() {
  state.modalTpl = null;
  $("modalBackdrop").classList.add("hidden");
  document.body.style.overflow = "";
}

function renderModal() {
  const tpl = state.modalTpl;
  if (!tpl) return;
  const tr = t();
  const title = state.lang === "zh" ? tpl.name_zh : tpl.name_en;
  const desc = state.lang === "zh" ? tpl.description_zh : tpl.description_en;
  const highlights = state.lang === "zh" ? tpl.highlights_zh : tpl.highlights_en;
  const curPrev = tpl.previews[state.modalIdx] || tpl.previews[0];
  const prevLabel = state.lang === "zh" ? curPrev.label_zh : curPrev.label_en;
  const v = getVoteInfo(tpl);
  const fullPngUrl = `${state.data.repo_url}/blob/main/${curPrev.png}`;

  $("modalContent").innerHTML = `
    <div class="modal-layout">
      <div>
        <div class="gallery-main">
          <button class="gal-nav prev" id="galPrev" aria-label="Previous">‹</button>
          <img src="./${curPrev.webp}" alt="${prevLabel}" />
          <button class="gal-nav next" id="galNext" aria-label="Next">›</button>
        </div>
        <div class="gal-caption">
          <span>${state.modalIdx + 1} / ${tpl.previews.length} · ${prevLabel}</span>
          <a href="${fullPngUrl}" target="_blank" rel="noopener" style="color:var(--accent);font-weight:600">${tr.openFull}</a>
        </div>
        <div class="gal-thumbs">
          ${tpl.previews.map((p, i) => `
            <button class="gal-thumb ${i === state.modalIdx ? "active" : ""}" data-idx="${i}" title="${state.lang === "zh" ? p.label_zh : p.label_en}">
              <img src="./${p.webp}" alt="" loading="lazy" />
            </button>
          `).join("")}
        </div>
      </div>

      <div class="modal-info">
        <h2>${title}</h2>
        <p class="modal-sub">${desc}</p>
        <div class="meta-row">
          <span class="badge engine">${tpl.engine}</span>
          <span class="badge">${tpl.license}</span>
          <span class="badge">${tpl.pages} ${tr.pagesUnit}</span>
          <span class="badge">${tpl.author}</span>
        </div>

        <div class="modal-section">
          <h3>${tr.compileCmd}</h3>
          <div class="code-box">
            <code>cd ${tpl.id}${tpl.work_dir !== "." ? "/" + tpl.work_dir : ""} && ${tpl.compile_cmd}</code>
            <button class="btn" id="copyCmdBtn">${tr.copy}</button>
          </div>
        </div>

        <div class="modal-section">
          <h3>${tr.highlights}</h3>
          <ul class="highlights">${highlights.map((h) => `<li>${h}</li>`).join("")}</ul>
        </div>

        <div class="modal-links">
          <a class="btn primary" href="${v.issueUrl}" target="_blank" rel="noopener">${tr.voteOnGh} (${v.count})</a>
          <a class="btn" href="${tpl.readme_url}" target="_blank" rel="noopener">${tr.guideBtn}</a>
          <a class="btn" href="${tpl.showcase_url}" target="_blank" rel="noopener">${tr.showcaseBtn}</a>
          <a class="btn" href="${tpl.folder_url}" target="_blank" rel="noopener">${tr.folderBtn}</a>
          ${tpl.origin !== "original" ? `<a class="btn" href="${tpl.upstream_url}" target="_blank" rel="noopener">${tr.upstreamBtn} ↗</a>` : ""}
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
  $("copyCmdBtn").addEventListener("click", async () => {
    const cmd = `cd ${tpl.id}${tpl.work_dir !== "." ? "/" + tpl.work_dir : ""} && ${tpl.compile_cmd}`;
    try {
      await navigator.clipboard.writeText(cmd);
      showToast(tr.copied);
    } catch {
      showToast(cmd);
    }
  });
}

async function fetchLiveVotes() {
  const tr = t();
  $("syncDot").classList.remove("live");
  $("syncText").textContent = tr.syncing;
  const { repo_owner, repo_name } = state.data;
  try {
    const res = await fetch(
      `https://api.github.com/repos/${repo_owner}/${repo_name}/issues?labels=template-vote&state=all&per_page=100`,
      { headers: { Accept: "application/vnd.github+json" } }
    );
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const issues = await res.json();
    let matched = 0;
    for (const iss of issues) {
      // Convention: issue title starts with "[Vote] <cat>/<slug>"
      const m = iss.title.match(/\[Vote\]\s*([a-z0-9-]+\/[a-z0-9-]+)/i);
      if (m) {
        const tid = m[1];
        state.votes[tid] = {
          count: (iss.reactions && iss.reactions["+1"]) || 0,
          issueNumber: iss.number,
          issueUrl: iss.html_url,
        };
        matched++;
      }
    }
    $("syncDot").classList.add("live");
    $("syncText").textContent = tr.synced(matched);
    renderHeroStats();
    renderGrid();
    renderLeaderboard();
  } catch (err) {
    console.warn("GitHub vote sync unavailable:", err);
    $("syncText").textContent = tr.syncFail;
  }
}

function switchView(view) {
  state.view = view;
  $("tabBrowse").classList.toggle("active", view === "browse");
  $("tabLeaderboard").classList.toggle("active", view === "leaderboard");
  $("browseView").classList.toggle("hidden", view !== "browse");
  $("leaderboardView").classList.toggle("hidden", view !== "leaderboard");
  if (view === "leaderboard") renderLeaderboard();
}

async function init() {
  applyTheme();
  applyStaticI18n();

  const res = await fetch("./data/templates.json");
  state.data = await res.json();
  $("repoLink").href = state.data.repo_url;

  renderHeroStats();
  renderCategoryPills();
  renderGrid();
  renderLeaderboard();

  // Events
  $("tabBrowse").addEventListener("click", () => switchView("browse"));
  $("tabLeaderboard").addEventListener("click", () => switchView("leaderboard"));
  $("brandHome").addEventListener("click", (e) => { e.preventDefault(); switchView("browse"); });

  $("langToggle").addEventListener("click", () => {
    state.lang = state.lang === "zh" ? "en" : "zh";
    localStorage.setItem("lth_lang", state.lang);
    applyStaticI18n();
    renderHeroStats();
    renderCategoryPills();
    renderGrid();
    renderLeaderboard();
    if (state.modalTpl) renderModal();
  });

  $("themeToggle").addEventListener("click", () => {
    state.theme = state.theme === "dark" ? "light" : "dark";
    localStorage.setItem("lth_theme", state.theme);
    applyTheme();
  });

  $("searchInput").addEventListener("input", (e) => { state.query = e.target.value; renderGrid(); });
  $("engineFilter").addEventListener("change", (e) => { state.engine = e.target.value; renderGrid(); });
  $("langFilter").addEventListener("change", (e) => { state.docLang = e.target.value; renderGrid(); });
  $("licenseFilter").addEventListener("change", (e) => { state.license = e.target.value; renderGrid(); });
  $("sortSelect").addEventListener("change", (e) => { state.sort = e.target.value; renderGrid(); });
  $("refreshVotesBtn").addEventListener("click", fetchLiveVotes);

  $("modalClose").addEventListener("click", closeModal);
  $("modalBackdrop").addEventListener("click", (e) => {
    if (e.target === $("modalBackdrop")) closeModal();
  });
  document.addEventListener("keydown", (e) => {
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

init();

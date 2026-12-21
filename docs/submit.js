const repo = "https://github.com/SuiYueMengHen/latex-templates-hub";
const $ = (id) => document.getElementById(id);
const form = $("submission"),
  fields = form.elements;
const encode = (bytes) => btoa(Array.from(bytes, (b) => String.fromCharCode(b)).join(""));
const utf8 = (text) => new TextEncoder().encode(text);
let revision = 0;

function reset() {
  revision++;
  $("ready").hidden = true;
  $("issue").removeAttribute("href");
  $("draft").value = $("status").textContent = "";
  fields.source.required = fields.origin.value !== "original";
}
form.addEventListener("input", reset);
$("file").addEventListener("change", () => {
  reset();
  const file = $("file").files[0];
  if (file && /\.tex$/i.test(file.name)) fields.entry.value = file.name;
});
reset();

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  reset();
  const current = revision;
  try {
    const meta = Object.fromEntries(
      [...new FormData(form)].filter(([k]) => k).map(([k, v]) => [k, v.trim()]),
    );
    for (const [key, value] of Object.entries(meta)) {
      if (
        (!value && key !== "source") ||
        /[\u0000-\u0009\u000b-\u001f\u007f\u202a-\u202e\u2066-\u2069]/.test(value)
      )
        throw Error("请补全必填字段并去掉控制字符。");
    }
    if (meta.source) {
      const url = new URL(meta.source);
      if (url.protocol !== "https:" || url.username || url.password)
        throw Error("来源须为不带认证信息的 HTTPS 链接。");
    }
    if (
      !/\.tex$/i.test(meta.entry) ||
      meta.entry.split("/").some((p) => !p || p.startsWith(".") || /[\\:*?"<>|]/.test(p))
    )
      throw Error("请填写有效的相对路径，例如 project/main.tex。");
    const file = $("file").files[0];
    const zip = /\.zip$/i.test(file.name);
    if (!file.size || file.size > 8 * 1024 * 1024 || (!zip && !/\.tex$/i.test(file.name)))
      throw Error("请选择不超过 8 MiB 的 .tex 或 .zip 文件。");
    if (!zip && file.size > 26000) throw Error("单文件较大，请打包成 ZIP 后选择。");
    const bytes = new Uint8Array(await file.arrayBuffer());
    if (zip && (bytes[0] !== 80 || bytes[1] !== 75 || bytes[2] !== 3 || bytes[3] !== 4))
      throw Error("ZIP 格式无效或压缩包为空。");
    if (!zip) {
      if (meta.entry !== file.name) throw Error("单文件的入口应与文件名相同。");
      new TextDecoder("utf-8", { fatal: true }).decode(bytes);
      if (bytes.includes(0)) throw Error("请提供 UTF-8 文本。");
    }
    const digest = await crypto.subtle.digest("SHA-256", bytes);
    if (current !== revision) return;
    meta.sha256 = [...new Uint8Array(digest)].map((x) => x.toString(16).padStart(2, "0")).join("");
    meta.kind = zip ? "zip" : "tex";
    if (!zip) meta.content = encode(bytes);
    const summary = [
      meta.title + " / " + meta.author,
      fields.origin.selectedOptions[0].text + " · " + meta.license,
      meta.source || "本人原创",
      meta.category + " · " + meta.engine + " · " + meta.entry,
      meta.description,
      "我确认有权按上述许可公开分享，已移除隐私信息。",
      "SHA-256 " + meta.sha256,
    ].join("\n");
    const body =
      "## TeX Index 投稿\n\n    " +
      summary.replaceAll("\n", "\n    ") +
      "\n\n<!-- TEXINDEX1=" +
      encode(utf8(JSON.stringify(meta))) +
      " -->\n\n" +
      (zip
        ? "请在下方附上原 ZIP，等待上传完成后再提交。\n\n"
        : "已内嵌单文件源码，审核时请保留完整注释。");
    const target = new URL(repo + "/issues/new");
    target.searchParams.set("title", "[投稿] " + meta.title);
    target.searchParams.set("body", body);
    const long = target.href.length > 6200;
    if (long) target.searchParams.delete("body");
    $("issue").href = target.href;
    $("summary").textContent = summary;
    $("draft").value = body;
    $("next").textContent =
      (long
        ? "草稿较长，请先复制下方完整内容并粘贴至 GitHub 正文。"
        : "草稿已预填，请保留正文中的机器可读注释。") +
      (zip
        ? "在 GitHub 正文末尾拖入刚才选择的同一份 ZIP，上传完成后再点击提交。"
        : "单文件已包含在草稿中，无需附加文件。");
    $("ready").hidden = false;
    $("ready").querySelector("details").open = long;
    $("issue").textContent = long ? "打开 GitHub 并粘贴草稿" : "在 GitHub 确认公开投稿";
    $("ready").scrollIntoView({ block: "nearest" });
  } catch (e) {
    $("status").textContent = e.message;
  }
});

async function community() {
  const list = $("published");
  try {
    const response = await fetch("./data/community.json");
    const contributions = await response.json();
    if (!contributions.length) list.textContent = "还没有合并的社区投稿。欢迎分享第一份模板。";
    for (const x of contributions) {
      if (!Number.isSafeInteger(x.issue) || x.issue < 1) continue;
      const card = document.createElement("article");
      const title = document.createElement("h3");
      title.textContent = x.title;
      const info = document.createElement("p");
      info.textContent =
        [x.author, x.category, x.engine, x.license, x.entry].join(" · ") + "\n" + x.description;
      const source = document.createElement("a"),
        review = document.createElement("a");
      source.href = repo + "/tree/main/community/issue-" + x.issue;
      source.textContent = "打开源文件";
      review.href = repo + "/issues/" + x.issue;
      review.textContent = "投稿 #" + x.issue;
      card.append(title, info, source, "　", review);
      list.append(card);
    }
  } catch {
    list.textContent = "社区目录加载失败，请刷新重试。";
  }
}
community();

import { cp, mkdir, readFile, readdir, rm, writeFile } from 'node:fs/promises';
import { basename, dirname, join, posix, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import MarkdownIt from 'markdown-it';
import { tex } from '@mdit/plugin-tex';
import katex from 'katex';

const project = dirname(fileURLToPath(import.meta.url));
const root = resolve(project, '..');
const out = join(project, 'dist');
const chaptersDirectory = join(root, 'Chapters');
const repo = 'https://github.com/Sebastian6848/AI-Infra-Tutorial';
const site = 'https://sebastian6848.github.io/AI-Infra-Tutorial/';
const name = 'AI Infra 学习教程';
const intro = '从模型结构算出计算量、显存与数据搬移量，再用这些数字解释大模型训练与推理的性能瓶颈。';
const labels = {
  1: ['基础与定量分析', '用算力、容量、带宽与延迟估算一次模型执行的上限。'],
  2: ['模型架构', '理解 Transformer、Prefill、Decode、KV Cache 和 MoE 的资源消耗。'],
  3: ['推理与训练负载', '把突发流量、多轮 Agent、训练与强化学习的成本算进同一本账。'],
  4: ['加速器架构', '从矩阵单元、存储层级、数据搬移和互联解释加速器的性能。'],
  5: ['算子与运行时', '沿着算子、编译和运行时理解软件侧的优化。'],
  6: ['超节点'], 7: ['数据中心网络'], 8: ['推理优化'], 9: ['分布式推理'],
  10: ['训练系统', '从训练状态分片、重计算和流水调度到数据输入、检查点与强化学习闭环。'],
  11: ['资源调度与运行环境', '协同安排模型服务、工具与沙箱，分析环境复用、隔离、调度和故障恢复。'],
  12: ['端边云协同', '结合链路、设备、状态复用与恢复成本，选择端侧、边缘和云端的协作方式。'],
};

const md = new MarkdownIt({ html: false, linkify: true }).use(tex, {
  allowInlineWithSpace: true,
  render(content, displayMode) {
    return katex.renderToString(content, { displayMode, strict: 'ignore', throwOnError: false });
  },
});
const escape = md.utils.escapeHtml;
const figures = new Set();
const searchIndex = [];
const chapters = (await readdir(chaptersDirectory)).flatMap(file => {
  const match = /^第\s*(\d+)\s*章[：:](.+)\.md$/.exec(file);
  if (!match) return [];
  const number = Number(match[1]);
  const title = match[2];
  const [label, description] = labels[number] ?? [];
  return [{ file, number, title, label: label ?? title, description: description ?? title,
    slug: `chapter-${String(number).padStart(2, '0')}` }];
}).sort((a, b) => a.number - b.number);
if (!chapters.length || new Set(chapters.map(chapter => chapter.number)).size !== chapters.length) {
  throw new Error('Expected at least one Markdown chapter and unique chapter numbers.');
}
const byFile = new Map(chapters.map(chapter => [chapter.file, chapter]));

const standardFence = md.renderer.rules.fence;
md.renderer.rules.fence = (tokens, index, options, env, renderer) => {
  const token = tokens[index];
  if (token.info.trim() === 'mermaid') {
    return `<figure class="diagram"><pre class="mermaid">${escape(token.content)}</pre></figure>\n`;
  }
  return standardFence(tokens, index, options, env, renderer);
};

const standardRenderToken = md.renderer.renderToken.bind(md.renderer);
md.renderer.rules.table_open = (tokens, index, options) =>
  '<div class="table-scroll" tabindex="0" role="region" aria-label="数据表">' +
  standardRenderToken(tokens, index, options);
md.renderer.rules.table_close = (tokens, index, options) =>
  standardRenderToken(tokens, index, options) + '</div>\n';

function plain(inline) {
  return inline.children.map(token =>
    token.type.endsWith('break') ? ' ' : (token.content || '')
  ).join('').replace(/\s+/g, ' ').trim();
}

function localFigure(source) {
  const path = posix.normalize(decodeURIComponent(source));
  if (!path.startsWith('figures/')) throw new Error(`Unexpected chapter image: ${source}`);
  figures.add(path);
  return '../media/' + path.split('/').map(encodeURIComponent).join('/');
}

function renderChapter(chapter, source) {
  const env = {};
  let tokens = md.parse(source, env);
  const lines = source.split(/\r?\n/);
  const tableEnds = [];
  for (const token of tokens) {
    if (token.type !== 'table_open') continue;
    const [start, end] = token.map;
    for (let line = start + 2; line < end; line++) {
      if (!/(?<!\\)\|/.test(lines[line])) {
        tableEnds.push(line);
        break;
      }
    }
  }
  // Some table notes start immediately after the last row. Give them the full text width.
  for (const line of tableEnds.reverse()) {
    lines.splice(line, 0, lines[line].match(/^\s*(?:>\s*)+/)?.[0].trimEnd() ?? '');
  }
  if (tableEnds.length) tokens = md.parse(lines.join('\n'), env);
  if (tokens[0]?.type === 'heading_open' && tokens[0].tag === 'h1') tokens.splice(0, 3);
  const outline = [];
  const anchors = new Set();
  const lead = { title: chapter.title, chapter: chapter.label, url: chapter.slug + '/', text: '' };
  searchIndex.push(lead);
  let active = lead;

  for (let index = 0; index < tokens.length; index++) {
    const token = tokens[index];
    if (token.type === 'heading_open') {
      const title = plain(tokens[index + 1]);
      const number = /^\d+(?:\.\d+)+(?=\s)/.exec(title);
      const base = number ? 'section-' + number[0].replaceAll('.', '-') :
        title.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '') || 'section';
      let id = base;
      for (let suffix = 2; anchors.has(id); suffix++) id = `${base}-${suffix}`;
      anchors.add(id);
      token.attrSet('id', id);
      outline.push({ id, title, depth: Number(token.tag[1]) });
      active = { title, chapter: chapter.label, url: chapter.slug + '/#' + encodeURIComponent(id), text: '' };
      searchIndex.push(active);
      index += 2;
      continue;
    }
    if (token.type === 'blockquote_open' && tokens[index + 2]?.type === 'inline') {
      const inline = tokens[index + 2];
      const first = inline.children[0];
      const alert = /^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]$/.exec(first?.content ?? '');
      if (alert && inline.children[1]?.type.endsWith('break')) {
        token.attrJoin('class', 'callout ' + alert[1].toLowerCase());
        inline.children.splice(0, 2);
      }
    }
    if (token.type !== 'inline') continue;
    active.text += (active.text ? ' ' : '') + plain(token);
    for (const inline of token.children) {
      if (inline.type === 'image' && !/^[a-z]+:/i.test(inline.attrGet('src'))) {
        inline.attrSet('src', localFigure(inline.attrGet('src')));
        inline.attrSet('loading', 'lazy');
        inline.attrSet('decoding', 'async');
      } else if (inline.type === 'link_open') {
        const href = inline.attrGet('href');
        const [path, fragment] = href.split('#');
        const target = byFile.get(decodeURIComponent(path).replace(/^\.\//, ''));
        if (target) inline.attrSet('href', '../' + target.slug + '/' + (fragment ? '#' + fragment : ''));
      }
    }
  }

  return { content: md.renderer.render(tokens, md.options, env), outline };
}

const icons = {
  search: '<circle cx="10.8" cy="10.8" r="6.3"/><path d="m16 16 4 4"/>',
  theme: '<path d="M20.7 14.5a8.5 8.5 0 0 1-11.2-11.2 8.5 8.5 0 1 0 11.2 11.2Z"/>',
  close: '<path d="m6 6 12 12M18 6 6 18"/>',
};
function icon(type) {
  return `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor"
    stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">${icons[type]}</svg>`;
}

function chapterNav(prefix, current) {
  return `<a href="${prefix || './'}"${current ? '' : ' aria-current="page"'} class="overview">教程首页</a>
    <ol>${chapters.map(ch => `<li><a href="${prefix}${ch.slug}/"${ch === current ? ' aria-current="page"' : ''}>
    <span class="chapter-number">${String(ch.number).padStart(2, '0')}</span><span>${escape(ch.label)}</span></a></li>`).join('')}</ol>`;
}

function toc(items) {
  return `<ul>${items.map(item => `<li class="level-${item.depth}">
    <a href="#${encodeURIComponent(item.id)}">${escape(item.title)}</a></li>`).join('')}</ul>`;
}

function page({ title, description, current, content, outline, url }) {
  const prefix = current ? '../' : '';
  const fullTitle = current ? title + ' | ' + name : name + ' · 在线阅读';
  const canonical = new URL(url, site).href;
  return `<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${escape(fullTitle)}</title>
  <meta name="description" content="${escape(description)}">
  <meta name="author" content="Sebastian">
  <meta property="og:title" content="${escape(fullTitle)}">
  <meta property="og:description" content="${escape(description)}">
  <meta property="og:url" content="${canonical}">
  <meta property="og:image" content="${site}media/hero-banner.png">
  <link rel="canonical" href="${canonical}">
  <link rel="stylesheet" href="${prefix}vendor/katex/katex.min.css">
  <link rel="stylesheet" href="${prefix}reader.css">
  <script type="module" src="${prefix}reader.js"></script>
</head>
<body>
  <a class="skip-link" href="#main">跳到正文</a>
  <header class="top">
    <div class="top-inner">
      <a class="brand" href="${prefix || './'}"><span class="brand-mark" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span>AI Infra <b>学习教程</b></span></a>
      <nav class="header-links" aria-label="快捷链接">
        <a href="${repo}/releases">PDF</a><a href="${repo}">GitHub</a>
      </nav>
      <div class="tools">
        <button type="button" class="search-trigger" id="search-open" aria-label="搜索教程">${icon('search')}<span>搜索教程</span><kbd>Ctrl K</kbd></button>
        <button type="button" class="icon-button" id="theme-toggle" aria-label="切换明暗主题" aria-pressed="false">${icon('theme')}</button>
      </div>
    </div>
  </header>
  <div class="layout${current ? '' : ' layout-home'}">
    <aside class="left-rail" id="chapters-rail">
      <nav class="chapters" aria-label="章节导航">
        <p class="rail-label">章节导航</p>${chapterNav(prefix, current)}
      </nav>
    </aside>
    <div class="splitter" data-side="left" role="separator" tabindex="0" aria-orientation="vertical"
      aria-controls="chapters-rail" aria-label="调整章节导航宽度" title="拖动或按左右键调宽，双击恢复默认"></div>
    <main id="main" tabindex="-1">
      <details class="mobile-chapters"><summary>章节导航</summary><nav class="chapters" aria-label="移动端章节导航">${chapterNav(prefix, current)}</nav></details>
      ${content}
    </main>
    <div class="splitter" data-side="right" role="separator" tabindex="0" aria-orientation="vertical"
      aria-controls="outline-rail" aria-label="调整本页目录宽度" title="拖动或按左右键调宽，双击恢复默认"></div>
    <aside class="right-rail" id="outline-rail">
      <nav class="outline" aria-label="本页目录"><p class="rail-label">本页目录</p>${toc(outline)}</nav>
    </aside>
  </div>
  <footer class="site-footer"><span>AI Infra 学习教程 · Sebastian</span>
    <a href="${repo}/blob/main/LICENSE">CC BY 4.0</a>
  </footer>
  <dialog id="search-dialog" class="search-dialog" aria-labelledby="search-label">
    <div class="search-bar">${icon('search')}<label id="search-label" class="visually-hidden" for="query">搜索教程</label>
      <input id="query" type="search" autocomplete="off" placeholder="输入关键词，例如 KV Cache">
      <button type="button" class="icon-button" id="search-close" aria-label="关闭搜索">${icon('close')}</button>
    </div>
    <p id="search-status" role="status">可按术语、章节名或正文搜索。</p>
    <ul id="search-results"></ul>
  </dialog>
</body>
</html>`;
}

const homeOutline = [
  { depth: 2, id: 'chapters', title: '教程目录' },
];
const home = `<section class="hero">
    <div class="hero-copy">
      <p class="hero-meta">开源中文教程 · 已发布 ${chapters.length} 章</p>
      <h1>AI Infra 学习教程</h1>
      <p>${intro}</p>
      <div class="hero-actions"><a class="primary" href="${chapters[0].slug}/">开始阅读</a><a href="${repo}/releases">下载 PDF</a></div>
    </div>
    <img class="hero-art" src="media/hero-banner.png" width="3061" height="1312" alt="从模型计算图和并行数据流到加速器、存储层级、互联和服务器集群">
  </section>
  <section class="home-section" aria-labelledby="chapters">
    <h2 id="chapters">教程目录</h2>
    <div class="chapter-grid">${chapters.map(chapter => `<a class="chapter-card" href="${chapter.slug}/">
      <span class="card-number">第 ${chapter.number} 章</span>
      <h3>${escape(chapter.label)}</h3>
      <p>${escape(chapter.description)}</p>
    </a>`).join('')}</div>
  </section>`;

await rm(out, { recursive: true, force: true });
await mkdir(join(out, 'media'), { recursive: true });
await cp(join(root, 'assets', 'hero-banner.png'), join(out, 'media', 'hero-banner.png'));
await writeFile(join(out, 'index.html'), page({
  title: name, description: intro, content: home, outline: homeOutline, url: '',
}));

for (let index = 0; index < chapters.length; index++) {
  const chapter = chapters[index];
  const source = await readFile(join(chaptersDirectory, chapter.file), 'utf8');
  const { content, outline } = renderChapter(chapter, source);
  const previous = chapters[index - 1];
  const next = chapters[index + 1];
  const reader = `<article class="reader">
    <header class="chapter-header">
      <p class="chapter-kicker">第 ${chapter.number} 章 · ${escape(chapter.label)}</p>
      <h1>${escape(chapter.title)}</h1>
    </header>
    <details class="mobile-outline"><summary>本页目录</summary>${toc(outline)}</details>
    <div class="prose">${content}</div>
    <nav class="chapter-pagination" aria-label="相邻章节">
      ${previous ? `<a href="../${previous.slug}/"><span>上一章</span>${escape(previous.label)}</a>` :
        '<a href="../"><span>返回</span>教程首页</a>'}
      ${next ? `<a href="../${next.slug}/"><span>下一章</span>${escape(next.label)}</a>` :
        `<a href="${repo}/releases"><span>离线阅读</span>下载 PDF</a>`}
    </nav>
  </article>`;
  const folder = join(out, chapter.slug);
  await mkdir(folder);
  await writeFile(join(folder, 'index.html'), page({
    title: chapter.title, description: chapter.description, current: chapter,
    content: reader, outline, url: chapter.slug + '/',
  }));
}

for (const path of figures) {
  const dest = join(out, 'media', path);
  await mkdir(dirname(dest), { recursive: true });
  await cp(join(chaptersDirectory, path), dest);
}
await writeFile(join(out, 'search-index.json'), JSON.stringify(searchIndex));
const urls = ['', ...chapters.map(chapter => chapter.slug + '/')].map(path => `<url><loc>${site}${path}</loc></url>`);
await writeFile(join(out, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n' +
  '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls.join('') + '</urlset>\n');
await writeFile(join(out, '.nojekyll'), '');

for (const file of ['reader.css', 'reader.js']) await cp(join(project, file), join(out, file));
const vendor = join(out, 'vendor');
const modules = join(project, 'node_modules');
await mkdir(join(vendor, 'katex'), { recursive: true });
const katexDist = join(modules, 'katex', 'dist');
await cp(join(katexDist, 'katex.min.css'), join(vendor, 'katex', 'katex.min.css'));
await cp(join(katexDist, 'fonts'), join(vendor, 'katex', 'fonts'), { recursive: true });
await cp(join(modules, 'katex', 'LICENSE'), join(vendor, 'katex', 'LICENSE'));
const mermaidDist = join(modules, 'mermaid', 'dist');
await mkdir(join(vendor, 'mermaid'), { recursive: true });
await cp(join(mermaidDist, 'mermaid.esm.min.mjs'), join(vendor, 'mermaid', 'mermaid.esm.min.mjs'));
await cp(join(mermaidDist, 'chunks', 'mermaid.esm.min'), join(vendor, 'mermaid', 'chunks', 'mermaid.esm.min'), {
  recursive: true, filter: path => !basename(path).endsWith('.map'),
});
await cp(join(modules, 'mermaid', 'LICENSE'), join(vendor, 'mermaid', 'LICENSE'));
console.log(`Built ${chapters.length} chapters, ${figures.size} figures and ${searchIndex.length} searchable sections.`);

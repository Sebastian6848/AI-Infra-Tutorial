const themeButton = document.querySelector('#theme-toggle');
const systemTheme = matchMedia('(prefers-color-scheme: dark)');
try {
  const saved = localStorage.getItem('ai-infra-theme');
  if (saved === 'dark' || saved === 'light') document.documentElement.dataset.theme = saved;
} catch { /* The reader still follows the system theme without storage. */ }

function isDark() {
  const theme = document.documentElement.dataset.theme;
  return theme ? theme === 'dark' : systemTheme.matches;
}

function syncThemeButton() {
  themeButton.setAttribute('aria-pressed', String(isDark()));
}

syncThemeButton();
systemTheme.addEventListener('change', syncThemeButton);
themeButton.addEventListener('click', () => {
  const next = isDark() ? 'light' : 'dark';
  document.documentElement.dataset.theme = next;
  try { localStorage.setItem('ai-infra-theme', next); } catch { /* Theme still applies to this page. */ }
  syncThemeButton();
});

const outline = Array.from(document.querySelectorAll('.outline a')).map(link => ({
  link, heading: document.getElementById(decodeURIComponent(link.hash.slice(1))),
}));
if (outline.length) {
  let scheduled = false;
  let current;
  function markHeading() {
    scheduled = false;
    let visible = outline[0];
    for (const item of outline) {
      if (item.heading.getBoundingClientRect().top > 112) break;
      visible = item;
    }
    if (visible !== current) {
      current?.link.removeAttribute('aria-current');
      visible.link.setAttribute('aria-current', 'location');
      current = visible;
    }
  }
  addEventListener('scroll', () => {
    if (!scheduled) {
      scheduled = true;
      requestAnimationFrame(markHeading);
    }
  }, { passive: true });
  markHeading();
}

const dialog = document.querySelector('#search-dialog');
const openButton = document.querySelector('#search-open');
const input = document.querySelector('#query');
const status = document.querySelector('#search-status');
const list = document.querySelector('#search-results');
let indexRequest;
let queryNumber = 0;

function requestIndex() {
  indexRequest ??= fetch(new URL('search-index.json', import.meta.url))
    .then(response => {
      if (!response.ok) throw new Error('Search index unavailable');
      return response.json();
    })
    .catch(error => {
      indexRequest = undefined;
      throw error;
    });
  return indexRequest;
}

function openSearch() {
  if (!dialog.open) dialog.showModal();
  input.focus();
  requestIndex().catch(() => {});
}

openButton.addEventListener('click', openSearch);
document.querySelector('#search-close').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
dialog.addEventListener('close', () => openButton.focus());
document.addEventListener('keydown', event => {
  if (dialog.open && event.key === 'Escape') {
    event.preventDefault();
    dialog.close();
  } else if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
    event.preventDefault();
    openSearch();
  }
});

input.addEventListener('input', async () => {
  const sequence = ++queryNumber;
  const query = input.value.trim().toLowerCase();
  list.replaceChildren();
  if (!query) {
    status.textContent = '可按术语、章节名或正文搜索。';
    return;
  }
  status.textContent = '正在搜索…';
  try {
    const entries = await requestIndex();
    if (sequence !== queryNumber) return;
    const terms = query.split(/\s+/u);
    const matches = entries.flatMap(entry => {
      const title = entry.title.toLowerCase();
      const chapter = entry.chapter.toLowerCase();
      const body = entry.text.toLowerCase();
      if (!terms.every(term => title.includes(term) || chapter.includes(term) || body.includes(term))) return [];
      const weight = title.includes(query) ? 4 : title.includes(terms[0]) ? 3 :
        chapter.includes(query) ? 2 : body.includes(query) ? 1 : 0;
      return [{ entry, weight, start: body.indexOf(terms[0]) }];
    }).sort((a, b) => b.weight - a.weight);
    status.textContent = matches.length ? '找到 ' + matches.length + ' 条结果' : '没有匹配的内容。';
    for (const { entry, start } of matches.slice(0, 15)) {
      const item = document.createElement('li');
      const link = document.createElement('a');
      link.href = new URL(entry.url, import.meta.url).href;
      link.textContent = entry.title;
      const excerpt = document.createElement('small');
      const offset = Math.max(0, start - 24);
      const detail = entry.text.slice(offset, offset + 90);
      excerpt.textContent = entry.chapter + ' · ' + (offset ? '…' : '') + detail + (offset + 90 < entry.text.length ? '…' : '');
      link.append(excerpt);
      item.append(link);
      list.append(item);
    }
  } catch {
    if (sequence === queryNumber) status.textContent = '暂时无法载入搜索索引，请再试一次。';
  }
});

const mobileOutline = document.querySelector('.mobile-outline');
mobileOutline?.addEventListener('click', event => {
  if (event.target.closest('a')) mobileOutline.open = false;
});

const diagrams = Array.from(document.querySelectorAll('.diagram .mermaid'));
if (diagrams.length) {
  import('./vendor/mermaid/mermaid.esm.min.mjs').then(async ({ default: mermaid }) => {
    mermaid.initialize({
      startOnLoad: false,
      securityLevel: 'strict',
      theme: 'base',
      themeVariables: {
        fontFamily: '"Noto Sans SC", "Microsoft YaHei", "PingFang SC", system-ui, sans-serif',
        primaryColor: '#e5f1f5', primaryTextColor: '#162f40', primaryBorderColor: '#7292a1',
        lineColor: '#54788a', secondaryColor: '#e6f5f0', tertiaryColor: '#f4f8fa',
      },
    });
    await mermaid.run({ nodes: diagrams });
    for (const diagram of diagrams) {
      if (diagram.querySelector('svg')?.viewBox.baseVal.width > 650) diagram.parentElement.classList.add('wide');
    }
  }).catch(error => console.error('Could not render the Mermaid diagrams.', error));
}

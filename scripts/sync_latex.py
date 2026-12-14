"""Sync chapters 10–12 from Markdown to the existing LaTeX book style.

Requires the website npm dependencies. Run from the repository root:
    python scripts/sync_latex.py
    python scripts/sync_latex.py --figures
The optional figure conversion also requires PyQt5 and the book fonts.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ESCAPES = dict(zip('\\{}$%&#_^~', [
    r'\textbackslash{}', r'\{', r'\}', r'\$', r'\%', r'\&', r'\#',
    r'\_', r'\textasciicircum{}', r'\textasciitilde{}']))


def escape(text):
    result = ''.join(ESCAPES.get(c, c) for c in text)
    for char, macro in [('→', r'\to'), ('≥', r'\ge'), ('≤', r'\le'),
                        ('≈', r'\approx'), ('σ', r'\sigma'), ('μ', r'\mu')]:
        result = result.replace(char, r'\ensuremath{' + macro + '}')
    return result


def attr(token, name):
    return dict(token.get('attrs') or []).get(name)


def inline(tokens):
    result = []
    for token in tokens:
        kind, content = token['type'], token.get('content', '')
        if kind == 'text':
            result.append(escape(content))
        elif kind == 'code_inline':
            # Permit identifiers separated by slashes to wrap in narrow list items.
            code = escape(content).replace('/', r'/\allowbreak{}')
            result.append(r'\BookCode{' + code + '}')
        elif kind == 'math_inline':
            result.append('$' + content + '$')
        elif kind in ('strong_open', 'em_open'):
            result.append(r'\textbf{' if kind == 'strong_open' else r'\emph{')
        elif kind in ('strong_close', 'em_close', 'link_close'):
            result.append('}')
        elif kind in ('softbreak', 'hardbreak'):
            result.append(' ')
        elif kind == 'image':
            name = Path(attr(token, 'src')).stem
            result.append(r'\BookFigure{' + name + '}{' + escape(content) + '}')
        elif kind == 'link_open':
            from urllib.parse import unquote
            url = unquote(attr(token, 'href'))
            chapter = re.search(r'第\s*(\d+)\s*章', url)
            result.append(
                r'\hyperref[chapter:' + chapter[1].zfill(2) + ']{' if chapter
                else r'\href{' + escape(url) + '}{')
        else:
            raise ValueError('Unsupported inline token: ' + kind)
    return ''.join(result)


def render(tokens):
    out, i = [], 0
    while i < len(tokens):
        token = tokens[i]
        kind = token['type']
        if kind == 'heading_open':
            heading = tokens[i + 1]
            raw = heading['content']
            title = re.sub(r'^第\s*\d+\s*章[：:]\s*|^\d+(?:\.\d+)*\s*', '',
                           inline(heading['children']))
            if token['tag'] == 'h1':
                number = re.search(r'第\s*(\d+)', raw)[1].zfill(2)
                split = title.replace('？', '？' + r'\\', 1)
                out.append(r'\chapter[' + title + ']{' + split +
                           r'}\label{chapter:' + number + '}\n')
            else:
                number = re.match(r'\d+(?:\.\d+)+', raw)
                cmd = 'section' if token['tag'] == 'h2' else 'subsection'
                out.append('\\' + cmd + '{' + title + r'}\label{sec:' +
                           number[0] + '}\n' if number else
                           r'\BookUnnumberedSection{' + title + '}\n')
            i += 2
        elif kind == 'inline':
            out.append(inline(token['children']))
        elif kind == 'paragraph_open':
            pass
        elif kind == 'paragraph_close':
            out.append('\n\n')
        elif kind == 'math_block':
            out.append('\n' + r'\[' + '\n' + token['content'].strip() +
                       '\n' + r'\]' + '\n')
        elif kind in ('bullet_list_open', 'ordered_list_open'):
            env = 'itemize' if kind == 'bullet_list_open' else 'enumerate'
            start = attr(token, 'start')
            out.append(r'\begin{' + env + '}' +
                       ('[start=' + str(start) + ']' if start else '') + '\n')
        elif kind in ('bullet_list_close', 'ordered_list_close'):
            env = 'itemize' if kind == 'bullet_list_close' else 'enumerate'
            out.append(r'\end{' + env + '}\n')
        elif kind == 'list_item_open':
            out.append(r'\item ')
        elif kind == 'list_item_close':
            out.append('\n')
        elif kind == 'blockquote_open':
            end, depth = i + 1, 1
            while end < len(tokens):
                if tokens[end]['type'] == 'blockquote_open':
                    depth += 1
                elif tokens[end]['type'] == 'blockquote_close':
                    depth -= 1
                    if depth == 0:
                        break
                end += 1
            body = tokens[i + 1:end]
            title = '说明'
            first = next((j for j, b in enumerate(body)
                          if b['type'] == 'inline'), None)
            if first is not None and body[first]['content'].startswith('[!'):
                children = [dict(c) for c in body[first]['children']]
                children[0]['content'] = re.sub(
                    r'^\[!\w+\]\s*', '', children[0]['content'])
                title = inline(children).strip()
                title = re.sub(r'^\\textbf\{(.*)\}$', r'\1', title)
                body = body[first + 2:]
            out.append(r'\begin{BookExample}{' + title + '}\n' +
                       render(body) + r'\end{BookExample}' + '\n')
            i = end
        elif kind == 'table_open':
            end = next(j for j in range(i + 1, len(tokens))
                       if tokens[j]['type'] == 'table_close')
            rows = []
            for block in tokens[i:end]:
                if block['type'] == 'tr_open':
                    rows.append([])
                elif block['type'] == 'inline':
                    rows[-1].append((block['content'], inline(block['children'])))
            sizes = [max(22, min(48, sum(min(len(r[c][0]), 100) for r in rows) /
                                len(rows))) for c in range(len(rows[0]))]
            columns = ' '.join('B{' + f'{s / sum(sizes):.5f}' + '}' for s in sizes)
            out.append(r'\begin{BookTable}\begin{longtable}{' + columns +
                       r'}\toprule' + '\n')
            out.append(' & '.join(c[1] for c in rows[0]) +
                       r' \\\midrule\endhead' + '\n')
            out.extend(' & '.join(c[1] for c in row) + r' \\' + '\n'
                       for row in rows[1:])
            out.append(r'\bottomrule\end{longtable}\end{BookTable}' + '\n')
            i = end
        elif kind == 'fence':
            if token['info'].strip() == 'mermaid':
                out.append(r'\begin{BookTable}\begin{longtable}{B{.12} B{.88}}\toprule'
                           '\n' + r'编号 & 本章导读 \\\midrule\endhead' + '\n')
                for j, block in enumerate(tokens):
                    if block['type'] != 'heading_open' or block['tag'] != 'h2':
                        continue
                    section = tokens[j + 1]
                    number = re.match(r'\d+\.\d+', section['content'])
                    if number:
                        title = re.sub(r'^\d+\.\d+\s*', '',
                                       inline(section['children']))
                        out.append(r'\hyperref[sec:' + number[0] + ']{' +
                                   number[0] + '} & ' + title + r' \\' + '\n')
                out.append(r'\bottomrule\end{longtable}\end{BookTable}' + '\n')
            else:
                out.append(r'\begin{BookListing}' + '\n' + token['content'] +
                           r'\end{BookListing}' + '\n')
        elif kind == 'hr':
            out.append('\n')
        else:
            raise ValueError('Unsupported block token: ' + kind)
        i += 1
    return ''.join(out)


def figures():
    import os
    os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
    from PyQt5.QtCore import QSizeF, QMarginsF
    from PyQt5.QtGui import QFontDatabase, QPainter, QPdfWriter, QPageSize
    from PyQt5.QtSvg import QSvgRenderer
    from PyQt5.QtWidgets import QApplication
    app = QApplication([])
    for font in (ROOT / 'latex/build/fonts').glob('*.otf'):
        QFontDatabase.addApplicationFontFromData(font.read_bytes())
    for number in (10, 11, 12):
        sources = sorted((ROOT / 'Chapters/figures' /
                          f'chapter-{number:02d}').glob('*.svg'))
        for source in sources:
            xml = re.sub(r'font-family="[^"]+"', 'font-family="Source Han Sans SC"',
                         source.read_text(encoding='utf8'))
            renderer = QSvgRenderer(xml.encode('utf8'))
            if not renderer.isValid():
                raise ValueError(source)
            size = renderer.defaultSize()
            writer = QPdfWriter(str(ROOT / 'latex/figures' / (source.stem + '.pdf')))
            writer.setResolution(72)
            writer.setPageSize(QPageSize(
                QSizeF(size.width(), size.height()), QPageSize.Point))
            writer.setPageMargins(QMarginsF(0, 0, 0, 0))
            painter = QPainter(writer)
            renderer.render(painter)
            painter.end()
        print(f'Converted chapter {number}: {len(sources)} vector figures')


if __name__ == '__main__':
    if '--figures' in sys.argv:
        figures()
    else:
        script = """
import fs from 'node:fs';
import MarkdownIt from 'markdown-it';
import { tex } from '@mdit/plugin-tex';
const md = new MarkdownIt().use(tex, {allowInlineWithSpace:true, render:x=>x});
const chapters = {};
for (const n of [10,11,12]) {
  const file = fs.readdirSync('../Chapters').find(f=>f.startsWith('第 '+n+' 章'));
  chapters[n] = md.parse(fs.readFileSync('../Chapters/'+file,'utf8'), {});
}
process.stdout.write(JSON.stringify(chapters));
"""
        result = subprocess.run(['node', '--input-type=module', '-e', script],
                                cwd=ROOT / 'website', capture_output=True, check=True)
        for number, tokens in json.loads(result.stdout).items():
            target = ROOT / 'latex/chapters' / f'chapter-{number}.tex'
            target.write_text(
                '% Generated by scripts/sync_latex.py; edit the Markdown source.\n' +
                render(tokens).rstrip() + '\n', encoding='utf8')
            print(f'Synced chapter {number}')

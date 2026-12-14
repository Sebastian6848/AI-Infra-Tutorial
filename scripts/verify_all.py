import xml.etree.ElementTree as ET
import glob
import os
import re
import sys
from pathlib import Path
from PyQt5.QtWidgets import QApplication
from PyQt5.QtSvg import QSvgRenderer
from PyQt5.QtGui import QImage, QPainter, QFontDatabase
from PyQt5.QtCore import Qt
from PIL import Image, ImageDraw

BAD_WORDS = [
    "挑明", "铁律", "暗战", "肥硕", "站军姿", "坐牢", "干瞪眼", "看戏", "吞金", "傻傻", "翻车",
    "硬核", "惨案", "惨败", "完胜", "惜败", "狠甩", "暴涨", "狂飙", "暴跌", "腰斩", "死死",
    "硬生生", "血漏", "血亏", "踢馆", "打脸", "切豆腐", "巨兽", "天花板", "黑洞", "炸弹",
    "捉虫", "发呆", "吃掉", "憋死", "刀法", "晒太阳", "唠叨", "自嗨", "大张旗鼓", "上大当",
    "乱成一锅粥", "白吃", "狂砍", "猛蹿", "猛飙", "硬塞", "干等", "死等", "狠狠", "惊呆",
    "撕裂", "噩梦", "蜗牛", "霸占", "猛发", "捅破", "踢穿", "踢出局", "苦撑", "苦等",
    "倒霉", "白白", "打水漂", "毫无疑问", "彻头彻尾", "惊人", "震撼", "惨跌", "狂省", "赚回本金",
    "热火朝天", "废品", "吃空", "原封不动", "偷懒", "原书", "——", "—", "<br",
    "死限", "吃光", "挤光", "苦苦", "苦等", "狠心", "狂奔", "爆表", "炸裂", "秒杀",
    "吊打", "碾压", "按在地上", "天壤之别", "形同虚设", "一落千丈", "雪崩", "血崩",
    "鬼打墙", "扯皮", "推诿", "救命稻草", "冤大头", "白忙活",
    "水落石出", "深刻转移", "剪刀差", "死守", "如法炮制", "灰飞烟灭", "打爆",
    "张冠李戴", "木桶", "堵死", "暴增", "幽灵", "扛下", "押注", "翻盘",
    "不肯退场", "救急", "严丝合缝", "沉睡", "一口气", "安稳过关", "击穿"
]

UNICODE_SUB_SUP = set("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹ₐₑₒₓₔₕₖₗₘₙₚₛₜ⁺⁻⁼⁽⁾")

def count_han(text: str) -> int:
    return len(re.findall(r'[\u4e00-\u9fff]', text))

def check_markdown(ch_pattern: str):
    files = sorted(glob.glob(ch_pattern))
    for f in files:
        p = Path(f)
        txt = p.read_text(encoding="utf-8")
        lines = txt.splitlines()
        han = count_han(txt)
        bolds = re.findall(r'\*\*([^*]+)\*\*', txt)
        table_bolds = []
        callout_bad = []
        in_callout = False
        for i, l in enumerate(lines, 1):
            if l.strip().startswith("|") and "**" in l:
                table_bolds.append((i, l[:60]))
            if re.match(r'^> \[!(IMPORTANT|NOTE|TIP|WARNING|CAUTION)\]', l):
                in_callout = True
            elif in_callout:
                if l.strip() == "":
                    in_callout = False
                elif not l.startswith(">"):
                    callout_bad.append((i, l[:60]))
        bad_hits = []
        for w in BAD_WORDS:
            for i, l in enumerate(lines, 1):
                if w in l:
                    bad_hits.append((i, w, l.strip()[:70]))
        imgs = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', txt)
        missing_imgs = [im for im in imgs if not (p.parent / im).exists()]
        links = re.findall(r'\]\((第 [^)]+\.md(?:#[^)]+)?)\)', txt)
        missing_links = [lk for lk in links if not (p.parent / lk.split("#")[0]).exists()]
        # Mermaid check
        mermaid_blocks = re.findall(r'```mermaid\s*(.*?)```', txt, flags=re.S)
        # Orphan SVG check for chapter-XX
        m_ch = re.search(r'第\s*(\d+)\s*章', p.name)
        orphans = []
        if m_ch:
            cnum = f"{int(m_ch.group(1)):02d}"
            fdir = p.parent / "figures" / f"chapter-{cnum}"
            if fdir.exists():
                used = {Path(im).name for im in imgs}
                disk = {x.name for x in fdir.glob("*.svg")}
                orphans = sorted(disk - used)
        # Unclosed $$ check
        dd = len(re.findall(r'(?m)^\s*(?:>\s*)?\$\$\s*$', txt))
        print(f"=== {p.name} ===")
        print(f"  lines={len(lines)}, han={han}, imgs={len(imgs)}, bolds={len(bolds)}, table_bolds={len(table_bolds)}, mermaid={len(mermaid_blocks)}, $$_lines={dd}")
        print(f"  bad_hits={len(bad_hits)}, missing_imgs={missing_imgs}, missing_links={missing_links}, orphans={orphans}, callout_bad={callout_bad}")
        for bh in bad_hits[:20]:
            print(f"    BAD L{bh[0]} [{bh[1]}]: {bh[2]}")
        if len(bad_hits) > 20:
            print(f"    ... (+{len(bad_hits)-20} more)")

REPO = Path(__file__).resolve().parent.parent

def check_and_render_svgs(cnums, render=False):
    app = None
    if render:
        app = QApplication([])
        for f in (REPO / "latex" / "build" / "fonts").glob("*.otf"):
            QFontDatabase.addApplicationFontFromData(f.read_bytes())
    render_root = REPO / ".book-preview" / "renders"
    for cnum in cnums:
        sdir = REPO / "Chapters" / "figures" / f"chapter-{cnum}"
        svgs = sorted(sdir.glob("*.svg"))
        print(f"\n=== SVG AUDIT chapter-{cnum} (count={len(svgs)}) ===")
        png_paths = []
        for s in svgs:
            xml = s.read_text(encoding="utf-8")
            vb_m = re.search(r'viewBox="([^"]+)"', xml)
            vb = vb_m.group(1) if vb_m else "?"
            w_vb = float(vb.split()[2]) if vb_m else 0
            text_only = re.sub(r'<[^>]+>', ' ', xml)
            han = count_han(text_only)
            fs = [float(x) for x in re.findall(r'font-size="([0-9.]+)', xml)]
            min_fs = min(fs) if fs else 0
            sub_hits = [ch for ch in xml if ch in UNICODE_SUB_SUP]
            flags = []
            root = ET.fromstring(xml)
            width_ok = w_vb == 1140 and root.get("width") == "1140"
            if vb.split() != ["0", "0", "1140", root.get("height")]:
                flags.append("viewport mismatch")
            if not width_ok:
                flags.append(f"width={w_vb}")
            if han > 140:
                flags.append(f"han={han}>140")
            if min_fs and min_fs < 7.5:
                flags.append(f"min_fs={min_fs}<7.5")
            if sub_hits:
                flags.append(f"unicode_sub={len(sub_hits)}")
            print(f"  {s.name}: vb=({vb}) han={han} min_fs={min_fs} flags={flags}")
            if render:
                out_c = render_root / f"ch{cnum}"
                out_c.mkdir(parents=True, exist_ok=True)
                renderer = QSvgRenderer(re.sub('font-family="[^"]+"', 'font-family="Source Han Sans SC"', xml).encode("utf-8"))
                sz = renderer.defaultSize()
                w = 900
                h = max(int(sz.height() * 900.0 / max(sz.width(), 1)), 120)
                img = QImage(w, h, QImage.Format_ARGB32)
                img.fill(Qt.white)
                p = QPainter(img)
                renderer.render(p)
                p.end()
                out_p = out_c / (s.stem + ".png")
                img.save(str(out_p))
                png_paths.append((s.name, out_p))
        if render and png_paths:
            for idx in range(0, len(png_paths), 6):
                batch = png_paths[idx:idx+6]
                cols, rows = 2, (len(batch) + 1) // 2
                cw, ch = 920, 560
                sheet = Image.new("RGB", (cols * cw, rows * ch), (245, 245, 245))
                draw = ImageDraw.Draw(sheet)
                for j, (name, pp) in enumerate(batch):
                    r, c = divmod(j, cols)
                    x0, y0 = c * cw + 10, r * ch + 28
                    im = Image.open(pp).convert("RGB")
                    im.thumbnail((cw - 20, ch - 36))
                    sheet.paste(im, (x0, y0))
                    draw.text((x0, y0 - 20), name, fill=(20, 20, 20))
                sp = render_root / f"verify-ch{cnum}-{idx//6 + 1}.png"
                sheet.save(sp)
                print(f"  Rendered sheet -> {sp}")

if __name__ == "__main__":
    args = sys.argv[1:]
    do_render = "--render" in args
    targets = [a for a in args if a != "--render"] or sorted(d.name[-2:] for d in (REPO / "Chapters" / "figures").glob("chapter-??") if d.is_dir())
    for t in targets:
        n = int(t)
        check_markdown(str(REPO / "Chapters" / f"第 {n} 章*.md"))
    check_and_render_svgs(targets, render=do_render)

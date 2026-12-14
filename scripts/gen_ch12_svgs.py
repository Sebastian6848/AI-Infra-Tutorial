import html
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "Chapters" / "figures" / "chapter-12"
OUT.mkdir(parents=True, exist_ok=True)

C_INK = "#152a39"
C_MUTED = "#64748b"
C_GRID = "#cbd5e1"
C_BLUE = "#4385d2"
C_GREEN = "#259b72"
C_AMBER = "#dd963d"
C_RED = "#d1495b"
C_PURPLE = "#9174c4"

DEFS = """<defs>
<marker id="arr-k" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#152a39"/></marker>
<marker id="arr-m" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#64748b"/></marker>
<marker id="arr-b" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#4385d2"/></marker>
<marker id="arr-g" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#259b72"/></marker>
<marker id="arr-o" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#dd963d"/></marker>
<marker id="arr-r" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#d1495b"/></marker>
<marker id="arr-p" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#9174c4"/></marker>
</defs>"""

OUTPUT_WIDTH = 1140


def E(s):
    return html.escape(str(s), quote=False)


def svg_wrap(w, h, body):
    scale = OUTPUT_WIDTH / w
    w_out, h_out = OUTPUT_WIDTH, math.ceil(h * scale)
    body = f'<g transform="scale({scale})">\n{body}\n</g>'
    return (
        f"<?xml version='1.0' encoding='utf-8'?>\n"
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'font-family="Microsoft YaHei, PingFang SC, Noto Sans CJK SC, sans-serif" '
        f'font-weight="400" fill="currentColor" style="color:{C_INK}" '
        f'viewBox="0 0 {w_out} {h_out}" width="{w_out}" height="{h_out}">\n'
        f"{DEFS}\n{body}\n</svg>\n"
    )


def write_svg(name, w, h, body):
    (OUT / name).write_text(svg_wrap(w, h, body), encoding="utf-8")


def panel(x, y, w, h, title, color=C_MUTED, accent=C_INK, fill_op=0.03):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" '
        f'fill="{color}" fill-opacity="{fill_op}" stroke="{color}" stroke-opacity="0.40" stroke-width="1.1"/>\n'
        f'<text x="{x + w/2:.1f}" y="{y + 15}" font-size="9.2" font-weight="700" text-anchor="middle" fill="{accent}">{E(title)}</text>\n'
    )


def tx(x, y, s, size=8.0, weight=400, anchor="start", fill=C_INK):
    w_attr = f' font-weight="{weight}"' if weight != 400 else ""
    a_attr = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}"{w_attr}{a_attr} fill="{fill}">{E(s)}</text>'


def box(x, y, w, h, color, op=0.14, rx=4, sw=1.1, dash="", fill_color=None):
    fc = fill_color if fill_color else color
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fc}" fill-opacity="{op}" stroke="{color}" stroke-width="{sw}"{d}/>'


def segment(x, y, w, h, color, op=0.22, rx=3, sw=1.1, dash=""):
    inset = min(0.8, w / 6)
    return box(x + inset, y, max(1.2, w - 2 * inset), h, color, op, rx, sw, dash)


def line(x1, y1, x2, y2, color=C_INK, sw=1.3, dash="", marker_end="", op=1.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker_end})"' if marker_end else ""
    o = f' stroke-opacity="{op}"' if op < 1.0 else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{sw}"{d}{m}{o}/>'


def polyline(pts, color=C_INK, sw=1.8, dash="", op=1.0):
    pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' stroke-opacity="{op}"' if op < 1.0 else ""
    return f'<polyline fill="none" stroke="{color}" stroke-width="{sw}"{d}{o} points="{pstr}"/>'


def dot(x, y, r=3.2, color=C_INK):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{color}" stroke="#ffffff" stroke-width="0.9"/>'


def halo_tx(x, y, s, size=8.0, weight=400, anchor="middle", fill=C_INK):
    # Estimate width conservatively for mixed CJK + ASCII
    cjk = sum(1 for ch in str(s) if ord(ch) > 127)
    asc = len(str(s)) - cjk
    tw = max(20, (cjk * 1.02 + asc * 0.58) * size)
    hx = x - tw / 2 if anchor == "middle" else (x - tw if anchor == "end" else x)
    return (
        f'<rect x="{hx - 2:.1f}" y="{y - size + 0.5:.1f}" width="{tw + 4:.1f}" height="{size + 2.5:.1f}" rx="2" fill="#ffffff" fill-opacity="0.90"/>\n'
        + tx(x, y, s, size, weight, anchor, fill)
    )


# ============================================================
# 1. figure-12-01.svg: 图片精修链路与分块流水线重叠对比 (680 x 258)
# ============================================================
def gen_01():
    b = [tx(340, 17, "图片精修全链路耗时拆解：整图串行 (12.8 s) vs 三块流水重叠 (12.36 s)", 11.2, 700, "middle")]
    # Top panel: link topology
    b.append(panel(14, 28, 652, 82, "端到端链路与各环节耗时 (30 MB 原图 -> 5 MB 成片, RTT = 0.1 s)", C_BLUE))
    b.append(box(30, 50, 112, 46, C_PURPLE, 0.14))
    b.append(tx(86, 68, "用户终端", 8.8, 700, "middle", C_PURPLE))
    b.append(tx(86, 81, "发 30 MB / 收 5 MB", 7.6, 400, "middle"))

    b.append(box(460, 50, 146, 46, C_GREEN, 0.14))
    b.append(tx(533, 68, "云端处理服务器", 8.8, 700, "middle", C_GREEN))
    b.append(tx(533, 81, "模型精修 Tc = 0.3 s", 7.6, 400, "middle"))

    b.append(line(142, 62, 460, 62, C_BLUE, 1.6, "", "arr-b"))
    b.append(halo_tx(301, 58, "上行 20 Mbit/s: 发送 12.0 s + 单程传播 0.05 s", 7.7, 600, "middle", C_BLUE))
    b.append(line(460, 84, 142, 84, C_AMBER, 1.6, "", "arr-o"))
    b.append(halo_tx(301, 98, "下行 100 Mbit/s: 回传 0.4 s + 单程传播 0.05 s", 7.7, 600, "middle", C_AMBER))

    # Bottom panel: serial vs 3-tile overlap timeline
    b.append(panel(14, 118, 652, 128, "执行时间轴对照 (0 ~ 13.2 s)", C_MUTED))
    ax_l, ax_r = 104, 628
    def sx(t):
        return ax_l + (t / 13.5) * (ax_r - ax_l)

    for g in [0, 2, 4, 6, 8, 10, 12]:
        b.append(line(sx(g), 144, sx(g), 224, C_GRID, 0.8, "3 2"))
        b.append(tx(sx(g), 236, f"{g} s", 7.6, 400, "middle", C_MUTED))
    b.append(line(ax_l, 224, ax_r, 224, C_INK, 1.1))

    # Row 1: Serial
    y1 = 152
    b.append(tx(24, y1 + 14, "整图串行", 8.4, 700))
    b.append(segment(sx(0), y1, sx(12.0) - sx(0), 20, C_BLUE, 0.24))
    b.append(tx(sx(6.0), y1 + 13, "上传 30 MB (12.0 s)", 7.8, 600, "middle", C_BLUE))
    b.append(segment(sx(12.05), y1, max(3.5, sx(12.35) - sx(12.05)), 20, C_GREEN, 0.30))
    b.append(segment(sx(12.35), y1, max(4.0, sx(12.75) - sx(12.35)), 20, C_AMBER, 0.30))
    b.append(dot(sx(12.80), y1 + 10, 3.0, C_RED))
    b.append(tx(sx(12.80) + 5, y1 + 13, "12.80 s", 7.8, 700, "start", C_RED))

    # Row 2: 3-tile overlap
    y2 = 188
    b.append(tx(24, y2 + 14, "三块流水", 8.4, 700))
    for k in range(3):
        t0, t1 = k * 4.0, (k + 1) * 4.0
        b.append(segment(sx(t0), y2, sx(t1) - sx(t0), 18, C_BLUE, 0.20))
        b.append(tx(sx((t0 + t1) / 2), y2 + 12, f"传块 {k+1} (4 s)", 7.5, 600, "middle", C_BLUE))
    # Tile 1 & 2 compute+return overlap above/below
    for k, out_t in [(0, 0.08), (1, 0.16), (2, 0.16)]:
        tc0 = (k + 1) * 4.0 + 0.05
        b.append(segment(sx(tc0), y2 + 20, max(3.0, sx(tc0 + 0.1) - sx(tc0)), 11, C_GREEN, 0.35))
        b.append(segment(sx(tc0 + 0.1), y2 + 20, max(3.5, sx(tc0 + 0.1 + out_t) - sx(tc0 + 0.1)), 11, C_AMBER, 0.35))
    b.append(dot(sx(12.36), y2 + 9, 3.0, C_GREEN))
    b.append(tx(sx(12.36) + 5, y2 + 12, "12.36 s (省 0.44 s)", 7.6, 700, "start", C_GREEN))

    # Legend
    b.append(box(445, 132, 8, 8, C_BLUE, 0.28, 1))
    b.append(tx(456, 139, "上行", 7.5, 400))
    b.append(box(488, 132, 8, 8, C_GREEN, 0.32, 1))
    b.append(tx(499, 139, "处理", 7.5, 400))
    b.append(box(531, 132, 8, 8, C_AMBER, 0.32, 1))
    b.append(tx(542, 139, "回传", 7.5, 400))
    write_svg("figure-12-01.svg", 680, 258, "\n".join(b))


# ============================================================
# 2. figure-12-02.svg: 压缩与计算加速随上行速率变化及 800 Mbit/s 拐点 (680 x 238)
# ============================================================
def gen_02():
    b = [tx(340, 17, "上行速率决定收益重心：慢链路靠压缩省流，800 Mbit/s 以上压缩停止省时", 11.2, 700, "middle")]
    b.append(panel(14, 28, 652, 198, "不同上行速率下的完整成片返回时间 (30 MB 原图, 5 MB 成片, 下行 100 Mbit/s, RTT 0.1 s)", C_MUTED))

    ax_l, ax_r, ax_t, ax_b = 72, 636, 56, 198
    def sx(bw):
        # log10 from 10 to 1200
        return ax_l + (math.log10(bw) - 1.0) / (math.log10(1200) - 1.0) * (ax_r - ax_l)
    def sy(t):
        return ax_b - (t / 26.0) * (ax_b - ax_t)

    for tv in [0, 5, 10, 15, 20, 25]:
        b.append(line(ax_l, sy(tv), ax_r, sy(tv), C_GRID, 0.7, "3 2"))
        b.append(tx(ax_l - 6, sy(tv) + 3, f"{tv}", 7.6, 400, "end", C_MUTED))
    b.append(tx(28, 130, "返回耗时 (s)", 8.0, 600, "middle", C_INK))

    for bw in [10, 20, 50, 100, 200, 400, 800, 1200]:
        b.append(line(sx(bw), ax_t, sx(bw), ax_b, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(bw), ax_b + 13, f"{bw}", 7.6, 400, "middle", C_MUTED))
    b.append(tx(354, 222, "上行有效速率 (Mbit/s, 对数坐标)", 8.0, 600, "middle", C_INK))
    b.append(line(ax_l, ax_b, ax_r, ax_b, C_INK, 1.1))
    b.append(line(ax_l, ax_t, ax_l, ax_b, C_INK, 1.1))

    xs = [10 * (1.08 ** i) for i in range(64) if 10 * (1.08 ** i) <= 1200]
    if xs[-1] < 1200:
        xs.append(1200.0)
    p_orig = [(sx(x), sy(240.0 / x + 0.80)) for x in xs]
    p_fast = [(sx(x), sy(240.0 / x + 0.53)) for x in xs]
    p_comp = [(sx(x), sy(120.0 / x + 0.95)) for x in xs]

    b.append(polyline(p_orig, C_BLUE, 2.0))
    b.append(polyline(p_fast, C_AMBER, 1.6, "5 3"))
    b.append(polyline(p_comp, C_GREEN, 2.0))

    # Highlight 20 Mbit/s & 800 Mbit/s crossover
    b.append(line(sx(20), ax_t, sx(20), ax_b, C_BLUE, 0.9, "2 2", op=0.55))
    b.append(dot(sx(20), sy(12.8), 3.4, C_BLUE))
    b.append(dot(sx(20), sy(6.95), 3.4, C_GREEN))
    b.append(halo_tx(sx(20) + 8, sy(12.8) - 4, "20 Mbit/s: 原方案 12.80 s", 7.7, 600, "start", C_BLUE))
    b.append(halo_tx(sx(20) + 8, sy(6.95) - 6, "输入减半 6.95 s (省 5.85 s)", 7.7, 700, "start", C_GREEN))

    b.append(dot(sx(800), sy(1.10), 3.6, C_RED))
    b.append(line(sx(800), sy(1.10), sx(800), sy(6.8), C_RED, 1.0, "2 2"))
    b.append(halo_tx(sx(800) - 4, sy(7.4), "盈亏拐点 800 Mbit/s", 7.8, 700, "end", C_RED))
    b.append(halo_tx(sx(800) - 4, sy(5.6), "省传 0.15 s = 编解码 0.15 s", 7.5, 400, "end", C_MUTED))

    # Legend box top right
    b.append(box(446, 56, 178, 48, C_MUTED, 0.05, 4, 0.8))
    b.append(line(456, 68, 478, 68, C_BLUE, 2.0))
    b.append(tx(484, 71, "原方案 (Tc=0.30 s)", 7.6, 600))
    b.append(line(456, 82, 478, 82, C_AMBER, 1.6, "5 3"))
    b.append(tx(484, 85, "处理快 10 倍 (Tc=0.03 s)", 7.6, 600))
    b.append(line(456, 96, 478, 96, C_GREEN, 2.0))
    b.append(tx(484, 99, "输入减半 (+0.15 s 编解码)", 7.6, 600))
    write_svg("figure-12-02.svg", 680, 238, "\n".join(b))


# ============================================================
# 3. figure-12-03.svg: 实时语音逐块流水线与第 3 块抖动推迟 (680 x 268)
# ============================================================
def gen_03():
    b = [tx(340, 17, "实时语音流水线时序：第 3 块传播抖动 (50 ms) 导致后续音频块整体顺延", 11.2, 700, "middle")]
    # Top panel: chunk 1 stages 0..100 ms
    b.append(panel(14, 28, 652, 92, "首块音频全阶段轨迹 (20 ms 采块, 处理 12 ms, 发送 1 ms, 传播 5 ms, 缓冲 40 ms)", C_BLUE))
    ax_l, ax_r = 92, 636
    def sx1(ms):
        return ax_l + (ms / 105.0) * (ax_r - ax_l)
    for t in [0, 20, 32, 38, 60, 78, 98]:
        b.append(line(sx1(t), 48, sx1(t), 106, C_GRID, 0.7, "3 2"))
        b.append(tx(sx1(t), 116, f"{t}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(648, 116, "ms", 7.5, 400, "start", C_MUTED))

    stages = [
        (0, 20, "采集 20 ms", C_PURPLE, 52),
        (20, 32, "处理 12 ms", C_BLUE, 52),
        (32, 33, "", C_AMBER, 52),
        (33, 38, "", C_AMBER, 52),
        (38, 78, "初始缓冲 40 ms", C_MUTED, 78),
        (78, 98, "按序播放 20 ms", C_GREEN, 78),
    ]
    b.append(tx(24, 65, "生产与传输", 8.0, 600))
    b.append(tx(24, 91, "缓冲与播放", 8.0, 600))
    for t0, t1, lbl, col, yy in stages:
        b.append(segment(sx1(t0), yy, max(3.5, sx1(t1) - sx1(t0)), 18, col, 0.24))
        if lbl:
            b.append(tx(sx1((t0 + t1) / 2), yy + 12, lbl, 7.5, 600, "middle", col if col != C_MUTED else C_INK))
    b.append(dot(sx1(38), 61, 3.0, C_RED))
    b.append(halo_tx(sx1(40), 64, "发1+传5 ms -> 38 ms 到达", 7.5, 700, "start", C_RED))

    # Bottom panel: 5-chunk cascade 40..185 ms
    b.append(panel(14, 128, 652, 128, "第 3 块传播由 5 ms 增至 50 ms 后的级联推迟 (实心=实际播放, 虚线框=原定区间, 圆点=到达时刻)", C_RED))
    def sx2(ms):
        return ax_l + ((ms - 30.0) / 155.0) * (ax_r - ax_l)
    for t in [40, 60, 80, 100, 120, 140, 160, 180]:
        b.append(line(sx2(t), 148, sx2(t), 236, C_GRID, 0.7, "3 2"))
        b.append(tx(sx2(t), 248, f"{t}", 7.5, 400, "middle", C_MUTED))
    b.append(line(ax_l, 236, ax_r, 236, C_INK, 1.0))

    # Chunks: (idx, arrival, planned_start, actual_start)
    chunks = [
        (1, 38, 78, 78),
        (2, 58, 98, 98),
        (3, 123, 118, 123),
        (4, 98, 138, 143),
        (5, 118, 158, 163),
    ]
    for idx, arr, ps, act in chunks:
        yy = 148 + (idx - 1) * 17
        b.append(tx(30, yy + 11, f"音频块 {idx}", 7.8, 600))
        # Planned hollow box
        b.append(box(sx2(ps), yy + 1, sx2(ps + 20) - sx2(ps), 12, C_MUTED, 0.04, 2, 0.9, "3 2"))
        # Actual bar
        col = C_GREEN if act == ps else C_RED
        b.append(segment(sx2(act), yy + 1, sx2(act + 20) - sx2(act), 12, col, 0.28))
        b.append(dot(sx2(arr), yy + 7, 2.8, C_BLUE))
        if idx == 3:
            b.append(halo_tx(sx2(145), yy + 10, "123 ms 到 (晚 5 ms)", 7.5, 700, "start", C_RED))
        elif idx == 4:
            b.append(halo_tx(sx2(arr) - 5, yy + 10, "98 ms 已到但须等块 3", 7.5, 600, "end", C_BLUE))
    write_svg("figure-12-03.svg", 680, 268, "\n".join(b))


# ============================================================
# 4. figure-12-04.svg: 音频缓冲耗尽斜率与截图 Agent 跨轮串行闭环 (680 x 236)
# ============================================================
def gen_04():
    b = [tx(340, 17, "长期带宽不足与跨轮闭环约束：缓冲耗尽斜率 vs 截图 Agent 依赖循环", 11.2, 700, "middle")]
    # Left panel: Buffer depletion
    b.append(panel(14, 28, 344, 196, "持续带宽不足下的缓冲耗尽 (播 256 vs 收 130 kbit/s)", C_BLUE))
    ax_l, ax_r, ax_t, ax_b = 58, 336, 56, 194
    def sx(ms):
        return ax_l + (ms / 270.0) * (ax_r - ax_l)
    def sy(kb):
        return ax_b - (kb / 34.0) * (ax_b - ax_t)

    for kb in [0, 10, 20, 30]:
        b.append(line(ax_l, sy(kb), ax_r, sy(kb), C_GRID, 0.7, "3 2"))
        b.append(tx(ax_l - 5, sy(kb) + 3, f"{kb}", 7.5, 400, "end", C_MUTED))
    b.append(tx(24, 126, "待播量", 7.6, 600, "middle"))
    b.append(tx(24, 136, "(kbit)", 7.5, 400, "middle", C_MUTED))
    for ms in [0, 60, 122, 180, 244]:
        b.append(line(sx(ms), ax_t, sx(ms), ax_b, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(ms), ax_b + 12, f"{ms}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(197, 217, "播放开始后的时间 (ms)", 7.7, 600, "middle"))
    b.append(line(ax_l, ax_b, ax_r, ax_b, C_INK, 1.0))
    b.append(line(ax_l, ax_t, ax_l, ax_b, C_INK, 1.0))

    b.append(line(sx(0), sy(15.36), sx(121.9), sy(0), C_AMBER, 2.0))
    b.append(dot(sx(121.9), sy(0), 3.2, C_AMBER))
    b.append(halo_tx(sx(65), sy(10.5), "初始 60 ms -> 0.12 s 耗尽", 7.6, 600, "start", C_AMBER))

    b.append(line(sx(0), sy(30.72), sx(243.8), sy(0), C_BLUE, 2.0))
    b.append(dot(sx(243.8), sy(0), 3.2, C_BLUE))
    b.append(halo_tx(sx(120), sy(21.5), "初始 120 ms -> 0.24 s 耗尽", 7.6, 600, "start", C_BLUE))
    b.append(halo_tx(sx(195), sy(28.5), "下降斜率同为 -126 kbit/s", 7.5, 700, "middle", C_RED))

    # Right panel: Computer Use loop
    b.append(panel(370, 28, 296, 196, "Computer Use 截图 Agent 跨轮串行闭环 (3.5 s/轮)", C_PURPLE))
    # 4 nodes in loop
    b.append(box(390, 66, 98, 40, C_PURPLE, 0.14))
    b.append(tx(439, 83, "1. 截取界面 v", 8.2, 700, "middle", C_PURPLE))
    b.append(tx(439, 97, "0.8 MB 截图", 7.5, 400, "middle"))

    b.append(box(534, 66, 114, 40, C_BLUE, 0.14))
    b.append(tx(591, 83, "2. 上传与模型判断", 8.2, 700, "middle", C_BLUE))
    b.append(tx(591, 97, "1.0+0.2+2.0 = 3.2 s", 7.5, 400, "middle"))

    b.append(box(534, 146, 114, 40, C_AMBER, 0.14))
    b.append(tx(591, 163, "3. 终端执行点击", 8.2, 700, "middle", C_AMBER))
    b.append(tx(591, 177, "局部界面发生变更", 7.5, 400, "middle"))

    b.append(box(390, 146, 98, 40, C_GREEN, 0.14))
    b.append(tx(439, 163, "4. 界面更新 v+1", 8.2, 700, "middle", C_GREEN))
    b.append(tx(439, 177, "观测交互 0.3 s", 7.5, 400, "middle"))

    b.append(line(488, 86, 534, 86, C_BLUE, 1.5, "", "arr-b"))
    b.append(line(591, 106, 591, 146, C_AMBER, 1.5, "", "arr-o"))
    b.append(line(534, 166, 488, 166, C_GREEN, 1.5, "", "arr-g"))
    b.append(line(439, 146, 439, 106, C_RED, 1.5, "3 2", "arr-r"))
    b.append(halo_tx(516, 126, "更新完成后才能截下一轮", 7.6, 700, "middle", C_RED))
    b.append(tx(518, 211, "30 轮串行累积 = 105 s (难以跨轮重叠)", 7.7, 600, "middle", C_INK))
    write_svg("figure-12-04.svg", 680, 236, "\n".join(b))


# ============================================================
# 5. figure-12-05.svg: 端侧内存容量墙与本地三档设备单步下界 (680 x 252)
# ============================================================
def gen_05():
    b = [tx(340, 17, "端侧与本地设备硬边界：内存容量决定并发上下文，访存带宽决定生成速度上限", 11.2, 700, "middle")]
    # Left panel: Mobile RAM residency stack (Qwen3-8B q4_0 = 4.61 GB + 4 GB reserve)
    b.append(panel(14, 28, 332, 212, "手机四档内存容纳 Qwen3-8B q4_0 能力 (8K KV=1.21 GB)", C_PURPLE))
    ax_b, ax_t = 212, 60
    def sy(gb):
        return ax_b - (gb / 25.0) * (ax_b - ax_t)
    for g in [0, 6, 12, 16, 24]:
        b.append(line(48, sy(g), 332, sy(g), C_GRID, 0.7, "3 2"))
        b.append(tx(43, sy(g) + 3, f"{g}", 7.5, 400, "end", C_MUTED))
    b.append(tx(24, 136, "GB", 7.6, 600, "middle"))
    b.append(line(48, ax_b, 332, ax_b, C_INK, 1.0))

    # Required floor 8.61 GB
    b.append(line(48, sy(8.61), 332, sy(8.61), C_RED, 1.2, "4 2"))
    b.append(halo_tx(54, sy(8.61) - 5, "底线 8.61 GB (预留4+权重4.61)", 7.5, 700, "start", C_RED))

    phones = [
        ("6 GB", 6, 0, "缺 2.61 GB", C_RED),
        ("12 GB", 12, 3.39, "余 3.39 (2条8K)", C_AMBER),
        ("16 GB", 16, 7.39, "余 7.39 (6条8K)", C_BLUE),
        ("24 GB", 24, 15.39, "余 15.39 (12条)", C_GREEN),
    ]
    for i, (lbl, tot, rem, note, col) in enumerate(phones):
        xx = 68 + i * 66
        bw = 40
        if tot < 8.61:
            b.append(box(xx, sy(tot), bw, ax_b - sy(tot), C_RED, 0.20, 2))
            b.append(tx(xx + bw/2, sy(tot) - 4, note, 7.5, 700, "middle", C_RED))
        else:
            b.append(box(xx, sy(4.0), bw, ax_b - sy(4.0), C_MUTED, 0.16, 0))
            b.append(box(xx, sy(8.61), bw, sy(4.0) - sy(8.61), C_PURPLE, 0.22, 0))
            b.append(box(xx, sy(tot), bw, sy(8.61) - sy(tot), col, 0.24, 2))
            b.append(halo_tx(xx + bw/2, sy(tot) - 5, note, 7.5, 700, "middle", col))
        b.append(tx(xx + bw/2, ax_b + 13, lbl, 7.8, 600, "middle"))

    # Right panel: Bandwidth lower bound bars
    b.append(panel(358, 28, 308, 212, "Qwen3-8B 单请求 8K Decode 每步读取时间下界", C_BLUE))
    bx_l, bx_r = 456, 610
    def sx(ms):
        return bx_l + (ms / 210.0) * (bx_r - bx_l)
    b.append(line(bx_l, 210, bx_r, 210, C_INK, 1.0))
    for ms in [0, 50, 100, 150, 200]:
        b.append(line(sx(ms), 58, sx(ms), 210, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(ms), 222, f"{ms}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(533, 234, "每步读取下界 (ms)", 7.6, 600, "middle"))

    devs = [
        ("手机 BF16 (84.8 GB/s)", 192.7, "192.7 ms (5.2 tok/s)", C_RED),
        ("手机 q4_0 (84.8 GB/s)", 64.4, "64.4 ms (15.5 tok/s)", C_AMBER),
        ("M3 Ultra BF16 (819)", 19.96, "19.96 ms (50.1 tok/s)", C_BLUE),
        ("RTX PRO 6000 (1792)", 9.12, "9.12 ms (109.6 tok/s)", C_GREEN),
    ]
    for i, (lbl, ms, val, col) in enumerate(devs):
        yy = 66 + i * 36
        b.append(tx(366, yy + 14, lbl, 7.6, 600))
        b.append(box(bx_l, yy, max(5, sx(ms) - bx_l), 20, col, 0.24, 3))
        if ms > 120:
            b.append(halo_tx(sx(ms) - 5, yy + 13, val, 7.5, 700, "end", col))
        else:
            b.append(halo_tx(sx(ms) + 5, yy + 13, val, 7.5, 700, "start", col))
    write_svg("figure-12-05.svg", 680, 252, "\n".join(b))


# ============================================================
# 6. figure-12-06.svg: 跨设备视觉编码划分与 DeepStack 特征膨胀 (680 x 268)
# ============================================================
def gen_06():
    b = [tx(340, 17, "视觉编码跨设备划分：端侧上传完整 DeepStack 特征约膨胀 10 倍", 11.2, 700, "middle")]
    # Top row: Path A Remote encode (boundary aligned at x=258)
    b.append(panel(14, 28, 652, 86, "路径 A: 传压缩图 -> 远端编码 (6.4 Mbit/s 传 0.8 MB = 1.00 s)", C_GREEN))
    b.append(box(28, 52, 92, 46, C_PURPLE, 0.14))
    b.append(tx(74, 71, "端侧截图", 8.2, 700, "middle", C_PURPLE))
    b.append(tx(74, 85, "0.8 MB", 7.6, 400, "middle"))

    b.append(line(212, 46, 212, 108, C_RED, 1.1, "4 2"))
    b.append(line(120, 75, 292, 75, C_GREEN, 1.8, "", "arr-g"))
    b.append(halo_tx(212, 65, "0.8 MB (1.00 s)", 7.6, 700, "middle", C_GREEN))

    b.append(box(292, 52, 126, 46, C_BLUE, 0.14))
    b.append(tx(355, 71, "远端解压缩与 ViT", 8.0, 700, "middle", C_BLUE))
    b.append(tx(355, 85, "640x640 -> 400 token", 7.5, 400, "middle"))

    b.append(line(418, 75, 440, 75, C_BLUE, 1.4, "", "arr-b"))
    b.append(box(440, 52, 108, 46, C_AMBER, 0.14))
    b.append(tx(494, 71, "特征留服务器内", 8.0, 700, "middle", C_AMBER))
    b.append(tx(494, 85, "末层 + 3x DeepStack", 7.5, 400, "middle"))

    b.append(line(548, 75, 570, 75, C_INK, 1.4, "", "arr-k"))
    b.append(box(570, 52, 82, 46, C_GREEN, 0.16))
    b.append(tx(611, 71, "语言模型", 8.0, 700, "middle", C_GREEN))
    b.append(tx(611, 85, "注入中间层", 7.5, 400, "middle"))

    # Middle row: Path B Local encode
    b.append(panel(14, 122, 652, 90, "路径 B: 端侧编码 -> 传 BF16 特征 (6.4 Mbit/s 传 8.192 MB = 10.24 s)", C_RED))
    b.append(box(28, 148, 122, 46, C_BLUE, 0.14))
    b.append(tx(89, 166, "端侧 ViT 编码", 8.1, 700, "middle", C_BLUE))
    b.append(tx(89, 180, "1.31T (4090: 7.9 ms)", 7.5, 400, "middle"))

    b.append(line(150, 171, 172, 171, C_BLUE, 1.4, "", "arr-b"))
    b.append(box(172, 148, 124, 46, C_AMBER, 0.16))
    b.append(tx(234, 166, "4 组 BF16 张量", 8.0, 700, "middle", C_AMBER))
    b.append(tx(234, 180, "[400,10240]=8.192 MB", 7.5, 700, "middle", C_RED))

    b.append(line(368, 142, 368, 206, C_RED, 1.1, "4 2"))
    b.append(line(296, 171, 440, 171, C_RED, 2.0, "", "arr-r"))
    b.append(halo_tx(368, 161, "8.192 MB (10.24 s)", 7.7, 700, "middle", C_RED))

    b.append(box(440, 148, 108, 46, C_PURPLE, 0.14))
    b.append(tx(494, 166, "远端还原 4 分支", 8.0, 700, "middle", C_PURPLE))
    b.append(tx(494, 180, "末层 + 3x DeepStack", 7.5, 400, "middle"))

    b.append(line(548, 171, 570, 171, C_INK, 1.4, "", "arr-k"))
    b.append(box(570, 148, 82, 46, C_GREEN, 0.16))
    b.append(tx(611, 166, "语言模型", 8.0, 700, "middle", C_GREEN))
    b.append(tx(611, 180, "计算互相抵消", 7.5, 400, "middle"))

    # Bottom footer comparison bar
    b.append(panel(14, 218, 652, 36, "反转条件: 6.4 Mbit/s 慢链路传输差 +9.24 s; 400 Gbit/s 快链路仅差 0.15 ms, 转由编码耗时 (7.9 vs 1.3 ms) 决定", C_MUTED, C_INK, 0.04))
    write_svg("figure-12-06.svg", 680, 266, "\n".join(b))


# ============================================================
# 7. figure-12-07.svg: 三级缓存重算起点与会话迁移盈亏平衡曲线 (680 x 248)
# ============================================================
def gen_07():
    b = [tx(340, 17, "状态复用层级与会话迁移盈亏点：复用收益随剩余交互轮数线性累积", 11.2, 700, "middle")]
    # Left panel: 3 cache tiers along E -> P -> D
    b.append(panel(14, 28, 258, 208, "三级缓存在多模态管线中的恢复起点", C_PURPLE))
    tiers = [
        ("1. 原始压缩图片", "0.8 MB", "重做 E + P", C_BLUE, 60),
        ("2. 编码缓存 (EC)", "7.81 MiB", "跳过视觉编码 E", C_AMBER, 118),
        ("3. 视觉 token KV", "56.25 MiB", "跳过 E + 语言前缀 P", C_GREEN, 176),
    ]
    for title, sz, skip, col, yy in tiers:
        b.append(box(28, yy, 230, 44, col, 0.14))
        b.append(tx(38, yy + 17, title, 8.2, 700, "start", col))
        b.append(tx(248, yy + 17, sz, 8.0, 700, "end", C_INK))
        b.append(tx(38, yy + 33, skip, 7.6, 400, "start", C_MUTED))
    b.append(line(143, 104, 143, 118, C_MUTED, 1.2, "", "arr-m"))
    b.append(line(143, 162, 143, 176, C_MUTED, 1.2, "", "arr-m"))

    # Right panel: Migration break-even curve
    b.append(panel(284, 28, 382, 208, "迁移 64 MiB 状态 (80 Mbit/s, 每轮快 0.4 s) 的累计净节省", C_BLUE))
    ax_l, ax_r, ax_t, ax_b = 334, 646, 56, 200
    def sx(n):
        return ax_l + (n / 40.0) * (ax_r - ax_l)
    def sy(g):
        return ax_b - ((g + 10.0) / 20.0) * (ax_b - ax_t)

    for g in [-10, -5, 0, 5, 10]:
        col_g = C_INK if g == 0 else C_GRID
        sw_g = 1.1 if g == 0 else 0.7
        dash_g = "" if g == 0 else "3 2"
        b.append(line(ax_l, sy(g), ax_r, sy(g), col_g, sw_g, dash_g))
        b.append(tx(ax_l - 6, sy(g) + 3, f"{g:+d}" if g != 0 else "0", 7.5, 400, "end", C_MUTED))
    b.append(tx(302, 128, "净节省", 7.6, 600, "middle"))
    b.append(tx(302, 138, "(s)", 7.5, 400, "middle", C_MUTED))

    for n in [0, 10, 20, 30, 40]:
        b.append(line(sx(n), ax_t, sx(n), ax_b, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(n), ax_b + 12, f"{n}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(490, 224, "迁移后剩余交互轮数 N", 7.8, 600, "middle"))
    b.append(line(ax_l, ax_t, ax_l, ax_b, C_INK, 1.0))

    # G1: M = 7.71 s; G2: M = 8.71 s
    b.append(line(sx(0), sy(-7.71), sx(40), sy(0.4 * 40 - 7.71), C_GREEN, 2.0))
    b.append(line(sx(0), sy(-8.71), sx(40), sy(0.4 * 40 - 8.71), C_AMBER, 1.8, "5 3"))
    b.append(dot(sx(20), sy(0.4 * 20 - 7.71), 3.4, C_GREEN))
    b.append(dot(sx(22), sy(0.4 * 22 - 8.71), 3.4, C_AMBER))

    b.append(halo_tx(sx(17.5), sy(4.3), "恢复 1 s: 第 20 轮回本 (+0.29 s)", 7.5, 700, "end", C_GREEN))
    b.append(halo_tx(sx(23), sy(-3.6), "恢复 2 s: 第 22 轮回本", 7.5, 700, "start", C_AMBER))
    b.append(halo_tx(sx(39), sy(8.3) + 12, "40 轮净省 8.3 s", 7.5, 600, "end", C_GREEN))
    write_svg("figure-12-07.svg", 680, 248, "\n".join(b))


# ============================================================
# 8. figure-12-08.svg: 跨设备 TP=2 逐层同步边界 vs PP=4 阶段交接 (680 x 238)
# ============================================================
def gen_08():
    b = [tx(340, 17, "跨设备切分边界：TP 逐层双向归约 vs PP 阶段交接", 11.2, 700, "middle")]
    # Left panel: TP=2 inside 1 layer (x36)
    b.append(panel(14, 28, 378, 198, "TP=2 单层同步 (36 层 x 4 次启动 = 144 次)", C_RED))
    for r, yy in [(0, 62), (1, 140)]:
        b.append(tx(24, yy + 22, f"设备 {r}", 8.2, 700, "start", C_BLUE if r == 0 else C_GREEN))
        b.append(box(68, yy, 78, 38, C_BLUE, 0.15))
        b.append(tx(107, yy + 17, f"Attn 分片 {r}", 7.8, 700, "middle", C_BLUE))
        b.append(tx(107, yy + 30, "局部计算", 7.5, 400, "middle"))

        b.append(box(196, yy, 78, 38, C_GREEN, 0.15))
        b.append(tx(235, yy + 17, f"FFN 分片 {r}", 7.8, 700, "middle", C_GREEN))
        b.append(tx(235, yy + 30, "局部计算", 7.5, 400, "middle"))

        b.append(box(324, yy, 54, 38, C_MUTED, 0.10, 4, 1.0, "3 2"))
        b.append(tx(351, yy + 22, "下一层", 7.8, 600, "middle"))

        b.append(line(146, yy + 19, 196, yy + 19, C_INK, 1.3, "", "arr-k"))
        b.append(line(274, yy + 19, 324, yy + 19, C_INK, 1.3, "", "arr-k"))

    # Two AllReduce sync barriers
    b.append(line(171, 100, 171, 140, C_RED, 1.8, "", "arr-r"))
    b.append(line(171, 140, 171, 100, C_RED, 1.8, "", "arr-r"))
    b.append(halo_tx(171, 123, "AllReduce 1", 7.6, 700, "middle", C_RED))

    b.append(line(299, 100, 299, 140, C_RED, 1.8, "", "arr-r"))
    b.append(line(299, 140, 299, 100, C_RED, 1.8, "", "arr-r"))
    b.append(halo_tx(299, 123, "AllReduce 2", 7.6, 700, "middle", C_RED))

    b.append(tx(203, 206, "144 次串行启动: a=2 us -> 0.29 ms; Wi-Fi (134 us) -> 19.3 ms", 7.5, 600, "middle", C_RED))

    # Right panel: PP=4
    b.append(panel(404, 28, 262, 198, "PP=4 阶段边界交接 (多请求流水)", C_BLUE))
    stages = [("阶段 0", "0~8 层", 422), ("阶段 1", "9~17 层", 486), ("阶段 2", "18~26 层", 550), ("阶段 3", "27~35 层", 614)]
    for i, (st, ly, xx) in enumerate(stages):
        b.append(box(xx, 66, 42, 68, C_PURPLE, 0.14))
        b.append(tx(xx + 21, 92, st, 7.8, 700, "middle", C_PURPLE))
        b.append(tx(xx + 21, 107, ly, 7.5, 400, "middle"))
        if i < 3:
            b.append(line(xx + 42, 100, xx + 64, 100, C_AMBER, 1.6, "", "arr-o"))
    b.append(tx(535, 164, "仅在边界传激活 (每步 3 次)", 7.6, 600, "middle", C_AMBER))
    b.append(tx(535, 184, "多请求并行占用 4 阶段", 7.6, 400, "middle", C_GREEN))
    b.append(tx(535, 206, "大幅减少同步, 适应慢链路", 7.5, 600, "middle", C_BLUE))
    write_svg("figure-12-08.svg", 680, 238, "\n".join(b))


# ============================================================
# 9. figure-12-09.svg: 广域网在途窗口停等 (64 KB) 与慢启动轮次 (680 x 236)
# ============================================================
def gen_09():
    b = [tx(340, 17, "广域网在途窗口限制：窗口耗尽停等 (5.12 Mbit/s) 与慢启动累计轮次", 11.2, 700, "middle")]
    # Top panel: Stop-and-wait 25.6 ms + 100 ms
    b.append(panel(14, 28, 652, 100, "固定 64 KB 窗口在 20 Mbit/s、RTT 100 ms 路径上的停等周期 (有效速率仅 5.12 Mbit/s)", C_BLUE))
    ax_l, ax_r = 88, 636
    def sx(ms):
        return ax_l + (ms / 320.0) * (ax_r - ax_l)
    for ms in [0, 50, 100, 125.6, 150, 200, 251.2, 300]:
        b.append(line(sx(ms), 52, sx(ms), 104, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(ms), 116, f"{ms:g}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(648, 116, "ms", 7.5, 400, "start", C_MUTED))

    b.append(tx(24, 82, "发送端", 8.2, 700))
    for cyc in range(2):
        t0 = cyc * 125.6
        b.append(segment(sx(t0), 66, sx(t0 + 25.6) - sx(t0), 24, C_BLUE, 0.28))
        b.append(tx(sx(t0 + 12.8), 81, "发 25.6", 7.5, 700, "middle", C_BLUE))
        b.append(segment(sx(t0 + 25.6), 66, sx(t0 + 125.6) - sx(t0 + 25.6), 24, C_MUTED, 0.10, 3, 1.0, "3 2"))
        b.append(tx(sx(t0 + 75.6), 81, "窗口耗尽, 等整批确认 100 ms", 7.6, 600, "middle", C_RED))
    b.append(segment(sx(251.2), 66, sx(276.8) - sx(251.2), 24, C_BLUE, 0.28))
    b.append(tx(sx(264), 81, "发 25.6", 7.5, 700, "middle", C_BLUE))

    # Bottom panel: Slow start 5 rounds for 355 KB
    b.append(panel(14, 136, 652, 88, "慢启动 (IW = 10 x 1,460 B = 14.6 KB) 逐轮翻倍增长: 355 KB 语音请求需 5 轮 RTT", C_AMBER))
    rounds = [
        ("第 1 轮", 14.6, 14.6, C_BLUE),
        ("第 2 轮", 29.2, 43.8, C_BLUE),
        ("第 3 轮", 58.4, 102.2, C_BLUE),
        ("第 4 轮", 116.8, 219.0, C_AMBER),
        ("第 5 轮", 233.6, 452.6, C_GREEN),
    ]
    for i, (rname, cur, cum, col) in enumerate(rounds):
        xx = 34 + i * 126
        b.append(box(xx, 162, 108, 48, col, 0.14))
        b.append(tx(xx + 54, 177, f"{rname}: +{cur:.1f} KB", 7.6, 700, "middle", col))
        b.append(tx(xx + 54, 193, f"累计 {cum:.1f} KB", 7.6, 600, "middle", C_INK))
        b.append(tx(xx + 54, 205, "覆盖 355 KB" if cum >= 355 else "不足 355 KB", 7.5, 400, "middle", C_GREEN if cum >= 355 else C_MUTED))
        if i < 4:
            b.append(line(xx + 108, 186, xx + 126, 186, C_MUTED, 1.3, "", "arr-m"))
    write_svg("figure-12-09.svg", 680, 236, "\n".join(b))


# ============================================================
# 10. figure-12-10.svg: 随机丢包路径测量 (BBR) 与 FEC 对比对数耗时 (680 x 252)
# ============================================================
def gen_10():
    b = [tx(340, 17, "丢包不含拥塞信息的跨地域路径：丢包反推崩塌 vs BBR 测速与自适应 FEC", 11.2, 700, "middle")]
    # Left panel: Loss vs Rate curve showing flat 14% until 333 Mbit/s knee
    b.append(panel(14, 28, 316, 212, "Irvine -> 贵阳实测: 随机丢包与容量膝点 (333 Mbit/s)", C_PURPLE))
    ax_l, ax_r, ax_t, ax_b = 58, 312, 58, 202
    def sx(r):
        return ax_l + (r / 650.0) * (ax_r - ax_l)
    def sy(p):
        return ax_b - (p / 50.0) * (ax_b - ax_t)

    for pv in [0, 14, 30, 44]:
        b.append(line(ax_l, sy(pv), ax_r, sy(pv), C_GRID, 0.7, "3 2"))
        b.append(tx(ax_l - 5, sy(pv) + 3, f"{pv}%", 7.5, 400, "end", C_MUTED))
    for rv in [0, 150, 333, 600]:
        b.append(line(sx(rv), ax_t, sx(rv), ax_b, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(rv), ax_b + 12, f"{rv}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(185, 226, "发送速率 (Mbit/s)", 7.7, 600, "middle"))
    b.append(line(ax_l, ax_b, ax_r, ax_b, C_INK, 1.0))
    b.append(line(ax_l, ax_t, ax_l, ax_b, C_INK, 1.0))

    b.append(polyline([(sx(1), sy(14)), (sx(300), sy(14)), (sx(333), sy(14)), (sx(600), sy(44))], C_RED, 2.0))
    b.append(dot(sx(300), sy(14), 3.2, C_GREEN))
    b.append(dot(sx(333), sy(14), 3.4, C_PURPLE))
    b.append(dot(sx(600), sy(44), 3.2, C_RED))
    b.append(halo_tx(sx(150), sy(19), "1~300 Mbit/s 恒定 14% 随机丢包", 7.5, 600, "middle", C_BLUE))
    b.append(halo_tx(sx(333) - 6, sy(7), "膝点 333 Mbit/s", 7.6, 700, "end", C_PURPLE))
    b.append(halo_tx(sx(590), sy(44) + 14, "拥塞丢包 44%", 7.5, 700, "end", C_RED))

    # Right panel: Log-scale completion time bars for 354,640 bytes
    b.append(panel(342, 28, 324, 212, "传送 354,640 B 完成时间对比 (横轴对数刻度)", C_BLUE))
    bx_l, bx_r = 456, 636
    def sxl(t):
        # log10 from 0.1 to 25 s
        return bx_l + (math.log10(t) - (-1.0)) / (math.log10(25.0) - (-1.0)) * (bx_r - bx_l)
    b.append(line(bx_l, 202, bx_r, 202, C_INK, 1.0))
    for tv in [0.1, 0.3, 1.0, 3.0, 10.0, 20.0]:
        b.append(line(sxl(tv), 56, sxl(tv), 202, C_GRID, 0.7, "3 2"))
        b.append(tx(sxl(tv), 214, f"{tv:g}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(546, 227, "完成时间 (s, 对数坐标)", 7.7, 600, "middle"))

    rows = [
        ("串行理论下界", 0.2385, "0.239 s", C_BLUE),
        ("BBR + FEC (308包)", 0.2407, "0.241 s (99.9%)", C_GREEN),
        ("逐轮选择性重传期望", 0.756, "0.756 s", C_AMBER),
        ("逐轮重传 p99 (6轮)", 1.239, "1.239 s", C_PURPLE),
        ("Mathis TCP 上界", 18.33, "18.33 s (仅发送)", C_RED),
    ]
    for i, (lbl, tv, val, col) in enumerate(rows):
        yy = 62 + i * 28
        b.append(tx(350, yy + 12, lbl, 7.6, 600))
        b.append(box(bx_l, yy, max(5, sxl(tv) - bx_l), 17, col, 0.25, 3))
        if tv > 5.0:
            b.append(halo_tx(sxl(tv) - 5, yy + 12, val, 7.5, 700, "end", col))
        else:
            b.append(halo_tx(sxl(tv) + 5, yy + 12, val, 7.5, 700, "start", col))
    write_svg("figure-12-10.svg", 680, 252, "\n".join(b))


# ============================================================
# 11. figure-12-11.svg: 共享链路发送调度与整体有序 vs 逐流交付 (680 x 240)
# ============================================================
def gen_11():
    b = [tx(340, 17, "多流共享链路：发送优先级改变占用时段，逐流交付消除队头阻塞", 11.2, 700, "middle")]
    # Top panel: Sending priority
    b.append(panel(14, 28, 652, 92, "发送调度比较: 谁先占用链路出口 (图片需 5 s, 音频需 1 s)", C_BLUE))
    ax_l, ax_r = 104, 626
    def sx(t):
        return ax_l + (t / 7.5) * (ax_r - ax_l)
    for t in range(8):
        b.append(line(sx(t), 48, sx(t), 108, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(t), 117, f"{t} s", 7.5, 400, "middle", C_MUTED))

    b.append(tx(24, 66, "FIFO 顺序", 8.0, 600))
    b.append(segment(sx(0), 53, sx(5) - sx(0), 18, C_AMBER, 0.22))
    b.append(tx(sx(2.5), 65, "发图片 (0~5 s)", 7.6, 600, "middle", C_AMBER))
    b.append(segment(sx(5), 53, sx(6) - sx(5), 18, C_BLUE, 0.25))
    b.append(tx(sx(5.5), 65, "音频", 7.5, 700, "middle", C_BLUE))
    b.append(tx(sx(6.05), 65, "6 s 完", 7.5, 600, "start", C_MUTED))

    b.append(tx(24, 94, "音频优先", 8.0, 700, "start", C_GREEN))
    b.append(segment(sx(0), 81, sx(3) - sx(0), 18, C_GREEN, 0.26))
    b.append(tx(sx(1.5), 93, "发音频 (0~3 s)", 7.6, 700, "middle", C_GREEN))
    b.append(segment(sx(3), 81, sx(6) - sx(3), 18, C_AMBER, 0.22))
    b.append(tx(sx(4.5), 93, "图片延续至 6 s (晚 1 s)", 7.6, 600, "middle", C_AMBER))

    # Bottom panel: Receive delivery (Audio ready 3 s, Image ready 7 s)
    b.append(panel(14, 128, 652, 104, "接收端交付比较: 音频 3 s 齐备、图片 7 s 齐备 (HTTP/2 整体有序 vs HTTP/3 QUIC 逐流)", C_PURPLE))
    for t in range(8):
        b.append(line(sx(t), 148, sx(t), 220, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(t), 229, f"{t} s", 7.5, 400, "middle", C_MUTED))

    # Row 1: HTTP/2 HoL
    b.append(tx(24, 166, "HTTP/2 (TCP)", 7.8, 700, "start", C_RED))
    b.append(segment(sx(0), 153, sx(3) - sx(0), 16, C_BLUE, 0.22))
    b.append(tx(sx(1.5), 164, "音频接收", 7.5, 600, "middle", C_BLUE))
    b.append(segment(sx(3), 153, sx(7) - sx(3), 16, C_RED, 0.16, 3, 1.0, "3 2"))
    b.append(tx(sx(5.0), 164, "队头阻塞: 等图片补齐 4 s", 7.6, 700, "middle", C_RED))
    b.append(dot(sx(7), 161, 3.2, C_RED))
    b.append(tx(sx(7) + 5, 164, "7 s 交付", 7.5, 700, "start", C_RED))

    # Row 2: QUIC per-stream
    b.append(tx(24, 196, "HTTP/3 (QUIC)", 7.8, 700, "start", C_GREEN))
    b.append(segment(sx(0), 183, sx(3) - sx(0), 16, C_GREEN, 0.28))
    b.append(tx(sx(1.5), 194, "音频接收", 7.5, 700, "middle", C_GREEN))
    b.append(dot(sx(3), 191, 3.2, C_GREEN))
    b.append(halo_tx(sx(3) + 6, 194, "3 s 立即交付 (省 4 s)", 7.6, 700, "start", C_GREEN))
    b.append(segment(sx(0), 203, sx(7) - sx(0), 14, C_AMBER, 0.20))
    b.append(tx(sx(3.5), 213, "图片流独立重传至 7 s 交付", 7.5, 400, "middle", C_AMBER))
    b.append(dot(sx(7), 210, 2.8, C_AMBER))
    write_svg("figure-12-11.svg", 680, 244, "\n".join(b))


# ============================================================
# 12. figure-12-12.svg: Queqiao 跨地域语音时延拆解与基线调优归因 (680 x 242)
# ============================================================
def gen_12():
    b = [tx(340, 17, "跨地域语音调用归因 (贵阳 <-> Irvine, 354,640 B, RTT 200 ms, 模型 30 ms)", 11.2, 700, "middle")]
    b.append(panel(14, 28, 652, 202, "控制连接准备、窗口放大与节奏后的完整请求耗时对比 (计时: 发起 -> 收齐)", C_BLUE))
    ax_l, ax_r = 128, 616
    def sx(ms):
        return ax_l + (ms / 1280.0) * (ax_r - ax_l)
    b.append(line(ax_l, 202, ax_r, 202, C_INK, 1.0))
    for ms in [0, 200, 400, 600, 800, 1000, 1200]:
        b.append(line(sx(ms), 54, sx(ms), 202, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(ms), 215, f"{ms}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(372, 227, "请求耗时中位数 (ms)", 7.7, 600, "middle"))

    # Physical floor reference line at 238.5 ms
    b.append(line(sx(238.5), 54, sx(238.5), 202, C_GREEN, 1.3, "4 2"))
    b.append(halo_tx(sx(238.5) + 4, 62, "物理下界 238.5 ms (200+8.5+30)", 7.5, 700, "start", C_GREEN))

    rows = [
        ("冷建链直接路径", 1185.3, [(0, 238.5, C_BLUE), (238.5, 1185.3, C_RED)], "1185.3 ms (约 947 ms 来自握手/慢启动)", C_RED),
        ("冷建链 Queqiao", 301.6, [(0, 238.5, C_BLUE), (238.5, 301.6, C_AMBER)], "301.6 ms (共享路径状态, 减 0.89 s)", C_AMBER),
        ("保持连接+调优直接", 240.9, [(0, 238.5, C_BLUE), (238.5, 240.9, C_MUTED)], "240.9 ms (接近物理下界)", C_BLUE),
        ("保持连接+调优 Queqiao", 236.5, [(0, 236.5, C_GREEN)], "236.5 ms (差距缩至 4 ms < RTT 波动)", C_GREEN),
    ]
    for i, (lbl, tot, segs, note, col) in enumerate(rows):
        yy = 74 + i * 31
        b.append(tx(22, yy + 14, lbl, 7.8, 600))
        for s0, s1, sc in segs:
            b.append(segment(sx(s0), yy, max(2.0, sx(s1) - sx(s0)), 20, sc, 0.25))
        if tot < 350:
            b.append(halo_tx(sx(tot) + 6, yy + 14, note, 7.6, 700, "start", col))
        else:
            b.append(halo_tx(sx(tot) - 8, yy + 14, note, 7.6, 700, "end", col))
    write_svg("figure-12-12.svg", 680, 242, "\n".join(b))


# ============================================================
# 13. figure-12-13.svg: 无线空口固定交换开销与语音取消双并行路径 (680 x 244)
# ============================================================
def gen_13():
    b = [tx(340, 17, "无线空口帧开销 (OFDM 54/6) 与取消双路径时间线", 11.2, 700, "middle")]
    # Left panel: Air interface frame exchange anatomy
    b.append(panel(14, 28, 376, 204, "无线单跳空口: 94 us 固定项限制短报文收益", C_AMBER))
    ax_l, ax_r = 80, 366
    def sx(us):
        return ax_l + (us / 320.0) * (ax_r - ax_l)
    for us in [0, 100, 200, 300]:
        b.append(line(sx(us), 56, sx(us), 178, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(us), 190, f"{us}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(223, 203, "空口占用 (us)", 7.6, 600, "middle"))
    b.append(line(ax_l, 178, ax_r, 178, C_INK, 1.0))

    # Row 1: Data frame 302 us
    b.append(tx(22, 84, "数据帧", 7.8, 700))
    segs1 = [(0, 34, C_MUTED, "34"), (34, 242, C_BLUE, "PPDU 208 us"), (242, 258, C_PURPLE, ""), (258, 302, C_AMBER, "44")]
    for s0, s1, col, tlbl in segs1:
        b.append(segment(sx(s0), 68, sx(s1) - sx(s0), 22, col, 0.25))
        if tlbl:
            b.append(tx(sx((s0 + s1)/2), 82, tlbl, 7.5, 600, "middle", col if col != C_MUTED else C_INK))
    b.append(tx(sx(302) + 4, 82, "302", 7.6, 700, "start", C_BLUE))

    # Row 2: ACK frame 134 us
    b.append(tx(22, 134, "确认帧", 7.8, 700))
    segs2 = [(0, 34, C_MUTED, "34"), (34, 74, C_GREEN, "40"), (74, 90, C_PURPLE, ""), (90, 134, C_AMBER, "44")]
    for s0, s1, col, tlbl in segs2:
        b.append(segment(sx(s0), 118, sx(s1) - sx(s0), 22, col, 0.25))
        if tlbl:
            b.append(tx(sx((s0 + s1)/2), 132, tlbl, 7.5, 600, "middle", col if col != C_MUTED else C_INK))
    b.append(tx(sx(134) + 5, 132, "134 us (固定占 94 us)", 7.6, 700, "start", C_RED))

    b.append(tx(202, 222, "34 DIFS + 16 SIFS + 44 MAC ACK = 94 us; ACK 减半省 2.1 s", 7.5, 600, "middle", C_INK))

    # Right panel: Cancel dual path
    b.append(panel(402, 28, 264, 204, "取消指令触发本地与远端并行路径", C_PURPLE))
    b.append(box(476, 54, 116, 30, C_RED, 0.16))
    b.append(tx(534, 73, "t = 0: 触发取消", 8.0, 700, "middle", C_RED))

    b.append(box(414, 114, 114, 52, C_GREEN, 0.14))
    b.append(tx(471, 132, "本地路径", 8.1, 700, "middle", C_GREEN))
    b.append(tx(471, 146, "清空 60 ms 队列", 7.5, 400, "middle"))
    b.append(tx(471, 159, "立即停播", 7.5, 600, "middle", C_GREEN))

    b.append(box(540, 114, 114, 52, C_BLUE, 0.14))
    b.append(tx(597, 132, "远端信令", 8.1, 700, "middle", C_BLUE))
    b.append(tx(597, 146, "传播延迟 100 ms", 7.5, 400, "middle"))
    b.append(tx(597, 159, "到达后停算 GPU", 7.5, 600, "middle", C_BLUE))

    b.append(line(510, 84, 471, 114, C_GREEN, 1.5, "", "arr-g"))
    b.append(line(558, 84, 597, 114, C_BLUE, 1.5, "3 2", "arr-b"))
    b.append(tx(534, 194, "停播由本地决定; 停算由信令决定", 7.5, 600, "middle", C_INK))
    b.append(tx(534, 212, "操作须记编号, 防重试成重复执行", 7.5, 400, "middle", C_MUTED))
    write_svg("figure-12-13.svg", 680, 244, "\n".join(b))


# ============================================================
# 14. figure-12-14.svg: 双路径分流共同出口瓶颈与故障域复制模型 (680 x 238)
# ============================================================
def gen_14():
    b = [tx(340, 17, "双路径无线协同：带宽分流共同出口 vs 端点故障域", 11.2, 700, "middle")]
    # Left panel: Dual path split & shared bottleneck
    b.append(panel(14, 28, 326, 198, "30 MB 分流: 独立双路 8 s vs 24 Mbit/s 出口 10 s", C_BLUE))
    b.append(box(26, 98, 66, 44, C_PURPLE, 0.14))
    b.append(tx(59, 118, "30 MB", 8.2, 700, "middle", C_PURPLE))
    b.append(tx(59, 132, "分流", 7.5, 400, "middle"))

    # Upper path 20 Mbit/s
    b.append(box(122, 60, 88, 36, C_BLUE, 0.14))
    b.append(tx(166, 76, "20 Mbit/s", 7.8, 700, "middle", C_BLUE))
    b.append(tx(166, 89, "20 MB (8.0 s)", 7.5, 400, "middle"))

    # Lower path 10 Mbit/s
    b.append(box(122, 144, 88, 36, C_GREEN, 0.14))
    b.append(tx(166, 160, "10 Mbit/s", 7.8, 700, "middle", C_GREEN))
    b.append(tx(166, 173, "10 MB (8.0 s)", 7.5, 400, "middle"))

    b.append(line(92, 108, 122, 78, C_BLUE, 1.4, "", "arr-b"))
    b.append(line(92, 132, 122, 162, C_GREEN, 1.4, "", "arr-g"))

    b.append(box(242, 96, 86, 48, C_RED, 0.16))
    b.append(tx(285, 114, "共同出口", 8.1, 700, "middle", C_RED))
    b.append(tx(285, 127, "24 Mbit/s", 7.5, 600, "middle", C_RED))
    b.append(tx(285, 139, ">= 10 s", 7.5, 700, "middle"))

    b.append(line(210, 78, 242, 110, C_BLUE, 1.4, "", "arr-b"))
    b.append(line(210, 162, 242, 130, C_GREEN, 1.4, "", "arr-g"))
    b.append(tx(177, 210, "单快路 12 s; 独立双路 8 s; 共出口限至 10 s", 7.5, 600, "middle", C_INK))

    # Right panel: Replication failure domain
    b.append(panel(352, 28, 314, 198, "双路复制冗余: 共同端点 q=2% 决定上限", C_RED))
    b.append(box(366, 98, 66, 44, C_PURPLE, 0.14))
    b.append(tx(399, 118, "复制双份", 8.0, 700, "middle", C_PURPLE))
    b.append(tx(399, 132, "5.12->10.2 KB", 7.5, 400, "middle"))

    b.append(box(462, 62, 88, 34, C_AMBER, 0.14))
    b.append(tx(506, 77, "路径 1", 7.8, 700, "middle", C_AMBER))
    b.append(tx(506, 89, "p1 = 0.10", 7.5, 400, "middle"))

    b.append(box(462, 144, 88, 34, C_AMBER, 0.14))
    b.append(tx(506, 159, "路径 2", 7.8, 700, "middle", C_AMBER))
    b.append(tx(506, 171, "p2 = 0.05", 7.5, 400, "middle"))

    b.append(line(432, 108, 462, 79, C_AMBER, 1.4, "", "arr-o"))
    b.append(line(432, 132, 462, 161, C_AMBER, 1.4, "", "arr-o"))

    b.append(box(578, 92, 76, 56, C_RED, 0.16))
    b.append(tx(616, 110, "共同端点", 8.0, 700, "middle", C_RED))
    b.append(tx(616, 123, "q = 0.02", 7.8, 700, "middle", C_RED))
    b.append(tx(616, 137, "序号去重", 7.5, 400, "middle"))

    b.append(line(550, 79, 578, 108, C_AMBER, 1.4, "", "arr-o"))
    b.append(line(550, 161, 578, 132, C_AMBER, 1.4, "", "arr-o"))
    b.append(tx(509, 200, "总失败 = q + (1-q)p1p2 = 2.5%", 7.6, 700, "middle", C_RED))
    b.append(tx(509, 214, "单加固链路最低仍 2%, 须跨故障域", 7.5, 400, "middle", C_MUTED))
    write_svg("figure-12-14.svg", 680, 238, "\n".join(b))


# ============================================================
# 15. figure-12-15.svg: 端边云三档 20 轮任务分解与云上行变化曲线 (680 x 258)
# ============================================================
def gen_15():
    b = [tx(340, 17, "端边云三档部署联合比较 (剩余 20 轮截图任务, Qwen3-8B q4_0, 期限 45 s)", 11.2, 700, "middle")]
    # Left panel: 3 stacked bars against 45 s deadline
    b.append(panel(14, 28, 336, 218, "三档执行位置阶段耗时分解 (端侧超期, 云端更省电)", C_BLUE))
    ax_l, ax_r = 74, 332
    def sx(s):
        return ax_l + (s / 68.0) * (ax_r - ax_l)
    for s in [0, 15, 30, 45, 60]:
        b.append(line(sx(s), 54, sx(s), 202, C_GRID, 0.7, "3 2"))
        b.append(tx(sx(s), 214, f"{s} s", 7.5, 400, "middle", C_MUTED))
    b.append(line(ax_l, 202, ax_r, 202, C_INK, 1.0))
    b.append(line(sx(45), 62, sx(45), 202, C_RED, 1.5, "4 2"))
    b.append(halo_tx(sx(45), 58, "期限 45 s", 7.6, 700, "middle", C_RED))

    tiers = [
        ("端侧手机", [(0, 6.0, C_PURPLE), (6.0, 64.0, C_RED)], "64.0 s (518~680 J)", C_RED, 82),
        ("附近工作站", [(0, 0.27, C_AMBER), (0.27, 6.27, C_PURPLE), (6.27, 9.01, C_GREEN), (9.01, 9.41, C_MUTED), (9.41, 11.01, C_BLUE)], "11.0 s (1.81 kJ)", C_GREEN, 124),
        ("云地域 H100", [(0, 0.14, C_AMBER), (0.14, 6.14, C_PURPLE), (6.14, 7.61, C_GREEN), (7.61, 11.61, C_MUTED), (11.61, 31.61, C_BLUE)], "31.6 s (1.12 kJ)", C_BLUE, 166),
    ]
    for lbl, segs, note, nc, yy in tiers:
        b.append(tx(22, yy + 14, lbl, 7.7, 700))
        for s0, s1, col in segs:
            b.append(segment(sx(s0), yy, max(2.0, sx(s1) - sx(s0)), 22, col, 0.28))
        if yy == 82:
            b.append(halo_tx(sx(64) - 4, yy + 14, note, 7.5, 700, "end", nc))
        else:
            b.append(halo_tx(sx(segs[-1][1]) + 4, yy + 14, note, 7.5, 700, "start", nc))

    # Legend inside bottom of left panel
    leg = [("准备", C_AMBER, 44), ("终端", C_PURPLE, 88), ("模型", C_GREEN, 132), ("传播", C_MUTED, 176), ("上传", C_BLUE, 220)]
    for ll, lc, lx in leg:
        b.append(box(lx, 226, 8, 8, lc, 0.30, 1))
        b.append(tx(lx + 11, 233, ll, 7.5, 400))

    # Right panel: T_cloud(b) = 11.6 + 128/b curve
    b.append(panel(362, 28, 304, 218, "云上行速率对选择的影响: T(b) = 11.6 + 128/b", C_PURPLE))
    bx_l, bx_r, by_t, by_b = 406, 646, 56, 202
    def sxb(bw):
        return bx_l + ((bw - 2.0) / 18.0) * (bx_r - bx_l)
    def syb(t):
        return by_b - (t / 70.0) * (by_b - by_t)
    for t in [0, 20, 45, 60]:
        b.append(line(bx_l, syb(t), bx_r, syb(t), C_RED if t == 45 else C_GRID, 1.2 if t == 45 else 0.7, "4 2" if t == 45 else "3 2"))
        b.append(tx(bx_l - 5, syb(t) + 3, f"{t}", 7.5, 400, "end", C_RED if t == 45 else C_MUTED))
    for bw in [2.5, 5, 10, 15, 20]:
        b.append(line(sxb(bw), by_t, sxb(bw), by_b, C_GRID, 0.7, "3 2"))
        b.append(tx(sxb(bw), by_b + 12, f"{bw:g}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(526, 228, "云路径上行速率 b (Mbit/s)", 7.6, 600, "middle"))
    b.append(line(bx_l, by_b, bx_r, by_b, C_INK, 1.0))
    b.append(line(bx_l, by_t, bx_l, by_b, C_INK, 1.0))

    # Near workstation flat 11.0 s line
    b.append(line(bx_l, syb(11.0), bx_r, syb(11.0), C_GREEN, 1.6, "5 3"))
    b.append(halo_tx(sxb(19.5), syb(11.0) + 12, "附近工作站 11.0 s", 7.5, 700, "end", C_GREEN))

    pts = [(sxb(bw), syb(min(68.0, 11.6 + 128.0 / bw))) for bw in [2.2 + i * 0.4 for i in range(45)]]
    b.append(polyline(pts, C_BLUE, 2.0))
    b.append(dot(sxb(3.83), syb(45.0), 3.4, C_RED))
    b.append(halo_tx(sxb(4.4), syb(45.0) - 7, "达标门槛 b >= 3.8 Mbit/s", 7.5, 700, "start", C_RED))
    b.append(halo_tx(sxb(19.5), syb(18.0) - 8, "渐近线 11.6 s > 11.0 s", 7.5, 600, "end", C_BLUE))
    write_svg("figure-12-15.svg", 680, 258, "\n".join(b))


# ============================================================
# 16. figure-12-16.svg: 断连进度恢复对比与 Amdahl 全链路加速封顶 (680 x 240)
# ============================================================
def gen_16():
    b = [tx(340, 17, "断连恢复边界与全链路加速上限：进度持久化决定是否按期交付", 11.2, 700, "middle")]
    # Left panel: Round 10 disconnect recovery
    b.append(panel(14, 28, 396, 200, "云端第 10 轮结束时断连 (每轮 1.57 s, 恢复连接 1 s)", C_RED))
    ax_l, ax_r = 104, 394
    def sx(s):
        return ax_l + (s / 52.0) * (ax_r - ax_l)
    for s in [0, 15, 31.6, 45]:
        b.append(line(sx(s), 54, sx(s), 192, C_RED if s == 45 else C_GRID, 1.3 if s == 45 else 0.7, "4 2" if s == 45 else "3 2"))
        b.append(tx(sx(s), 204, f"{s:g} s", 7.5, 400, "middle", C_RED if s == 45 else C_MUTED))
    b.append(line(ax_l, 192, ax_r, 192, C_INK, 1.0))

    # Row 1: Saved 1-9, redo 10
    b.append(tx(22, 86, "保留前 9 轮", 7.8, 700, "start", C_GREEN))
    b.append(tx(22, 98, "只重做第 10 轮", 7.5, 400))
    for k in range(9):
        b.append(segment(sx(k * 1.57), 74, sx(1.57) - sx(0), 22, C_GREEN, 0.28))
    b.append(segment(sx(9 * 1.57), 74, sx(1.57) - sx(0), 22, C_AMBER, 0.25))
    b.append(segment(sx(10 * 1.57), 74, sx(1.0) - sx(0), 22, C_MUTED, 0.24))
    b.append(segment(sx(10 * 1.57 + 1.0), 74, sx(1.57) - sx(0), 22, C_AMBER, 0.34))
    b.append(segment(sx(11 * 1.57 + 1.0), 74, sx(10 * 1.57) - sx(0), 22, C_BLUE, 0.22))
    b.append(tx(sx(34.2) + 4, 88, "34.2 s (达标)", 7.5, 700, "start", C_GREEN))

    # Row 2: Lost 1-10, redo all 10
    b.append(tx(22, 142, "进度全丢失", 7.8, 700, "start", C_RED))
    b.append(tx(22, 154, "重做前 10 轮", 7.5, 400))
    for k in range(10):
        b.append(segment(sx(k * 1.57), 130, sx(1.57) - sx(0), 22, C_AMBER, 0.22))
    b.append(segment(sx(10 * 1.57), 130, sx(1.0) - sx(0), 22, C_MUTED, 0.24))
    for k in range(10):
        b.append(segment(sx(10 * 1.57 + 1.0 + k * 1.57), 130, sx(1.57) - sx(0), 22, C_RED, 0.28))
    b.append(segment(sx(20 * 1.57 + 1.0), 130, sx(10 * 1.57) - sx(0), 22, C_BLUE, 0.22))
    b.append(halo_tx(sx(44.2), 166, "48.3 s (超期)", 7.5, 700, "end", C_RED))

    b.append(tx(244, 219, "前 10 轮原时间 + 恢复 1 s + 重做开销 (2.57 s vs 16.7 s) + 后 10 轮", 7.5, 400, "middle", C_MUTED))

    # Right panel: Amdahl full-task speedup ceiling
    b.append(panel(422, 28, 244, 200, "固定轨迹下只加速模型的 Amdahl 上限", C_BLUE))
    rx_l, rx_r = 492, 646
    def sxr(s):
        return rx_l + (s / 11.0) * (rx_r - rx_l)
    for s in [0, 2, 5, 10]:
        b.append(line(sxr(s), 56, sxr(s), 192, C_GRID, 0.7, "3 2"))
        b.append(tx(sxr(s), 204, f"{s} s", 7.5, 400, "middle", C_MUTED))
    b.append(line(rx_l, 192, rx_r, 192, C_INK, 1.0))

    arows = [
        ("原任务", 8.0, 2.0, "10.0 s", C_BLUE, 72),
        ("模型快 10x", 0.8, 2.0, "2.8 s (3.57x)", C_GREEN, 114),
        ("模型趋零", 0.0, 2.0, "2.0 s 串行下界", C_RED, 156),
    ]
    for lbl, tm, ts, note, col, yy in arows:
        b.append(tx(430, yy + 14, lbl, 7.6, 600))
        if tm > 0:
            b.append(segment(sxr(0), yy, sxr(tm) - sxr(0), 20, col, 0.26))
        b.append(segment(sxr(tm), yy, sxr(ts) - sxr(0), 20, C_AMBER, 0.28))
        b.append(halo_tx(sxr(tm + ts) + 4 if tm + ts < 5 else sxr(tm + ts) - 4, yy + 14, note, 7.5, 700, "start" if tm + ts < 5 else "end", col))

    b.append(box(454, 212, 8, 8, C_BLUE, 0.28, 1))
    b.append(tx(465, 219, "模型部分", 7.5, 400))
    b.append(box(522, 212, 8, 8, C_AMBER, 0.30, 1))
    b.append(tx(533, 219, "不可重叠工具/网络 (2 s)", 7.5, 400))
    write_svg("figure-12-16.svg", 680, 240, "\n".join(b))


if __name__ == "__main__":
    for i in range(1, 17):
        globals()[f"gen_{i:02d}"]()
    print("Generated 16 SVGs in", OUT)

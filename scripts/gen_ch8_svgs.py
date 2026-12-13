import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "Chapters" / "figures" / "chapter-08"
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

# Keep the original design grid so timeline and chart units stay proportional.
OUTPUT_WIDTH = 1140


def svg_wrap(w, h, body):
    scale = OUTPUT_WIDTH / w
    w, h = OUTPUT_WIDTH, math.ceil(h * scale)
    body = f'<g transform="scale({scale})">\n{body}\n</g>'
    return (
        f"<?xml version='1.0' encoding='utf-8'?>\n"
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'font-family="Microsoft YaHei, PingFang SC, Noto Sans CJK SC, sans-serif" '
        f'font-weight="400" fill="currentColor" style="color:{C_INK}" '
        f'viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
        f"{DEFS}\n{body}\n</svg>\n"
    )


def write_svg(name, w, h, body):
    (OUT / name).write_text(svg_wrap(w, h, body), encoding="utf-8")

def panel(x, y, w, h, title, color=C_MUTED, accent=C_INK, fill_op=0.03):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" '
        f'fill="{color}" fill-opacity="{fill_op}" stroke="{color}" stroke-opacity="0.40" stroke-width="1.1"/>\n'
        f'<text x="{x + w/2:.1f}" y="{y + 17}" font-size="9.5" font-weight="700" text-anchor="middle" fill="{accent}">{title}</text>\n'
    )

# ============================================================
# 1. figure-08-01.svg (680 x 232)
# ============================================================
def gen_01():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">请求跨迭代执行位置切换与单请求 7 秒时限时间线</text>']
    # Left panel: iteration slots
    b.append(panel(14, 30, 266, 190, "1. 迭代边界槽位动态复用", C_BLUE, C_INK))
    iters = [
        (60, "迭代 0", "A: Prefill+首字", C_BLUE, "B: Prefill+首字", C_GREEN),
        (110, "迭代 1", "A: Decode 步1", C_BLUE, "B: 步2 退出", C_MUTED),
        (160, "迭代 2", "A: Decode 步2", C_BLUE, "C: 接替槽 1", C_AMBER),
    ]
    b.append('<text x="114" y="56" font-size="8.0" font-weight="600" text-anchor="middle" fill="#64748b">槽位 0</text>')
    b.append('<text x="220" y="56" font-size="8.0" font-weight="600" text-anchor="middle" fill="#64748b">槽位 1</text>')
    for y, it_lbl, s0, c0, s1, c1 in iters:
        b.append(f'<text x="22" y="{y+19}" font-size="8.2" font-weight="700" fill="{C_INK}">{it_lbl}</text>')
        b.append(f'<rect x="64" y="{y}" width="100" height="30" rx="4" fill="{c0}" fill-opacity="0.14" stroke="{c0}" stroke-width="1.2"/>')
        b.append(f'<text x="114" y="{y+18}" font-size="8.0" font-weight="600" text-anchor="middle" fill="{C_INK}">{s0}</text>')
        op = "0.08" if c1 == C_MUTED else "0.14"
        dash = ' stroke-dasharray="3 2"' if c1 == C_MUTED else ''
        b.append(f'<rect x="170" y="{y}" width="100" height="30" rx="4" fill="{c1}" fill-opacity="{op}" stroke="{c1}" stroke-width="1.2"{dash}/>')
        b.append(f'<text x="220" y="{y+18}" font-size="8.0" font-weight="600" text-anchor="middle" fill="{C_INK}">{s1}</text>')
    b.append(f'<path d="M 220 140 V 158" stroke="{C_AMBER}" stroke-width="1.5" marker-end="url(#arr-o)"/>')
    b.append(f'<text x="147" y="208" font-size="8.0" text-anchor="middle" fill="{C_MUTED}">请求身份与 KV 缓存独立按请求 ID 维护</text>')

    # Right panel: timeline 0..7.3s
    b.append(panel(292, 30, 374, 190, "2. 2K/256 单请求 7 秒时限对比 (RTX PRO 6000)", C_GREEN, C_INK))
    x0, x_scale = 344, 41.0  # 7.3s -> ~300 px -> x=643
    axis_y = 178
    b.append(f'<line x1="{x0}" y1="{axis_y}" x2="652" y2="{axis_y}" stroke="{C_INK}" stroke-width="1.2"/>')
    for s in range(0, 8):
        xs = x0 + s * x_scale
        b.append(f'<line x1="{xs:.1f}" y1="{axis_y}" x2="{xs:.1f}" y2="{axis_y+4}" stroke="{C_INK}" stroke-width="1"/>')
        b.append(f'<text x="{xs:.1f}" y="{axis_y+14}" font-size="7.8" text-anchor="middle" fill="{C_MUTED}">{s}s</text>')
        if 0 < s < 7:
            b.append(f'<line x1="{xs:.1f}" y1="62" x2="{xs:.1f}" y2="{axis_y}" stroke="{C_GRID}" stroke-width="0.6" stroke-dasharray="2 2"/>')

    # 7.0s limit line
    x7 = x0 + 7.0 * x_scale
    b.append(f'<line x1="{x7:.1f}" y1="58" x2="{x7:.1f}" y2="{axis_y}" stroke="{C_RED}" stroke-width="1.6" stroke-dasharray="4 3"/>')
    b.append(f'<text x="{x7-3:.1f}" y="68" font-size="8.0" font-weight="700" text-anchor="end" fill="{C_RED}">7.0s SLO</text>')

    # Row 1: Single run (0.196s TTFT + 6.7575s Decode = 6.9535s)
    y1 = 86
    b.append(f'<text x="338" y="{y1+16}" font-size="8.2" font-weight="700" text-anchor="end">单独运行</text>')
    w_ttft = 0.196 * x_scale
    w_dec = 6.7575 * x_scale
    b.append(f'<rect x="{x0}" y="{y1}" width="{w_ttft:.1f}" height="24" rx="2" fill="{C_BLUE}" fill-opacity="0.75"/>')
    b.append(f'<rect x="{x0+w_ttft:.1f}" y="{y1}" width="{w_dec:.1f}" height="24" rx="2" fill="{C_GREEN}" fill-opacity="0.24" stroke="{C_GREEN}" stroke-width="1.2"/>')
    b.append(f'<text x="{x0+w_ttft+w_dec/2:.1f}" y="{y1+15}" font-size="8.0" font-weight="600" text-anchor="middle">Decode: 255 x 26.5ms = 6.76s</text>')
    b.append(f'<rect x="{x0+w_ttft+w_dec-96:.1f}" y="{y1+27}" width="96" height="13" rx="2" fill="#ffffff" fill-opacity="0.92"/>')
    b.append(f'<text x="{x0+w_ttft+w_dec-48:.1f}" y="{y1+37}" font-size="7.8" font-weight="700" text-anchor="middle" fill="{C_GREEN}">6.95s (余 0.05s)</text>')
    b.append(f'<text x="{x0+4}" y="{y1-5}" font-size="7.8" fill="{C_BLUE}">TTFT 0.196s</text>')

    # Row 2: Inserted 2K Prefill (+96ms) -> 7.05s timeout
    y2 = 138
    b.append(f'<text x="338" y="{y2+16}" font-size="8.2" font-weight="700" text-anchor="end">中途插队</text>')
    b.append(f'<rect x="{x0}" y="{y2}" width="{w_ttft:.1f}" height="24" rx="2" fill="{C_BLUE}" fill-opacity="0.75"/>')
    w_pre = 3.2 * x_scale
    w_ins = 0.096 * x_scale * 2.5
    w_post = (6.7575 - 3.2) * x_scale
    b.append(f'<rect x="{x0+w_ttft:.1f}" y="{y2}" width="{w_pre:.1f}" height="24" rx="2" fill="{C_GREEN}" fill-opacity="0.22" stroke="{C_GREEN}"/>')
    x_ins = x0 + w_ttft + w_pre
    b.append(f'<rect x="{x_ins:.1f}" y="{y2}" width="{w_ins:.1f}" height="24" rx="1" fill="{C_RED}" fill-opacity="0.80"/>')
    b.append(f'<rect x="{x_ins+w_ins:.1f}" y="{y2}" width="{w_post:.1f}" height="24" rx="2" fill="{C_GREEN}" fill-opacity="0.22" stroke="{C_GREEN}"/>')
    b.append(f'<text x="{x_ins+w_ins/2:.1f}" y="{y2-5}" font-size="7.8" font-weight="700" text-anchor="middle" fill="{C_RED}">+96ms 插入 (ITL 123ms)</text>')
    x_end2 = x0 + 7.05 * x_scale
    b.append(f'<line x1="{x_end2:.1f}" y1="{y2}" x2="{x_end2:.1f}" y2="{y2+24}" stroke="{C_RED}" stroke-width="2"/>')
    b.append(f'<rect x="{x_end2-46:.1f}" y="{y2+26}" width="58" height="13" rx="2" fill="#ffffff" fill-opacity="0.92"/>')
    b.append(f'<text x="{x_end2-17:.1f}" y="{y2+36}" font-size="7.8" font-weight="700" text-anchor="middle" fill="{C_RED}">7.05s 超时</text>')

    b.append(f'<text x="480" y="214" font-size="8.0" text-anchor="middle" fill="{C_MUTED}">TTFT = 0.1s(排队) + 0.096s(Prefill)</text>')
    write_svg("figure-08-01.svg", 680, 232, "\n".join(b))

# ============================================================
# 2. figure-08-02.svg (680 x 268)
# ============================================================
def gen_02():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">批处理权重复用几何（含 Multi-LoRA 分组）与显存读取边界</text>']
    b.append(panel(14, 30, 326, 226, "1. Y = XW 矩阵复用与 Multi-LoRA 分组", C_BLUE, C_INK))
    # b=1
    b.append(f'<text x="26" y="64" font-size="8.0" font-weight="700" fill="{C_RED}">b=1 (I_w=1)</text>')
    b.append(f'<rect x="92" y="56" width="38" height="10" rx="2" fill="{C_BLUE}" fill-opacity="0.22" stroke="{C_BLUE}"/>')
    b.append(f'<text x="111" y="64" font-size="7.6" text-anchor="middle">X (1xd)</text>')
    b.append('<text x="137" y="64" font-size="8.5" text-anchor="middle">×</text>')
    b.append(f'<rect x="145" y="50" width="52" height="36" rx="3" fill="{C_AMBER}" fill-opacity="0.14" stroke="{C_AMBER}"/>')
    b.append(f'<text x="171" y="71" font-size="7.8" font-weight="600" text-anchor="middle">W (14.1GiB)</text>')
    b.append('<text x="205" y="64" font-size="8.5" text-anchor="middle">=</text>')
    b.append(f'<rect x="213" y="56" width="38" height="10" rx="2" fill="{C_GREEN}" fill-opacity="0.22" stroke="{C_GREEN}"/>')
    b.append(f'<text x="232" y="64" font-size="7.6" text-anchor="middle">Y (1xd)</text>')

    # b=16
    b.append(f'<text x="26" y="114" font-size="8.0" font-weight="700" fill="{C_GREEN}">b=16 (I_w=16)</text>')
    b.append(f'<rect x="92" y="96" width="38" height="32" rx="2" fill="{C_BLUE}" fill-opacity="0.22" stroke="{C_BLUE}"/>')
    b.append(f'<text x="111" y="115" font-size="7.6" text-anchor="middle">X (16xd)</text>')
    b.append('<text x="137" y="115" font-size="8.5" text-anchor="middle">×</text>')
    b.append(f'<rect x="145" y="96" width="52" height="32" rx="3" fill="{C_AMBER}" fill-opacity="0.18" stroke="{C_AMBER}"/>')
    b.append(f'<text x="171" y="115" font-size="7.8" font-weight="600" text-anchor="middle">共享 W</text>')
    b.append('<text x="205" y="115" font-size="8.5" text-anchor="middle">=</text>')
    b.append(f'<rect x="213" y="96" width="38" height="32" rx="2" fill="{C_GREEN}" fill-opacity="0.22" stroke="{C_GREEN}"/>')
    b.append(f'<text x="232" y="115" font-size="7.6" text-anchor="middle">Y (16xd)</text>')
    b.append(f'<text x="294" y="109" font-size="7.8" font-weight="600" text-anchor="middle" fill="{C_AMBER}">KV 不摊薄</text>')
    b.append(f'<text x="294" y="121" font-size="7.8" text-anchor="middle" fill="{C_MUTED}">d=Dw/b+Lk</text>')

    # Multi-LoRA
    b.append(f'<rect x="24" y="140" width="306" height="58" rx="4" fill="#ffffff" stroke="{C_PURPLE}" stroke-opacity="0.6"/>')
    b.append(f'<text x="177" y="154" font-size="8.2" font-weight="700" text-anchor="middle" fill="{C_PURPLE}">Multi-LoRA：基座共享 + 分组低秩旁路</text>')
    b.append(f'<rect x="34" y="162" width="76" height="26" rx="3" fill="{C_BLUE}" fill-opacity="0.12" stroke="{C_BLUE}"/>')
    b.append(f'<text x="72" y="178" font-size="7.8" font-weight="600" text-anchor="middle">W0 (16行共享)</text>')
    b.append('<text x="118" y="178" font-size="9" font-weight="700" text-anchor="middle">+</text>')
    b.append(f'<rect x="126" y="162" width="60" height="26" rx="3" fill="{C_PURPLE}" fill-opacity="0.14" stroke="{C_PURPLE}"/>')
    b.append(f'<text x="156" y="178" font-size="7.6" text-anchor="middle">LoRA-1(6)</text>')
    b.append(f'<rect x="192" y="162" width="64" height="26" rx="3" fill="{C_AMBER}" fill-opacity="0.14" stroke="{C_AMBER}"/>')
    b.append(f'<text x="224" y="178" font-size="7.6" text-anchor="middle">LoRA-2(7)</text>')
    b.append(f'<rect x="262" y="162" width="58" height="26" rx="3" fill="{C_GREEN}" fill-opacity="0.14" stroke="{C_GREEN}"/>')
    b.append(f'<text x="291" y="178" font-size="7.6" text-anchor="middle">LoRA-3(3)</text>')

    # 100 instance memory bar compare
    b.append(f'<text x="26" y="216" font-size="7.8" font-weight="700">100 实例对比:</text>')
    b.append(f'<rect x="100" y="207" width="8" height="12" rx="1" fill="{C_PURPLE}" fill-opacity="0.8"/>')
    b.append(f'<text x="112" y="216" font-size="7.8" fill="{C_PURPLE}">LoRA(r=16): 1.43 GiB</text>')
    b.append(f'<rect x="100" y="226" width="110" height="12" rx="2" fill="{C_RED}" fill-opacity="0.22" stroke="{C_RED}"/>')
    b.append(f'<text x="216" y="235" font-size="7.8" font-weight="700" fill="{C_RED}">100x 8K KV: 112.5 GiB</text>')
    b.append(f'<text x="177" y="250" font-size="7.8" text-anchor="middle" fill="{C_MUTED}">并发上限由 KV 决定；混合适配器削弱旁路摊薄</text>')

    # Right panel: log-log curve b in [1..64], y in [0.25..22]
    b.append(panel(350, 30, 316, 226, "2. 每输出 Token 显存读取量 (含快 ROM)", C_GREEN, C_INK))
    px0, px1 = 398, 646
    py0, py1 = 62, 220  # top=22 GB, bottom=0.25 GB
    def map_x(bv):
        return px0 + (math.log2(bv) / 6.0) * (px1 - px0)
    def map_y(gb):
        lo, hi = math.log10(0.24), math.log10(22.0)
        return py1 - ((math.log10(gb) - lo) / (hi - lo)) * (py1 - py0)

    # Axes & Grid
    b.append(f'<line x1="{px0}" y1="{py0}" x2="{px0}" y2="{py1}" stroke="{C_INK}" stroke-width="1.2"/>')
    b.append(f'<line x1="{px0}" y1="{py1}" x2="{px1}" y2="{py1}" stroke="{C_INK}" stroke-width="1.2"/>')
    for bv in [1, 2, 4, 8, 16, 32, 64]:
        xv = map_x(bv)
        b.append(f'<line x1="{xv:.1f}" y1="{py0}" x2="{xv:.1f}" y2="{py1}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{xv:.1f}" y="{py1+12}" font-size="7.8" text-anchor="middle" fill="{C_MUTED}">{bv}</text>')
    for gv in [0.3, 1, 3, 10, 20]:
        yv = map_y(gv)
        b.append(f'<line x1="{px0}" y1="{yv:.1f}" x2="{px1}" y2="{yv:.1f}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{px0-5}" y="{yv+3:.1f}" font-size="7.8" text-anchor="end" fill="{C_MUTED}">{gv}</text>')
    b.append(f'<text x="{(px0+px1)/2:.1f}" y="247" font-size="8.0" text-anchor="middle">批大小 batch size (对数)</text>')
    b.append(f'<text x="366" y="142" font-size="8.0" text-anchor="middle" transform="rotate(-90 366 142)">读取量 (GB/tok, 对数)</text>')

    Dw = 15.14  # GB
    k8 = 1.208  # GB (1.125 GiB = 1.208 GB)
    k2 = 0.302  # GB (0.28125 GiB = 0.302 GB)
    bs = [1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64]
    pts_w = " ".join(f"{map_x(x):.1f},{map_y(Dw/x):.1f}" for x in bs)
    pts_8 = " ".join(f"{map_x(x):.1f},{map_y(Dw/x + k8):.1f}" for x in bs)
    pts_2 = " ".join(f"{map_x(x):.1f},{map_y(Dw/x + k2):.1f}" for x in bs)

    # Fast ROM horizontals
    y_r8 = map_y(k8)
    y_r2 = map_y(k2)
    b.append(f'<line x1="{px0}" y1="{y_r8:.1f}" x2="{px1}" y2="{y_r8:.1f}" stroke="{C_AMBER}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    b.append(f'<line x1="{px0}" y1="{y_r2:.1f}" x2="{px1}" y2="{y_r2:.1f}" stroke="{C_MUTED}" stroke-width="1.2" stroke-dasharray="4 3"/>')
    b.append(f'<polyline points="{pts_w}" fill="none" stroke="{C_MUTED}" stroke-width="1.3" stroke-dasharray="3 2"/>')
    b.append(f'<polyline points="{pts_8}" fill="none" stroke="{C_BLUE}" stroke-width="2.0"/>')
    b.append(f'<polyline points="{pts_2}" fill="none" stroke="{C_GREEN}" stroke-width="2.0"/>')

    # Crossover dots: 8K b=13, 2K b=51
    x_c8, y_c8 = map_x(13), map_y(Dw/13 + k8)
    x_c2, y_c2 = map_x(51), map_y(Dw/51 + k2)
    b.append(f'<circle cx="{x_c8:.1f}" cy="{y_c8:.1f}" r="4.2" fill="{C_BLUE}" stroke="#ffffff" stroke-width="1.4"/>')
    b.append(f'<rect x="{x_c8-2:.1f}" y="{y_c8-21:.1f}" width="64" height="14" rx="2" fill="#ffffff" fill-opacity="0.90"/>')
    b.append(f'<text x="{x_c8+30:.1f}" y="{y_c8-11:.1f}" font-size="7.8" font-weight="700" text-anchor="middle" fill="{C_BLUE}">8K 交点 b=13</text>')

    b.append(f'<circle cx="{x_c2:.1f}" cy="{y_c2:.1f}" r="4.2" fill="{C_GREEN}" stroke="#ffffff" stroke-width="1.4"/>')
    b.append(f'<rect x="{x_c2-58:.1f}" y="{y_c2+6:.1f}" width="66" height="14" rx="2" fill="#ffffff" fill-opacity="0.90"/>')
    b.append(f'<text x="{x_c2-25:.1f}" y="{y_c2+16:.1f}" font-size="7.8" font-weight="700" text-anchor="middle" fill="{C_GREEN}">2K 交点 b=51</text>')

    # Legend compact top-right
    b.append(f'<rect x="526" y="54" width="132" height="50" rx="4" fill="#ffffff" fill-opacity="0.92" stroke="{C_GRID}"/>')
    b.append(f'<line x1="533" y1="65" x2="551" y2="65" stroke="{C_BLUE}" stroke-width="2"/><text x="556" y="68" font-size="7.8" fill="{C_BLUE}">8K: Dw/b+1.21G</text>')
    b.append(f'<line x1="533" y1="79" x2="551" y2="79" stroke="{C_GREEN}" stroke-width="2"/><text x="556" y="82" font-size="7.8" fill="{C_GREEN}">2K: Dw/b+0.30G</text>')
    b.append(f'<line x1="533" y1="93" x2="551" y2="93" stroke="{C_AMBER}" stroke-width="1.5" stroke-dasharray="3 2"/><text x="556" y="96" font-size="7.8" fill="{C_AMBER}">快ROM 8K: 1.21G</text>')
    write_svg("figure-08-02.svg", 680, 268, "\n".join(b))

# ============================================================
# 3. figure-08-03.svg (680 x 356) Exact scaled Gantt bars!
# ============================================================
def gen_03():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">四请求精准调度甘特图：固定批处理 vs 连续批处理 vs 分块 Prefill</text>']
    # Time axis 0..900 ms mapped to x=82..646 -> scale = 564/900 = 0.6267 px/ms
    x0 = 82.0
    sc = 558.0 / 900.0
    def tx(ms): return x0 + ms * sc

    # Extract exact bars from prior verified simulation times (converted from x-130 with sc_old = 113.2/100ms? Actually check exact numbers: r0 prefill 0..163.3ms)
    # Wait: let's verify exact intervals from old figure-08-03:
    # Old scale: 100ms ticks! Let's check exact ratios: old x=130 -> 0ms, 171.2px -> 163.3ms => 1ms = 1.048px -> 0.954ms/px. Actually width 171.2/1.048=163.3ms, 26.6/1.048=25.4..26.3ms!
    # We have exact ms numbers! Let's compute or transcribe exact intervals cleanly:
    panels = [
        ("1. 固定批处理 (Fixed Batch)：完工 870.5 ms", 30, [
            ("r0(2K/8)", [(0, 163.3, "P"), (164.4, 189.8, "D"), (190.9, 216.2, "D"), (217.3, 242.6, "D"), (243.7, 269.0, "D"), (270.1, 295.4, "D"), (296.5, 321.8, "D"), (322.9, 348.2, "D")], ""),
            ("r1(2K/2)", [(0, 163.3, "P"), (164.4, 189.8, "D")], ""),
            ("r2(8K/2)", [(349.3, 795.8, "P"), (796.9, 822.3, "D")], "队列等待至 347.2 ms"),
            ("r3(2K/4)", [(349.3, 795.8, "P"), (796.9, 822.3, "D"), (823.4, 848.7, "D"), (849.8, 875.1, "D")], ""),
        ], C_BLUE, None),
        ("2. 连续批处理 (Continuous)：完工 765.6 ms，但 max ITL 恶化至 376.0 ms", 136, [
            ("r0(2K/8)", [(0, 163.3, "P"), (164.4, 189.8, "D"), (190.9, 568.4, "S"), (569.5, 594.9, "D"), (596.0, 690.3, "S"), (691.4, 716.8, "D"), (717.9, 743.3, "D"), (744.4, 769.8, "D")], "max ITL = 376 ms"),
            ("r1(2K/2)", [(0, 163.3, "P"), (164.4, 189.8, "D")], ""),
            ("r2(8K/2)", [(190.9, 568.4, "P"), (569.5, 594.9, "D")], ""),
            ("r3(2K/4)", [(596.0, 690.3, "P"), (691.4, 716.8, "D"), (717.9, 743.3, "D"), (744.4, 769.8, "D")], ""),
        ], C_RED, (190.9, 568.4, "阻塞 r0: 376 ms")),
        ("3. 分块预填充 (Chunk=2048)：完工 844.2 ms，max ITL 压低至 132.6 ms", 242, [
            ("r0(2K/8)", [(0, 163.3, "P"), (164.4, 189.8, "D"), (190.9, 285.3, "D"), (286.4, 393.5, "D"), (394.6, 514.2, "D"), (515.3, 647.7, "D"), (648.8, 674.2, "D")], ""),
            ("r1(2K/2)", [(0, 163.3, "P"), (164.4, 189.8, "D")], ""),
            ("r2(8K/2)", [(190.9, 285.3, "P"), (286.4, 393.5, "P"), (394.6, 514.2, "P"), (515.3, 647.7, "P"), (648.8, 674.2, "D")], "max ITL = 132.6 ms"),
            ("r3(2K/4)", [(675.3, 769.6, "P"), (770.7, 796.0, "D"), (797.1, 822.4, "D"), (823.5, 848.8, "D")], ""),
        ], C_GREEN, None),
    ]

    for title, py, rows, col, highlight in panels:
        b.append(panel(14, py, 652, 98, title, col, C_INK))
        if highlight:
            hx0, hx1, htxt = tx(highlight[0]), tx(highlight[1]), highlight[2]
            b.append(f'<rect x="{hx0:.1f}" y="{py+24}" width="{hx1-hx0:.1f}" height="64" rx="2" fill="{C_RED}" fill-opacity="0.09" stroke="{C_RED}" stroke-opacity="0.35" stroke-dasharray="3 2"/>')
        for ri, (rname, segs, note) in enumerate(rows):
            ry = py + 26 + ri * 16
            b.append(f'<text x="76" y="{ry+10}" font-size="7.8" font-weight="600" text-anchor="end">{rname}</text>')
            for s, e, kind in segs:
                sx, ex = tx(s), tx(e)
                w = max(2.2, ex - sx)
                if kind == "P":
                    fill, stroke = C_BLUE, C_BLUE
                    op = "0.24"
                elif kind == "S":
                    fill, stroke = C_RED, C_RED
                    op = "0.28"
                else:
                    fill, stroke = C_GREEN, C_GREEN
                    op = "0.26"
                b.append(f'<rect x="{sx:.1f}" y="{ry}" width="{w:.1f}" height="12" rx="1.5" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="0.9"/>')
            if note:
                last_e = segs[-1][1]
                if "等待" in note:
                    b.append(f'<text x="{tx(175):.1f}" y="{ry+10}" font-size="7.6" text-anchor="middle" fill="{C_AMBER}">{note}</text>')
                elif "max ITL = 376" in note:
                    b.append(f'<text x="{tx(379):.1f}" y="{ry+9.5}" font-size="7.6" font-weight="700" text-anchor="middle" fill="{C_RED}">{note}</text>')
                elif "max ITL = 132.6" in note:
                    b.append(f'<text x="{tx(685):.1f}" y="{ry+10}" font-size="7.8" font-weight="700" fill="{C_GREEN}">{note}</text>')

    # Shared axis at bottom + Legend
    ay = 345
    b.append(f'<line x1="{x0}" y1="{ay}" x2="646" y2="{ay}" stroke="{C_INK}" stroke-width="1.1"/>')
    for ms in range(0, 901, 100):
        mx = tx(ms)
        b.append(f'<line x1="{mx:.1f}" y1="{ay}" x2="{mx:.1f}" y2="{ay+3}" stroke="{C_INK}"/>')
        b.append(f'<text x="{mx:.1f}" y="{ay+12}" font-size="7.6" text-anchor="middle" fill="{C_MUTED}">{ms}</text>')
    b.append(f'<text x="652" y="{ay+12}" font-size="7.6" fill="{C_MUTED}">ms</text>')
    # Legend in header or bottom left
    b.append(f'<rect x="18" y="343" width="10" height="8" rx="1.5" fill="{C_BLUE}" fill-opacity="0.24" stroke="{C_BLUE}"/>')
    b.append('<text x="31" y="350" font-size="7.6">Prefill</text>')
    b.append(f'<rect x="18" y="355" width="10" height="8" rx="1.5" fill="{C_GREEN}" fill-opacity="0.26" stroke="{C_GREEN}"/>')
    b.append('<text x="31" y="362" font-size="7.6">Decode</text>')
    write_svg("figure-08-03.svg", 680, 366, "\n".join(b))

# ============================================================
# 4. figure-08-04.svg (680 x 256)
# ============================================================
def gen_04():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">分块注意力配对增长几何与 Token 预算 / CUDA Graph 分桶权衡</text>']
    b.append(panel(14, 30, 332, 214, "1. 因果配对 N_pair = ch + c(c+1)/2 与权重重读", C_BLUE, C_INK))
    # First chunk triangle (h=0, c=4)
    cell = 12
    b.append('<text x="30" y="64" font-size="8.0" font-weight="700">首块 h=0, c=4: 10 格</text>')
    for r in range(4):
        for col in range(r + 1):
            b.append(f'<rect x="{34+col*cell}" y="{70+r*cell}" width="{cell-1}" height="{cell-1}" rx="1.5" fill="{C_GREEN}" fill-opacity="0.30" stroke="{C_GREEN}" stroke-width="0.8"/>')
    b.append(f'<text x="90" y="92" font-size="7.8" fill="{C_MUTED}">c=512: 131K 对</text>')
    b.append(f'<text x="90" y="106" font-size="7.8" font-weight="700" fill="{C_GREEN}">中位 25.3 ms (1x)</text>')

    # Later chunk (h=8, c=4): ch rectangle + triangle
    b.append('<text x="190" y="64" font-size="8.0" font-weight="700">末块 h=8, c=4: 32 + 10 格</text>')
    gx, gy = 186, 70
    for r in range(4):
        for col in range(8):
            b.append(f'<rect x="{gx+col*cell}" y="{gy+r*cell}" width="{cell-1}" height="{cell-1}" rx="1.5" fill="{C_BLUE}" fill-opacity="0.22" stroke="{C_BLUE}" stroke-width="0.7"/>')
        for col in range(r + 1):
            b.append(f'<rect x="{gx+(8+col)*cell}" y="{gy+r*cell}" width="{cell-1}" height="{cell-1}" rx="1.5" fill="{C_GREEN}" fill-opacity="0.30" stroke="{C_GREEN}" stroke-width="0.8"/>')
    b.append(f'<text x="234" y="130" font-size="7.6" text-anchor="middle" fill="{C_BLUE}">历史 ch (随 h 增长)</text>')
    b.append(f'<text x="306" y="130" font-size="7.6" text-anchor="middle" fill="{C_GREEN}">c(c+1)/2</text>')
    b.append(f'<text x="252" y="144" font-size="7.5" font-weight="700" text-anchor="middle" fill="{C_RED}">c=512, h=7680: 4.06M对 (31x) -&gt; 35.1ms</text>')

    # Weight re-read bar strip
    b.append(f'<rect x="26" y="156" width="308" height="78" rx="4" fill="#ffffff" stroke="{C_GRID}"/>')
    b.append(f'<text x="180" y="172" font-size="8.2" font-weight="700" text-anchor="middle">256 token 切块导致的单层 FFN 重读代价</text>')
    b.append(f'<text x="34" y="194" font-size="7.8">1 x 256:</text>')
    b.append(f'<rect x="86" y="184" width="110" height="14" rx="2" fill="{C_GREEN}" fill-opacity="0.25" stroke="{C_GREEN}"/>')
    b.append(f'<text x="141" y="194" font-size="7.6" text-anchor="middle">读 1 次 = 288 MiB</text>')
    b.append(f'<text x="34" y="218" font-size="7.8">2 x 128:</text>')
    b.append(f'<rect x="86" y="208" width="102" height="14" rx="2" fill="{C_RED}" fill-opacity="0.20" stroke="{C_RED}"/>')
    b.append(f'<rect x="192" y="208" width="102" height="14" rx="2" fill="{C_RED}" fill-opacity="0.20" stroke="{C_RED}"/>')
    b.append(f'<rect x="140" y="209" width="102" height="12" rx="2" fill="#ffffff" fill-opacity="0.88"/>')
    b.append(f'<text x="191" y="218" font-size="7.6" font-weight="700" text-anchor="middle" fill="{C_RED}">读 2 次 = 576 MiB (翻倍)</text>')

    # Right panel: CUDA Graph Bucketing + Budget Tradeoff
    b.append(panel(358, 30, 308, 214, "2. CUDA Graph 分桶对齐与 Budget 权衡", C_AMBER, C_INK))
    b.append(f'<rect x="370" y="54" width="284" height="62" rx="4" fill="#ffffff" stroke="{C_GRID}"/>')
    b.append(f'<text x="512" y="68" font-size="8.0" font-weight="700" text-anchor="middle">静态图分桶 (16 行图 vs 32 行图)</text>')
    b.append(f'<text x="378" y="86" font-size="7.8">16 行:</text>')
    b.append(f'<rect x="416" y="76" width="96" height="13" rx="2" fill="{C_GREEN}" fill-opacity="0.25" stroke="{C_GREEN}"/>')
    b.append(f'<text x="464" y="86" font-size="7.6" text-anchor="middle">16 有效 (16桶)</text>')
    b.append(f'<text x="378" y="106" font-size="7.8">17 行:</text>')
    b.append(f'<rect x="416" y="96" width="102" height="13" rx="2" fill="{C_BLUE}" fill-opacity="0.25" stroke="{C_BLUE}"/>')
    b.append(f'<rect x="520" y="96" width="90" height="13" rx="2" fill="{C_AMBER}" fill-opacity="0.22" stroke="{C_AMBER}" stroke-dasharray="3 2"/>')
    b.append(f'<text x="565" y="106" font-size="7.6" text-anchor="middle" fill="{C_AMBER}">+15 填充 (32桶)</text>')

    # Budget 512 vs 8192 bars
    b.append(f'<text x="512" y="135" font-size="8.2" font-weight="700" text-anchor="middle">六请求 80ms 间隔实测对比 (Budget 512 vs 8192)</text>')
    # Queue bar vs Max ITL bar
    b.append(f'<text x="370" y="158" font-size="7.8" font-weight="700" fill="{C_BLUE}">Budget 512:</text>')
    b.append(f'<rect x="446" y="148" width="118" height="13" rx="2" fill="{C_AMBER}" fill-opacity="0.26" stroke="{C_AMBER}"/>')
    b.append(f'<text x="569" y="158" font-size="7.6" fill="{C_AMBER}">排队 149 ms</text>')
    b.append(f'<rect x="446" y="165" width="26" height="13" rx="2" fill="{C_GREEN}" fill-opacity="0.30" stroke="{C_GREEN}"/>')
    b.append(f'<text x="477" y="175" font-size="7.6" font-weight="700" fill="{C_GREEN}">Max ITL 32 ms</text>')

    b.append(f'<text x="370" y="200" font-size="7.8" font-weight="700" fill="{C_RED}">Budget 8192:</text>')
    b.append(f'<rect x="446" y="190" width="4" height="13" rx="1" fill="{C_AMBER}"/>')
    b.append(f'<text x="456" y="200" font-size="7.6" fill="{C_GREEN}">排队 &lt; 0.1 ms</text>')
    b.append(f'<rect x="446" y="207" width="146" height="13" rx="2" fill="{C_RED}" fill-opacity="0.24" stroke="{C_RED}"/>')
    b.append(f'<text x="597" y="217" font-size="7.6" font-weight="700" fill="{C_RED}">Max ITL 183 ms</text>')
    b.append(f'<text x="512" y="236" font-size="7.8" text-anchor="middle" fill="{C_MUTED}">需从 Max ITL 反推 iter_max，再按 h 定块长</text>')
    write_svg("figure-08-04.svg", 680, 256, "\n".join(b))

# ============================================================
# 5. figure-08-05.svg (680 x 244)
# ============================================================
def gen_05():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">PagedAttention 分页块表映射机制与连续预留碎片消减</text>']
    b.append(panel(14, 30, 314, 202, "1. 逻辑块连续编址与物理页池离散映射 (p=4)", C_BLUE, C_INK))
    # Logical
    for i, rng in enumerate(["0..3", "4..7", "8..11"]):
        ly = 62 + i * 50
        b.append(f'<rect x="24" y="{ly}" width="78" height="34" rx="4" fill="{C_BLUE}" fill-opacity="0.12" stroke="{C_BLUE}"/>')
        b.append(f'<text x="63" y="{ly+15}" font-size="8.0" font-weight="700" text-anchor="middle">逻辑块 L{i}</text>')
        b.append(f'<text x="63" y="{ly+27}" font-size="7.6" text-anchor="middle" fill="{C_MUTED}">tok {rng}</text>')
    # Block table
    b.append(f'<rect x="128" y="64" width="84" height="130" rx="4" fill="#ffffff" stroke="{C_PURPLE}" stroke-width="1.2"/>')
    b.append(f'<text x="170" y="80" font-size="8.2" font-weight="700" text-anchor="middle" fill="{C_PURPLE}">页表映射</text>')
    rows_bt = [("L0 -> P2", 98), ("L1 -> P0", 132), ("L2 -> P3", 166)]
    for lbl, ry in rows_bt:
        b.append(f'<rect x="136" y="{ry}" width="68" height="22" rx="3" fill="{C_PURPLE}" fill-opacity="0.12" stroke="{C_PURPLE}" stroke-width="0.9"/>')
        b.append(f'<text x="170" y="{ry+14}" font-size="8.0" font-weight="700" text-anchor="middle">{lbl}</text>')
    # Physical pool
    phys = [("P0 (存 L1)", C_GREEN, 58), ("P1 (空闲)", C_MUTED, 100), ("P2 (存 L0)", C_GREEN, 142), ("P3 (存 L2)", C_GREEN, 184)]
    for lbl, col, py in phys:
        op = "0.06" if col == C_MUTED else "0.14"
        dash = ' stroke-dasharray="3 2"' if col == C_MUTED else ''
        b.append(f'<rect x="236" y="{py}" width="80" height="32" rx="4" fill="{col}" fill-opacity="{op}" stroke="{col}"{dash}/>')
        b.append(f'<text x="276" y="{py+19}" font-size="8.0" font-weight="600" text-anchor="middle">{lbl}</text>')
    # Arrows
    for i, ry in enumerate([79, 129, 179]):
        b.append(f'<path d="M 102 {ry} H 126" stroke="{C_BLUE}" stroke-width="1.3" marker-end="url(#arr-b)"/>')
    b.append(f'<path d="M 204 109 C 220 109, 220 158, 234 158" fill="none" stroke="{C_GREEN}" stroke-width="1.3" marker-end="url(#arr-g)"/>')
    b.append(f'<path d="M 204 143 C 222 143, 218 74, 234 74" fill="none" stroke="{C_GREEN}" stroke-width="1.3" marker-end="url(#arr-g)"/>')
    b.append(f'<path d="M 204 177 C 220 177, 220 200, 234 200" fill="none" stroke="{C_GREEN}" stroke-width="1.3" marker-end="url(#arr-g)"/>')

    # Right panel: 4 requests allocation compare
    b.append(panel(340, 30, 326, 202, "2. 四请求槽位对比 (A=9, B=13, C=5, D=15; p=4)", C_GREEN, C_INK))
    u = 3.6  # 64 slots = 230.4 px (from x=352 to 582.4)
    rx = 352
    # Row 1: Static 64
    b.append('<text x="352" y="64" font-size="8.0" font-weight="700">1) 整段预留 (各 16): 占 64 槽，余 22</text>')
    cur = rx
    for name, used, empty in [("A:9", 9, 7), ("B:13", 13, 3), ("C:5", 5, 11), ("D:15", 15, 1)]:
        wu, we = used * u, empty * u
        b.append(f'<rect x="{cur:.1f}" y="70" width="{wu:.1f}" height="22" rx="1.5" fill="{C_BLUE}" fill-opacity="0.24" stroke="{C_BLUE}"/>')
        b.append(f'<text x="{cur+wu/2:.1f}" y="84" font-size="7.5" text-anchor="middle">{name}</text>')
        cur += wu
        b.append(f'<rect x="{cur:.1f}" y="70" width="{we:.1f}" height="22" rx="1.5" fill="{C_RED}" fill-opacity="0.22" stroke="{C_RED}"/>')
        cur += we

    # Row 2: Paged 52
    b.append('<text x="352" y="114" font-size="8.0" font-weight="700">2) 分页按需 (p=4): 占 52 槽，余 10</text>')
    cur = rx
    for name, used, empty in [("A:9", 9, 3), ("B:13", 13, 3), ("C:5", 5, 3), ("D:15", 15, 1)]:
        wu, we = used * u, empty * u
        b.append(f'<rect x="{cur:.1f}" y="120" width="{wu:.1f}" height="22" rx="1.5" fill="{C_BLUE}" fill-opacity="0.24" stroke="{C_BLUE}"/>')
        b.append(f'<text x="{cur+wu/2:.1f}" y="134" font-size="7.5" text-anchor="middle">{name}</text>')
        cur += wu
        b.append(f'<rect x="{cur:.1f}" y="120" width="{we:.1f}" height="22" rx="1.5" fill="{C_AMBER}" fill-opacity="0.24" stroke="{C_AMBER}"/>')
        cur += we

    # Row 3: Paged + Prefix share 8 -> 44
    b.append('<text x="352" y="164" font-size="8.0" font-weight="700" fill="#259b72">3) 分页 + A/B 共享 8: 占 44 槽 (省 20)</text>')
    cur = rx
    segs3 = [("共享8", 8, C_GREEN), ("A:1+3", 4, C_BLUE), ("B:5", 5, C_BLUE), ("", 3, C_AMBER), ("C:5", 5, C_BLUE), ("", 3, C_AMBER), ("D:15", 15, C_BLUE), ("", 1, C_AMBER)]
    for lbl, sl, col in segs3:
        w = sl * u
        b.append(f'<rect x="{cur:.1f}" y="170" width="{w:.1f}" height="22" rx="1.5" fill="{col}" fill-opacity="0.24" stroke="{col}"/>')
        if lbl and w >= 16:
            b.append(f'<text x="{cur+w/2:.1f}" y="184" font-size="7.5" text-anchor="middle">{lbl}</text>')
        cur += w
    b.append(f'<text x="352" y="214" font-size="7.8" fill="{C_MUTED}">尾部每请求浪费上限 &lt;= p-1 = 3 槽位</text>')
    write_svg("figure-08-05.svg", 680, 244, "\n".join(b))

# ============================================================
# 6. figure-08-06.svg (680 x 268) - under 115 Han!
# ============================================================
def gen_06():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">写时复制 (CoW)、12 GiB 共享扩容与异步双条件安全释放</text>']
    # Left Top: CoW
    b.append(panel(14, 30, 320, 126, "1. 写时复制：满块共享 + 尾块分叉拷贝", C_BLUE, C_INK))
    b.append(f'<rect x="26" y="60" width="90" height="28" rx="4" fill="{C_GREEN}" fill-opacity="0.16" stroke="{C_GREEN}"/>')
    b.append(f'<text x="71" y="77" font-size="7.8" font-weight="700" text-anchor="middle">满前缀块 (ref=2)</text>')
    b.append(f'<rect x="130" y="60" width="84" height="28" rx="4" fill="{C_AMBER}" fill-opacity="0.14" stroke="{C_AMBER}"/>')
    b.append(f'<text x="172" y="77" font-size="7.8" text-anchor="middle">尾块 [a,b,c,_]</text>')
    b.append(f'<rect x="234" y="54" width="88" height="24" rx="4" fill="{C_BLUE}" fill-opacity="0.14" stroke="{C_BLUE}"/>')
    b.append(f'<text x="278" y="69" font-size="7.8" text-anchor="middle">A: [a,b,c,x]</text>')
    b.append(f'<rect x="234" y="88" width="88" height="24" rx="4" fill="{C_PURPLE}" fill-opacity="0.14" stroke="{C_PURPLE}"/>')
    b.append(f'<text x="278" y="103" font-size="7.8" text-anchor="middle">B: [a,b,c,y]</text>')
    b.append(f'<path d="M 116 74 H 128" stroke="{C_INK}" marker-end="url(#arr-k)"/>')
    b.append(f'<path d="M 214 68 L 232 66" stroke="{C_BLUE}" marker-end="url(#arr-b)"/>')
    b.append(f'<path d="M 214 80 L 232 100" stroke="{C_PURPLE}" marker-end="url(#arr-p)"/>')
    b.append(f'<text x="174" y="140" font-size="8.0" font-weight="700" text-anchor="middle" fill="{C_GREEN}">4 分支实测：416 -&gt; 131 块 (-69%)</text>')

    # Left Bottom: 12 GiB bar
    b.append(panel(14, 166, 320, 90, "2. 16 条 8K 并发扩容 (10 -&gt; 35 条) 与抢占", C_GREEN, C_INK))
    x_b0 = 86
    b.append(f'<text x="22" y="198" font-size="7.8">独立16条:</text>')
    b.append(f'<rect x="{x_b0}" y="188" width="186" height="14" rx="2" fill="{C_RED}" fill-opacity="0.24" stroke="{C_RED}"/>')
    b.append(f'<text x="277" y="198" font-size="7.6" font-weight="700" fill="{C_RED}">18.56 GiB</text>')
    b.append(f'<text x="22" y="220" font-size="7.8">共享16条:</text>')
    b.append(f'<rect x="{x_b0}" y="210" width="59" height="14" rx="2" fill="{C_GREEN}" fill-opacity="0.28" stroke="{C_GREEN}"/>')
    x_12 = x_b0 + 120
    b.append(f'<line x1="{x_12}" y1="184" x2="{x_12}" y2="230" stroke="{C_RED}" stroke-width="1.3" stroke-dasharray="3 2"/>')
    b.append(f'<rect x="148" y="210" width="90" height="13" rx="2" fill="#ffffff" fill-opacity="0.92"/>')
    b.append(f'<text x="150" y="220" font-size="7.6" font-weight="700" fill="{C_GREEN}">5.91 GiB (可容35)</text>')
    b.append(f'<text x="{x_12+42}" y="242" font-size="7.5" text-anchor="middle" fill="{C_RED}">红线: 12 GiB</text>')
    b.append(f'<text x="22" y="242" font-size="7.5" fill="{C_MUTED}">1G池抢占+1,805 tok | 2G零重算</text>')

    # Right: Dual-condition + Async Cancel Timeline
    b.append(panel(346, 30, 320, 226, "3. 引用计数门控与异步取消双轨道窗口", C_PURPLE, C_INK))
    # Refcount flow
    b.append(f'<rect x="360" y="58" width="84" height="24" rx="3" fill="#ffffff" stroke="{C_BLUE}"/>')
    b.append('<text x="402" y="73" font-size="7.6" text-anchor="middle">A,B共享 ref=2</text>')
    b.append(f'<rect x="462" y="58" width="84" height="24" rx="3" fill="#ffffff" stroke="{C_AMBER}"/>')
    b.append('<text x="504" y="73" font-size="7.6" text-anchor="middle">A 退出 ref=1</text>')
    b.append(f'<rect x="564" y="58" width="88" height="24" rx="3" fill="#ffffff" stroke="{C_GREEN}"/>')
    b.append('<text x="608" y="73" font-size="7.6" text-anchor="middle">B 退出 ref=0</text>')
    b.append(f'<path d="M 444 70 H 460" stroke="{C_INK}" marker-end="url(#arr-k)"/>')
    b.append(f'<path d="M 546 70 H 562" stroke="{C_INK}" marker-end="url(#arr-k)"/>')

    # Dual condition gate
    b.append(f'<rect x="364" y="96" width="112" height="22" rx="3" fill="{C_BLUE}" fill-opacity="0.12" stroke="{C_BLUE}"/>')
    b.append('<text x="420" y="110" font-size="7.8" text-anchor="middle">条件1: ref == 0</text>')
    b.append(f'<rect x="364" y="124" width="112" height="22" rx="3" fill="{C_AMBER}" fill-opacity="0.12" stroke="{C_AMBER}"/>')
    b.append('<text x="420" y="138" font-size="7.8" text-anchor="middle">条件2: 核全部退尽</text>')
    b.append(f'<rect x="502" y="108" width="44" height="26" rx="4" fill="{C_PURPLE}" fill-opacity="0.18" stroke="{C_PURPLE}"/>')
    b.append('<text x="524" y="124" font-size="8.2" font-weight="700" text-anchor="middle">AND</text>')
    b.append(f'<rect x="570" y="108" width="82" height="26" rx="4" fill="{C_GREEN}" fill-opacity="0.22" stroke="{C_GREEN}"/>')
    b.append('<text x="611" y="124" font-size="7.8" font-weight="700" text-anchor="middle">归还自由池</text>')
    b.append(f'<path d="M 476 107 L 500 116" stroke="{C_INK}" marker-end="url(#arr-k)"/>')
    b.append(f'<path d="M 476 135 L 500 126" stroke="{C_INK}" marker-end="url(#arr-k)"/>')
    b.append(f'<path d="M 546 121 H 568" stroke="{C_GREEN}" stroke-width="1.4" marker-end="url(#arr-g)"/>')

    # Async cancel 0..32 ms timeline
    tx0 = 426
    tsc = 6.6  # 32ms -> 211 px
    b.append(f'<text x="506" y="166" font-size="8.0" font-weight="700" text-anchor="middle">异步取消两轨道 (1.6 ms 返回 vs 31 ms 排空)</text>')
    b.append(f'<text x="418" y="186" font-size="7.6" text-anchor="end">CPU API</text>')
    b.append(f'<rect x="{tx0}" y="176" width="11" height="14" rx="1.5" fill="{C_BLUE}" fill-opacity="0.80"/>')
    b.append(f'<text x="{tx0+16}" y="186" font-size="7.6" fill="{C_BLUE}">1.6 ms 同步返回</text>')

    b.append(f'<text x="418" y="210" font-size="7.6" text-anchor="end">GPU Stream</text>')
    w31 = 31.4 * tsc
    b.append(f'<rect x="{tx0}" y="200" width="{w31:.1f}" height="14" rx="2" fill="{C_RED}" fill-opacity="0.16" stroke="{C_RED}"/>')
    b.append(f'<text x="{tx0+w31/2:.1f}" y="210" font-size="7.6" font-weight="700" text-anchor="middle" fill="{C_RED}">禁止覆写 (读取中)</text>')
    b.append(f'<text x="{tx0+w31-16:.1f}" y="226" font-size="7.6" text-anchor="middle" fill="{C_GREEN}">31 ms 释放 104 块</text>')
    b.append(f'<line x1="{tx0}" y1="234" x2="{tx0+32*tsc:.1f}" y2="234" stroke="{C_INK}" stroke-width="1"/>')
    for ms in [0, 10, 20, 30]:
        xm = tx0 + ms * tsc
        b.append(f'<text x="{xm:.1f}" y="246" font-size="7.6" text-anchor="middle" fill="{C_MUTED}">{ms}ms</text>')
    write_svg("figure-08-06.svg", 680, 268, "\n".join(b))

# ============================================================
# 7. figure-08-07.svg (680 x 268) - under 120 Han!
# ============================================================
def gen_07():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">对话前缀树 (Radix Tree)、混合快照 (KDA) 与 CED 恢复路径</text>']
    # Left: Radix Tree + edit cases
    b.append(panel(14, 30, 212, 226, "1. Radix 前缀树与改写边界", C_BLUE, C_INK))
    b.append(f'<rect x="74" y="54" width="92" height="22" rx="4" fill="{C_GREEN}" fill-opacity="0.16" stroke="{C_GREEN}"/>')
    b.append('<text x="120" y="68" font-size="7.8" font-weight="700" text-anchor="middle">Root (206 tok)</text>')
    b.append(f'<rect x="24" y="94" width="70" height="22" rx="3" fill="{C_BLUE}" fill-opacity="0.14" stroke="{C_BLUE}"/>')
    b.append('<text x="59" y="108" font-size="7.6" text-anchor="middle">R1 (+4)</text>')
    b.append(f'<rect x="132" y="94" width="84" height="22" rx="3" fill="{C_BLUE}" fill-opacity="0.14" stroke="{C_BLUE}"/>')
    b.append('<text x="174" y="108" font-size="7.6" text-anchor="middle">分支 (+106)</text>')
    b.append(f'<rect x="92" y="132" width="66" height="22" rx="3" fill="{C_AMBER}" fill-opacity="0.14" stroke="{C_AMBER}"/>')
    b.append('<text x="125" y="146" font-size="7.6" text-anchor="middle">R3 (+354)</text>')
    b.append(f'<rect x="166" y="132" width="52" height="22" rx="3" fill="{C_PURPLE}" fill-opacity="0.14" stroke="{C_PURPLE}"/>')
    b.append('<text x="192" y="146" font-size="7.6" text-anchor="middle">R4</text>')
    b.append(f'<path d="M 100 76 L 62 92" stroke="{C_INK}" marker-end="url(#arr-k)"/>')
    b.append(f'<path d="M 140 76 L 170 92" stroke="{C_INK}" marker-end="url(#arr-k)"/>')
    b.append(f'<path d="M 162 116 L 130 130" stroke="{C_INK}" marker-end="url(#arr-k)"/>')
    b.append(f'<path d="M 186 116 L 192 130" stroke="{C_INK}" marker-end="url(#arr-k)"/>')

    # Edit cases
    b.append(f'<rect x="22" y="168" width="196" height="78" rx="4" fill="#ffffff" stroke="{C_GRID}"/>')
    b.append(f'<text x="30" y="182" font-size="7.8" font-weight="700" fill="{C_GREEN}">追加:</text>')
    b.append(f'<rect x="64" y="172" width="90" height="13" rx="2" fill="{C_GREEN}" fill-opacity="0.22" stroke="{C_GREEN}"/>')
    b.append('<text x="109" y="181" font-size="7.5" text-anchor="middle">8K 命中</text>')
    b.append(f'<rect x="157" y="172" width="38" height="13" rx="2" fill="{C_BLUE}" fill-opacity="0.22" stroke="{C_BLUE}"/>')
    b.append('<text x="176" y="181" font-size="7.5" text-anchor="middle">+1K</text>')

    b.append(f'<text x="30" y="206" font-size="7.8" font-weight="700" fill="{C_RED}">改首:</text>')
    b.append(f'<rect x="64" y="196" width="144" height="13" rx="2" fill="{C_RED}" fill-opacity="0.20" stroke="{C_RED}"/>')
    b.append('<text x="136" y="205" font-size="7.5" text-anchor="middle">第101位改 -&gt; 9K 重算</text>')

    b.append(f'<text x="30" y="230" font-size="7.8" font-weight="700" fill="{C_AMBER}">摘要:</text>')
    b.append(f'<rect x="64" y="220" width="60" height="13" rx="2" fill="{C_AMBER}" fill-opacity="0.22" stroke="{C_AMBER}"/>')
    b.append('<text x="94" y="229" font-size="7.5" text-anchor="middle">摘要 2K</text>')
    b.append(f'<rect x="128" y="220" width="38" height="13" rx="2" fill="{C_BLUE}" fill-opacity="0.22" stroke="{C_BLUE}"/>')
    b.append('<text x="147" y="229" font-size="7.5" text-anchor="middle">+1K</text>')

    # Middle: KDA snapshot
    b.append(panel(236, 30, 204, 226, "2. KDA 递推快照点与显存", C_AMBER, C_INK))
    b.append(f'<rect x="248" y="72" width="128" height="24" rx="2" fill="{C_GREEN}" fill-opacity="0.18" stroke="{C_GREEN}"/>')
    b.append('<text x="312" y="87" font-size="7.6" text-anchor="middle">0..8192 快照恢复</text>')
    b.append(f'<rect x="378" y="72" width="50" height="24" rx="2" fill="{C_RED}" fill-opacity="0.20" stroke="{C_RED}"/>')
    b.append('<text x="403" y="87" font-size="7.6" font-weight="700" text-anchor="middle" fill="#d1495b">重算 2560</text>')
    for xm, lbl in [(312, "4096"), (377, "8192")]:
        b.append(f'<circle cx="{xm}" cy="108" r="4" fill="{C_AMBER}"/>')
        b.append(f'<text x="{xm}" y="122" font-size="7.5" text-anchor="middle">{lbl}</text>')
    b.append('<text x="425" y="122" font-size="7.5" text-anchor="end">10752</text>')

    b.append(f'<rect x="248" y="144" width="180" height="98" rx="4" fill="#ffffff" stroke="{C_GRID}"/>')
    b.append('<text x="338" y="162" font-size="7.8" font-weight="700" text-anchor="middle">TP8 每卡快照 (53.6 MiB/份)</text>')
    b.append('<text x="256" y="186" font-size="7.6">2 份:</text>')
    b.append(f'<rect x="288" y="176" width="18" height="13" rx="2" fill="{C_GREEN}" fill-opacity="0.45" stroke="{C_GREEN}"/>')
    b.append('<text x="312" y="186" font-size="7.6">107 MiB</text>')
    b.append('<text x="256" y="212" font-size="7.6">32 份:</text>')
    b.append(f'<rect x="288" y="202" width="126" height="13" rx="2" fill="{C_AMBER}" fill-opacity="0.30" stroke="{C_AMBER}"/>')
    b.append('<text x="351" y="212" font-size="7.6" font-weight="700" text-anchor="middle">1,714 MiB (短重算)</text>')

    # Right: CED recovery paths
    b.append(panel(450, 30, 216, 226, "3. DeepSeek V4.1 CED 恢复与缩容", C_PURPLE, C_INK))
    paths = [
        ("A: 全局+SWA", "仅算新后缀", C_GREEN, 56),
        ("B: 仅全局KV", "&lt;=128 重建SWA", C_AMBER, 94),
        ("C: 均未命中", "重算全段前缀", C_RED, 132),
    ]
    for ttl, sub, col, py in paths:
        b.append(f'<rect x="462" y="{py}" width="192" height="28" rx="4" fill="{col}" fill-opacity="0.12" stroke="{col}"/>')
        b.append(f'<text x="470" y="{py+17}" font-size="7.8" font-weight="700" fill="{col}">{ttl}</text>')
        b.append(f'<text x="646" y="{py+17}" font-size="7.6" text-anchor="end">{sub}</text>')
    b.append(f'<rect x="462" y="170" width="192" height="32" rx="4" fill="{C_BLUE}" fill-opacity="0.10" stroke="{C_BLUE}"/>')
    b.append('<text x="558" y="184" font-size="7.8" font-weight="700" text-anchor="middle">Decoder: &lt;=128 tok 重构 20L</text>')
    b.append('<text x="558" y="196" font-size="7.6" text-anchor="middle" fill="#64748b">+ 40L Decode 逐字生成</text>')

    # Bottom mini bar V4 vs V4.1
    b.append('<text x="460" y="220" font-size="7.5" font-weight="700">8K 体积:</text>')
    b.append(f'<rect x="506" y="210" width="112" height="12" rx="2" fill="{C_MUTED}" fill-opacity="0.22" stroke="{C_MUTED}"/>')
    b.append('<text x="562" y="219" font-size="7.5" text-anchor="middle">V4: 30.52 MiB</text>')
    b.append(f'<rect x="506" y="226" width="35" height="12" rx="2" fill="{C_GREEN}" fill-opacity="0.32" stroke="{C_GREEN}"/>')
    b.append('<text x="546" y="235" font-size="7.5" font-weight="700" fill="#259b72">V4.1: 9.53M (缩3.2x)</text>')
    write_svg("figure-08-07.svg", 680, 268, "\n".join(b))

# ============================================================
# 8. figure-08-08.svg (680 x 244)
# ============================================================
def gen_08():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">前缀换出净收益拐点与 864 MiB 有限容量池淘汰对比</text>']
    # Left curve V_h = p_h(Tr - Tf) - Tm
    b.append(panel(14, 30, 336, 202, "1. 6,144 token 前缀 (864 MiB) 换出净省时", C_BLUE, C_INK))
    px0, px1 = 62, 332
    py0, py1 = 58, 198  # V in [-35, +160]
    def mx(ph): return px0 + (ph / 0.60) * (px1 - px0)
    def my(v): return py1 - ((v - (-35.0)) / 195.0) * (py1 - py0)

    b.append(f'<line x1="{px0}" y1="{py0}" x2="{px0}" y2="{py1}" stroke="{C_INK}" stroke-width="1.2"/>')
    yz = my(0)
    b.append(f'<line x1="{px0}" y1="{yz:.1f}" x2="{px1}" y2="{yz:.1f}" stroke="{C_INK}" stroke-width="1.2"/>')
    for ph in [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6]:
        xv = mx(ph)
        b.append(f'<line x1="{xv:.1f}" y1="{py0}" x2="{xv:.1f}" y2="{py1}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{xv:.1f}" y="{py1+12}" font-size="7.6" text-anchor="middle" fill="{C_MUTED}">{int(ph*100)}%</text>')
    for v in [-30, 0, 50, 100, 150]:
        yv = my(v)
        b.append(f'<line x1="{px0}" y1="{yv:.1f}" x2="{px1}" y2="{yv:.1f}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{px0-5}" y="{yv+3:.1f}" font-size="7.6" text-anchor="end" fill="{C_MUTED}">{v}</text>')
    b.append('<text x="197" y="224" font-size="7.8" text-anchor="middle">复用概率 p_h (Tr = 307.9 ms)</text>')
    b.append(f'<text x="29" y="130" font-size="7.8" text-anchor="middle" transform="rotate(-90 29 130)">净节省 V_h (ms)</text>')

    # Lines: Gen5 (Tm=14.2, Tf=14.2), Gen4 (Tm=28.3, Tf=28.3)
    b.append(f'<line x1="{mx(0):.1f}" y1="{my(-14.2):.1f}" x2="{mx(0.6):.1f}" y2="{my(0.6*(307.9-14.2)-14.2):.1f}" stroke="{C_BLUE}" stroke-width="2.0"/>')
    b.append(f'<line x1="{mx(0):.1f}" y1="{my(-28.3):.1f}" x2="{mx(0.6):.1f}" y2="{my(0.6*(307.9-28.3)-28.3):.1f}" stroke="{C_AMBER}" stroke-width="2.0"/>')

    # Break-even markers
    xg5 = mx(0.0484)
    xg4 = mx(0.1012)
    b.append(f'<circle cx="{xg5:.1f}" cy="{yz:.1f}" r="3.8" fill="{C_BLUE}"/>')
    b.append(f'<circle cx="{xg4:.1f}" cy="{yz:.1f}" r="3.8" fill="{C_AMBER}"/>')
    b.append(f'<rect x="{xg5-6:.1f}" y="{yz-20:.1f}" width="52" height="13" rx="2" fill="#ffffff" fill-opacity="0.90"/>')
    b.append(f'<text x="{xg5+20:.1f}" y="{yz-10:.1f}" font-size="7.6" font-weight="700" text-anchor="middle" fill="{C_BLUE}">Gen5: 4.8%</text>')
    b.append(f'<rect x="{xg4+2:.1f}" y="{yz+6:.1f}" width="54" height="13" rx="2" fill="#ffffff" fill-opacity="0.90"/>')
    b.append(f'<text x="{xg4+29:.1f}" y="{yz+16:.1f}" font-size="7.6" font-weight="700" text-anchor="middle" fill="{C_AMBER}">Gen4: 10.1%</text>')

    # Point p=50% on Gen5
    x50, y50 = mx(0.5), my(132.7)
    b.append(f'<circle cx="{x50:.1f}" cy="{y50:.1f}" r="4.2" fill="{C_GREEN}" stroke="#ffffff" stroke-width="1.3"/>')
    b.append(f'<rect x="{x50-72:.1f}" y="{y50-20:.1f}" width="80" height="13" rx="2" fill="#ffffff" fill-opacity="0.9"/>')
    b.append(f'<text x="{x50-32:.1f}" y="{y50-10:.1f}" font-size="7.6" font-weight="700" text-anchor="middle" fill="{C_GREEN}">p=50%: +132.7 ms</text>')

    # Right: Eviction & Capacity Pool
    b.append(panel(362, 30, 304, 202, "2. 864 MiB 池竞争与 12 轮缓存容积效应", C_GREEN, C_INK))
    b.append('<text x="374" y="64" font-size="8.0" font-weight="700">1 个 6K 长前缀 A vs 3 个 2K 短前缀 B (总 864 MiB)</text>')
    b.append(f'<rect x="374" y="72" width="280" height="24" rx="3" fill="{C_GREEN}" fill-opacity="0.22" stroke="{C_GREEN}"/>')
    b.append('<text x="514" y="87" font-size="8.0" font-weight="700" text-anchor="middle" fill="#259b72">A: +132.7 ms (0.154 ms/MiB 胜出)</text>')
    for k in range(3):
        bx = 374 + k * 95
        b.append(f'<rect x="{bx}" y="102" width="90" height="22" rx="3" fill="{C_AMBER}" fill-opacity="0.16" stroke="{C_AMBER}"/>')
        b.append(f'<text x="{bx+45}" y="116" font-size="7.6" text-anchor="middle">B{k+1}: +40.3 ms</text>')
    b.append('<text x="514" y="137" font-size="7.8" text-anchor="middle" fill="#64748b">3 个 B 合计 +120.9 ms (0.140 ms/MiB &lt; A)</text>')

    b.append('<text x="374" y="162" font-size="8.0" font-weight="700">12 轮 Agent (19,556 tok) 缓存复用比例</text>')
    b.append('<text x="374" y="184" font-size="7.8" font-weight="700" fill="#259b72">6 GiB:</text>')
    b.append(f'<rect x="422" y="173" width="192" height="16" rx="2" fill="{C_GREEN}" fill-opacity="0.28" stroke="{C_GREEN}"/>')
    b.append('<text x="518" y="184" font-size="7.6" font-weight="700" text-anchor="middle">命中 16,304 (83%)</text>')
    b.append(f'<rect x="616" y="173" width="38" height="16" rx="2" fill="{C_BLUE}" fill-opacity="0.22" stroke="{C_BLUE}"/>')
    b.append('<text x="635" y="184" font-size="7.5" text-anchor="middle">3,252</text>')

    b.append('<text x="374" y="210" font-size="7.8" font-weight="700" fill="#d1495b">1 GiB:</text>')
    b.append(f'<rect x="422" y="199" width="232" height="16" rx="2" fill="{C_RED}" fill-opacity="0.22" stroke="{C_RED}"/>')
    b.append('<text x="538" y="210" font-size="7.6" font-weight="700" text-anchor="middle" fill="#d1495b">0 命中 -&gt; 全重算 19,556 tok</text>')
    write_svg("figure-08-08.svg", 680, 244, "\n".join(b))

# ============================================================
# 9. figure-08-09.svg (680 x 292)
# ============================================================
def gen_09():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">分组量化字节布局、FP8 长度拐点与双缓冲权重卸载</text>']
    # Top Left: Byte layout
    b.append(panel(14, 30, 326, 132, "1. 分组量化载荷与元数据比例", C_BLUE, C_INK))
    rows_q = [
        ("BF16", 172, 0, "64B (16b, 1,152M)", C_BLUE, 54),
        ("q8_0", 86, 9, "32+2B (8.5b, 612M)", C_GREEN, 78),
        ("q4_0", 43, 9, "16+2B (4.5b, 324M)", C_PURPLE, 102),
        ("Q2_K*", 43, 18, "64+20B/256 (2.625b,24%税)", C_BLUE, 126),
    ]
    for name, w_pay, w_meta, lbl, col, ry in rows_q:
        b.append(f'<text x="54" y="{ry+11}" font-size="7.8" font-weight="700" text-anchor="end">{name}</text>')
        b.append(f'<rect x="60" y="{ry}" width="{w_pay}" height="15" rx="2" fill="{col}" fill-opacity="0.26" stroke="{col}"/>')
        if w_meta:
            b.append(f'<rect x="{60+w_pay+1}" y="{ry}" width="{w_meta}" height="15" rx="1.5" fill="{C_AMBER}" fill-opacity="0.60" stroke="{C_AMBER}"/>')
        b.append(f'<text x="{60+w_pay+w_meta+5}" y="{ry+11}" font-size="7.5" fill="{C_INK}">{lbl}</text>')
    b.append(f'<text x="177" y="154" font-size="7.5" text-anchor="middle" fill="{C_AMBER}">橙色块 = 组级缩放因子 / 零点元数据</text>')

    # Top Right: H100 ITL Crossover
    b.append(panel(352, 30, 314, 132, "2. H100 FP8 KV 净收益长度拐点 (7,000 tok)", C_GREEN, C_INK))
    px0, px1 = 398, 642
    py0, py1 = 56, 138  # L in [0, 16K], ITL in [6.4, 7.2]
    def mx(l): return px0 + (l / 16000.0) * (px1 - px0)
    def my(t): return py1 - ((t - 6.4) / 0.8) * (py1 - py0)
    b.append(f'<line x1="{px0}" y1="{py0}" x2="{px0}" y2="{py1}" stroke="{C_INK}" stroke-width="1.1"/>')
    b.append(f'<line x1="{px0}" y1="{py1}" x2="{px1}" y2="{py1}" stroke="{C_INK}" stroke-width="1.1"/>')
    for lv, lbl in [(0, "0"), (2000, "2K"), (7000, "7K"), (12000, "12K"), (16000, "16K")]:
        xv = mx(lv)
        b.append(f'<line x1="{xv:.1f}" y1="{py0}" x2="{xv:.1f}" y2="{py1}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{xv:.1f}" y="{py1+11}" font-size="7.5" text-anchor="middle" fill="{C_MUTED}">{lbl}</text>')
    for tv in [6.4, 6.8, 7.2]:
        yv = my(tv)
        b.append(f'<line x1="{px0}" y1="{yv:.1f}" x2="{px1}" y2="{yv:.1f}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{px0-4}" y="{yv+3:.1f}" font-size="7.5" text-anchor="end" fill="{C_MUTED}">{tv}</text>')
    # BF16: 6.44 + 4.37e-5*L; FP8: 6.58 + 2.37e-5*L
    b.append(f'<line x1="{mx(0):.1f}" y1="{my(6.44):.1f}" x2="{mx(16000):.1f}" y2="{my(7.139):.1f}" stroke="{C_BLUE}" stroke-width="1.8"/>')
    b.append(f'<line x1="{mx(0):.1f}" y1="{my(6.58):.1f}" x2="{mx(16000):.1f}" y2="{my(6.959):.1f}" stroke="{C_GREEN}" stroke-width="1.8"/>')
    xc, yc = mx(7000), my(6.746)
    b.append(f'<circle cx="{xc:.1f}" cy="{yc:.1f}" r="4" fill="{C_RED}" stroke="#ffffff" stroke-width="1.2"/>')
    b.append(f'<rect x="{xc-28:.1f}" y="{yc-21:.1f}" width="58" height="13" rx="2" fill="#ffffff" fill-opacity="0.92"/>')
    b.append(f'<text x="{xc+1:.1f}" y="{yc-11:.1f}" font-size="7.6" font-weight="700" text-anchor="middle" fill="{C_RED}">拐点 7,000</text>')
    b.append(f'<rect x="{mx(16000)-68:.1f}" y="{my(7.139)-13:.1f}" width="66" height="12" rx="2" fill="#ffffff" fill-opacity="0.88"/>')
    b.append(f'<text x="{mx(16000)-3:.1f}" y="{my(7.139)-4:.1f}" font-size="7.5" text-anchor="end" fill="{C_BLUE}">BF16 (7.16ms)</text>')
    b.append(f'<rect x="{mx(16000)-64:.1f}" y="{my(6.959)+4:.1f}" width="62" height="12" rx="2" fill="#ffffff" fill-opacity="0.88"/>')
    b.append(f'<text x="{mx(16000)-3:.1f}" y="{my(6.959)+13:.1f}" font-size="7.5" text-anchor="end" fill="{C_GREEN}">FP8 (6.97ms)</text>')

    # Bottom: Weight Offload Double Buffering & Bus Compare
    b.append(panel(14, 170, 652, 112, "3. 卸载 9 层 FFN (2,592 MiB)：双缓冲流重叠与总线物理下界", C_AMBER, C_INK))
    b.append('<text x="26" y="206" font-size="7.8" font-weight="700" fill="#dd963d">DMA 流:</text>')
    b.append('<text x="26" y="232" font-size="7.8" font-weight="700" fill="#4385d2">计算流:</text>')
    stages_dma = [("L4->Buf0", 80, 64), ("L8->Buf1", 148, 64), ("L12->Buf0", 216, 64)]
    stages_cmp = [("算L0..3", 80, 64), ("算L4(B0)", 148, 64), ("算L8(B1)", 216, 64), ("算L12(B0)", 284, 66)]
    for lbl, sx, sw in stages_dma:
        b.append(f'<rect x="{sx}" y="195" width="{sw}" height="17" rx="2" fill="{C_AMBER}" fill-opacity="0.20" stroke="{C_AMBER}"/>')
        b.append(f'<text x="{sx+sw/2}" y="206" font-size="7.5" text-anchor="middle">{lbl}</text>')
    for lbl, sx, sw in stages_cmp:
        b.append(f'<rect x="{sx}" y="221" width="{sw}" height="17" rx="2" fill="{C_BLUE}" fill-opacity="0.20" stroke="{C_BLUE}"/>')
        b.append(f'<text x="{sx+sw/2}" y="232" font-size="7.5" text-anchor="middle">{lbl}</text>')
    b.append('<text x="206" y="254" font-size="7.6" text-anchor="middle" fill="#64748b">单缓冲净腾 2,304 MiB (+2条) | 双缓冲净腾 2,016 MiB (+1条)</text>')

    # Right sub: Bus bars vs 26.26 ms compute window
    bx0, bsc = 456, 2.55  # 45 ms -> 115 px
    b.append('<text x="556" y="198" font-size="7.8" font-weight="700" text-anchor="middle">每步搬运 2.72 GB vs 计算窗口 26.26 ms</text>')
    xm26 = bx0 + 26.26 * bsc
    b.append(f'<line x1="{xm26:.1f}" y1="204" x2="{xm26:.1f}" y2="250" stroke="{C_BLUE}" stroke-width="1.3" stroke-dasharray="3 2"/>')
    b.append('<text x="450" y="218" font-size="7.6" text-anchor="end">PCIe5 (64G/s)</text>')
    w42 = 42.5 * bsc
    b.append(f'<rect x="{bx0}" y="208" width="{w42:.1f}" height="14" rx="2" fill="{C_RED}" fill-opacity="0.22" stroke="{C_RED}"/>')
    b.append(f'<text x="{bx0+w42+5:.1f}" y="218" font-size="7.6" font-weight="700" fill="{C_RED}">42.5 ms 超时</text>')
    b.append('<text x="450" y="240" font-size="7.6" text-anchor="end">NVLink-C2C</text>')
    b.append(f'<rect x="{bx0}" y="230" width="{6.0*bsc:.1f}" height="14" rx="2" fill="{C_GREEN}" fill-opacity="0.30" stroke="{C_GREEN}"/>')
    b.append(f'<rect x="{bx0+6.0*bsc+3:.1f}" y="230" width="66" height="14" rx="2" fill="#ffffff" fill-opacity="0.94"/>')
    b.append(f'<text x="{bx0+6.0*bsc+5:.1f}" y="240" font-size="7.6" font-weight="700" fill="{C_GREEN}">6.0 ms (掩盖)</text>')
    b.append(f'<text x="{xm26:.1f}" y="263" font-size="7.5" text-anchor="middle" fill="{C_BLUE}">26.26 ms 掩盖线</text>')
    write_svg("figure-08-09.svg", 680, 292, "\n".join(b))

# ============================================================
# 10. figure-08-10.svg (680 x 264) Clean 3x (8x4) Dot Grid
# ============================================================
def gen_10():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">KV 与查询 Q 精度对检索准确率的影响及重试成本</text>']
    panels = [
        ("BF16 KV 基线 (28/32)", 14, C_BLUE, [1,1,1,1, 0,1,1,1]),
        ("默认 FP8 (26/32)", 236, C_RED, [1,1,1,1, 2,0,1,1]),  # 2 = OOXX
        ("FP8 KV + BF16 Q (28/32)", 458, C_GREEN, [1,1,1,1, 1,0,1,1]),
    ]
    cols = ["1/1", "1/2", "4/1", "4/2"]
    for title, px, col, states in panels:
        b.append(panel(px, 30, 208, 198, title, col, C_INK))
        for ci, cl in enumerate(cols):
            b.append(f'<text x="{px+80+ci*32}" y="58" font-size="7.6" text-anchor="middle" fill="{C_MUTED}">{cl}</text>')
        for ti in range(8):
            ry = 76 + ti * 18
            lbl = f"T{ti+1}(" + ("128" if ti < 4 else "512") + ")"
            is_swap = (ti in (4, 5))
            lcol = C_INK if is_swap else C_MUTED
            fw = ' font-weight="700"' if is_swap else ''
            if is_swap:
                b.append(f'<rect x="{px+10}" y="{ry-10}" width="188" height="16" rx="2" fill="{C_AMBER}" fill-opacity="0.09"/>')
            b.append(f'<text x="{px+14}" y="{ry+2}" font-size="7.6"{fw} fill="{lcol}">{lbl}</text>')
            st = states[ti]
            for ci in range(4):
                cx = px + 80 + ci * 32
                ok = (st == 1) or (st == 2 and ci < 2)
                if ok:
                    b.append(f'<circle cx="{cx}" cy="{ry-2}" r="5.5" fill="{C_GREEN}" fill-opacity="0.22" stroke="{C_GREEN}" stroke-width="1.4"/>')
                else:
                    b.append(f'<line x1="{cx-4}" y1="{ry-6}" x2="{cx+4}" y2="{ry+2}" stroke="{C_RED}" stroke-width="1.8"/>')
                    b.append(f'<line x1="{cx+4}" y1="{ry-6}" x2="{cx-4}" y2="{ry+2}" stroke="{C_RED}" stroke-width="1.8"/>')
    b.append(f'<rect x="14" y="236" width="652" height="22" rx="4" fill="{C_RED}" fill-opacity="0.06" stroke="{C_RED}" stroke-opacity="0.4"/>')
    b.append(f'<text x="340" y="250" font-size="8.0" font-weight="700" text-anchor="middle" fill="{C_RED}">代价尺度对比：单轮量化省时 (&lt;0.5 ms) vs 两次纠偏重试开销 (+2.0 s, +92 无效 token)</text>')
    write_svg("figure-08-10.svg", 680, 264, "\n".join(b))

# ============================================================
# 11. figure-08-11.svg (680 x 268)
# ============================================================
def gen_11():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">推测解码无损验证、分布保真与草稿开销盈亏线</text>']
    # Left Top: Greedy rollback
    b.append(panel(14, 30, 314, 114, "1. 贪心验证回退与状态回滚", C_BLUE, C_INK))
    toks = [("a", C_GREEN, "a", True), ("b", C_GREEN, "b", True), ("c", C_RED, "x(改)", True), ("d", C_MUTED, "作废", False)]
    b.append('<text x="26" y="66" font-size="7.6" font-weight="700">草稿:</text>')
    b.append('<text x="26" y="96" font-size="7.6" font-weight="700">校验:</text>')
    for i, (dt, col, vt, keep) in enumerate(toks):
        tx = 66 + i * 62
        b.append(f'<rect x="{tx}" y="53" width="52" height="18" rx="3" fill="{C_BLUE}" fill-opacity="0.12" stroke="{C_BLUE}"/>')
        b.append(f'<text x="{tx+26}" y="65" font-size="8.0" text-anchor="middle">{dt}</text>')
        b.append(f'<rect x="{tx}" y="83" width="52" height="18" rx="3" fill="{col}" fill-opacity="0.18" stroke="{col}"/>')
        b.append(f'<text x="{tx+26}" y="95" font-size="7.8" font-weight="700" text-anchor="middle">{vt}</text>')
    b.append('<text x="171" y="128" font-size="7.8" text-anchor="middle" fill="#64748b">回滚：截断末尾 KV / 采样器 RNG / 语法 FSM</text>')

    # Left Bottom: Probability conservation
    b.append(panel(14, 152, 314, 104, "2. 随机采样同分布守恒 (p(A)=1/4, p(B)=3/4)", C_PURPLE, C_INK))
    # Bar 1: q(A)=1 -> Accept A 0.25 + Resample B 0.75
    b.append('<text x="24" y="182" font-size="7.6" font-weight="700">猜A (E=1.33):</text>')
    b.append(f'<rect x="108" y="171" width="52" height="16" rx="2" fill="{C_BLUE}" fill-opacity="0.26" stroke="{C_BLUE}"/>')
    b.append('<text x="134" y="182" font-size="7.5" text-anchor="middle">接A 0.25</text>')
    b.append(f'<rect x="162" y="171" width="154" height="16" rx="2" fill="{C_AMBER}" fill-opacity="0.24" stroke="{C_AMBER}"/>')
    b.append('<text x="239" y="182" font-size="7.5" text-anchor="middle">拒A -&gt; 重采 B 0.75</text>')
    # Bar 2: q(B)=1 -> Accept B 0.75 + Resample A 0.25
    b.append('<text x="24" y="212" font-size="7.6" font-weight="700">猜B (E=3.05):</text>')
    b.append(f'<rect x="108" y="201" width="52" height="16" rx="2" fill="{C_AMBER}" fill-opacity="0.24" stroke="{C_AMBER}"/>')
    b.append('<text x="134" y="212" font-size="7.5" text-anchor="middle">拒-&gt;A 0.25</text>')
    b.append(f'<rect x="162" y="201" width="154" height="16" rx="2" fill="{C_GREEN}" fill-opacity="0.28" stroke="{C_GREEN}"/>')
    b.append('<text x="239" y="212" font-size="7.5" font-weight="700" text-anchor="middle">直接接受 B 0.75</text>')
    b.append(f'<text x="171" y="240" font-size="7.8" font-weight="700" text-anchor="middle" fill="{C_GREEN}">终态边际概率恒等于 P(A)=1/4, P(B)=3/4</text>')

    # Right: Break-even linear curves T_tok = (26.26 + T_draft) / E[N]
    b.append(panel(340, 30, 326, 226, "3. 每 Token 均耗时 vs 草稿准备时间", C_GREEN, C_INK))
    px0, px1 = 388, 650
    py0, py1 = 62, 222  # T_draft in [0, 70], T_tok in [0, 62]
    def mx(td): return px0 + (td / 70.0) * (px1 - px0)
    def my(tt): return py1 - (tt / 62.0) * (py1 - py0)
    b.append(f'<line x1="{px0}" y1="{py0}" x2="{px0}" y2="{py1}" stroke="{C_INK}" stroke-width="1.1"/>')
    b.append(f'<line x1="{px0}" y1="{py1}" x2="{px1}" y2="{py1}" stroke="{C_INK}" stroke-width="1.1"/>')
    for td in range(0, 71, 10):
        xv = mx(td)
        b.append(f'<line x1="{xv:.1f}" y1="{py0}" x2="{xv:.1f}" y2="{py1}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{xv:.1f}" y="{py1+12}" font-size="7.5" text-anchor="middle" fill="{C_MUTED}">{td}</text>')
    for tt in range(0, 61, 10):
        yv = my(tt)
        b.append(f'<line x1="{px0}" y1="{yv:.1f}" x2="{px1}" y2="{yv:.1f}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{px0-4}" y="{yv+3:.1f}" font-size="7.5" text-anchor="end" fill="{C_MUTED}">{tt}</text>')
    b.append('<text x="519" y="248" font-size="7.8" text-anchor="middle">草稿生成耗时 T_draft (ms)</text>')
    b.append(f'<text x="357" y="142" font-size="7.8" text-anchor="middle" transform="rotate(-90 357 142)">每 token 均耗 (ms)</text>')

    # Baseline 26.26 ms
    yb = my(26.26)
    b.append(f'<line x1="{px0}" y1="{yb:.1f}" x2="{px1}" y2="{yb:.1f}" stroke="{C_MUTED}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    b.append(f'<rect x="{mx(24):.1f}" y="{yb-17:.1f}" width="92" height="13" rx="2" fill="#ffffff" fill-opacity="0.92"/>')
    b.append(f'<text x="{mx(36):.1f}" y="{yb-7:.1f}" font-size="7.6" text-anchor="middle" fill="{C_MUTED}">普通 Decode: 26.26ms</text>')

    # AAAA (E=1.33): 0 -> 19.74, 56 -> 61.8
    b.append(f'<line x1="{mx(0):.1f}" y1="{my(19.74):.1f}" x2="{mx(56):.1f}" y2="{my(61.8):.1f}" stroke="{C_AMBER}" stroke-width="2.0"/>')
    # BBBB (E=3.05): 0 -> 8.61, 70 -> 31.56
    b.append(f'<line x1="{mx(0):.1f}" y1="{my(8.61):.1f}" x2="{mx(70):.1f}" y2="{my(31.56):.1f}" stroke="{C_GREEN}" stroke-width="2.0"/>')
    # Crossover dots
    xa, ya = mx(8.7), my(26.26)
    xb, yb_ = mx(53.9), my(26.26)
    b.append(f'<circle cx="{xa:.1f}" cy="{ya:.1f}" r="4" fill="{C_AMBER}"/>')
    b.append(f'<rect x="{xa+5:.1f}" y="{ya-18:.1f}" width="54" height="13" rx="2" fill="#ffffff" fill-opacity="0.92"/>')
    b.append(f'<text x="{xa+32:.1f}" y="{ya-8:.1f}" font-size="7.5" font-weight="700" text-anchor="middle" fill="{C_AMBER}">AAAA: 8.7ms</text>')

    b.append(f'<circle cx="{xb:.1f}" cy="{yb_:.1f}" r="4" fill="{C_GREEN}"/>')
    b.append(f'<rect x="{xb-66:.1f}" y="{yb_+6:.1f}" width="66" height="13" rx="2" fill="#ffffff" fill-opacity="0.92"/>')
    b.append(f'<text x="{xb-33:.1f}" y="{yb_+16:.1f}" font-size="7.5" font-weight="700" text-anchor="middle" fill="{C_GREEN}">BBBB: 53.9ms</text>')

    b.append(f'<text x="{mx(14):.1f}" y="{my(10.5)+12:.1f}" font-size="7.5" font-weight="700" fill="{C_GREEN}">E=3.05 (8.64ms)</text>')
    write_svg("figure-08-11.svg", 680, 268, "\n".join(b))

# ============================================================
# 12. figure-08-12.svg (680 x 268)
# ============================================================
def gen_12():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">草稿生成拓扑路径与分块长度边界跳变</text>']
    b.append(panel(14, 30, 324, 226, "1. 四类草稿时序与 Tree Attention 掩码", C_BLUE, C_INK))
    # 3 Timing bars (A, B, C)
    tracks = [
        ("A. 查找 0.1", 60, 4, 108, "13.2ms (E=2)", C_AMBER),
        ("B. 串行 4步", 86, 56, 108, "13.5ms (E=3)", C_AMBER),
        ("C. 并行 DFlash", 112, 16, 108, "E=3: 9.9 | E=2: 14.9", C_PURPLE),
    ]
    for ttl, ty, dw, vw, res, col in tracks:
        b.append(f'<text x="24" y="{ty+12}" font-size="7.6" font-weight="700">{ttl}</text>')
        b.append(f'<rect x="104" y="{ty}" width="{dw}" height="16" rx="2" fill="{col}" fill-opacity="0.25" stroke="{col}"/>')
        b.append(f'<rect x="{104+dw+2}" y="{ty}" width="{vw}" height="16" rx="2" fill="{C_BLUE}" fill-opacity="0.22" stroke="{C_BLUE}"/>')
        b.append(f'<text x="{104+dw+2+vw/2}" y="{ty+11}" font-size="7.5" text-anchor="middle">验证 26.26ms</text>')
        b.append(f'<text x="330" y="{ty+12}" font-size="7.5" text-anchor="end" fill="{C_GREEN if "9.9" in res else C_INK}">{res}</text>')

    # Tree Attention + 4x4 mask
    b.append(f'<rect x="24" y="142" width="304" height="104" rx="4" fill="#ffffff" stroke="{C_PURPLE}" stroke-opacity="0.55"/>')
    b.append(f'<text x="176" y="157" font-size="8.0" font-weight="700" text-anchor="middle" fill="{C_PURPLE}">D. Tree Attention 多分支单步校验</text>')
    # Tree nodes: t0 -> a1 -> a2, t0 -> b1
    b.append(f'<line x1="60" y1="202" x2="106" y2="184" stroke="{C_INK}" stroke-width="1.3"/>')
    b.append(f'<line x1="60" y1="202" x2="106" y2="220" stroke="{C_INK}" stroke-width="1.3"/>')
    b.append(f'<line x1="106" y1="184" x2="152" y2="184" stroke="{C_INK}" stroke-width="1.3"/>')
    for cx, cy, lbl, col in [(60, 202, "t0", C_PURPLE), (106, 184, "a1", C_BLUE), (152, 184, "a2", C_BLUE), (106, 220, "b1", C_AMBER)]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#ffffff"/>')
        b.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="{col}" fill-opacity="0.20" stroke="{col}" stroke-width="1.3"/>')
        b.append(f'<text x="{cx}" y="{cy+3}" font-size="7.8" font-weight="700" text-anchor="middle">{lbl}</text>')
    # 4x4 mask (t0, a1, a2, b1)
    lbls_m = ["t0", "a1", "a2", "b1"]
    mat = [[1,0,0,0], [1,1,0,0], [1,1,1,0], [1,0,0,1]]
    mx0, my0, mc = 216, 174, 15
    for idx, ch in enumerate(lbls_m):
        b.append(f'<text x="{mx0+idx*mc+mc/2}" y="{my0-3}" font-size="7.5" text-anchor="middle" fill="{C_MUTED}">{ch}</text>')
        b.append(f'<text x="{mx0-6}" y="{my0+idx*mc+10}" font-size="7.5" text-anchor="end" fill="{C_MUTED}">{ch}</text>')
    for r in range(4):
        for c in range(4):
            on = mat[r][c]
            fc = C_GREEN if on else C_GRID
            op = "0.55" if on else "0.28"
            b.append(f'<rect x="{mx0+c*mc}" y="{my0+r*mc}" width="{mc-1.5}" height="{mc-1.5}" rx="1.5" fill="{fc}" fill-opacity="{op}"/>')

    # Right: m=1..8 marginal curve & 4-slot CUDA Graph bucket jump
    b.append(panel(350, 30, 316, 226, "2. 草稿长度 m 边际曲线与 4 槽图分桶跳变", C_GREEN, C_INK))
    px0, px1 = 398, 648
    py0, py1 = 62, 220  # m in 1..8, ms in 10..26
    def mx(m): return px0 + ((m - 1) / 7.0) * (px1 - px0)
    def my(v): return py1 - ((v - 10.0) / 16.0) * (py1 - py0)
    b.append(f'<line x1="{px0}" y1="{py0}" x2="{px0}" y2="{py1}" stroke="{C_INK}" stroke-width="1.1"/>')
    b.append(f'<line x1="{px0}" y1="{py1}" x2="{px1}" y2="{py1}" stroke="{C_INK}" stroke-width="1.1"/>')
    for m in range(1, 9):
        xv = mx(m)
        b.append(f'<line x1="{xv:.1f}" y1="{py0}" x2="{xv:.1f}" y2="{py1}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{xv:.1f}" y="{py1+12}" font-size="7.5" text-anchor="middle" fill="{C_MUTED}">m={m}</text>')
    for v in range(10, 27, 4):
        yv = my(v)
        b.append(f'<line x1="{px0}" y1="{yv:.1f}" x2="{px1}" y2="{yv:.1f}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{px0-4}" y="{yv+3:.1f}" font-size="7.5" text-anchor="end" fill="{C_MUTED}">{v}</text>')
    b.append('<text x="523" y="248" font-size="7.8" text-anchor="middle">草稿长度 m (a=3/4)</text>')
    b.append(f'<text x="366" y="142" font-size="7.8" text-anchor="middle" transform="rotate(-90 366 142)">每 token 均耗 (ms)</text>')

    # Exact values from T(m)=26.3+3.6*m vs bucket ceil(m/4)*4
    a = 0.75
    E_m = [sum(a**i for i in range(m + 1)) for m in range(1, 9)]
    y_cont = [(26.3 + 3.6 * m) / E_m[m - 1] for m in range(1, 9)]
    y_buck = [(26.3 + 3.6 * (((m - 1) // 4 + 1) * 4)) / E_m[m - 1] for m in range(1, 9)]

    pts_c = " ".join(f"{mx(m):.1f},{my(y_cont[m-1]):.1f}" for m in range(1, 9))
    pts_b = " ".join(f"{mx(m):.1f},{my(y_buck[m-1]):.1f}" for m in range(1, 9))
    b.append(f'<polyline points="{pts_c}" fill="none" stroke="{C_BLUE}" stroke-width="1.8"/>')
    b.append(f'<polyline points="{pts_b}" fill="none" stroke="{C_RED}" stroke-width="2.0"/>')
    for m in range(1, 9):
        b.append(f'<circle cx="{mx(m):.1f}" cy="{my(y_cont[m-1]):.1f}" r="3.2" fill="{C_BLUE}"/>')
        b.append(f'<circle cx="{mx(m):.1f}" cy="{my(y_buck[m-1]):.1f}" r="3.4" fill="{C_RED}"/>')
    # Highlight m=4 optimal and m=5 bucket jump
    x4, y4 = mx(4), my(y_buck[3])
    x5, y5 = mx(5), my(y_buck[4])
    b.append(f'<circle cx="{x4:.1f}" cy="{y4:.1f}" r="6" fill="none" stroke="{C_GREEN}" stroke-width="1.8"/>')
    b.append(f'<rect x="{x4-50:.1f}" y="{y4+7:.1f}" width="72" height="13" rx="2" fill="#ffffff" fill-opacity="0.92"/>')
    b.append(f'<text x="{x4-14:.1f}" y="{y4+17:.1f}" font-size="7.5" font-weight="700" text-anchor="middle" fill="{C_GREEN}">最优 m=4: {y_buck[3]:.2f}</text>')
    b.append(f'<rect x="{x5-10:.1f}" y="{y5-20:.1f}" width="64" height="13" rx="2" fill="#ffffff" fill-opacity="0.92"/>')
    b.append(f'<text x="{x5+22:.1f}" y="{y5-10:.1f}" font-size="7.5" font-weight="700" text-anchor="middle" fill="{C_RED}">m=5 跳变 {y_buck[4]:.2f}</text>')
    # Legend
    b.append(f'<rect x="524" y="54" width="128" height="36" rx="3" fill="#ffffff" fill-opacity="0.92" stroke="{C_GRID}"/>')
    b.append(f'<line x1="532" y1="66" x2="550" y2="66" stroke="{C_BLUE}" stroke-width="1.8"/><text x="556" y="69" font-size="7.6">连续计时</text>')
    b.append(f'<line x1="532" y1="80" x2="550" y2="80" stroke="{C_RED}" stroke-width="1.8"/><text x="556" y="83" font-size="7.6">4 槽图分桶</text>')
    write_svg("figure-08-12.svg", 680, 268, "\n".join(b))

# ============================================================
# 13. figure-08-13.svg (680 x 244) NO generic Little-law flowchart!
#     Purely quantitative Completion Throughput vs Goodput vs Energy!
# ============================================================
def gen_13():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">完成吞吐 vs 有效吞吐 (3s SLO) 及合格单请求能耗实测 (实验 8-9)</text>']
    # Left: Grouped Bar Chart (Completion vs Goodput across 5 regimes)
    b.append(panel(14, 30, 396, 202, "1. 总完成吞吐 vs 有效 Goodput (req/s)", C_BLUE, C_INK))
    px0, px1 = 58, 398
    py0, py1 = 62, 198  # y in [0.0, 2.7] req/s
    def my(v): return py1 - (v / 2.7) * (py1 - py0)
    b.append(f'<line x1="{px0}" y1="{py0}" x2="{px0}" y2="{py1}" stroke="{C_INK}" stroke-width="1.1"/>')
    b.append(f'<line x1="{px0}" y1="{py1}" x2="{px1}" y2="{py1}" stroke="{C_INK}" stroke-width="1.1"/>')
    for v in [0.0, 0.5, 1.0, 1.5, 2.0, 2.5]:
        yv = my(v)
        b.append(f'<line x1="{px0}" y1="{yv:.1f}" x2="{px1}" y2="{yv:.1f}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{px0-5}" y="{yv+3:.1f}" font-size="7.5" text-anchor="end" fill="{C_MUTED}">{v:.1f}</text>')

    regimes = [
        ("逐个 1/s", 0.90, 0.90, C_GREEN),
        ("逐个 4/s", 1.22, 0.31, C_RED),
        ("连续 1/s", 0.90, 0.90, C_GREEN),
        ("连续 4/s", 2.33, 1.02, C_GREEN),
        ("连续 16/s", 2.38, 0.60, C_RED),
    ]
    cw = 64
    for i, (lbl, comp, good, gcol) in enumerate(regimes):
        cx = px0 + 30 + i * cw
        hc = py1 - my(comp)
        hg = py1 - my(good)
        b.append(f'<rect x="{cx-17}" y="{my(comp):.1f}" width="14" height="{hc:.1f}" rx="1.5" fill="{C_BLUE}" fill-opacity="0.24" stroke="{C_BLUE}"/>')
        b.append(f'<text x="{cx-10}" y="{my(comp)-4:.1f}" font-size="7.5" text-anchor="middle" fill="{C_BLUE}">{comp:.2f}</text>')
        b.append(f'<rect x="{cx+2}" y="{my(good):.1f}" width="14" height="{hg:.1f}" rx="1.5" fill="{gcol}" fill-opacity="0.72" stroke="{gcol}"/>')
        b.append(f'<text x="{cx+9}" y="{my(good)-4:.1f}" font-size="7.5" font-weight="700" text-anchor="middle" fill="{gcol}">{good:.2f}</text>')
        b.append(f'<text x="{cx}" y="{py1+12}" font-size="7.6" text-anchor="middle">{lbl}</text>')

    # Legend + drop callout
    b.append(f'<rect x="70" y="54" width="144" height="28" rx="3" fill="#ffffff" fill-opacity="0.92" stroke="{C_GRID}"/>')
    b.append(f'<rect x="78" y="61" width="10" height="8" rx="1" fill="{C_BLUE}" fill-opacity="0.28" stroke="{C_BLUE}"/>')
    b.append('<text x="92" y="68" font-size="7.5">完成吞吐</text>')
    b.append(f'<rect x="142" y="61" width="10" height="8" rx="1" fill="{C_GREEN}" fill-opacity="0.75"/>')
    b.append('<text x="156" y="68" font-size="7.5">有效 Goodput</text>')
    b.append(f'<rect x="330" y="122" width="72" height="13" rx="2" fill="#ffffff" fill-opacity="0.9"/>')
    b.append(f'<text x="366" y="132" font-size="7.5" font-weight="700" text-anchor="middle" fill="{C_RED}">拐点跌 41%</text>')

    # Right: Energy per qualified answer (Horizontal bar chart)
    b.append(panel(420, 30, 246, 202, "2. 合格单请求平均整机能耗 (J/req)", C_AMBER, C_INK))
    ebars = [
        ("连续 1/s", 615.0, C_GREEN),
        ("连续 4/s", 652.0, C_GREEN),
        ("连续 16/s", 1083.7, C_AMBER),
        ("逐个 4/s", 1982.3, C_RED),
    ]
    ex0 = 492
    esc = 120.0 / 2000.0
    for idx, (lbl, eng, col) in enumerate(ebars):
        ey = 70 + idx * 34
        bw = eng * esc
        b.append(f'<text x="486" y="{ey+13}" font-size="7.8" font-weight="600" text-anchor="end">{lbl}</text>')
        b.append(f'<rect x="{ex0}" y="{ey}" width="{bw:.1f}" height="18" rx="2" fill="{col}" fill-opacity="0.26" stroke="{col}" stroke-width="1.2"/>')
        tag = f"{eng:.1f} J" + (" (+66%)" if eng == 1083.7 else "")
        b.append(f'<text x="{ex0+bw+5:.1f}" y="{ey+12}" font-size="7.6" font-weight="700" fill="{col}">{tag}</text>')
    b.append('<text x="543" y="216" font-size="7.6" text-anchor="middle" fill="#64748b">Goodput 达峰与单位能耗极小点重合于 4 req/s 附近</text>')
    write_svg("figure-08-13.svg", 680, 244, "\n".join(b))

# ============================================================
# 14. figure-08-14.svg (680 x 256)
# ============================================================
def gen_14():
    b = [f'<text x="340" y="19" font-size="11.5" font-weight="700" text-anchor="middle">16 条长请求可行域二维平面与 Agent 全链路 Amdahl 封顶</text>']
    # Left: Feasibility plane
    b.append(panel(14, 30, 326, 214, "1. 16 条 8K 请求 (6K 共享) 可行域", C_GREEN, C_INK))
    px0, px1 = 62, 324
    py0, py1 = 62, 206  # x in [0, 16]s, y in [0, 20] GiB
    def mx(t): return px0 + (t / 16.0) * (px1 - px0)
    def my(g): return py1 - (g / 20.0) * (py1 - py0)
    # Feasible box: t<=7s, g<=12 GiB
    b.append(f'<rect x="{mx(0):.1f}" y="{my(12):.1f}" width="{mx(7)-mx(0):.1f}" height="{py1-my(12):.1f}" fill="{C_GREEN}" fill-opacity="0.12" stroke="none"/>')
    b.append(f'<line x1="{px0}" y1="{py0}" x2="{px0}" y2="{py1}" stroke="{C_INK}" stroke-width="1.1"/>')
    b.append(f'<line x1="{px0}" y1="{py1}" x2="{px1}" y2="{py1}" stroke="{C_INK}" stroke-width="1.1"/>')
    for tv in [0, 4, 7, 12, 16]:
        xv = mx(tv)
        b.append(f'<line x1="{xv:.1f}" y1="{py0}" x2="{xv:.1f}" y2="{py1}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{xv:.1f}" y="{py1+12}" font-size="7.5" text-anchor="middle" fill="{C_MUTED}">{tv}</text>')
    for gv in [0, 6, 12, 16, 20]:
        yv = my(gv)
        b.append(f'<line x1="{px0}" y1="{yv:.1f}" x2="{px1}" y2="{yv:.1f}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{px0-4}" y="{yv+3:.1f}" font-size="7.5" text-anchor="end" fill="{C_MUTED}">{gv}</text>')
    b.append(f'<line x1="{mx(0):.1f}" y1="{my(12):.1f}" x2="{mx(16):.1f}" y2="{my(12):.1f}" stroke="{C_RED}" stroke-width="1.3" stroke-dasharray="4 3"/>')
    b.append(f'<line x1="{mx(0):.1f}" y1="{my(6):.1f}" x2="{mx(16):.1f}" y2="{my(6):.1f}" stroke="{C_AMBER}" stroke-width="1.0" stroke-dasharray="2 2"/>')
    b.append(f'<line x1="{mx(7):.1f}" y1="{py0}" x2="{mx(7):.1f}" y2="{py1}" stroke="{C_RED}" stroke-width="1.3" stroke-dasharray="4 3"/>')
    b.append(f'<text x="{mx(15.6):.1f}" y="{my(12)-4:.1f}" font-size="7.5" text-anchor="end" fill="{C_RED}">12 GiB 上限</text>')
    b.append(f'<text x="{mx(15.6):.1f}" y="{my(6)-3:.1f}" font-size="7.5" text-anchor="end" fill="{C_AMBER}">6 GiB</text>')
    b.append(f'<text x="{mx(7)-4:.1f}" y="{py0+11:.1f}" font-size="7.5" text-anchor="end" fill="{C_RED}">7s 时限</text>')
    b.append('<text x="193" y="232" font-size="7.8" text-anchor="middle">16 请求总耗时 (s)</text>')
    b.append(f'<text x="31" y="134" font-size="7.8" text-anchor="middle" transform="rotate(-90 31 134)">显存占用 (GiB)</text>')

    pts_s = [
        (14.9, 18.6, "A 独立BF16 (18.6G,14.9s)", C_RED, -8, 12, "end"),
        (14.6, 9.9, "C 独立q8 (9.9G,14.6s)", C_RED, -8, 12, "end"),
        (9.0, 5.9, "B 共享 (5.9G,9.0s)", C_AMBER, 8, -5, "start"),
        (5.6, 5.9, "E 查找 (5.9G,5.6s)", C_BLUE, -22, 13, "middle"),
        (4.6, 9.0, "D DFlash (9.0G,4.6s)", C_GREEN, -4, -9, "middle"),
    ]
    for t, g, lbl, col, dx, dy, anch in pts_s:
        xp, yp = mx(t), my(g)
        b.append(f'<circle cx="{xp:.1f}" cy="{yp:.1f}" r="4.5" fill="{col}" stroke="#ffffff" stroke-width="1.3"/>')
        b.append(f'<text x="{xp+dx:.1f}" y="{yp+dy:.1f}" font-size="7.5" font-weight="700" text-anchor="{anch}" fill="{col}">{lbl}</text>')

    # Right: Amdahl Curves
    b.append(panel(352, 30, 314, 214, "2. 完整 Agent 任务的 Amdahl 端到端加速曲线", C_BLUE, C_INK))
    ax0, ax1 = 398, 650
    ay0, ay1 = 62, 206  # s in [1, 8], S_task in [1.0, 3.6]
    def ax(s): return ax0 + ((s - 1.0) / 7.0) * (ax1 - ax0)
    def ay(st): return ay1 - ((st - 1.0) / 2.6) * (ay1 - ay0)
    b.append(f'<line x1="{ax0}" y1="{ay0}" x2="{ax0}" y2="{ay1}" stroke="{C_INK}" stroke-width="1.1"/>')
    b.append(f'<line x1="{ax0}" y1="{ay1}" x2="{ax1}" y2="{ay1}" stroke="{C_INK}" stroke-width="1.1"/>')
    for s in range(1, 9):
        xv = ax(s)
        b.append(f'<line x1="{xv:.1f}" y1="{ay0}" x2="{xv:.1f}" y2="{ay1}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{xv:.1f}" y="{ay1+12}" font-size="7.5" text-anchor="middle" fill="{C_MUTED}">{s}x</text>')
    for st in [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]:
        yv = ay(st)
        b.append(f'<line x1="{ax0}" y1="{yv:.1f}" x2="{ax1}" y2="{yv:.1f}" stroke="{C_GRID}" stroke-width="0.6"/>')
        b.append(f'<text x="{ax0-4}" y="{yv+3:.1f}" font-size="7.5" text-anchor="end" fill="{C_MUTED}">{st:.1f}x</text>')
    b.append('<text x="524" y="232" font-size="7.8" text-anchor="middle">Decode 阶段加速倍数 s</text>')
    b.append(f'<text x="366" y="134" font-size="7.8" text-anchor="middle" transform="rotate(-90 366 134)">全任务端到端加速比</text>')

    ss = [1.0 + i * 0.25 for i in range(29)]
    for f, col, lbl, s_mark in [
        (0.80, C_GREEN, "f=80% (8x->3.33x)", 8.0),
        (0.50, C_BLUE, "f=50% (4x->1.60x)", 4.0),
        (0.20, C_AMBER, "f=20% (4x->1.18x)", 4.0),
    ]:
        pts = " ".join(f"{ax(sv):.1f},{ay(1.0 / ((1-f) + f/sv)):.1f}" for sv in ss)
        b.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.0"/>')
        xm = ax(s_mark)
        ym = ay(1.0 / ((1 - f) + f / s_mark))
        b.append(f'<circle cx="{xm:.1f}" cy="{ym:.1f}" r="4.0" fill="{col}" stroke="#ffffff" stroke-width="1.2"/>')
        ly = ym - 8 if f != 0.80 else ym + 16
        anch = "end" if s_mark == 8.0 else "middle"
        if f == 0.80:
            b.append(f'<rect x="{xm-88:.1f}" y="{ly-10:.1f}" width="88" height="12" rx="2" fill="#ffffff" fill-opacity="0.90"/>')
        b.append(f'<text x="{xm:.1f}" y="{ly:.1f}" font-size="7.5" font-weight="700" text-anchor="{anch}" fill="{col}">{lbl}</text>')
    write_svg("figure-08-14.svg", 680, 256, "\n".join(b))

if __name__ == "__main__":
    for fn in [gen_01, gen_02, gen_03, gen_04, gen_05, gen_06, gen_07, gen_08, gen_09, gen_10, gen_11, gen_12, gen_13, gen_14]:
        fn()
    print("Generated all 14 Chapter 8 SVGs.")

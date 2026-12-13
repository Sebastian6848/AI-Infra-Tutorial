import html
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "Chapters" / "figures" / "chapter-09"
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


def E(s):
    return html.escape(str(s), quote=False)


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
        f'<text x="{x + w/2:.1f}" y="{y + 16}" font-size="9.2" font-weight="700" text-anchor="middle" fill="{accent}">{E(title)}</text>\n'
    )


def tx(x, y, s, size=8.0, weight=400, anchor="start", fill=C_INK):
    w_attr = f' font-weight="{weight}"' if weight != 400 else ""
    a_attr = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}"{w_attr}{a_attr} fill="{fill}">{E(s)}</text>'


def segment(x, y, w, h, *style):
    # Leave a gutter inside each time slot without shifting later events.
    inset = min(1.2, w / 5)
    return box(x + inset, y, w - 2 * inset, h, *style)


def box(x, y, w, h, color, op=0.14, rx=4, sw=1.1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{color}" fill-opacity="{op}" stroke="{color}" stroke-width="{sw}"{d}/>'


# ============================================================
# 1. figure-09-01.svg (680 x 284)
# ============================================================
def gen_01():
    b = [tx(340, 18, "分布式推理四种边界与跨阶段状态驻留", 11.5, 700, "middle")]
    # Top row: 4 cards across 652 px -> x = 14, 179, 344, 509 (w=157, h=122)
    b.append(panel(14, 28, 157, 122, "A. 多卡共置", C_BLUE))
    for r in range(2):
        for c in range(4):
            gx = 25 + c * 35
            gy = 56 + r * 30
            b.append(box(gx, gy, 30, 22, C_BLUE, 0.16, 3, 1.0))
            b.append(tx(gx + 15, gy + 14.5, f"G{r*4+c}", 8.0, 600, "middle"))
    b.append(f'<line x1="40" y1="81" x2="145" y2="81" stroke="{C_BLUE}" stroke-width="1" stroke-dasharray="2 2"/>')
    b.append(tx(92.5, 138, "层内全卡同步 (NVLink)", 7.8, 400, "middle", C_MUTED))

    b.append(panel(179, 28, 157, 122, "B. 独立副本", C_GREEN))
    for i, (ry, col) in enumerate([(56, C_BLUE), (90, C_GREEN)]):
        b.append(tx(204, ry + 14, f"Req {i}", 7.8, 600, "middle", C_MUTED))
        b.append(f'<line x1="222" y1="{ry+11}" x2="236" y2="{ry+11}" stroke="{col}" stroke-width="1.2" marker-end="url(#arr-g)"/>')
        b.append(box(238, ry, 86, 22, col, 0.15, 3, 1.1))
        b.append(tx(281, ry + 14.5, f"副本 {i} (整模型)", 7.8, 600, "middle"))
    b.append(tx(257.5, 138, "独立队列 / 零跨机 KV", 7.8, 400, "middle", C_MUTED))

    b.append(panel(344, 28, 157, 122, "C. PD 分离", C_AMBER))
    b.append(box(356, 68, 44, 34, C_BLUE, 0.16, 4, 1.2))
    b.append(tx(378, 88.5, "P 池", 8.5, 700, "middle"))
    b.append(box(445, 68, 44, 34, C_GREEN, 0.16, 4, 1.2))
    b.append(tx(467, 88.5, "D 池", 8.5, 700, "middle"))
    b.append(f'<line x1="402" y1="85" x2="443" y2="85" stroke="{C_AMBER}" stroke-width="1.6" marker-end="url(#arr-o)"/>')
    b.append(tx(422.5, 78, "1次 KV", 7.6, 600, "middle", C_AMBER))
    b.append(tx(422.5, 138, "每请求交接 1 次 KV", 7.8, 400, "middle", C_MUTED))

    b.append(panel(509, 28, 157, 122, "D. AF 分离", C_PURPLE))
    b.append(box(520, 68, 44, 34, C_BLUE, 0.16, 4, 1.2))
    b.append(tx(542, 88.5, "Attn", 8.2, 700, "middle"))
    b.append(box(610, 68, 46, 34, C_PURPLE, 0.16, 4, 1.2))
    b.append(tx(633, 88.5, "FFN/MoE", 8.0, 700, "middle"))
    b.append(f'<line x1="566" y1="79" x2="608" y2="79" stroke="{C_PURPLE}" stroke-width="1.3" marker-end="url(#arr-p)"/>')
    b.append(f'<line x1="608" y1="91" x2="566" y2="91" stroke="{C_BLUE}" stroke-width="1.3" marker-end="url(#arr-b)"/>')
    b.append(tx(587, 73, "8 KiB", 7.5, 600, "middle", C_PURPLE))
    b.append(tx(587, 105, "每层每步", 7.5, 400, "middle", C_MUTED))
    b.append(tx(587.5, 138, "层间高频往返", 7.8, 400, "middle", C_MUTED))

    # Bottom panel: Timeline V*tau
    b.append(panel(14, 158, 652, 116, "2. 多轮请求阶段与状态驻留 (V x tau)", C_MUTED))
    segs = [
        (98, 72, "E: 视觉", C_PURPLE),
        (174, 98, "P: 首算 8K", C_BLUE),
        (276, 146, "D: 生成 1..1025", C_GREEN),
        (426, 142, "工具 10s (释GPU)", C_AMBER),
        (572, 82, "下轮 P", C_BLUE),
    ]
    b.append(tx(88, 198, "算力阶段", 8.0, 700, "end"))
    for sx, sw, sl, sc in segs:
        dash = "3 2" if "工具" in sl else ""
        b.append(box(sx, 184, sw, 20, sc, 0.16, 3, 1.1, dash))
        b.append(tx(sx + sw / 2, 197.5, sl, 7.8, 600, "middle"))
    # Swimlanes
    b.append(tx(88, 224, "权重 W", 8.0, 600, "end", C_MUTED))
    b.append(box(98, 212, 556, 15, C_MUTED, 0.14, 3, 1.0))
    b.append(tx(376, 222.5, "常驻显存/内存", 7.6, 400, "middle", C_MUTED))

    b.append(tx(88, 243, "视觉 EC", 8.0, 600, "end", C_PURPLE))
    b.append(box(98, 231, 174, 15, C_PURPLE, 0.16, 3, 1.0))
    b.append(tx(185, 241.5, "E 产 -> P 释", 7.6, 400, "middle"))

    b.append(tx(88, 262, "KV 状态", 8.0, 600, "end", C_BLUE))
    b.append(box(174, 250, 98, 16, C_BLUE, 0.18, 3, 1.1))
    b.append(tx(223, 261, "1.125 GiB", 7.5, 600, "middle"))
    b.append(box(276, 250, 146, 16, C_GREEN, 0.18, 3, 1.1))
    b.append(tx(349, 261, "-> 1.27 GiB (1..1024)", 7.5, 600, "middle"))
    b.append(box(426, 250, 142, 16, C_AMBER, 0.18, 3, 1.1, "3 2"))
    b.append(tx(497, 261, "11.25 vs 5.36 GiB*s", 7.5, 600, "middle"))
    b.append(box(572, 250, 82, 16, C_BLUE, 0.18, 3, 1.1))
    b.append(tx(613, 261, "+1025 续算", 7.5, 600, "middle"))
    write_svg("figure-09-01.svg", 680, 284, "\n".join(b))


# ============================================================
# 2. figure-09-02.svg (680 x 244)
# ============================================================
def gen_02():
    b = [tx(340, 18, "Prefill 至 Decode 双缓冲槽位演化与 GQA vs MLA 链路负载", 11.5, 700, "middle")]
    # Left panel: 3 evolution steps
    b.append(panel(14, 28, 304, 204, "1. 源 P 与目的 D 双缓冲槽位演化", C_BLUE))
    steps = [
        (56, "t0: 启动", "源 P: 1.125G", C_BLUE, "目的 D: 1.125G", C_AMBER, "共占 2.25G", C_AMBER),
        (114, "t1: 完传", "源 P: 1.125G", C_BLUE, "目的 D: 1.125G", C_GREEN, "发完成信号", C_GREEN),
        (172, "t2: 释放", "源 P: 已释放", C_MUTED, "目的 D: 1.125G", C_GREEN, "D 接管执行", C_GREEN),
    ]
    for y, t_lbl, sl, sc, dl, dc, note, nc in steps:
        b.append(tx(24, y + 20, t_lbl, 8.0, 700, "start"))
        op_s = 0.07 if sc == C_MUTED else 0.16
        dash_s = "3 2" if sc == C_MUTED else ""
        b.append(box(76, y + 4, 86, 26, sc, op_s, 4, 1.1, dash_s))
        b.append(tx(119, y + 20, sl, 7.8, 600, "middle"))
        if t_lbl != "t2: 释放":
            b.append(f'<line x1="164" y1="{y+17}" x2="212" y2="{y+17}" stroke="{nc}" stroke-width="1.3" marker-end="url(#arr-g)"/>')
        b.append(tx(188, y + 12, note, 7.5, 600, "middle", nc))
        b.append(box(216, y + 4, 90, 26, dc, 0.16, 4, 1.1))
        b.append(tx(261, y + 20, dl, 7.8, 600, "middle"))

    # Right Top: 8K volume
    b.append(panel(330, 28, 336, 94, "2. 8K 单次搬移体积与耗时 (25 GB/s RDMA)", C_GREEN))
    b.append(tx(342, 66, "GQA (8头)", 8.0, 600, "start"))
    b.append(box(410, 52, 146, 18, C_BLUE, 0.22, 3, 1.1))
    b.append(tx(562, 64.5, "1.125 GiB (48.3 ms)", 7.8, 600, "start"))
    b.append(tx(342, 92, "紧凑 MLA", 8.0, 600, "start"))
    b.append(box(410, 78, 70, 18, C_GREEN, 0.24, 3, 1.1))
    b.append(tx(486, 90.5, "549 MiB (23.0 ms, 0.48x)", 7.8, 600, "start", C_GREEN))
    b.append(tx(342, 113, "对照: 展开 128 头 MLA = 4.77 MiB/tok (71x 紧凑格式)", 7.5, 400, "start", C_MUTED))

    # Right Bottom: 100 GbE saturation
    b.append(panel(330, 130, 336, 102, "3. 100 GbE 链路饱和对比 (上限 12.5 GB/s)", C_AMBER))
    x0, bw = 408, 175.0 / 20.0  # 20 GB/s -> 175 px
    x_ceil = x0 + 12.5 * bw
    b.append(f'<line x1="{x_ceil:.1f}" y1="152" x2="{x_ceil:.1f}" y2="218" stroke="{C_RED}" stroke-width="1.3" stroke-dasharray="3 2"/>')
    b.append(tx(x_ceil + 3, 224, "12.5 GB/s 上限", 7.5, 700, "start", C_RED))
    bars = [
        (154, "GQA 8/s", 9.7, C_BLUE, "9.7 GB/s"),
        (171, "GQA 16/s", 19.3, C_RED, "19.3 (+6.8/s 积压)"),
        (188, "MLA 8/s", 4.6, C_GREEN, "4.6 GB/s"),
        (205, "MLA 16/s", 9.2, C_GREEN, "9.2 GB/s"),
    ]
    for ry, lbl, val, col, vtxt in bars:
        b.append(tx(402, ry + 10.5, lbl, 7.8, 600, "end"))
        w = val * bw
        b.append(box(x0, ry, w, 12, col, 0.22, 2, 1.0))
        if val in (9.7, 9.2):
            b.append(tx(x0 + w / 2, ry + 9.5, vtxt, 7.5, 600, "middle", C_INK))
        else:
            b.append(tx(x0 + w + 4, ry + 9.5, vtxt, 7.5, 600, "start", col if col == C_RED else C_INK))
    write_svg("figure-09-02.svg", 680, 244, "\n".join(b))


# ============================================================
# 3. figure-09-03.svg (680 x 264)
# ============================================================
def gen_03():
    b = [tx(340, 18, "异构 8 卡集群 (4 A100 + 4 H20) 配比矩阵与负载自适应重排", 11.5, 700, "middle")]
    b.append(panel(14, 28, 316, 224, "1. 25 种整数配比稳态吞吐 (请求/s)", C_BLUE))
    mat = [
        ("H20_P=4", [2.22, 1.70, 1.13, 0.57, 0.00]),
        ("H20_P=3", [1.66, 2.83, 2.27, 1.71, 1.14]),
        ("H20_P=2", [1.11, 2.28, 3.41, 2.84, 2.28]),
        ("H20_P=1", [0.55, 1.72, 2.89, 3.98, 3.42]),
        ("H20_P=0", [0.00, 1.17, 2.34, 3.50, 4.55]),
    ]
    x0, y0, cw, ch = 76, 54, 48, 29
    for r, (rl, row) in enumerate(mat):
        b.append(tx(x0 - 6, y0 + r * ch + 18, rl, 7.8, 600, "end", C_MUTED))
        for c, v in enumerate(row):
            cx, cy = x0 + c * cw, y0 + r * ch
            if v >= 4.5:
                col, op = C_GREEN, 0.28
            elif v >= 3.4:
                col, op = C_BLUE, 0.22
            elif v >= 2.2:
                col, op = C_BLUE, 0.11
            elif v > 0:
                col, op = C_MUTED, 0.06
            else:
                col, op = C_RED, 0.08
            b.append(box(cx + 2, cy + 2, cw - 4, ch - 4, col, op, 3, 1.0 if v >= 4.5 else 0.7))
            b.append(tx(cx + cw / 2, cy + 18, f"{v:.2f}", 8.2, 700 if v >= 3.9 else 500, "middle", C_INK))
    for c in range(5):
        b.append(tx(x0 + c * cw + cw / 2, y0 + 5 * ch + 13, f"A_P={c}", 7.8, 600, "middle", C_MUTED))
    b.append(tx(172, 228, "最优 A_P=4, H20_P=0 得 4.55/s (反向仅 2.22/s)", 7.8, 600, "middle", C_GREEN))
    b.append(tx(172, 243, "对照: 全共置 3.02/s | 理想分块共置 4.17/s", 7.6, 400, "middle", C_MUTED))

    # Right: 3 scenarios with 8 chip badges
    b.append(panel(342, 28, 324, 224, "2. 负载漂移下的同 8 张卡职责重分配", C_GREEN))
    scenes = [
        (54, "场景 1: 长输出 (8192 / 1025)", "4P+4D -> 4.55/s", ["P", "P", "P", "P", "D", "D", "D", "D"]),
        (118, "场景 2: 前缀命中 6144 (仅算 2048)", "2P+6D -> 5.69/s", ["P", "P", "D", "D", "D", "D", "D", "D"]),
        (182, "场景 3: 短输出对话 (仅 129 输出)", "7P+1D -> 6.33/s", ["P", "P", "P", "P", "P", "P", "P", "D"]),
    ]
    for sy, stitle, sres, roles in scenes:
        b.append(tx(354, sy + 12, stitle, 8.0, 600, "start"))
        b.append(tx(654, sy + 12, sres, 8.0, 700, "end", C_GREEN))
        for i, role in enumerate(roles):
            chip_col = C_BLUE if role == "P" else C_GREEN
            gx = 354 + i * 36 + (14 if i >= 4 else 0)
            hw = "A100" if i < 4 else "H20"
            b.append(box(gx, sy + 18, 33, 28, chip_col, 0.16, 4, 1.1))
            b.append(tx(gx + 16.5, sy + 29, hw, 7.5, 400, "middle", C_MUTED))
            b.append(tx(gx + 16.5, sy + 41.5, role, 8.2, 700, "middle", chip_col))
    write_svg("figure-09-03.svg", 680, 264, "\n".join(b))


# ============================================================
# 4. figure-09-04.svg (680 x 268)
# ============================================================
def gen_04():
    b = [tx(340, 18, "MoE 异构协同双数据路径、批大小拐点与 NUMA 实测对比", 11.5, 700, "middle")]
    # Top Left: Path A
    b.append(panel(14, 28, 320, 84, "1. 路径 A: 搬运专家权重至 GPU", C_RED))
    b.append(box(24, 52, 92, 34, C_AMBER, 0.14, 4, 1.1))
    b.append(tx(70, 66, "主存 DDR5", 8.0, 700, "middle"))
    b.append(tx(70, 79, "36 MiB/专家", 7.5, 400, "middle", C_MUTED))
    b.append(f'<line x1="118" y1="69" x2="210" y2="69" stroke="{C_RED}" stroke-width="1.5" marker-end="url(#arr-r)"/>')
    b.append(tx(164, 63, "PCIe 25 GB/s", 7.5, 600, "middle", C_RED))
    b.append(tx(164, 81, "必搬 288 MiB", 7.5, 400, "middle", C_MUTED))
    b.append(box(214, 52, 108, 34, C_BLUE, 0.14, 4, 1.1))
    b.append(tx(268, 66, "A100 GPU", 8.0, 700, "middle"))
    b.append(tx(268, 79, "8 专家 ~12.5 ms", 7.5, 600, "middle", C_BLUE))

    # Top Right: Path B
    b.append(panel(346, 28, 320, 84, "2. 路径 B: 传激活由 CPU 算 (KTransformers)", C_GREEN))
    b.append(box(356, 52, 96, 34, C_BLUE, 0.14, 4, 1.1))
    b.append(tx(404, 66, "GPU Attn", 8.0, 700, "middle"))
    b.append(tx(404, 79, "保留 KV 状态", 7.5, 400, "middle", C_MUTED))
    b.append(f'<line x1="454" y1="62" x2="538" y2="62" stroke="{C_GREEN}" stroke-width="1.3" marker-end="url(#arr-g)"/>')
    b.append(f'<line x1="538" y1="76" x2="454" y2="76" stroke="{C_BLUE}" stroke-width="1.3" marker-end="url(#arr-b)"/>')
    b.append(tx(496, 58, "8 KiB/row", 7.5, 600, "middle", C_GREEN))
    b.append(tx(496, 87, "同槽220G/跨125G", 7.5, 400, "middle", C_MUTED))
    b.append(box(542, 52, 112, 34, C_GREEN, 0.16, 4, 1.1))
    b.append(tx(598, 66, "CPU 本地 DDR5", 8.0, 700, "middle"))
    b.append(tx(598, 79, "m=1 全程 1.46 ms", 7.5, 600, "middle", C_GREEN))

    # Bottom Left: 8-expert latency vs m (exact analytical curves!)
    # GPU: ~12.1 + 0.0028 * m (at m=128 ~12.46ms)
    # CPU AVX-512 (1.8 TFLOP/s, 220 GB/s load 1.37ms): 1.37 + 0.085 + (0.30195*m / 1.8) = 1.455 + 0.16775*m
    # Crosses 12.5? Let's check ch9 text: at m=71->72! 0.73 + 0.16775*72 = 12.81ms! Wait L253: at m=128 pure calc 21.47ms + ~0.73ms = 22.2ms -> slope 21.47/128 = 0.1677ms/tok, intercept 0.73ms -> at m=71: 0.73+11.91=12.64 vs GPU ~12.6!
    # CPU AMX (21.3 TFLOP/s): slope = 1.81/128 = 0.01414ms/tok, intercept = 1.455ms -> at m=688: 1.455 + 9.73 = 11.18 (Wait at m=128 L254 says 2.57ms -> 2.57 - 1.81 = 0.76ms, wait at m=688: 0.76 + 0.01414*688 = 10.49; text L254 exact crossing 688->689 uses higher DDR+H2D or slightly higher slope ~0.0166)
    b.append(panel(14, 120, 336, 136, "3. 8 专家累计耗时 vs 每专家输入 token 数 m", C_BLUE))
    gx0, gy0, gw, gh = 56, 230, 278, 84  # y from 0..30 ms -> 230 .. 146
    b.append(f'<line x1="{gx0}" y1="{gy0}" x2="{gx0+gw}" y2="{gy0}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(f'<line x1="{gx0}" y1="146" x2="{gx0}" y2="{gy0}" stroke="{C_INK}" stroke-width="1"/>')
    for mv in [0, 10, 20, 30]:
        yy = gy0 - mv / 30.0 * gh
        b.append(tx(gx0 - 5, yy + 3, str(mv), 7.5, 400, "end", C_MUTED))
        if mv > 0:
            b.append(f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0+gw}" y2="{yy:.1f}" stroke="{C_GRID}" stroke-width="0.6" stroke-dasharray="2 2"/>')
    b.append(tx(24, 188, "ms", 7.8, 600, "middle", C_MUTED))
    ms_vals = [1, 4, 16, 64, 256, 1024]
    for mv in ms_vals:
        xx = gx0 + math.log2(mv) / 10.0 * gw
        b.append(tx(xx, gy0 + 12, str(mv), 7.5, 400, "middle", C_MUTED))

    # Plot curves densely across log2(m) in [0..10]
    pts_gpu, pts_avx, pts_amx = [], [], []
    for k in range(41):
        u = k / 4.0
        m = 2 ** u
        xx = gx0 + u / 10.0 * gw
        tg = 12.4 + 0.0025 * m
        tavx = min(30.0, 0.76 + 0.1677 * m)
        tamx = min(30.0, 0.76 + (11.7 / 688.5) * m)
        pts_gpu.append(f"{xx:.1f},{gy0 - tg / 30.0 * gh:.1f}")
        pts_avx.append(f"{xx:.1f},{gy0 - tavx / 30.0 * gh:.1f}")
        pts_amx.append(f"{xx:.1f},{gy0 - tamx / 30.0 * gh:.1f}")
    b.append(f'<polyline fill="none" stroke="{C_RED}" stroke-width="1.8" points="{" ".join(pts_gpu)}"/>')
    b.append(f'<polyline fill="none" stroke="{C_AMBER}" stroke-width="1.8" points="{" ".join(pts_avx)}"/>')
    b.append(f'<polyline fill="none" stroke="{C_GREEN}" stroke-width="1.8" points="{" ".join(pts_amx)}"/>')
    # Mark crossings
    x_avx = gx0 + math.log2(71.5) / 10.0 * gw
    y_125 = gy0 - 12.6 / 30.0 * gh
    x_amx = gx0 + math.log2(688.5) / 10.0 * gw
    b.append(f'<circle cx="{x_avx:.1f}" cy="{y_125:.1f}" r="3" fill="{C_AMBER}"/>')
    b.append(tx(x_avx - 5, y_125 - 9, "AVX: m=71->72", 7.6, 700, "end", C_AMBER))
    b.append(f'<circle cx="{x_amx:.1f}" cy="{y_125:.1f}" r="3" fill="{C_GREEN}"/>')
    b.append(tx(x_amx - 4, y_125 - 9, "AMX: m=688->689", 7.6, 700, "end", C_GREEN))
    b.append(tx(gx0 + 6, y_125 - 6, "GPU (~12.5 ms)", 7.6, 700, "start", C_RED))

    # Bottom Right: NUMA bars at m=128 (max = 2.42 + 21.47 = 23.89 ms)
    b.append(panel(362, 120, 304, 136, "4. m=128 时 NUMA 读权重 vs 计算下界", C_AMBER))
    bx0, bs = 442, 148.0 / 24.5
    rows = [
        (150, "AVX 同槽220G", 1.37, 21.47, "算 21.47 (计算主导)"),
        (172, "AVX 跨槽125G", 2.42, 21.47, "23.89 (算主导)"),
        (202, "AMX 同槽220G", 1.37, 1.81, "读1.37+算1.81 ms"),
        (224, "AMX 跨槽125G", 2.42, 1.81, "读 2.42 (读反超!)"),
    ]
    for ry, lbl, r_t, c_t, note in rows:
        b.append(tx(436, ry + 11, lbl, 7.6, 600, "end"))
        w1, w2 = r_t * bs, c_t * bs
        b.append(segment(bx0, ry, w1, 14, C_AMBER, 0.28, 2, 1.0))
        b.append(segment(bx0 + w1, ry, w2, 14, C_BLUE, 0.22, 2, 1.0))
        b.append(tx(bx0 + w1 + w2 + 4, ry + 10.5, note, 7.5, 600 if "反超" in note else 400, "start", C_RED if "反超" in note else C_INK))
    write_svg("figure-09-04.svg", 680, 268, "\n".join(b))


# ============================================================
# 5. figure-09-05.svg (680 x 268)
# ============================================================
def gen_05():
    b = [tx(340, 18, "跨机 MoE 四步接力、双阶段交错流水与 AF vs PD 启动拐点", 11.5, 700, "middle")]
    # Top Left: 4-step All-to-All
    b.append(panel(14, 28, 336, 118, "1. 跨机层内 All-to-All 双向接力 (A0-A3 <-> B0-B3)", C_BLUE))
    for i in range(4):
        yy = 62 + i * 20
        b.append(box(24, yy, 46, 16, C_BLUE, 0.16, 3, 1.0))
        b.append(tx(47, yy + 11.0, f"A{i}", 7.8, 600, "middle"))
        b.append(box(144, yy, 68, 16, C_PURPLE, 0.16, 3, 1.0))
        b.append(tx(178, yy + 11.0, f"B{i} GEMM", 7.8, 600, "middle"))
        b.append(box(286, yy, 54, 16, C_GREEN, 0.16, 3, 1.0))
        b.append(tx(313, yy + 11.0, f"A{i} 汇合", 7.8, 600, "middle"))
    # Crossing lines for Dispatch & Combine
    for i in range(4):
        for j in (i, (i + 1) % 4):
            # Separate the two ports and bridge the return path at crossings.
            offset = 0 if i == j else (4 if i < j else -4)
            y1 = 70.0 + i * 20 + offset
            y2 = 70.0 + j * 20 - offset
            if i > j:
                for left, right, ya, yb in [(72, 142, y1, y2), (214, 284, y2, y1)]:
                    b.append(f'<line x1="{left}" y1="{ya}" x2="{right}" y2="{yb}" stroke="white" stroke-width="3.5"/>')
            b.append(f'<line x1="72" y1="{y1:.1f}" x2="142" y2="{y2:.1f}" stroke="{C_AMBER}" stroke-width="0.9" stroke-opacity="0.7" marker-end="url(#arr-o)"/>')
            b.append(f'<line x1="214" y1="{y2:.1f}" x2="284" y2="{y1:.1f}" stroke="{C_GREEN}" stroke-width="0.9" stroke-opacity="0.7" marker-end="url(#arr-g)"/>')
    b.append(tx(107, 56, "Dispatch", 7.6, 700, "middle", C_AMBER))
    b.append(tx(249, 56, "Combine", 7.6, 700, "middle", C_GREEN))

    # Bottom Left: 2-microbatch interleaved pipeline
    b.append(panel(14, 154, 336, 102, "2. 双微批交错流水 (t_A=2ms, t_F=3ms)", C_GREEN))
    px0, sc = 88, 12.2  # 20ms -> 244 px
    b.append(tx(82, 192, "串行 20ms", 7.8, 700, "end"))
    cur = 0.0
    for k in range(1, 5):
        b.append(segment(px0 + cur * sc, 178, 2 * sc, 16, C_BLUE, 0.22, 2, 1.0))
        b.append(tx(px0 + (cur + 1) * sc, 189, f"A{k}", 7.5, 600, "middle"))
        cur += 2
        b.append(segment(px0 + cur * sc, 196, 3 * sc, 16, C_PURPLE, 0.22, 2, 1.0))
        b.append(tx(px0 + (cur + 1.5) * sc, 207, f"F{k}", 7.5, 600, "middle"))
        cur += 3
    b.append(tx(82, 232, "流水 14ms", 7.8, 700, "end", C_GREEN))
    a_starts = [0, 2, 5, 8]
    f_starts = [2, 5, 8, 11]
    for k in range(4):
        b.append(segment(px0 + a_starts[k] * sc, 218, 2 * sc, 15, C_BLUE, 0.22, 2, 1.0))
        b.append(tx(px0 + (a_starts[k] + 1) * sc, 228.5, f"A{k+1}", 7.5, 600, "middle"))
        b.append(segment(px0 + f_starts[k] * sc, 235, 3 * sc, 15, C_PURPLE, 0.22, 2, 1.0))
        b.append(tx(px0 + (f_starts[k] + 1.5) * sc, 245.5, f"F{k+1}", 7.5, 600, "middle"))
    b.append(tx(px0 + 14 * sc + 6, 236, "-6 ms (-30%)", 8.0, 700, "start", C_GREEN))

    # Right: AF vs PD startup alpha crossover (0..800 us, 0..80 ms)
    b.append(panel(362, 28, 304, 228, "3. 一次 PD 整传 vs 一步 AF 72 次启动", C_AMBER))
    cx0, cy0, cw, ch = 412, 218, 232, 152  # 800us -> 232px, 80ms -> 152px
    b.append(f'<line x1="{cx0}" y1="{cy0}" x2="{cx0+cw}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(f'<line x1="{cx0}" y1="{cy0-ch}" x2="{cx0}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    for yv in [0, 20, 40, 60, 80]:
        yy = cy0 - yv / 80.0 * ch
        b.append(tx(cx0 - 5, yy + 3, str(yv), 7.5, 400, "end", C_MUTED))
        if yv > 0:
            b.append(f'<line x1="{cx0}" y1="{yy:.1f}" x2="{cx0+cw}" y2="{yy:.1f}" stroke="{C_GRID}" stroke-width="0.6" stroke-dasharray="2 2"/>')
    for xv in [0, 200, 400, 600, 800]:
        xx = cx0 + xv / 800.0 * cw
        b.append(tx(xx, cy0 + 12, str(xv), 7.5, 400, "middle", C_MUTED))
    b.append(tx(cx0 + cw / 2, cy0 + 26, "单次启动开销 alpha (us)", 7.8, 600, "middle", C_MUTED))
    b.append(tx(374, cy0 - ch / 2, "ms", 7.8, 600, "middle", C_MUTED))

    # Horizontal dashed PD baselines: 48.3 ms (GQA), 23.0 ms (MLA)
    y_gqa = cy0 - 48.3 / 80.0 * ch
    y_mla = cy0 - 23.0 / 80.0 * ch
    b.append(f'<line x1="{cx0}" y1="{y_gqa:.1f}" x2="{cx0+cw}" y2="{y_gqa:.1f}" stroke="{C_BLUE}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    b.append(tx(cx0 + 4, y_gqa - 4, "PD GQA (48.3 ms)", 7.6, 700, "start", C_BLUE))
    b.append(f'<line x1="{cx0}" y1="{y_mla:.1f}" x2="{cx0+cw}" y2="{y_mla:.1f}" stroke="{C_GREEN}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    b.append(tx(cx0 + 4, y_mla - 4, "PD MLA (23.0 ms)", 7.6, 700, "start", C_GREEN))

    # AF line: 72 * alpha_ms + 0.023
    x_800 = cx0 + cw
    y_end = cy0 - (72 * 0.8 + 0.02) / 80.0 * ch
    b.append(f'<line x1="{cx0}" y1="{cy0}" x2="{x_800}" y2="{y_end:.1f}" stroke="{C_RED}" stroke-width="2"/>')
    x_m = cx0 + 324 / 800.0 * cw
    x_g = cx0 + 680 / 800.0 * cw
    b.append(f'<circle cx="{x_m:.1f}" cy="{y_mla:.1f}" r="3" fill="{C_GREEN}"/>')
    b.append(tx(x_m + 5, y_mla + 15, "MLA: 324 us", 7.6, 700, "start", C_GREEN))
    b.append(f'<circle cx="{x_g:.1f}" cy="{y_gqa:.1f}" r="3" fill="{C_BLUE}"/>')
    b.append(tx(x_g - 5, y_gqa - 6, "GQA: 680 us", 7.6, 700, "end", C_BLUE))
    b.append(tx(cx0 + cw - 4, y_end - 4, "AF 72x (1024步=393ms)", 7.5, 600, "end", C_RED))
    write_svg("figure-09-05.svg", 680, 268, "\n".join(b))


# ============================================================
# 6. figure-09-06.svg (680 x 244)
# ============================================================
def gen_06():
    b = [tx(340, 18, "MoE 同步屏障等待与大 EP 专家并行的热点放大效应", 11.5, 700, "middle")]
    b.append(panel(14, 28, 304, 204, "1. 512 次分派 (H100 8 卡同步等待)", C_BLUE))
    b.append(tx(24, 58, "均衡: 每卡 64 次 = 4.9 us", 7.8, 700, "start", C_GREEN))
    bx0, sc = 56, 200.0 / 39.1
    for i in range(8):
        yy = 65 + i * 9
        b.append(tx(50, yy + 7, f"G{i}", 7.5, 400, "end", C_MUTED))
        b.append(box(bx0, yy, 4.9 * sc, 7, C_GREEN, 0.35, 1, 0.8))
    b.append(f'<line x1="{bx0 + 4.9*sc:.1f}" y1="63" x2="{bx0 + 4.9*sc:.1f}" y2="138" stroke="{C_GREEN}" stroke-width="1" stroke-dasharray="2 2"/>')

    b.append(tx(24, 152, "集中卡 0: 39.1 us (8x)", 7.8, 700, "start", C_RED))
    for i in range(8):
        yy = 158 + i * 9
        b.append(tx(50, yy + 7, f"G{i}", 7.5, 600 if i == 0 else 400, "end", C_RED if i == 0 else C_MUTED))
        if i == 0:
            b.append(box(bx0, yy, 200, 7, C_RED, 0.32, 1, 1.0))
            b.append(tx(bx0 + 100, yy + 21, "512 次 (39.1 us)", 7.5, 700, "middle", C_INK))
        else:
            b.append(box(bx0, yy, 3, 7, C_MUTED, 0.25, 1, 0.6))
    b.append(f'<line x1="{bx0 + 200}" y1="156" x2="{bx0 + 200}" y2="229" stroke="{C_RED}" stroke-width="1.2" stroke-dasharray="3 2"/>')
    b.append(tx(bx0 + 105, 208, "其余 7 卡同步空等屏障", 7.6, 600, "middle", C_AMBER))

    # Right: EP scale vs peak/avg (EP8..EP256)
    b.append(panel(330, 28, 336, 204, "2. 256 专家 EP 规模与卡间峰均比 (1024 tok x Top8)", C_AMBER))
    cx0, cy0, cw, ch = 376, 202, 266, 146  # y in 1.0..4.0 (span 3.0)
    b.append(f'<line x1="{cx0}" y1="{cy0}" x2="{cx0+cw}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(f'<line x1="{cx0}" y1="{cy0-ch}" x2="{cx0}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    for yv in [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0]:
        yy = cy0 - (yv - 1.0) / 3.0 * ch
        b.append(tx(cx0 - 5, yy + 3, f"{yv:.1f}x", 7.5, 400, "end", C_MUTED))
        if yv > 1.0:
            b.append(f'<line x1="{cx0}" y1="{yy:.1f}" x2="{cx0+cw}" y2="{yy:.1f}" stroke="{C_GRID}" stroke-width="0.6" stroke-dasharray="2 2"/>')
    eps = ["EP8", "EP16", "EP32", "EP64", "EP128", "EP256"]
    xs = [cx0 + i * (cw / 5.0) for i in range(6)]
    for xx, lbl in zip(xs, eps):
        b.append(tx(xx, cy0 + 13, lbl, 7.5, 600, "middle", C_MUTED))
    hot_y = [1.13, 1.23, 1.41, 1.79, 2.54, 4.00]
    rnd_y = [1.09, 1.13, 1.18, 1.26, 1.38, 1.53]
    p_hot = " ".join(f"{x:.1f},{cy0-(y-1.0)/3.0*ch:.1f}" for x, y in zip(xs, hot_y))
    p_rnd = " ".join(f"{x:.1f},{cy0-(y-1.0)/3.0*ch:.1f}" for x, y in zip(xs, rnd_y))
    b.append(f'<polyline fill="none" stroke="{C_AMBER}" stroke-width="2" points="{p_hot}"/>')
    b.append(f'<polyline fill="none" stroke="{C_BLUE}" stroke-width="1.8" points="{p_rnd}"/>')
    for x, yh, yr in zip(xs, hot_y, rnd_y):
        b.append(f'<circle cx="{x:.1f}" cy="{cy0-(yh-1.0)/3.0*ch:.1f}" r="2.5" fill="{C_AMBER}"/>')
        b.append(f'<circle cx="{x:.1f}" cy="{cy0-(yr-1.0)/3.0*ch:.1f}" r="2.5" fill="{C_BLUE}"/>')
    b.append(tx(xs[0] + 4, cy0 - 0.13 / 3 * ch - 6, "1.08x", 7.5, 600, "start", C_BLUE))
    b.append(tx(xs[2], cy0 - 0.41 / 3 * ch - 7, "1.36x", 7.5, 600, "middle", C_AMBER))
    b.append(tx(xs[4] - 4, cy0 - ch + 13, "4.00x (热点)", 7.6, 700, "end", C_AMBER))
    b.append(tx(xs[4] - 4, cy0 - 4, "1.53x (随机千批)", 7.5, 600, "end", C_BLUE))
    # EP144 line
    x144 = xs[4] + 0.18 * (xs[5] - xs[4])
    b.append(f'<line x1="{x144:.1f}" y1="{cy0-ch}" x2="{x144:.1f}" y2="{cy0}" stroke="{C_MUTED}" stroke-width="1" stroke-dasharray="3 2"/>')
    b.append(tx(x144 - 5, cy0 - 2.3 / 3.0 * ch, "EP144 (+32副本)", 7.5, 600, "end", C_MUTED))
    write_svg("figure-09-06.svg", 680, 244, "\n".join(b))


# ============================================================
# 7. figure-09-07.svg (680 x 252)
#    (Non-table-duplicate: shows geometric skew across B0..B3 + 3 stacked bottleneck shifts!)
# ============================================================
def gen_07():
    b = [tx(340, 18, "分布倾斜几何对三阶段下界的放大与专家副本复制回本曲线", 11.5, 700, "middle")]
    b.append(panel(14, 28, 314, 212, "1. 例 9-5: 倾斜分布几何与瓶颈转移", C_RED))
    # Top geometric skew across B0..B3 (total 64 MiB)
    b.append(tx(24, 58, "均衡 (16M/组):", 7.6, 600, "start", C_GREEN))
    for i in range(4):
        gx = 114 + i * 50
        b.append(box(gx, 47, 42, 16, C_GREEN, 0.20, 3, 1.0))
        b.append(tx(gx + 21, 58, f"B{i}:16M", 7.5, 600, "middle"))
    b.append(tx(24, 88, "2.5x 热点:", 7.6, 600, "start", C_RED))
    b.append(box(114, 70, 42, 34, C_RED, 0.25, 3, 1.2))
    b.append(tx(135, 84, "B0:40M", 7.5, 700, "middle", C_RED))
    b.append(tx(135, 96, "Incast", 7.5, 600, "middle", C_RED))
    for i in range(1, 4):
        gx = 114 + i * 50
        b.append(box(gx, 88, 42, 16, C_MUTED, 0.12, 3, 0.9))
        b.append(tx(gx + 21, 99, f"B{i}:8M", 7.5, 400, "middle", C_MUTED))

    # Bottom 3 key regime bars
    b.append(tx(24, 125, "三阶段下界分解 (蓝=Dispatch | 红=最忙算 | 绿=Combine):", 7.5, 600, "start", C_MUTED))
    regimes = [
        (134, "均衡 200G", 0.328, 0.156, 0.328, "0.827 ms (算 19%)"),
        (164, "2.5x 跨机", 0.839, 0.391, 0.839, "2.068 ms (网 81%)"),
        (194, "2.5x NVLink", 0.093, 0.391, 0.093, "0.577 ms (算 68%)"),
    ]
    bx0, bs = 104, 145.0 / 2.2
    for ry, lbl, d, c, m, tot in regimes:
        b.append(tx(98, ry + 13, lbl, 7.6, 600, "end"))
        wd, wc, wm = d * bs, c * bs, m * bs
        b.append(segment(bx0, ry, wd, 18, C_BLUE, 0.26, 2, 0.9))
        b.append(segment(bx0 + wd, ry, wc, 18, C_RED, 0.28, 2, 0.9))
        b.append(segment(bx0 + wd + wc, ry, wm, 18, C_GREEN, 0.26, 2, 0.9))
        b.append(tx(bx0 + wd + wc + wm + 5, ry + 12.5, tot, 7.5, 600, "start"))
    b.append(tx(171, 231, "互连消除网络瓶颈后，最忙卡计算反转为主矛盾", 7.6, 400, "middle", C_MUTED))

    # Right: Breakeven curve (Example 9-6)
    b.append(panel(340, 28, 326, 212, "2. 例 9-6: 复制 7 个热点 (252 MiB) 累计净节省", C_GREEN))
    cx0, cy0, cw, ch = 384, 214, 256, 152  # y in -6..17.5 ms (span 23.5)
    def py(val):
        return cy0 - (val - (-6.0)) / 23.5 * ch
    def px(n):
        return cx0 + n / 64.0 * cw
    b.append(f'<line x1="{cx0}" y1="{cy0}" x2="{cx0+cw}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(f'<line x1="{cx0}" y1="{cy0-ch}" x2="{cx0}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    for yv in [-5, 0, 5, 10, 15]:
        yy = py(yv)
        b.append(tx(cx0 - 5, yy + 3, str(yv), 7.5, 600 if yv == 0 else 400, "end", C_INK if yv == 0 else C_MUTED))
        dash_str = "" if yv == 0 else 'stroke-dasharray="2 2"'
        b.append(f'<line x1="{cx0}" y1="{yy:.1f}" x2="{cx0+cw}" y2="{yy:.1f}" stroke="{C_INK if yv==0 else C_GRID}" stroke-width="{1.0 if yv==0 else 0.6}" {dash_str}/>')
    for nv in [0, 16, 23, 32, 48, 64]:
        xx = px(nv)
        b.append(tx(xx, cy0 + 12, str(nv), 7.5, 400, "middle", C_MUTED))
    b.append(tx(cx0 + cw / 2, cy0 + 21, "热点持续批数 N (每批净省 0.240 ms)", 7.5, 400, "middle", C_MUTED))

    # Lines: NVLink = -0.622 + 0.24047*N; NIC = -5.32 + 0.24047*N
    b.append(f'<line x1="{px(0):.1f}" y1="{py(-0.622):.1f}" x2="{px(64):.1f}" y2="{py(14.77):.1f}" stroke="{C_GREEN}" stroke-width="2"/>')
    b.append(f'<line x1="{px(0):.1f}" y1="{py(-5.32):.1f}" x2="{px(64):.1f}" y2="{py(10.07):.1f}" stroke="{C_RED}" stroke-width="2"/>')
    b.append(f'<circle cx="{px(3):.1f}" cy="{py(-0.622+3*0.24047):.1f}" r="3" fill="{C_GREEN}"/>')
    b.append(tx(px(2), py(7.1), "NVLink 0.62ms (3批回本)", 7.5, 700, "start", C_GREEN))
    b.append(f'<circle cx="{px(23):.1f}" cy="{py(-5.32+23*0.24047):.1f}" r="3" fill="{C_RED}"/>')
    b.append(tx(px(24), py(-2.3), "NIC 5.32ms (23批回本)", 7.5, 700, "start", C_RED))
    b.append(tx(px(16), py(-4.2), "16批: -1.5ms", 7.5, 600, "start", C_RED))
    b.append(tx(px(64) - 4, py(15.6), "+14.8ms", 7.5, 700, "end", C_GREEN))
    b.append(tx(px(64) - 2, py(6.8), "+10.1ms", 7.5, 700, "end", C_RED))
    write_svg("figure-09-07.svg", 680, 252, "\n".join(b))


# ============================================================
# 8. figure-09-08.svg (680 x 256) - Complete 9.4.3 geometric redesign!
# ============================================================
def gen_08():
    b = [tx(340, 18, "Grouped GEMM 矩阵分块补齐、双微批争用与异步汇聚屏障", 11.5, 700, "middle")]
    # Left panel: Tile=32 matrix padding geometry for [32,16,8,4,2,1,1,0]
    b.append(panel(14, 28, 304, 216, "1. Tile=32 分块补齐几何 (64 行 -> 224/256 行)", C_AMBER))
    b.append(tx(166, 56, "虚线高度 = 32 行硬件分块步长 (block_M)", 7.6, 600, "middle", C_MUTED))
    counts = [32, 16, 8, 4, 2, 1, 1, 0]
    y_bot, max_h = 202, 128  # 32 rows -> 128 px (4 px per row)
    for i, c in enumerate(counts):
        ex = 28 + i * 35
        if i < 7:
            b.append(box(ex, y_bot - max_h, 28, max_h, C_AMBER, 0.14, 2, 0.9))
        else:
            b.append(box(ex, y_bot - max_h, 28, max_h, C_RED, 0.05, 2, 1.0, "3 2"))
        if c > 0:
            ah = c * 4
            b.append(box(ex, y_bot - ah, 28, ah, C_BLUE, 0.30, 2, 1.1))
        b.append(tx(ex + 14, y_bot + 12, f"E{i}:{c}", 7.5, 600, "middle"))
    b.append(tx(166, 231, "有效 64 行 | 非空补齐 224 行 (3.5x) | 全组 256 行 (4.0x)", 7.5, 600, "middle", C_AMBER))

    # Right Top: 2-microbatch DMA/SM HBM contention
    b.append(panel(330, 28, 336, 102, "2. 双微批流水理论收益 vs HBM 争用回退", C_BLUE))
    px0, sc = 400, 175.0 / 0.85
    # Serial
    b.append(tx(394, 68, "串行整批", 7.6, 600, "end"))
    s1, s2, s3 = 0.336 * sc, 0.155 * sc, 0.336 * sc
    b.append(segment(px0, 56, s1, 16, C_BLUE, 0.24, 2, 1.0))
    b.append(tx(px0 + s1 / 2, 67, "Disp", 7.5, 600, "middle"))
    b.append(segment(px0 + s1, 56, s2, 16, C_PURPLE, 0.24, 2, 1.0))
    b.append(tx(px0 + s1 + s2 / 2, 67, "G", 7.5, 600, "middle"))
    b.append(segment(px0 + s1 + s2, 56, s3, 16, C_GREEN, 0.24, 2, 1.0))
    b.append(tx(px0 + s1 + s2 + s3 / 2, 67, "Comb", 7.5, 600, "middle"))
    b.append(tx(px0 + s1 + s2 + s3 + 5, 67, "0.827 ms", 7.5, 700, "start"))
    # 2-microbatch overlap (0.168 + 0.078 + 0.168 + 0.168 = 0.581)
    b.append(tx(394, 96, "双微批流水", 7.6, 600, "end", C_GREEN))
    d2, g2, c2 = 0.168 * sc, 0.078 * sc, 0.168 * sc
    b.append(segment(px0, 80, d2, 12, C_BLUE, 0.24, 2, 0.9))
    b.append(segment(px0 + d2, 80, g2, 12, C_PURPLE, 0.24, 2, 0.9))
    b.append(segment(px0 + d2 + g2, 80, c2, 12, C_GREEN, 0.24, 2, 0.9))
    b.append(segment(px0 + d2, 95, d2, 12, C_BLUE, 0.18, 2, 0.9))
    b.append(segment(px0 + d2 + d2, 95, g2, 12, C_PURPLE, 0.18, 2, 0.9))
    b.append(segment(px0 + d2 + g2 + c2, 95, c2, 12, C_GREEN, 0.18, 2, 0.9))
    end_x = px0 + d2 + g2 + c2 + c2
    b.append(tx(end_x + 5, 102, "0.581 ms (省 0.246)", 7.5, 700, "start", C_GREEN))
    b.append(tx(498, 122, "DMA 与 SM 共用 HBM: 争用放慢 49% 即失去收益", 7.5, 400, "middle", C_RED))

    # Right Bottom: Single token slow branch barrier
    b.append(panel(330, 138, 336, 106, "3. 单 Token 双分支异步分叉与慢路径屏障", C_RED))
    ax0, asc = 398, 172.0 / 1.4  # 0..1.4 ms
    # Fast branch (0..0.5 ms) + wait (0.5..1.4 ms)
    b.append(tx(392, 174, "快分支", 7.6, 600, "end", C_GREEN))
    b.append(segment(ax0, 162, 0.5 * asc, 18, C_GREEN, 0.24, 2, 1.0))
    b.append(tx(ax0 + 0.25 * asc, 174, "0.5 ms", 7.5, 600, "middle"))
    b.append(segment(ax0 + 0.5 * asc, 162, 0.9 * asc, 18, C_AMBER, 0.10, 2, 1.0, "3 2"))
    b.append(tx(ax0 + 0.95 * asc, 174, "等待 0.90 ms", 7.5, 600, "middle", C_AMBER))
    # Slow branch (0..1.4 ms)
    b.append(tx(392, 204, "慢分支", 7.6, 600, "end", C_RED))
    b.append(segment(ax0, 192, 0.28 * asc, 18, C_BLUE, 0.22, 2, 0.9))
    b.append(segment(ax0 + 0.28 * asc, 192, 0.84 * asc, 18, C_RED, 0.24, 2, 1.0))
    b.append(tx(ax0 + 0.70 * asc, 204, "GEMM 拥堵", 7.5, 600, "middle", C_RED))
    b.append(segment(ax0 + 1.12 * asc, 192, 0.28 * asc, 18, C_GREEN, 0.22, 2, 0.9))
    # Merge barrier
    xm = ax0 + 1.4 * asc + 2
    b.append(f'<line x1="{xm:.1f}" y1="158" x2="{xm:.1f}" y2="216" stroke="{C_RED}" stroke-width="1.3" stroke-dasharray="3 2"/>')
    b.append(box(xm + 6, 174, 48, 26, C_PURPLE, 0.16, 4, 1.1))
    b.append(tx(xm + 30, 190, "合流", 7.8, 700, "middle", C_PURPLE))
    b.append(tx(498, 232, "T_t = max(L_t,e) + T_merge = 1.4 ms + T_merge", 7.5, 600, "middle", C_INK))
    write_svg("figure-09-08.svg", 680, 256, "\n".join(b))


# ============================================================
# 9. figure-09-09.svg (680 x 264)
# ============================================================
def gen_09():
    b = [tx(340, 18, "分布式 KV 目录定位、四级存储阶梯、容积律与命中饱和", 11.5, 700, "middle")]
    # Left panel: Metadata/Data decoupling + 4 tiers
    b.append(panel(14, 28, 322, 224, "1. 目录分离与 DGX A100 四级存储 (8K=1.125 GiB)", C_BLUE))
    b.append(box(24, 52, 134, 34, C_BLUE, 0.15, 4, 1.1))
    b.append(tx(91, 66, "元数据目录", 7.8, 700, "middle"))
    b.append(tx(91, 79, "Prefix/位置 -> Ptr", 7.5, 400, "middle", C_MUTED))
    b.append(f'<line x1="160" y1="69" x2="188" y2="69" stroke="{C_BLUE}" stroke-width="1.3" marker-end="url(#arr-b)"/>')
    b.append(box(190, 52, 136, 34, C_GREEN, 0.15, 4, 1.1))
    b.append(tx(258, 66, "KV 数据对象池", 7.8, 700, "middle"))
    b.append(tx(258, 79, "验版本后 RDMA 取回", 7.5, 400, "middle", C_MUTED))

    tiers = [
        (98, "HBM 显存", "<=63.6 GB (~45s)", "0 ms", 70, C_GREEN),
        (132, "主机 DRAM", "256 GiB (~195s)", "48.3 ms", 136, C_BLUE),
        (166, "远端内存池", "按集群弹性扩充", "96.6 ms", 190, C_AMBER),
        (200, "本地 SSD", "3.84 TB (~45min)", "170 ms", 240, C_RED),
    ]
    for ry, tname, tcap, tlat, tw, tc in tiers:
        b.append(box(24, ry, tw, 26, tc, 0.16, 3, 1.0))
        b.append(tx(30, ry + 11.5, tname, 7.6, 700, "start"))
        b.append(tx(30, ry + 21.5, tcap, 7.5, 400, "start", C_MUTED))
        b.append(tx(326, ry + 16, tlat, 7.8, 700, "end", tc))
    b.append(tx(175, 243, "A100 重算 856 ms (r=1.41 GB/s) | SSD 耐久 <=44.4 MB/s", 7.5, 600, "middle", C_MUTED))

    # Right Top: C >= rT log-log (T in 1..3600s, C in 1..10^4 GB)
    b.append(panel(348, 28, 318, 108, "2. 保留容积律 C >= rT (r=1.41 GB/s, 对数坐标)", C_GREEN))
    cx0, cy0, cw, ch = 388, 114, 260, 62  # log10(T) in [0..3.56], log10(C) in [0..4]
    def px_t(t): return cx0 + math.log10(t) / math.log10(3600) * cw
    def py_c(c): return cy0 - math.log10(c) / 4.0 * ch
    b.append(f'<line x1="{cx0}" y1="{cy0}" x2="{cx0+cw}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(f'<line x1="{cx0}" y1="{cy0-ch}" x2="{cx0}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    for cv, cl in [(1, "1G"), (100, "100G"), (10000, "10T")]:
        b.append(tx(cx0 - 4, py_c(cv) + 3, cl, 7.5, 400, "end", C_MUTED))
    for tv, tl in [(1, "1s"), (10, "10s"), (60, "1m"), (600, "10m"), (3600, "1h")]:
        b.append(tx(px_t(tv), cy0 + 11, tl, 7.5, 400, "middle", C_MUTED))
    # Threshold lines
    for cap, lbl, col in [(63.6, "HBM 63.6G", C_GREEN), (256, "DRAM 256G", C_BLUE), (3840, "SSD 3.84T", C_RED)]:
        yy = py_c(cap)
        b.append(f'<line x1="{cx0}" y1="{yy:.1f}" x2="{cx0+cw}" y2="{yy:.1f}" stroke="{col}" stroke-width="0.9" stroke-dasharray="3 2"/>')
        if cap == 63.6:
            b.append(tx(cx0 + 3, yy + 10, lbl, 7.5, 600, "start", col))
        else:
            b.append(tx(cx0 + (5 if cap == 3840 else 62), yy + (11 if cap == 3840 else -5), lbl, 7.5, 600, "start", col))
    b.append(f'<line x1="{px_t(1):.1f}" y1="{py_c(1.41):.1f}" x2="{px_t(3600):.1f}" y2="{py_c(1.41*3600):.1f}" stroke="{C_INK}" stroke-width="1.6"/>')
    b.append(f'<circle cx="{px_t(10):.1f}" cy="{py_c(14.1):.1f}" r="3" fill="{C_BLUE}"/>')
    b.append(tx(px_t(10) + 5, py_c(14.1) + 9, "API 14.1G", 7.5, 700, "start", C_BLUE))
    b.append(f'<circle cx="{px_t(600):.1f}" cy="{py_c(846):.1f}" r="3" fill="{C_RED}"/>')
    b.append(tx(px_t(600) + 5, py_c(63.6) + 12, "对话 846G", 7.5, 700, "start", C_RED))

    # Right Bottom: Mooncake 1h Trace LRU plateau
    b.append(panel(348, 144, 318, 108, "3. Mooncake 1h Trace LRU 命中率饱和", C_AMBER))
    mx0, my0, mw, mh = 388, 228, 260, 58  # log10(TB) in [-1.2..1.0], hit in [20%..60%]
    def px_m(tb): return mx0 + (math.log10(tb) - (-1.2)) / 2.2 * mw
    def py_h(h): return my0 - (h - 20.0) / 40.0 * mh
    b.append(f'<line x1="{mx0}" y1="{my0}" x2="{mx0+mw}" y2="{my0}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(f'<line x1="{mx0}" y1="{my0-mh}" x2="{mx0}" y2="{my0}" stroke="{C_INK}" stroke-width="1"/>')
    for hv in [20, 40, 60]:
        b.append(tx(mx0 - 4, py_h(hv) + 3, f"{hv}%", 7.5, 400, "end", C_MUTED))
    for tb, tl in [(0.1, "0.1T"), (1.0, "1T"), (3.77, "3.77T(5万块)"), (10.0, "10T")]:
        b.append(tx(px_m(tb), my0 + 11, tl, 7.5, 400, "middle", C_MUTED))
    b.append(f'<line x1="{mx0}" y1="{py_h(51):.1f}" x2="{mx0+mw}" y2="{py_h(51):.1f}" stroke="{C_AMBER}" stroke-width="1" stroke-dasharray="3 2"/>')
    b.append(tx(mx0 + mw - 2, py_h(51) - 4, "极限饱和 51%", 7.5, 700, "end", C_AMBER))
    curve = [(0.1, 30), (0.5, 41), (1.5, 46.5), (3.77, 50), (8.5, 51)]
    b.append(f'<polyline fill="none" stroke="{C_BLUE}" stroke-width="2" points="{" ".join(f"{px_m(x):.1f},{py_h(y):.1f}" for x,y in curve)}"/>')
    write_svg("figure-09-09.svg", 680, 264, "\n".join(b))


# ============================================================
# 10. figure-09-10.svg (680 x 264)
# ============================================================
def gen_10():
    b = [tx(340, 18, "CachedAttention 逐层预加载掩盖、队列换出与微页边界", 11.5, 700, "middle")]
    # Left panel: 3 timeline strategies (-20ms..85ms)
    b.append(panel(14, 28, 316, 224, "1. 读 1.125 GiB + 算 256 新词三案时间线", C_BLUE))
    tx0, sc = 122, 180.0 / 105.0  # -20..85 -> 105ms; t=0 at tx0 + 20*sc
    t_zero = tx0 + 20 * sc
    b.append(f'<line x1="{t_zero:.1f}" y1="54" x2="{t_zero:.1f}" y2="216" stroke="{C_INK}" stroke-width="1" stroke-dasharray="2 2"/>')
    for tv in [-20, 0, 20, 40, 60, 80]:
        xx = t_zero + tv * sc
        b.append(tx(xx, 229, f"{tv}", 7.5, 400, "middle", C_MUTED))
    b.append(tx(tx0 + 91, 242, "时间 (ms, 0 为开始计算)", 7.5, 400, "middle", C_MUTED))

    # A. Serial
    b.append(tx(82, 74, "A. 串行", 7.8, 700, "end"))
    b.append(segment(t_zero, 58, 48.3 * sc, 20, C_AMBER, 0.24, 2, 1.0))
    b.append(tx(t_zero + 24 * sc, 71, "读 48.3", 7.5, 600, "middle"))
    b.append(segment(t_zero + 48.3 * sc, 58, 30.9 * sc, 20, C_BLUE, 0.24, 2, 1.0))
    b.append(tx(t_zero + 63.7 * sc, 71, "算 30.9", 7.5, 600, "middle"))
    b.append(tx(t_zero + 79.2 * sc + 3, 71, "79.2", 7.5, 700, "start", C_RED))

    # B. Layerwise overlap (read lags compute)
    b.append(tx(82, 130, "B. 逐层预读", 7.8, 700, "end"))
    b.append(segment(t_zero, 110, 49.2 * sc, 13, C_AMBER, 0.20, 2, 0.9))
    b.append(segment(t_zero + 1.3 * sc, 126, 47.9 * sc, 13, C_BLUE, 0.20, 2, 0.9))
    b.append(tx(t_zero + 49.2 * sc + 4, 129, "49.2 (读拖慢)", 7.5, 700, "start", C_AMBER))

    # C. 14-layer prebuffer (-17.4ms..0 + 30.9ms overlap)
    b.append(tx(82, 184, "C. 14层缓冲", 7.8, 700, "end", C_GREEN))
    b.append(segment(t_zero - 17.4 * sc, 166, 17.4 * sc, 13, C_AMBER, 0.28, 2, 1.0))
    b.append(tx(t_zero - 8.7 * sc, 161, "前14层", 7.5, 600, "middle", C_AMBER))
    b.append(segment(t_zero, 166, 29.5 * sc, 13, C_AMBER, 0.18, 2, 0.9))
    b.append(segment(t_zero, 182, 30.9 * sc, 14, C_GREEN, 0.28, 2, 1.1))
    b.append(tx(t_zero + 30.9 * sc + 4, 192, "30.9 (完全掩盖)", 7.5, 700, "start", C_GREEN))

    # Right Top: Queue-guided eviction
    b.append(panel(342, 28, 324, 96, "2. 按等待队列名次预取 (DRAM) 与换出 (SSD)", C_GREEN))
    for i in range(6):
        qx = 356 + i * 51
        qcol = C_GREEN if i < 3 else C_MUTED
        b.append(box(qx, 52, 42, 18, qcol, 0.18, 3, 1.0))
        b.append(tx(qx + 21, 64, f"J{i+1}", 7.8, 700 if i < 3 else 400, "middle"))
    b.append(tx(356, 86, "DRAM: [J2] [J4] [预取 <- J3]  |  命中 99.6%", 7.6, 600, "start", C_GREEN))
    b.append(tx(356, 108, "SSD:  [J5] [J8] [J3 -> 读出] [J6 换出目标]", 7.6, 600, "start", C_AMBER))

    # Right Bottom: 64-page boundary grid (16 cols x 4 rows)
    b.append(panel(342, 132, 324, 120, "3. 页边界截断: 读入 64 页, 连续复用 63 页", C_AMBER))
    gx0, gy0, cw, ch = 354, 158, 18.8, 17.5
    for idx in range(64):
        r, c = divmod(idx, 16)
        px, py = gx0 + c * cw, gy0 + r * ch
        col = C_AMBER if idx == 63 else C_GREEN
        op = 0.28 if idx == 63 else 0.16
        dash = "2 1" if idx == 63 else ""
        b.append(box(px, py, 15.5, 14.0, col, op, 2, 0.8, dash))
        b.append(tx(px + 8.25, py + 10.0, str(idx + 1), 7.5, 700 if idx == 63 else 400, "middle", C_RED if idx == 63 else C_INK))
    b.append(tx(504, 243, "绿: 页1..63 复用 (1008 tok) | 橙: 页64 重算 (16 tok)", 7.5, 600, "middle", C_MUTED))
    write_svg("figure-09-10.svg", 680, 264, "\n".join(b))


# ============================================================
# 11. figure-09-11.svg (680 x 256)
# ============================================================
def gen_11():
    b = [tx(340, 18, "缓存亲和与排队决策、目录失准 p99 跳变及跨实例迁移阈值", 11.5, 700, "middle")]
    # Left panel: Example 9-7 bars (0..920ms)
    b.append(panel(14, 28, 316, 216, "1. 例 9-7: A (排 250ms) vs B (排 20ms)", C_BLUE))
    bx0, bs = 86, 200.0 / 950.0
    rows = [
        (68, "A: 本地HBM", [(250, C_MUTED), (30.9, C_GREEN)], "281 ms"),
        (106, "B: 重算8448", [(20, C_MUTED), (887, C_RED)], "907"),
        (144, "B: 50GbE", [(20, C_MUTED), (10, C_PURPLE), (193.3, C_AMBER), (48.3, C_BLUE), (30.9, C_GREEN)], "282 (略慢)"),
        (182, "B: 200GbE", [(20, C_MUTED), (10, C_PURPLE), (48.3, C_AMBER), (48.3, C_BLUE), (30.9, C_GREEN)], "137 ms (胜出)"),
    ]
    for ry, lbl, segs, tot in rows:
        b.append(tx(80, ry + 13, lbl, 7.6, 600, "end"))
        cur = bx0
        for dur, sc in segs:
            w = dur * bs
            b.append(segment(cur, ry, w, 17, sc, 0.28, 2, 0.8))
            cur += w
        b.append(tx(cur + 4, ry + 12, tot, 7.5, 700 if "137" in tot else 600, "start", C_GREEN if "137" in tot else C_INK))
    b.append(tx(172, 224, "灰=排队 | 橙=远网 | 蓝=PCIe | 绿=算30.9ms (阈值 6.30 GB/s)", 7.5, 400, "middle", C_MUTED))

    # Right Top: Directory p vs E[T] & p99
    b.append(panel(342, 28, 324, 106, "2. 目录一致率 p vs 均值 E[T] 与 p99 (Q=80ms)", C_RED))
    cx0, cy0, cw, ch = 384, 114, 260, 62  # p in 0..1, T in 0..1000
    def px_p(p): return cx0 + p * cw
    def py_t(t): return cy0 - t / 1000.0 * ch
    b.append(f'<line x1="{cx0}" y1="{cy0}" x2="{cx0+cw}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(f'<line x1="{cx0}" y1="{cy0-ch}" x2="{cx0}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    for tv in [0, 220, 500, 1000]:
        b.append(tx(cx0 - 4, py_t(tv) + 3, str(tv), 7.5, 600 if tv == 220 else 400, "end", C_AMBER if tv == 220 else C_MUTED))
    b.append(f'<line x1="{cx0}" y1="{py_t(220):.1f}" x2="{cx0+cw}" y2="{py_t(220):.1f}" stroke="{C_AMBER}" stroke-width="1" stroke-dasharray="3 2"/>')
    for pv in [0.0, 0.5, 0.9, 1.0]:
        b.append(tx(px_p(pv), cy0 + 11, f"{pv:.1f}", 7.5, 400, "middle", C_MUTED))
    b.append(f'<line x1="{px_p(0):.1f}" y1="{py_t(967.2):.1f}" x2="{px_p(1):.1f}" y2="{py_t(110.9):.1f}" stroke="{C_BLUE}" stroke-width="1.6"/>')
    p99_pts = f"{px_p(0):.1f},{py_t(967.2):.1f} {px_p(0.99):.1f},{py_t(967.2):.1f} {px_p(0.99):.1f},{py_t(110.9):.1f} {px_p(1):.1f},{py_t(110.9):.1f}"
    b.append(f'<polyline fill="none" stroke="{C_RED}" stroke-width="1.8" points="{p99_pts}"/>')
    b.append(tx(px_p(0.86), py_t(967.2) + 13, "p=0.90 仍 p99=967ms", 7.5, 700, "end", C_RED))
    b.append(tx(px_p(0.49), py_t(320), "E[T]=196.5", 7.5, 600, "end", C_BLUE))
    b.append(tx(px_p(0.95), py_t(545), "p>=0.99", 7.5, 700, "end", C_GREEN))

    # Right Bottom: DeepSeek V4.1 migration threshold 12.666ms
    b.append(panel(342, 142, 324, 102, "3. DeepSeek V4.1 迁移翻转阈值 (12.666 ms)", C_AMBER))
    mx0, msc = 414, 175.0 / 21.0
    b.append(tx(408, 176, "A: 排队 10ms", 7.6, 600, "end"))
    b.append(segment(mx0, 164, 10 * msc, 16, C_GREEN, 0.24, 2, 1.0))
    b.append(tx(mx0 + 10 * msc + 5, 175, "10 ms (留原处)", 7.5, 600, "start", C_GREEN))

    b.append(tx(408, 200, "B: 搬+恢复", 7.6, 600, "end"))
    b.append(segment(mx0, 188, 4.666 * msc, 16, C_BLUE, 0.24, 2, 1.0))
    b.append(segment(mx0 + 4.666 * msc, 188, 8.0 * msc, 16, C_AMBER, 0.24, 2, 1.0))
    b.append(tx(mx0 + 2.3 * msc, 199, "4.7", 7.5, 600, "middle"))
    b.append(tx(mx0 + 8.6 * msc, 199, "SWA 8.0", 7.5, 600, "middle"))
    b.append(tx(mx0 + 12.666 * msc + 5, 199, "12.666 ms 门槛", 7.5, 700, "start", C_AMBER))

    b.append(tx(408, 224, "A: 排队 20ms", 7.6, 600, "end"))
    b.append(segment(mx0, 212, 20 * msc, 16, C_RED, 0.24, 2, 1.0))
    b.append(tx(mx0 + 10 * msc, 223, "20 ms -> 启动迁移", 7.5, 700, "middle", C_RED))
    write_svg("figure-09-11.svg", 680, 256, "\n".join(b))


# ============================================================
# 12. figure-09-12.svg (680 x 256)
# ============================================================
def gen_12():
    b = [tx(340, 18, "冷启动 10 秒积压排空、在线状态追赶与并行重构瓶颈", 11.5, 700, "middle")]
    # Left panel: Drain curves (0..80s, backlog 0..60)
    b.append(panel(14, 28, 316, 216, "1. 到达 3.5/s 下冷启动排空 (60s 底线)", C_BLUE))
    cx0, cy0, cw, ch = 56, 214, 252, 152  # x in 0..80s, y in 0..60
    def px_s(s): return cx0 + s / 80.0 * cw
    def py_b(n): return cy0 - n / 60.0 * ch
    b.append(f'<line x1="{cx0}" y1="{cy0}" x2="{cx0+cw}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(f'<line x1="{cx0}" y1="{cy0-ch}" x2="{cx0}" y2="{cy0}" stroke="{C_INK}" stroke-width="1"/>')
    for nv in [0, 20, 40, 60]:
        b.append(tx(cx0 - 4, py_b(nv) + 3, str(nv), 7.5, 400, "end", C_MUTED))
    for sv in [0, 20, 40, 60, 80]:
        b.append(tx(px_s(sv), cy0 + 12, f"{sv}s", 7.5, 400, "middle", C_MUTED))
    b.append(f'<line x1="{px_s(60):.1f}" y1="{cy0-ch}" x2="{px_s(60):.1f}" y2="{cy0}" stroke="{C_RED}" stroke-width="1.2" stroke-dasharray="3 2"/>')
    b.append(tx(px_s(60) + 3, py_b(46), "60s 底线", 7.5, 700, "start", C_RED))
    # Warm-up 0..10s -> 35
    b.append(f'<line x1="{px_s(0):.1f}" y1="{py_b(0):.1f}" x2="{px_s(10):.1f}" y2="{py_b(35):.1f}" stroke="{C_INK}" stroke-width="1.8"/>')
    b.append(f'<circle cx="{px_s(10):.1f}" cy="{py_b(35):.1f}" r="3" fill="{C_INK}"/>')
    b.append(tx(px_s(10), py_b(35) - 8, "35 (10s)", 7.5, 600, "middle"))
    # Co-located 3.02/s -> 59 at 60s
    b.append(f'<line x1="{px_s(10):.1f}" y1="{py_b(35):.1f}" x2="{px_s(60):.1f}" y2="{py_b(59):.1f}" stroke="{C_RED}" stroke-width="1.8"/>')
    b.append(tx(px_s(60) + 3, py_b(59) + 5, "共置 3.02/s", 7.5, 600, "start", C_RED))
    # Chunked 4.17/s -> 0 at 62.2s
    b.append(f'<line x1="{px_s(10):.1f}" y1="{py_b(35):.1f}" x2="{px_s(62.2):.1f}" y2="{py_b(0):.1f}" stroke="{C_AMBER}" stroke-width="1.8"/>')
    b.append(tx(px_s(62.2) + 3, py_b(5), "分块 63s", 7.5, 600, "start", C_AMBER))
    # PD 4.55/s -> 0 at 43.3s
    b.append(f'<line x1="{px_s(10):.1f}" y1="{py_b(35):.1f}" x2="{px_s(43.3):.1f}" y2="{py_b(0):.1f}" stroke="{C_GREEN}" stroke-width="2.0"/>')
    b.append(tx(px_s(26), py_b(8), "PD 43.3s", 7.6, 700, "end", C_GREEN))

    # Right Top: Live catchup
    b.append(panel(342, 28, 324, 104, "2. H20 在线追赶 (存量 41.1 GB, +0.172 GB/s)", C_GREEN))
    mx0, my0, mw, mh = 384, 110, 260, 56  # x 0..8s, y 0..46 GB
    def px_m(s): return mx0 + s / 8.0 * mw
    def py_g(g): return my0 - g / 46.0 * mh
    b.append(f'<line x1="{mx0}" y1="{my0}" x2="{mx0+mw}" y2="{my0}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(f'<line x1="{mx0}" y1="{my0-mh}" x2="{mx0}" y2="{my0}" stroke="{C_INK}" stroke-width="1"/>')
    for gv in [0, 20, 40]:
        b.append(tx(mx0 - 4, py_g(gv) + 3, str(gv), 7.5, 400, "end", C_MUTED))
    for sv in [0, 2, 4, 6, 8]:
        b.append(tx(px_m(sv), my0 + 11, f"{sv}s", 7.5, 400, "middle", C_MUTED))
    b.append(f'<line x1="{px_m(0):.1f}" y1="{py_g(41.1):.1f}" x2="{px_m(8):.1f}" y2="{py_g(42.5):.1f}" stroke="{C_MUTED}" stroke-width="1" stroke-dasharray="3 2"/>')
    b.append(tx(px_m(8) - 2, py_g(42.5) - 5, "源增长 +0.172 GB/s", 7.5, 400, "end", C_MUTED))
    b.append(f'<line x1="{px_m(0):.1f}" y1="{py_g(41.1):.1f}" x2="{px_m(1.65):.1f}" y2="{py_g(0):.1f}" stroke="{C_GREEN}" stroke-width="1.8"/>')
    b.append(tx(px_m(1.7), py_g(15), "25 GB/s: 1.65s", 7.5, 700, "start", C_GREEN))
    b.append(f'<line x1="{px_m(0):.1f}" y1="{py_g(41.1):.1f}" x2="{px_m(6.76):.1f}" y2="{py_g(0):.1f}" stroke="{C_AMBER}" stroke-width="1.8"/>')
    b.append(tx(px_m(5.6), py_g(18), "50 GbE: 6.76s", 7.5, 700, "start", C_AMBER))

    # Right Bottom: TP4 -> TP8 9s fixed software init
    b.append(panel(342, 140, 324, 104, "3. TP4 -> TP8 重排耗时: 传输 vs 9 s 软件初始化", C_RED))
    rx0, rsc = 406, 200.0 / 12.0
    reconf = [
        (164, "50 GbE", 2.6, 9.0, "11.6s"),
        (188, "200 GbE", 0.7, 9.0, "9.7s"),
        (212, "NVLink", 0.02, 9.0, "9.0s"),
    ]
    for ry, lbl, tr, sw, tot in reconf:
        b.append(tx(400, ry + 12, lbl, 7.6, 600, "end"))
        w1, w2 = max(1.5, tr * rsc), sw * rsc
        b.append(segment(rx0, ry, w1, 16, C_BLUE, 0.28, 2, 0.9))
        b.append(segment(rx0 + w1, ry, w2, 16, C_RED, 0.22, 2, 1.0))
        b.append(tx(rx0 + w1 + w2 / 2, ry + 11.5, "建组与图捕获 9.0s", 7.5, 600, "middle", C_RED))
        b.append(tx(rx0 + w1 + w2 + 5, ry + 11.5, tot, 7.6, 700, "start"))
    write_svg("figure-09-12.svg", 680, 256, "\n".join(b))


# ============================================================
# 13. figure-09-13.svg (680 x 236)
# ============================================================
def gen_13():
    b = [tx(340, 18, "实例故障恢复: Token 预写日志 (WAL) 序列与检查点补算边界", 11.5, 700, "middle")]
    # Top panel: WAL + Path A + Path B
    b.append(panel(14, 28, 652, 104, "1. 故障时刻状态与两类无重采样恢复序列", C_BLUE))
    # Columns: label [24..116], col1 [120..326], col2 [332..546], col3 [552..656]
    b.append(tx(112, 63, "Token WAL", 7.8, 700, "end"))
    b.append(box(120, 49, 206, 20, C_BLUE, 0.16, 3, 1.0))
    b.append(tx(223, 62.5, "输入 1..8192", 7.6, 600, "middle"))
    b.append(box(332, 49, 214, 20, C_GREEN, 0.16, 3, 1.0))
    b.append(tx(439, 62.5, "已发输出 1..1024", 7.6, 600, "middle"))
    b.append(box(552, 49, 102, 20, C_AMBER, 0.22, 3, 1.0))
    b.append(tx(603, 62.5, "末词 1025", 7.6, 700, "middle"))

    b.append(tx(112, 89, "路径 A (8K)", 7.8, 700, "end", C_AMBER))
    b.append(box(120, 75, 206, 20, C_BLUE, 0.14, 3, 1.0))
    b.append(tx(223, 88.5, "读回 8192 KV", 7.6, 600, "middle"))
    b.append(box(332, 75, 214, 20, C_AMBER, 0.20, 3, 1.0, "3 2"))
    b.append(tx(439, 88.5, "Prefill 补算 1024 tok (零重采样)", 7.6, 600, "middle", C_AMBER))
    b.append(box(552, 75, 102, 20, C_GREEN, 0.20, 3, 1.0))
    b.append(tx(603, 88.5, "送入 1025 ->", 7.6, 700, "middle", C_GREEN))

    b.append(tx(112, 115, "路径 B (9K)", 7.8, 700, "end", C_GREEN))
    b.append(box(120, 101, 426, 20, C_GREEN, 0.22, 3, 1.1))
    b.append(tx(333, 114.5, "直接恢复完整 9216 KV (免重算 1..1024)", 7.6, 700, "middle", C_GREEN))
    b.append(box(552, 101, 102, 20, C_GREEN, 0.20, 3, 1.0))
    b.append(tx(603, 114.5, "送入 1025 ->", 7.6, 700, "middle", C_GREEN))

    # Bottom-Left: Sync TP / EP fault radius
    b.append(panel(14, 140, 320, 84, "2A. 同步并行组 (TP / 大 EP) 单卡故障范围", C_RED))
    for i in range(8):
        gx = 24 + i * 38
        if i == 2:
            b.append(box(gx, 166, 32, 26, C_RED, 0.30, 3, 1.2))
            b.append(tx(gx + 16, 182.5, "X", 8.5, 700, "middle", C_RED))
        else:
            b.append(box(gx, 166, 32, 26, C_AMBER, 0.16, 3, 1.0))
            b.append(tx(gx + 16, 182.5, f"停{i}", 7.6, 600, "middle", C_AMBER))
    b.append(tx(174, 211, "集体同步阻塞 -> 全组停摆", 7.8, 700, "middle", C_RED))

    # Bottom-Right: Independent replica fault radius
    b.append(panel(346, 140, 320, 84, "2B. 多独立副本单卡故障范围", C_GREEN))
    for i in range(8):
        gx = 356 + i * 38
        if i == 2:
            b.append(box(gx, 166, 32, 26, C_RED, 0.30, 3, 1.2))
            b.append(tx(gx + 16, 182.5, "X", 8.5, 700, "middle", C_RED))
        else:
            b.append(box(gx, 166, 32, 26, C_GREEN, 0.18, 3, 1.0))
            b.append(tx(gx + 16, 182.5, f"活{i}", 7.6, 600, "middle", C_GREEN))
    b.append(tx(506, 211, "局部摘除 -> 其余副本持续服务", 7.8, 700, "middle", C_GREEN))
    write_svg("figure-09-13.svg", 680, 236, "\n".join(b))


if __name__ == "__main__":
    for fn in [gen_01, gen_02, gen_03, gen_04, gen_05, gen_06, gen_07, gen_08, gen_09, gen_10, gen_11, gen_12, gen_13]:
        fn()
    print("Generated 13 Chapter 9 SVGs.")

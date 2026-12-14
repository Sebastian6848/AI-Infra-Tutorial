import html
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "Chapters" / "figures" / "chapter-10"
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
<pattern id="hatch-b" width="6" height="6" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="6" stroke="#4385d2" stroke-width="1.4" stroke-opacity="0.45"/></pattern>
<pattern id="hatch-o" width="6" height="6" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="6" stroke="#dd963d" stroke-width="1.4" stroke-opacity="0.45"/></pattern>
<pattern id="hatch-p" width="6" height="6" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="6" stroke="#9174c4" stroke-width="1.4" stroke-opacity="0.45"/></pattern>
<pattern id="hatch-r" width="6" height="6" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="6" stroke="#d1495b" stroke-width="1.4" stroke-opacity="0.45"/></pattern>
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
        f'<text x="{x + w/2:.1f}" y="{y + 16}" font-size="9.2" font-weight="700" text-anchor="middle" fill="{accent}">{E(title)}</text>\n'
    )


def tx(x, y, s, size=8.0, weight=400, anchor="start", fill=C_INK):
    w_attr = f' font-weight="{weight}"' if weight != 400 else ""
    a_attr = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}"{w_attr}{a_attr} fill="{fill}">{E(s)}</text>'


def box(x, y, w, h, color, op=0.14, rx=4, sw=1.1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{color}" fill-opacity="{op}" stroke="{color}" stroke-width="{sw}"{d}/>'


def segment(x, y, w, h, *style):
    inset = min(1.0, w / 5)
    return box(x + inset, y, max(1.0, w - 2 * inset), h, *style)


def line(x1, y1, x2, y2, color=C_INK, sw=1.3, dash="", marker_end="", op=1.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker_end})"' if marker_end else ""
    o = f' stroke-opacity="{op}"' if op < 1.0 else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{sw}"{d}{m}{o}/>'


def halo_tx(x, y, s, size=8.0, weight=400, anchor="middle", fill=C_INK):
    tw = max(24, len(str(s)) * size * 0.68)
    hx = x - tw / 2 if anchor == "middle" else (x - tw if anchor == "end" else x)
    return (
        f'<rect x="{hx - 2:.1f}" y="{y - size:.1f}" width="{tw + 4:.1f}" height="{size + 3:.1f}" rx="2" fill="#ffffff" fill-opacity="0.88"/>\n'
        + tx(x, y, s, size, weight, anchor, fill)
    )


# ============================================================
# 1. figure-10-01.svg: 训练迭代数据流与 Qwen3-8B 状态容量构成 (680 x 250)
# ============================================================
def gen_01():
    b = [tx(340, 18, "单步训练数据流与常驻状态容量构成 (Qwen3-8B)", 11.5, 700, "middle")]
    # Left: iteration loop
    b.append(panel(14, 30, 326, 206, "一次迭代：张量产生与使用依赖", C_BLUE))
    # Top row: Input -> Forward -> Loss
    b.append(box(28, 56, 62, 28, C_MUTED, 0.12))
    b.append(tx(59, 73, "输入样本", 8.5, 600, "middle"))
    b.append(box(134, 56, 86, 28, C_BLUE, 0.16))
    b.append(tx(177, 73, "前向传播 (BF16)", 8.5, 600, "middle"))
    b.append(box(264, 56, 60, 28, C_AMBER, 0.16))
    b.append(tx(294, 73, "损失 L", 8.5, 600, "middle"))
    b.append(line(90, 70, 134, 70, C_INK, 1.4, "", "arr-k"))
    b.append(line(220, 70, 264, 70, C_INK, 1.4, "", "arr-k"))

    # Middle: Activation retention & Backward
    b.append(box(134, 114, 86, 28, C_PURPLE, 0.16))
    b.append(tx(177, 131, "反向传播 dX, dW", 8.5, 600, "middle"))
    b.append(line(294, 84, 294, 128, C_INK, 1.3))
    b.append(line(294, 128, 220, 128, C_INK, 1.3, "", "arr-k"))
    b.append(line(177, 84, 177, 114, C_AMBER, 1.4, "3 2", "arr-o"))
    b.append(halo_tx(177, 102, "保留前向激活", 7.8, 600, "middle", C_AMBER))

    # Bottom row: Gradient -> Adam -> New Weight
    b.append(box(28, 174, 76, 30, C_GREEN, 0.16))
    b.append(tx(66, 192, "BF16 梯度", 8.5, 600, "middle"))
    b.append(box(134, 174, 96, 30, C_RED, 0.15))
    b.append(tx(182, 187, "Adam 更新", 8.5, 600, "middle"))
    b.append(tx(182, 198, "读主权重 + m, v", 7.5, 400, "middle", C_RED))
    b.append(box(258, 174, 68, 30, C_BLUE, 0.18))
    b.append(tx(292, 187, "新权重", 8.5, 600, "middle"))
    b.append(tx(292, 198, "转回 BF16", 7.5, 400, "middle", C_BLUE))

    b.append(line(134, 128, 66, 128, C_GREEN, 1.3))
    b.append(line(66, 128, 66, 174, C_GREEN, 1.3, "", "arr-g"))
    b.append(line(104, 189, 134, 189, C_INK, 1.4, "", "arr-k"))
    b.append(line(230, 189, 258, 189, C_INK, 1.4, "", "arr-k"))
    # Feedback arrow from new weight to forward
    b.append(line(326, 189, 333, 189, C_BLUE, 1.2, "3 2"))
    b.append(line(333, 189, 333, 44, C_BLUE, 1.2, "3 2"))
    b.append(line(333, 44, 177, 44, C_BLUE, 1.2, "3 2"))
    b.append(line(177, 44, 177, 56, C_BLUE, 1.2, "3 2", "arr-b"))

    # Right: Stacked bar comparison (Inference vs Training 131.1 GB)
    b.append(panel(354, 30, 312, 206, "Qwen3-8B (N = 8.19B) 常驻容量对比", C_MUTED))
    # Axis
    ax_x0, ax_x1, ax_y = 372, 646, 180
    # Scale: 0..155 GB -> width 274
    def sx(gb):
        return ax_x0 + (gb / 155.0) * (ax_x1 - ax_x0)

    b.append(line(ax_x0, ax_y, ax_x1, ax_y, C_INK, 1.2))
    for g in [0, 30, 60, 90, 120, 150]:
        gx = sx(g)
        b.append(line(gx, 68, gx, ax_y, C_GRID, 0.7))
        b.append(tx(gx, ax_y + 12, str(g), 7.8, 400, "middle", C_MUTED))
    b.append(tx((ax_x0 + ax_x1) / 2, ax_y + 24, "容量 (GB)", 8.2, 600, "middle"))

    # Bar 1: Inference Weight = 16.4 GB
    b.append(tx(ax_x0, 74, "推理权重 (2B/参数)", 8.3, 600))
    b.append(box(ax_x0, 80, sx(16.4) - ax_x0, 26, C_BLUE, 0.25))
    b.append(tx(sx(16.4) + 5, 97, "16.4 GB", 8.2, 600, "start", C_BLUE))

    # Bar 2: Training States = 131.1 GB (16.4 + 16.4 + 32.8 + 32.8 + 32.8)
    b.append(tx(ax_x0, 128, "混合精度 Adam 常驻训练状态 (16B/参数 = 8x)", 8.3, 600))
    segs = [
        (0, 16.4, C_BLUE, "权重 16.4"),
        (16.4, 32.8, C_GREEN, "梯度 16.4"),
        (32.8, 65.5, C_AMBER, "FP32 主权重 32.8"),
        (65.5, 98.3, C_PURPLE, "一阶矩 m 32.8"),
        (98.3, 131.1, C_RED, "二阶矩 v 32.8"),
    ]
    for s0, s1, col, lbl in segs:
        x0, x1 = sx(s0), sx(s1)
        b.append(box(x0, 136, x1 - x0, 30, col, 0.22))
        if x1 - x0 > 42:
            b.append(tx((x0 + x1) / 2, 154, lbl, 7.6, 600, "middle", col))
    b.append(tx(sx(16.4), 178, "16.4", 7.5, 400, "middle", C_BLUE))
    b.append(tx(sx(32.8), 178, "32.8", 7.5, 400, "middle", C_GREEN))
    b.append(tx(sx(131.1) + 4, 154, "131.1", 8.0, 700, "start", C_RED))

    # Legend for tiny first two bars
    b.append(box(372, 214, 10, 10, C_BLUE, 0.25))
    b.append(tx(386, 222, "权重 16.4 GB", 7.6))
    b.append(box(470, 214, 10, 10, C_GREEN, 0.25))
    b.append(tx(484, 222, "梯度 16.4 GB", 7.6))
    write_svg("figure-10-01.svg", 680, 250, "\n".join(b))


# ============================================================
# 2. figure-10-02.svg: 40% MFU 下四档加速卡所需卡数 (680 x 230)
# ============================================================
def gen_02():
    b = [tx(340, 18, "100B token (30 天预算, 40% MFU)：计算需求卡数 vs 显存下限", 11.5, 700, "middle")]
    b.append(panel(14, 30, 652, 186, "计算受限区间：所需卡数由算力吞吐而非显存容量决定", C_MUTED))

    ax_l, ax_r, ax_b, ax_t = 76, 636, 178, 62
    max_y = 40
    def sy(v):
        return ax_b - (v / max_y) * (ax_b - ax_t)

    b.append(line(ax_l, ax_b, ax_r, ax_b, C_INK, 1.2))
    b.append(line(ax_l, ax_t, ax_l, ax_b, C_INK, 1.2))
    for yv in [0, 10, 20, 30, 40]:
        yy = sy(yv)
        b.append(line(ax_l, yy, ax_r, yy, C_GRID, 0.7))
        b.append(tx(ax_l - 6, yy + 3, str(yv), 8.0, 400, "end", C_MUTED))
    b.append(tx(30, 120, "卡数", 8.5, 600, "middle"))

    cards = [
        ("RTX 4090 (24GB)", 31, 6),
        ("A100 SXM (80GB)", 17, 2),
        ("H100 SXM (80GB)", 6, 2),
        ("B200 (192GB)", 3, 1),
    ]
    xs = [150, 285, 420, 555]
    for (name, comp, mem), cx in zip(cards, xs):
        y_c = sy(comp)
        b.append(box(cx - 26, y_c, 52, ax_b - y_c, C_BLUE, 0.22, 3))
        b.append(tx(cx, y_c - 6, f"{comp} 张", 8.8, 700, "middle", C_BLUE))
        # Memory lower bound diamond
        y_m = sy(mem)
        pts = f"{cx},{y_m-5} {cx+5},{y_m} {cx},{y_m+5} {cx-5},{y_m}"
        b.append(f'<polygon points="{pts}" fill="{C_AMBER}" fill-opacity="0.85" stroke="{C_INK}" stroke-width="0.9"/>')
        lbl_y = y_m - 7 if mem <= 2 else y_m + 3
        lbl_x = cx + 10 if mem > 2 else cx + 8
        b.append(halo_tx(lbl_x, lbl_y, f"显存 {mem}", 7.6, 600, "start", C_AMBER))
        b.append(tx(cx, ax_b + 15, name, 8.2, 600, "middle"))

    # Legend
    b.append(box(430, 68, 12, 12, C_BLUE, 0.25))
    b.append(tx(447, 77, "40% MFU 计算所需卡数", 8.0, 600))
    pts_l = "436,88 442,94 436,100 430,94"
    b.append(f'<polygon points="{pts_l}" fill="{C_AMBER}" fill-opacity="0.85" stroke="{C_INK}" stroke-width="0.9"/>')
    b.append(tx(447, 97, "常驻状态显存下限", 8.0, 600))

    write_svg("figure-10-02.svg", 680, 230, "\n".join(b))


# ============================================================
# 3. figure-10-03.svg: ZeRO-1/2/3 分片演进与执行缓冲共存 (680 x 270)
# ============================================================
def gen_03():
    b = [tx(340, 18, "数据并行状态分片演进 (DP / ZeRO-1..3) 与执行期缓冲共存", 11.5, 700, "middle")]
    # Left panel: 4 modes x 4 cards
    b.append(panel(14, 30, 412, 226, "四卡常驻状态归属矩阵 (d = 4)", C_BLUE))
    modes = [
        ("DP (16N)", ["整", "整", "整"]),
        ("ZeRO-1 (4N+12N/d)", ["整", "整", "片"]),
        ("ZeRO-2 (2N+14N/d)", ["整", "片", "片"]),
        ("ZeRO-3 (16N/d)", ["片", "片", "片"]),
    ]
    rows_lbl = ["权重", "梯度", "主+矩"]
    cols_col = [C_BLUE, C_GREEN, C_AMBER]
    for mi, (mname, states) in enumerate(modes):
        mx = 24 + (mi % 2) * 200
        my = 56 + (mi // 2) * 100
        b.append(box(mx, my, 190, 90, C_MUTED, 0.04, 5, 1.0))
        b.append(tx(mx + 95, my + 14, mname, 8.3, 700, "middle"))
        for ci in range(4):
            b.append(tx(mx + 68 + ci * 30, my + 27, f"R{ci}", 7.5, 600, "middle", C_MUTED))
        for ri, (rlbl, st) in enumerate(zip(rows_lbl, states)):
            ry = my + 32 + ri * 18
            b.append(tx(mx + 6, ry + 11, rlbl, 7.5, 400))
            col = cols_col[ri]
            if st == "整":
                for ci in range(4):
                    b.append(box(mx + 56 + ci * 30, ry, 25, 14, col, 0.22, 2, 0.9))
                    b.append(tx(mx + 68.5 + ci * 30, ry + 10, "全", 7.5, 600, "middle", col))
            else:
                for ci in range(4):
                    b.append(box(mx + 56 + ci * 30, ry, 25, 14, col, 0.12, 2, 0.9, "2 2"))
                    b.append(tx(mx + 68.5 + ci * 30, ry + 10, f"S{ci}", 7.5, 600, "middle", col))

    # Right panel: ZeRO-3 AllGather buffer coexistence on GPU 0
    b.append(panel(438, 30, 228, 226, "ZeRO-3 执行期收集缓冲与原分片共存", C_PURPLE))
    shard_cols = [C_BLUE, C_GREEN, C_AMBER, C_PURPLE]
    for i in range(4):
        sx = 452 + i * 51
        b.append(box(sx, 58, 45, 24, shard_cols[i], 0.20, 3))
        b.append(tx(sx + 22.5, 73, f"卡{i}:片{i}", 7.8, 600, "middle", shard_cols[i]))

    # AllGather arrows to GPU 0 buffer
    b.append(box(454, 122, 196, 36, C_INK, 0.06, 4, 1.2))
    for i in range(4):
        sx = 452 + i * 51 + 22.5
        tx_x = 460 + i * 47
        b.append(line(sx, 82, tx_x + 21, 122, shard_cols[i], 1.2, "", "arr-k"))
        b.append(box(tx_x, 127, 42, 26, shard_cols[i], 0.22, 3))
        b.append(tx(tx_x + 21, 143, f"片{i}", 7.8, 600, "middle", shard_cols[i]))
    b.append(halo_tx(552, 113, "GPU 0 完整权重缓冲", 8.0, 700, "middle", C_PURPLE))

    b.append(box(454, 174, 196, 68, C_RED, 0.08, 4, 1.0, "3 2"))
    b.append(tx(552, 192, "峰值 = 驻留分片 + 完整缓冲", 8.0, 700, "middle", C_RED))
    b.append(tx(552, 210, "用完即释放完整缓冲, 分片保留", 7.6, 400, "middle"))
    b.append(tx(552, 228, "FSDP2: 2->4卡 峰值 39->30 MiB", 7.5, 600, "middle", C_MUTED))

    write_svg("figure-10-03.svg", 680, 270, "\n".join(b))


# ============================================================
# 4. figure-10-04.svg: 矩阵反向梯度流与门控乘积 h 选择性重计算 (680 x 260)
# ============================================================
def gen_04():
    b = [tx(340, 18, "矩阵反向双路梯度依赖与门控乘积 h 选择性重计算", 11.5, 700, "middle")]
    # Top: Backward gradient split
    b.append(panel(14, 30, 652, 92, "本层 Y = XW 的反向传播：同一上游梯度 dY 驱动两路计算", C_BLUE))
    b.append(box(32, 58, 92, 34, C_AMBER, 0.16))
    b.append(tx(78, 78, "上游梯度 dY", 8.5, 600, "middle", C_AMBER))

    b.append(box(176, 54, 152, 26, C_BLUE, 0.16))
    b.append(tx(252, 71, "dX = dY · W^T (传给前一层)", 8.3, 600, "middle", C_BLUE))

    b.append(box(176, 86, 152, 26, C_GREEN, 0.16))
    b.append(tx(252, 103, "dW = X^T · dY (本层归约更新)", 8.3, 600, "middle", C_GREEN))

    b.append(line(124, 70, 176, 67, C_INK, 1.3, "", "arr-k"))
    b.append(line(124, 80, 176, 99, C_INK, 1.3, "", "arr-k"))

    b.append(box(366, 58, 120, 34, C_PURPLE, 0.14, 4, 1.1, "3 2"))
    b.append(tx(426, 73, "需要前向输入 X", 8.2, 600, "middle", C_PURPLE))
    b.append(tx(426, 85, "保留至 dW 结束", 7.5, 400, "middle", C_MUTED))
    b.append(line(366, 99, 328, 99, C_PURPLE, 1.2, "3 2", "arr-p"))

    b.append(box(512, 56, 138, 44, C_MUTED, 0.08))
    b.append(tx(581, 74, "权重 W 已有分片", 8.0, 600, "middle"))
    b.append(tx(581, 89, "X 可选择保留或重算", 7.8, 400, "middle", C_MUTED))

    # Bottom: Retention vs Recompute timeline for h = a * u (6 MiB)
    b.append(panel(14, 132, 652, 114, "Qwen3-8B MLP (128 token, FP32): 保留乘积 h vs 反向前重建 h", C_AMBER))
    # Header steps
    steps_x = [160, 290, 440, 560]
    b.append(tx(160, 160, "前向相乘 a*u", 8.2, 600, "middle"))
    b.append(tx(330, 160, "等待反向到达", 8.2, 600, "middle", C_MUTED))
    b.append(tx(540, 160, "下投影反向", 8.2, 600, "middle"))

    # Row 1: Retain h
    b.append(tx(26, 184, "方案 A: 保留 h", 8.2, 700))
    b.append(box(120, 168, 470, 12, C_BLUE, 0.20, 2))
    b.append(tx(355, 177, "a, u 长期保留 (反向非线性需用)", 7.5, 400, "middle", C_BLUE))
    b.append(box(120, 183, 470, 14, C_AMBER, 0.25, 2))
    b.append(tx(355, 193, "h = a * u 持续占用 6 MiB/层 (九层共 54 MiB)", 7.8, 600, "middle", C_AMBER))

    # Row 2: Recompute h
    b.append(tx(26, 224, "方案 B: 重建 h", 8.2, 700, "start", C_GREEN))
    b.append(box(120, 208, 470, 12, C_BLUE, 0.20, 2))
    b.append(tx(355, 217, "仅保留 a, u", 7.5, 400, "middle", C_BLUE))
    b.append(box(485, 223, 105, 14, C_GREEN, 0.28, 2))
    b.append(tx(537, 233, "临时重建 h (6 MiB 复用)", 7.5, 600, "middle", C_GREEN))
    b.append(line(485, 220, 485, 223, C_GREEN, 1.0))

    write_svg("figure-10-04.svg", 680, 260, "\n".join(b))


# ============================================================
# 5. figure-10-05.svg: CPU/GPU 梯度转换位置与带宽临界点 (680 x 240)
# ============================================================
def gen_05():
    b = [tx(340, 18, "CPUAdam 梯度卸载转换路径对比与临界带宽 B* = 147 GB/s", 11.5, 700, "middle")]
    # Left: Two paths
    b.append(panel(14, 30, 326, 196, "96 MiB BF16 -> 192 MiB FP32 两条路径", C_BLUE))
    # Path 1: CPU convert
    b.append(tx(26, 58, "路径 1 (PCIe 最优): 先传 BF16 再在 CPU 转换", 8.2, 700, "start", C_GREEN))
    b.append(box(26, 66, 82, 28, C_BLUE, 0.16))
    b.append(tx(67, 83, "GPU: 96 MiB", 7.8, 600, "middle"))
    b.append(line(108, 80, 186, 80, C_GREEN, 1.5, "", "arr-g"))
    b.append(halo_tx(147, 75, "传 96 MiB", 7.6, 600, "middle", C_GREEN))
    b.append(box(186, 66, 138, 28, C_GREEN, 0.16))
    b.append(tx(255, 79, "CPU 转 FP32 (192 MiB)", 7.6, 600, "middle", C_GREEN))
    b.append(tx(255, 90, "PCIe 4.0 总耗时 4.13 ms", 7.5, 400, "middle", C_MUTED))

    # Path 2: GPU convert
    b.append(tx(26, 126, "路径 2 (C2C 最优): 先在 GPU 转换再传 FP32", 8.2, 700, "start", C_RED))
    b.append(box(26, 134, 108, 44, C_RED, 0.14))
    b.append(tx(80, 150, "GPU: 96+192", 7.8, 600, "middle", C_RED))
    b.append(tx(80, 164, "峰值 288 MiB", 7.8, 700, "middle", C_RED))
    b.append(line(134, 156, 212, 156, C_RED, 1.5, "", "arr-r"))
    b.append(halo_tx(173, 150, "传 192 MiB", 7.6, 600, "middle", C_RED))
    b.append(box(212, 138, 112, 34, C_AMBER, 0.16))
    b.append(tx(268, 153, "CPU 收 192 MiB", 7.6, 600, "middle"))
    b.append(tx(268, 165, "PCIe 4.0 总耗时 6.59 ms", 7.5, 400, "middle", C_MUTED))

    b.append(tx(177, 206, "NVLink-C2C (450 GB/s): 路径 1 耗 1.21 ms, 路径 2 仅 0.75 ms", 7.6, 600, "middle", C_INK))

    # Right: Latency vs Bandwidth curve
    b.append(panel(354, 30, 312, 196, "总耗时随链路带宽 B 变化 (交叉点 B* ≈ 147 GB/s)", C_AMBER))
    ax_l, ax_r, ax_b, ax_t = 398, 646, 186, 62
    def sx(bw):
        # log scale from 20 to 600 GB/s
        return ax_l + (math.log10(bw) - math.log10(20)) / (math.log10(600) - math.log10(20)) * (ax_r - ax_l)
    def sy(ms):
        return ax_b - (ms / 8.0) * (ax_b - ax_t)

    b.append(line(ax_l, ax_b, ax_r, ax_b, C_INK, 1.2))
    b.append(line(ax_l, ax_t, ax_l, ax_b, C_INK, 1.2))
    for ms in [0, 2, 4, 6, 8]:
        yy = sy(ms)
        b.append(line(ax_l, yy, ax_r, yy, C_GRID, 0.7))
        b.append(tx(ax_l - 5, yy + 3, f"{ms}", 7.6, 400, "end", C_MUTED))
    b.append(tx(368, 124, "耗时", 8.0, 600, "middle"))
    b.append(tx(368, 134, "(ms)", 7.5, 400, "middle", C_MUTED))

    for bw in [32, 64, 147, 450]:
        xx = sx(bw)
        b.append(line(xx, ax_t, xx, ax_b, C_GRID, 0.7, "3 2" if bw == 147 else ""))
        b.append(tx(xx, ax_b + 12, str(bw), 7.5, 600 if bw == 147 else 400, "middle", C_AMBER if bw == 147 else C_MUTED))
    b.append(tx(522, ax_b + 25, "链路有效带宽 B (GB/s, 对数刻度)", 8.0, 600, "middle"))

    # Plot curves: G = 96 MiB = 0.10066 GB; Cc = 307.2, Cg = 1008
    G = 96 * 1024 * 1024 / 1e9
    Cc, Cg = 307.2, 1008.0
    pts_c, pts_g = [], []
    for k in range(41):
        bw = 20 * (600 / 20) ** (k / 40)
        tc = (G / bw + 3 * G / Cc) * 1000
        tg = (3 * G / Cg + 2 * G / bw) * 1000
        pts_c.append(f"{sx(bw):.1f},{sy(min(7.8, tc)):.1f}")
        pts_g.append(f"{sx(bw):.1f},{sy(min(7.8, tg)):.1f}")
    b.append(f'<polyline points="{" ".join(pts_c)}" fill="none" stroke="{C_GREEN}" stroke-width="1.8"/>')
    b.append(f'<polyline points="{" ".join(pts_g)}" fill="none" stroke="{C_RED}" stroke-width="1.8"/>')

    xc, yc = sx(147), sy((G / 147 + 3 * G / Cc) * 1000)
    b.append(f'<circle cx="{xc:.1f}" cy="{yc:.1f}" r="3.5" fill="{C_AMBER}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(halo_tx(xc + 8, yc - 8, "B* ≈ 147 GB/s", 7.8, 700, "start", C_AMBER))
    b.append(tx(sx(32) + 4, sy(6.59) - 4, "GPU转换", 7.5, 600, "start", C_RED))
    b.append(tx(sx(32) + 4, sy(4.13) - 6, "CPU转换", 7.5, 600, "start", C_GREEN))

    write_svg("figure-10-05.svg", 680, 240, "\n".join(b))


# ============================================================
# 6. figure-10-06.svg: 分片参与者数 d 与显存可行域曲线 (680 x 230)
# ============================================================
def gen_06():
    b = [tx(340, 18, "ZeRO-3 分片参与者数 d 与 RTX 4090 (22 GiB) 显存可行域", 11.5, 700, "middle")]
    b.append(panel(14, 30, 652, 186, "曲线: 常驻训练状态 16N/d 与附加 10 GiB 缓冲合计需求 (Qwen3-8B, 16N = 122.1 GiB)", C_MUTED))

    ax_l, ax_r, ax_b, ax_t = 76, 636, 178, 60
    def sx(d):
        return ax_l + (d / 52.0) * (ax_r - ax_l)
    def sy(gib):
        return ax_b - (gib / 42.0) * (ax_b - ax_t)

    b.append(line(ax_l, ax_b, ax_r, ax_b, C_INK, 1.2))
    b.append(line(ax_l, ax_t, ax_l, ax_b, C_INK, 1.2))
    for g in [0, 10, 20, 30, 40]:
        yy = sy(g)
        b.append(line(ax_l, yy, ax_r, yy, C_GRID, 0.7))
        b.append(tx(ax_l - 6, yy + 3, str(g), 7.8, 400, "end", C_MUTED))
    b.append(tx(34, 120, "显存", 8.2, 600, "middle"))
    b.append(tx(34, 132, "(GiB)", 7.8, 400, "middle", C_MUTED))

    for d in [4, 8, 16, 24, 32, 40, 48]:
        xx = sx(d)
        b.append(line(xx, ax_t, xx, ax_b, C_GRID, 0.6))
        b.append(tx(xx, ax_b + 12, str(d), 7.8, 400, "middle", C_MUTED))
    b.append(tx(356, ax_b + 25, "分片参与者数 d", 8.2, 600, "middle"))

    # Budget line 22 GiB
    y22 = sy(22)
    b.append(line(ax_l, y22, ax_r, y22, C_RED, 1.4, "5 3"))
    b.append(halo_tx(580, y22 - 5, "RTX 4090 可用 22 GiB", 8.0, 700, "middle", C_RED))

    pts_base, pts_tot = [], []
    for d in range(4, 51):
        base = 122.1 / d
        tot = base + 10.0
        pts_base.append(f"{sx(d):.1f},{sy(min(41, base)):.1f}")
        pts_tot.append(f"{sx(d):.1f},{sy(min(41, tot)):.1f}")
    b.append(f'<polyline points="{" ".join(pts_base)}" fill="none" stroke="{C_BLUE}" stroke-width="1.8"/>')
    b.append(f'<polyline points="{" ".join(pts_tot)}" fill="none" stroke="{C_GREEN}" stroke-width="1.8"/>')

    # Highlight d=8, 16, 32, 48
    pts_mark = [(8, 25.3, C_RED, "8卡: 25.3 (超限)"), (16, 17.6, C_GREEN, "16卡: 17.6"), (32, 13.8, C_GREEN, "32卡: 13.8"), (48, 12.5, C_GREEN, "48卡: 12.5")]
    for d, v, col, lbl in pts_mark:
        px, py = sx(d), sy(v)
        b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.5" fill="{col}" stroke="{C_INK}" stroke-width="0.9"/>')
        dy = -8 if d in (8, 16) else -10
        b.append(halo_tx(px + (18 if d == 8 else 0), py + dy, lbl, 7.6, 600, "middle", col))

    b.append(halo_tx(sx(40), sy(122.1 / 40) - 8, "常驻状态 16N/d", 7.6, 600, "middle", C_BLUE))
    b.append(halo_tx(sx(24), sy(122.1 / 24 + 10) - 10, "分片 + 10 GiB 缓冲", 7.6, 600, "middle", C_GREEN))

    write_svg("figure-10-06.svg", 680, 230, "\n".join(b))


# ============================================================
# 7. figure-10-07.svg: 填满排空 (337ms) vs 1F1B (347ms) 流水线时空图 (680 x 300)
# ============================================================
def gen_07():
    b = [tx(340, 18, "四阶段八微批流水线时空图：填满排空 (337 ms) vs 1F1B (347 ms)", 11.5, 700, "middle")]
    # Shared x scale: 0..350 ms -> 76..646 (width 570)
    ax_l, ax_r = 76, 646
    def sx(ms):
        return ax_l + (ms / 355.0) * (ax_r - ax_l)

    # Top: Fill-Drain (337 ms)
    b.append(panel(14, 28, 652, 124, "填满排空 (Fill-Drain): 337 ms | 阶段 3 峰值 2,448 MiB", C_BLUE))
    for st in range(4):
        sy_top = 52 + st * 22
        b.append(tx(24, sy_top + 12, f"阶段 {st}", 8.0, 600))
        # Forward: st*11 .. +8*10
        for m in range(8):
            t0 = st * 11 + m * 10
            b.append(segment(sx(t0), sy_top, sx(t0 + 10) - sx(t0), 16, C_BLUE, 0.22, 2, 0.9))
            b.append(tx(sx(t0 + 5), sy_top + 11, str(m + 1), 7.5, 600, "middle", C_BLUE))
        # Backward: starts at stage 3 at 3*11 + 8*10 = 113; propagates back with 1ms comm
        # Actually stage 3 finishes F8 at 113, B8 starts 113..133, B1..B8
        # Total backward ends at 336, +1ms update = 337
        b_start_st3 = 113
        for idx_b, m in enumerate(range(8, 0, -1)):
            # stage 3 starts at 113 + idx_b*20; stage st starts at 113 + (3-st)*21 + idx_b*20?
            # Wait: in fill-drain, each backward takes 20ms, comm 1ms -> stage st starts idx_b=0 at 113 + (3-st)*21
            tb0 = 113 + (3 - st) * 21 + idx_b * 20
            b.append(segment(sx(tb0), sy_top, sx(tb0 + 20) - sx(tb0), 16, C_AMBER, 0.24, 2, 0.9))
            b.append(tx(sx(tb0 + 10), sy_top + 11, str(m), 7.5, 600, "middle", C_AMBER))
        # Update 1ms
        tu = 113 + (3 - st) * 21 + 160
        b.append(box(sx(tu), sy_top, max(2.5, sx(tu + 1) - sx(tu)), 16, C_GREEN, 0.45, 1, 0.8))

    # Bottom: 1F1B (347 ms)
    b.append(panel(14, 160, 652, 128, "1F1B 调度: 347 ms (阶段 3 存在 2 ms 依赖空隙) | 峰值降至 921 MiB (-62%)", C_GREEN))
    # Exact 1F1B event timings from textbook:
    # Stage 0: F1(0-10), F2(10-20), F3(20-30), F4(30-40), B1(106-126), F5(126-136), B2(136-156), F6(156-166)...
    # Let's place clean schematic aligned to 347ms with exact 93-95ms gap on stage 3!
    f_1f1b = {
        0: [(0, 10, 1), (10, 20, 2), (20, 30, 3), (30, 40, 4), (126, 136, 5), (156, 166, 6), (186, 196, 7), (216, 226, 8)],
        1: [(11, 21, 1), (21, 31, 2), (31, 41, 3), (85, 105, 1, True), (105, 115, 4), (115, 135, 2, True), (137, 147, 5), (147, 167, 3, True), (167, 177, 6), (177, 197, 4, True), (197, 207, 7), (207, 227, 5, True), (227, 237, 8), (237, 257, 6, True), (267, 287, 7, True), (297, 317, 8, True)],
        2: [(22, 32, 1), (32, 42, 2), (64, 84, 1, True), (84, 94, 3), (94, 114, 2, True), (116, 126, 4), (126, 146, 3, True), (148, 158, 5), (158, 178, 4, True), (178, 188, 6), (188, 208, 5, True), (208, 218, 7), (218, 238, 6, True), (238, 248, 8), (248, 268, 7, True), (278, 298, 8, True)],
        3: [(33, 43, 1), (43, 63, 1, True), (63, 73, 2), (73, 93, 2, True), (95, 105, 3), (105, 125, 3, True), (127, 137, 4), (137, 157, 4, True), (159, 169, 5), (169, 189, 5, True), (189, 199, 6), (199, 219, 6, True), (219, 229, 7), (229, 249, 7, True), (249, 259, 8), (259, 279, 8, True)],
    }
    # Add stage 0 backward blocks
    f_1f1b[0].extend([(106, 126, 1, True), (136, 156, 2, True), (166, 186, 3, True), (196, 216, 4, True), (226, 246, 5, True), (246, 266, 6, True), (276, 296, 7, True), (326, 346, 8, True)])
    for st in range(4):
        sy_top = 184 + st * 22
        b.append(tx(24, sy_top + 12, f"阶段 {st}", 8.0, 600))
        for item in f_1f1b[st]:
            t0, t1, m = item[0], item[1], item[2]
            is_b = len(item) > 3
            col = C_AMBER if is_b else C_BLUE
            b.append(segment(sx(t0), sy_top, sx(t1) - sx(t0), 16, col, 0.24 if is_b else 0.22, 2, 0.9))
            b.append(tx(sx((t0 + t1) / 2), sy_top + 11, str(m), 7.5, 600, "middle", col))
        if st == 3:
            b.append(halo_tx(sx(94), sy_top + 20, "2ms空隙", 7.5, 600, "middle", C_RED))

    # Time axis at bottom
    b.append(line(ax_l, 278, ax_r, 278, C_INK, 1.0))
    for t in [0, 50, 100, 150, 200, 250, 300, 350]:
        b.append(tx(sx(t), 288, str(t), 7.6, 400, "middle", C_MUTED))
    b.append(tx(360, 297, "时间 (ms)  |  蓝: 前向 (10 ms)  橙: 反向 (20 ms)  绿: 参数更新", 7.8, 600, "middle"))
    write_svg("figure-10-07.svg", 680, 300, "\n".join(b))


# ============================================================
# 8. figure-10-08.svg: 交错式 1F1B / 零气泡 ZB-H1 / DualPipe 对比 (680 x 300)
# ============================================================
def gen_08():
    b = [tx(340, 18, "压缩流水线气泡的三种进阶调度 (4 阶段, 8 微批)", 11.5, 700, "middle")]
    ax_l, ax_r = 76, 646
    def sx(ms):
        return ax_l + (ms / 340.0) * (ax_r - ax_l)

    # Panel 1: Interleaved 1F1B (v=2) -> 298 ms
    b.append(panel(14, 28, 652, 78, "交错式 1F1B (v = 2): 298 ms | 空闲减半但前向消息 24 -> 56 次", C_BLUE))
    for st in range(4):
        sy_top = 48 + st * 13
        b.append(tx(24, sy_top + 9, f"阶段 {st}", 7.5, 600))
        # Schematic interleaved chunks (~5ms F, ~10ms B)
        t_cur = st * 6
        for m in range(8):
            w_f = 5
            b.append(segment(sx(t_cur + m * 12), sy_top, sx(t_cur + m * 12 + w_f) - sx(t_cur + m * 12), 10, C_BLUE, 0.22, 1, 0.8))
            b.append(segment(sx(t_cur + 55 + m * 12), sy_top, sx(t_cur + 55 + m * 12 + w_f) - sx(t_cur + 55 + m * 12), 10, C_BLUE, 0.14, 1, 0.8))
            b.append(segment(sx(t_cur + 145 + m * 17), sy_top, sx(t_cur + 145 + m * 17 + 10) - sx(t_cur + 145 + m * 17), 10, C_AMBER, 0.24, 1, 0.8))
        b.append(box(sx(297), sy_top, 3, 10, C_GREEN, 0.5, 1, 0.8))

    # Panel 2: Zero-Bubble ZB-H1 -> 283 ms
    b.append(panel(14, 112, 652, 78, "零气泡 ZB-H1 (拆分 dX 与 dW): 283 ms | 延后 dW 填补空隙", C_PURPLE))
    for st in range(4):
        sy_top = 132 + st * 13
        b.append(tx(24, sy_top + 9, f"阶段 {st}", 7.5, 600))
        # Warmup F
        warmup = 4 - st
        t = st * 11
        for m in range(warmup):
            b.append(segment(sx(t), sy_top, sx(t + 10) - sx(t), 10, C_BLUE, 0.22, 1, 0.8))
            t += 10
        # Steady F + B(dX) + W(dW)
        t = max(t, 43 + (3 - st) * 11)
        for m in range(8):
            b.append(segment(sx(t), sy_top, sx(t + 10) - sx(t), 10, C_AMBER, 0.25, 1, 0.8))
            t += 10
            if m < 8 - warmup:
                b.append(segment(sx(t), sy_top, sx(t + 10) - sx(t), 10, C_BLUE, 0.22, 1, 0.8))
                t += 10
            b.append(segment(sx(t), sy_top, sx(t + 10) - sx(t), 10, C_PURPLE, 0.24, 1, 0.8))
            t += 10
        b.append(box(sx(282), sy_top, 3, 10, C_GREEN, 0.5, 1, 0.8))

    # Panel 3: DualPipe -> 306 ms
    b.append(panel(14, 196, 652, 78, "DualPipe (双向相向馈入): 306 ms | 双向填补气泡但每卡保存两份参数", C_AMBER))
    for st in range(4):
        sy_top = 216 + st * 13
        b.append(tx(24, sy_top + 9, f"阶段 {st}", 7.5, 600))
        # Bidirectional blocks
        t = st * 11
        for k in range(4):
            b.append(segment(sx(t + k * 20), sy_top, sx(t + k * 20 + 10) - sx(t + k * 20), 10, C_BLUE, 0.22, 1, 0.8))
            b.append(segment(sx(t + k * 20 + 10), sy_top, sx(t + k * 20 + 20) - sx(t + k * 20 + 10), 10, C_BLUE, 0.14, 1, 0.8))
        for k in range(4):
            b.append(segment(sx(120 + k * 44), sy_top, sx(120 + k * 44 + 10) - sx(120 + k * 44), 10, C_AMBER, 0.24, 1, 0.8))
            b.append(segment(sx(120 + k * 44 + 10), sy_top, sx(120 + k * 44 + 20) - sx(120 + k * 44 + 10), 10, C_PURPLE, 0.24, 1, 0.8))
            b.append(segment(sx(120 + k * 44 + 20), sy_top, sx(120 + k * 44 + 30) - sx(120 + k * 44 + 20), 10, C_AMBER, 0.15, 1, 0.8))
            b.append(segment(sx(120 + k * 44 + 30), sy_top, sx(120 + k * 44 + 40) - sx(120 + k * 44 + 30), 10, C_PURPLE, 0.15, 1, 0.8))
        b.append(box(sx(305), sy_top, 3, 10, C_GREEN, 0.5, 1, 0.8))

    b.append(line(ax_l, 276, ax_r, 276, C_INK, 1.0))
    for t in [0, 50, 100, 150, 200, 250, 300]:
        b.append(tx(sx(t), 287, str(t), 7.5, 400, "middle", C_MUTED))
    b.append(tx(360, 297, "时间 (ms)  |  蓝: 前向  橙: dX  紫: dW  绿: 参数更新", 7.8, 600, "middle"))
    write_svg("figure-10-08.svg", 680, 300, "\n".join(b))


# ============================================================
# 9. figure-10-09.svg: 梯度通信重叠、链路争用与分桶调度 (680 x 250)
# ============================================================
def gen_09():
    b = [tx(340, 18, "反向梯度通信重叠、链路争用推迟与分桶化零", 11.5, 700, "middle")]
    ax_l, ax_r = 96, 646
    def sx(ms):
        return ax_l + (ms / 7.5) * (ax_r - ax_l)

    # Row 1: Link idle
    b.append(panel(14, 28, 652, 62, "场景 A: 链路空闲 -> 3 ms 归约隐入 5 ms 计算", C_GREEN))
    b.append(tx(24, 62, "计算", 8.0, 600))
    b.append(box(sx(0), 48, sx(5) - sx(0), 16, C_BLUE, 0.22))
    b.append(tx(sx(2.5), 59, "独立计算 (5 ms)", 7.8, 600, "middle", C_BLUE))
    b.append(tx(24, 82, "链路", 8.0, 600))
    b.append(box(sx(0), 68, sx(3) - sx(0), 16, C_AMBER, 0.25))
    b.append(tx(sx(1.5), 79, "归约 (3 ms)", 7.8, 600, "middle", C_AMBER))
    b.append(line(sx(5), 44, sx(5), 86, C_INK, 1.1, "3 2"))
    b.append(tx(sx(5.15), 79, "零等待", 7.8, 700, "start", C_GREEN))

    # Row 2: Link contended
    b.append(panel(14, 96, 652, 66, "场景 B: 专家交换占 4 ms -> 归约推迟, 暴露 2 ms 等待", C_RED))
    b.append(tx(24, 130, "计算", 8.0, 600))
    b.append(box(sx(0), 116, sx(5) - sx(0), 16, C_BLUE, 0.22))
    b.append(tx(sx(2.5), 127, "独立计算 (5 ms)", 7.8, 600, "middle", C_BLUE))
    b.append(tx(24, 150, "链路", 8.0, 600))
    b.append(box(sx(0), 136, sx(4) - sx(0), 16, C_MUTED, 0.20))
    b.append(tx(sx(2), 147, "专家交换 (4 ms)", 7.8, 600, "middle", C_MUTED))
    b.append(box(sx(4), 136, sx(7) - sx(4), 16, C_RED, 0.22))
    b.append(tx(sx(5.5), 147, "归约 (3 ms)", 7.8, 600, "middle", C_RED))
    b.append(line(sx(5), 112, sx(5), 156, C_INK, 1.1, "3 2"))
    b.append(tx(sx(6.0), 127, "暴露 +2 ms", 7.8, 700, "middle", C_RED))

    # Row 3: Bucketing 72 MiB -> 3 x 24 MiB
    b.append(panel(14, 168, 652, 66, "场景 C: 72 MiB 拆为三桶 24 MiB (1.53 ms/桶) 填入 2 ms 空隙", C_PURPLE))
    b.append(tx(24, 202, "计算", 8.0, 600))
    b.append(tx(24, 222, "链路", 8.0, 600))
    for k in range(3):
        t0 = k * 2.3
        b.append(box(sx(t0), 188, sx(t0 + 2.0) - sx(t0), 16, C_BLUE, 0.20))
        b.append(tx(sx(t0 + 1.0), 199, f"空隙{k+1} (2ms)", 7.5, 600, "middle", C_BLUE))
        b.append(box(sx(t0), 208, sx(t0 + 1.53) - sx(t0), 16, C_PURPLE, 0.25))
        b.append(tx(sx(t0 + 0.76), 219, f"桶{k+1}: 1.53ms", 7.5, 600, "middle", C_PURPLE))

    b.append(tx(340, 245, "总通信 4.59 ms > 整桶 4.55 ms, 但每桶隙内传完, 步长零暴露", 7.8, 600, "middle"))
    write_svg("figure-10-09.svg", 680, 250, "\n".join(b))


# ============================================================
# 10. figure-10-10.svg: MoE 容量因子权衡 & 变长因果注意力三角形 (680 x 240)
# ============================================================
def gen_10():
    b = [tx(340, 18, "MoE 容量因子权衡 (3:1 热点) 与变长序列因果注意力配对几何", 11.5, 700, "middle")]
    # Left: Capacity factor chart
    b.append(panel(14, 30, 326, 196, "Qwen3-235B (E=128, k=8): 丢弃率 vs 补零浪费", C_BLUE))
    ax_l, ax_r, ax_b, ax_t = 54, 318, 190, 62
    def sx(idx):
        return ax_l + 36 + idx * 64
    def sy(pct):
        return ax_b - (pct / 55.0) * (ax_b - ax_t)

    b.append(line(ax_l, ax_b, ax_r, ax_b, C_INK, 1.2))
    b.append(line(ax_l, ax_t, ax_l, ax_b, C_INK, 1.2))
    for p in [0, 10, 20, 30, 40, 50]:
        yy = sy(p)
        b.append(line(ax_l, yy, ax_r, yy, C_GRID, 0.6))
        b.append(tx(ax_l - 5, yy + 3, f"{p}%", 7.5, 400, "end", C_MUTED))

    cfs = ["1.0", "1.25", "1.5", "2.0"]
    drop = [25.0, 12.5, 0.0, 0.0]
    pad = [25.0, 30.0, 33.0, 50.0]
    p_drop, p_pad = [], []
    for i, (cf, d, pd) in enumerate(zip(cfs, drop, pad)):
        cx = sx(i)
        b.append(tx(cx, ax_b + 13, cf, 8.0, 600, "middle"))
        p_drop.append(f"{cx:.1f},{sy(d):.1f}")
        p_pad.append(f"{cx:.1f},{sy(pd):.1f}")
    b.append(tx(186, ax_b + 26, "容量因子 c", 8.0, 600, "middle"))
    b.append(f'<polyline points="{" ".join(p_drop)}" fill="none" stroke="{C_RED}" stroke-width="1.8"/>')
    b.append(f'<polyline points="{" ".join(p_pad)}" fill="none" stroke="{C_AMBER}" stroke-width="1.8"/>')
    for i, (d, pd) in enumerate(zip(drop, pad)):
        cx = sx(i)
        b.append(f'<circle cx="{cx:.1f}" cy="{sy(d):.1f}" r="3" fill="{C_RED}"/>')
        b.append(f'<circle cx="{cx:.1f}" cy="{sy(pd):.1f}" r="3" fill="{C_AMBER}"/>')
        b.append(tx(cx, sy(d) - 7 if d > 0 else sy(d) - 6, f"{d:g}%", 7.5, 600, "middle", C_RED))
        b.append(tx(cx, sy(pd) - 7, f"{pd:g}%", 7.5, 600, "middle", C_AMBER))

    b.append(tx(105, 68, "丢弃 dispatch", 7.6, 600, "start", C_RED))
    b.append(tx(210, 68, "补零执行行", 7.6, 600, "start", C_AMBER))

    # Right: Causal attention triangles (4096+4096 vs 7168+1024)
    b.append(panel(354, 30, 312, 196, "相同 8,192 token：长度偏斜使注意力配对增 56%", C_PURPLE))
    # Box 1: 4096 + 4096
    s1 = 110
    x1, y1 = 374, 68
    b.append(box(x1, y1, s1, s1, C_GRID, 0.08, 2, 1.0))
    # Two triangles of size 55
    b.append(f'<polygon points="{x1},{y1} {x1},{y1+55} {x1+55},{y1+55}" fill="{C_BLUE}" fill-opacity="0.28" stroke="{C_BLUE}" stroke-width="1.2"/>')
    b.append(f'<polygon points="{x1+55},{y1+55} {x1+55},{y1+110} {x1+110},{y1+110}" fill="{C_BLUE}" fill-opacity="0.28" stroke="{C_BLUE}" stroke-width="1.2"/>')
    b.append(tx(x1 + 55, y1 - 6, "4,096 + 4,096", 8.2, 700, "middle", C_BLUE))
    b.append(tx(x1 + 55, y1 + 124, "1,678 万对 (1.00x)", 8.0, 600, "middle", C_BLUE))

    # Box 2: 7168 + 1024 (7/8 and 1/8 of 110)
    x2, y2 = 526, 68
    s_long = 110 * 7 / 8
    b.append(box(x2, y2, s1, s1, C_GRID, 0.08, 2, 1.0))
    b.append(f'<polygon points="{x2},{y2} {x2},{y2+s_long:.1f} {x2+s_long:.1f},{y2+s_long:.1f}" fill="{C_RED}" fill-opacity="0.28" stroke="{C_RED}" stroke-width="1.2"/>')
    b.append(f'<polygon points="{x2+s_long:.1f},{y2+s_long:.1f} {x2+s_long:.1f},{y2+110} {x2+110},{y2+110}" fill="{C_RED}" fill-opacity="0.28" stroke="{C_RED}" stroke-width="1.2"/>')
    b.append(tx(x2 + 55, y2 - 6, "7,168 + 1,024", 8.2, 700, "middle", C_RED))
    b.append(tx(x2 + 55, y2 + 124, "2,622 万对 (1.56x)", 8.0, 600, "middle", C_RED))

    b.append(tx(510, 212, "配对数 ~ s(s+1)/2: 长序列三角形面积增幅远超短序列减幅", 7.6, 600, "middle"))
    write_svg("figure-10-10.svg", 680, 240, "\n".join(b))


# ============================================================
# 11. figure-10-11.svg: 预取进度边界与 TP4->TP8 权重重分片映射 (680 x 220)
# ============================================================
def gen_11():
    b = [tx(340, 18, "数据预取进度边界与 Checkpoint TP4 -> TP8 全局坐标重分片", 11.5, 700, "middle")]
    # Left: Prefetch queue boundary
    b.append(panel(14, 30, 310, 176, "训练进度 vs 预取队列边界", C_BLUE))
    b.append(box(28, 66, 84, 38, C_GREEN, 0.22))
    b.append(tx(70, 82, "已训练完成", 8.2, 700, "middle", C_GREEN))
    b.append(tx(70, 95, "batch 1..100", 7.6, 400, "middle"))

    b.append(line(122, 54, 122, 188, C_RED, 1.4, "4 3"))
    b.append(halo_tx(122, 172, "恢复起点: 101", 7.8, 700, "middle", C_RED))

    b.append(tx(222, 58, "已分配预取但尚未训练 (101..108)", 7.8, 600, "middle", C_AMBER))
    for i in range(8):
        bx = 136 + (i % 4) * 44
        by = 68 + (i // 4) * 34
        is_prep = i < 5
        b.append(box(bx, by, 38, 24, C_AMBER if is_prep else C_MUTED, 0.18 if is_prep else 0.08, 3, 1.1, "" if is_prep else "3 2"))
        b.append(tx(bx + 19, by + 15, str(101 + i), 8.0, 600, "middle"))
    b.append(tx(222, 148, "实框: 已打包待训  虚框: 处理中", 7.5, 400, "middle", C_MUTED))

    # Right: TP4 -> TP8 resharding
    b.append(panel(336, 30, 330, 176, "门控投影 [12288, 4096] 行坐标重映射", C_PURPLE))
    cols = [C_BLUE, C_GREEN, C_AMBER, C_PURPLE]
    b.append(tx(501, 56, "旧布局 TP4 (每片 3,072 行 = 24 MiB)", 8.0, 600, "middle"))
    for i in range(4):
        ox = 354 + i * 74
        b.append(box(ox, 64, 70, 28, cols[i], 0.22, 3))
        b.append(tx(ox + 35, 81, f"旧 {i}", 8.2, 700, "middle", cols[i]))

    b.append(tx(501, 168, "新布局 TP8 (每片 1,536 行 = 12 MiB)", 8.0, 600, "middle"))
    for j in range(8):
        nx = 354 + j * 37
        c_old = cols[j // 2]
        b.append(box(nx, 126, 33, 28, c_old, 0.16, 3))
        b.append(tx(nx + 16.5, 143, f"新{j}", 7.8, 600, "middle", c_old))
        ox_center = 354 + (j // 2) * 74 + (17.5 if j % 2 == 0 else 52.5)
        b.append(line(ox_center, 92, nx + 16.5, 126, c_old, 1.1, "", "arr-k"))

    b.append(tx(501, 186, "rank r 读取旧片 floor(r/2) 的前半或后半行", 7.6, 600, "middle", C_MUTED))
    write_svg("figure-10-11.svg", 680, 220, "\n".join(b))


# ============================================================
# 12. figure-10-12.svg: 异步 Checkpoint 上传带宽 vs 保存周期曲线 (680 x 260)
# ============================================================
def gen_12():
    b = [tx(340, 18, "异步 Checkpoint 提交时刻与最优保存周期模型", 11.5, 700, "middle")]
    # Left: 7 GB/s vs 20 GB/s at t=50s fault
    b.append(panel(14, 30, 326, 216, "112 GB 快照第 50 s 故障：上传带宽决定重做量", C_BLUE))
    ax_l, ax_r = 74, 322
    def sx_t(s):
        return ax_l + ((s - 18) / 40.0) * (ax_r - ax_l)

    # 7 GB/s
    b.append(tx(24, 60, "7 GB/s (16 s 上传)", 8.0, 700, "start", C_RED))
    # Snap 1: copy 20..20.5, upload 20.5..36.5
    b.append(tx(24, 80, "快照 1", 7.5, 600))
    b.append(box(sx_t(20), 68, sx_t(20.5) - sx_t(20) + 1.5, 14, C_AMBER, 0.5, 1))
    b.append(box(sx_t(20.5) + 1.5, 68, sx_t(36.5) - sx_t(20.5), 14, C_BLUE, 0.25, 2))
    b.append(tx(sx_t(36.5) + 3, 78, "36.5s 提交", 7.5, 600, "start", C_BLUE))
    # Snap 2: copy 40..40.5, upload 40.5..50 (done), 50..56.5 (interrupted)
    b.append(tx(24, 102, "快照 2", 7.5, 600))
    b.append(box(sx_t(40), 90, sx_t(40.5) - sx_t(40) + 1.5, 14, C_AMBER, 0.5, 1))
    b.append(box(sx_t(40.5) + 1.5, 90, sx_t(50) - sx_t(40.5), 14, C_BLUE, 0.25, 2))
    b.append(box(sx_t(50), 90, sx_t(56.5) - sx_t(50), 14, C_RED, 0.12, 2, 1.0, "2 2"))
    b.append(tx(sx_t(28), 116, "重做 30 s (回退至 20 s)", 7.6, 700, "middle", C_RED))

    # 20 GB/s
    b.append(tx(24, 144, "20 GB/s (5.6 s 上传)", 8.0, 700, "start", C_GREEN))
    b.append(tx(24, 164, "快照 1", 7.5, 600))
    b.append(box(sx_t(20), 152, sx_t(20.5) - sx_t(20) + 1.5, 14, C_AMBER, 0.5, 1))
    b.append(box(sx_t(20.5) + 1.5, 152, sx_t(26.1) - sx_t(20.5), 14, C_BLUE, 0.25, 2))
    b.append(tx(sx_t(26.1) + 4, 162, "26.1s", 7.5, 600, "start", C_BLUE))
    b.append(tx(24, 186, "快照 2", 7.5, 600))
    b.append(box(sx_t(40), 174, sx_t(40.5) - sx_t(40) + 1.5, 14, C_AMBER, 0.5, 1))
    b.append(box(sx_t(40.5) + 1.5, 174, sx_t(46.1) - sx_t(40.5), 14, C_BLUE, 0.25, 2))
    b.append(tx(sx_t(46.1) + 4, 184, "46.1s", 7.5, 600, "start", C_GREEN))
    b.append(tx(sx_t(43), 202, "仅重做 10 s", 7.6, 700, "middle", C_GREEN))

    # Fault line at 50s
    b.append(line(sx_t(50), 52, sx_t(50), 212, C_RED, 1.3, "4 2"))
    b.append(halo_tx(sx_t(50), 222, "50 s 故障", 7.6, 700, "middle", C_RED))
    for t in [20, 30, 40, 50]:
        b.append(tx(sx_t(t), 236, f"{t}s", 7.5, 400, "middle", C_MUTED))

    # Right: Optimal interval U-curve for 1024 GPUs
    b.append(panel(354, 30, 312, 216, "1024 卡作业保存间隔权衡 (最优约 16 min)", C_GREEN))
    gx_l, gx_r, gy_b, gy_t = 398, 646, 206, 64
    def gx(min_val):
        return gx_l + ((min_val - 2) / 38.0) * (gx_r - gx_l)
    def gy(pct):
        return gy_b - (pct / 10.0) * (gy_b - gy_t)

    b.append(line(gx_l, gy_b, gx_r, gy_b, C_INK, 1.2))
    b.append(line(gx_l, gy_t, gx_l, gy_b, C_INK, 1.2))
    for p in [0, 2, 4, 6, 8, 10]:
        yy = gy(p)
        b.append(line(gx_l, yy, gx_r, yy, C_GRID, 0.6))
        b.append(tx(gx_l - 5, yy + 3, f"{p}%", 7.5, 400, "end", C_MUTED))
    for m in [5, 10, 15, 20, 25, 30, 35]:
        b.append(tx(gx(m), gy_b + 12, str(m), 7.5, 400, "middle", C_MUTED))
    b.append(tx(522, gy_b + 25, "保存间隔 tau (分钟)", 8.0, 600, "middle"))

    c_sec, r_sec = 16.381, 120.0
    lam = 1.0 / (7.9 * 3600.0)
    p_save, p_redo, p_tot = [], [], []
    for k in range(38):
        m = 3 + k
        tau = m * 60.0
        ps = (c_sec / tau) * 100
        pr = (lam * tau / 2.0) * 100
        pt = (c_sec / tau + lam * tau / 2.0 + lam * r_sec) * 100
        p_save.append(f"{gx(m):.1f},{gy(min(9.8, ps)):.1f}")
        p_redo.append(f"{gx(m):.1f},{gy(min(9.8, pr)):.1f}")
        p_tot.append(f"{gx(m):.1f},{gy(min(9.8, pt)):.1f}")
    b.append(f'<polyline points="{" ".join(p_save)}" fill="none" stroke="{C_BLUE}" stroke-width="1.5" stroke-dasharray="4 2"/>')
    b.append(f'<polyline points="{" ".join(p_redo)}" fill="none" stroke="{C_AMBER}" stroke-width="1.5" stroke-dasharray="4 2"/>')
    b.append(f'<polyline points="{" ".join(p_tot)}" fill="none" stroke="{C_GREEN}" stroke-width="2.0"/>')

    opt_m = 965.0 / 60.0
    opt_pt = (c_sec / 965.0 + lam * 965.0 / 2.0 + lam * r_sec) * 100
    b.append(f'<circle cx="{gx(opt_m):.1f}" cy="{gy(opt_pt):.1f}" r="3.5" fill="{C_GREEN}" stroke="{C_INK}" stroke-width="1"/>')
    b.append(halo_tx(gx(opt_m), gy(opt_pt) - 12, "最优点 16 min (3.8%)", 7.6, 700, "middle", C_GREEN))
    b.append(tx(gx(6), gy(2.2), "保存占比", 7.5, 600, "start", C_BLUE))
    b.append(tx(gx(31), gy(3.2), "重做占比", 7.5, 600, "middle", C_AMBER))

    write_svg("figure-10-12.svg", 680, 260, "\n".join(b))


# ============================================================
# 13. figure-10-13.svg: RL 阶段木桶流与共享卡切换显存峰值 (680 x 250)
# ============================================================
def gen_13():
    b = [tx(340, 18, "RL 三阶段吞吐瓶颈与共享 H100 切换显存峰值控制", 11.5, 700, "middle")]
    # Left: Pipeline bottleneck
    b.append(panel(14, 30, 312, 206, "独立部署串联流水: 有效训练 4.5 条/s", C_BLUE))
    b.append(box(28, 72, 74, 40, C_BLUE, 0.18))
    b.append(tx(65, 89, "生成", 8.5, 700, "middle", C_BLUE))
    b.append(tx(65, 102, "12 条/s", 8.0, 600, "middle"))

    b.append(line(102, 92, 132, 92, C_INK, 1.3, "", "arr-k"))
    b.append(box(132, 72, 74, 40, C_RED, 0.18))
    b.append(tx(169, 89, "验证 (瓶颈)", 8.5, 700, "middle", C_RED))
    b.append(tx(169, 102, "6 条/s", 8.0, 600, "middle"))

    b.append(line(206, 92, 238, 92, C_INK, 1.3, "", "arr-k"))
    b.append(halo_tx(222, 82, "留75%", 7.5, 600, "middle", C_AMBER))
    b.append(box(238, 72, 74, 40, C_GREEN, 0.18))
    b.append(tx(275, 89, "学习", 8.5, 700, "middle", C_GREEN))
    b.append(tx(275, 102, "8 条/s", 8.0, 600, "middle"))

    # Feedback arrow
    b.append(line(275, 112, 275, 146, C_PURPLE, 1.3))
    b.append(line(275, 146, 65, 146, C_PURPLE, 1.3))
    b.append(line(65, 146, 65, 112, C_PURPLE, 1.3, "", "arr-p"))
    b.append(halo_tx(170, 142, "同步新权重 (4.5 条/s 入训)", 7.8, 600, "middle", C_PURPLE))

    b.append(tx(170, 184, "只扩容生成(24/s): 仍受限于验证 4.5 条/s", 7.6, 400, "middle", C_MUTED))
    b.append(tx(170, 202, "扩容验证(12/s): 入训 9/s -> 瓶颈移至学习 8/s", 7.6, 600, "middle", C_GREEN))

    # Right: Shared H100 memory peak comparison
    b.append(panel(340, 30, 326, 206, "共享 H100 (74.5 GiB) 阶段切换顺序决定是否 OOM", C_RED))
    ax_l, ax_r, ax_b, ax_t = 384, 650, 186, 64
    def sx_s(idx):
        return ax_l + 32 + idx * 66
    def sy_g(gib):
        return ax_b - (gib / 95.0) * (ax_b - ax_t)

    b.append(line(ax_l, ax_b, ax_r, ax_b, C_INK, 1.2))
    b.append(line(ax_l, ax_t, ax_l, ax_b, C_INK, 1.2))
    for g in [0, 20, 40, 60, 80]:
        yy = sy_g(g)
        b.append(line(ax_l, yy, ax_r, yy, C_GRID, 0.6))
        b.append(tx(ax_l - 5, yy + 3, str(g), 7.5, 400, "end", C_MUTED))
    b.append(line(ax_l, sy_g(74.5), ax_r, sy_g(74.5), C_RED, 1.3, "4 3"))
    b.append(halo_tx(580, sy_g(74.5) - 5, "H100 上限 74.5 GiB", 7.6, 700, "middle", C_RED))

    steps = ["训练结束", "加载阶段", "释放训练", "开始生成"]
    for i, st in enumerate(steps):
        b.append(tx(sx_s(i), ax_b + 13, st, 7.6, 600, "middle"))

    # Path A (OOM): 44 -> 83.3 -> 43.3 -> 43.3
    pa = [44.0, 83.3, 43.3, 43.3]
    # Path B (Safe): 44 -> 59.3 -> 19.3 -> 43.3
    pb = [44.0, 59.3, 19.3, 43.3]
    pts_a = " ".join(f"{sx_s(i):.1f},{sy_g(v):.1f}" for i, v in enumerate(pa))
    pts_b = " ".join(f"{sx_s(i):.1f},{sy_g(v):.1f}" for i, v in enumerate(pb))
    b.append(f'<polyline points="{pts_a}" fill="none" stroke="{C_RED}" stroke-width="1.8"/>')
    b.append(f'<polyline points="{pts_b}" fill="none" stroke="{C_GREEN}" stroke-width="1.8"/>')
    for i, (va, vb) in enumerate(zip(pa, pb)):
        b.append(f'<circle cx="{sx_s(i):.1f}" cy="{sy_g(va):.1f}" r="3" fill="{C_RED}"/>')
        b.append(f'<circle cx="{sx_s(i):.1f}" cy="{sy_g(vb):.1f}" r="3" fill="{C_GREEN}"/>')
    b.append(halo_tx(sx_s(1), sy_g(83.3) - 8, "先配KV再释放: 83.3 (OOM)", 7.5, 700, "middle", C_RED))
    b.append(halo_tx(sx_s(1), sy_g(59.3) - 9, "仅先加载权重: 59.3", 7.5, 700, "middle", C_GREEN))
    b.append(tx(sx_s(2), sy_g(19.3) + 12, "释放后 19.3", 7.5, 600, "middle", C_GREEN))

    write_svg("figure-10-13.svg", 680, 250, "\n".join(b))


# ============================================================
# 14. figure-10-14.svg: RL 异步周期 (60s vs 44s) 与 R3 路由重放 (680 x 260)
# ============================================================
def gen_14():
    b = [tx(340, 18, "RL 同步与异步流水周期对比及 MoE 路由重放 (R3)", 11.5, 700, "middle")]
    # Top: Sync 60s vs Async 44s
    b.append(panel(14, 28, 652, 114, "单批稳态周期：同步 60 s vs 异步 44 s (样本保留率门槛 q > 73.3%)", C_BLUE))
    ax_l, ax_r = 100, 636
    def sx(s):
        return ax_l + (s / 62.0) * (ax_r - ax_l)

    # Sync
    b.append(tx(24, 66, "同步 (60 s)", 8.0, 700))
    b.append(segment(sx(0), 54, sx(40) - sx(0), 18, C_BLUE, 0.22, 2))
    b.append(tx(sx(20), 66, "生成 40 s", 7.8, 600, "middle", C_BLUE))
    b.append(segment(sx(40), 54, sx(56) - sx(40), 18, C_GREEN, 0.22, 2))
    b.append(tx(sx(48), 66, "学习 16 s", 7.8, 600, "middle", C_GREEN))
    b.append(segment(sx(56), 54, sx(60) - sx(56), 18, C_AMBER, 0.30, 2))
    b.append(tx(sx(58), 66, "4s", 7.5, 600, "middle", C_AMBER))

    # Async
    b.append(tx(24, 102, "异步 (44 s)", 8.0, 700, "start", C_GREEN))
    b.append(segment(sx(0), 84, sx(40) - sx(0), 14, C_BLUE, 0.22, 2))
    b.append(tx(sx(20), 94, "生成 Batch k+1 (40 s)", 7.6, 600, "middle", C_BLUE))
    b.append(segment(sx(0), 100, sx(16) - sx(0), 14, C_GREEN, 0.22, 2))
    b.append(tx(sx(8), 110, "学习 Batch k (16 s)", 7.6, 600, "middle", C_GREEN))
    b.append(segment(sx(40), 84, sx(44) - sx(40), 30, C_AMBER, 0.30, 2))
    b.append(tx(sx(42), 102, "4s", 7.5, 600, "middle", C_AMBER))
    b.append(tx(sx(45), 102, "阻塞同步权重 (4 s)", 7.6, 600, "start", C_AMBER))

    for t in [0, 10, 20, 30, 40, 50, 60]:
        b.append(tx(sx(t), 134, f"{t}s", 7.5, 400, "middle", C_MUTED))

    # Bottom: Routing Replay R3
    b.append(panel(14, 150, 652, 96, "MoE 路由重放 (R3): 对齐离散专家路径同时保留数值梯度", C_PURPLE))
    b.append(box(32, 174, 150, 46, C_BLUE, 0.16))
    b.append(tx(107, 193, "生成端 (vLLM / SGLang)", 8.2, 700, "middle", C_BLUE))
    b.append(tx(107, 208, "样本 A / token 17 / 层 3", 7.6, 400, "middle"))

    b.append(line(182, 197, 268, 197, C_PURPLE, 1.4, "4 2", "arr-p"))
    b.append(halo_tx(225, 190, "记录 ID [2, 7]", 7.6, 700, "middle", C_PURPLE))

    b.append(box(268, 174, 160, 46, C_PURPLE, 0.16))
    b.append(tx(348, 193, "路由重放元数据", 8.2, 700, "middle", C_PURPLE))
    b.append(tx(348, 208, "Qwen3-30B-A3B: 6 MiB (uint16)", 7.5, 400, "middle"))

    b.append(line(428, 197, 488, 197, C_PURPLE, 1.4, "4 2", "arr-p"))
    b.append(box(488, 174, 162, 46, C_GREEN, 0.16))
    b.append(tx(569, 193, "训练端重算", 8.2, 700, "middle", C_GREEN))
    b.append(tx(569, 208, "固定选专家 2, 7 + 当前权重算梯度", 7.5, 600, "middle", C_GREEN))

    b.append(tx(340, 236, "虚线: 离散专家 ID 锁定路径 (随打包/CP 重排)  |  实流: 当前参数参与前向概率与反向梯度", 7.5, 600, "middle", C_MUTED))
    write_svg("figure-10-14.svg", 680, 260, "\n".join(b))


# ============================================================
# 15. figure-10-15.svg: 32 vs 48 卡完成时间分解 & 1T 90 天规模边界 (680 x 240)
# ============================================================
def gen_15():
    b = [tx(340, 18, "设计方案完成时间分解与万亿参数模型 90 天资源边界", 11.5, 700, "middle")]
    # Left: 48 vs 32 GPUs
    b.append(panel(14, 30, 326, 196, "32 卡 vs 48 卡 RTX 4090 完成时间对比", C_BLUE))
    ax_l, ax_r = 70, 322
    def sx(d):
        return ax_l + (d / 40.0) * (ax_r - ax_l)

    b.append(line(ax_l, 176, ax_r, 176, C_INK, 1.1))
    for d in [0, 10, 20, 30, 40]:
        b.append(tx(sx(d), 190, f"{d}天", 7.5, 400, "middle", C_MUTED))

    # 30 day deadline
    b.append(line(sx(30), 62, sx(30), 176, C_RED, 1.4, "4 3"))
    b.append(halo_tx(sx(30), 74, "30天期限", 7.8, 700, "middle", C_RED))

    # 48 GPU: 19.4 base + 0.21 ckpt + 5.0 planned = 24.6
    b.append(tx(24, 98, "48 卡", 8.5, 700, "start", C_GREEN))
    b.append(box(sx(0), 82, sx(19.4) - sx(0), 22, C_BLUE, 0.25))
    b.append(box(sx(19.4), 82, sx(19.61) - sx(19.4) + 2, 22, C_AMBER, 0.45))
    b.append(box(sx(19.61) + 2, 82, sx(24.61) - sx(19.61) - 2, 22, C_MUTED, 0.22))
    b.append(tx(sx(24.6) + 5, 97, "24.6 天 (达标)", 8.0, 700, "start", C_GREEN))

    # 32 GPU: 29.0 base + 0.30 ckpt + 5.0 planned = 34.3
    b.append(tx(24, 142, "32 卡", 8.5, 700, "start", C_RED))
    b.append(box(sx(0), 126, sx(29.0) - sx(0), 22, C_BLUE, 0.25))
    b.append(box(sx(29.0), 126, sx(29.3) - sx(29.0) + 2, 22, C_AMBER, 0.45))
    b.append(box(sx(29.3) + 2, 126, sx(34.3) - sx(29.3) - 2, 22, C_MUTED, 0.22))
    b.append(tx(sx(34.3) + 4, 141, "34.3", 8.0, 700, "start", C_RED))

    # Legend
    b.append(box(70, 204, 10, 10, C_BLUE, 0.25))
    b.append(tx(84, 212, "基础训练", 7.5))
    b.append(box(144, 204, 10, 10, C_AMBER, 0.45))
    b.append(tx(158, 212, "保存恢复", 7.5))
    b.append(box(218, 204, 10, 10, C_MUTED, 0.22))
    b.append(tx(232, 212, "5天计划停顿", 7.5))

    # Right: 90-day scaling boundary (20T tokens, 6ND)
    b.append(panel(354, 30, 312, 196, "20T token / 90 天所需卡数 (实线 40%, 虚线 50% MFU)", C_PURPLE))
    gx_l, gx_r, gy_b, gy_t = 400, 646, 184, 62
    def gx(n_tril):
        return gx_l + (n_tril / 10.0) * (gx_r - gx_l)
    def gy(cards_w):
        # log10 from 0.2 to 200 (万张), i.e., -0.7 to 2.3
        val = math.log10(max(0.15, cards_w))
        return gy_b - (val - (-0.7)) / (2.3 - (-0.7)) * (gy_b - gy_t)

    b.append(line(gx_l, gy_b, gx_r, gy_b, C_INK, 1.2))
    b.append(line(gx_l, gy_t, gx_l, gy_b, C_INK, 1.2))
    for wv, wlbl in [(1, "1万"), (10, "10万"), (100, "100万")]:
        yy = gy(wv)
        b.append(line(gx_l, yy, gx_r, yy, C_GRID, 0.6))
        b.append(tx(gx_l - 4, yy + 3, wlbl, 7.5, 400, "end", C_MUTED))
    for nt in [0, 2, 4, 6, 8, 10]:
        b.append(tx(gx(nt), gy_b + 12, f"{nt}T", 7.5, 400, "middle", C_MUTED))
    b.append(tx(523, gy_b + 25, "稠密模型参数量 N", 8.0, 600, "middle"))

    # 16,384 GPUs horizontal line = 1.6384 万
    y16k = gy(1.6384)
    b.append(line(gx_l, y16k, gx_r, y16k, C_INK, 1.0, "3 2"))
    b.append(halo_tx(605, y16k + 11, "16,384 卡", 7.5, 600, "middle"))

    # Curves: p = 6*N*20T / (P * mfu * 90*86400)
    # A100=312T, H100=989T, B200=2250T
    specs = [("A100", 312e12, C_RED), ("H100", 989e12, C_BLUE), ("B200", 2250e12, C_GREEN)]
    for name, P, col in specs:
        for mfu, dash in [(0.40, ""), (0.50, "4 2")]:
            pts = []
            for k in range(1, 21):
                nt = k * 0.5
                F = 6 * (nt * 1e12) * 20e12
                p_w = F / (P * mfu * 90 * 86400) / 1e4
                if 0.15 <= p_w <= 200:
                    pts.append(f"{gx(nt):.1f},{gy(p_w):.1f}")
            b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="1.6" stroke-dasharray="{dash}"/>')
        # Label at right end
        p_end = 6 * (10e12) * 20e12 / (P * 0.40 * 90 * 86400) / 1e4
        b.append(halo_tx(gx(10) - 6, gy(min(180, p_end)) - 6, name, 7.5, 700, "end", col))

    write_svg("figure-10-15.svg", 680, 240, "\n".join(b))


if __name__ == "__main__":
    for fn in [gen_01, gen_02, gen_03, gen_04, gen_05, gen_06, gen_07, gen_08, gen_09, gen_10, gen_11, gen_12, gen_13, gen_14, gen_15]:
        fn()
    print("Generated 15 Chapter 10 SVGs in", OUT)

import html
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "Chapters" / "figures" / "chapter-11"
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
# 1. figure-11-01.svg: 代码修复平台双路径架构与并发资源占用 (680 x 240)
# ============================================================
def gen_01():
    b = [tx(340, 18, "代码修复平台双路径架构与始终驻留方案的资源瓶颈", 11.5, 700, "middle")]
    # Left: System Architecture
    b.append(panel(14, 30, 356, 196, "控制器协调两条异步执行路径 (10 项/s x 3 轮)", C_BLUE))
    b.append(box(28, 96, 86, 62, C_PURPLE, 0.16))
    b.append(tx(71, 121, "任务控制器", 8.8, 700, "middle", C_PURPLE))
    b.append(tx(71, 136, "轮次状态机", 7.6, 400, "middle"))
    b.append(tx(71, 148, "10 项/s 到达", 7.5, 600, "middle", C_MUTED))

    # Top right inside left panel: Model Service
    b.append(box(198, 56, 156, 56, C_BLUE, 0.16))
    b.append(tx(276, 74, "模型服务 (40 B200)", 8.5, 700, "middle", C_BLUE))
    b.append(tx(276, 88, "10 副本 V4-Flash, 320 槽", 7.6, 400, "middle"))
    b.append(tx(276, 101, "9 s/轮 -> 均值 270 并发", 7.6, 600, "middle", C_BLUE))

    # Bottom right inside left panel: Tool Platform
    b.append(box(198, 144, 156, 68, C_AMBER, 0.16, 4, 1.1, "3 2"))
    b.append(tx(276, 162, "环境平台 (m5d.metal)", 8.5, 700, "middle", C_AMBER))
    b.append(tx(276, 176, "48 核 / 358 GiB 内存", 7.6, 400, "middle"))
    b.append(tx(276, 189, "1 s 工具 + 持久存储", 7.6, 400, "middle"))
    b.append(tx(276, 202, "300 驻留环境 x 2 GiB", 7.6, 600, "middle", C_RED))

    # Arrows
    b.append(line(114, 112, 198, 78, C_BLUE, 1.4, "", "arr-b"))
    b.append(halo_tx(156, 86, "Prompt", 7.5, 600, "middle", C_BLUE))
    b.append(line(198, 96, 114, 126, C_INK, 1.3, "3 2", "arr-k"))
    b.append(halo_tx(156, 122, "工具参数", 7.5, 600, "middle"))

    b.append(line(114, 144, 198, 170, C_AMBER, 1.4, "", "arr-o"))
    b.append(halo_tx(156, 164, "执行指令", 7.5, 600, "middle", C_AMBER))
    b.append(line(198, 188, 114, 154, C_GREEN, 1.3, "3 2", "arr-g"))
    b.append(halo_tx(156, 187, "测试结果", 7.5, 600, "middle", C_GREEN))

    # Right: Resource Utilization Bars
    b.append(panel(384, 30, 282, 196, "始终驻留 (9 s/轮): 内存先于 CPU 超限", C_RED))
    ax_l, ax_r = 456, 636
    def sx(pct):
        return ax_l + (pct / 200.0) * (ax_r - ax_l)

    b.append(line(sx(100), 58, sx(100), 184, C_RED, 1.3, "4 3"))
    b.append(halo_tx(sx(100), 66, "100% 容量", 7.6, 700, "middle", C_RED))

    bars = [
        ("CPU 核", 30 / 48 * 100, "30/48 (62.5%)", C_GREEN),
        ("模型并发", 270 / 320 * 100, "270/320 (84%)", C_BLUE),
        ("环境内存", 600 / 358 * 100, "600/358 GiB (168%)", C_RED),
    ]
    for i, (lbl, pct, val, col) in enumerate(bars):
        yy = 82 + i * 36
        b.append(tx(394, yy + 14, lbl, 8.2, 600))
        b.append(box(ax_l, yy, sx(pct) - ax_l, 20, col, 0.24, 3))
        b.append(halo_tx(sx(pct) - 6 if pct > 120 else sx(pct) + 6, yy + 13, val, 7.6, 700, "end" if pct > 120 else "start", col))

    b.append(line(ax_l, 184, ax_r, 184, C_INK, 1.1))
    for p in [0, 50, 100, 150, 200]:
        b.append(tx(sx(p), 196, f"{p}%", 7.5, 400, "middle", C_MUTED))
    b.append(tx(525, 214, "调用变慢至 12 s -> 并发 360 槽, 内存 780 GiB", 7.6, 600, "middle", C_MUTED))

    write_svg("figure-11-01.svg", 680, 240, "\n".join(b))


# ============================================================
# 2. figure-11-02.svg: 三级隔离边界与 DSec 沙箱三向防护架构 (680 x 270)
# ============================================================
def gen_02():
    b = [tx(340, 18, "进程 / 容器 / microVM 三级隔离架构与沙箱三向防护", 11.5, 700, "middle")]
    # Top row: 3 isolation architectures
    cols = [
        ("1. 进程隔离", "私有地址空间", "共享宿主内核", C_BLUE, 14),
        ("2. 容器隔离", "Namespace", "共享宿主内核", C_AMBER, 236),
        ("3. microVM (Firecracker)", "独立内核", "宿主操作系统内核", C_GREEN, 458),
    ]
    for title, top_txt, bot_txt, col, px in cols:
        b.append(panel(px, 30, 208, 104, title, col))
        b.append(box(px + 14, 54, 84, 30, col, 0.18, 3))
        b.append(tx(px + 56, 67, "T0", 7.8, 700, "middle", col))
        b.append(tx(px + 56, 78, top_txt, 7.5, 400, "middle"))
        b.append(box(px + 110, 54, 84, 30, col, 0.18, 3))
        b.append(tx(px + 152, 67, "T1", 7.8, 700, "middle", col))
        b.append(tx(px + 152, 78, top_txt, 7.5, 400, "middle"))
        b.append(box(px + 14, 96, 180, 26, C_MUTED, 0.12, 3))
        b.append(tx(px + 104, 112, bot_txt, 7.8, 600, "middle"))

    # Bottom row: DSec 3-way sandbox defense
    b.append(panel(14, 144, 652, 114, "DSec 沙箱三向防护架构", C_PURPLE))
    # Left neighbor
    b.append(box(30, 178, 108, 54, C_MUTED, 0.10, 4, 1.1, "3 2"))
    b.append(tx(84, 201, "其他沙箱", 8.2, 600, "middle"))
    b.append(tx(84, 215, "宿主资源", 7.6, 400, "middle", C_MUTED))

    # Center Sandbox
    b.append(box(208, 166, 264, 80, C_BLUE, 0.08, 5, 1.3))
    b.append(tx(340, 181, "沙箱边界 (输出/写盘设上限)", 8.0, 700, "middle", C_BLUE))
    b.append(box(224, 192, 102, 42, C_RED, 0.16, 3))
    b.append(tx(275, 210, "Agent 进程", 8.2, 700, "middle", C_RED))
    b.append(tx(275, 224, "(不可信 / root)", 7.5, 400, "middle"))

    b.append(box(366, 192, 92, 42, C_GREEN, 0.16, 3))
    b.append(tx(412, 210, "平台代理", 8.0, 700, "middle", C_GREEN))
    b.append(tx(412, 224, "受控 Socket", 7.5, 400, "middle"))

    # Right External Net
    b.append(box(542, 178, 108, 54, C_AMBER, 0.14, 4))
    b.append(tx(596, 201, "外部网络", 8.2, 600, "middle", C_AMBER))
    b.append(tx(596, 215, "白名单源", 7.6, 400, "middle"))

    # Three walls
    b.append(line(138, 205, 208, 205, C_INK, 1.4, "", "arr-k"))
    b.append(halo_tx(173, 199, "虚拟化配额", 7.6, 700, "middle", C_PURPLE))
    b.append(line(326, 213, 366, 213, C_RED, 1.4, "", "arr-r"))
    b.append(halo_tx(346, 203, "AppArmor", 7.5, 700, "middle", C_RED))
    b.append(line(472, 205, 542, 205, C_AMBER, 1.4, "", "arr-o"))
    b.append(halo_tx(507, 199, "eBPF 过滤", 7.6, 700, "middle", C_AMBER))

    write_svg("figure-11-02.svg", 680, 270, "\n".join(b))


# ============================================================
# 3. figure-11-03.svg: 虚拟块设备双份缓存 vs virtio-pmem DAX 共享架构 (680 x 240)
# ============================================================
def gen_03():
    b = [tx(340, 18, "microVM 镜像内存架构：块设备副本膨胀 vs virtio-pmem DAX 直映", 11.5, 700, "middle")]
    # Left: Virtual Block Device (Duplicate page cache)
    b.append(panel(14, 30, 318, 196, "传统虚拟块设备：每台 VM 各自缓存一份镜像页", C_RED))
    for i in range(3):
        vx = 28 + i * 100
        b.append(box(vx, 58, 88, 56, C_RED, 0.14, 4))
        b.append(tx(vx + 44, 74, f"microVM {i+1}", 8.0, 700, "middle", C_RED))
        b.append(box(vx + 8, 82, 72, 24, C_RED, 0.22, 2))
        b.append(tx(vx + 44, 97, "镜像页副本", 7.6, 600, "middle", C_RED))
        b.append(line(173, 152, vx + 44, 114, C_RED, 1.3, "", "arr-r"))

    b.append(halo_tx(173, 136, "经虚拟块设备复制多份", 7.6, 600, "middle", C_RED))
    b.append(box(48, 152, 250, 56, C_MUTED, 0.12, 4))
    b.append(tx(173, 174, "宿主机 Page Cache", 8.5, 700, "middle"))
    b.append(tx(173, 192, "只读镜像页 (与 VM 重复占用)", 7.6, 400, "middle", C_MUTED))

    # Right: virtio-pmem + DAX + virtio-balloon
    b.append(panel(348, 30, 318, 196, "DSec 优化：virtio-pmem DAX 直映 + DAMON 回收", C_GREEN))
    for i in range(3):
        vx = 362 + i * 100
        b.append(box(vx, 58, 88, 56, C_GREEN, 0.14, 4))
        b.append(tx(vx + 44, 74, f"microVM {i+1}", 8.0, 700, "middle", C_GREEN))
        b.append(box(vx + 8, 82, 72, 24, C_BLUE, 0.10, 2, 1.0, "3 2"))
        b.append(tx(vx + 44, 97, "映射宿主机页", 7.5, 600, "middle", C_BLUE))
        b.append(line(vx + 44, 114, 507, 152, C_GREEN, 1.3, "3 2", "arr-g"))

    b.append(halo_tx(507, 136, "DAX 零副本直接映射 (-40% 峰值)", 7.6, 700, "middle", C_GREEN))
    b.append(box(382, 152, 250, 56, C_GREEN, 0.14, 4))
    b.append(tx(507, 172, "宿主机 Page Cache (唯一一份)", 8.5, 700, "middle", C_GREEN))
    b.append(tx(507, 188, "页表结构占 1/64 | DAMON+Balloon 回收冷页", 7.5, 400, "middle"))

    write_svg("figure-11-03.svg", 680, 240, "\n".join(b))


# ============================================================
# 4. figure-11-04.svg: 模板共享分层架构与四种加载模式对比 (680 x 240)
# ============================================================
def gen_04():
    b = [tx(340, 18, "环境模板共享架构与四种本地加载方式的内存占用 (例 11-2)", 11.5, 700, "middle")]
    # Left: Template + Private + Active Memory Architecture
    b.append(panel(14, 30, 302, 196, "单个活跃环境的内存三层构成", C_BLUE))
    b.append(box(28, 56, 128, 46, C_BLUE, 0.16))
    b.append(tx(92, 75, "共享只读模板", 8.2, 700, "middle", C_BLUE))
    b.append(tx(92, 90, "2 GiB 文件与依赖", 7.5, 400, "middle"))

    b.append(box(172, 56, 130, 46, C_AMBER, 0.16))
    b.append(tx(237, 75, "环境私有数据", 8.2, 700, "middle", C_AMBER))
    b.append(tx(237, 90, "128M 脏页 + 4M 管理", 7.5, 400, "middle"))

    b.append(line(92, 102, 150, 142, C_BLUE, 1.3, "", "arr-b"))
    b.append(line(237, 102, 180, 142, C_AMBER, 1.3, "", "arr-o"))
    b.append(halo_tx(165, 126, "按需加载访问页", 7.5, 600, "middle"))

    b.append(box(44, 142, 242, 66, C_GREEN, 0.14))
    b.append(tx(165, 162, "活跃环境内存 (2 GiB 配额)", 8.5, 700, "middle", C_GREEN))
    b.append(tx(165, 178, "工具进程 + 工作页 + 缓冲区", 7.6, 400, "middle"))
    b.append(tx(165, 194, "DSec 实测仅读镜像 4%–13%", 7.5, 600, "middle", C_MUTED))

    # Right: 4 loading strategies horizontal bars
    b.append(panel(330, 30, 336, 196, "100 个环境加载 2 GiB 模板的每环境占用 (MiB)", C_MUTED))
    ax_l, ax_r = 414, 636
    def sx(mib):
        return ax_l + (mib / 2300.0) * (ax_r - ax_l)

    items = [
        ("完整复制", 2052, "2,052 (共 200 GiB)", C_RED),
        ("按需加载", 516, "516 (共 50 GiB)", C_AMBER),
        ("保留热点页", 388, "388 (共 38 GiB)", C_BLUE),
        ("仅私有页", 132, "132 (共 13 GiB)", C_GREEN),
    ]
    for i, (lbl, mib, txt, col) in enumerate(items):
        yy = 66 + i * 32
        b.append(tx(340, yy + 14, lbl, 8.0, 600))
        b.append(box(ax_l, yy, sx(mib) - ax_l, 18, col, 0.24, 3))
        if mib > 1500:
            b.append(tx(sx(mib) - 6, yy + 12, txt, 7.5, 700, "end", col))
        else:
            b.append(tx(sx(mib) + 6, yy + 12, txt, 7.5, 700, "start", col))

    b.append(line(ax_l, 194, ax_r, 194, C_INK, 1.1))
    for v in [0, 500, 1000, 1500, 2000]:
        b.append(tx(sx(v), 206, str(v), 7.5, 400, "middle", C_MUTED))
    b.append(tx(498, 220, "另含 1 份共享 2 GiB 模板; 25 GbE 取回+加载耗时 (Vfetch+Vinstall)/B", 7.5, 400, "middle", C_MUTED))

    write_svg("figure-11-04.svg", 680, 240, "\n".join(b))


# ============================================================
# 5. figure-11-05.svg: 长间隔挂起释放 vs 每轮重建环境架构 (680 x 250)
# ============================================================
def gen_05():
    b = [tx(340, 18, "等待期间的内存释放策略：长间隔挂起 vs 轮间提前重建", 11.5, 700, "middle")]
    # Top: Long-interval suspend in RL (DSec)
    b.append(panel(14, 30, 652, 86, "场景 A (RL 被抢占数小时): 9 s 保存+恢复换取数小时释放 70 TB (32K 沙箱)", C_PURPLE))
    b.append(tx(24, 66, "GPU 作业", 8.0, 600))
    b.append(box(96, 52, 130, 18, C_BLUE, 0.22, 2))
    b.append(tx(161, 64, "训练 / Rollout", 7.6, 600, "middle", C_BLUE))
    b.append(box(226, 52, 260, 18, C_RED, 0.12, 2, 1.0, "3 2"))
    b.append(tx(356, 64, "GPU 被抢占中断 (1–3 小时)", 7.8, 700, "middle", C_RED))
    b.append(box(486, 52, 160, 18, C_BLUE, 0.22, 2))
    b.append(tx(566, 64, "恢复训练", 7.6, 600, "middle", C_BLUE))

    b.append(tx(24, 94, "沙箱内存", 8.0, 600))
    b.append(box(96, 80, 130, 18, C_GREEN, 0.22, 2))
    b.append(tx(161, 92, "驻留 2 GiB/个", 7.5, 600, "middle", C_GREEN))
    b.append(box(226, 80, 32, 18, C_AMBER, 0.30, 2))
    b.append(tx(242, 92, "存8s", 7.5, 600, "middle", C_AMBER))
    b.append(box(258, 80, 202, 18, C_MUTED, 0.06, 2, 1.0, "2 2"))
    b.append(tx(359, 92, "内存已彻底释放 (省 800x)", 7.6, 700, "middle", C_GREEN))
    b.append(box(460, 80, 26, 18, C_AMBER, 0.30, 2))
    b.append(tx(473, 92, "1s", 7.5, 600, "middle", C_AMBER))
    b.append(box(486, 80, 160, 18, C_GREEN, 0.22, 2))
    b.append(tx(566, 92, "恢复驻留", 7.5, 600, "middle", C_GREEN))

    # Bottom: Per-round rebuild for code repair (60 GiB*s -> 18 GiB*s)
    b.append(panel(14, 124, 652, 114, "场景 B (9 s 模型等待): 轮间销毁并在模型结束前 2 s 提前重建 (60 -> 18 GiB·s)", C_GREEN))
    ax_l, ax_r = 96, 646
    def sx(s):
        return ax_l + (s / 30.0) * (ax_r - ax_l)

    b.append(tx(24, 162, "串行路径", 8.0, 600))
    b.append(tx(24, 192, "环境占用", 8.0, 600))
    for r in range(3):
        t0 = r * 10
        # Model 9s
        b.append(segment(sx(t0), 148, sx(t0 + 9) - sx(t0), 18, C_BLUE, 0.20, 2))
        b.append(tx(sx(t0 + 4.5), 160, f"模型 {r+1} (9 s)", 7.6, 600, "middle", C_BLUE))
        # Tool 1s
        b.append(segment(sx(t0 + 9), 148, sx(t0 + 10) - sx(t0 + 9), 18, C_AMBER, 0.28, 2))
        b.append(tx(sx(t0 + 9.5), 160, "1s", 7.5, 600, "middle", C_AMBER))
        # Env active: t0+7 .. t0+10 (2s prepare + 1s tool)
        b.append(segment(sx(t0 + 7), 178, sx(t0 + 9) - sx(t0 + 7), 18, C_GREEN, 0.16, 2))
        b.append(tx(sx(t0 + 8), 190, "备2s", 7.5, 600, "middle", C_GREEN))
        b.append(segment(sx(t0 + 9), 178, sx(t0 + 10) - sx(t0 + 9), 18, C_AMBER, 0.28, 2))
        b.append(tx(sx(t0 + 9.5), 190, "1s", 7.5, 600, "middle", C_AMBER))
        # Idle memory freed: t0 .. t0+7
        b.append(box(sx(t0) + 1, 178, sx(t0 + 7) - sx(t0) - 2, 18, C_MUTED, 0.05, 2, 0.9, "2 2"))
        b.append(tx(sx(t0 + 3.5), 190, "释放 (0 GiB)", 7.5, 400, "middle", C_MUTED))

    for t in [0, 5, 10, 15, 20, 25, 30]:
        b.append(tx(sx(t), 212, f"{t}s", 7.5, 400, "middle", C_MUTED))
    b.append(tx(371, 228, "平均内存: 600 GiB -> 180 GiB (m5d.metal 358 GiB 可容纳), CPU 仅 30 -> 33 核", 7.6, 600, "middle", C_GREEN))

    write_svg("figure-11-05.svg", 680, 250, "\n".join(b))


# ============================================================
# 6. figure-11-06.svg: SpecBox 流式预测提前准备时序比较 (680 x 250)
# ============================================================
def gen_06():
    b = [tx(340, 18, "SpecBox 预测提前准备时序对比 (准备 P=2 s, 准确率 h=0.75)", 11.5, 700, "middle")]
    b.append(panel(14, 30, 652, 206, "虚线标出第 4 s 工具调用到达时刻：过早准备增加空闲内存占用", C_MUTED))
    ax_l, ax_r = 166, 636
    def sx(s):
        return ax_l + (s / 6.5) * (ax_r - ax_l)

    b.append(line(sx(4), 56, sx(4), 206, C_RED, 1.3, "4 3"))
    b.append(halo_tx(sx(4), 64, "第 4 s 调用到达", 7.8, 700, "middle", C_RED))

    rows = [
        ("1. 按需创建 (等 2 s)", [(4, 6, C_BLUE, "准备 2 s", 0.22)], "平均等 2.0 s"),
        ("2. 提前 1 s 命中", [(3, 5, C_BLUE, "准备 2 s (等 1 s)", 0.22)], "平均等 1.25 s"),
        ("3. 提前 2 s 命中 (最优)", [(2, 4, C_GREEN, "恰好第 4 s 就绪", 0.24)], "平均等 0.5 s"),
        ("4. 提前 3 s 命中 (过早)", [(1, 3, C_BLUE, "准备 2 s", 0.22), (3, 4, C_AMBER, "空等 1 s", 0.28)], "多占 1.5 GiB·s"),
        ("5. 提前 2 s 猜错取消", [(2, 4, C_MUTED, "误选取消", 0.16), (4, 6, C_RED, "重建 2 s", 0.22)], "回退按需"),
    ]
    for i, (lbl, segs, note) in enumerate(rows):
        yy = 74 + i * 26
        b.append(tx(24, yy + 13, lbl, 7.8, 600))
        for t0, t1, col, stxt, op in segs:
            b.append(segment(sx(t0), yy, sx(t1) - sx(t0), 18, col, op, 2))
            b.append(tx(sx((t0 + t1) / 2), yy + 12, stxt, 7.5, 600, "middle", col))
        b.append(tx(sx(6.05), yy + 13, note, 7.5, 600, "start", C_MUTED))

    b.append(line(ax_l, 208, ax_r, 208, C_INK, 1.0))
    for t in [0, 1, 2, 3, 4, 5, 6]:
        b.append(tx(sx(t), 220, f"{t}s", 7.5, 400, "middle", C_MUTED))
    b.append(tx(401, 231, "预期等待 E[W] = P - h·min(P, L)", 7.8, 600, "middle"))
    write_svg("figure-11-06.svg", 680, 250, "\n".join(b))


# ============================================================
# 7. figure-11-07.svg: 跨节点碎片整理与 DSec 无状态调度架构 (680 x 240)
# ============================================================
def gen_07():
    b = [tx(340, 18, "异构节点碎片迁移整理与 DSec 两级无状态并发放置架构", 11.5, 700, "middle")]
    # Left: Node 1 & Node 2 migration
    b.append(panel(14, 30, 316, 196, "例 11-3: 迁出 8 核任务解决碎片", C_BLUE))
    b.append(tx(172, 60, "目标: 同节点 4 H100 + 16 CPU 核", 8.0, 700, "middle", C_BLUE))

    b.append(box(26, 72, 138, 88, C_GREEN, 0.12))
    b.append(tx(95, 88, "N1: DGX H100", 8.2, 700, "middle", C_GREEN))
    b.append(tx(95, 104, "空闲: 4 H100", 7.8, 600, "middle"))
    b.append(tx(95, 120, "原余: 8 核 (缺)", 7.6, 400, "middle", C_RED))
    b.append(tx(95, 136, "迁后: 16 核 (稳)", 7.6, 700, "middle", C_GREEN))

    b.append(box(180, 72, 138, 88, C_AMBER, 0.12))
    b.append(tx(249, 88, "N2: DGX A100", 8.2, 700, "middle", C_AMBER))
    b.append(tx(249, 104, "空闲: 4 A100", 7.8, 600, "middle"))
    b.append(tx(249, 120, "原余: 32 核", 7.6, 400, "middle"))
    b.append(tx(249, 136, "收后: 24 核", 7.6, 600, "middle", C_AMBER))

    b.append(line(144, 148, 200, 148, C_AMBER, 1.5, "", "arr-o"))
    b.append(halo_tx(172, 170, "迁出 8 核 (4 s)", 7.6, 700, "middle", C_AMBER))
    b.append(tx(172, 206, "24 s 完工 (比等待 32 s 早 8 s)", 7.6, 600, "middle", C_GREEN))

    # Right: DSec Two-level Stateless Scheduler
    b.append(panel(344, 30, 322, 196, "DSec 5,000+/s 沙箱创建：无状态随机抽样调度", C_PURPLE))
    b.append(box(358, 88, 112, 68, C_PURPLE, 0.16))
    b.append(tx(414, 110, "无状态调度器", 8.5, 700, "middle", C_PURPLE))
    b.append(tx(414, 125, "定期汇总视图", 7.6, 400, "middle"))
    b.append(tx(414, 138, "+ 本地新增账本", 7.6, 600, "middle", C_PURPLE))

    nodes = [("节点 A 70%", C_MUTED, 0.10), ("节点 B 35% (选)", C_GREEN, 0.22), ("节点 C 55%", C_MUTED, 0.10), ("节点 D 80%", C_RED, 0.12)]
    for i, (ntxt, col, op) in enumerate(nodes):
        ny = 56 + i * 32
        b.append(box(534, ny, 118, 24, col, op, 3))
        b.append(tx(593, ny + 15, ntxt, 7.6, 700 if i == 1 else 400, "middle", col if i == 1 else C_INK))
        if i in (1, 2):
            b.append(line(470, 115, 534, ny + 12, C_GREEN if i == 1 else C_MUTED, 1.3, "" if i == 1 else "3 2", "arr-g" if i == 1 else "arr-m"))

    b.append(halo_tx(502, 82, "抽样 k 个", 7.5, 600, "middle", C_PURPLE))
    b.append(tx(505, 204, "节点本地检查容量: 不足则拒绝并改选", 7.6, 600, "middle", C_MUTED))

    write_svg("figure-11-07.svg", 680, 240, "\n".join(b))


# ============================================================
# 8. figure-11-08.svg: 超线程核争用与 Core Scheduling 隔离架构 (680 x 210)
# ============================================================
def gen_08():
    b = [tx(340, 18, "混部 CPU QoS 隔离：SMT 核内争用 vs Core Scheduling", 11.5, 700, "middle")]
    # Left: SCHED_IDLE without core scheduling (+45%)
    b.append(panel(14, 30, 318, 166, "仅 SCHED_IDLE：LS 耗时仍增约 45%", C_RED))
    b.append(box(32, 58, 282, 122, C_MUTED, 0.05, 5))
    b.append(tx(173, 73, "同一个物理核 (开启 SMT 超线程)", 8.0, 600, "middle"))
    b.append(box(46, 84, 120, 40, C_BLUE, 0.20))
    b.append(tx(106, 102, "硬件线程 0", 8.0, 700, "middle", C_BLUE))
    b.append(tx(106, 115, "LS 在线任务", 7.6, 600, "middle"))
    b.append(box(180, 84, 120, 40, C_RED, 0.20))
    b.append(tx(240, 102, "硬件线程 1", 8.0, 700, "middle", C_RED))
    b.append(tx(240, 115, "BE 离线任务", 7.6, 600, "middle", C_RED))

    b.append(box(46, 138, 254, 30, C_RED, 0.12, 3, 1.0, "3 2"))
    b.append(tx(173, 156, "争用执行单元、L1 缓存与内存带宽", 7.8, 600, "middle", C_RED))

    # Right: Core scheduling (+17%)
    b.append(panel(348, 30, 318, 166, "开启 Core Scheduling：LS 增幅降至 17%", C_GREEN))
    b.append(box(366, 58, 282, 122, C_MUTED, 0.05, 5))
    b.append(tx(507, 73, "同一个物理核 (同组独占)", 8.0, 600, "middle"))
    b.append(box(380, 84, 120, 40, C_BLUE, 0.20))
    b.append(tx(440, 102, "硬件线程 0", 8.0, 700, "middle", C_BLUE))
    b.append(tx(440, 115, "LS 在线任务", 7.6, 600, "middle"))
    b.append(box(514, 84, 120, 40, C_MUTED, 0.06, 4, 1.0, "3 2"))
    b.append(tx(574, 102, "硬件线程 1", 8.0, 600, "middle", C_MUTED))
    b.append(tx(574, 115, "空闲 / 同组任务", 7.6, 400, "middle", C_MUTED))

    b.append(box(380, 138, 254, 30, C_GREEN, 0.14, 3))
    b.append(tx(507, 156, "消除核内争用 (仅余整机降频与 LLC 干扰)", 7.8, 600, "middle", C_GREEN))

    write_svg("figure-11-08.svg", 680, 210, "\n".join(b))


# ============================================================
# 9. figure-11-09.svg: RLBoost 权重分发出口瓶颈架构 (680 x 240)
# ============================================================
def gen_09():
    b = [tx(340, 18, "RL 临时生成池扩容：共享 200 Gbit/s 发送出口架构 (例 11-4)", 11.5, 700, "middle")]
    b.append(panel(14, 30, 652, 196, "6 个 TP=2 临时 Rollout 实例从同一训练出口拉取 16.38 GB 权重 (共 98.3 GB)", C_BLUE))

    # Left: Training Group
    b.append(box(32, 82, 132, 92, C_PURPLE, 0.16))
    b.append(tx(98, 106, "训练组 (8x H100)", 8.5, 700, "middle", C_PURPLE))
    b.append(tx(98, 122, "BF16 权重 16.38 GB", 7.6, 400, "middle"))
    b.append(tx(98, 138, "出口: 200 Gbit/s", 7.8, 700, "middle", C_RED))
    b.append(tx(98, 152, "(25 GB/s 前端网卡)", 7.5, 400, "middle", C_MUTED))

    # Hub / Bottleneck
    b.append(line(164, 128, 260, 128, C_RED, 2.0, "", "arr-r"))
    b.append(halo_tx(212, 118, "共发 98.3 GB", 7.8, 700, "middle", C_RED))
    b.append(box(260, 108, 76, 40, C_AMBER, 0.18))
    b.append(tx(298, 126, "数据中心网", 7.8, 700, "middle", C_AMBER))
    b.append(tx(298, 139, "总下界 3.93 s", 7.5, 600, "middle"))

    # Right: 6 Rollout instances (routed cleanly via vertical distribution bus at x=362)
    b.append(line(336, 128, 362, 128, C_BLUE, 1.4))
    b.append(line(362, 72, 362, 184, C_BLUE, 1.4))
    for i in range(6):
        col_i = i // 3
        row_i = i % 3
        ix = 384 + col_i * 138
        iy = 58 + row_i * 54
        b.append(box(ix, iy, 124, 42, C_BLUE, 0.16, 4))
        b.append(tx(ix + 62, iy + 17, f"Rollout 实例 {i+1} (TP=2)", 7.8, 700, "middle", C_BLUE))
        b.append(tx(ix + 62, iy + 31, "50 Gbit/s -> 2.62 s", 7.5, 400, "middle", C_MUTED))
        if col_i == 0:
            b.append(line(362, iy + 21, ix, iy + 21, C_BLUE, 1.2, "", "arr-b"))
        else:
            # Route over the top/middle gap cleanly
            gy = iy - 6
            b.append(line(362, iy + 21, 372, iy + 21, C_BLUE, 1.0, "3 2"))
            b.append(line(372, iy + 21, 372, gy, C_BLUE, 1.0, "3 2"))
            b.append(line(372, gy, 514, gy, C_BLUE, 1.0, "3 2"))
            b.append(line(514, gy, 514, iy + 21, C_BLUE, 1.0, "3 2"))
            b.append(line(514, iy + 21, ix, iy + 21, C_BLUE, 1.0, "3 2", "arr-b"))

    b.append(tx(340, 214, "单份接收 >= 2.62 s, 6 路并发受限于 200 Gbit/s 出口 >= 3.93 s (另加 GPU 加载)", 7.6, 600, "middle"))
    write_svg("figure-11-09.svg", 680, 240, "\n".join(b))


# ============================================================
# 10. figure-11-10.svg: Agent 循环归属演进架构 (DSec -> V4.1) (680 x 240)
# ============================================================
def gen_10():
    b = [tx(340, 18, "Agent 循环状态放置演进：从 GPU 容器迁入长寿命 CPU 平台", 11.5, 700, "middle")]
    # Top: Early DSec
    b.append(panel(14, 30, 652, 92, "早期架构：Agent 循环在可抢占 GPU 容器 -> 抢占需重放日志", C_RED))
    b.append(box(32, 54, 290, 56, C_RED, 0.10, 4, 1.1, "3 2"))
    b.append(tx(177, 68, "可抢占 GPU 容器", 7.8, 700, "middle", C_RED))
    b.append(box(44, 76, 80, 26, C_BLUE, 0.18, 3))
    b.append(tx(84, 92, "模型服务", 7.6, 600, "middle"))
    b.append(box(134, 76, 80, 26, C_PURPLE, 0.18, 3))
    b.append(tx(174, 92, "RL 框架", 7.6, 600, "middle"))
    b.append(box(224, 76, 86, 26, C_RED, 0.24, 3))
    b.append(tx(267, 92, "Agent 循环", 7.6, 700, "middle", C_RED))

    b.append(line(322, 86, 430, 86, C_RED, 1.4, "3 2", "arr-r"))
    b.append(halo_tx(376, 78, "恢复时命令重放", 7.5, 600, "middle", C_RED))

    b.append(box(430, 54, 218, 56, C_GREEN, 0.12, 4))
    b.append(tx(539, 72, "长寿命 CPU 沙箱平台", 8.0, 700, "middle", C_GREEN))
    b.append(tx(539, 92, "沙箱文件与进程保留", 7.6, 400, "middle"))

    # Bottom: DeepSeek V4.1
    b.append(panel(14, 132, 652, 94, "DeepSeek V4.1：Agent 循环迁入 CPU 平台 -> GPU 抢占直连", C_GREEN))
    b.append(box(32, 156, 220, 56, C_BLUE, 0.12, 4))
    b.append(tx(142, 170, "可抢占 GPU 资源", 7.8, 700, "middle", C_BLUE))
    b.append(box(48, 178, 88, 26, C_BLUE, 0.20, 3))
    b.append(tx(92, 194, "模型服务", 7.6, 600, "middle"))
    b.append(box(148, 178, 88, 26, C_PURPLE, 0.20, 3))
    b.append(tx(192, 194, "RL 框架", 7.6, 600, "middle"))

    b.append(line(252, 188, 360, 188, C_GREEN, 1.5, "", "arr-g"))
    b.append(halo_tx(306, 180, "抢占后直连", 7.6, 700, "middle", C_GREEN))

    b.append(box(360, 156, 288, 56, C_GREEN, 0.16, 4))
    b.append(tx(504, 170, "CPU Worker 容器 (完整 Rollout 状态)", 7.8, 700, "middle", C_GREEN))
    b.append(box(376, 178, 120, 26, C_GREEN, 0.24, 3))
    b.append(tx(436, 194, "Agent 循环 (常驻)", 7.6, 700, "middle", C_GREEN))
    b.append(box(510, 178, 122, 26, C_AMBER, 0.18, 3))
    b.append(tx(571, 194, "沙箱文件与进程", 7.6, 600, "middle"))

    write_svg("figure-11-10.svg", 680, 240, "\n".join(b))


# ============================================================
# 11. figure-11-11.svg: 流式验证重叠与 DSec CUDA 验证后端架构 (680 x 240)
# ============================================================
def gen_11():
    b = [tx(340, 18, "流式验证提交时序与 DSec CUDA 性能验证后端架构", 11.5, 700, "middle")]
    # Left: Streaming vs Batch wait
    b.append(panel(14, 30, 326, 196, "样本到达 (0/10/20 s) 提交时机差 20 s", C_BLUE))
    ax_l, ax_r = 74, 320
    def sx(s):
        return ax_l + (s / 52.0) * (ax_r - ax_l)

    b.append(tx(24, 78, "流式提交", 7.8, 700, "start", C_GREEN))
    b.append(tx(24, 90, "(30 s 完)", 7.5, 400, "start", C_GREEN))
    for i in range(3):
        b.append(segment(sx(i * 10), 70, sx((i + 1) * 10) - sx(i * 10), 18, C_GREEN, 0.22, 2))
        b.append(tx(sx(i * 10 + 5), 82, f"样{i+1}", 7.5, 600, "middle", C_GREEN))

    b.append(tx(24, 126, "凑批提交", 7.8, 700, "start", C_RED))
    b.append(tx(24, 138, "(50 s 完)", 7.5, 400, "start", C_RED))
    b.append(box(sx(0), 118, sx(20) - sx(0), 18, C_MUTED, 0.08, 2, 1.0, "2 2"))
    b.append(tx(sx(10), 130, "干等至第 20 s", 7.5, 400, "middle", C_MUTED))
    for i in range(3):
        b.append(segment(sx(20 + i * 10), 118, sx(30 + i * 10) - sx(20 + i * 10), 18, C_RED, 0.22, 2))
        b.append(tx(sx(25 + i * 10), 130, f"样{i+1}", 7.5, 600, "middle", C_RED))

    for t in [0, 10, 20, 30, 40, 50]:
        b.append(tx(sx(t), 156, f"{t}s", 7.5, 400, "middle", C_MUTED))

    b.append(box(26, 170, 302, 44, C_AMBER, 0.10, 4))
    b.append(tx(177, 186, "DistRS 长尾估计: 9 条 1 s + 1 条 100 s", 7.6, 600, "middle"))
    b.append(tx(177, 202, "已跑 10 s 未完 -> E[S-e|S>10] = 90 s (非 0.9 s)", 7.5, 700, "middle", C_AMBER))

    # Right: DSec CUDA Verification Backend Architecture
    b.append(panel(354, 30, 312, 196, "DSec CUDA 性能验证三层解耦后端", C_PURPLE))
    b.append(box(370, 60, 124, 52, C_BLUE, 0.16))
    b.append(tx(432, 82, "CPU 编译池", 8.2, 700, "middle", C_BLUE))
    b.append(tx(432, 97, "先编译, 不占 GPU", 7.5, 400, "middle"))

    b.append(line(494, 86, 530, 86, C_INK, 1.3, "", "arr-k"))
    b.append(box(530, 60, 122, 52, C_PURPLE, 0.16))
    b.append(tx(591, 82, "预热 Python 池", 8.2, 700, "middle", C_PURPLE))
    b.append(tx(591, 97, "已导库, 零启动等", 7.5, 400, "middle"))

    b.append(line(591, 112, 591, 138, C_INK, 1.3, "", "arr-k"))
    b.append(box(370, 138, 282, 52, C_GREEN, 0.14))
    b.append(tx(511, 156, "NVIDIA MIG 硬件隔离实例", 8.2, 700, "middle", C_GREEN))
    b.append(tx(511, 172, "并发核函数测量互不干扰 | 超时必杀子进程 (0.8 ms)", 7.5, 600, "middle"))

    b.append(tx(510, 212, "若仅返回超时而不杀后台线程: 竞争持续 130 ms", 7.5, 600, "middle", C_RED))
    write_svg("figure-11-11.svg", 680, 240, "\n".join(b))


# ============================================================
# 12. figure-11-12.svg: 模型服务入口、前缀缓存与路由决策架构 (680 x 250)
# ============================================================
def gen_12():
    b = [tx(340, 18, "模型服务入口架构、前缀缓存计费与双模型路由决策", 11.5, 700, "middle")]
    # Left: Gateway & Billing split
    b.append(panel(14, 30, 328, 206, "控制器 -> 服务入口 -> 双后端路径与成本构成", C_BLUE))
    b.append(box(26, 94, 72, 46, C_PURPLE, 0.16))
    b.append(tx(62, 114, "控制器", 8.2, 700, "middle", C_PURPLE))
    b.append(tx(62, 128, "30 次/s", 7.5, 400, "middle"))

    b.append(line(98, 117, 124, 117, C_INK, 1.3, "", "arr-k"))
    b.append(box(124, 88, 78, 58, C_AMBER, 0.16))
    b.append(tx(163, 106, "服务入口", 8.2, 700, "middle", C_AMBER))
    b.append(tx(163, 120, "鉴权 / 限流", 7.5, 400, "middle"))
    b.append(tx(163, 134, "前缀路由", 7.5, 600, "middle", C_AMBER))

    b.append(line(202, 102, 232, 78, C_BLUE, 1.3, "", "arr-b"))
    b.append(box(232, 54, 98, 48, C_BLUE, 0.16))
    b.append(tx(281, 72, "外部按量 API", 8.0, 700, "middle", C_BLUE))
    b.append(tx(281, 86, "Iu + Iw + Ih + O", 7.5, 400, "middle"))

    b.append(line(202, 132, 232, 154, C_GREEN, 1.3, "", "arr-g"))
    b.append(box(232, 128, 98, 48, C_GREEN, 0.16))
    b.append(tx(281, 146, "自建 B200 副本", 8.0, 700, "middle", C_GREEN))
    b.append(tx(281, 160, "按卡时分摊 F", 7.5, 400, "middle"))

    b.append(box(26, 188, 304, 38, C_MUTED, 0.08))
    b.append(tx(178, 203, "例 11-6: 8K 公共前缀 + 2K 新输入 (10 轮)", 7.6, 600, "middle"))
    b.append(tx(178, 217, "无缓存 0.20 美元 -> 5 分钟缓存 0.0744 美元 (-63%)", 7.5, 700, "middle", C_GREEN))

    # Right: Routing decision zone (Haiku vs Sonnet hit rate thresholds)
    b.append(panel(356, 30, 310, 206, "例 11-7: Sonnet 5 命中率 h 区间划分", C_GREEN))
    ax_l, ax_r = 376, 646
    def sx(h):
        return ax_l + (h / 100.0) * (ax_r - ax_l)

    b.append(tx(511, 66, "Sonnet 5 命中率 h (成功 0.98 vs 0.80)", 7.8, 600, "middle"))
    # 3 zones along horizontal bar
    b.append(box(sx(0), 80, sx(79.5) - sx(0), 34, C_RED, 0.18, 2))
    b.append(tx(sx(39.7), 96, "0%–79.5%", 8.0, 700, "middle", C_RED))
    b.append(tx(sx(39.7), 108, "Haiku 更省但超 6 s", 7.5, 400, "middle"))

    b.append(box(sx(79.5), 80, sx(91.8) - sx(79.5), 34, C_AMBER, 0.22, 2))
    b.append(tx(sx(85.6), 96, "79.5–91.8", 7.5, 700, "middle", C_AMBER))

    b.append(box(sx(91.8), 80, sx(100) - sx(91.8), 34, C_GREEN, 0.24, 2))
    b.append(tx(sx(96), 96, "达标", 7.5, 700, "middle", C_GREEN))

    b.append(line(sx(79.5), 114, sx(79.5), 124, C_AMBER, 1.1))
    b.append(tx(sx(79.5) - 6, 134, "79.5% 交点", 7.5, 700, "end", C_AMBER))
    b.append(line(sx(91.8), 114, sx(91.8), 124, C_GREEN, 1.1))
    b.append(tx(sx(91.8), 134, "91.8% 达标", 7.5, 700, "middle", C_GREEN))

    # Bottom: Self-host vs Serverless crossover
    b.append(box(370, 162, 282, 64, C_BLUE, 0.10))
    b.append(tx(511, 178, "自建 4x B200 (19,555 美元/月) vs 按量 Serverless", 7.8, 700, "middle", C_BLUE))
    b.append(tx(511, 195, "交点: 241 万项/月 (利用率 78.6% = 6.79 / 8.64)", 7.6, 600, "middle"))
    b.append(tx(511, 212, "Decode 占 63% (15.9 ms), 提速 2x -> 总省 31%", 7.5, 400, "middle", C_MUTED))

    write_svg("figure-11-12.svg", 680, 250, "\n".join(b))


# ============================================================
# 13. figure-11-13.svg: 外部系统幂等恢复与异步云端记录缺口 (680 x 230)
# ============================================================
def gen_13():
    b = [tx(340, 18, "任务恢复：外部幂等查询与异步日志缺口", 11.5, 700, "middle")]
    # Left: Idempotent Recovery
    b.append(panel(14, 30, 310, 186, "确认丢失后的幂等恢复", C_BLUE))
    b.append(box(30, 74, 84, 108, C_PURPLE, 0.14))
    b.append(tx(72, 122, "控制器", 8.2, 700, "middle", C_PURPLE))
    b.append(tx(72, 138, "(操作 ID: K)", 7.5, 400, "middle"))

    b.append(box(224, 74, 84, 108, C_GREEN, 0.14))
    b.append(tx(266, 122, "外部系统", 8.2, 700, "middle", C_GREEN))
    b.append(tx(266, 138, "(已提交 K)", 7.5, 600, "middle", C_GREEN))

    b.append(line(114, 88, 224, 88, C_INK, 1.3, "", "arr-k"))
    b.append(halo_tx(169, 82, "1. 发起 K", 7.5, 600, "middle"))

    b.append(line(224, 120, 140, 120, C_RED, 1.3, "3 2"))
    b.append(halo_tx(169, 114, "2. 确认丢失 (X)", 7.5, 600, "middle", C_RED))

    b.append(line(114, 152, 224, 152, C_BLUE, 1.4, "", "arr-b"))
    b.append(halo_tx(169, 146, "3. 按 K 查状态", 7.5, 700, "middle", C_BLUE))

    b.append(line(224, 174, 114, 174, C_GREEN, 1.4, "3 2", "arr-g"))
    b.append(halo_tx(169, 198, "已提交则直接续跑", 7.5, 600, "middle", C_GREEN))

    # Right: Async cloud upload gap
    b.append(panel(338, 30, 328, 186, "异步上传缺口：第 2 轮失败阻断进度", C_RED))
    rounds = [("R1: 测试", True), ("R2: 改代码", False), ("R3: 再测试", True)]
    for i, (rtxt, ok) in enumerate(rounds):
        rx = 418 + i * 82
        b.append(tx(rx + 36, 64, rtxt, 7.6, 600, "middle"))
        # Local
        b.append(box(rx, 76, 72, 30, C_GREEN, 0.20, 3))
        b.append(tx(rx + 36, 94, "OK", 7.8, 700, "middle", C_GREEN))
        # Cloud
        col_c = C_BLUE if ok else C_RED
        b.append(box(rx, 120, 72, 30, col_c, 0.20, 3, 1.1, "" if ok else "3 2"))
        b.append(tx(rx + 36, 138, "OK" if ok else "失败", 7.8, 700, "middle", col_c))

    b.append(tx(348, 94, "本地", 7.8, 700))
    b.append(tx(348, 138, "云端", 7.8, 700))
    b.append(tx(348, 178, "连续进度", 7.8, 700, "start", C_RED))
    b.append(box(418, 162, 72, 26, C_GREEN, 0.16, 3))
    b.append(tx(454, 178, "至 R1", 7.5, 600, "middle", C_GREEN))
    b.append(box(500, 162, 154, 26, C_RED, 0.14, 3, 1.0, "3 2"))
    b.append(tx(577, 178, "缺 R2, 禁跳至 R3", 7.5, 700, "middle", C_RED))

    b.append(tx(502, 204, "ACID 提交单元: 本地须 fsync() 落盘", 7.5, 600, "middle", C_MUTED))
    write_svg("figure-11-13.svg", 680, 230, "\n".join(b))


# ============================================================
# 14. figure-11-14.svg: 24s 期限最终定型架构与有限恢复树 (680 x 250)
# ============================================================
def gen_14():
    b = [tx(340, 18, "代码修复平台 24 秒期限最终架构与有限恢复决策树", 11.5, 700, "middle")]
    # Left: Final winning architecture (12 B200 replicas + 1 m5d.metal)
    b.append(panel(14, 30, 366, 206, "例 11-9 最优定型：12 快速副本 + 每轮重建 (21 s < 24 s)", C_GREEN))
    b.append(box(28, 56, 164, 58, C_BLUE, 0.16))
    b.append(tx(110, 74, "12 个 V4-Flash 副本", 8.2, 700, "middle", C_BLUE))
    b.append(tx(110, 88, "48 B200 (16 会话/副本)", 7.6, 400, "middle"))
    b.append(tx(110, 102, "6 s/轮 | 180/192 并发槽", 7.6, 600, "middle", C_BLUE))

    b.append(box(204, 56, 162, 58, C_GREEN, 0.16))
    b.append(tx(285, 74, "1 台 m5d.metal", 8.2, 700, "middle", C_GREEN))
    b.append(tx(285, 88, "每轮模型期提前 2 s 重建", 7.6, 400, "middle"))
    b.append(tx(285, 102, "33/48 核 | 180/358 GiB", 7.6, 600, "middle", C_GREEN))

    # Timeline inside left panel
    ax_l, ax_r = 46, 356
    def sx(s):
        return ax_l + (s / 25.0) * (ax_r - ax_l)

    b.append(line(sx(24), 126, sx(24), 192, C_RED, 1.3, "4 3"))
    b.append(halo_tx(sx(24), 134, "24s期限", 7.5, 700, "middle", C_RED))

    for r in range(3):
        t0 = r * 7
        b.append(segment(sx(t0), 146, sx(t0 + 6) - sx(t0), 18, C_BLUE, 0.22, 2))
        b.append(tx(sx(t0 + 3), 158, "6s", 7.5, 600, "middle", C_BLUE))
        b.append(segment(sx(t0 + 6), 146, sx(t0 + 7) - sx(t0 + 6), 18, C_AMBER, 0.28, 2))
        b.append(segment(sx(t0 + 4), 168, sx(t0 + 7) - sx(t0 + 4), 14, C_GREEN, 0.20, 2))
        b.append(tx(sx(t0 + 5.5), 178, "3s", 7.5, 400, "middle", C_GREEN))

    b.append(tx(sx(21) + 4, 158, "21 s", 7.8, 700, "start", C_GREEN))
    b.append(tx(197, 214, "千项按时成功成本: 9.07 美元 (模型占 98%+, 95% 通过)", 7.6, 600, "middle", C_GREEN))

    # Right: Finite Recovery Decision Tree (Example 11-8)
    b.append(panel(394, 30, 272, 206, "例 11-8: 有限恢复树 (20 s 期限)", C_PURPLE))
    b.append(box(454, 56, 152, 28, C_BLUE, 0.16))
    b.append(tx(530, 73, "首次尝试 Sonnet 5 (10 s)", 7.8, 700, "middle", C_BLUE))

    # 3 branches
    b.append(line(480, 84, 434, 114, C_GREEN, 1.3, "", "arr-g"))
    b.append(line(530, 84, 530, 114, C_AMBER, 1.3, "", "arr-o"))
    b.append(line(580, 84, 622, 114, C_PURPLE, 1.3, "", "arr-p"))

    b.append(box(402, 114, 66, 36, C_GREEN, 0.20, 3))
    b.append(tx(435, 130, "成功 80%", 7.5, 700, "middle", C_GREEN))
    b.append(tx(435, 142, "10 s (按时)", 7.5, 400, "middle"))

    b.append(box(482, 114, 96, 36, C_AMBER, 0.20, 3))
    b.append(tx(530, 130, "局部修复 12%", 7.5, 700, "middle", C_AMBER))
    b.append(tx(530, 142, "+4 s", 7.5, 400, "middle"))

    b.append(box(588, 114, 68, 36, C_PURPLE, 0.20, 3))
    b.append(tx(622, 130, "直接升级 8%", 7.5, 700, "middle", C_PURPLE))
    b.append(tx(622, 142, "18 s (按时)", 7.5, 400, "middle"))

    # Sub-branches of repair
    b.append(line(506, 150, 470, 178, C_GREEN, 1.2, "", "arr-g"))
    b.append(line(554, 150, 594, 178, C_RED, 1.2, "", "arr-r"))

    b.append(box(418, 178, 92, 34, C_GREEN, 0.18, 3))
    b.append(tx(464, 193, "修复成 7.2%", 7.5, 700, "middle", C_GREEN))
    b.append(tx(464, 205, "14 s (按时)", 7.5, 400, "middle"))

    b.append(box(544, 178, 108, 34, C_RED, 0.16, 3))
    b.append(tx(598, 193, "修败升级 4.8%", 7.5, 700, "middle", C_RED))
    b.append(tx(598, 205, "22 s (超 20 s 线)", 7.5, 400, "middle", C_RED))

    b.append(tx(530, 226, "总成功 99.7% (0.0146$), 按时 95.0% (0.0153$)", 7.5, 600, "middle", C_MUTED))

    write_svg("figure-11-14.svg", 680, 250, "\n".join(b))


if __name__ == "__main__":
    for fn in [gen_01, gen_02, gen_03, gen_04, gen_05, gen_06, gen_07, gen_08, gen_09, gen_10, gen_11, gen_12, gen_13, gen_14]:
        fn()
    print("Generated 14 Chapter 11 SVGs in", OUT)

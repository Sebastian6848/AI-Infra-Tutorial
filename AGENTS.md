# AI-Infra-Tutorial Agent 协作总则

本仓库为《AI Infra 学习教程》编写工作区。所有在本仓库工作的 Agent 在每次任务开始与结束阶段，必须严格执行以下两条核心闭环约束。

---

## 一、执行前必检：强制通读 SDD 规格化文档（Pre-Flight Check）

**每次着手撰写、修订、制图、改版网站或编译 PDF 之前，必须先读取并核对 [`SDD/`](SDD/README.md) 目录下的全部权威规范文档，禁止凭记忆开工：**

1. [`SDD/README.md`](SDD/README.md)：全局索引、唯一权威规范边界与交付红线（含：未经用户明确指令，禁止擅自 `git commit` / `git push`）。
2. [`SDD/ADR-001-chapter-naming-and-roadmap.md`](SDD/ADR-001-chapter-naming-and-roadmap.md)：全书 12 章锁定标题、Markdown 文件命名、`<第 X 章：....md>` 跨章链接语法与进度矩阵。
3. [`SDD/ADR-002-chapter-structure-and-writing-spec.md`](SDD/ADR-002-chapter-structure-and-writing-spec.md)：写作视角（统一“本书 / 本章”，禁用“原书”）、公式渐进推导、概念解释、SVG 直观示意图优先准则、表头名词化、硬性排版红线（零 `——`/`—`、零 `<br>`、粗体 $\le 35$ 且表格零加粗、KaTeX/Callout 语法）与完稿自检清单。
4. [`SDD/RETROSPECTIVE.md`](SDD/RETROSPECTIVE.md)：历史用户修改意见复盘台账，汇总已踩过的坑与防呆细则，防止同类失误重演。

### 关键执行补充红线（与 SDD 协同生效）

- **前提口径自然融入**：补充公式条件、精度前提或边界约束时，须顺畅融入正文因果叙述或例题条件，禁止在结果后面生硬附加免责声明式括号。
- **插图直观性优先**：插图必须直观呈现张量切分几何、矩阵运算形态、数据通路、硬件层级、拓扑连线或时空流水线（风格对标 [`Chapters/6.1.4.svg`](Chapters/6.1.4.svg) 及 6.2.4 / 6.2.5 插图），严禁用文字框重复归纳正文。
- **字体与可视化验收**：矢量 SVG 中禁止使用在思源黑体（`Source Han Sans SC`）中易缺字的 Unicode 上下标字符（如 `₀..₉`），一律改用常规数字字符；生成或大幅修改 SVG 后，必须离屏渲染为 PNG 并目视检查，确认无文字压线、重叠、裁切与缺字方块。
- **图库目录归档规范**：各章图片一律放入 `Chapters/figures/chapter-XX/`，严禁将图片散放在 `Chapters/figures/` 根目录，Markdown 内使用 `figures/chapter-XX/...` 引用。
- **按指令控制构建与发布节奏**：用户明确要求仅审阅 Markdown 或插图（或未明确要求发布）时，禁止擅自构建/部署网页、编译 PDF 或提交远程仓库。

---

## 二、修改意见闭环：及时复盘、总结与记录（Post-Feedback Retrospective）

**每当用户提出修改意见、纠错、质疑或对输出效果不满时，完成当次修正并不算结束。在向用户汇报完成前，必须同步完成以下四步：**

1. **深度复盘（Root Cause）**：追问并定位失误的系统根因（例如：跳过 SDD 通读、前提口径未自然衔接、插图退化为文字归纳盒、未渲染检查字体/重叠、或目录放置不规范），而非仅停留在“改掉这一处字面问题”。
2. **举一反三排查（Sweep）**：检查当前章节、相邻章节及同类插图/脚本是否存在同样模式的共性隐患，能同步修复的当场一并清理，涉及大范围改动的明确向用户列出排查结果。
3. **总结并持久化记录（Record）**：
   - 将本次“用户反馈 $\to$ 根因复盘 $\to$ 可执行防呆规则 $\to$ 排查范围”按逆序或追加方式记入 [`SDD/RETROSPECTIVE.md`](SDD/RETROSPECTIVE.md)。
   - 若总结出的规则属于全书通用写作、体例、配图或构建准则，同步更新至 [`SDD/ADR-002-chapter-structure-and-writing-spec.md`](SDD/ADR-002-chapter-structure-and-writing-spec.md)（或新建 `ADR-*.md` 并在 [`SDD/README.md`](SDD/README.md) 登记）。
4. **显式汇报（Report）**：在回复用户的末尾单列“复盘与规范记录”小节，简洁说明“为什么犯错、如何避免复发、规则已记录至哪个文档”，接受用户检视。

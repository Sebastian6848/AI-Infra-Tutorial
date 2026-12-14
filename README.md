# AI Infra 学习教程（AI Infrastructure Tutorial）

这是一份面向大模型工程师、系统开发者与初学者的开源中文教程。通过数学推导和实测案例，你可以从模型结构算出计算量、显存用量和数据搬移量，再用这些数字解释大模型训练与推理的性能瓶颈。

**已完成全书第 1–12 章（共 12 章）。**

[在线阅读](https://sebastian6848.github.io/AI-Infra-Tutorial/) · [下载 PDF](https://github.com/Sebastian6848/AI-Infra-Tutorial/releases)

![AI 基础设施示意图，从模型计算图和并行数据流到加速器、存储层级、互联和服务器集群](assets/hero-banner.png)

## 你能从这份教程中学到什么

- **建立定量估算直觉**。用算力、容量、带宽与延迟四个维度，估算一个大模型在真实硬件上的性能上限，并判断升级哪类资源最有效。
- **算清模型架构的资源账**。理解 Transformer、GQA、MLA、线性混合注意力与 MoE 如何影响显存占用、KV Cache 增长和计算效率。
- **分析真实业务负载**。理解突发流量、多轮 Agent 工具调用、多模态交互及训练和强化学习（RL）如何改变资源需求，并从全生命周期角度衡量成本。
- **看懂 GPU、NPU 与 TPU 的内部协作**。理解矩阵单元、向量单元、多级存储与数据搬移机制，解释为什么硬件算力翻倍后，推理仍可能受制于访存和固定开销。

**适合读者**包括具备基础深度学习与计算机组成常识，希望系统理解大模型底层运行原理的算法工程师、AI Infra 初学者、推理引擎开发者及高校学生。

## 整体内容脉络

教程按定量建模基础（第 1 章）、模型与负载（第 2–3 章）、硬件与算子（第 4–5 章）、集群与分布式系统（第 6–12 章）循序推进。

~~~mermaid
flowchart LR
    L1["基础认知（第 1 章）"] --> L2["模型与负载（第 2–3 章）"]
    L2 --> L3["硬件与算子（第 4–5 章）"]
    L3 --> L4["集群与分布式系统（第 6–12 章）"]
~~~

## 在线阅读

在阅读站查看已上线的章节、公式和插图。[打开在线阅读站](https://sebastian6848.github.io/AI-Infra-Tutorial/)

各章的 Markdown 原文也可以用 GitHub、Obsidian 或 Typora 阅读。

### 教程目录

| 章节 | 标题与阅读链接 | 状态 | 内容简介 |
| :--- | :--- | :---: | :--- |
| 第 1 章 | [算力这么强，大模型为什么依然跑不快？初识 AI Infra 与定量分析](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-01/) | 已完成 | 从零建立 AI Infra 的定量分析视角，用算力、容量、带宽与延迟估算模型执行的瓶颈和预算。 |
| 第 2 章 | [模型结构改了一点，系统代价为何差出几倍？拆解模型架构的资源账](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-02/) | 已完成 | 拆解前向计算图、Prefill 与 Decode 的差异、KV Cache 压缩及 MoE 专家路由的资源消耗。 |
| 第 3 章 | [单次前向的账算清了，真实线上服务与训练闭环怎么算？从推理与训练负载聊起](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-03/) | 已完成 | 分析突发请求、多轮 Agent、多模态、训练显存与强化学习负载，估算全生命周期的算力成本。 |
| 第 4 章 | [硬件参数都在猛涨，真实性能究竟卡在哪里？深入加速器内部架构](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-04/) | 已完成 | 深入计算单元、存储层次、数据搬移与芯片互联，对比 GPU、昇腾 NPU、Apple Silicon 和 TPU，介绍性能分析（profiling）方法。 |
| 第 5 章 | [硬件规格已经封顶，软件还能从哪里抠出几倍速度？从算子、编译到运行时](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-05/) | 已完成 | 拆解内核发射、SM 驻留与双缓冲、矩阵分块与 Bank 布局、算子融合与 FlashAttention、编译器变换及 CUDA Graph / MPK 运行时调度。 |
| 第 6 章 | [一张卡装不下、算不动了，多卡之间如何高效分工？走进超节点与并行策略](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-06/) | 已完成 | 单机多卡高带宽互联拓扑与卡间集合通信如何支撑大模型并行。 |
| 第 7 章 | [跨出机柜边界后，网络如何不再成为集群拖累？剖析数据中心网络](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-07/) | 已完成 | RDMA、RoCE、InfiniBand、网络拓扑与跨机通信如何影响分布式扩展性。 |
| 第 8 章 | [硬件和底层算子都定型了，单实例吞吐还能翻多少倍？深入推理系统优化](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-08/) | 已完成 | PagedAttention、Continuous Batching、量化与投机采样。 |
| 第 9 章 | [当一个推理实例撑破单机，计算与状态该摆在哪里？揭秘分布式推理](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-09/) | 已完成 | Prefill/Decode 分离、张量/专家/数据混合并行及大规模 KV 传输。 |
| 第 10 章 | [动辄数月、万卡并发的大模型训练，如何既省显存又不空等？拆解训练系统](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-10/) | 已完成 | 3D 并行、ZeRO/FSDP、流水线调度与异步 Checkpoint。 |
| 第 11 章 | [模型不再只是聊天框，如何支撑成千上万个沙箱与工具并发？谈资源调度与环境](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-11/) | 已完成 | 算力集群的弹性调度、多租户混部、异构资源隔离与容错恢复。 |
| 第 12 章 | [一切都放进云端数据中心，真的永远最快最省吗？探索端边云协同架构](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-12/) | 已完成 | 端侧与云端协同推理、分级路由与隐私约束下的系统编排。 |

## 编译 PDF

PDF 使用独立维护的 [LaTeX 书稿](latex/AI-Infra-Tutorial.tex)。修改正文时，请同步更新相应的 [Markdown 章节](Chapters) 和 [LaTeX 章节](latex/chapters)。纸面版将章首流程图排成可跳转的导读表，正文使用与 SVG 对应的[矢量 PDF 插图](latex/figures)。

全书 12 章均已收录。第 10 至 12 章可在安装网站 npm 依赖后，使用 `python scripts/sync_latex.py` 从 Markdown 同步生成 LaTeX，保留嵌套列表、例题、公式与表格。修改这三章的 SVG 后，先准备下述字体，再安装 PyQt5 并执行 `python scripts/sync_latex.py --figures`，更新对应的矢量 PDF 插图。

使用 Python 3 和包含 XeLaTeX、latexmk、CTeX、Latin Modern 的 TeX Live。首次编译时，脚本从 Adobe 官方仓库下载思源宋体和思源黑体，校验后缓存在 `latex/build/fonts/`。Ubuntu 依赖见 [GitHub Actions 的构建步骤](.github/workflows/pdf.yml)。进入仓库根目录后执行以下命令。

~~~sh
cd latex
python3 prepare-fonts.py
latexmk -xelatex -halt-on-error -interaction=nonstopmode -file-line-error AI-Infra-Tutorial.tex
~~~

生成的文件位于 `latex/build/AI-Infra-Tutorial.pdf`。推送排版相关改动或手动运行 Build PDF 工作流，可从 Actions 下载编译产物。推送 `v` 开头的版本标签会把 PDF 附到对应的 GitHub Release。带连字符后缀的标签（如 `v0.1.0-preview`）发布为预发布版。

## 参考资料

教程的章节组织参照李博杰的《深入理解 AI Infra：量化分析与系统设计》。正文重新撰写，细化了公式推导，并补充了前沿模型和主流芯片架构实例。[AI-Infra-Book](https://github.com/bojieli/ai-infra-book)

模型与硬件部分参考了 DeepSeek、Qwen、Kimi 等公开技术报告，以及 NVIDIA、华为昇腾、Google TPU 与 Apple Silicon 等公开架构资料。

## 反馈与交流

发现推导错误、表述不清或排版问题，欢迎提交 Issue 指正，也欢迎通过 Pull Request 一起完善后续章节。[提交 Issue](https://github.com/Sebastian6848/AI-Infra-Tutorial/issues) · [查看 Pull Requests](https://github.com/Sebastian6848/AI-Infra-Tutorial/pulls)

## License

正文和作者自有插图采用 [CC BY 4.0](LICENSE) 许可。转载或改编时，请署名 Sebastian、注明改动并链接本仓库。第三方材料适用其原有许可。

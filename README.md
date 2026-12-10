# AI Infra 学习教程（AI Infrastructure Tutorial）

这是一份面向大模型工程师、系统开发者与初学者的开源中文教程。通过数学推导和实测案例，你可以从模型结构算出计算量、显存用量和数据搬移量，再用这些数字解释大模型训练与推理的性能瓶颈。

**已完成第 1–4 章，共规划 12 章。**

[在线阅读](https://sebastian6848.github.io/AI-Infra-Tutorial/) · [下载 PDF](https://github.com/Sebastian6848/AI-Infra-Tutorial/releases) · [引用教程](#引用教程)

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
| 第 1 章 | [初识 AI Infra，如何用几个关键数字看透一次模型执行？](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-01/) · [Markdown 原文](<Chapters/第 1 章：初识 AI Infra，如何用几个关键数字看透一次模型执行？.md>) | 已完成 | 从零建立 AI Infra 的定量分析视角，用算力、容量、带宽与延迟估算模型执行的瓶颈和预算。 |
| 第 2 章 | [AI Infra 为什么要关心模型架构？](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-02/) · [Markdown 原文](<Chapters/第 2 章：AI Infra 为什么要关心模型架构？.md>) | 已完成 | 拆解前向计算图、Prefill 与 Decode 的差异、KV Cache 压缩及 MoE 专家路由的资源消耗。 |
| 第 3 章 | [为什么“平均速率 × 单次开销”算不准真实系统？从推理与训练负载聊起](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-03/) · [Markdown 原文](<Chapters/第 3 章：为什么“平均速率 × 单次开销”算不准真实系统？从推理与训练负载聊起.md>) | 已完成 | 分析突发请求、多轮 Agent、多模态、训练显存与强化学习负载，估算全生命周期的算力成本。 |
| 第 4 章 | [算力翻倍了，为什么推理还是那么慢？从加速器架构聊起](https://sebastian6848.github.io/AI-Infra-Tutorial/chapter-04/) · [Markdown 原文](<Chapters/第 4 章：算力翻倍了，为什么推理还是那么慢？从加速器架构聊起.md>) | 已完成 | 深入计算单元、存储层次、数据搬移与芯片互联，对比 GPU、昇腾 NPU、Apple Silicon 和 TPU，介绍性能分析（profiling）方法。 |
| 第 5 章 | 算子与运行时（Operators & Runtime） | 规划中 | GEMM/GEMV 切分、Kernel 融合、计算与访存重叠以及运行时调度。 |
| 第 6 章 | 超节点（Supernode） | 规划中 | 单机多卡高带宽互联拓扑与卡间集合通信如何支撑大模型并行。 |
| 第 7 章 | 数据中心网络（Datacenter Networking） | 规划中 | RDMA、RoCE、InfiniBand、网络拓扑与跨机通信如何影响分布式扩展性。 |
| 第 8 章 | 推理优化（Inference Optimization） | 规划中 | PagedAttention、Continuous Batching、量化与投机采样。 |
| 第 9 章 | 分布式推理（Distributed Inference） | 规划中 | Prefill/Decode 分离、张量/专家/数据混合并行及大规模 KV 传输。 |
| 第 10 章 | 训练系统（Training Systems） | 规划中 | 3D 并行、ZeRO/FSDP、流水线调度与异步 Checkpoint。 |
| 第 11 章 | 资源调度与运行环境（Scheduling & Runtime Env） | 规划中 | 算力集群的弹性调度、多租户混部、异构资源隔离与容错恢复。 |
| 第 12 章 | 端边云协同（Edge-Cloud Collaboration） | 规划中 | 端侧与云端协同推理、分级路由与隐私约束下的系统编排。 |

## 引用教程

> Sebastian. *AI Infra 学习教程（AI Infrastructure Tutorial）*. GitHub. [项目主页](https://github.com/Sebastian6848/AI-Infra-Tutorial)

引用具体推导或案例时，可附上章节链接。引用 PDF 时，请标注所用的 Release 版本。APA 与 BibTeX 可通过 GitHub 的 **Cite this repository** 获取。[CITATION.cff](CITATION.cff)

## 编译 PDF

PDF 使用独立维护的 [LaTeX 书稿](latex/AI-Infra-Tutorial.tex)。修改正文时，请同步更新相应的 [Markdown 章节](Chapters) 和 [LaTeX 章节](latex/chapters)。PNG 插图由两个版本共用，LaTeX 使用 [随书提供的矢量 PDF 插图](latex/figures) 排版 Mermaid 图和 SVG 图。

使用带有 XeLaTeX、latexmk、CTeX、Fandol、Harano Aji 与 TeX Gyre 字体的 TeX Live。Ubuntu 依赖见 [GitHub Actions 的构建步骤](.github/workflows/pdf.yml)。进入仓库根目录后执行以下命令。

~~~sh
cd latex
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

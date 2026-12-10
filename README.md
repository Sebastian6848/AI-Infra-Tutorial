# AI Infra 教程

这本正在编写的教程从一次模型执行出发，沿着计算、存储、数据搬移与互联，解释大模型训练和推理的系统瓶颈。当前预览版包含前四章。

**[在 GitHub Releases 下载 PDF](https://github.com/Sebastian6848/AI-Infra-Tutorial/releases)**

## 在线阅读

1. [初识 AI Infra，如何用几个关键数字看透一次模型执行？](<Chapters/第 1 章：初识 AI Infra，如何用几个关键数字看透一次模型执行？.md>)
2. [AI Infra 为什么要关心模型架构？](<Chapters/第 2 章：AI Infra 为什么要关心模型架构？.md>)
3. [为什么“平均速率 × 单次开销”算不准真实系统？从推理与训练负载聊起](<Chapters/第 3 章：为什么“平均速率 × 单次开销”算不准真实系统？从推理与训练负载聊起.md>)
4. [算力翻倍了，为什么推理还是那么慢？从加速器架构聊起](<Chapters/第 4 章：算力翻倍了，为什么推理还是那么慢？从加速器架构聊起.md>)

## 编译 PDF

PDF 使用独立维护的 [LaTeX 书稿](latex/AI-Infra-Tutorial.tex)。修改正文时，请同步更新相应的 [Markdown 章节](Chapters) 和 [LaTeX 章节](latex/chapters)。PNG 插图由两个版本共用，LaTeX 使用 [随书提供的矢量 PDF 插图](latex/figures) 排版 Mermaid 图和 SVG 图。

使用带有 XeLaTeX、latexmk、CTeX、Fandol、Harano Aji 与 TeX Gyre 字体的 TeX Live。Ubuntu 依赖见 [GitHub Actions 的构建步骤](.github/workflows/pdf.yml)。进入仓库根目录后执行以下命令。

~~~sh
cd latex
latexmk -xelatex -halt-on-error -interaction=nonstopmode -file-line-error AI-Infra-Tutorial.tex
~~~

生成的文件位于 latex/build/AI-Infra-Tutorial.pdf。推送排版相关改动或手动运行 Build PDF 工作流，可从 Actions 下载编译产物。推送 v 开头的版本标签会把 PDF 附到对应的 GitHub Release。带连字符后缀的标签（如 v0.1.0-preview）发布为预发布版。

## 致谢与许可

书稿框架与 PDF 排版参考李博杰的[《深入理解 AI Agent：设计原理与工程实践》](https://github.com/bojieli/ai-agent-book)。正文由 Sebastian 根据自己的学习体会撰写。

正文和作者自有插图采用 [CC BY 4.0](LICENSE) 许可。转载或改编时，请署名 Sebastian、注明改动并链接本仓库。第三方材料适用其原有许可。

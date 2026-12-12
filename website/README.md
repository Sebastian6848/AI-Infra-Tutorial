# 在线阅读站点

在桌面端拖动正文两侧的分隔线，可以分别调整章节导航和本页目录的宽度。也可以用 Tab 选中分隔线，再按左右方向键调整。双击分隔线或按 Enter 恢复默认宽度。浏览器会记住设置，窄屏下目录自动折叠。

站点从仓库的 `Chapters/` 生成静态 HTML，读取各章 Markdown 和被正文引用的插图。章节文件使用 `第 N 章：标题.md` 命名。章节与小节链接可以直接分享。

本地构建使用 Node.js 24。进入仓库根目录后执行以下命令。

~~~sh
cd website
npm ci
npm run build
python -m http.server 8000 --bind 127.0.0.1 --directory dist
~~~

在浏览器中打开 [本地预览](http://127.0.0.1:8000/)。GitHub Actions 会在已公开的章节或站点源码更新时构建并发布站点。[在线阅读](https://sebastian6848.github.io/AI-Infra-Tutorial/)

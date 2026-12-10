# 在线阅读站点

站点从仓库的 `Chapters/` 生成静态 HTML，读取各章 Markdown 和被正文引用的插图。章节文件使用 `第 N 章：标题.md` 命名。章节、小节和引用链接可以直接分享。

本地构建使用 Node.js 24。进入仓库根目录后执行以下命令。

~~~sh
cd website
npm ci
npm run build
python -m http.server 8000 --bind 127.0.0.1 --directory dist
~~~

在浏览器中打开 [本地预览](http://127.0.0.1:8000/)。GitHub Actions 会在已公开的章节或站点源码更新时构建并发布站点。[在线阅读](https://sebastian6848.github.io/AI-Infra-Tutorial/)

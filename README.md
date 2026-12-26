# Runfeng's Blog

A personal OI learning notebook built with Jekyll and Minimal Mistakes.

## Local preview

Install Ruby 3.3, Bundler and Git. On Windows use RubyInstaller with Devkit. The project targets GitHub Pages 232. The lockfile includes the Windows x64 UCRT platform, and the Gemfile includes time zone data for Windows.

```bash
bundle install
bundle exec jekyll serve
```

Open http://127.0.0.1:4000. To check the output without running a server, use
`bundle exec jekyll build`. A mirror, if needed, belongs in your local
Bundler configuration. Keep only RubyGems as the global source in Gemfile.

Pull requests to master run the GitHub Pages build without publishing.
The site is deployed separately by GitHub Pages after merge.

## Writing a solution

Create a Markdown file in `_posts/` using the filename format:

```text
YYYY-MM-DD-short-title.md
```

Start with front matter:

```yaml
---
title: "题目名称"
date: YYYY-MM-DD HH:MM:SS +0800
categories:
  - 题解
tags:
  - 二分答案
  - 洛谷
---
```

A reusable outline is available in `_drafts/oi-solution-template.md`.

Recommended structure: 题意简述 → 思路分析 → 正确性证明 → 复杂度分析 → 参考代码 → 复盘。

## Site structure

The repository contains its own copy of Minimal Mistakes. Jekyll builds
from the local layouts, includes and Sass. The homepage in
`_layouts/home.html` uses the post count configured in `_config.yml`.
The archive, categories and tags are indexes of the same posts.
Training, gallery and contest pages remain unpublished.

Chinese search reuses the theme's post store to match literal terms in
titles, tags, categories and body text. Separate multiple terms with spaces.
Code blocks use `assets/js/copy-code.js` for clipboard status.

Font Awesome Free 6.7.2 is served locally with WOFF2 fonts. See the
[license](assets/fontawesome/LICENSE.txt). The local CSS omits TTF fallbacks.
For the model and runtime see [Shizuku](assets/live2d/README.md).

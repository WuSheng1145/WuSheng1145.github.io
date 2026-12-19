# Runfeng's Blog

A personal OI learning notebook built with Jekyll and Minimal Mistakes.

## Local preview

Requirements: Ruby, Bundler and Git.

```bash
bundle install
bundle exec jekyll serve
```

Open http://127.0.0.1:4000.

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

## Theme

The site uses the Minimal Mistakes Jekyll remote theme. Visual customizations live in `assets/css/main.scss`, and the homepage is implemented in `_layouts/home.html`.

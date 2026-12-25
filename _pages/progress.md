---
published: false
title: "成长记录"
permalink: /progress/
author_profile: false
toc: false
---

这里记录的不只是做了多少题，也包括学会了什么、哪些地方还不稳，以及下一阶段准备解决什么问题。

<div class="growth-intro">
  <span class="growth-kicker">TRAINING PROFILE</span>
  <h2>{{ site.data.training.profile.stage }}</h2>
  <p>长期目标：<strong>{{ site.data.training.profile.long_term_goal }}</strong> · 目标时间：{{ site.data.training.profile.target_date }}</p>
  <p class="growth-muted">训练投入参考：{{ site.data.training.profile.weekly_training }}。这是计划值，不代表每周实际完成时长。</p>
</div>

## 训练统计

<div class="growth-stats">
  <div class="growth-stat"><span>累计 AC 题目</span><strong>{% if site.data.training.stats.solved %}{{ site.data.training.stats.solved }}{% else %}待统计{% endif %}</strong><small>按实际通过记录更新</small></div>
  <div class="growth-stat"><span>累计训练时长</span><strong>{% if site.data.training.stats.training_hours %}{{ site.data.training.stats.training_hours }} h{% else %}待统计{% endif %}</strong><small>只计实际投入时间</small></div>
  <div class="growth-stat"><span>参赛场次</span><strong>{% if site.data.training.stats.contests %}{{ site.data.training.stats.contests }}{% else %}待统计{% endif %}</strong><small>正式比赛与模拟赛分开记录</small></div>
</div>

<blockquote>
  目前还没有建立完整、统一的历史统计口径，因此这里不会把未知数据写成 0。之后会按月补录，保证数字真实、可追溯。
</blockquote>

## 当前学习重点

<div class="focus-list">
{% for item in site.data.training.profile.current_focus %}
  <div class="focus-item"><span class="focus-mark">↗</span><span>{{ item }}</span></div>
{% endfor %}
</div>

## 成长时间线

<div class="growth-timeline">
{% for item in site.data.training.milestones %}
  <article class="timeline-item">
    <time>{{ item.date }}</time>
    <div><span class="timeline-type">{{ item.type }}</span><h3>{{ item.title }}</h3><p>{{ item.detail }}</p></div>
  </article>
{% endfor %}
</div>

## 每月训练复盘

建议每月记录一次，不追求漂亮的数据，重点是看清训练是否真正转化成能力。

- **训练投入**：实际训练小时数、学校任务与作息是否影响训练。
- **题目质量**：完成题目、独立做出题目、补题分别统计。
- **知识掌握**：已掌握、需要巩固、尚未系统学习的内容。
- **问题归因**：读题、建模、算法、实现、调试分别有什么问题。
- **下月计划**：只列可执行的专题与题目，不用空泛目标。

### 记录模板

```text
月份：
实际训练时长：
独立 AC / 补题 / 未完成：
本月掌握：
需要巩固：
新发现的问题：
下月重点：
```

统计数据维护在 `_data/training.yml`，时间线与学习重点也在同一文件中更新。

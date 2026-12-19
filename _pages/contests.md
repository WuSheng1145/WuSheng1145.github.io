---
title: "竞赛复盘"
permalink: /contests/
author_profile: false
toc: false
---

比赛结束不是训练的终点。复盘要回答三个问题：**失分在哪里、为什么会失分、下一次怎样避免。**

{% for contest in site.data.training.contests %}
<article class="contest-card">
  <div class="contest-meta"><span>{{ contest.type }}</span><time>{{ contest.date }}</time></div>
  <h2>{{ contest.name }}</h2>
  <p class="contest-summary">{{ contest.summary }}</p>
  {% if contest.reflection %}
  <h3>赛后观察</h3>
  <ul>{% for item in contest.reflection %}<li>{{ item }}</li>{% endfor %}</ul>
  {% endif %}
  {% if contest.next_steps %}
  <h3>后续行动</h3>
  <ul>{% for item in contest.next_steps %}<li>{{ item }}</li>{% endfor %}</ul>
  {% endif %}
</article>
{% endfor %}

## 我的复盘框架

每场比赛尽量按下面的顺序整理，避免只写“发挥不好”或“题目太难”。

1. **结果记录**：比赛名称、时间、成绩、各题得分（以官方结果为准）。
2. **逐题复盘**：考场思路、实际做法、正解、复杂度，以及代码中的问题。
3. **失分归因**：
   - 知识缺口：算法或数据结构没有学过。
   - 建模问题：观察到了性质，却没有转化成正确模型。
   - 实现问题：边界、溢出、复杂度或细节出错。
   - 策略问题：时间分配、取舍和检查不合理。
4. **补题闭环**：独立完成正解、整理证明、隔一段时间重做。
5. **行动项**：把复盘结论转成下一阶段的专题训练。

## 新比赛复盘模板

```markdown
## 比赛名称 / 日期

### 总体情况
- 比赛时长：
- 最终成绩：
- 考场状态与时间分配：

### 逐题记录
| 题目 | 考场做法 | 得分 | 失分原因 | 正解掌握情况 |
|---|---|---:|---|---|

### 本场最重要的三个问题
1.
2.
3.

### 补题与后续行动
- [ ] 补出每题正解
- [ ] 整理关键性质与证明
- [ ] 一周后独立重做
- [ ] 将薄弱点加入下月计划
```

复盘数据维护在 `_data/training.yml` 的 `contests` 列表中。成绩与分数只填写已核实的信息。

---
published: false
title: "竞赛复盘"
permalink: /contests/
author_profile: false
toc: false
---

比赛结束不是训练的终点。一次有效的复盘，不是简单记录分数，而是把考场上的选择、失分的原因，转化成下一阶段能执行的训练。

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

## 一场比赛，复盘四件事

<div class="retrospective-steps" markdown="1">
<div class="retrospective-step" markdown="1">

**01 / 结果还原**

先记录客观事实：比赛时长、最终成绩、各题得分，以及每道题实际花费的时间。不要凭印象补分数。

</div>
<div class="retrospective-step" markdown="1">

**02 / 逐题拆解**

对照考场思路与正解，写清楚卡在哪里：没看出性质、模型没建立、算法不会，还是代码和边界出了问题。

</div>
<div class="retrospective-step" markdown="1">

**03 / 定位失分**

把问题归到知识缺口、建模、实现或策略上。尽量找到能解释失分的具体原因，而不是只写“粗心”或“状态不好”。

</div>
<div class="retrospective-step" markdown="1">

**04 / 补题闭环**

独立补出正解，整理关键性质与证明；隔几天再做一次。最后把暴露出的薄弱点放进下一阶段训练。

</div>
</div>

## 逐题复盘时，重点问自己

<div class="retrospective-questions" markdown="1">

| 复盘维度 | 要回答的问题 |
|:--|:--|
| 考场判断 | 我当时观察到了什么？为什么选择这条思路？ |
| 关键卡点 | 第一个真正无法推进的地方是什么？ |
| 正解理解 | 正解利用了什么性质？正确性如何证明？ |
| 复杂度 | 时间与空间复杂度是否满足数据范围？ |
| 实现检查 | 哪些边界、变量含义或代码细节容易出错？ |
| 时间策略 | 哪道题花时过多？当时是否应该换题或止损？ |

</div>

## 新比赛复盘

每次复盘可以直接按下面的清单完成。先填写事实，再分析原因，最后留下可以执行的行动项。

<div class="retrospective-checklist" markdown="1">

**比赛概况**

- 比赛名称、日期：
- 比赛时长：
- 最终成绩 / 总分：
- 考场状态与时间分配：

**逐题记录**

| 题目 | 考场做法 | 得分 | 主要卡点 | 正解是否掌握 |
|:--|:--|--:|:--|:--|
| T1 |  |  |  |  |
| T2 |  |  |  |  |
| T3 |  |  |  |  |
| T4 |  |  |  |  |

**本场最值得解决的三个问题**

1. 
2. 
3. 

**后续行动**

- [ ] 独立补出未完成题目的正解
- [ ] 整理关键性质、算法与正确性证明
- [ ] 隔几天不看题解，重新独立完成
- [ ] 将薄弱点拆成具体专题，加入下一阶段计划

</div>

<details class="retrospective-raw-template" markdown="1">
<summary>展开：复制 Markdown 复盘模板</summary>

适合复制到本地笔记中填写。

```markdown
## 比赛名称 / 日期

### 比赛概况
- 比赛时长：
- 最终成绩：
- 考场状态与时间分配：

### 逐题记录
| 题目 | 考场做法 | 得分 | 主要卡点 | 正解是否掌握 |
|---|---|---:|---|---|

### 本场最值得解决的三个问题
1.
2.
3.

### 后续行动
- [ ] 独立补出未完成题目的正解
- [ ] 整理关键性质、算法与证明
- [ ] 隔几天独立重做
- [ ] 将薄弱点加入下一阶段计划
```

</details>

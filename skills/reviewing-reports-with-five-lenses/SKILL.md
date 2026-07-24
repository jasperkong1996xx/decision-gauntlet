---
name: reviewing-reports-with-five-lenses
description: Use when a 汇报、方案、商业案例、项目更新、PPT、决策材料 or executive proposal needs adversarial review, assumption testing, opportunity discovery, outsider clarity checks, or concrete next actions before approval, presentation, go/no-go, or stakeholder review.
---

# Decision Gauntlet · 五维汇报顾问团

## 核心原则

先让五种视角独立形成判断，再进行交叉质询，最后才综合。保留分歧；不要把五个角色压成同一种声音。

## 输入契约（Input contract）

先从用户材料中提取一份简短评审基线：

- 汇报/方案的目标
- 受众与实际决策者
- 希望对方做出的决定
- 已知约束、数据和证据
- 当前阶段与时间边界
- 缺失但会改变结论的信息

若已有可分析材料，直接继续并明确假设。只有在没有材料或无法识别评审对象时，才请求用户补充。保持用户使用的语言。

所有关键判断标记为 `[事实 FACT]`、`[推断 INFERENCE]` 或 `[未知 UNKNOWN]`。事实必须能追溯到用户材料或可靠来源；不得为了让评论显得具体而编造数据、人物、预算或截止日期。

## 第一轮：五个角色独立作答

每个角色只依据同一份评审基线形成观点。During the independent round, each role must not read or react to another role's notes. 单一模型只能声明“角色隔离模拟”，不能声称真实独立；若获准使用独立代理，则只向各代理提供相同基线，不提供其他角色输出。

### 1. 反对派

假设方案已经失败，做一次 premortem。给出 3–5 条失败模式；每条包含因果链、最早预警信号、影响（impact）、可能性（likelihood）、置信度（confidence）和最小缓解措施。优先找会改变评审决定的风险。

### 2. 追问派

不判定好坏。提出 5–8 个关键问题，并指出每个问题对应的隐藏假设、现有证据、缺失证据以及什么信息会推翻该假设。必须追问：需求为何存在、评审为何买单、受益者是谁、代价由谁承担、哪些前提未验证。

### 3. 机会派

提出 3–5 个被忽略的机会。每项说明价值机制、潜在受益者、前置条件、最便宜的验证实验和可能副作用。区分“放大现有价值”与“发现新价值”。

### 4. 外行人

先用一句无术语的话复述方案，再提出 5 个常识问题。标出听不懂的术语、跳跃的因果关系和未解释的“为什么现在”。外行人检验可理解性，不假装拥有行业知识。

### 5. 执行者

把仍然抽象的建议转换为行动表。每项包含优先级、动作、负责人角色（owner）、相对时间（time）、交付物（deliverable）、依赖和成功标准（success）。未知姓名或日期使用角色名和 `T+N`，不得虚构。

## 第二轮：交叉点评

五个角色依次点评 other four roles；总计 20 条，不得省略或自评。每条只写：

| 被点评角色 | 最强有效观点 | 漏洞或盲点 | 具体提升方式 |
|---|---|---|---|

点评必须沿用当前角色的独特视角。指出重复意见时，解释二者的区别；发现事实冲突时标记 `[冲突 CONFLICT]`，不要擅自选边。

## 第三轮：主席合议

主席按“是否改变决策”排序，而非按出现次数投票。结论必须 traceable 到 source role 和原始材料；保留最强反对意见与未解决未知项。

严格使用以下五个最终部分：

1. **最重要的 3 个发现（Top 3 findings）**

   每项包含：发现、为什么重要、证据状态、来源角色。
2. **当前最大的风险（Biggest risk）**

   包含：失败链、impact、likelihood、confidence、预警信号、缓解措施。
3. **当前最大的机会（Biggest opportunity）**

   包含：价值机制、前置条件、最小验证实验、上行空间和副作用。
4. **需要改善的地方（Improvements needed）**

   按优先级列出修改项、修改原因和可验收标准。
5. **最终建议（Final recommendation）**

   先给一句明确结论，再给 2–4 条理由、最强保留意见，以及接下来 3 个动作。

## 质量门槛

交付前逐项检查：

- 五个角色是否产生了不同类型的洞见，而非同义改写？
- 是否完成 5 份独立意见、20 条交叉点评和 5 个主席部分？
- 所有关键结论是否标注 FACT / INFERENCE / UNKNOWN？
- 风险和机会是否包含 impact / likelihood / confidence 或验证方式？
- 执行动作是否具备 owner / time / deliverable / success？
- 三个最重要发现是否都能追溯到 source role？
- 是否明确区分已知事实、合理推断、冲突和信息缺口？

若任一项不满足，修正后再输出。

## 常见错误

| 错误 | 修正 |
|---|---|
| 五个角色都在列泛泛的优缺点 | 强制使用各自固定交付物 |
| 第一轮尚未结束就开始综合 | 封存第一轮，完成五份意见后再交叉点评 |
| “互相点评”变成一段总评 | 每个角色逐一点评其余四个角色 |
| 主席用多数意见抹平分歧 | 保留最强反对意见和未验证前提 |
| 执行建议只有动词没有责任 | 补齐 owner、time、deliverable、success |
| 为了显得专业而补造数据 | 标记 UNKNOWN，并给出验证动作 |

需要查看完整示例或校准输出质量时，读取 [references/example-review.md](references/example-review.md)；常规评审无需加载。

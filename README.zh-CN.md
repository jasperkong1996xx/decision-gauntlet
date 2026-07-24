<div align="center">

# Decision Gauntlet · 决策试炼场

### 在评审质疑你的汇报之前，先让 AI 把它问透。

**The Five-Lens AI Review Council / 五维汇报顾问团**

一个可移植的 AI Agent Skill：让五种真正不同的视角审查汇报、方案、商业案例和关键决策。先独立判断，再交叉质询，最后形成可执行结论。

[![Validate](https://github.com/jasperkong1996xx/decision-gauntlet/actions/workflows/validate.yml/badge.svg)](https://github.com/jasperkong1996xx/decision-gauntlet/actions/workflows/validate.yml)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-111827)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/jasperkong1996xx/decision-gauntlet?style=social)](https://github.com/jasperkong1996xx/decision-gauntlet/stargazers)

[English](README.md) · **简体中文**

</div>

<img src="assets/decision-gauntlet-hero.png" alt="一个方案经过五种评审视角后汇聚为最终结论" width="100%">

---

普通的“多角色提示词”常常只会生成五份措辞不同、观点相同的答案。

五维汇报顾问团通过角色隔离、20 条强制交叉点评、证据状态标记和可追溯的主席结论，避免过早共识和伪多样性。

## 五种视角

| 角色 | 它拒绝忽略的问题 |
|---|---|
| 🔴 **反对派** | “假设方案已经失败，究竟是哪里出了问题？” |
| 🟣 **追问派** | “哪些关键前提其实还没有验证？” |
| 🟢 **机会派** | “还有什么价值、增长或杠杆没有被看到？” |
| 🔵 **外行人** | “不用行业术语，这件事真的讲得通吗？” |
| 🟠 **执行者** | “谁在什么时候交付什么，怎样才算成功？” |

## 为什么它不只是另一个 Prompt

- **第一轮角色隔离**：先形成独立判断，再接触其他意见。
- **20 条完整交叉点评**：每个角色必须点评其余四个角色。
- **证据纪律**：关键判断标记为 `FACT`、`INFERENCE` 或 `UNKNOWN`。
- **风险校准**：影响、可能性、置信度、预警信号和缓解措施。
- **执行责任**：负责人、时间、交付物、依赖和成功标准。
- **结论可追溯**：主席保留分歧，并说明每项结论来自哪里。

```mermaid
flowchart LR
    A["你的汇报或方案"] --> B["五份隔离的一轮意见"]
    B --> C["20 条交叉点评"]
    C --> D["主席合议"]
    D --> E["3 个发现 · 风险 · 机会 · 改进 · 建议"]
```

## 安装

### Agent Skills CLI

```bash
npx skills add jasperkong1996xx/decision-gauntlet --skill reviewing-reports-with-five-lenses
```

### 手动安装

```bash
git clone https://github.com/jasperkong1996xx/decision-gauntlet.git
cp -R decision-gauntlet/skills/reviewing-reports-with-five-lenses ~/.codex/skills/
```

项目级安装可复制到 `.agents/skills/`。

## 使用

```text
使用 $reviewing-reports-with-five-lenses 审查下面的方案。

受众：公司经营评审会
希望对方做出的决定：批准六周试点
约束：预算固定，不能增加人手

[粘贴方案]
```

技能默认使用用户的语言输出。提供受众、希望获得的决定、约束和已有证据时效果最好；信息缺失时，它会明确标记未知项，而不是补造事实。

## 最终交付

完整评审包括：

1. 五份独立角色意见
2. 二十条交叉点评
3. 主席的五项结论：
   - 最重要的 3 个发现
   - 当前最大的风险
   - 当前最大的机会
   - 需要改善的地方
   - 最终建议

查看[英文完整示例](skills/reviewing-reports-with-five-lenses/references/example-review.md)或[中文翻译](skills/reviewing-reports-with-five-lenses/references/example-review.zh-CN.md)。

## 适用场景

- 高管、经营会和董事会汇报
- 产品、投资或项目方案
- 商业案例与阶段复盘
- Go / No-Go 决策
- 战略评审与项目预演
- 任何“听起来过于一致”的重要材料

## 参与贡献

欢迎提交真实但已匿名化的案例、更好的角色问题、可靠翻译，以及能揭示五角色观点重复的评测。

提交 Pull Request 前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 如果它帮到了你

如果这个技能在会议前替你发现了一个风险，或者把一条空泛建议变成了有人负责的行动，欢迎点一个 ⭐，让更多团队找到它。

## License

[MIT](LICENSE)

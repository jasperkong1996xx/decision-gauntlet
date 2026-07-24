<div align="center">

# Decision Gauntlet

### Stress-test your report before your reviewers do.

**The Five-Lens AI Review Council**

A portable AI Agent Skill that forces five genuinely different perspectives to review a report, proposal, business case, or executive decision—independently first, adversarially second, and decisively at the end.

[![Validate](https://github.com/jasperkong1996xx/decision-gauntlet/actions/workflows/validate.yml/badge.svg)](https://github.com/jasperkong1996xx/decision-gauntlet/actions/workflows/validate.yml)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-111827)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/jasperkong1996xx/decision-gauntlet?style=social)](https://github.com/jasperkong1996xx/decision-gauntlet/stargazers)

**English** · [简体中文](README.zh-CN.md)

</div>

<img src="assets/decision-gauntlet-hero.png" alt="A proposal refracted through five review lenses and recombined into one verdict" width="100%">

---

Most AI review prompts produce one polite answer wearing five different hats.

Decision Gauntlet prevents that collapse. It separates the first-round perspectives, requires every role to challenge the other four, labels facts versus inference, and makes the chair trace every final decision back to its source.

## The five lenses

| Lens | The question it refuses to ignore |
|---|---|
| 🔴 **Contrarian / 反对派** | “Assume this failed. What caused it?” |
| 🟣 **Interrogator / 追问派** | “Which assumptions are still unverified?” |
| 🟢 **Opportunist / 机会派** | “What upside or leverage are we missing?” |
| 🔵 **Outsider / 外行人** | “Does this make sense without the jargon?” |
| 🟠 **Operator / 执行者** | “Who does what, by when, and what proves it worked?” |

## What makes it different

- **Independent first round** — perspectives form before consensus can anchor them.
- **20 mandatory cross-critiques** — each lens reviews the other four.
- **Evidence discipline** — every key claim is `FACT`, `INFERENCE`, or `UNKNOWN`.
- **Calibrated risk** — impact, likelihood, confidence, warning signal, mitigation.
- **Real execution** — owner, time, deliverable, dependency, success criterion.
- **Traceable verdict** — the chair preserves dissent and cites the source lens.

```mermaid
flowchart LR
    A["Your report or proposal"] --> B["Five isolated first-round reviews"]
    B --> C["20 cross-critiques"]
    C --> D["Chair synthesis"]
    D --> E["3 findings · risk · opportunity · improvements · recommendation"]
```

## Install

### Agent Skills CLI

```bash
npx skills add jasperkong1996xx/decision-gauntlet --skill reviewing-reports-with-five-lenses
```

### Manual install

```bash
git clone https://github.com/jasperkong1996xx/decision-gauntlet.git
cp -R decision-gauntlet/skills/reviewing-reports-with-five-lenses ~/.codex/skills/
```

For a project-scoped install, copy the skill folder into `.agents/skills/`.

## Use

```text
Use $reviewing-reports-with-five-lenses to review the proposal below.

Audience: executive review committee
Decision requested: approve a six-week pilot
Constraints: fixed budget, no new headcount

[Paste the proposal]
```

The skill answers in the user’s language. It works best when you provide the audience, decision requested, constraints, and available evidence—but it will surface missing context instead of inventing it.

## Output contract

The full review includes:

1. Five independent role responses
2. Twenty cross-critiques
3. The chair’s synthesis:
   - Top 3 findings
   - Biggest risk
   - Biggest opportunity
   - Improvements needed
   - Final recommendation

See the [complete English worked example](skills/reviewing-reports-with-five-lenses/references/example-review.md) or its [Mandarin translation](skills/reviewing-reports-with-five-lenses/references/example-review.zh-CN.md).

## Good fits

- Executive and board presentations
- Product or investment proposals
- Project updates and business cases
- Go / no-go decisions
- Strategy reviews and pre-mortems
- Any important document that currently feels “too agreeable”

## Design principles

The workflow combines pre-mortem thinking, key-assumption checks, outside-in questioning, structured dissent, and execution accountability. The goal is not more commentary. The goal is a better decision.

## Contributing

High-value contributions include:

- Realistic worked examples with anonymized inputs
- Better role-specific questions
- Translations that preserve the five distinct lenses
- Evaluations that expose duplicated or weak role behavior

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## If this helps

If Decision Gauntlet catches one risk before the meeting—or turns one vague recommendation into an owned action—consider giving the repo a ⭐. It helps more teams discover the skill.

## License

[MIT](LICENSE)

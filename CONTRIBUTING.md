# Contributing

Thanks for helping Decision Gauntlet produce sharper, more useful reviews.

## Valuable contributions

- An anonymized worked example from a realistic decision
- A role-specific question that reveals a repeatable blind spot
- A translation that preserves meaning and role separation
- A failing evaluation that shows duplicated roles, unsupported facts, or weak actions
- A focused improvement to the skill instructions

## Pull request checklist

1. Keep the skill folder self-contained.
2. Preserve all five lenses and the 20 cross-critiques.
3. Do not add invented facts to examples.
4. Keep `FACT`, `INFERENCE`, and `UNKNOWN` distinct.
5. Run:

   ```bash
   python scripts/validate_skill.py
   ```

6. Explain what changed, why it improves decision quality, and how you verified it.

Please keep changes surgical. Open an issue before proposing a new role, output mode, or dependency.

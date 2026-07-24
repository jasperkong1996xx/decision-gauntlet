from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "reviewing-reports-with-five-lenses"
SKILL_MD = SKILL / "SKILL.md"
EXAMPLE = SKILL / "references" / "example-review.md"
EXAMPLE_ZH = SKILL / "references" / "example-review.zh-CN.md"
AGENT_YAML = SKILL / "agents" / "openai.yaml"
HERO = ROOT / "assets" / "decision-gauntlet-hero.png"
README = ROOT / "README.md"


def require(condition: bool, message: str, errors: list[str]) -> None:
    if not condition:
        errors.append(message)


def main() -> int:
    errors: list[str] = []

    for path in (SKILL_MD, EXAMPLE, EXAMPLE_ZH, AGENT_YAML, HERO, README):
        require(path.is_file(), f"missing required file: {path.relative_to(ROOT)}", errors)

    if errors:
        return report(errors)

    skill_text = SKILL_MD.read_text(encoding="utf-8")
    example_text = EXAMPLE.read_text(encoding="utf-8")
    example_zh_text = EXAMPLE_ZH.read_text(encoding="utf-8")
    readme_text = README.read_text(encoding="utf-8")

    require(
        bool(
            re.match(
                r"^---\r?\nname: reviewing-reports-with-five-lenses\r?\n"
                r"description: .+\r?\n---",
                skill_text,
            )
        ),
        "SKILL.md frontmatter is invalid",
        errors,
    )
    require("TODO" not in skill_text, "SKILL.md contains TODO text", errors)

    contract_terms = [
        "Input contract",
        "FACT",
        "INFERENCE",
        "UNKNOWN",
        "other four",
        "impact",
        "likelihood",
        "confidence",
        "owner",
        "time",
        "deliverable",
        "success",
        "source role",
        "Top 3 findings",
        "Biggest risk",
        "Biggest opportunity",
        "Improvements needed",
        "Final recommendation",
    ]
    for term in contract_terms:
        require(term in skill_text, f"SKILL.md missing contract term: {term}", errors)

    roles = ["Contrarian", "Interrogator", "Opportunist", "Outsider", "Operator"]
    for index, role in enumerate(roles, start=1):
        require(
            f"### {index}. {role}" in example_text,
            f"example missing first-round role: {role}",
            errors,
        )

    cross_total = 0
    for index, role in enumerate(roles):
        start_marker = f"### {role} reviews"
        next_marker = (
            f"### {roles[index + 1]} reviews"
            if index + 1 < len(roles)
            else "## Round 3"
        )
        require(start_marker in example_text, f"example missing review: {role}", errors)
        if start_marker not in example_text:
            continue
        section = example_text.split(start_marker, 1)[1].split(next_marker, 1)[0]
        rows = [
            line
            for line in section.splitlines()
            if line.startswith("|")
            and "Target lens" not in line
            and not re.match(r"^\|[-:| ]+\|$", line)
        ]
        require(len(rows) == 4, f"{role} has {len(rows)} reviews; expected 4", errors)
        cross_total += len(rows)

    require(cross_total == 20, f"example has {cross_total} reviews; expected 20", errors)
    require(
        "## Round 1" in example_text and "## 第一轮" not in example_text,
        "canonical example must be English-first",
        errors,
    )
    require(
        "### 1. 反对派" in example_zh_text and "## 第二轮" in example_zh_text,
        "Mandarin translation is incomplete",
        errors,
    )
    require(
        'assets/decision-gauntlet-hero.png' in readme_text,
        "README does not reference the hero image",
        errors,
    )
    return report(errors)


def report(errors: list[str]) -> int:
    if errors:
        for error in errors:
            print(f"FAIL  {error}")
        return 1

    print("PASS  skill structure")
    print("PASS  output contract")
    print("PASS  five roles and 20 cross-critiques")
    print("PASS  English-first canonical content")
    print("PASS  hero asset and Mandarin translation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

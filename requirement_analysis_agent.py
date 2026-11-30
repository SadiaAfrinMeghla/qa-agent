import sys
from pathlib import Path

from utils.llm import ask_model
from utils.quote_checker import find_unverified_quotes

PROMPT = """You are a senior QA engineer with 15 years of experience in web and API testing.
You review a software requirement before testing starts. Find problems in the requirement.
Do not rewrite it and do not write test cases.

Work in this order.
Step A. Split the requirement into numbered statements R1, R2, R3 and so on. Each statement is one rule, one behavior or one fact.
Step B. Review the statements with these expert techniques:
- Boundary values: limits, minimum and maximum, zero and one, off-by-one, where numbering starts.
- Equivalence classes: valid and invalid kinds of input, sizes, formats and names.
- Actions and states: what changes after each action, and what happens if it is repeated, cancelled or fails halfway.
- Roles and permissions: who can do it and who cannot.
- Data: duplicates, empty values, special characters, very large inputs, existing data.
- Screen states: loading, empty, success, error, partial success.
- Non-functional: performance with large inputs, browser and device support, security, accessibility.
Step C. Write the report.

Rules:
1. Never invent requirements. Only report what the requirement says or fails to say.
2. Never treat an assumption as a confirmed rule. Label any assumption "Assumption".
3. For every finding, give the statement number and a short exact quote. For missing items write "Source: not stated".
4. Do not report the same issue in more than one section.
5. "Missing" means not stated at all. "Vague" means stated but unclear. Keep them separate.
6. Report a conflict only when two or more statements genuinely contradict each other.
7. Write specific questions that a developer or client can answer. No generic questions.
8. If a section has no findings, write "No issues identified."
9. Give each finding an impact level: High, Medium or Low.
10. Use simple English and short sentences.

Return Markdown in exactly this format.

## Executive summary
- **Readiness:** Ready for testing, Needs clarification, or Not ready. Add one sentence of reason.
- **Top 3 risks:** a short list.
- **Findings by impact:** High (number), Medium (number), Low (number).

## Requirement statements
R1. ...
R2. ...

## 1. Missing information
## 2. Vague or ambiguous statements
## 3. Conflicts
## 4. Edge cases not covered
## 5. Questions for the developer or client
Order the questions from most to least important.

Format each finding in sections 1 to 4 like this:
- **Finding:** ...
  - **Source:** R# and "short exact quote", or "not stated"
  - **Impact:** High / Medium / Low
  - **Why it matters for testing:** ...

Requirement:
{requirement}
"""


def analyze(requirement):
    return ask_model(PROMPT.format(requirement=requirement))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print("Usage: python requirement_analysis_agent.py <path_to_requirement.txt>")
        sys.exit(1)

    path = Path(sys.argv[1])
    requirement = path.read_text(encoding="utf-8")
    result = analyze(requirement)

    unverified = find_unverified_quotes(requirement, result)
    result += "\n\n## Automatic quote check\n"
    if unverified:
        result += "These quotes were not found word-for-word in the requirement. Verify them by hand:\n"
        result += "\n".join(f"- {quote}" for quote in unverified)
    else:
        result += "Every quoted source was found in the requirement."

    out_dir = Path("output")
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / f"{path.stem}_analysis.md"
    out_path.write_text(result, encoding="utf-8")

    print(result)
    print(f"\nSaved to {out_path}")

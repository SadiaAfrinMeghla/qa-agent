import sys
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-3.5-flash-lite"

PROMPT = """You are a senior QA analyst reviewing a requirement before testing starts.
Read the requirement below. Do not rewrite it. Find problems in it.

Return your answer in Markdown with exactly these sections:

## 1. Missing information
Things the requirement should say but does not.

## 2. Vague or ambiguous statements
Quote the unclear phrase and explain why it is unclear.

## 3. Conflicts
Places where two parts of the requirement disagree.

## 4. Edge cases not covered
Unusual situations the requirement does not mention.

## 5. Questions for the developer or client
Numbered, specific, and answerable.

Be specific. Refer to the exact part of the requirement each point is about.

Writing rules:
- Use simple English and short sentences.
- Explain any QA term the first time you use it.
- For each point, add one line starting with "Example:" showing what could go wrong.
- Give at most 5 points in each section. Choose the most important ones.

Requirement:
{requirement}
"""


def analyze(requirement):
    client = genai.Client()
    response = client.models.generate_content(
        model=MODEL,
        contents=PROMPT.format(requirement=requirement),
    )
    return response.text


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python requirement_analysis_agent.py <requirement_file>")
        sys.exit(1)
    requirement = Path(sys.argv[1]).read_text(encoding="utf-8")
    print(analyze(requirement))

from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-3.5-flash-lite"

PROMPT = """You are a careful QA engineer.
Read the user story below and write test cases for it.

Include positive tests, negative tests, and edge cases.
Format each test case exactly like this:

ID: TC-01
Title: ...
Steps: ...
Expected result: ...

User story:
{story}
"""


def read_story(path):
    return Path(path).read_text(encoding="utf-8")


def generate_test_cases(story):
    client = genai.Client()
    response = client.models.generate_content(
        model=MODEL,
        contents=PROMPT.format(story=story),
    )
    return response.text


if __name__ == "__main__":
    story = read_story("user_story.txt")
    print(generate_test_cases(story))
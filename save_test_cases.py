from qa_agent import generate_test_cases, read_story

story = read_story("user_story.txt")
test_cases = generate_test_cases(story)

with open("test_cases.md", "w", encoding="utf-8") as f:
    f.write(test_cases)

print("Saved test cases to test_cases.md")
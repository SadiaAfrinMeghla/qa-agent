# QA Agent

A small AI agent that reads a user story and generates test cases from it, using Google's Gemini API.

## How it works
1. `qa_agent.py` reads a user story from `user_story.txt`.
2. It sends the story to Gemini with a prompt asking for positive, negative and edge-case tests.
3. It prints the test cases.

## Setup (Windows PowerShell)
1. Clone this repo and open the folder.
2. Create and activate a virtual environment:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Install the libraries:

```
pip install -r requirements.txt
```

4. Get a free API key from https://aistudio.google.com/apikey and put it in a file named `.env`:

```
GEMINI_API_KEY=your_key_here
```

Never commit the `.env` file. The `.gitignore` already ignores it.

## Run

```
python qa_agent.py
```

To try your own user story, edit `user_story.txt`.

To save the test cases to a file instead of printing them:

```
python save_test_cases.py
```

This writes `test_cases.md`. A sample output is included in this repo.

## Status
Working first version. Next steps: save the test cases to a file.
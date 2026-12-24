# Ask Orders: plain English to SQL

Ask a business question; Gemini writes SQLite; the tool runs it safely.
The data is randomly generated sample data.

## Run
1. Create a free API key at https://aistudio.google.com
2. `export GEMINI_API_KEY=your_key`  (Windows PowerShell: `$env:GEMINI_API_KEY="your_key"`)
3. `python make_data.py`
4. `python ask.py "What is the revenue for each platform?"`
5. `python evaluate.py`

Needs Python 3.9+. No packages to install. Never commit your key to GitHub.
If the model name is rejected, set `GEMINI_MODEL` to a current one.

## How it works
- **Prompt:** table schema + business rules + the question.
- **Safety:** read-only database, only read operations allowed, one statement.
- **Evaluation:** results are compared with hand-written SQL on 8 questions.

## Limits
- One table; eight test questions is a small check.
- A query can run correctly and still answer the wrong question.

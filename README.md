# Ask Orders: Plain English to SQL

Ask a business question in plain English. Gemini writes the SQL, and the tool runs it on a read-only SQLite database.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)
![Gemini](https://img.shields.io/badge/LLM-Gemini_API-orange)

## Example

```
> python ask.py "What is the revenue for each platform?"
SQL: SELECT platform, SUM(order_value) AS revenue
     FROM orders WHERE refunded = 0 GROUP BY platform;
```

The data is **randomly generated**. It is not real company data.

## Features

- Plain English questions, with the generated SQL shown for checking
- Business rules in the prompt (for example, revenue excludes refunded orders)
- Read-only execution that allows only read operations, one statement at a time
- An evaluation script that compares results with hand-written SQL
- No external Python packages

## How it works

```
Question -> Prompt (schema + business rules) -> Gemini -> SQL -> Read-only SQLite -> Result
```

## Getting started

**Requirements:** Python 3.9+ and a Gemini API key from [Google AI Studio](https://aistudio.google.com).

```bash
git clone https://github.com/maniviswa06-ux/ask-orders-text-to-sql.git
cd ask-orders-text-to-sql
```

Set your API key:

| Terminal | Command |
|---|---|
| Windows Command Prompt | `set GEMINI_API_KEY=your_key` |
| Windows PowerShell | `$env:GEMINI_API_KEY="your_key"` |
| macOS / Linux | `export GEMINI_API_KEY=your_key` |

Then run:

```bash
python make_data.py
python ask.py "Which category earns the most revenue?"
python evaluate.py
```

To use a different model, set `GEMINI_MODEL` the same way. Never commit your API key.

## Project structure

| File | Purpose |
|---|---|
| `make_data.py` | Creates `orders.db` with 5,000 sample orders |
| `ask.py` | Builds the prompt, calls Gemini and runs the SQL safely |
| `evaluate.py` | Runs 8 test questions and reports the score |

## Results

Tested with `gemini-3.5-flash-lite`:

| Run | Score | Note |
|---|---|---|
| 1 | 7/8 | One request failed with HTTP 503 (service unavailable) |
| 2 | 8/8 | All passed |

## Limitations

- One table and a small set of simple test questions
- A query can run without errors and still answer the wrong question

## Future improvements

- Add harder questions, such as vague wording and multi-step comparisons
- Retry automatically when the service is unavailable
- Add a simple web interface

## Author

**Siva Subramanian A** · [LinkedIn](https://www.linkedin.com/in/siva-subramanian-a) · [GitHub](https://github.com/maniviswa06-ux)

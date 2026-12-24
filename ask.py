"""Ask questions about order data in plain English. Gemini writes the SQL."""
import json, os, sqlite3, sys, urllib.request

DB = "orders.db"
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

SCHEMA = """Table orders (one row per order):
order_id INTEGER, platform TEXT ('Blinkit','Instamart','JioMart'),
category TEXT, order_hour INTEGER (0-23), order_value REAL (rupees),
delayed INTEGER (1 = delivered late), rating INTEGER (1-5),
refunded INTEGER (1 = refunded)"""

# Business definitions: the domain logic the model cannot guess.
RULES = """- Revenue means SUM(order_value) excluding refunded orders.
- A rate is AVG of the 0/1 column, as a fraction (not a percentage).
- Return only the columns asked for."""


def build_prompt(question):
    return (f"You write SQLite queries.\n{SCHEMA}\nBusiness rules:\n{RULES}\n"
            f"Reply with ONE SELECT statement and nothing else.\nQuestion: {question}")


def call_gemini(prompt):
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        sys.exit("Set the GEMINI_API_KEY environment variable first.")
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=60) as res:
        parts = json.load(res)["candidates"][0]["content"]["parts"]
    return "".join(p.get("text", "") for p in parts)


def clean_sql(text):
    """Remove markdown fences that models sometimes add."""
    return text.strip().removeprefix("```sql").removeprefix("```").removesuffix("```").strip()


def allow_reads_only(action, *args):
    allowed = (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION)
    return sqlite3.SQLITE_OK if action in allowed else sqlite3.SQLITE_DENY


def run_sql(sql, db=DB):
    """Never trust model output: read-only file, reads only, one statement."""
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    con.set_authorizer(allow_reads_only)
    try:
        return con.execute(sql).fetchall()
    finally:
        con.close()


def ask(question, model=call_gemini):
    sql = clean_sql(model(build_prompt(question)))
    return sql, run_sql(sql)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Usage: python ask.py "Which platform has the highest revenue?"')
    try:
        sql, rows = ask(sys.argv[1])
    except sqlite3.Error as e:
        sys.exit(f"The generated SQL was rejected: {e}")
    print("SQL:", sql, "\nResult:", rows)

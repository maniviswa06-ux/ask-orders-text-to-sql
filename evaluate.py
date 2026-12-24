"""Accuracy check: compare the model's results with hand-written SQL."""
import sqlite3, time
from ask import ask, run_sql, call_gemini

R = "FROM orders WHERE refunded=0"
TESTS = [
    ("How many orders are there?", "SELECT COUNT(*) FROM orders"),
    ("What is the total revenue?", f"SELECT SUM(order_value) {R}"),
    ("What is the revenue for each platform?", f"SELECT platform, SUM(order_value) {R} GROUP BY platform"),
    ("Which category earns the most revenue?", f"SELECT category {R} GROUP BY category ORDER BY SUM(order_value) DESC LIMIT 1"),
    ("Which hour has the most orders?", "SELECT order_hour FROM orders GROUP BY order_hour ORDER BY COUNT(*) DESC LIMIT 1"),
    ("What is the refund rate?", "SELECT AVG(refunded) FROM orders"),
    ("What is the average rating of delayed orders?", "SELECT AVG(rating) FROM orders WHERE delayed=1"),
    ("What is the delay rate for each platform?", "SELECT platform, AVG(delayed) FROM orders GROUP BY platform"),
]


def normal(rows):
    return sorted((tuple(round(v, 2) if isinstance(v, float) else v for v in r) for r in rows), key=repr)


def evaluate(model=call_gemini, pause=5):
    passed = 0
    for question, expected in TESTS:
        try:
            sql, rows = ask(question, model)
            ok = normal(rows) == normal(run_sql(expected))
        except (sqlite3.Error, sqlite3.Warning, OSError, KeyError) as e:
            sql, ok = f"error: {e}", False
        passed += ok
        print("PASS" if ok else "FAIL", question, "" if ok else f"\n     {sql}")
        time.sleep(pause)  # stay within free-tier rate limits
    print(f"\n{passed}/{len(TESTS)} correct")
    return passed


if __name__ == "__main__":
    evaluate()

"""Create orders.db with RANDOM sample data (not real company data)."""
import random, sqlite3

random.seed(42)
con = sqlite3.connect("orders.db")
con.execute("DROP TABLE IF EXISTS orders")
con.execute("""CREATE TABLE orders(order_id INTEGER, platform TEXT, category TEXT,
    order_hour INTEGER, order_value REAL, delayed INTEGER, rating INTEGER, refunded INTEGER)""")
rows = []
for i in range(1, 5001):
    delayed = int(random.random() < 0.2)
    rows.append((i, random.choice(["Blinkit", "Instamart", "JioMart"]),
                 random.choice(["Grocery", "Dairy", "Snacks", "Personal Care"]),
                 random.randint(0, 23), round(random.uniform(50, 1500), 2), delayed,
                 random.randint(1, 3) if delayed else random.randint(3, 5),
                 int(random.random() < 0.05)))
con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?,?,?)", rows)
con.commit()
print("Created orders.db with", len(rows), "sample orders")

"""Illustrative SQL analysis using synthetic data; not a real business dataset."""
import sqlite3

def build_db():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer TEXT, category TEXT, order_date TEXT, amount REAL CHECK(amount >= 0))")
    db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", [
        (1, "A", "Electronics", "2026-01-05", 1200),
        (2, "B", "Home", "2026-01-12", 450),
        (3, "A", "Home", "2026-02-02", 300),
        (4, "C", "Electronics", "2026-02-11", 800),
        (5, "B", "Books", "2026-02-15", 250),
    ])
    return db

def monthly_revenue(db):
    return db.execute("SELECT substr(order_date, 1, 7) AS month, SUM(amount) AS revenue FROM orders GROUP BY month ORDER BY month").fetchall()

def category_revenue(db):
    return db.execute("SELECT category, SUM(amount) AS revenue FROM orders GROUP BY category ORDER BY revenue DESC, category").fetchall()

def repeat_customers(db):
    return db.execute("SELECT customer, COUNT(*) AS orders FROM orders GROUP BY customer HAVING COUNT(*) > 1 ORDER BY customer").fetchall()

if __name__ == "__main__":
    with build_db() as db:
        for title, query in [("Monthly revenue", monthly_revenue), ("Category revenue", category_revenue), ("Repeat customers", repeat_customers)]:
            print(title)
            for row in query(db):
                print(row)

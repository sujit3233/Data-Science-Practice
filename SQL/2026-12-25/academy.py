"""AI-assisted PDBC exercises. Use SQLite in memory with synthetic data."""
import sqlite3
from contextlib import closing


def orders_above(cursor, threshold):
    cursor.execute(
        "SELECT order_id, region, amount FROM orders WHERE amount > ? ORDER BY order_id",
        (threshold,),
    )
    rows = cursor.fetchall()
    return rows, sum(row[2] for row in rows)


with closing(sqlite3.connect(":memory:")) as db, closing(db.cursor()) as cur:
    # Test 1 Q25. Each with db block commits on success or rolls back on error.
    cur.execute("CREATE TABLE products (pid INTEGER PRIMARY KEY, pname TEXT, "
                "category TEXT, mrp INTEGER)")
    items = [(1, "Mouse", "Electronics", 550), (2, "Notebook", "Stationery", 80),
             (3, "Chair", "Furniture", 2400)]
    insert = "INSERT INTO products VALUES (?, ?, ?, ?)"
    with db:
        cur.executemany(insert, items)
    try:
        with db:
            cur.execute(insert, (4, "Lamp", "Home", 400))
            cur.execute(insert, items[0])  # Duplicate key rolls back the lamp too.
    except sqlite3.IntegrityError:
        pass
    cur.execute("SELECT * FROM products ORDER BY pid")
    products = cur.fetchall()
    print(products)
    assert products == items

    # Test 2 Q25. Check the strict threshold and an empty result.
    cur.execute("CREATE TABLE orders (order_id INTEGER PRIMARY KEY, region TEXT, amount INTEGER)")
    with db:
        cur.executemany("INSERT INTO orders VALUES (?, ?, ?)",
                        [(1, "West", 4000), (2, "East", 5000),
                         (3, "North", 6000), (4, "West", 7500)])
    rows, total = orders_above(cur, 5000)
    print(rows, total)
    assert [row[0] for row in rows] == [3, 4] and total == 13500
    assert orders_above(cur, 7500) == ([], 0)

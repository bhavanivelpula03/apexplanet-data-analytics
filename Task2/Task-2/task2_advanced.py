
import sqlite3
conn = sqlite3.connect('sales.db')
cursor = conn.cursor()

print("--- 1. SUBQUERY - Avg kanna ekkuva price unna products ---")
for r in cursor.execute("SELECT * FROM sales WHERE price > (SELECT AVG(price) FROM sales)"):
    print(r)

print("\n--- 2. CTE - WITH clause - Customer total ---")
for r in cursor.execute("""
WITH cust_total AS (SELECT customer, SUM(price*quantity) as total FROM sales GROUP BY customer)
SELECT * FROM cust_total WHERE total > 30000
"""):
    print(r)

print("\n--- 3. WINDOW - ROW_NUMBER - Prathi customer ki top product ---")
for r in cursor.execute("""
SELECT customer, product, price,
ROW_NUMBER() OVER (PARTITION BY customer ORDER BY price DESC) as rn
FROM sales
"""):
    print(r)

print("\n--- 4. WINDOW - RANK + LAG ---")
for r in cursor.execute("""
SELECT product, price,
RANK() OVER (ORDER BY price DESC) as rank_no,
LAG(price) OVER (ORDER BY price) as prev_price
FROM sales
"""):
    print(r)

print("\n--- 5. VIEW - Create View ---")
cursor.execute("DROP VIEW IF EXISTS high_sales")
cursor.execute("CREATE VIEW high_sales AS SELECT * FROM sales WHERE price > 10000")
conn.commit()
for r in cursor.execute("SELECT * FROM high_sales"):
    print(r)

conn.close()

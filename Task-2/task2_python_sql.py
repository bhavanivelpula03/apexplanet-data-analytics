import sqlite3
import pandas as pd

conn = sqlite3.connect('sales.db')

# 1. pandas read_sql - motham data
print("--- 1. pandas read_sql ---")
df = pd.read_sql("SELECT * FROM sales", conn)
print(df)

# 2. Business Q1 - Total Revenue
print("\n--- 2. Total Revenue ---")
print(pd.read_sql("SELECT SUM(price*quantity) as revenue FROM sales", conn))

# 3. Business Q2 - Top Customer
print("\n--- 3. Top Customer ---")
print(pd.read_sql("SELECT customer, SUM(price*quantity) as total FROM sales GROUP BY customer ORDER BY total DESC LIMIT 1", conn))

# 4. Reusable Utility Function
def run_query(query):
    return pd.read_sql(query, conn)

print("\n--- 4. Utility Function Test ---")
print(run_query("SELECT product, COUNT(*) as cnt FROM sales GROUP BY product"))

conn.close()

# Task 2 - Python + SQL Data Analysis

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('data/sales.csv')
print(df.head())

# SQL Connection
conn = sqlite3.connect(':memory:')
df.to_sql('sales', conn, index=False)

# SQL Query - Total Sales by Region
query = """
SELECT Region, SUM(Sales) as Total_Sales
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC
"""
result = pd.read_sql(query, conn)
print(result)

# Visualization
result.plot(kind='bar', x='Region', y='Total_Sales')
plt.title('Total Sales by Region')
plt.show()

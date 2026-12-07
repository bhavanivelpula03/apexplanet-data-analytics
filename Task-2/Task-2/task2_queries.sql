-- TASK 2: SQL for Data Extraction

-- DAY 7-8: FUNDAMENTALS
SELECT * FROM sales LIMIT 10;

SELECT Product, Sales FROM sales
WHERE Sales > 1000
ORDER BY Sales DESC;

SELECT Region, SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Region
HAVING SUM(Sales) > 5000;

SELECT s.OrderID, c.CustomerName, s.Sales
FROM sales s
JOIN customers c ON s.CustomerID = c.CustomerID;

-- DAY 9-10: ADVANCED SQL
-- Subquery
SELECT * FROM sales
WHERE Sales > (SELECT AVG(Sales) FROM sales);

-- CTE
WITH RegionSales AS (
  SELECT Region, SUM(Sales) AS Total
  FROM sales GROUP BY Region
)
SELECT * FROM RegionSales ORDER BY Total DESC;

-- Window Function
SELECT Product, Sales,
RANK() OVER (PARTITION BY Region ORDER BY Sales DESC) AS Region_Rank,
LAG(Sales) OVER (ORDER BY OrderDate) AS Prev_Sales
FROM sales;

-- View
CREATE VIEW Top_Products AS
SELECT Product, SUM(Sales) AS Total_Sales
FROM sales GROUP BY Product
ORDER BY Total_Sales DESC LIMIT 5;

SELECT * FROM Top_Products;

-- BUSINESS QUESTIONS
-- Q1: Top 5 Products
SELECT Product, SUM(Sales) AS Total
FROM sales GROUP BY Product ORDER BY Total DESC LIMIT 5;

-- Q2: Monthly Sales Trend
SELECT strftime('%Y-%m', OrderDate) AS Month, SUM(Sales) AS Total
FROM sales GROUP BY Month ORDER BY Month;

-- Q3: Customer Segmentation
SELECT CustomerID, SUM(Sales) AS Total_Spend,
CASE
  WHEN SUM(Sales) > 5000 THEN 'High'
  WHEN SUM(Sales) > 1000 THEN 'Medium'
  ELSE 'Low'
END AS Segment
FROM sales GROUP BY CustomerID;

-- Q4: Sales by Region
SELECT Region, COUNT(*) AS Orders, SUM(Sales) AS Revenue
FROM sales GROUP BY Region;

-- Q5: Top 10 Customers
SELECT CustomerID, SUM(Sales) AS Total
FROM sales GROUP BY CustomerID ORDER BY Total DESC LIMIT 10;

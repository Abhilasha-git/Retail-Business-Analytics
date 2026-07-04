-- ==========================================
-- Retail Business Analytics SQL Queries
-- ==========================================

-- View first 5 records
SELECT * FROM orders LIMIT 5;

-- Total Sales
SELECT SUM(CAST(Sales AS REAL)) AS Total_Sales
FROM orders;

-- Total Profit
SELECT SUM(CAST(Profit AS REAL)) AS Total_Profit
FROM orders;

-- Total Orders
SELECT COUNT(DISTINCT "Order ID") AS Total_Orders
FROM orders;

-- Total Customers
SELECT COUNT(DISTINCT "Customer ID") AS Total_Customers
FROM orders;

-- Count of Loss-Making Orders
SELECT COUNT(*) AS Loss_Making_Orders
FROM orders
WHERE CAST(Profit AS REAL) < 0;

-- Sales by Category
SELECT Category,
       ROUND(SUM(CAST(Sales AS REAL)),2) AS Total_Sales
FROM orders
GROUP BY Category;

-- Profit by Category
SELECT Category,
       ROUND(SUM(CAST(Profit AS REAL)),2) AS Total_Profit
FROM orders
GROUP BY Category;

-- Sales by Region
SELECT Region,
       ROUND(SUM(CAST(Sales AS REAL)),2) AS Total_Sales
FROM orders
GROUP BY Region;

-- Average Sales
SELECT ROUND(AVG(CAST(Sales AS REAL)),2) AS Average_Sales
FROM orders;

-- Average Profit
SELECT ROUND(AVG(CAST(Profit AS REAL)),2) AS Average_Profit
FROM orders;

-- Highest Sale
SELECT MAX(CAST(Sales AS REAL)) AS Highest_Sale
FROM orders;

-- Lowest Sale
SELECT MIN(CAST(Sales AS REAL)) AS Lowest_Sale
FROM orders;

-- Highest Profit
SELECT MAX(CAST(Profit AS REAL)) AS Highest_Profit
FROM orders;

-- Biggest Loss
SELECT MIN(CAST(Profit AS REAL)) AS Biggest_Loss
FROM orders;

-- Top 10 Products by Sales
SELECT "Product Name",
       ROUND(SUM(CAST(Sales AS REAL)),2) AS Total_Sales
FROM orders
GROUP BY "Product Name"
ORDER BY Total_Sales DESC
LIMIT 10;

-- Top 10 Customers by Sales
SELECT "Customer Name",
       ROUND(SUM(CAST(Sales AS REAL)),2) AS Total_Sales
FROM orders
GROUP BY "Customer Name"
ORDER BY Total_Sales DESC
LIMIT 10;
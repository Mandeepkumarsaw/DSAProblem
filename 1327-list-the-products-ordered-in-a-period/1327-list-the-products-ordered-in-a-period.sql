# Write your MySQL query statement below
SELECT p.product_name,Sum(unit) AS unit
FROM Products p
JOIN Orders o
  ON p.product_id = o.product_id
WHERE month(order_date) = 2 AND year(order_date)=2020  
GROUP BY p.product_id
HAVING SUM(unit) >= 100;

-- SELECT (
--     SELECT salary
--     FROM Employee
--     ORDER BY salary DESC
--     LIMIT 1 OFFSET 1
-- ) AS SecondHighestSalary;

WITH cte AS(
    SELECT salary,
    DENSE_RANK() OVER(ORDER BY salary DESC) AS t
    FROM Employee
)

SELECT MAX(salary) AS SecondHighestSalary
FROM cte
WHERE t=2;
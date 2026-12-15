-- cte (you can only use cte querys right after )

WITH cte_example (gender , avg_salary , max_salary , min_salary , count_salary) AS
(SELECT gender , AVG(salary) , MAX(salary) , MIN(salary) , COUNT(salary)
FROM employee_demographics dem
JOIN employee_salary sal
	ON dem.employee_id = sal.employee_id
GROUP BY gender)
SELECT AVG(avg_salary)
FROM cte_example
;

-- you could also use subquery
SELECT AVG(avg_salary)
FROM
(SELECT gender , AVG(salary) avg_salary , MAX(salary) max_salary, MIN(salary) min_salary, COUNT(salary) count_salary
FROM employee_demographics dem
JOIN employee_salary sal
	ON dem.employee_id = sal.employee_id
GROUP BY gender) AS example_subquery
;
-- this is the method with subquery


-- more of cts
WITH cte_example AS
(SELECT employee_id , gender , birth_date
FROM employee_demographics 
WHERE birth_date > '1985-01-01'),
cte_example2 AS
(SELECT employee_id , salary
FROM employee_salary
WHERE salary > 50000)
SELECT *
FROM cte_example
JOIN cte_example2
	ON cte_example.employee_id = cte_example2.employee_id
;





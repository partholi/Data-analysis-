-- joins

SELECT * 
FROM employee_demographics;


SELECT * 
FROM employee_salary;

-- Inner join
SELECT dem.employee_id , age , occupation
FROM employee_demographics AS  dem
INNER JOIN employee_salary AS sal
	ON dem.employee_id = sal.employee_id
ORDER BY age DESC
;

-- outer join
-- left outer join
SELECT *
FROM employee_demographics AS  dem
LEFT JOIN employee_salary AS sal
	ON dem.employee_id = sal.employee_id
ORDER BY age DESC
;

-- right outer join
SELECT *
FROM employee_demographics AS  dem
RIGHT JOIN employee_salary AS sal
	ON dem.employee_id = sal.employee_id
ORDER BY age DESC
;

-- self join
SELECT emp1.employee_id AS emp_santa , 
emp1.first_name AS first_name_santa ,
emp1.last_name AS last_name_santa,
emp2.employee_id AS emp_id , 
emp2.first_name ,
emp2.last_name  
FROM employee_salary AS emp1
JOIN employee_salary AS emp2
	ON emp1.employee_id +1 = emp2.employee_id
;


-- joining multiple tables together

SELECT *
FROM employee_demographics AS  dem
INNER JOIN employee_salary AS sal
	ON dem.employee_id = sal.employee_id
INNER JOIN parks_departments AS pd
	ON sal.dept_id = pd.department_id
;
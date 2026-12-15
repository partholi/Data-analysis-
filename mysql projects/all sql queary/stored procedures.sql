-- stored procedures

SELECT *
FROM employee_salary
WHERE salary >= 50000
;


CREATE PROCEDURE large_salaries()
SELECT *
FROM employee_salary
WHERE salary >= 50000
;

CALL large_salaries();
-- this is not a vary good use of stored procedure 
-- because it stores vary simple query

-- better way to use


DELIMITER :
CREATE PROCEDURE large_salaries2()
BEGIN
	SELECT *
	FROM employee_salary
	WHERE salary >= 50000;
	SELECT *
	FROM employee_salary
	WHERE salary >= 10000;
END :
DELIMITER ;

CALL large_salaries2()


-- parameteres
DELIMITER :
CREATE PROCEDURE large_salaries3(p_emp_id INT)
BEGIN
	SELECT salary
	FROM employee_salary
	WHERE employee_id = p_emp_id;
END :
DELIMITER ;

CALL large_salaries3(1)


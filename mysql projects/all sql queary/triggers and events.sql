-- triggers and events

DELIMITER :
CREATE TRIGGER employee_insert
	AFTER INSERT ON employee_salary
	FOR EACH ROW 
BEGIN
	INSERT INTO employee_demographics (employee_id , first_name , last_name)
	VALUES (NEW.employee_id , NEW.first_name , NEW.last_name);
END :
DELIMITER ;


INSERT INTO employee_salary (employee_id, first_name, last_name, 
occupation, salary, dept_id)
VALUES ( 14 , 'Rohan','partholi' , 'ML engineer' , 100000, null);


SELECT *
FROM employee_demographics;

SELECT *
FROM employee_salary;



-- Events

SELECT *
FROM employee_demographics;


DELIMITER :
CREATE EVENT delete_retirees
ON SCHEDULE EVERY 30 SECOND
DO
BEGIN
	DELETE
    FROM employee_demographics
    WHERE employee_id = 13;
END :
DELIMITER ;

SHOW VARIABLES LIKE 'event%';

update employee_demographics
set employee_id = 13
where first_name = 'Rohan';

SELECT *
FROM employee_salary;




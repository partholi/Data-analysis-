-- string functions

SELECT LENGTH('skyfall');

SELECT first_name, LENGTH(first_name)
FROM employee_demographics
ORDER BY 2;

SELECT UPPER('sky');
SELECT LOWER('SKY');

SELECT TRIM('        sky                  ');
SELECT RTRIM('        sky                  ');
SELECT LTRIM('        sky                  ');

SELECT first_name ,
 LEFT(first_name , 4),
 RIGHT(first_name , 4)
FROM employee_demographics
;



SELECT first_name ,
 LEFT(first_name , 4),
 RIGHT(first_name , 4),
 birth_date ,
 SUBSTRING(birth_date , 1 , 4) AS birth_year
FROM employee_demographics
;


SELECT first_name , REPLACE(first_name , 'a' , 's')
FROM employee_demographics;


SELECT LOCATE('a' , 'rohan');

SELECT first_name , LOCATE( 'An' , first_name)
FROM employee_demographics;

SELECT first_name , last_name ,
CONCAT(first_name , ' ' , last_name) AS full_name
FROM employee_demographics





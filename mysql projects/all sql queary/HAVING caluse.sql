-- having vs where
 
 # we use having because where is incompatible with group by clause 
 # when you write where before group by it first performs the where
 # and because it performs the WHERE clause first the agregate funtion hasn't yet created 
 
 
 SELECT gender , AVG(age)
 FROM employee_demographics
 WHERE AVG(age) > 40 # we can't use the agregate fulntion before grup by
 GROUP BY gender 
 ;
 # but we can use the normal column because its already exits
 
 # where is used for selecting agregated function
 SELECT gender , AVG(age)
 FROM employee_demographics
 GROUP BY gender
 HAVING AVG(age) > 40 
 ;
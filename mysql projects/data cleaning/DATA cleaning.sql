-- I don't know how you gonna understand this i don't even understand it after just 1 min 
-- You are in a hell of a lot problem , I tell you that
-- jocks aside if you are reviewing this that means you are a better 
-- person then i am right now good luck in your
-- journy forwar may you get a better job (or maybe you did )
-- any ways i am happy for you atleast you are better then me byee(lets meet in some other preject)


CREATE DATABASE IF NOT EXISTS world_layoffs;

use world_layoffs;


select *
from layoffs;

-- 1. Remove Duplicates
-- 2. Standardize the Data
-- 3. Null Values or Blank values
-- 4. Remove Any Columns

-- 1. Remove duplicates

CREATE TABLE layoffs_staging
LIKE layoffs;

INSERT layoffs_staging
SELECT *
FROM layoffs;





WITH duplicate_cte AS
(SELECT * ,
ROW_NUMBER() OVER(PARTITION BY company ,location , industry , total_laid_off ,percentage_laid_off, `date`  , stage , country , funds_raised_millions ) AS row_num
from layoffs_staging
)
SELECT *
FROM duplicate_cte
WHERE row_num > 1;

SELECT *
FROM layoffs_staging
WHERE company = 'Casper';


CREATE TABLE `layoffs_staging2` (
  `company` varchar(255) DEFAULT NULL,
  `location` varchar(255) DEFAULT NULL,
  `industry` varchar(255) DEFAULT NULL,
  `total_laid_off` int DEFAULT NULL,
  `percentage_laid_off` varchar(50) DEFAULT NULL,
  `date` varchar(50) DEFAULT NULL,
  `stage` varchar(255) DEFAULT NULL,
  `country` varchar(255) DEFAULT NULL,
  `funds_raised_millions` int DEFAULT NULL,
  `row_num` int
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;


SELECT *
FROM layoffs_staging2
WHERE row_num > 1
;

INSERT INTO layoffs_staging2
SELECT * ,
ROW_NUMBER() OVER(
PARTITION BY company ,location , industry 
, total_laid_off ,percentage_laid_off, `date`  
, stage , country , funds_raised_millions ) AS row_num
from layoffs_staging;

select *
FROM layoffs_staging2
WHERE row_num > 1
;

SELECT *
FROM layoffs_staging2;



-- Standardizing data

SELECT company ,TRIM(company)
FROM layoffs_staging2;

update layoffs_staging2
set company = Trim(company);

SELECT distinct industry
FROM layoffs_staging2;


UPDATE layoffs_staging2
SET industry = 'Crypto'
WHERE industry LIKE 'Crypto%';


SELECT DISTINCT country
FROM layoffs_staging2
ORDER BY 1;

SELECT DISTINCT country , TRIM(TRAILING '.' FROM country)
FROM layoffs_staging2
ORDER BY 1;

UPDATE layoffs_staging2
SET country = TRIM(TRAILING '.' FROM country)
WHERE country LIKE 'United States%';

SELECT `date`,
STR_TO_DATE(`date` , '%m/%d/%Y')
FROM layoffs_staging2;

UPDATE layoffs_staging2
SET `date` = STR_TO_DATE(`date` , '%m/%d/%Y');

ALTER TABLE layoffs_staging2
MODIFY COLUMN `date` DATE;


-- 3. null values or blank values

select*
from layoffs_staging2;

SELECT *
FROM layoffs_staging2
WHERE total_laid_off is null
AND percentage_laid_off is null;

select*
from layoffs_staging2
where industry is null
or industry = '' ;

select *
from layoffs_staging2
where company like "Bally%";

select t1.industry , t2.industry
from layoffs_staging2 t1
join layoffs_staging2 t2
	on t1.company = t2.company 
	and t1.location = t2.location
where (t1.industry is null or t1.industry = '')
and t2.industry is not null;

update layoffs_staging2 
set industry = null
where industry = '';

update layoffs_staging2 t1
join layoffs_staging2 t2
	on t1.company = t2.company
set t1.industry = t2.industry
where(t1.industry is null or t1.industry = '')
and t2.industry is not null;

SELECT *
FROM layoffs_staging2;


-- 4. remove any colums or rows

ALTER TABLE layoffs_staging2
DROP COLUMN row_num;










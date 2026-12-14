-- Exploratory Data Analysis


SELECT *
FROM layoffs_staging2;

SELECT MAX(total_laid_off) , MAX(percentage_laid_off)
FROM layoffs_staging2;

SELECT *
FROM layoffs_staging
WHERE percentage_laid_off = 1
ORDER BY funds_raised_millions desc;

SELECT company , sum(total_laid_off)
FROM layoffs_staging2
GROUP BY company
ORDER BY 2 DESC;

SELECT MIN(`date`) , MAX(`date`)
FROM layoffs_staging2;

SELECT  stage, sum(total_laid_off)
FROM layoffs_staging2
GROUP BY stage
ORDER BY 1 DESC;

SELECT  year(`date`), sum(total_laid_off)
FROM layoffs_staging2
GROUP BY year(`date`)
ORDER BY 1 DESC;

SELECT company  , total_laid_off
FROM layoffs_staging2
WHERE country =  'India'
GROUP BY company , total_laid_off
order by 2 desc;

SELECT  stage, sum(total_laid_off)
FROM layoffs_staging2
GROUP BY stage
ORDER BY 1 DESC;


--

SELECT SUBSTRING(`date` , 1 , 7) AS `month` , SUM(total_laid_off) as total_off
FROM layoffs_staging2
WHERE SUBSTRING(`date` , 1 , 7) is not null
GROUP BY `month`
ORDER BY 1 ASC;


WITH Rolling_total AS
(
SELECT SUBSTRING(`date` , 1 , 7) AS `month`, SUM(total_laid_off)as total_off
FROM layoffs_staging2
WHERE SUBSTRING(`date` , 1 , 7) is not null
GROUP BY `month`
ORDER BY 1 ASC
)
SELECT `month` ,total_off, sum(total_off) OVER(ORDER BY `month` ) AS rolling_total
FROM Rolling_total
order by `month` ;

SELECT company , YEAR(`date`) , SUM(total_laid_off)
FROM layoffs_staging2
GROUP BY company , YEAR(`date`)
ORDER BY 3 desc;

WITH company_year (company , years , total_laid_off)as
(SELECT company , YEAR(`date`) , SUM(total_laid_off)
FROM layoffs_staging2
GROUP BY company , YEAR(`date`)
ORDER BY 3 desc) , company_year_rank as
(select *,
dense_rank() over(partition by years ORDER BY total_laid_off desc) as ranks
from company_year
where years is not null)
select *
from company_year_rank
where ranks <= 5; 

CREATE VIEW gold.retention_rate AS
SELECT cohort_year,
       COUNT(CASE WHEN retained = 1 THEN 1 END) * 1.0 / COUNT(*) AS retention_rate
FROM gold.student_term_features
GROUP BY cohort_year;

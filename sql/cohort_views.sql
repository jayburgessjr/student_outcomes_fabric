
CREATE VIEW gold.cohort_summary AS
SELECT cohort_year, COUNT(DISTINCT student_id) AS cohort_size
FROM gold.student_term_features
GROUP BY cohort_year;

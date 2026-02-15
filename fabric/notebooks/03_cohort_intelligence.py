
from pyspark.sql.functions import year, countDistinct
enrollments = spark.table('silver.enrollments')
cohorts = enrollments.withColumn('cohort_year', year('start_date'))\
    .groupBy('cohort_year').agg(countDistinct('student_id').alias('students'))
cohorts.write.mode('overwrite').saveAsTable('gold.cohort_performance')

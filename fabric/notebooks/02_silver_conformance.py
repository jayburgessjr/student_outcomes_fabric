
from pyspark.sql.functions import when, col
df = spark.table('bronze.students')
df_clean = df.withColumn('is_active', when(col('status')=='Active',1).otherwise(0))
df_clean.write.mode('overwrite').saveAsTable('silver.students')

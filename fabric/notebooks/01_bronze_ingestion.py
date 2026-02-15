
from pyspark.sql import SparkSession
spark = SparkSession.builder.getOrCreate()
df = spark.read.csv('/Files/raw/students.csv', header=True, inferSchema=True)
df.write.mode('overwrite').saveAsTable('bronze.students')

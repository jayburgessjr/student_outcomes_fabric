
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.classification import LogisticRegression
df = spark.table('gold.student_term_features')
va = VectorAssembler(inputCols=['gpa','credits_completed','attendance_rate'], outputCol='features')
data = va.transform(df)
lr = LogisticRegression(labelCol='retained')
model = lr.fit(data)
model.transform(data).write.mode('overwrite').saveAsTable('gold.retention_risk')

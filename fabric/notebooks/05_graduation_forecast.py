
from pyspark.ml.classification import LogisticRegression
df = spark.table('gold.student_graduation_features')
lr = LogisticRegression(labelCol='graduated')
model = lr.fit(df)
model.transform(df).write.mode('overwrite').saveAsTable('gold.graduation_forecast')

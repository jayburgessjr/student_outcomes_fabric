
from pyspark.ml.classification import RandomForestClassifier
df = spark.table('gold.placement_features')
rf = RandomForestClassifier(labelCol='placed', numTrees=50)
model = rf.fit(df)
model.transform(df).write.mode('overwrite').saveAsTable('gold.placement_scores')

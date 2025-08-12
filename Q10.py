from pyspark.sql import SparkSession
from pyspark.sql import functions as f
from pyspark.sql.functions import array_max, explode, col

data = [("Ali", 0, [100]), ("Barbara", 1, [300, 250, 100]), ("Cesar", 1, [350, 100]), ("Dongmei", 1, [400, 100]),
        ("Eli", 2, [250]), ("Florita", 2, [500, 300, 100]), ("Gatimu", 3, [300, 100])]

spark = SparkSession.builder \
                    .master("local[3]") \
                    .appName("MiscDemo") \
                    .getOrCreate()

peopleDF = spark.createDataFrame(data).toDF("name", "department", "score")
peopleDF.show()
peopleDF.printSchema()
peopleDF.withColumn("max_score",array_max("score")).groupby("department").agg(f.max("name").alias("name") , f.max("max_score").alias("highest")).show()

peopleDF.withColumn("score",explode(col("score"))).groupby("department").agg(f.max("name"),f.max("score")).withColumnRenamed("max(name)","name").show()

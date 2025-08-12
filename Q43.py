
from pyspark.sql import SparkSession, Column, Window
from pyspark.sql.functions import struct

from pyspark.sql.functions import sort_array, collect_list
import pyspark.sql.functions as f


spark = SparkSession.builder \
                    .master("local[3]") \
                    .appName("MiscDemo") \
                    .getOrCreate()

rawData = [(1, 1000, "Apple", 0.76), (2, 1000, "Apple", 0.11), (1, 2000, "Orange", 0.98), (1, 3000, "Banana", 0.24),
           (2, 3000, "Banana", 0.99)]

dfA = spark.createDataFrame(rawData).toDF("UserKey", "ItemKey", "ItemName", "Score")

dfA.show()
dfA.sample(True,0.9,seed = 5).show()
dfA.withColumn("Collection",collect_list(struct("Score","ItemName","ItemKey")).over(Window.partitionBy("UserKey"))).select("UserKey","Collection").show()
df_w = dfA.groupBy("UserKey").agg(collect_list(struct("Score","ItemName","ItemKey")).alias("Collection_Val"))
df_w.show()
# df_w.write.format("csv").mode("overwrite").option("path","data/sink/Q43_ans/").save()
df_w.write.format("json").mode("overwrite").save("data/sink/Q43")


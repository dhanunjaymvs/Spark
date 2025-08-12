from pyspark.sql import SparkSession
from pyspark.sql.types import IntegerType
from pyspark.sql.functions import col
import pyspark.sql.functions as f


spark = SparkSession.builder \
                    .master("local[3]") \
                    .appName("MiscDemo") \
                    .getOrCreate()

a = [1002, 3001, 4002, 2003, 2002, 3004, 1003, 4006]
b = spark.createDataFrame(a, IntegerType()) \
        .withColumn("x", col("value") % 1000)
b.show()

c = b \
    .groupBy(col("x")) \
    .agg(f.count("x"), f.sum("value")) \
    .drop("x") \
    .toDF("count", "total") \
    .orderBy(col("count").desc(), col("total")) \
    .limit(1) \
    .show()
'''
value x
1002    2
3001    1
4002    2
2003    3
2002    2
3004    4
1003    3
4006    6

1   1   3001
2   3   7006        ---     1  
3   2   3005
4   1   3004
6   1   4006

'''
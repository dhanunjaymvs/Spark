from pandas.core.interchange.dataframe_protocol import DataFrame
from pyspark.sql import SparkSession, Column
from pyspark.sql.functions import udf, to_date, expr, col, date_sub, to_timestamp, desc, asc
from pyspark.sql.types import IntegerType

spark = SparkSession.builder \
                    .master("local[3]") \
                    .appName("MiscDemo") \
                    .getOrCreate()


df = spark.createDataFrame([('1997-02-28 10:30:00',),('1998-04-12 11:45:40',)], ['t'])
df.sort(expr("t desc")).show()
df.orderBy(asc("t")).show()
df.printSchema()
df.withColumn("t",to_timestamp("t")).printSchema()

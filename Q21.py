from pandas.core.interchange.dataframe_protocol import DataFrame
from pyspark.sql import SparkSession, Column
from pyspark.sql.functions import udf, to_date, expr, col, date_sub
from pyspark.sql.types import IntegerType

spark = SparkSession.builder \
                    .master("local[3]") \
                    .appName("MiscDemo") \
                    .getOrCreate()


data = [("2023-01-01",), ("2023-02-15",), ("2023-03-30",)]

df = spark.createDataFrame(data).toDF("today")
df.show()
df.printSchema()
df_d = df.withColumn("today", to_date("today","yyyy-MM-dd"))
# df_d.withColumn("week_ago",expr("today-7")).show()
df_d.withColumn("week_ago",date_sub(col("today"),7)).show()
from pandas.core.interchange.dataframe_protocol import DataFrame
from pyspark.sql import SparkSession, Column
from pyspark.sql.functions import udf, to_date, expr, col, date_sub, to_timestamp, desc, asc, lit
from pyspark.sql.types import IntegerType

spark = SparkSession.builder \
                    .master("local[3]") \
                    .appName("MiscDemo") \
                    .getOrCreate()

df = spark.range(1 * 10000000).toDF("id").withColumn("s2", col("id") * col("id")).withColumn("s3", lit(1))

df.write.text("my_file.txt")
#For Text files, we can have only one column

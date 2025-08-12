from pyspark.sql import SparkSession
from pyspark.sql.functions import udf
from pyspark.sql.types import IntegerType


def squared(s):
    return s * s

spark = SparkSession.builder \
                    .master("local[3]") \
                    .appName("MiscDemo") \
                    .getOrCreate()


spark.udf.register("square", squared,IntegerType())
spark.range(1, 20).createOrReplaceTempView("test")
spark.sql("select id, square(id) as  from test").show()
# df.show()
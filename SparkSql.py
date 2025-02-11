from pyspark.sql import SparkSession

from lib.logger import Log4J

if __name__ == __name__:
    spark = SparkSession.builder.master("local[3]").appName("SparkSQL").getOrCreate()

    logger = Log4J(spark)

    df = spark.read.option("header","true").option("inferSchema","true").csv("data/sample_data.csv")
    df.createOrReplaceTempView("emp_tbl")
    df_out = spark.sql("select Location , count(Age) as Count  from emp_tbl where Age>30 group by Location ")

    df_out.show()

    logger.info("SparkSQL demo is demoed !!")
    print(spark.version)
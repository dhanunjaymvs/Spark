from pyspark.sql import SparkSession

from lib.logger import Log4J
from lib.utils import load_csv_df

if __name__ == "__main__":
    print(f"Spark Sql Table Demo started ...!!")

    spark = (SparkSession.builder.master("local[3]").appName("Spark SQL Table") \
             .enableHiveSupport() \
             .getOrCreate())

    logger = Log4J(spark)

    df = load_csv_df(spark, "data/sample_data.csv")
    df.show()

    spark.sql("CREATE DATABASE IF NOT EXISTS EMP")
    spark.catalog.setCurrentDatabase("EMP")
    df.write.format("csv").mode("overwrite").bucketBy(2,"Location") \
        .sortBy("Location") \
        .saveAsTable("emp_data")
    logger.info(f"Tables list {spark.catalog.listTables()}")

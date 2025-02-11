import sys

from lib.utils import get_spark_app_config, load_csv_df, count_by_country
from pyspark.sql import *
# from pyspark.sql import SparkSession

from lib.logger import Log4J

if __name__ == "__main__":
    print("Starting Python Project1")


    conf = get_spark_app_config()
    spark = SparkSession  \
                .builder  \
                .config(conf=conf) \
                .getOrCreate()

    logger=Log4J(spark)

    conf_out = spark.sparkContext.getConf()
    app_name = conf_out.get("spark.app.name")
    # logger.info(conf_out.toDebugString())

    print(f"Spark app name is {app_name}")

    logger.info("Started HelloSpark !!  ")

    df=load_csv_df(spark, "data/sample_data.csv")

    # df.printSchema()
    # df.show()

    filtered_df = df.where("Age>30").select("Name","Age","Salary","Location")
    # filtered_df.show()

    partitioned_df = filtered_df.repartition(2)

    print(f"Grouping by Location ......")
    df_count = count_by_country(partitioned_df)
    logger.info( df_count.collect() )
    input("Press Enter : ")

    logger.info("Completed the Hellospark  !! ")

    spark.stop()
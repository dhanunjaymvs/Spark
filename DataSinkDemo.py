from pyspark.sql import SparkSession
from pyspark.sql.functions import spark_partition_id

from lib.logger import Log4J
from lib.utils import load_csv_df

if __name__ == "__main__":
    spark = SparkSession.builder.master("local[3]").appName("Spark Data Sink").getOrCreate()

    logger = Log4J(spark)

    df = load_csv_df(spark, "data/sample_data.csv")
    df.show()

    partitioned_df = df.repartition(3)

    partitioned_df.write \
        .format("avro") \
        .mode("overwrite") \
        .option("path", "data/sink/avro") \
        .partitionBy("Location") \
        .save()

    logger.info(f"Num of partitions while writing .. {partitioned_df.rdd.getNumPartitions()}")
    partitioned_df.groupBy(spark_partition_id()).count().show()

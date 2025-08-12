from pyspark.sql import SparkSession
from pyspark.sql.functions import regexp_extract, substring_index

from lib.logger import Log4J

if True:
    spark = SparkSession.builder \
                .master("local[3]") \
                .appName("RowDemo") \
                .getOrCreate()

    logger = Log4J(spark)

    file_df = spark.read.text("data/apache_log.txt")
    print(file_df.count() )
    file_df.printSchema()



    # log_reg = r'^(\S+) (\S+) (\S+) \[([\w:/]+\s[+\-]\d{4})\] "(\S+) (\S+) (\S+)" (\d{3}) (\S+) (\S+) "([^"]* '
    log_reg = r'^(\S+) (\S+) (\S+) \[([\w:/]+\s[+\-]\d{4})\] "(\S+) (\S+) (\S+)" (\d{3}) (\S+) (\S+) "([^"]*)"'

    print(log_reg)
    print(type(log_reg))

    logs_df = file_df.select(regexp_extract('value',log_reg , 1).alias("ip"),
                             regexp_extract('value', log_reg, 4).alias("date"),
                             regexp_extract('value', log_reg, 6).alias("request"),
                             regexp_extract('value', log_reg, 10).alias("referrer"),
                             )

    logs_df.printSchema()
    print(logs_df)
    logs_df.show()

    logs_df.where("trim(referrer) != '-' ") \
        .withColumn("referrer",substring_index("referrer","/",3))  \
        .groupby("referrer").count().show()
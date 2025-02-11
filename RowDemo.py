from pyspark.sql import SparkSession
from pyspark.sql.functions import to_date, col
from pyspark.sql.types import StructField, StringType, Row, StructType
from lib.logger import Log4J

def to_date_def(df,fmt,fld):
    logger.info(f"Calling to_data_def({df},{fmt},{fld})" )
    return df.withColumn(fld,to_date(fld,fmt))




if True:
    spark = SparkSession.builder \
                .master("local[3]") \
                .appName("RowDemo") \
                .getOrCreate()

    logger = Log4J(spark)

    my_schema = StructType ( [
        StructField ("ID" ,StringType()) ,
        StructField("EventDate",StringType())
    ]
    )

    my_rows = []
    my_rows.append(Row("123", "04/05/2020"))
    my_rows.append(Row("124","4/05/2020"))
    my_rows.append(Row("125","04/5/2020"))
    my_rows.append(Row("126", "4/5/2020"))

    # print(my_rows)

    my_rdd = spark.sparkContext.parallelize(my_rows,2)
    my_df = spark.createDataFrame(my_rdd,my_schema)
    my_df.printSchema()
    my_df.show()

    new_df = to_date_def(my_df,"M/d/y","EventDate")
    new_df.printSchema()
    new_df.show()
from pyspark.sql import SparkSession
from pyspark.sql.functions import to_date, col, udf, expr
from pyspark.sql.types import  StringType
from lib.logger import Log4J
from lib.utils import parse_gender

if __name__ == "__main__":
    print(__name__)
    spark = SparkSession.builder \
                .master("local[3]") \
                .appName("RowDemo") \
                .getOrCreate()

    logger = Log4J(spark)

    survey_df = spark.read \
        .option("header","true") \
        .option("inferSchema", "true") \
        .csv("data/survey_large.csv")

    # survey_df.show(15)
    #Registering UDF as dataframe
    logger.info("UDF Registering ... ! ")
    parse_gender_udf = udf(parse_gender,StringType())
    [logger.info(f) for f in spark.catalog.listFunctions() if "parse_gender" in f.name]
    survey_df_udf  =  survey_df.withColumn("Gender",parse_gender_udf("Gender"))
    survey_df_udf.show(15)

    #Registering UDF as SQL function
    logger.info("UDF Registering as SQL Function ... !  ")
    spark.udf.register("parse_gender_sql_udf",parse_gender,StringType())
    [logger.info(f) for f in spark.catalog.listFunctions() if "parse_gender" in f.name]
    survey_df_sql_udf = survey_df.withColumn("Gender",expr("parse_gender_sql_udf(Gender)"))
    survey_df_sql_udf.show(15)


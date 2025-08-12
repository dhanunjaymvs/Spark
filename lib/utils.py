import configparser
import re

from pyspark import SparkConf
from pyspark.sql.functions import coalesce, when


def get_spark_app_config():
    spark_conf = SparkConf()
    config = configparser.ConfigParser()
    config.read("spark.conf")

    for(key,val) in config.items("SPARK_APP_CONFIGS"):
        spark_conf.set(key,val)
    return spark_conf

def load_csv_df(spark,data_file):
    return spark.read \
        .option("header", "true") \
        .option("inferSchema", "true") \
        .csv(data_file)

def count_by_country(df):
    grouped_df = df.groupby("Location").count()
    return grouped_df

def parse_gender(gender):
    female_pattern =  r"^f$|f.m|w.m"
    male_pattern   =  r"^m$|m.l|ma"

    if re.search(female_pattern,gender.lower()) :
        return "Female"
    elif re.search(male_pattern,gender.lower()):
        return "Male"
    else:
        return "Unknown"

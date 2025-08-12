from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *

spark = SparkSession.builder \
                .master("local[3]") \
                .appName("MiscDemo") \
                .getOrCreate()

data_list = [("Ravi","28","1",2002),("Raju",23,5,81),("Kumar",12,12,6),("Naresh",7,8,63),("Raju",23,5,81)]

raw_df = spark.createDataFrame(data_list).toDF("Name","Day","Month","Year").repartition(3)
raw_df.printSchema()

#Changing Schema / Inline cast
df1 = raw_df.withColumn("id",monotonically_increasing_id()).withColumn("Year",expr('''cast(Year as int)''')) \
                                                                       .withColumn("Day", col("Day").cast(IntegerType())) \
                                                                       .withColumn("Month", col("Month").cast(IntegerType()))

df1.show()
df1.printSchema()

#Case When Then

df2 = df1.withColumn("Year", expr('''
                                case 
                                    when Year<26 then Year+2000
                                    when Year<100 then Year+1900
                                    else Year
                                end
                                '''))
df2.show()

df3 = df2.withColumn("DOB", to_date(expr( "concat(Day,'/',Month,'/',Year)"),'d/M/y'))
df3.show()
df3.printSchema()

df4 = df3.drop("Day","Month","Year") \
        .dropDuplicates(["Name"]) \
        .sort(expr("DOB desc"))
df4.show()


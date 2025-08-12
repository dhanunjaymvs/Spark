from pyspark.sql import SparkSession, Window
from pyspark.sql import functions as f
from pyspark.sql.functions import month, col

from lib.logger import Log4J

if __name__ == "__main__":
    spark = SparkSession.builder \
                    .master("local[3]") \
                    .appName("MiscDemo") \
                    .getOrCreate()

    logger = Log4J(spark)

    invoice_df = spark.read.format("csv").option("header","true").option("inferSchema","true").load("data/invoice_sample.csv")
    # invoice_df.printSchema()
    invoice_df.show()

    #Simple Aggregation
    invoice_df.select(f.count("*").alias("Count *")
                      ,f.sum("InvoiceAmount").alias("InvoiceSum")
                      ,f.avg("InvoiceAmount").alias("InvoiceAvgAmt")
                      ,f.countDistinct("InvoiceDate").alias("TranDates")
                      ).show()

    #Grouping
    invoice_df.groupby("PaymentMethod" , "PaymentStatus") \
                .agg(f.round(f.sum("InvoiceAmount"),2).alias("SumAmount")).sort("PaymentMethod").show()


    invoice_df.printSchema()

    monthly_agg = invoice_df.withColumn("Month",month(col("InvoiceDate"))).groupby("Month").agg(f.count("InvoiceID").alias("InvoiceCount")).sort("Month")
    monthly_agg.show()

    # monthly_agg.withColumn("RunningCount",f.sum("InvoiceCount").over(Window.partitionBy("Month").rowsBetween(Window.unboundedPreceding,Window.currentRow))).show()
    monthly_agg.withColumn("RunningCount", f.sum("InvoiceCount").over(
        Window.rowsBetween(Window.unboundedPreceding, Window.currentRow))).show()
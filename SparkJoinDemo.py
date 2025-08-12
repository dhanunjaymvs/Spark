from pyspark.sql import SparkSession
from pyspark.sql.functions import expr

from lib.logger import Log4J

if __name__ == "__main__":
    spark = SparkSession.builder \
                    .master("local[3]") \
                    .appName("MiscDemo") \
                    .getOrCreate()

    logger = Log4J(spark)

    dept_list = [(10,"IT","Hyderabad"),
                 (20,"Accounts","Mumbai"),
                 (30,"Sales","Chennai"),
                 (50, "Audit", "Chennai")
                 ]

    emp_list = [ (101,"Alice","Analyst",10,3000) ,
                 (102,"Joe","Sales Man",30,2500) ,
                 (103,"Franco","Accountant",20,3400),
                 (104,"Suresh","Team Lead",10,5500),
                 (105,"Naresh","Bench",40,1500)
                 ]
    df_dept = spark.createDataFrame(dept_list).toDF("DeptID","DeptName","Loc")
    df_emp  = spark.createDataFrame(emp_list).toDF("empid","ename","job","DeptID","Sal")
    df_emp.show()
    df_dept.show()

    join_expr = df_emp.DeptID==df_dept.DeptID
    df_emp.join(df_dept,join_expr,"left").drop(df_dept.DeptID).withColumn("DeptName",expr("coalesce(DeptName,'NA')")).withColumn("Loc",expr("coalesce(Loc,'NA')")).show()
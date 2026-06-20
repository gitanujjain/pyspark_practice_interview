# Objective to learn the how to apply self join.
# Find Employees Earning More Than Their Manager

import os
import findspark
from pyspark.sql import SparkSession
from pyspark.sql.functions import  *
findspark.init()
os.environ['SPARK_LOCAL_IP'] = '127.0.0.1'

emp_data = [
    {"emp_id": 1, "emp_name": "John", "salary": 10000, "manager_id": None},
    {"emp_id": 2, "emp_name": "David", "salary": 12000, "manager_id": 1},
    {"emp_id": 3, "emp_name": "Smith", "salary": 8000, "manager_id": 1},
    {"emp_id": 4, "emp_name": "Alex", "salary": 15000, "manager_id": 2},
    {"emp_id": 5, "emp_name": "Bob", "salary": 9000, "manager_id": 2}
    ]

spark = SparkSession.builder.master("local[*]").appName("Program_6").getOrCreate()
emp_df=spark.createDataFrame(emp_data)
emp_df.show()
emp_join_df=emp_df.alias("emp").join(emp_df.alias('mang'), col("emp.manager_id") ==col("mang.emp_id"), how='left')
emp_join_df.show()
df=emp_join_df.select(col("emp.emp_name").alias("emp_name"), col("mang.emp_name").alias("mang_name"), col("emp.salary").alias("emp_salary") ).where(col("emp.salary")>col("mang.salary"))
df.show()
spark.stop()
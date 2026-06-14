##################################################
# EY Interview Data Engineer :
# 1. Load the following sample dataset into a PySpark DataFrame:
# 2. Perform the following operations:
#     1.  Replace all NULL values in the Quantity column with 0.
#     2. Replace all NULL values in the Price column with the average price of the existing data.
#     3. Drop rows where the Product column is NULL.
#     4. Fill missing Sales_Date with a default value of '2025-01-01'.
#     5. Drop rows where all columns are NULL.
#####################################################


import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
import findspark
findspark.init()
os.environ['SPARK_LOCAL_IP'] = '127.0.0.1'
spark = SparkSession.builder.master("local[*]").appName("EY_Interview").getOrCreate()

data = [(1, "Laptop", 10, 50000, "North", "2025-01-01"),
        (2, "Mobile", None, 15000, "South", None),
        (3, "Tablet", 20, None, "West", "2025-01-03"),
        (4, "Desktop", 15, 30000, None, "2025-01-04"),
        (5, None, None, None, "East", "2025-01-05")]

columns = ["Sales_ID", "Product", "Quantity", "Price", "Region", "Sales_Date"]
# Question 1:  Load the following sample dataset into a PySpark DataFrame

data_df = spark.createDataFrame(data, schema=columns)
data_df.show()

# 2. Perform the following operations:
#  2_1.  Replace all NULL values in the Quantity column with 0.
data_df_2_1 = data_df.withColumn("Quantity", when(col("Quantity").isNull(), 0).otherwise(col("Quantity")))
data_df_2_1.show()

#     2_2. Replace all NULL values in the Price column with the average price of the existing data.
avg_value=data_df_2_1.agg(avg("Price").alias("avg_Price")).collect()[0]["avg_Price"]
data_df_2_2=data_df_2_1.withColumn("Price", when(col("Price").isNull(), avg_value).otherwise(col("Price")))
data_df_2_2.show()

#     2_3. Drop rows where the Product column is NULL.
data_df_2_3=data_df_2_2.dropna(subset=["Product"])
data_df_2_3.show()

#     2_4. Fill missing Sales_Date with a default value of '2025-01-01'.
data_df_2_4=data_df_2_3.withColumn("Sales_Date", when(col("Sales_Date").isNull(), '2025-01-01').otherwise(col("Sales_Date")))
data_df_2_4.show()
#     2_5 Drop rows where all columns are NULL.
data_df_2_5=data_df_2_4.dropna(how='all')
data_df_2_5.show()

spark.stop()
# Find the names of customers who have placed more than one order and the total amount they have spent in each order.
# find the name of customer who have not placed any order 
import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
import findspark
findspark.init()

os.environ['SPARK_LOCAL_IP'] = '127.0.0.1'

customers= [
        {"customer_id": 1, "customer_name": "Alice"},
        {"customer_id": 2, "customer_name": "Bob"},
        {"customer_id": 3, "customer_name": "Charlie"},
        {"customer_id": 4, "customer_name": "David"}
    ]
orders = [
        {"order_id": 101, "customer_id": 1, "order_date": "2024-01-10", "amount": 1200},
        {"order_id": 102, "customer_id": 1, "order_date": "2024-01-20", "amount": 800},
        {"order_id": 103, "customer_id": 2, "order_date": "2024-02-15", "amount": 1500},
        {"order_id": 104, "customer_id": 1, "order_date": "2024-02-20", "amount": 600},
        {"order_id": 105, "customer_id": 3, "order_date": "2024-02-25", "amount": 2000},
        {"order_id": 106, "customer_id": 2, "order_date": "2024-03-05", "amount": 700}
    ]

spark = SparkSession.builder.master("local[*]").appName("test").getOrCreate()

spark.sparkContext.setLogLevel("ERROR")
cust_df= spark.createDataFrame(customers)
order_df = spark.createDataFrame(orders)
order_count_df= order_df.groupBy("customer_id").agg(sum('amount').alias("total_amount"), count('order_id').alias("total_order"))
joined_df=order_count_df.join(cust_df,on= "customer_id",how="left")
final_df=joined_df.select(col("customer_name"),col("total_order"),col("total_amount")).where(col("total_order")>1).orderBy(col("total_amount"))
final_df.show()

joined_df=cust_df.join(order_count_df,on= "customer_id",how="left")
final_df=joined_df.select(col("customer_name")).where(col("total_order").isNull())
final_df.show()
spark.stop()



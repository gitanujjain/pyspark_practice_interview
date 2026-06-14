# simple read The data create The data frame
import os
import sys
from pyspark.sql import SparkSession
import findspark
findspark.init()
os.environ['SPARK_LOCAL_IP'] = '127.0.0.1'

# Correct way to create SparkSession (no passing.master("local[0]") SparkContext directly)
spark = SparkSession.builder \
    .appName("PySparkTest") \
    .master("local[*]") \
    .config("spark.sql.adaptive.enabled", "false") \
    .getOrCreate()

# Test
data = [("Alice", 34), ("Bob", 45), ("Cathy", 29)]
df = spark.createDataFrame(data, ["Name", "Age"])
df.show()

spark.stop()
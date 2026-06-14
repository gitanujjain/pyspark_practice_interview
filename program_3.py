import os
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
import findspark
findspark.init()
os.environ['SPARK_LOCAL_IP'] = '127.0.0.1'


spark = SparkSession.builder.appName('progrram_3').getOrCreate()

data= [(1,),(2,),(6,),(7,)]

df = spark.createDataFrame(data, schema=['id'])
df.show()
a=df.agg(min(col("id"))).collect()[0][0]
b=df.agg(max(col("id"))).collect()[0][0]
print(a,b)
all_id = spark.range(a,b+1).toDF("id")
diff= all_id.join(df,"id", how="right_outer")
diff.show()



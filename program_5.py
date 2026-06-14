# create the new columns for the first name and last name from email and also create The full name.

import os

from pyspark.sql import  SparkSession
from pyspark.sql.functions import *
import findspark
os.environ['SPARK_LOCAL_IP'] = '127.0.0.1'
findspark.init()

spark = SparkSession.builder.master("local[*]").getOrCreate()

data =[('anuj.jain@gmail.com',) ,('rahul.jain@gmail.com',),( 'kapil.jain@gmail.com',),('xyz',)]
df= spark.createDataFrame(data, schema=['email'])
df.show()
new_df=(df.withColumn('first_name',split(split(col('email'),'@')[0],"\\.")[0]).
            withColumn('last_name',split(split(col('email'),'@')[0],"\\.")[1]).
        withColumn('domain_name',split(split(col('email'),'@')[1],"\\.")[0]))
new_df.show()

spark.stop()

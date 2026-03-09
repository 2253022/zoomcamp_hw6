
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.getOrCreate()

df = spark.read.parquet("yellow_tripdata_2025-11.parquet")

result = df     .withColumn("pickup_date", F.to_date("tpep_pickup_datetime"))     .filter("pickup_date = '2025-11-15'")     .count()

print("Trips on 15 Nov 2025:", result)

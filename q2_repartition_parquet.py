
from pyspark.sql import SparkSession

spark = SparkSession.builder     .master("local[*]")     .appName("zoomcamp_hw6_q2")     .getOrCreate()

df = spark.read.parquet("yellow_tripdata_2025-11.parquet")

df4 = df.repartition(4)

df4.write.mode("overwrite").parquet("yellow_parquet_output")

print("Saved repartitioned parquet files in yellow_parquet_output folder.")

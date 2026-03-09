from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.getOrCreate()

df = spark.read.parquet("yellow_tripdata_2025-11.parquet")

# Convert timestamps to seconds using unix_timestamp
df2 = df.withColumn(
    "duration_hours",
    (F.unix_timestamp("tpep_dropoff_datetime") - F.unix_timestamp("tpep_pickup_datetime")) / 3600
)

# Show top 5 longest trips
df2.orderBy(F.col("duration_hours").desc()).select("duration_hours").show(5)

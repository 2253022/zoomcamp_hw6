from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

# Read trips and zones data
trips = spark.read.parquet("yellow_tripdata_2025-11.parquet")
zones = spark.read.option("header", True).csv("taxi_zone_lookup.csv")

# Create temporary views
trips.createOrReplaceTempView("trips")
zones.createOrReplaceTempView("zones")

# Query to get the least frequent pickup zones
spark.sql("""
SELECT z.Zone, COUNT(*) as trips
FROM trips t
LEFT JOIN zones z
ON t.PULocationID = z.LocationID
GROUP BY z.Zone
ORDER BY trips ASC
LIMIT 10
""").show(truncate=False)  # <-- Set truncate=False to see full zone names


from pyspark.sql import SparkSession

spark = SparkSession.builder     .master("local[*]")     .appName("zoomcamp_hw6_q1")     .getOrCreate()

print("Spark Version:", spark.version)

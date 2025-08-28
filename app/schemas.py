from pyspark.sql.types import StructType, StructField, StringType, IntegerType, TimestampType

# Example schema
event_schema = StructType([
    StructField("user_id", StringType(), True),
    StructField("event_type", StringType(), True),
    StructField("value", IntegerType(), True),
    StructField("event_time", TimestampType(), True),
])

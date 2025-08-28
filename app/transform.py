from pyspark.sql.functions import col, from_json
from schemas import event_schema

def transform_records(df):
    # Kafka value is bytes → cast to string
    parsed = df.selectExpr("CAST(value AS STRING) as json_str")

    # Apply schema to JSON
    structured = parsed.select(from_json(col("json_str"), event_schema).alias("data")).select("data.*")

    # Example transform: filter out invalid or missing fields
    clean = structured.filter(col("user_id").isNotNull())
    return clean

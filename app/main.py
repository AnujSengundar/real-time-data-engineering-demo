"""
ETL demo with Kafka + PySpark
"""
import os
from extract import read_kafka_stream, launch_spark
from transform import transform_records
from load import write_to_parquet
from logger_config import get_logger

logger = get_logger(__name__)

if __name__ == "__main__":
    SPARK_APP_NAME = os.getenv("SPARK_APP_NAME", "etl-kafka-demo")
    SOURCE_TOPIC = os.getenv("SOURCE_TOPIC", "etl-demo-topic")
    OUTPUT_PATH = os.getenv("OUTPUT_PATH", "./data/processed")

    spark = launch_spark(SPARK_APP_NAME)

    raw_stream = read_kafka_stream(spark, SOURCE_TOPIC)

    # Apply transformation
    transformed = transform_records(raw_stream)

    # Load to parquet (append mode)
    query = write_to_parquet(transformed, OUTPUT_PATH)

    logger.info("Streaming ETL pipeline running...")
    query.awaitTermination()

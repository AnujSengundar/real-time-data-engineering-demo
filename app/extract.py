from pyspark.sql import SparkSession
import os

def launch_spark(app_name: str):
    return SparkSession.builder.appName(app_name).getOrCreate()

def read_kafka_stream(spark, topic: str):
    brokers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    return (
        spark.readStream.format("kafka")
        .option("kafka.bootstrap.servers", brokers)
        .option("subscribe", topic)
        .option("startingOffsets", "latest")
        .load()
    )

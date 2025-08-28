# 📐 ETL Architecture (Kafka + PySpark)

This document describes the internal workflow of the demo ETL pipeline.

---

## 🔹 End-to-End Flow

```mermaid
sequenceDiagram
    participant Producer
    participant Kafka
    participant Spark
    participant Storage

    Producer->>Kafka: Send JSON events
    Kafka->>Spark: Stream of raw messages
    Spark->>Spark: Extract → Parse JSON
    Spark->>Spark: Transform → Schema Validation + Cleaning
    Spark->>Storage: Load → Parquet files (append)
```

---

## 🔹 Components

### **1. Producer**

- Python script simulating clickstream events
- Sends JSON to Kafka topic: `etl-demo-topic`

### **2. Kafka Broker**

- Acts as a buffer for streaming events
- Ensures reliability & decoupling

### **3. PySpark (ETL Core)**

- **Extract**: Reads Kafka messages
- **Transform**:

  - Casts Kafka value (bytes → string → JSON)
  - Enforces schema (`user_id`, `event_type`, `value`, `event_time`)
  - Filters invalid records

- **Load**: Writes output to Parquet with checkpointing

### **4. Storage Layer**

- Local Parquet (default)
- Easily configurable to **AWS S3** by changing Spark configs

## 🔹 Schema Definition

from pyspark.sql.types import StructType, StructField, StringType, IntegerType, TimestampType

event_schema = StructType([
StructField("user_id", StringType(), True),
StructField("event_type", StringType(), True),
StructField("value", IntegerType(), True),
StructField("event_time", TimestampType(), True),
])

## 🔹 Future Enhancements

- Add **multiple Kafka topics** (multi-source ETL)
- Integrate with **Delta Lake** for ACID streaming writes
- Sink to **OLAP databases** like BigQuery / Snowflake
- Deploy to **AWS MSK + EMR**

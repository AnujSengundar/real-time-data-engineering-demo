# 🚀 Real-Time ETL with Kafka & PySpark

This project demonstrates an **ETL (Extract – Transform – Load) pipeline** using **Apache Kafka** for streaming ingestion and **PySpark Structured Streaming** for real-time processing.

It simulates a production-grade setup in a lightweight, reproducible way for learning and portfolio purposes.

---

## 📌 Features

- **Extract**: Consumes JSON events from a Kafka topic.
- **Transform**: Parses raw JSON, enforces schema, and applies filtering/cleaning.
- **Load**: Writes processed data into partitioned **Parquet files** (local or S3-ready).
- **Streaming-first**: Built on **PySpark Structured Streaming** with checkpointing.
- **Portable**: Runs locally with `docker-compose` (Kafka + Zookeeper).

## ⚡ Getting Started

### 1️⃣ Start Kafka locally

docker-compose up -d

### 2️⃣ Produce sample events

python producer/sample_producer.py

### 3️⃣ Run PySpark ETL pipeline

python app/main.py

### 4️⃣ Inspect processed output

ls data/processed/

---

## 📊 Example Output

Sample event produced into Kafka:

{
"user_id": "user_3",
"event_type": "click",
"value": 42,
"event_time": "2025-03-01T12:34:56.789Z"
}

Result after ETL → Stored as parquet (queryable by Spark/SQL/Presto).

---

## 🛠️ Tech Stack

- **Apache Kafka** – streaming ingestion
- **PySpark Structured Streaming** – real-time ETL
- **Parquet** – storage format
- **Docker Compose** – reproducible local infra

---

## 📖 Documentation

See [docs/architecture.md](docs/architecture.md) for detailed pipeline explanation with diagrams.

---

## 🔮 Extensions

This demo can be extended to:

- Load into **AWS S3 + Glue Catalog** for analytics
- Sink to **Snowflake / BigQuery**
- Enrich data using **Redis lookups**
- Deploy with **Kubernetes + Airflow orchestration**

---

## 👨‍💻 Author

Maintained by **Anuj** — Data Engineer & Python Developer
🔗 [LinkedIn](https://linkedin.com) | [GitHub](https://github.com)

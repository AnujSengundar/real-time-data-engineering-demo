from kafka import KafkaProducer
import json, time, random, datetime

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

events = ["click", "view", "purchase"]

while True:
    msg = {
        "user_id": f"user_{random.randint(1,5)}",
        "event_type": random.choice(events),
        "value": random.randint(1, 100),
        "event_time": datetime.datetime.utcnow().isoformat()
    }
    producer.send("etl-demo-topic", msg)
    print("Produced:", msg)
    time.sleep(2)

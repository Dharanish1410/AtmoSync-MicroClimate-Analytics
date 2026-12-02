import json
import random
import time
from datetime import datetime, timezone
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

containers = [
    ("CONT-101", "Frozen Seafood", (-22.0, -18.0), (75.0, 88.0)),
    ("CONT-102", "Fresh Mangoes", (10.0, 14.0), (85.0, 95.0)),
    ("CONT-103", "Pharmaceuticals", (2.0, 8.0), (40.0, 60.0)),
    ("CONT-104", "Dairy Products", (1.0, 5.0), (70.0, 85.0)),
]

print("Starting IoT telemetry producer...")
while True:
    cid, commodity, temp_range, hum_range = random.choice(containers)
    temp_c = round(random.uniform(*temp_range) + random.choice([0.0, 0.0, 0.0, 6.5]), 2)
    humidity = round(random.uniform(*hum_range), 2)
    vibration = round(random.uniform(0.1, 1.8), 2)

    if temp_c > temp_range[1] + 2.0 or vibration > 1.4:
        status = "ALERT"
    else:
        status = "NORMAL"

    payload = {
        "TIMESTAMP": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        "CONTAINER_ID": cid,
        "COMMODITY": commodity,
        "TEMPERATURE_C": temp_c,
        "HUMIDITY_PERCENT": humidity,
        "VIBRATION_G": vibration,
        "STATUS": status,
    }

    producer.send("iot_telemetry", value=payload)
    producer.flush()
    print("Sent:", payload["CONTAINER_ID"], payload["STATUS"], payload["TEMPERATURE_C"])
    time.sleep(3)

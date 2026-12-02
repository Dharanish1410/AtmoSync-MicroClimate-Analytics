import json
from kafka import KafkaConsumer
import snowflake.connector

consumer = KafkaConsumer(
    'iot_telemetry',
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='latest',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

conn = snowflake.connector.connect(
    user='dharanish2710@gmail.com',
    password='AtmosyncData2026',
    account='RBRKDHW-TK78260',
    warehouse='SNOWFLAKE_LEARNING_WH',
    database='SNOWFLAKE_LEARNING_DB',
    schema='PUBLIC'
)
cursor = conn.cursor()

print("Listening to Kafka and streaming to Snowflake...")
for message in consumer:
    data = message.value
    cursor.execute("""
        INSERT INTO RAW_IOT_TELEMETRY
        (TIMESTAMP, CONTAINER_ID, COMMODITY, TEMPERATURE_C, HUMIDITY_PERCENT, VIBRATION_G, STATUS)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        data["TIMESTAMP"],
        data["CONTAINER_ID"],
        data["COMMODITY"],
        data["TEMPERATURE_C"],
        data["HUMIDITY_PERCENT"],
        data["VIBRATION_G"],
        data["STATUS"]
    ))
    print("Inserted into Snowflake:", data["CONTAINER_ID"], data["STATUS"])

import json
from kafka import KafkaConsumer
from google.cloud import bigquery

PROJECT_ID = "project-10fcf199-f69f-4713-87c"
TABLE_ID = f"{PROJECT_ID}.raw.raw_iot_telemetry"
BATCH_SIZE = 5

consumer = KafkaConsumer(
    "iot_telemetry",
    bootstrap_servers=["localhost:9092"],
    auto_offset_reset="latest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
)

client = bigquery.Client(project=PROJECT_ID)

schema = [
    bigquery.SchemaField("TIMESTAMP", "TIMESTAMP"),
    bigquery.SchemaField("CONTAINER_ID", "STRING"),
    bigquery.SchemaField("COMMODITY", "STRING"),
    bigquery.SchemaField("TEMPERATURE_C", "FLOAT"),
    bigquery.SchemaField("HUMIDITY_PERCENT", "FLOAT"),
    bigquery.SchemaField("VIBRATION_G", "FLOAT"),
    bigquery.SchemaField("STATUS", "STRING"),
]

job_config = bigquery.LoadJobConfig(
    schema=schema,
    write_disposition=bigquery.WriteDisposition.WRITE_APPEND,
    source_format=bigquery.SourceFormat.NEWLINE_DELIMITED_JSON,
)

batch = []
print(f"Listening to Kafka and batch-loading to BigQuery ({TABLE_ID})...")

for message in consumer:
    data = message.value
    batch.append(data)
    print(f"Buffered ({len(batch)}/{BATCH_SIZE}):", data["CONTAINER_ID"], data["STATUS"])

    if len(batch) >= BATCH_SIZE:
        load_job = client.load_table_from_json(batch, TABLE_ID, job_config=job_config)
        load_job.result()  # Wait for job to complete
        print(f"Loaded {len(batch)} rows into BigQuery -> {TABLE_ID}")
        batch.clear()
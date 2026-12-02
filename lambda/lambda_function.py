import json
import urllib.parse
from datetime import datetime, timezone
import boto3

s3 = boto3.client("s3")


def lambda_handler(event, context):
    processed = []

    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        raw_key = record["s3"]["object"]["key"]
        key = urllib.parse.unquote_plus(raw_key)
        size = record["s3"]["object"].get("size", 0)
        event_time = record.get("eventTime", datetime.now(timezone.utc).isoformat())

        if key.startswith("logs/"):
            continue

        filename = key.split("/")[-1]
        audit_report = {
            "source_bucket": bucket,
            "source_key": key,
            "filename": filename,
            "size_bytes": size,
            "event_time": event_time,
            "processed_at": datetime.now(timezone.utc).isoformat(),
        }

        log_key = f"logs/{filename}.audit.json"
        s3.put_object(
            Bucket=bucket,
            Key=log_key,
            Body=json.dumps(audit_report, indent=2).encode("utf-8"),
            ContentType="application/json",
        )

        print("AUDIT_CREATED:", json.dumps(audit_report))
        processed.append(log_key)

    return {
        "statusCode": 200,
        "processed_files": processed,
    }
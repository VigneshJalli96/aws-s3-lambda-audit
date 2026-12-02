# AWS S3-to-Lambda Serverless Upload Audit Logger

An event-driven serverless automation workflow built on AWS (`us-east-1`) that automatically inspects new file uploads in Amazon S3 and generates structured JSON audit reports without running any always-on servers.

---

## What It Does
1. **Detects Uploads Automatically:** Whenever a new object is uploaded under the `uploads/` prefix in an Amazon S3 bucket, an S3 Event Notification triggers the `s3-upload-audit-logger` Lambda function.
2. **Extracts File Metadata:** The Python 3.15 Lambda handler parses the S3 event payload, decodes the object key, and captures the source bucket, source key, filename, object size in bytes, upload event timestamp, and processing timestamp (UTC).
3. **Writes Structured Audit Logs:** Lambda writes a formatted `<filename>.audit.json` report into the `logs/` prefix of the same bucket and logs an `AUDIT_CREATED` summary to Amazon CloudWatch Logs for observability.

---

## Architecture Flow

```text
S3 Bucket (uploads/<file>)
        │
        ▼  [S3 Event Notification: s3:ObjectCreated:* on prefix uploads/]
AWS Lambda (s3-upload-audit-logger | Python 3.15 | 128 MB | 10s timeout)
        │
        ├──► S3 Bucket (logs/<file>.audit.json)
        └──► Amazon CloudWatch Logs (/aws/lambda/s3-upload-audit-logger)

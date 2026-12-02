# AWS S3 to Lambda Upload Audit Workflow

Event-driven serverless audit logger built in `us-east-1` using Python 3.15.

## Architecture
- **S3 (`uploads/` prefix)** triggers an object-created event notification.
- **AWS Lambda (`s3-upload-audit-logger`)** runs on Python 3.15 (`128 MB` memory, `10s` timeout) with least-privilege `s3:GetObject` and `s3:PutObject` permissions scoped to the target bucket.
- **S3 (`logs/` prefix)** stores `<filename>.audit.json` metadata reports, with invocations tracked in CloudWatch Logs.

## Cost Guardrails
- Zero-spend / low-threshold billing budget alert configured.
- Short timeout (`10s`) and low memory (`128 MB`) to prevent runaway execution.
- Clean up test objects/resources when not actively testing.
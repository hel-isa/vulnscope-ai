# Security Vulnerability Assistant MVP

Stack
- Python + FastAPI
- MongoDB (raw findings)
- PostgreSQL (normalized data)
- AWS ECS Fargate deployment
- EventBridge Scheduler for ingestion jobs

Tools Integrated
- Sonatype IQ
- Coverity on Polaris
- GitHub Advanced Security

Run locally
1. podman compose up
2. uvicorn api.main:app --reload

This MVP demonstrates querying security tools and answering natural-language questions about vulnerabilities.

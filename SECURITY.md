# Security Policy

## Reporting a vulnerability

If you find a security issue in this project, please **do not open a public issue**. Instead, email **narayan.samal@sigmoidanalytics.com** with a description of the problem and steps to reproduce. You can expect an acknowledgement within a few days.

## Secrets and credentials

This project connects to Azure Data Lake Storage Gen2, so credential handling matters:

- **Never commit** `.env` files, Azure connection strings, or storage account keys. `.env` is gitignored.
- `logistics-ingestion/kubernetes/secret.yaml` in this repository contains a **placeholder** value only. Replace it with the base64 encoding of your own connection string locally — never commit the real one.
- If a credential is ever accidentally committed, treat it as compromised: **rotate the storage account key in the Azure portal immediately**, then remove it from git history.

## Scope

Reports are welcome for:

- Credential exposure or insecure secret handling in the ingestion app, Dockerfile, or Kubernetes manifests
- Injection or path-traversal issues in the upload logic (`app/upload_to_adls.py`, `app/utils.py`)
- Dependency vulnerabilities (`azure-storage-blob`, `python-dotenv`)

The sample CSV data is synthetic and contains no real business or personal data.

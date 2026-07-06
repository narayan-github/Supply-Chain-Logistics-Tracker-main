# Contributing to Supply Chain Logistics Tracker

Thanks for your interest in contributing! This project has two main areas, and contributions are welcome in both:

1. **Ingestion app** (`logistics-ingestion/`) — Python, Docker, Kubernetes
2. **Databricks notebooks** (`supply_chain_bronze/silver/gold.ipynb`) — PySpark / Delta Lake medallion pipeline

## Getting set up

1. Fork and clone the repository.
2. For the ingestion app:
   ```bash
   cd logistics-ingestion
   pip install -r requirements.txt
   ```
   Create a `.env` file with your own `ADLS_CONNECTION_STRING` (never commit it — `.env` is gitignored).
3. For the notebooks: import them into a Databricks workspace with Unity Catalog enabled.

## How to contribute

- **Bugs / ideas** — open an issue first using the templates, so we can discuss before you invest time.
- **Pull requests** — branch from `main`, keep changes focused, and fill in the PR template.

## Guidelines

- **Never commit credentials.** No connection strings, account keys, or tokens — not in code, notebooks, Kubernetes manifests, or commit history. Use environment variables and placeholder values (see `kubernetes/secret.yaml`).
- **Python style**: follow PEP 8; keep the existing pattern of small, single-purpose functions (`config.py` for env handling, `utils.py` for blob helpers).
- **Notebooks**: respect the medallion boundaries — no business logic in Bronze, cleansing/conformance only in Silver, aggregations in Gold. Clear notebook cell outputs before committing.
- **Data**: sample CSVs in `logistics-ingestion/data/` are synthetic. Don't add real operational data.
- **Kubernetes/Docker changes**: verify manifests with `kubectl apply --dry-run=client` and that the image builds.

## Commit messages

Use short, imperative messages: `Add retry logic to blob upload`, `Fix shipment delay calculation in Silver`.

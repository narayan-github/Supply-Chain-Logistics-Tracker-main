# Supply Chain Logistics Tracker

An end-to-end Azure data engineering project that ingests supply chain logistics data (shipments, routes, warehouses) into Azure Data Lake Storage Gen2 and transforms it through a **medallion (Bronze → Silver → Gold) lakehouse architecture** on Databricks, producing business-ready datasets for reporting and BI.

## Architecture

```
CSV files ──► Ingestion app (Python, Docker, Kubernetes) ──► ADLS Gen2 (raw/)
                                                                  │
                                                                  ▼
                              Databricks:  🥉 Bronze ──► 🥈 Silver ──► 🥇 Gold
                              (raw Delta)     (cleansed,      (business
                                              conformed,       aggregates
                                              quarantined)     for BI)
```

## Components

### 1. Ingestion app — `logistics-ingestion/`

A containerized Python application that uploads the source CSVs to the Bronze container in ADLS Gen2.

| File | Purpose |
|---|---|
| `app/upload_to_adls.py` | Entry point — uploads `warehouses.csv`, `routes.csv`, `shipments.csv` to `raw/` |
| `app/config.py` | Reads `ADLS_CONNECTION_STRING`, `ADLS_CONTAINER_NAME`, `DATA_FOLDER` from environment |
| `app/utils.py` | Blob client creation, blob path generation, upload with error handling |
| `Dockerfile` | Python 3.9-slim image running the ingestion script |
| `kubernetes/` | `deployment.yaml`, `configmap.yaml`, `secret.yaml` for cluster deployment |
| `data/` | Sample CSVs: ~100k shipments with routes and warehouse metadata |

### 2. Databricks notebooks (medallion layers)

| Notebook | Layer | What it does |
|---|---|---|
| `supply_chain_bronze.ipynb` | 🥉 Bronze | Lands raw CSVs from Unity Catalog Volume as Delta tables with ingestion metadata only — no business logic |
| `supply_chain_silver.ipynb` | 🥈 Silver | Cleanses and conforms Bronze tables: correct data types, derived columns, referential integrity, quarantine of bad records |
| `supply_chain_gold.ipynb` | 🥇 Gold | Produces business-level aggregated datasets ready for reporting, BI tools, and operational analytics |

## Datasets

- **shipments.csv** — shipment ID, route, origin/destination warehouses, scheduled vs. actual departure/arrival, quantity, product category, status, priority, cost, carrier, delay days, damage flag
- **routes.csv** — route ID, endpoints, transport mode, distance, transit days, cost per unit, carrier, CO₂ per unit
- **warehouses.csv** — warehouse ID, name, type, region/country/city, capacity, utilisation, operating cost, coordinates

## Getting started

### Run the ingestion app locally

```bash
cd logistics-ingestion
pip install -r requirements.txt

# Create a .env file with your own values:
# ADLS_CONNECTION_STRING=<your ADLS Gen2 connection string>
# ADLS_CONTAINER_NAME=bronze
# DATA_FOLDER=./data

python app/upload_to_adls.py
```

### Run with Docker

```bash
cd logistics-ingestion
docker build -t logistics-ingestion .
docker run --env-file .env logistics-ingestion
```

### Deploy to Kubernetes

```bash
cd logistics-ingestion/kubernetes
# Edit secret.yaml — set connection-string to the base64 of YOUR connection string
kubectl apply -f secret.yaml -f configmap.yaml -f deployment.yaml
```

### Run the notebooks

Import the three `.ipynb` files into a Databricks workspace with Unity Catalog enabled and run them in order: Bronze → Silver → Gold.

## Tech stack

Python 3 · Azure Data Lake Storage Gen2 · Databricks (PySpark, Delta Lake, Unity Catalog) · Docker · Kubernetes

## License

GPL-3.0 — see [LICENSE](LICENSE).

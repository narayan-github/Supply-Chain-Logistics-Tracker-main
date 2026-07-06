## What does this PR do?

Brief description of the change.

## Component

- [ ] Ingestion app (`logistics-ingestion/`)
- [ ] Docker / Kubernetes
- [ ] Bronze notebook
- [ ] Silver notebook
- [ ] Gold notebook
- [ ] Documentation

## Related issue

Closes #

## Checklist

- [ ] No credentials, connection strings, or account keys anywhere in the diff
- [ ] Notebook cell outputs cleared before committing
- [ ] Medallion boundaries respected (no business logic in Bronze; aggregations only in Gold)
- [ ] Docker image builds / manifests pass `kubectl apply --dry-run=client` (if changed)
- [ ] Tested locally (describe how below)

## How was this tested?

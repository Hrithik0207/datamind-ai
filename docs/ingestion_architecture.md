# DataMind AI — Ingestion Architecture

## Objective
Build a reusable, configuration-driven ingestion framework using Databricks and PySpark.

## Technology Stack
- Databricks Free Edition
- Unity Catalog
- Managed Volumes
- PySpark
- Delta Lake
- Lakeflow Jobs
- GitHub Codespaces

## Architecture
Source Files → Landing Volume → Bronze Delta Tables → Data Quality Gate → Silver → Gold

## Implementation
- JSON-based metadata-driven ingestion
- Reusable PySpark ingestion function
- Record-level ingestion metadata
- Persistent audit logging
- Exception handling
- Lakeflow Jobs orchestration
- Count reconciliation
- Bidirectional key reconciliation
- SHA-256 hash-based reconciliation

## Dataset Inventory
Eight synthetic datasets containing 670,150 records and documents.

## Current Limitations
- Initial full-load ingestion using overwrite
- Manual source file transfer
- Incremental loading and CDC pending
- Automated selective retry pending
- Validation assumes immutable source files during execution

## Upcoming Development
Schema enforcement, incremental processing, Silver-layer transformations and business-level data quality rules.
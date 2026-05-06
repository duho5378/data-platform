# Data Platform Architecture

## Overview
This document describes the architecture of the data platform.

## Components

### Services
- **Ingestion API**: Receives and processes incoming data
- **Query API**: Provides endpoints for querying processed data
- **Worker**: Background processing service

### Storage
- **PostgreSQL**: Primary relational database
- **ClickHouse**: Columnar analytics database

### Pipelines
- **DAGs**: Airflow directed acyclic graphs for orchestration
- **dbt**: Data transformation models
- **Scripts**: Extraction, loading, and transformation scripts

### Libraries
- **Connectors**: Database and API connection utilities
- **Utils**: Common utility functions
- **Logging**: Centralized logging configuration

## Data Flow
1. Data ingestion through Ingestion API
2. Transformation via dbt models and ETL scripts
3. Storage in PostgreSQL and ClickHouse
4. Query access through Query API

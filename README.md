# Data Platform

A comprehensive data platform for ingestion, transformation, and serving of analytics data.

## Features

- 🚀 **Fast API Services**: Ingestion and Query APIs built with FastAPI
- 📊 **Multiple Storage**: PostgreSQL for relational data, ClickHouse for analytics
- 🔄 **ETL Pipelines**: Airflow DAGs and dbt for data transformation
- 📦 **Modular Libraries**: Reusable connectors, utils, and logging
- 🐳 **Containerized**: Docker and Docker Compose for easy deployment
- ✅ **Testing**: Unit and integration tests included

## Project Structure

```
data-platform/
├── services/           # Microservices (Ingestion API, Query API, Worker)
├── pipelines/          # ETL orchestration (Airflow DAGs, dbt models)
├── storage/            # Database schemas and migrations
├── libs/               # Shared libraries and utilities
├── infra/              # Infrastructure as Code (Docker, K8s, Terraform)
├── configs/            # Configuration files
├── tests/              # Test suites
├── docs/               # Documentation
└── root files          # .env, Makefile, requirements.txt, README.md
```

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Python 3.11+

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd data-platform
   ```

2. **Setup environment**
   ```bash
   cp .env.example .env
   ```

3. **Start services**
   ```bash
   make up
   ```

4. **Install dependencies**
   ```bash
   make install
   ```

5. **Access APIs**
   - Ingestion API: http://localhost:8000
   - Query API: http://localhost:8001

## Commands

- `make install` - Install dependencies
- `make build` - Build Docker images
- `make up` - Start services
- `make down` - Stop services
- `make logs` - View logs
- `make test` - Run tests
- `make clean` - Clean temporary files

## Documentation

- [Architecture](docs/architecture.md)
- [Quick Start](docs/quickstart.md)
- [API Reference](docs/api.md)

## Development

### Running Tests
```bash
make test
```

### Code Quality
```bash
black .
flake8 .
isort .
mypy .
```

## Contributing

Please follow the guidelines in the documentation and ensure tests pass before submitting PRs.

## License

MIT

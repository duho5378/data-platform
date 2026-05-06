# Quick Start Guide

## Prerequisites
- Docker and Docker Compose
- Python 3.11+
- PostgreSQL client (optional)

## Getting Started

### 1. Clone the Repository
```bash
git clone <repository-url>
cd data-platform
```

### 2. Setup Environment
```bash
cp .env.example .env
```

### 3. Start Services with Docker Compose
```bash
cd infra
docker-compose up -d
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Access APIs
- Ingestion API: http://localhost:8000
- Query API: http://localhost:8001

## Common Tasks

### Running Tests
```bash
make test
```

### Building Docker Images
```bash
make build
```

### View Logs
```bash
docker-compose logs -f
```

# API Documentation

## Ingestion API

### Base URL
`http://localhost:8000`

### Endpoints

#### Health Check
- **GET** `/health`
- Response: `{"status": "ok"}`

### Query API

#### Base URL
`http://localhost:8001`

#### Endpoints

#### Health Check
- **GET** `/health`
- Response: `{"status": "ok"}`

## Authentication
(To be implemented)

## Rate Limiting
(To be implemented)

## Error Handling
All endpoints return standard HTTP status codes.

- `200`: Success
- `400`: Bad Request
- `401`: Unauthorized
- `404`: Not Found
- `500`: Internal Server Error

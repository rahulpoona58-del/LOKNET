# LOKNET Production Operations Guide

This guide details how to boot, configure, and maintain the LOKNET Unified City Operating System in a production context.

## Startup

The entire platform is containerized and orchestrates databases, message brokers, python microservices, and frontend web applications. To start the platform, run:

```bash
docker compose up -d
```

This single command pulls/builds the images and starts all services in the background.

## Ports Mapping Directory

| Service Name           | Local Port | Endpoint Path           | Description                           |
| ---------------------- | ---------- | ----------------------- | ------------------------------------- |
| `api-gateway`          | `8000`     | `http://localhost:8000` | Core entry gateway & GraphQL endpoint |
| `auth-service`         | `8001`     | `http://localhost:8001` | Session & RBAC validations            |
| `gis-service`          | `8002`     | `http://localhost:8002` | Geofencing & Spatial queries          |
| `digital-twin-service` | `8003`     | `http://localhost:8003` | Node WebSocket simulation stream      |
| `ai-service`           | `4000`     | `http://localhost:4000` | RAG & Prompt orchestration hub        |
| `project-service`      | `8006`     | `http://localhost:8006` | Procurement & scheme registries       |
| `citizen-web`          | `3000`     | `http://localhost:3000` | Public citizen Portal                 |
| `admin-web`            | `3001`     | `http://localhost:3001` | Staff control dashboard               |
| `developer-portal`     | `3002`     | `http://localhost:3002` | API catalog & explorer                |

## Health Checks Verification

Liveness and readiness health checks are active on all microservices:

- API Gateway: `GET http://localhost:8000/health`
- Auth Service: `GET http://localhost:8001/health`
- GIS Service: `GET http://localhost:8002/health`
- Digital Twin: `GET http://localhost:8003/health`
- AI Service: `GET http://localhost:4000/health`
- Project Service: `GET http://localhost:8006/health`

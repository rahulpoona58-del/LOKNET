# Docker Infrastructure & Container Orchestration - LOKNET

## Enterprise Production Container Layout & Service Mapping

---

## 1. Executive Summary

LOKNET operates as a containerized microservice platform managed via Docker Compose in local development environments and targetable for Kubernetes (EKS/GKE) in production. This document specifies the Dockerfile blueprints, development/production docker-compose grids, network segmentations, volume boundaries, and health check parameters.

---

## 2. Dockerfile Blueprints (By Core Tier)

### A. Next.js 15 Web Applications (citizen-web, admin-web, developer-portal)

Uses a multi-stage compilation layout to minimize final container sizing to under 120MB:

```dockerfile
# Stage 1: Dependency Resolution
FROM node:20-alpine AS base
RUN apk add --no-cache libc6-compat
WORKDIR /app
RUN npm install -g pnpm

# Stage 2: Compilation Builder
FROM base AS builder
COPY . .
RUN pnpm install --frozen-lockfile
RUN pnpm run build --filter=citizen-web

# Stage 3: Runner execution
FROM node:20-alpine AS runner
WORKDIR /app
ENV NODE_ENV=production
RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs
COPY --from=builder /app/apps/citizen-web/public ./public
COPY --from=builder /app/apps/citizen-web/.next/standalone ./
COPY --from=builder /app/apps/citizen-web/.next/static ./.next/static
USER nextjs
EXPOSE 3000
CMD ["node", "server.js"]
```

### B. Python FastAPI Services (api-gateway, auth-service, gis-service)

Optimized Python runner utilizing alpine boundaries and non-root execution:

```dockerfile
# Stage 1: Build virtual environment
FROM python:3.11-slim AS builder
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
RUN apt-get update && apt-get install -y --no-install-recommends build-essential gcc
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Stage 2: Production Execution
FROM python:3.11-slim AS runner
WORKDIR /app
RUN adduser --disabled-password --gecos "" appuser
COPY --from=builder /root/.local /home/appuser/.local
COPY . .
ENV PATH=/home/appuser/.local/bin:$PATH
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### C. Node.js WebSocket Twin Service (digital-twin-service)

```dockerfile
FROM node:20-alpine AS builder
WORKDIR /app
RUN npm install -g pnpm
COPY package.json tsconfig.json ./
COPY src/ ./src
RUN pnpm install && pnpm run build

FROM node:20-alpine AS runner
WORKDIR /app
ENV NODE_ENV=production
RUN adduser -D appuser
COPY package.json ./
RUN npm install -g pnpm && pnpm install --prod
COPY --from=builder /app/dist ./dist
USER appuser
EXPOSE 8080
CMD ["node", "dist/index.js"]
```

---

## 3. Local Development Environment (`docker-compose.yml`)

Maps out the local database, queue, cache, and messaging infrastructure:

```yaml
version: "3.8"

networks:
  loknet-internal:
    driver: bridge
  loknet-external:
    driver: bridge

volumes:
  postgres_data:
  redis_data:
  mongo_data:
  es_data:
  minio_data:
  prometheus_data:
  grafana_data:

services:
  # Database: PostGIS + TimescaleDB
  postgres:
    image: timescale/timescaledb-postgis:latest-pg15
    container_name: loknet-postgres
    environment:
      POSTGRES_USER: loknet_root
      POSTGRES_PASSWORD: root_secure_pass
      POSTGRES_DB: loknet_core
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./database/postgres:/docker-entrypoint-initdb.d
    networks:
      - loknet-internal
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U loknet_root -d loknet_core"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Cache: Redis session broker
  redis:
    image: redis:7-alpine
    container_name: loknet-redis
    command: redis-server --save 60 1 --loglevel warning
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    networks:
      - loknet-internal
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 3

  # Logs: MongoDB audit log store
  mongodb:
    image: mongo:6
    container_name: loknet-mongodb
    environment:
      MONGO_INITDB_ROOT_USERNAME: mongo_admin
      MONGO_INITDB_ROOT_PASSWORD: mongo_secure_pass
    ports:
      - "27017:27017"
    volumes:
      - mongo_data:/data/db
    networks:
      - loknet-internal
    healthcheck:
      test: echo 'db.runCommand("ping").ok' | mongosh localhost:27017/test --quiet

  # Search: Elasticsearch Indexing
  elasticsearch:
    image: docker.elastic.co/elasticsearch/elasticsearch:8.11.1
    container_name: loknet-elasticsearch
    environment:
      - discovery.type=single-node
      - xpack.security.enabled=false
      - "ES_JAVA_OPTS=-Xms512m -Xmx512m"
    ports:
      - "9200:9200"
    volumes:
      - es_data:/usr/share/elasticsearch/data
    networks:
      - loknet-internal

  # Message queue: Kafka + Zookeeper
  zookeeper:
    image: confluentinc/cp-zookeeper:7.4.0
    container_name: loknet-zookeeper
    environment:
      ZOOKEEPER_CLIENT_PORT: 2181
    networks:
      - loknet-internal

  kafka:
    image: confluentinc/cp-kafka:7.4.0
    container_name: loknet-kafka
    depends_on:
      - zookeeper
    ports:
      - "9092:9092"
    environment:
      KAFKA_BROKER_ID: 1
      KAFKA_ZOOKEEPER_CONNECT: zookeeper:2181
      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://kafka:29092,PLAINTEXT_HOST://localhost:9092
      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: PLAINTEXT:PLAINTEXT,PLAINTEXT_HOST:PLAINTEXT
      KAFKA_INTER_BROKER_LISTENER_NAME: PLAINTEXT
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
    networks:
      - loknet-internal
    healthcheck:
      test: ["CMD-SHELL", "kafka-topics --bootstrap-server localhost:9092 --list"]
      interval: 20s
      timeout: 10s
      retries: 3

  # Object storage: MinIO
  minio:
    image: minio/minio:latest
    container_name: loknet-minio
    command: server /data --console-address ":9001"
    environment:
      MINIO_ROOT_USER: minio_admin
      MINIO_ROOT_PASSWORD: minio_secure_pass
    ports:
      - "9000:9000"
      - "9001:9001"
    volumes:
      - minio_data:/data
    networks:
      - loknet-internal

  # Monitoring: Prometheus
  prometheus:
    image: prom/prometheus:latest
    container_name: loknet-prometheus
    volumes:
      - ./infrastructure/prometheus/prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
    ports:
      - "9090:9090"
    networks:
      - loknet-internal

  # Dashboard: Grafana
  grafana:
    image: grafana/grafana:latest
    container_name: loknet-grafana
    depends_on:
      - prometheus
    ports:
      - "3001:3000"
    volumes:
      - grafana_data:/var/lib/grafana
    networks:
      - loknet-internal

  # Ingress & SSL: Nginx
  nginx:
    image: nginx:alpine
    container_name: loknet-nginx
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./infrastructure/nginx/nginx.conf:/etc/nginx/nginx.conf:ro
    networks:
      - loknet-external
      - loknet-internal

  # Notifications SMTP: Mail Server
  mailserver:
    image: mailserver/docker-mailserver:latest
    container_name: loknet-mailserver
    ports:
      - "25:25"
      - "587:587"
    environment:
      - OVERRIDE_HOSTNAME=mail.loknet.gov.in
    networks:
      - loknet-internal

  # Database Admin UI: Adminer / pgAdmin
  adminer:
    image: adminer:latest
    container_name: loknet-adminer
    ports:
      - "8080:8080"
    networks:
      - loknet-internal
```

---

## 4. Service Explanations & Topology

1. **PostgreSQL/PostGIS/TimescaleDB**: Relational schema hosting. PostGIS enables geometry indices for geofencing, while TimescaleDB partitions IoT sensor readings dynamically by weekly chunks.
2. **Redis**: In-memory key-value cache. Handles JWT blacklisting, temporary rate limit counters, and camera coordinates mappings.
3. **MongoDB**: Structured log storage. Retains raw JSON payload snapshots of database transactions for auditing.
4. **Elasticsearch**: Inverted text index engine. Enables high-speed search across project titles and citizen complaints.
5. **Kafka & Zookeeper**: Distributed event log. Broker managing topics for authorization, notification dispatches, and budget anomaly triggers.
6. **MinIO**: AWS S3 compatible object store. Stores verified citizen photos, official PDFs, and Cesium 3D GLTF building terrain tilesets.
7. **Prometheus & Grafana**: System observability. Scrapes API Gateway latencies and exports telemetry health alerts.
8. **Nginx**: Ingress gateway router. Proxies client traffic ( citizen-web, admin-web, developer-portal) and terminates SSL connections.
9. **Mailserver**: Notification MTA. Forwards email digests to citizens.
10. **Adminer**: Visual DB inspector tool. Used for database migrations auditing.

---

## 5. Startup Sequence & Dependency Graph

LOKNET container clusters must boot sequentially to satisfy data dependencies:

```mermaid
flowchart TD
  Zoo[1. Zookeeper] --> Kafka[2. Kafka Broker]
  Kafka --> DB[3. Postgres / PostGIS]
  DB --> Cache[4. Redis Session Cache]
  Cache --> Gateway[5. API Gateway / Auth Services]
  Gateway --> DigitalTwin[6. Digital Twin Node]
  DigitalTwin --> Nginx[7. Nginx Ingress Router]
  Nginx --> WebApps[8. Next.js Web Portals]
```

- **Boot Ordering**: Ensure Zookeeper and Kafka are fully initialized before microservices scale. FastAPI gate routers depend on Postgres health checks (`pg_isready`) before launching handlers.

---

## 6. Developer Experience CLI Reference

Run these commands from the monorepo root directory:

### Development Workflows

- **Start Local Stack**:
  ```bash
  docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d
  ```
- **Inspect Specific Service Logs**:
  ```bash
  docker compose logs -f api-gateway
  ```
- **Access Container Terminal Shell**:
  ```bash
  docker compose exec api-gateway /bin/sh
  ```

### Verification & Testing

- **Boot Isolated Test Environment**:
  ```bash
  docker compose -f docker-compose.test.yml up --build --exit-code-from test-runner
  ```

### Build & Cleanups

- **Recompile all images without cache**:
  ```bash
  docker compose build --no-cache
  ```
- **Stop stack & remove named volumes**:
  ```bash
  docker compose down -v
  ```

---

## 7. Troubleshooting Guide

### A. Postgres Container is Unhealthy

- **Symptom**: `docker ps` flags postgres as `unhealthy` or connection is refused.
- **Fix**: Check logs via `docker compose logs postgres`. Ensure named volume mounts (`postgres_data`) are writeable by the container's Postgres ID user. Re-initialize by running `docker compose down -v`.

### B. Zookeeper Connection Lost In Kafka

- **Symptom**: Kafka logs show `ConnectionLossException`.
- **Fix**: ZooKeeper port `2181` is not ready yet. Increase restart timeouts inside `docker-compose.yml` or run `docker compose restart kafka`.

---

## 8. Production Deployment Guide

1. **Overlay Networking**: Set up swarm overlays or Kubernetes service meshes to isolate services from target hosts.
2. **Kubernetes Targeting**: Production environments should compile utilizing the Dockerfiles defined in the individual modules and deploy resources directly via Kubernetes Helm charts or Kustomize manifests.
3. **Secret Injection**: Do not pass `.env` files in production. Bind Vault endpoints or AWS secrets parameters directly into K8s pods at startup.

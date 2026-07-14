# LOKNET Environment Variables Registry

This guide catalogs the environment variables used by the microservices and frontends.

## Global Environment Variables

- `JWT_SECRET`: Signing token string used for cryptographic validation.
- `JWT_ALGORITHM`: Crypto hashing protocol (Default: `HS256`).
- `REDIS_URL`: Endpoint of the cache and session store (Default: `redis://redis:6379/0`).

## Database Connections

- `DATABASE_URL`: Connection string connecting FastAPI services to PostGIS DB (Default: `postgresql://loknet_admin:loknet_secure_pass@postgres:5432/loknet_db`).

## API Gateway Routers

- `AUTH_SERVICE_URL`: Internally exposed service route (Default: `http://auth-service:8001`).
- `GIS_SERVICE_URL`: Internally exposed service route (Default: `http://gis-service:8002`).
- `USER_SERVICE_URL`: Internally exposed service route (Default: `http://project-service:8006`).
- `TWIN_SERVICE_WS_URL`: Internally exposed websocket route (Default: `ws://digital-twin-service:8003`).

## Frontend Variables

- `NEXT_PUBLIC_API_URL`: Path next.js client uses to talk to the gateway (Default: `http://localhost:8000`).

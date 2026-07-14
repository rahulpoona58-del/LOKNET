# Software Requirements Specification (SRS) - LOKNET
## IEEE 830 Standard Technical Specification

```mermaid
graph TD
  %% Clients Tier
  subgraph Clients [Client Application Tier]
    CW[Citizen Portal - Next.js 15]
    AW[Admin Portal - Next.js 15]
    DP[Developer Portal - Next.js 15]
    MB[Mobile App - Expo / RN]
  end

  %% Gateway Tier
  subgraph Gateway [API Gateway & Routing Tier]
    AG[FastAPI API Gateway]
    JWT[JWT Authenticator]
    RL[Redis Rate Limiter]
    CB[Circuit Breaker]
  end

  %% Microservices
  subgraph Services [Microservices Application Tier]
    AS[Auth Service - FastAPI]
    GS[GIS Service - FastAPI]
    TS[Digital Twin WS Service - Node.js]
    PS[Project Service - Spring Boot]
    NS[Notification Service - FastAPI]
    ANS[Analytics Service - Spring Boot]
  end

  %% Event Streaming & Ingestion
  subgraph Streaming [Event Messaging & Telemetry Tier]
    KF[Apache Kafka Event Broker]
    MQ[MQTT Mosquitto Broker]
  end

  %% Databases
  subgraph Databases [Polyglot Storage Tier]
    PG[(PostgreSQL + PostGIS)]
    TC[(TimescaleDB time-series)]
    RD[(Redis Session Cache)]
    MG[(MongoDB Log store)]
  end

  %% External Integrations
  subgraph External [External API Integrations]
    MBX[Mapbox Tiles API]
    CES[Cesium Ion 3D Assets]
    OATH[OAuth Identity Providers]
    SENS[IoT Sensor Networks]
  end

  %% Connections
  CW & AW & DP & MB ==>|HTTPS / GraphQL / WS| AG
  AG --> JWT & RL & CB
  AG -->|REST Proxy| AS
  AG -->|GeoJSON REST| GS
  AG -->|WebSocket Sync| TS
  AG -->|gRPC / REST| PS & NS & ANS

  %% Telemetry stream connections
  SENS ==>|Telemetry feeds| MQ
  MQ ==>|Bridge forwarding| KF
  KF ==>|Event streams| TS & ANS

  %% Services to database queries
  AS & GS & PS & NS ==>|SQL / Spatial SQL| PG
  ANS & TS ==>|Time-series writes| TC
  JWT & RL & TS ==>|Key-value caches| RD
  AG ==>|Audit log writes| MG

  %% External mappings
  GS -.->|Layers request| MBX
  TS -.->|3D Tiles request| CES
  AS -.->|Callback redirect| OATH
```

---

## 1. Introduction
This document serves as the official Software Requirements Specification (SRS) for LOKNET, the Citizen Intelligence & Smart City Operating System. It defines the technical guidelines, functional components, interfaces, database schemes, security rules, and performance attributes governing the entire LOKNET monorepo workspace.

## 2. Purpose
The purpose of this SRS is to establish a clear, binding technical contract for the engineering teams implementing the LOKNET platform. It ensures that the modular microservices, design system tokens, database structures, and portals operate cohesively and scale safely.

## 3. Scope
This specification governs:
- **Applications**: Citizen, Admin, and Developer Web Portals (Next.js 15), and Expo mobile app.
- **Services**: API Gateway, Auth, GIS, Digital Twin, and core microservice stubs.
- **Databases**: PostgreSQL (with PostGIS and TimescaleDB extensions) and Redis cache.
- **Observability**: Prometheus metrics, OpenTelemetry, and audit logging.

## 4. Definitions
- **Geofence**: A virtual geographic boundary defined by a polygon in a GIS system.
- **Hypertable**: A TimescaleDB abstraction that automatically partitions time-series tables into chunks.
- **Accountability Pipeline**: The objective alignment of announcements, budgets, timelines, and verified evidence.

## 5. Acronyms
- **SRS**: Software Requirements Specification
- **JWT**: JSON Web Token
- **RBAC**: Role-Based Access Control
- **ABAC**: Attribute-Based Access Control
- **LOD**: Level of Detail
- **MTTR**: Mean Time to Repair

## 6. References
- IEEE Std 830-1998, IEEE Recommended Practice for Software Requirements Specifications.
- LOKNET Product Requirements Document (PRD).

## 7. Overall Description
LOKNET is structured as a cloud-native, microservices-based monorepo. It aggregates geospatial, time-series, and relational data to serve high-performance web and mobile clients.

## 8. Product Perspective
LOKNET interfaces with external identity systems (OAuth), MQTT sensor networks, Kafka event brokers, Mapbox maps, and Cesium 3D asset tilesets. It runs containerized in Kubernetes clusters.

## 9. Product Functions
- OAuth and JWT session management.
- PostGIS spatial search and polygon geofence mapping.
- 3D Digital Twin rendering with live telemetry.
- Step-by-step evidence pipeline alignment (Official Announcement → Budget → Timeline → Evidence → AI Summary).

## 10. User Classes
- **Citizen**: Submits issues, views map layers, and reviews project accountability pipelines.
- **Government Department**: Uploads completion evidence and resolves reported tickets.
- **Administrator**: Modifies security policies, reviews audit logs, and monitors service health.
- **NGO**: Tracks regional metrics and exports anonymized public datasets.

## 11. Operating Environment
- **Server**: Linux (Ubuntu 22.04 LTS), Docker, Kubernetes, Node.js v18+, Python 3.11+, Java 17+.
- **Client**: Modern web browsers (Chrome, Safari, Firefox), and mobile OS (iOS 15+, Android 10+).

## 12. Design Constraints
- All backend services must implement stateless REST or GraphQL routes.
- The visual presentation must adhere to the shared Material 3 + Apple Glassmorphic theme.

## 13. User Documentation
Technical user guides, Swagger UI documentation, and developer API references will be hosted on the Developer Portal.

## 14. Assumptions
- Stable network connections exist in deploying cities.
- Government databases will supply basic financial details via secure API hooks.

## 15. Functional Requirements
- **FR-AUTH-01**: The system must authenticate users using Google or GitHub OAuth.
- **FR-GIS-01**: The system must verify if coordinates fall within active geofences on issue creation.
- **FR-TWIN-01**: The system must broadcast real-time telemetry updates to connected 3D clients over WebSockets.

## 16. Non-Functional Requirements
- **Security**: Access tokens must be signed with SHA-256 and expire in 15 minutes.
- **Uptime**: Critical endpoints must achieve 99.999% availability.

## 17. External Interfaces
- **User Interface**: HTML5, CSS3, Tailwind, Framer Motion.
- **Software Interfaces**: PostgreSQL, PostGIS, TimescaleDB, Redis, Confluent Kafka.

## 18. UI Requirements
- Adherence to the dark-first Glassmorphic design tokens defined in `@loknet/config`.
- Fully responsive layout layouts supporting visual density switches.

## 19. Backend Requirements
- High-performance FastAPI routers (python) and Spring Boot services (Java).

## 20. API Requirements
- Federated GraphQL endpoints and OpenAPI 3.0 REST routes authenticated via JWT.

## 21. Database Requirements
- PostgreSQL 16 with PostGIS and TimescaleDB extensions enabled. B-Tree and GIST spatial indexing.

## 22. GIS Requirements
- Radius-based spatial lookups returning standard GeoJSON feature collections.

## 23. Digital Twin Requirements
- CesiumJS viewport synchronization with Mapbox, supporting Level of Detail (LOD) toggles.

## 24. AI Requirements
- Automated image recognition (YOLO) and RAG-based budget assistants.

## 25. IoT Requirements
- MQTT ingestion brokers routing sensor streams into TimescaleDB hypertables.

## 26. Security Requirements
- Role-Based and Attribute-Based Access Control policies enforced at the API gateway layer.

## 27. Authentication
- Session tokens mapped as HttpOnly secure cookies.

## 28. Authorization
- Route checking middleware validating user role scopes.

## 29. Audit Logging
- Immutable database triggers saving old/new states in JSONB log tables.

## 30. Monitoring
- Prometheus counters and latency histograms exposed on `/metrics`.

## 31. Analytics
- Kafka event pipelines aggregating time-series traffic feeds.

## 32. Notification System
- Real-time WebSocket alerts triggered by geofence hazards or ticket status changes.

## 33. Search System
- High-speed indexed global search queries over public projects and announcements.

## 34. Performance
- Maximum API response times of 100ms for 95% of queries under concurrent load.

## 35. Scalability
- Stateless container pods configured to auto-scale based on CPU/Memory thresholds.

## 36. Disaster Recovery
- Recovery Point Objective (RPO) < 1 hour, Recovery Time Objective (RTO) < 4 hours.

## 37. Backup Strategy
- Automated hourly snapshots of relational databases stored in write-once-read-many (WORM) clouds.

## 38. Compliance
- Adheres to local data protection laws (India's Digital Personal Data Protection Act).

## 39. Accessibility
- WCAG 2.2 AAA compliant, featuring high-contrast themes and full keyboard layout traps.

## 40. Localization
- Runtime localization switcher supporting English (EN) and Hindi (HI).

## 41. Future Enhancements
- Automated drone imagery verification mapping, and national aggregation views.

---

## Measurable Quality Attributes

### Availability
- Main gateways and user-facing dashboards must target 99.999% uptime, representing less than 5.26 minutes of unplanned downtime per year.

### Reliability
- Mean Time Between Failures (MTBF) must exceed 5,000 hours of continuous operations. Mean Time to Repair (MTTR) must remain under 15 minutes.

### Maintainability
- The codebase must maintain >80% test coverage. Code formatting must pass Prettier and ESLint rules automatically on Git commits.

### Scalability
- The system must support scaling from a single local cluster (small city, 50,000 users) to a distributed multi-region Kubernetes topology supporting 500 million citizen accounts.

### Security
- Zero high or critical vulnerabilities allowed in production container builds. Regular automated dependency checks (Snyk/Trivy) must block builds on security violations.

### Performance
- API Gateway latency must remain under 100ms for REST, 150ms for GraphQL, and WebSocket broadcasts must arrive within 50ms of a Kafka message event.

### Portability
- All applications and services must run containerized using standard Dockerfiles, allowing deployments to AWS (EKS), GCP (GKE), Azure, or local bare-metal clusters.

### Interoperability
- System data exchanges must utilize standard formats: GeoJSON for spatial, REST/GraphQL JSON payloads, and standard MQTT/JSON sensor telemetry feeds.

### Extensibility
- Adding new microservices or changing identity managers must not impact the API gateway routing configurations, enabled by clean proxy boundaries.

### Observability
- All HTTP calls must generate a unique correlation ID, propagating throughout the microservice mesh to enable tracing via OpenTelemetry and Grafana.

# LOKNET: Citizen Intelligence & Smart City Operating System

LOKNET is India's most advanced AI-powered, citizen-first smart city operating system. Designed to empower citizens by comparing announcements, budgets, timelines, progress metrics, and evidence, it ensures objective transparency without accusatory language.

## 🚀 Key Features
- **Evidence-Based Accountability**: Comparative pipeline mapping announcements to budgets, timelines, official updates, and citizen evidence.
- **Geospatial & 3D Twin**: Fully immersive Mapbox (2D/2.5D) and CesiumJS (3D) visualizations with real-time IoT overlay streams.
- **FastAPI API Gateway**: Integrated GraphQL & REST proxying, JWT authentication, rate limiting, and circuit breakers.
- **Production-Grade Microservices**: Modular services written in FastAPI and Spring Boot.
- **Polygol Database Architecture**: PostGIS (geospatial), TimescaleDB (time-series IoT feeds), Redis (cache/sessions), and MongoDB (documents).

---

## 📂 Repository Structure

```
LOKNET/
├── apps/                    # Next.js 15 Web Apps & Expo Mobile App
│   ├── citizen-web/         # Citizen Portal
│   ├── admin-web/           # Enterprise Admin Portal
│   └── developer-portal/    # API & Open Datasets Portal
├── services/                # Backend API Gateway & Microservices
│   ├── api-gateway/         # FastAPI API Gateway
│   ├── auth-service/        # FastAPI Identity & Access Manager
│   ├── gis-service/         # FastAPI Spatial Engine
│   └── digital-twin-service/# Node.js WebSocket Twin Server
├── packages/                # Shared Packages (pnpm Workspace)
│   ├── config/              # Tailwind, Env schema
│   ├── types/               # Common Type Definitions
│   ├── utils/               # Common Helper Functions
│   └── ui/                  # Component Library (Material 3 + Glassmorphic)
├── database/                # Database migrations & seeds
│   └── postgres/            # PostGIS schema & seeds
├── infrastructure/          # Mosquitto configs & infrastructure assets
└── docs/                    # Architectural specs & technical logs
```

---

## 📄 Architectural & Business Documentation
LOKNET includes a comprehensive enterprise-level specification suite located in the workspace root:
1. **[Product Requirements Document (PRD)](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_PRD.md)** - Explains vision, target user personas, and product roadmaps.
2. **[Software Requirements Specification (SRS)](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_SRS.md)** - Technical standard requirements and quality attributes (IEEE 830).
3. **[Business Requirements Document (BRD)](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_BRD.md)** - Financial ROI, costing model, economic/environmental impact analysis.
4. **[Competitor Analysis](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_COMPETITOR_ANALYSIS.md)** - Architectural gaps in Google Maps, Google Earth, ArcGIS, and Singapore's Smart Nation.
5. **[Functional Requirements Matrix](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_FUNCTIONAL_MATRIX.md)** - Matrix tracking priority, inputs/outputs, business rules, and test cases.
6. **[User Personas](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_PERSONAS.md)** - 19 comprehensive UX personas across 15 parameters.
7. **[Domain-Driven Design (DDD) Specification](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_DDD_ARCHITECTURE.md)** - Explains bounded contexts, aggregates, entities, and integration layers.
8. **[Event Storming Specification](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_EVENT_STORMING.md)** - Explains commands, events, policies, sagas, and Kafka topics.
9. **[Database Domain Modeling Specification](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_DATABASE_MODELING.md)** - Explains normalization, sharding, indexes, and partition lifecycles.
10. **[Enterprise API Standards Handbook](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_API_STANDARDS.md)** - Details REST, GraphQL, WebSocket, gRPC design rules and RFC 7807 formats.
11. **[Enterprise Coding Standards](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_CODING_STANDARDS.md)** - Outlines language-specific rules, PR templates, and release processes.
12. **[Security Architecture Specification](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_SECURITY_ARCHITECTURE.md)** - Details Zero Trust identity networks, hybrid RBAC-ABAC, and encryption.
13. **[Master Engineering Roadmap](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_ROADMAP.md)** - 300 milestones across a 2-year enterprise software timeline.
14. **[Docker Infrastructure & Container Orchestration](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_DOCKER_INFRASTRUCTURE.md)** - Outlines Dockerfiles blueprints, dev/prod compose clusters, and monitoring tools.
15. **[CI/CD Pipeline & DevOps Automation](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_CICD_PIPELINE.md)** - Details GitHub Actions setups, semantic releases, and rollbacks.
16. **[Shared UI Component Library](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_UI_LIBRARY.md)** - Details Tailwind/shadcn components structures and WCAG compliance.
17. **[Design Token System Specification](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_DESIGN_TOKENS.md)** - Lists CSS properties, Tailwind styling maps, and motion controls.
18. **[Database Schema & Architecture](file:///c:/Users/rahul/Desktop/VSCode_Projects/LOKNET/LOKNET_DATABASE_ARCHITECTURE.md)** - Details PostGIS tables mapping, triggers, and GIST indexing.

---

## 🛠️ Local Development Setup

### Prerequisites
1. **Node.js**: `v18.0.0` or higher.
2. **pnpm**: `v8.0.0` or higher.
3. **Docker & Docker Compose**: To run local database and streaming containers.

### Installation Steps

1. **Spin up Local Databases & Event Streams**:
   ```bash
   docker-compose up -d
   ```

2. **Install Workspace Dependencies**:
   ```bash
   pnpm install
   ```

3. **Initialize Environment Configuration**:
   ```bash
   cp .env.example .env
   ```

4. **Start Development Servers (Parallel via Turborepo)**:
   ```bash
   pnpm run dev
   ```

---

## 🏗️ Production Deployment

### Build Workspace Apps & Services:
```bash
pnpm run build
```

### Run Linters & Formatters:
```bash
pnpm run lint
pnpm run format
```

### Clean Workspace Build Caches:
```bash
pnpm run clean
```

# Master Engineering Roadmap - LOKNET
## 2-Year Enterprise Software Development Lifecycle (SDLC)

---

## 1. Executive Timeline & Methodology
LOKNET’s development is scheduled over a **24-month (104-week) lifecycle** utilizing a Trunk-Based Agile Scrum methodology. The platform architecture is divided into **30 Epics**, each mapped to exactly **10 distinct, sequential Engineering Milestones** (totaling **300 milestones**).

---

## 2. Master Roadmap Matrix (Milestones 1 - 300)

### Epic 1: Workspace & Base Architecture (Milestones 1-10)
- **M1: Monorepo Root Init**
  - *Objective*: Setup workspace scaffold.
  - *Deliverables*: Root package.json, pnpm-workspace.yaml.
  - *Dependencies*: None. *Duration*: 2 days. *Priority*: P0. *Risk*: Low.
  - *Testing*: pnpm install validation. *Docs*: Architecture structure map. *Deployment*: Local git.
- **M2: Turborepo Pipeline Config**
  - *Objective*: Build cache setup.
  - *Deliverables*: turbo.json configuration.
  - *Dependencies*: M1. *Duration*: 2 days. *Priority*: P0. *Risk*: Low.
  - *Testing*: turbo run build mock. *Docs*: Cache strategies guide. *Deployment*: Local.
- **M3: TypeScript Config Layout**
  - *Objective*: Base compiler tsconfig setups.
  - *Deliverables*: packages/tsconfig templates.
  - *Dependencies*: M2. *Duration*: 2 days. *Priority*: P0. *Risk*: Low.
  - *Testing*: tsc compile checks. *Docs*: TS rules guide. *Deployment*: Local.
- **M4: ESLint & Prettier Rules**
  - *Objective*: Consistent linter rules.
  - *Deliverables*: packages/eslint-config setups.
  - *Dependencies*: M3. *Duration*: 2 days. *Priority*: P1. *Risk*: Low.
  - *Testing*: eslint validation. *Docs*: Formatting rules. *Deployment*: Local.
- **M5: Husky Pre-Commit Setup**
  - *Objective*: Enforce commit lints.
  - *Deliverables*: .husky/pre-commit scripts.
  - *Dependencies*: M4. *Duration*: 2 days. *Priority*: P1. *Risk*: Low.
  - *Testing*: Mock commit validation. *Docs*: Dev guide update. *Deployment*: Git hook register.
- **M6: Gitignore & Editorconfig**
  - *Objective*: Setup workspace exclusions.
  - *Deliverables*: .gitignore, .editorconfig.
  - *Dependencies*: None. *Duration*: 1 day. *Priority*: P1. *Risk*: Low.
  - *Testing*: Directory status audit. *Docs*: Setup guide. *Deployment*: Local.
- **M7: Docker-Compose Scaffold**
  - *Objective*: Setup local container stacks.
  - *Deliverables*: docker-compose.yml.
  - *Dependencies*: M1. *Duration*: 3 days. *Priority*: P0. *Risk*: Medium.
  - *Testing*: docker-compose up. *Docs*: Database instructions. *Deployment*: Local.
- **M8: Environment Strategy Config**
  - *Objective*: Enforce schema validators.
  - *Deliverables*: packages/config env templates.
  - *Dependencies*: M3. *Duration*: 3 days. *Priority*: P0. *Risk*: Low.
  - *Testing*: Env schema tests. *Docs*: Secrets config. *Deployment*: Local.
- **M9: Readme & Commands Manual**
  - *Objective*: Create base onboarding.
  - *Deliverables*: README.md.
  - *Dependencies*: None. *Duration*: 2 days. *Priority*: P1. *Risk*: Low.
  - *Testing*: Visual validation. *Docs*: Onboarding guide. *Deployment*: Local.
- **M10: Architecture Diagram Integration**
  - *Objective*: Embed architecture layout.
  - *Deliverables*: Mermaid diagrams in docs.
  - *Dependencies*: None. *Duration*: 2 days. *Priority*: P2. *Risk*: Low.
  - *Testing*: Markdown render verification. *Docs*: High-level layout. *Deployment*: Local.

### Epic 2: Authentication & RBAC Engine (Milestones 11-20)
- **M11: Auth DB Schema Initial**
  - *Objective*: Define user credential structures.
  - *Deliverables*: Auth migration SQL.
  - *Dependencies*: M7. *Duration*: 3 days. *Priority*: P0. *Risk*: Low.
  - *Testing*: Migration verification. *Docs*: ER diagram. *Deployment*: Postgres.
- **M12: Auth FastAPI Init**
  - *Objective*: Setup FastAPI Auth service.
  - *Deliverables*: services/auth-service scaffolding.
  - *Dependencies*: M11. *Duration*: 3 days. *Priority*: P0. *Risk*: Low.
  - *Testing*: Uvicorn startup. *Docs*: API spec. *Deployment*: Docker.
- **M13: User Registration Route**
  - *Objective*: User signup endpoint.
  - *Deliverables*: /auth/register path.
  - *Dependencies*: M12. *Duration*: 3 days. *Priority*: P0. *Risk*: Low.
  - *Testing*: Sign-up POST tests. *Docs*: Route spec. *Deployment*: Docker.
- **M14: Bcrypt Hash Integration**
  - *Objective*: Hash passwords.
  - *Deliverables*: Passwords parser module.
  - *Dependencies*: M13. *Duration*: 2 days. *Priority*: P0. *Risk*: Low.
  - *Testing*: Cipher hash tests. *Docs*: Security schema. *Deployment*: Docker.
- **M15: JWT Token Issuer**
  - *Objective*: Issue tokens.
  - *Deliverables*: JWT signer module.
  - *Dependencies*: M14. *Duration*: 3 days. *Priority*: P0. *Risk*: Medium.
  - *Testing*: Expiry validation checks. *Docs*: Auth standards. *Deployment*: Docker.
- **M16: Refresh Tokens Hook**
  - *Objective*: Cookie token rotation.
  - *Deliverables*: /auth/refresh route.
  - *Dependencies*: M15. *Duration*: 3 days. *Priority*: P1. *Risk*: Medium.
  - *Testing*: Rotation tests. *Docs*: Security handbook. *Deployment*: Docker.
- **M17: User Login Endpoint**
  - *Objective*: Authentication route.
  - *Deliverables*: /auth/login POST route.
  - *Dependencies*: M15. *Duration*: 2 days. *Priority*: P0. *Risk*: Low.
  - *Testing*: Mock token verify. *Docs*: API Swagger. *Deployment*: Docker.
- **M18: RBAC Role Models**
  - *Objective*: Enforce RBAC rules.
  - *Deliverables*: Scopes validator decorator.
  - *Dependencies*: M15. *Duration*: 3 days. *Priority*: P0. *Risk*: Low.
  - *Testing*: Role mismatch denial test. *Docs*: RBAC layout. *Deployment*: Docker.
- **M19: JWT Blacklist Store**
  - *Objective*: Logout token revoking.
  - *Deliverables*: Redis cache connector.
  - *Dependencies*: M17. *Duration*: 3 days. *Priority*: P1. *Risk*: Low.
  - *Testing*: Revocation verification. *Docs*: Cache rules. *Deployment*: Redis.
- **M20: Auth Service Dockerization**
  - *Objective*: Containerize auth service.
  - *Deliverables*: services/auth-service/Dockerfile.
  - *Dependencies*: M12. *Duration*: 2 days. *Priority*: P1. *Risk*: Low.
  - *Testing*: Image build check. *Docs*: Container specs. *Deployment*: Kubernetes.

### Epic 3: User Profiles & Sessions (Milestones 21-30)
- **M21: Profile Database Migrations** -> Setup `profiles` table. (3 days, P1, M11)
- **M22: Profile CRUD Routes** -> Retrieve/update profile info. (3 days, P1, M21)
- **M23: Avatar Upload S3** -> Save user photos to storage bucket. (4 days, P2, M22)
- **M24: Session Audit Logging** -> Trace IP and device logs. (3 days, P2, M21)
- **M25: Active Sessions List** -> GET user active devices route. (2 days, P2, M24)
- **M26: Session Revoke Endpoint** -> Log out remote devices. (3 days, P2, M25)
- **M27: Google OAuth Flow** -> Integrate Google login redirect. (4 days, P1, M17)
- **M28: GitHub OAuth Flow** -> Integrate GitHub login redirect. (4 days, P1, M27)
- **M29: User Soft Delete** -> Flag delete updates without purging. (3 days, P2, M21)
- **M30: User Profile UI Panel** -> Build citizen profile view. (4 days, P1, M22)

### Epic 4: GIS Spatial Engine (Milestones 31-40)
- **M31: PostGIS Extension Setup** -> Install PostGIS in Postgres stack. (2 days, P0, M7)
- **M32: GIS DB Migrations** -> Map geometries schema layouts. (3 days, P0, M31)
- **M33: GIS FastAPI Init** -> Setup `gis-service` scaffold. (3 days, P0, M32)
- **M34: ST_Contains Intersection** -> Spatial check endpoint. (3 days, P0, M33)
- **M35: Geofence Boundary Init** -> CRUD boundaries router. (3 days, P1, M34)
- **M36: Radius Coordinate Scan** -> Retrieve markers within radius. (3 days, P1, M34)
- **M37: Dijkstra Router Hook** -> Calculate coordinate routing logic. (5 days, P1, M33)
- **M38: PostGIS Spatial Index** -> GIST indexing configurations. (3 days, P0, M32)
- **M39: GeoJSON Parser Utils** -> Shared formats mapper. (2 days, P1, M33)
- **M40: GIS Dockerization** -> Build GIS engine Docker container. (2 days, P1, M33)

### Epic 5: Mapbox 2D Viewport Sync (Milestones 41-50)
- **M41: React Mapbox Container** -> Embed Mapbox map GL library. (3 days, P1, M9)
- **M42: Mapbox Access Keys** -> Secure API token configs. (2 days, P1, M41)
- **M43: Vector Layers Render** -> Display administrative lines on 2D map. (3 days, P1, M41)
- **M44: Coordinate Marker Pins** -> Draw resolved/pending ticket pins. (3 days, P1, M43)
- **M45: Interactive Geofences** -> Draw custom polygons on screen. (4 days, P1, M44)
- **M46: Dijkstra Path Draw** -> Render calculated routing vectors. (3 days, P2, M37)
- **M47: Custom Markers Themes** -> Dynamic styling for project layers. (2 days, P2, M44)
- **M48: Mapbox Mobile Bridge** -> Embed Webview map configurations in app. (4 days, P2, M41)
- **M49: Viewport Camera hook** -> Listen to coordinate updates. (3 days, P1, M41)
- **M50: Mapbox Performance Cache** -> Offline tiles cache storage. (4 days, P2, M48)

### Epic 6: Cesium 3D Twin Integration (Milestones 51-60)
- **M51: CesiumJS Canvas Embed** -> Load CesiumJS canvas viewer. (3 days, P1, M9)
- **M52: 3D City Terrain Ingest** -> Render elevation models. (4 days, P1, M51)
- **M53: LOD Buildings Layers** -> Stream lod buildings vectors. (4 days, P1, M52)
- **M54: Pipeline Utility Grids** -> Render underground pipeline grids. (5 days, P2, M53)
- **M55: Vegetation Layer Maps** -> Project 3D trees and parks coordinates. (3 days, P2, M53)
- **M56: Cesium Camera Listener** -> Capture 3D coordinate states. (3 days, M49)
- **M57: MapSync Handler Layout** -> Link viewports bi-directionally. (4 days, P1, M56)
- **M58: MapSync State Broadcast** -> Publish camera details state. (3 days, P1, M57)
- **M59: 3D Asset S3 Delivery** -> Load glTF models via S3 bucket. (4 days, P2, M51)
- **M60: Cesium Tiles Optimization** -> Compression of 3D tilesets. (5 days, P2, M53)

### Epic 7: Real-time Telemetry Ingestion (Milestones 61-70)
- **M61: Mosquitto MQTT Init** -> Deploy local broker stack. (3 days, P0, M7)
- **M62: Telemetry FastAPI Scaffold** -> Route broker client logs. (3 days, P1, M61)
- **M63: MQTT Client Connector** -> Subscribe to environmental metrics. (3 days, P1, M62)
- **M64: Air Quality Ingestion** -> Ingest PM2.5 and PM10 metrics. (3 days, P1, M63)
- **M65: Water Flow Ingestion** -> Ingest flow volume logs. (3 days, P1, M63)
- **M66: Grid Load Ingestion** -> Ingest substation electrical feeds. (3 days, P2, M63)
- **M67: Telemetry JWT validation** -> Check sensor tokens before ingestion. (3 days, P1, M62)
- **M68: Telemetry Schema Parser** -> Validate readings objects formats. (2 days, P1, M62)
- **M69: Out-of-bounds Check** -> Alert on warning threshold limit. (3 days, P1, M68)
- **M70: Telemetry Daemon Container** -> Scrape MQTT feeds persistently. (2 days, P1, M62)

### Epic 8: Kafka Event Distribution (Milestones 71-80)
- **M71: Kafka Broker Scaffold** -> Launch Kafka cluster container. (3 days, P0, M7)
- **M72: Kafkajs Monorepo Client** -> Bind typescript client packages. (2 days, P1, M71)
- **M73: Authentication Event Topic** -> Publish login and 2FA logs. (3 days, P1, M72)
- **M74: Incident Ticket Topic** -> Channel citizen ticket creations. (3 days, P1, M72)
- **M75: Environmental Alerts Topic** -> Channel out-of-bound sensor alarms. (3 days, P1, M74)
- **M76: Budget Anomaly Topic** -> Broadcast audit variance flags. (3 days, P2, M72)
- **M77: Kafka Topic Partitioning** -> Configure sharding by key. (3 days, P1, M71)
- **M78: Consumer Groups Register** -> Bind notification services. (3 days, P1, M72)
- **M79: Kafka Metrics Exporter** -> Output queue depths to monitoring. (3 days, P2, M71)
- **M80: Kafka Schema Registry** -> Enforce protobuf message formats. (4 days, P2, M77)

### Epic 9: TimescaleDB Partitioning (Milestones 81-90)
- **M81: TimescaleDB Stack Setup** -> Launch Timescale Postgres stack. (2 days, P0, M7)
- **M82: Telemetry Table Create** -> Create timeseries base tables. (3 days, P0, M81)
- **M83: Create Hypertable Execution** -> Partition table by time chunk. (3 days, P0, M82)
- **M84: Data Compression Rule** -> Set compression threshold (14 days). (3 days, P1, M83)
- **M85: Telemetry Query Views** -> Create daily average tables. (3 days, P1, M82)
- **M86: Timescale Retention Rule** -> Configure cold retention limits. (3 days, P1, M83)
- **M87: Outbreak Metrics Schema** -> Healthcare time series tables. (3 days, P2, M82)
- **M88: Noise Levels Schema** -> Acoustic decibels logging. (3 days, P2, M82)
- **M89: Hypertable Index Config** -> Build compound indexes on ID/Time. (3 days, P1, M83)
- **M90: Database Backup Pipeline** -> Automated pg_dump scripts setup. (4 days, P1, M82)

### Epic 10: API Gateway & Circuit Breakers (Milestones 91-100)
- **M91: API Gateway FastAPI Init** -> Scaffolding services entry. (3 days, P0, M8)
- **M92: JWT Extraction Middleware** -> Verify tokens in flight. (3 days, P0, M91)
- **M93: Redis Rate Limiting** -> Token bucket controller layout. (3 days, P0, M91)
- **M94: CORS Headers Security** -> Enforce domain origin limits. (2 days, P1, M91)
- **M95: Strawberry GraphQL Init** -> Embed federated schemas engine. (4 days, P1, M91)
- **M96: Inter-Service gRPC Channel** -> Compile proto files to service. (4 days, P1, M91)
- **M97: Circuit Breaker Class** -> Implement gateway error metrics logger. (4 days, P1, M91)
- **M98: Service Discovery Registry** -> Map service IP addresses dynamic. (4 days, P2, M91)
- **M99: Prometheus Gateway metrics** -> Export latencies to monitoring. (3 days, P1, M91)
- **M100: API Gateway Containerization** -> Dockerize gateway. (2 days, P1, M91)

### Epic 11: Citizen Web UI Layout (Milestones 101-110)
- **M101: Next.js Citizen App scaffold** -> Init `citizen-web` package. (2 days, P0, M3)
- **M102: Glassmorphic Theme CSS** -> Configure styling assets. (3 days, P0, M101)
- **M103: Topbar Alerts Feed** -> Render notification indicators. (3 days, P1, M102)
- **M104: Sidebar Nav Layout** -> citizen portal routing bars. (3 days, P1, M102)
- **M105: AQI Meter Widget** -> Visual PM2.5 speedometer dial. (3 days, P1, M102)
- **M106: Local Water Widget** -> Display local reservoir level charts. (3 days, P1, M105)
- **M107: Accountability Grid View** -> Display list of public projects. (3 days, P1, M102)
- **M108: Ticket History Table** -> View citizen submitted complaints. (3 days, P1, M107)
- **M109: Issue Report Dialogue** -> Modal form containing file uploads. (4 days, P1, M108)
- **M110: Citizen Web Production Build** -> Verify next build optimization. (3 days, P1, M101)

### Epic 12: Admin Control Panels UI (Milestones 111-120)
- **M111: Next.js Admin App scaffold** -> Init `admin-web` package. (2 days, P0, M3)
- **M112: Admin Navigation Trees** -> Setup admin dashboard tabs. (3 days, P0, M111)
- **M113: Service Metrics Cards** -> Render microservice system status. (3 days, P1, M112)
- **M114: Audit Logs Data Grid** -> Paginated table mapping DB actions. (4 days, P1, M112)
- **M115: Users Scopes Modifier** -> RBAC authorization sliders interface. (4 days, P1, M114)
- **M116: Ticket Assignment Queue** -> Zonal ticket distribution panel. (3 days, P1, M112)
- **M117: Project Milestone Updates** -> Update target milestones schedule. (3 days, P1, M116)
- **M118: Evidence Approval Dialogue** -> Panel displaying contractor photos. (4 days, P1, M117)
- **M119: System Config Sliders** -> Manage rate limit parameters. (3 days, P2, M112)
- **M120: Admin Web Production Build** -> Compile and lint checks. (3 days, P1, M111)

### Epic 13: Developer Portals & API Keys (Milestones 121-130)
- **M121: Next.js Dev App scaffold** -> Init `developer-portal` package. (2 days, P0, M3)
- **M122: Swagger UI Integration** -> Expose public OpenAPI spec. (3 days, P1, M121)
- **M123: API Token Generation Form** -> Citizen developer token creator. (4 days, P1, M121)
- **M124: Token Expiration Selector** -> Configure API keys lifetime. (3 days, P2, M123)
- **M125: Rate Limit Usage Counter** -> Render API consumption dials. (3 days, P1, M121)
- **M126: Open Datasets Catalog** -> List downloadable database tables. (3 days, P1, M121)
- **M127: GeoJSON Download Buttons** -> Export boundaries file format. (3 days, P1, M126)
- **M128: Code Snippets Generator** -> Visual cURL/fetch snippet generator. (3 days, P2, M122)
- **M129: GraphQL Playgrounds Panel** -> Sandbox query dashboard panels. (4 days, P2, M121)
- **M130: Developer Portal Build** -> Compile and package check. (3 days, P1, M121)

### Epic 14: Mobile Expo Application (Milestones 131-140)
- **M131: Expo React Native Scaffolding** -> Create `apps/mobile` package. (3 days, P0, M3)
- **M132: Tailwind CSS Native integration** -> Styling configurations. (3 days, P1, M131)
- **M133: Native GPS Coordinates API** -> Read phone location details. (3 days, P1, M131)
- **M134: Mobile Camera capture** -> Snap photo of potholes or leaks. (3 days, P1, M131)
- **M135: Expo Image Upload Pipeline** -> Upload citizen photos. (4 days, P1, M134)
- **M136: Mobile Push Alerts** -> Register device with APNS/FCM. (4 days, P1, M131)
- **M137: React Native Maps wrapper** -> Embed Mapbox native element. (4 days, P1, M131)
- **M138: Local Cache DB Storage** -> SQLite cache for offline tickets. (4 days, P2, M131)
- **M139: Mobile Biometric Login** -> FaceID/Fingerprint login adapter. (4 days, P2, M131)
- **M140: Android/iOS Build check** -> Compile mobile template builds. (5 days, P1, M131)

### Epic 15: Accountability Pipeline Comparison (Milestones 141-150)
- **M141: Project Pipeline schema** -> Map announcements to budgets. (3 days, P0, M32)
- **M142: Projects Service Scaffold** -> Spring Boot `project-service`. (4 days, P0, M141)
- **M143: Announcement Import Parser** -> Parse press announcement feeds. (3 days, P1, M142)
- **M144: Tender Registry Linker** -> Link project details to tender ID. (3 days, P1, M142)
- **M145: Milestone Timeline Creator** -> Schedule milestone dates. (3 days, P1, M142)
- **M146: Contractor Updates Router** -> Contractor evidence upload path. (3 days, P1, M142)
- **M147: Milestone Status Transition** -> Automate update logic rules. (3 days, P1, M145)
- **M148: Public Accountability UI** -> citizen timeline comparison view. (4 days, P1, M142)
- **M149: Verification Audit Check** -> AI milestone photo checker. (4 days, P2, M146)
- **M150: Projects Dockerization** -> Dockerize projects service. (2 days, P1, M142)

### Epic 16: Budget Matching & OCR Parser (Milestones 151-160)
- **M161: Complaint Lifecycle Schema** -> Setup tickets status table. (3 days, P0, M32)
- **M162: Complaint Service Init** -> FastAPI `complaint-service` stub. (3 days, P0, M161)
- **M163: Submit Ticket Endpoint** -> POST route for filing complaints. (3 days, P0, M162)
- **M164: Photo EXIF Extract** -> Extract coordinate metadata from photo. (3 days, P1, M163)
- **M165: EXIF Hash Verification** -> Check coordinates hash matching map. (3 days, P1, M164)
- **M166: Ticket Zonal Assignment** -> Link ticket to municipal ward. (3 days, P1, M162)
- **M167: Contractor Dispatch Loop** -> Notify local engineers dashboard. (3 days, P1, M166)
- **M168: Resolution Verification** -> Upload completion photo endpoint. (3 days, P1, M162)
- **M169: Escalation SLA Monitor** -> Alert on ticket duration breaches. (4 days, P2, M162)
- **M170: Complaint Service Docker** -> Containerize complaint service. (2 days, P1, M162)

### Epic 17: Notification Dispatch System (Milestones 171-180)
- **M171: Notification API Scaffold** -> FastAPI `notification-service`. (3 days, P1, M8)
- **M172: Firebase Cloud Messaging** -> Setup mobile push tokens db. (4 days, P1, M171)
- **M173: Kafka Notification Consumer** -> Read events topic queue. (3 days, P1, M172)
- **M174: WebSockets Ingress Router** -> Dispatch real-time web alerts. (3 days, P1, M171)
- **M175: Email SMTP Connector** -> Send registration/alert emails. (3 days, P2, M171)
- **M176: SMS Gateway Integration** -> Ingress Twilio/SMS API triggers. (4 days, P2, M171)
- **M177: Geofence Warning Broadcast** -> Push alerts to local devices. (4 days, P1, M174)
- **M178: User Alert Preferences** -> CRUD user notify options. (3 days, P2, M171)
- **M179: Dispatch Throttle Limit** -> Prevent duplicate message spam. (3 days, P1, M171)
- **M180: Notification Dockerization** -> Dockerize notification service. (2 days, P1, M171)

### Epic 18: Audit Logging & Ledger (Milestones 181-190)
- **M181: System Audit Logs Schema** -> Setup global database logger. (3 days, P0, M32)
- **M182: Audit logs FastAPI Init** -> `audit-service` scaffolding. (3 days, P0, M181)
- **M183: Postgres Audit Triggers** -> Auto copy row updates to audit. (3 days, P0, M181)
- **M184: Log Row Cryptographic Hash** -> SHA-256 hash log chaining. (4 days, P0, M183)
- **M185: Audit Query API** -> GET paginated system log query. (3 days, P1, M182)
- **M186: Admin Search Filters** -> Audit logs dashboard filters. (3 days, P1, M185)
- **M187: MongoDB Backup Log Sync** -> Export raw log payloads. (4 days, P2, M182)
- **M188: Read-Only Ledger Policy** -> block manual updates on logs. (3 days, P0, M183)
- **M189: Audit Service Docker** -> Dockerize audit service. (2 days, P1, M182)
- **M190: Audit Integrity Checker** -> Validation task checking chain hash. (4 days, P1, M184)

### Epic 19: AI Anomaly Predictor (Milestones 191-200)
- **M191: AI Analytics Scaffold** -> FastAPI `analytics-service`. (3 days, P1, M8)
- **M192: Budget spent check** -> Compare budget allocation to timeline. (3 days, P1, M191)
- **M193: Deviation Ratio math** -> Calculate project variance logic. (3 days, P1, M192)
- **M194: Anomaly Alert Generator** -> Trigger anomaly event if variance > 15%. (3 days, P1, M193)
- **M195: Photos Similarity check** -> Validate contractor photo uniqueness. (5 days, P2, M191)
- **M196: OCR Invoice Reader** -> Extract details from budget ledger. (5 days, P2, M191)
- **M197: Timeseries Prediction Model** -> Forecast local pollution risks. (5 days, P2, M85)
- **M198: AI summary generator** -> Generate project brief using RAG. (4 days, P1, M191)
- **M199: Anomaly Dashboard Panel** -> Display variance logs to Admin. (4 days, P1, M194)
- **M200: AI Service Container** -> Dockerize AI analytics engine. (2 days, P1, M191)

### Epic 20: Database Sharding & Scaling (Milestones 201-210)
- **M201: Sharding Key Design** -> Define sharding partitions by district ID. (3 days, P0, M32)
- **M202: Citus Database Extension** -> Configure Postgres Citus sharding. (4 days, P0, M201)
- **M203: Sharded Table Migrations** -> Partition active tables. (3 days, P0, M202)
- **M204: Query Router Config** -> Setup gateway query shard director. (4 days, P0, M203)
- **M205: Cross-Shard Queries** -> Optimize queries across nodes. (4 days, P1, M204)
- **M206: Kafka CDC Pipe Setup** -> Stream mutations using Debezium. (5 days, P1, M71)
- **M207: State Dashboard Replica** -> Aggregate local shards. (4 days, P1, M206)
- **M208: Citus Rebalancing Rules** -> Setup sharding partition sizing. (4 days, P2, M202)
- **M209: Sharded Backup Config** -> Partitioned pg_dump backups. (4 days, P1, M203)
- **M210: Citus Scaling Tests** -> Validate 100M rows search latency. (5 days, P1, M204)

### Epic 21: High-Availability Failover (Milestones 211-220)
- **M211: Database Replication Setup** -> Postgres Master-Slave logs replication. (4 days, P0, M81)
- **M212: PgBouncer Load Balancer** -> Deploy connection proxy pool. (3 days, P0, M211)
- **M213: Patroni Cluster Manager** -> Configure Postgres cluster orchestrator. (4 days, P0, M211)
- **M214: Redis Sentinel Replication** -> Configure Redis HA master-slaves. (3 days, P1, M19)
- **M215: Patroni Failover Tests** -> Validate replica takeover within 10s. (4 days, P0, M213)
- **M216: Redis Sentinel Failover** -> Verify session cache fallback. (3 days, P1, M214)
- **M217: Kafka Replica Cluster** -> Set topic replication factor = 3. (3 days, P1, M77)
- **M218: Multi-Region Load balancer** -> Ingress proxy failover setup. (4 days, P1, M91)
- **M219: DB Cluster Auto-Scale** -> Set K8s auto scaling thresholds. (4 days, P1, M213)
- **M220: Patroni Health Alarms** -> Configure metrics dashboards. (3 days, P2, M213)

### Epic 22: Secret Keys Rotation (Milestones 221-230)
- **M221: HashiCorp Vault Init** -> Setup local Vault container. (3 days, P0, M7)
- **M222: Vault Secrets Engine** -> Enable transit engine. (3 days, P0, M221)
- **M223: JWT Signature Rotator** -> Automatic JWT keys rotation. (4 days, P0, M15)
- **M224: Vault Postgres Rotator** -> Rotate database root credentials. (4 days, P0, M222)
- **M225: Gateway Vault Integrator** -> Ingress secrets to gateway. (3 days, P0, M91)
- **M226: Auth Service Vault Hook** -> Retrieve keys from Vault transit. (3 days, P0, M12)
- **M227: Secret Rotation Cron** -> Schedule key updates monthly. (3 days, P1, M223)
- **M228: Vault Backup Encryption** -> Encrypt Vault state configs. (4 days, P1, M221)
- **M229: Vault Policy Layouts** -> Restrict permissions inside Vault. (3 days, P1, M222)
- **M230: Secrets Rotation Test** -> Verify no connection drops during rotation. (4 days, P1, M227)

### Epic 23: Security Penetration Gates (Milestones 231-240)
- **M231: Snyk Vulnerability Gates** -> Scan package node dependencies. (3 days, P1, M4)
- **M232: Gitleaks Pre-commit Hook** -> Prevent credential leaks. (2 days, P1, M5)
- **M233: SQL Injection Scan** -> Mock SQL injection testing. (3 days, P0, M163)
- **M234: XSS Escaping Audits** -> Check HTML input escaping. (3 days, P1, M101)
- **M235: CSRF Token Integration** -> Configure browser cookie protection. (3 days, P1, M101)
- **M236: Broken Auth Audits** -> Validate JWT token validations. (3 days, P0, M15)
- **M237: API Rate Limit Tests** -> Mock DDoS request sequences. (3 days, P1, M93)
- **M238: SSL Cipher Blacklists** -> Deprecate TLS 1.1/1.2 parameters. (3 days, P1, M91)
- **M239: Container Security Scan** -> Scan docker images via Trivy. (3 days, P1, M20)
- **M240: Security Penetration Report** -> Export system vulnerabilities report. (4 days, P2, M231)

### Epic 24: Environmental AQI Monitors (Milestones 241-250)
- **M241: AQI Schema Migrations** -> Setup AQI records database. (3 days, P1, M82)
- **M242: AQI Ingestion API** -> POST route for environment logs. (3 days, P1, M62)
- **M243: AQI Daily Aggregate** -> Calculate daily pollution logs. (3 days, P1, M241)
- **M244: AQI Zone Alarm Policy** -> Trigger warning alerts when AQI > 150. (3 days, P1, M242)
- **M245: Local AQI Map layers** -> Render colored polygons on Mapbox map. (4 days, P1, M43)
- **M246: Environmental Analytics** -> Monthly pollution comparison. (4 days, P1, M243)
- **M247: Weather feeds webhook** -> Import local meteorological data. (3 days, P2, M242)
- **M248: Public Health Advisories** -> Push respiratory alarms to local apps. (3 days, P2, M177)
- **M249: AQI Sensor Status Checks** -> Flag inactive monitors. (3 days, P2, M242)
- **M250: Environment Portal View** -> Build AQI overview panel. (4 days, P1, M105)

### Epic 25: Traffic Flows & Routing (Milestones 251-260)
- **M251: Traffic Schema Migrations** -> Set speed and segment tables. (3 days, P1, M32)
- **M252: Traffic Ingestion Endpoint** -> Ingress device GPS logs. (3 days, P1, M62)
- **M253: Congestion Heatmap API** -> GET routing speed data. (3 days, P1, M251)
- **M254: Road Segment Status check** -> Flag closed construction routes. (3 days, P1, M251)
- **M255: Dijkstra Speed Modifier** -> Route calculation using congestion weights. (4 days, P1, M37)
- **M256: Live Traffic Heatmaps** -> Render Mapbox speed contours. (4 days, P1, M43)
- **M257: Public Transport Tracker** -> Fetch public bus routes. (3 days, P2, M252)
- **M258: Traffic Signals Adjuster** -> Fetch signal intervals coordinates. (4 days, P2, M251)
- **M259: Route Change Alerts** -> Notify driver on traffic delays. (3 days, P2, M177)
- **M260: Traffic Dashboard UI** -> Render city transport dashboard. (4 days, P1, M112)

### Epic 26: Healthcare Integration (Milestones 261-270)
- **M261: Healthcare Database Schema** -> Setup hospitals data tables. (3 days, P2, M32)
- **M262: Bed Capacity Update API** -> Hospital admin dashboard updating. (3 days, P2, M261)
- **M263: Hospital Directory GET** -> Fetch city hospitals list. (3 days, P2, M261)
- **M264: Outbreak Metrics Tracker** -> Correlate AQI peaks to hospital intake. (4 days, P2, M261)
- **M265: Critical Ward Warnings** -> Alert municipal body when ICU capacity < 10%. (3 days, P2, M262)
- **M266: Hospital Markers Map** -> Display healthcare facilities coordinates. (3 days, P2, M44)
- **M267: Emergency Routing Graph** -> Dijkstra priority routing to ICU. (4 days, P2, M255)
- **M268: Oxygen Storage Logs** -> Track medical oxygen logs. (3 days, P2, M261)
- **M269: Healthcare Portal Admin** -> Hospital coordinator dashboard. (4 days, P2, M112)
- **M270: Health Services Test** -> Validate hospital directory search response. (3 days, P2, M263)

### Epic 27: School & Child Safety Warning (Milestones 271-280)
- **M271: School database migrations** -> Setup school coordinate tables. (3 days, P2, M32)
- **M272: School Directory API** -> Fetch local schools list. (3 days, P2, M271)
- **M273: School Zone Geofence** -> Restrict drone flights over schools. (4 days, P2, M35)
- **M274: School bus coordinates** -> Subscribe to GPS feeds of buses. (3 days, P2, M62)
- **M275: Bus Route Intersects** -> Monitor bus route deviation. (4 days, P2, M274)
- **M276: AQI School Alarm rule** -> Alert principal if local AQI > 200. (3 days, P2, M244)
- **M277: Safe Route Planner** -> Dijkstra coordinate paths avoiding flood zones. (4 days, P2, M255)
- **M278: School Safety Panels** -> Render safe zone indicators for parents. (4 days, P2, M101)
- **M279: Emergency Evacuation Trigger** -> Alert local parents during monsoon. (4 days, P2, M177)
- **M280: School Services Verification** -> Validate geofence intersection tests. (3 days, P2, M273)

### Epic 28: Disaster Response & Evacuation (Milestones 281-290)
- **M281: Disaster Database Schema** -> Setup disaster event logs table. (3 days, P1, M32)
- **M282: Evacuation Zone Creator** -> CRUD evacuation boundaries router. (4 days, P1, M35)
- **M283: Evacuation Broadcast API** -> Push disaster alerts. (3 days, P1, M177)
- **M284: Flood Level Ingestion** -> Ingest water sensor elevations. (3 days, P1, M62)
- **M285: Flood Elevation Mapping** -> Render 3D water levels in CesiumJS. (4 days, P1, M52)
- **M286: Disaster Routing Engine** -> Dijkstra emergency route paths generator. (4 days, P1, M255)
- **M287: Shelter Bed Directory** -> Track temporary rescue camp capacities. (3 days, P2, M281)
- **M288: Disaster Map Layouts** -> Render active hazards on Mapbox. (4 days, P1, M45)
- **M289: Rescue Team Tracker** -> Dispatch coordinates logs to teams. (3 days, P2, M281)
- **M290: Disaster Services Test** -> Dry run mock disaster evacuation alerts. (4 days, P1, M283)

### Epic 29: System Optimization & Cache (Milestones 291-300)
- **M291: Redis Cache layer config** -> Cache database queries. (3 days, P1, M19)
- **M292: Next.js SSR Optimizations** -> Cache Next.js dashboard layers. (3 days, P1, M101)
- **M293: Patroni connection scaling** -> Increase Postgres max connections. (3 days, P1, M213)
- **M294: CSS styles minification** -> Compress frontend static files. (2 days, P2, M102)
- **M295: API Gateway Compression** -> Enable Gzip compression on JSON feeds. (2 days, P1, M91)
- **M296: Kafka consumer tune** -> Adjust offsets commit timings. (3 days, P1, M78)
- **M297: DB Index vacuuming** -> Clean up dead PostgreSQL references. (3 days, P1, M83)
- **M298: Load Testing execution** -> Mock 100K active sessions load. (4 days, P1, M93)
- **M299: Final Security audits** -> Fix residual package vulnerabilities. (3 days, P1, M231)
- **M300: Production Deployment** -> Deploy platform pods to Kubernetes cluster. (5 days, P0, M91)

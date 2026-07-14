# Functional Requirements Matrix - LOKNET

## Systems Engineering Specification Matrix

---

## 1. Matrix Overview

This matrix specifies the operational and technical parameters for the 29 modules comprising the LOKNET Citizen Operating System.

---

## 2. Functional Requirements Matrix

### 1. Authentication (`REQ-AUTH-001`)

- **Module**: Identity & Access Management
- **Priority**: Must-Have
- **Description**: Secure OAuth2 (Google/GitHub) and JWT authentication with Redis session caching.
- **Dependencies**: Redis, PostgreSQL
- **Inputs**: User login forms, OAuth provider tokens.
- **Outputs**: Access token (JWT, HttpOnly), refresh token.
- **Business Rules**: Citizen accounts default to unverified; government department roles require administrative validation.
- **Acceptance Criteria**: Session token must expire after 15 minutes; unauthorized requests must return status code 401.
- **Test Cases**: Verify user cannot login with expired tokens; verify Google callback links profile.
- **Risk Level**: High
- **Implementation Phase**: Phase 1 (MVP)
- **Estimated Complexity**: Medium

### 2. Citizen Portal (`REQ-PORT-001`)

- **Module**: User Experience
- **Priority**: Must-Have
- **Description**: Next.js 15 web interface for dashboard overview, settings, and spatial tickets filing.
- **Dependencies**: `@loknet/ui`, API Gateway
- **Inputs**: Click events, form inputs, photo uploads.
- **Outputs**: Responsive React grid layouts rendering telemetry cards and maps.
- **Business Rules**: Visual accessibility guidelines (WCAG 2.2) must be met at runtime.
- **Acceptance Criteria**: The dashboard must render in under 1.5 seconds on a 4G connection.
- **Test Cases**: Test theme toggle switches dark/light classes; test keyboard navigation traps on menus.
- **Risk Level**: Medium
- **Implementation Phase**: Phase 1 (MVP)
- **Estimated Complexity**: Medium

### 3. Enterprise Admin Portal (`REQ-PORT-002`)

- **Module**: Operations & Controls
- **Priority**: Must-Have
- **Description**: Admin management panel for role modifications, audit log lookups, and microservice health checks.
- **Dependencies**: `@loknet/ui`, PostgreSQL, Redis
- **Inputs**: Role select dropdowns, search query inputs.
- **Outputs**: Detailed audits grid, telemetry charts, health badges.
- **Business Rules**: Only accounts with role 'ADMINISTRATOR' can access these endpoints.
- **Acceptance Criteria**: Modify role actions must write a new row to the database audit logs.
- **Test Cases**: Verify standard citizen accounts get blocked (status 403) from accessing admin views.
- **Risk Level**: High
- **Implementation Phase**: Phase 1 (MVP)
- **Estimated Complexity**: Medium

### 4. Department Portal (`REQ-PORT-003`)

- **Module**: Operations
- **Priority**: Must-Have
- **Description**: Portal interface for government officers to view assigned tickets and upload evidence.
- **Dependencies**: `@loknet/ui`, API Gateway
- **Inputs**: Official reports, completion media files.
- **Outputs**: Updated ticket statuses on citizen dashboards.
- **Business Rules**: Official uploads must undergo validation against the project ID.
- **Acceptance Criteria**: Official evidence files must compile an SHA-256 integrity hash.
- **Test Cases**: Test uploading progress documents resolves the active warning flag.
- **Risk Level**: Medium
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Medium

### 5. Digital Twin Engine (`REQ-TWIN-001`)

- **Module**: 3D Visualization
- **Priority**: Should-Have
- **Description**: CesiumJS 3D twin rendering city buildings, grids, and pipeline telemetry over WebSockets.
- **Dependencies**: CesiumJS, `digital-twin-service` (ws)
- **Inputs**: Viewport bounds, sensor metrics streams.
- **Outputs**: Real-time 3D coordinate updates of utility grids and vehicle paths.
- **Business Rules**: Viewports must synchronize coordinates with Mapbox maps.
- **Acceptance Criteria**: Viewport updates must sync camera coordinates within 50ms of a move event.
- **Test Cases**: Test LOD (Level of Detail) toggles select standard polygon boundaries correctly.
- **Risk Level**: High
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: High

### 6. GIS Engine (`REQ-GIS-001`)

- **Module**: Geospatial Services
- **Priority**: Must-Have
- **Description**: PostGIS spatial queries verifying geofence coordinates and running routing calculations.
- **Dependencies**: PostGIS, GeoAlchemy2
- **Inputs**: Latitude / longitude float pairs, search radii.
- **Outputs**: Feature collections formatting standard GeoJSON payloads.
- **Business Rules**: Coordinates must map to EPSG:4326.
- **Acceptance Criteria**: Bounding box queries must resolve in <100ms with 10,000 active markers.
- **Test Cases**: Verify coordinate intersection tests return true when points fall inside geofences.
- **Risk Level**: High
- **Implementation Phase**: Phase 1 (MVP)
- **Estimated Complexity**: Medium

### 7. Traffic System (`REQ-TRAF-001`)

- **Module**: Public Transport
- **Priority**: Could-Have
- **Description**: Traffic speed and bus route telemetry overlay displayed on Mapbox.
- **Dependencies**: GIS Engine, TimescaleDB
- **Inputs**: Vehicle coordinates, speed logs.
- **Outputs**: Traffic density heatmaps.
- **Business Rules**: Data updates older than 1 hour are filtered from live layers.
- **Acceptance Criteria**: Heatmap colors update dynamically according to telemetry flow ratings.
- **Test Cases**: Test traffic sensor feeds trigger route updates correctly.
- **Risk Level**: Low
- **Implementation Phase**: Phase 3
- **Estimated Complexity**: Medium

### 8. Healthcare Info (`REQ-HLTH-001`)

- **Module**: Citizen Services
- **Priority**: Could-Have
- **Description**: Local hospital coordinate markers and bed capacity lookups.
- **Dependencies**: GIS Engine, API Gateway
- **Inputs**: Hospital details form.
- **Outputs**: Map markers with detail dialogs.
- **Business Rules**: Capacity updates must sync every 15 minutes.
- **Acceptance Criteria**: Marker coordinates display detail tooltips on hover.
- **Test Cases**: Test searching hospitals lists matches nearest results.
- **Risk Level**: Low
- **Implementation Phase**: Phase 3
- **Estimated Complexity**: Low

### 9. Education Info (`REQ-EDUC-001`)

- **Module**: Citizen Services
- **Priority**: Could-Have
- **Description**: Public school directories and performance reports listing.
- **Dependencies**: API Gateway
- **Inputs**: School lookup query.
- **Outputs**: List of schools sorted by region.
- **Business Rules**: Anonymized school evaluation reports are public.
- **Acceptance Criteria**: Pages render in under 1 second.
- **Test Cases**: Verify filtering by municipal zone displays only local schools.
- **Risk Level**: Low
- **Implementation Phase**: Phase 3
- **Estimated Complexity**: Low

### 10. Utilities Grid (`REQ-UTIL-001`)

- **Module**: Infrastructure
- **Priority**: Should-Have
- **Description**: Flow rate and grid load metrics visualization on the Digital Twin.
- **Dependencies**: Digital Twin, TimescaleDB
- **Inputs**: Sensor metrics.
- **Outputs**: Telemetry overlays on 3D pipelines.
- **Business Rules**: Telemetry metrics are public to researchers.
- **Acceptance Criteria**: Live load charts update every 5 seconds.
- **Test Cases**: Test line load above 90% triggers high-load alert.
- **Risk Level**: Medium
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Medium

### 11. Water Supply (`REQ-WATR-001`)

- **Module**: Infrastructure
- **Priority**: Should-Have
- **Description**: Water pipeline leakage geofencing and reservoir capacity graphs.
- **Dependencies**: GIS Engine, TimescaleDB
- **Inputs**: Flow metrics.
- **Outputs**: Blinking alarm notifications on pipeline coordinates.
- **Business Rules**: Pressure deviations trigger automatic hazard alarms.
- **Acceptance Criteria**: Leak warnings must alert active responders in under 2 seconds.
- **Test Cases**: Verify pressure drop below 2 bar triggers alert.
- **Risk Level**: High
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Medium

### 12. Electricity Grid (`REQ-ELEC-001`)

- **Module**: Infrastructure
- **Priority**: Should-Have
- **Description**: Power substation status tracking and transformer load alerts.
- **Dependencies**: Digital Twin, TimescaleDB
- **Inputs**: Grid telemetry.
- **Outputs**: Load density charts.
- **Business Rules**: Outage alarms trigger geofences around substations.
- **Acceptance Criteria**: Outage updates are posted to notifications within 5 seconds.
- **Test Cases**: Verify grid disconnection updates status indicators.
- **Risk Level**: Medium
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Medium

### 13. Environment Analytics (`REQ-ENV-001`)

- **Module**: Sustainability
- **Priority**: Should-Have
- **Description**: Air Quality Index (AQI) hourly tracker and carbon emission graphs.
- **Dependencies**: TimescaleDB, `@loknet/ui`
- **Inputs**: AQI sensors.
- **Outputs**: Historical AQI charts.
- **Business Rules**: Environmental warnings must alert the nearest healthcare facilities.
- **Acceptance Criteria**: AQI charts display current status (e.g. Moderate, Hazardous) dynamically.
- **Test Cases**: Test AQI values exceeding 200 issue public warnings.
- **Risk Level**: Medium
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Low

### 14. Waste Management (`REQ-WAST-001`)

- **Module**: Infrastructure
- **Priority**: Could-Have
- **Description**: Public bin collection scheduling coordinates and waste dumping reports.
- **Dependencies**: GIS Engine, API Gateway
- **Inputs**: Dump reports form.
- **Outputs**: Markers on Mapbox showing bin locations.
- **Business Rules**: Cleaning requests resolve within 24 hours.
- **Acceptance Criteria**: Resolved reports move ticket coordinates to history.
- **Test Cases**: Test filing a garbage dump report updates bin status.
- **Risk Level**: Low
- **Implementation Phase**: Phase 3
- **Estimated Complexity**: Low

### 15. Disaster Management (`REQ-DIS-001`)

- **Module**: Safety
- **Priority**: Must-Have
- **Description**: Real-time flood geofencing alerts and emergency broadcast WebSockets.
- **Dependencies**: Digital Twin, WebSockets, Kafka
- **Inputs**: Water levels sensors.
- **Outputs**: Emergency banners across portals.
- **Business Rules**: Disaster alerts bypass user notification preferences.
- **Acceptance Criteria**: WebSocket broadcasts must reach all online connections in under 1 second.
- **Test Cases**: Verify flood alerts trigger geofences immediately.
- **Risk Level**: High
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: High

### 16. IoT Ingestion (`REQ-IOT-001`)

- **Module**: Streaming
- **Priority**: Should-Have
- **Description**: MQTT ingestion broker collecting telemetry metrics into TimescaleDB.
- **Dependencies**: MQTT, TimescaleDB
- **Inputs**: Telemetry floats from sensors.
- **Outputs**: Appended hypertable rows.
- **Business Rules**: Ingestion rates must not exceed database write limits.
- **Acceptance Criteria**: Sensor payloads must parse and insert in under 50ms.
- **Test Cases**: Verify database insertions from MQTT mock brokers.
- **Risk Level**: Medium
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Medium

### 17. Satellite Analytics (`REQ-SAT-001`)

- **Module**: Data Analytics
- **Priority**: Could-Have
- **Description**: Satellite image comparisons auditing project progress boundaries.
- **Dependencies**: GIS Engine, Python analytics
- **Inputs**: Earth observation images.
- **Outputs**: Progress estimates comparison models.
- **Business Rules**: Comparisons must be verified by academic researchers.
- **Acceptance Criteria**: Progress analysis outputs must map to target projects automatically.
- **Test Cases**: Verify image boundary shifts recalculate progress metrics.
- **Risk Level**: Low
- **Implementation Phase**: Phase 3
- **Estimated Complexity**: High

### 18. AI Chat Assistant (`REQ-AI-001`)

- **Module**: Intelligence
- **Priority**: Could-Have
- **Description**: RAG AI assistant answering budget queries.
- **Dependencies**: LangGraph, Python AI
- **Inputs**: Natural language chats.
- **Outputs**: Fact-based text summaries referencing public documents.
- **Business Rules**: The assistant must reject questions requesting subjective opinions.
- **Acceptance Criteria**: Responses must resolve in <3 seconds.
- **Test Cases**: Verify assistant handles Hindi and English queries.
- **Risk Level**: Low
- **Implementation Phase**: Phase 3
- **Estimated Complexity**: High

### 19. Accountability Engine (`REQ-ACC-001`)

- **Module**: Accountability
- **Priority**: Must-Have
- **Description**: The core logic linking Announcements, Budgets, Milestones, and Evidence.
- **Dependencies**: PostgreSQL, API Gateway
- **Inputs**: Budget entries, milestones, files.
- **Outputs**: Comparative timeline logs.
- **Business Rules**: All compared datasets must be verified against their source hashes.
- **Acceptance Criteria**: Comparing datasets must run automatically on project status updates.
- **Test Cases**: Verify budget values and timeline dates display side-by-side.
- **Risk Level**: High
- **Implementation Phase**: Phase 1 (MVP)
- **Estimated Complexity**: Medium

### 20. Budget Transparency (`REQ-BUD-001`)

- **Module**: Transparency
- **Priority**: Must-Have
- **Description**: Public ledger mapping budget allocations and expenditure logs.
- **Dependencies**: PostgreSQL
- **Inputs**: Treasury CSV updates.
- **Outputs**: Spending pie charts.
- **Business Rules**: All entries are public and unalterable.
- **Acceptance Criteria**: Budget changes update dashboard totals dynamically.
- **Test Cases**: Test adding spending logs updates spent amounts.
- **Risk Level**: Medium
- **Implementation Phase**: Phase 1 (MVP)
- **Estimated Complexity**: Low

### 21. Project Tracker (`REQ-PROJ-001`)

- **Module**: Transparency
- **Priority**: Must-Have
- **Description**: Milestone tracking dashboard showing timelines and delays.
- **Dependencies**: PostgreSQL, GIS Engine
- **Inputs**: Contractor updates.
- **Outputs**: Project status grids.
- **Business Rules**: Delayed status flags are generated automatically if milestone deadlines pass.
- **Acceptance Criteria**: Milestones statuses update to delayed on date checks.
- **Test Cases**: Verify delay calculation matches actual start vs end dates.
- **Risk Level**: Medium
- **Implementation Phase**: Phase 1 (MVP)
- **Estimated Complexity**: Low

### 22. Complaint System (`REQ-COMP-001`)

- **Module**: Citizen Services
- **Priority**: Must-Have
- **Description**: Citizen issue reporting tracker with geotagged files.
- **Dependencies**: PostgreSQL, GIS Engine
- **Inputs**: Complaint form details, image files.
- **Outputs**: Pin on Mapbox.
- **Business Rules**: Photo metadata must contain GPS coordinates matching user's viewport center.
- **Acceptance Criteria**: Submitting tickets creates new coordinate features instantly.
- **Test Cases**: Test filing a ticket with invalid photo format triggers validation warning.
- **Risk Level**: Medium
- **Implementation Phase**: Phase 1 (MVP)
- **Estimated Complexity**: Medium

### 23. Open Data Portal (`REQ-OPEN-001`)

- **Module**: Open Data
- **Priority**: Should-Have
- **Description**: Public download downloads page for GeoJSON maps and CSV logs.
- **Dependencies**: API Gateway, PostgreSQL
- **Inputs**: Download request.
- **Outputs**: ZIP archive files containing anonymized tables.
- **Business Rules**: User identities are completely anonymized before export.
- **Acceptance Criteria**: Data exports exclude email, name, and IP address.
- **Test Cases**: Test downloading road networks exports correct coordinates schema.
- **Risk Level**: Low
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Low

### 24. Notification System (`REQ-NOT-001`)

- **Module**: Communication
- **Priority**: Should-Have
- **Description**: Real-time alerts feed over WebSockets.
- **Dependencies**: WebSockets, Redis Pub/Sub
- **Inputs**: Trigger events (leak warnings, hazard alert).
- **Outputs**: UI alert banners.
- **Business Rules**: Emergency alerts display on top of all views.
- **Acceptance Criteria**: Notification badge updates instantly.
- **Test Cases**: Test alert triggers dispatch WebSocket payloads to connected sessions.
- **Risk Level**: Medium
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Medium

### 25. Analytics Platform (`REQ-ANL-001`)

- **Module**: Big Data
- **Priority**: Should-Have
- **Description**: Platform health and citizen engagement metrics compiler.
- **Dependencies**: TimescaleDB, Kafka
- **Inputs**: Telemetry logs.
- **Outputs**: Metric charts.
- **Business Rules**: Performance logs are tracked for system health check status.
- **Acceptance Criteria**: Queries on analytics must not lock user database tables.
- **Test Cases**: Test system query speeds during batch analytics writes.
- **Risk Level**: Low
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Medium

### 26. Recommendation Engine (`REQ-REC-001`)

- **Module**: Intelligence
- **Priority**: Could-Have
- **Description**: AI model suggesting street lighting layouts or water pressure adjustments.
- **Dependencies**: Python AI, TimescaleDB
- **Inputs**: Telemetry metrics.
- **Outputs**: Recommended actions log.
- **Business Rules**: Recommendations are reviewed by municipal coordinators.
- **Acceptance Criteria**: Recommendations suggest budget-friendly adjustments.
- **Test Cases**: Test grid load recommendations reduce peak strain.
- **Risk Level**: Low
- **Implementation Phase**: Phase 3
- **Estimated Complexity**: High

### 27. Forecast Engine (`REQ-FOR-001`)

- **Module**: Intelligence
- **Priority**: Could-Have
- **Description**: Machine learning models predicting flooding scenarios or traffic jams.
- **Dependencies**: Python AI, TimescaleDB
- **Inputs**: Historic rain and water levels.
- **Outputs**: Predicted hazard zones.
- **Business Rules**: Forecast warnings are marked as predictions to avoid false panics.
- **Acceptance Criteria**: Predictions generate mock geofence warning zones on dashboards.
- **Test Cases**: Test high rain predictions flag low-lying sectors.
- **Risk Level**: Low
- **Implementation Phase**: Phase 3
- **Estimated Complexity**: High

### 28. Public APIs (`REQ-API-001`)

- **Module**: Developer Ecosystem
- **Priority**: Should-Have
- **Description**: Public REST and GraphQL routes for open dataset querying.
- **Dependencies**: API Gateway, TS types
- **Inputs**: HTTP requests.
- **Outputs**: GeoJSON/JSON responses.
- **Business Rules**: Rate limiting applies to prevent API denial of service.
- **Acceptance Criteria**: Unauthenticated keys are throttled at 5 requests per minute.
- **Test Cases**: Test rate limiter blocks client after 6th rapid call.
- **Risk Level**: Low
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Low

### 29. Developer Portal (`REQ-DEV-001`)

- **Module**: Developer Ecosystem
- **Priority**: Should-Have
- **Description**: Next.js 15 app for API keys registration, endpoints descriptions, and data downloads.
- **Dependencies**: `@loknet/ui`
- **Inputs**: Key generation request.
- **Outputs**: Secret token string.
- **Business Rules**: Developers must register an email to receive keys.
- **Acceptance Criteria**: API token generation takes under 500ms.
- **Test Cases**: Test key copying to clipboard works; test endpoint table maps parameters.
- **Risk Level**: Low
- **Implementation Phase**: Phase 2
- **Estimated Complexity**: Low

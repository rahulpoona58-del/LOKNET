# Domain-Driven Design (DDD) Specification - LOKNET

## Enterprise Domain Architecture & Strategic Design Blueprint

---

## 1. Executive Summary & Domain Strategy

LOKNET is designed using tactical and strategic Domain-Driven Design (DDD) patterns to model city operations as a set of decoupled, message-driven sub-domains. By isolating core business capabilities into distinct Bounded Contexts, LOKNET avoids the pitfalls of large monolithic platforms and ensures that the platform can scale to millions of users while maintaining a clear division of engineering labor.

---

## 2. Ubiquitous Language Dictionary

- **Accountability Pipeline**: The objective comparative sequence mapping a public announcement to its budget registry, milestones schedule, field evidence, and AI summary.
- **Incident Ticket**: A citizen-reported issue (e.g., pipe rupture, pothole) mapped to a verified spatial coordinate.
- **Geofenced Warning**: A temporary virtual boundary enclosing hazardous zones (e.g., floods, active construction loops).
- **Verified Evidence**: Multimodal files (photos, videos) containing checked EXIF GPS metadata and SHA-256 integrity hashes.
- **Hypertable Ingest**: The automated partitioning of time-series sensor feeds (AQI, flow meters) by timestamp.
- **Anomaly Vector**: A deviation calculated by comparing budget spent percentages against milestone completion logs.

---

## 3. Bounded Contexts Map

```mermaid
classDiagram
  class IdentityContext {
    +AuthenticateUser()
    +RegisterOAuthProfile()
    +ValidateRoleScope()
  }

  class AccountabilityContext {
    +AlignPipeline()
    +AuditBudgetDeviations()
    +CalculateAnomalyVector()
  }

  class IncidentContext {
    +FileComplaint()
    +AssignTicket()
    +VerifyCitizenEvidence()
  }

  class GISContext {
    +VerifyGeofenceIntersection()
    +CalculateDijkstraRoute()
    +RenderGeoJSON()
  }

  class TwinSimulationContext {
    +SyncMapCoordinates()
    +BroadcastTelemetry()
    +ApplyLODFilters()
  }

  class TelemetryContext {
    +IngestMQTTFeed()
    +AppendHypertable()
  }

  IdentityContext --> IncidentContext : "Enforces Auth (Upstream/Downstream)"
  AccountabilityContext ..> IncidentContext : "Inspects Citizen Evidence (Shared Kernel)"
  IncidentContext --> GISContext : "Verifies Coordinates (Customer/Supplier)"
  GISContext --> TwinSimulationContext : "Synchronizes Camera (Customer/Supplier)"
  TelemetryContext --> TwinSimulationContext : "Publishes Telemetry (Upstream/Downstream with ACL)"
```

---

## 4. Bounded Context Specifications

### A. Identity & Access Context

Governs user credentials, active sessions, Google/GitHub OAuth profile links, and RBAC security groups.

- **Aggregates**:
  - `UserAggregate` (Root: `User`)
- **Entities**:
  - `User` (id, email, passwordHash, role, status)
  - `Session` (id, ipAddress, deviceInfo, expiresAt)
- **Value Objects**:
  - `EmailAddress` (validated email format)
  - `PasswordHash` (bcrypt verified string)
- **Domain Events**:
  - `UserRegistered`
  - `SessionCreated`
  - `UserRoleModified`
- **Repositories**:
  - `UserRepository` (SQL-backed)
- **Factories**:
  - `UserFactory` (initiates default CITIZEN state)

### B. Civic Accountability Context

Handles the comparative verification pipeline. Compares official budget statements, tender files, and construction schedules with citizen reports.

- **Aggregates**:
  - `ProjectAggregate` (Root: `Project`)
- **Entities**:
  - `Project` (id, title, status, locationGeometry)
  - `Announcement` (id, title, sourceUrl, announcedDate)
  - `Milestone` (id, targetDate, completedDate, status)
- **Value Objects**:
  - `BudgetAmount` (allocated vs spent, currency)
  - `TimelineInterval` (planned start vs end date)
  - `AnomalyReport` (deviation vector percentages)
- **Domain Events**:
  - `ProjectCreated`
  - `MilestoneUpdated`
  - `AnomalyDetected`
- **Domain Services**:
  - `AccountabilityVerificationService` (runs comparative calculations when milestones or budgets update)

### C. Incident Reporting (Complaints) Context

Manages the lifecycle of citizen-reported infrastructure issues (WATER, ELECTRICITY, ROADS, etc.).

- **Aggregates**:
  - `ComplaintAggregate` (Root: `Complaint`)
- **Entities**:
  - `Complaint` (id, category, status, coordinates)
  - `CitizenEvidence` (id, mediaUrl, fileHash, gpsTimestamp)
- **Value Objects**:
  - `GPSPoint` (validated latitude/longitude)
  - `SHA256Hash` (media verification hash)
- **Domain Events**:
  - `ComplaintFiled`
  - `EvidenceUploaded`
  - `ComplaintResolved`
- **Application Services**:
  - `IncidentAssignmentService` (dispatches tickets to local department zones based on GIS coordinates)

### D. GIS & Spatial Tracking Context

Coordinates geospatial coordinates mapping, geofencing checks, and route calculation graphs.

- **Aggregates**:
  - `GeofenceAggregate` (Root: `Geofence`)
- **Entities**:
  - `Geofence` (id, name, isActive, boundaryPolygon)
- **Value Objects**:
  - `GeoPolygon` (list of GPS points forming boundary)
  - `RoutingVector` (LineString coordinate steps)
- **Domain Services**:
  - `SpatialSearchService` (executes PostGIS ST_DWithin radius matches)
  - `GeofenceIntersectionService` (evaluates ST_Contains triggers)

### E. Digital Twin Simulation Context

Coordinates real-time 3D tileset positions, underground utility grids, vegetation, and camera states.

- **Aggregates**:
  - `3DTwinAggregate` (Root: `TwinModel`)
- **Entities**:
  - `TwinModel` (id, name, assetsUrl, lodCategory)
  - `UtilityGridNode` (id, pipelineType, status)
- **Value Objects**:
  - `CameraState` (latitude, longitude, pitch, bearing, zoom)
  - `LODLevel` (LOD1, LOD2, LOD3)
- **Application Services**:
  - `TwinSynchronizationService` (syncs viewports between Mapbox and CesiumJS canvas elements)

### F. IoT Telemetry Ingestion Context

Ingests high-frequency sensor telemetry (air quality index, water flow metrics, substation loads) into hypertables.

- **Aggregates**:
  - `SensorAggregate` (Root: `Sensor`)
- **Entities**:
  - `Sensor` (id, sensorType, status)
  - `Reading` (timestamp, value, unit)
- **Domain Events**:
  - `SensorReadingIngested`
  - `SensorThresholdExceeded`

---

## 5. Strategic Integration Patterns

### Shared Kernel

- The `@loknet/types` package serves as the **Shared Kernel** containing user roles and location coordinate types. Both the `Incident Reporting` and `GIS` contexts reference this kernel directly.

### Anti-Corruption Layer (ACL)

- In the `Accountability Context`, LOKNET interfaces with legacy government budgeting systems. An **Anti-Corruption Layer** converts legacy SOAP XML budget objects into LOKNET's domain-model `BudgetAmount` value objects, isolating LOKNET's clean core from external data structures.

### Integration Strategy (Kafka Event Distribution)

Domain events are mapped as JSON schemas and published to Confluent Kafka event topics:

- `user.registration.events` (events: UserRegistered)
- `complaint.incident.events` (events: ComplaintFiled, ComplaintResolved)
- `accountability.audit.events` (events: AnomalyDetected)
- `telemetry.sensor.events` (events: SensorThresholdExceeded)

Downstream sub-systems (such as the `Notification Service` and `Digital Twin WebSockets`) subscribe to these Kafka topics, processing and pushing updates directly to active browser clients.

# Database Domain Modeling Specification - LOKNET

## Enterprise Data Layer, Sharding & Archiving Architecture

---

## 1. Executive Summary

LOKNET utilizes a polyglot database architecture designed to support national-scale data loads (500M+ users). This document defines the database domain model splits, relationship rules, lifecycle cascades, index structures, sharding strategies, and archiving/retention policies.

---

## 2. Domain Data Model Splits

LOKNET partitions its database schema into 17 distinct functional domains:

```mermaid
erDiagram
  USER ||--o{ SESSION : "owns"
  USER ||--o{ AUDIT_LOG : "performs"
  USER ||--o{ COMPLAINT : "files"
  ANNOUNCEMENT ||--o{ PROJECT : "initiates"
  PROJECT ||--|| BUDGET : "allocates"
  PROJECT ||--o{ MILESTONE : "schedules"
  PROJECT ||--o{ OFFICIAL_EVIDENCE : "proves"
  COMPLAINT ||--o{ CITIZEN_EVIDENCE : "contains"
  GEOFENCE ||--o{ INCIDENT_ALARM : "triggers"
  SENSOR ||--o{ TELEMETRY : "records"
```

### 1. Authentication Domain

- **Entities**: `users`, `sessions`, `oauth_profiles`, `two_factor_secrets`
- **Data Store**: PostgreSQL (relational profiles), Redis (active session tokens, blacklists).
- **Ownership**: The `User` is the aggregate root.
- **Lifecycle**: Sessions are hard-deleted upon expiration; users are soft-deleted.

### 2. Citizen Domain

- **Entities**: `citizens`, `citizen_profiles`, `community_awards`
- **Data Store**: PostgreSQL.
- **Ownership**: Maps 1:1 with `User` records.
- **Lifecycle**: Cascade-deleted if parent user account is hard-deleted.

### 3. Projects Domain

- **Entities**: `projects`, `project_milestones`, `tenders`
- **Data Store**: PostgreSQL + PostGIS (geospatial locations).
- **Ownership**: `Project` is the aggregate root.
- **Lifecycle**: Project milestones cannot exist without a parent project. Soft-deleted.

### 4. Budget Domain

- **Entities**: `budgets`, `expenditure_ledgers`, `auditor_reports`
- **Data Store**: PostgreSQL.
- **Ownership**: Mapped 1:1 with `projects`.
- **Lifecycle**: Budgets are read-only once certified. Cascade deletes blocked on approved projects.

### 5. Environment Domain

- **Entities**: `aqi_monitors`, `noise_level_logs`, `carbon_indices`
- **Data Store**: TimescaleDB (time-series).
- **Ownership**: Mapped to geographic zone codes.
- **Lifecycle**: Historical hourly values retained for 90 days in hot storage.

### 6. Traffic Domain

- **Entities**: `traffic_congestion_logs`, `bus_coordinate_tracks`
- **Data Store**: TimescaleDB, Redis (live GPS tracks cache).
- **Ownership**: Linked to road segments.
- **Lifecycle**: Live GPS values expire after 24 hours.

### 7. Healthcare Domain

- **Entities**: `hospitals`, `bed_availability_logs`, `outbreak_metrics`
- **Data Store**: PostgreSQL, TimescaleDB.
- **Ownership**: Hospital locations are mapped to municipal sectors.
- **Lifecycle**: Daily log rows are aggregated into weekly averages.

### 8. Education Domain

- **Entities**: `schools`, `academic_evaluation_reports`
- **Data Store**: PostgreSQL.
- **Ownership**: Managed under municipal coordinates.
- **Lifecycle**: Updated once per academic term.

### 9. Utilities Domain

- **Entities**: `utility_pipelines`, `electric_grids`, `load_thresholds`
- **Data Store**: PostgreSQL (structural lines), TimescaleDB (flows).
- **Ownership**: Owned by respective government departments.
- **Lifecycle**: Structural layouts are unalterable without engineers' credentials hashes.

### 10. IoT Domain

- **Entities**: `iot_sensors`, `sensor_telemetry`
- **Data Store**: PostgreSQL (meta), TimescaleDB (hypertables).
- **Ownership**: Linked to active coordinate points.
- **Lifecycle**: Ingest loops append to TimescaleDB partition chunks.

### 11. GIS Domain

- **Entities**: `geofences`, `administrative_boundaries`, `road_graphs`
- **Data Store**: PostgreSQL with PostGIS geometry types.
- **Ownership**: Boundaries owned by State Survey departments.
- **Lifecycle**: Modified only during administrative zoning updates.

### 12. Digital Twin Domain

- **Entities**: `three_d_tilesets`, `spatial_nodes_cache`
- **Data Store**: PostgreSQL, S3 (glTF models storage), Redis (WebSocket cache).
- **Ownership**: Syncs camera states from Mapbox coordinates.
- **Lifecycle**: Transient cache states expire within 5 seconds.

### 13. Analytics Domain

- **Entities**: `engagement_statistics`, `query_frequencies`
- **Data Store**: ClickHouse or TimescaleDB.
- **Ownership**: System metadata.
- **Lifecycle**: Rotated monthly.

### 14. AI Domain

- **Entities**: `ai_summaries`, `anomaly_vectors`, `ocr_image_results`
- **Data Store**: PostgreSQL, MongoDB.
- **Ownership**: Attached to target project or complaint ticket.
- **Lifecycle**: Re-calculated on new evidence uploads.

### 15. Notifications Domain

- **Entities**: `notifications`, `websocket_dispatch_logs`
- **Data Store**: Redis (pub/sub), PostgreSQL.
- **Ownership**: Owned by recipient user ID.
- **Lifecycle**: Auto-archived after 30 days.

### 16. Reports Domain

- **Entities**: `audit_reports`, `export_ledgers`
- **Data Store**: MongoDB, S3.
- **Ownership**: Owned by the requesting stakeholder.
- **Lifecycle**: Retained for 7 years for legislative audit compliance.

### 17. Documents Domain

- **Entities**: `legislative_acts`, `official_tenders`, `citizen_evidence`
- **Data Store**: S3 (files), PostgreSQL (metadata).
- **Ownership**: Referenced by project or complaint ID.
- **Lifecycle**: Subject to legal record hold times.

---

## 3. Database Indexes Strategy

- **Primary B-Tree Indexes**: Enabled on all primary keys (UUIDs) and lookup fields (`users.email`, `projects.status`).
- **Geospatial GIST Indexes**: Configured on all location coordinates (`projects.geom`, `complaints.geom`, `geofences.geom`) to optimize spatial intersections.
- **JSONB GIN Indexes**: Configured on AI summaries and anomaly logs (`ai_summaries.anomalies_detected`) to allow fast scanning of nested attributes.

---

## 4. TimescaleDB Partitioning Strategy

Telemetry and audit tables are converted to **TimescaleDB Hypertables**:

- **Chunk Time Interval**: 7 days. Partition chunks are created automatically according to the `timestamp` column.
- **Compression**: Data older than 14 days is compressed column-wise, reducing storage footprint by up to 90%.

---

## 5. Sharding Strategy

To scale LOKNET globally, databases are **sharded horizontally by City/District ID**:

- **Sharding Key**: `district_id` (e.g. `IN-KA-BLR` for Bengaluru).
- **Routing Layer**: API Gateway routes database queries to regional database pods using the sharding key header.
- **State/National Aggregation**: A centralized read-only replica uses Kafka CDC (Change Data Capture) pipelines to stream data to state dashboards, avoiding locking active municipal write nodes.

---

## 6. Archiving & Data Retention Policies

LOKNET operates a **Three-Tier Storage Lifecycle**:

1. **Hot Storage (Postgres/Redis/Timescale)**:
   - Data: Active sessions, tickets, geofences, and telemetry (< 30 days).
   - Speed: High-frequency IOPS.
2. **Warm Storage (Compressed Timescale chunks)**:
   - Data: Telemetry values and audit logs (30 days - 1 year).
   - Speed: Medium read latency, column-compressed.
3. **Cold Storage (S3 / Glacier)**:
   - Data: Anonymized database snapshots, resolved tickets history, raw files (> 1 year).
   - Retention: Citizens profiles and budgets are retained indefinitely; telemetry is purged after 7 years.

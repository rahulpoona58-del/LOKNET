# Database Architecture & Schema Specification - LOKNET

## Enterprise PostgreSQL, PostGIS & TimescaleDB Relational Foundations

---

## 1. Directory Structure & Versioning Strategy

LOKNET’s database migration workflow follows a strictly versioned Flyway format. Raw SQL scripts are managed in version-controlled migrations:

```
database/
  migrations/
    V1__initial_schema.sql
    V2__gis_extensions.sql
    V3__iot_hypertables.sql
  seeds/
    U1__seed_baseline.sql
  flyway.conf
```

### Migration Guidelines

- **Flyway Versioning**: All migrations start with `V<Version>__<Description>.sql`. Rollbacks are prefixed with `U<Version>__<Description>.sql`.
- **Flyway Config**:
  ```ini
  flyway.url=jdbc:postgresql://postgres:5432/loknet_core
  flyway.user=loknet_migration_admin
  flyway.password=secure_migration_pass
  flyway.schemas=public,audit,iot
  flyway.baselineOnMigrate=true
  ```

---

## 2. Global Database Architecture & Scaling Rules

### A. Archiving & Data Retention Strategy

- **Audit Logs**: Retained in MongoDB or cold S3 partitions after 365 days.
- **IoT Telemetry readings**: Hypertable chunks are automatically compressed after 14 days and moved to columnar cold storage after 90 days.

### B. Replication & Connection Management

- **High-Availability replication**: Continuous physical streaming replication from Master to Standby nodes managed by Patroni.
- **Connection Pooling**: PgBouncer sits in front of PostgreSQL, capped at 2500 max active connection pools to prevent thread exhaustion.

### C. Sharding Plan

- **Horizontal Scale**: Shared data tables (e.g., complaints, telemetry metrics) are horizontally sharded across multiple regional PostgreSQL clusters by `district_id` using **Citus**.

---

## 3. Unified Entity-Relationship Diagram

Below is the core conceptual ER model of LOKNET database domains:

```mermaid
erDiagram
  COUNTRY ||--o{ STATE : contains
  STATE ||--o{ CITY : contains
  CITY ||--o{ DISTRICT : contains
  DISTRICT ||--o{ USER : resides
  USER ||--o{ ROLE : assigned
  ROLE ||--o{ PERMISSION : holds
  USER ||--o{ COMPLAINT : submits
  DISTRICT ||--o{ PROJECT : contains
  PROJECT ||--o{ BUDGET : allocated
  PROJECT ||--o{ PROMISE : maps
  PROJECT ||--o{ ANNOUNCEMENT : tracks
  DISTRICT ||--o{ IOT_DEVICE : deploys
  IOT_DEVICE ||--o{ SENSOR : contains
  SENSOR ||--o{ TELEMETRY : registers
```

---

## 4. Production-Ready DDL SQL Schema

This SQL script contains all table definitions, constraints, triggers, and GIST PostGIS spatial indexes:

```sql
-- Enable Extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "postgis";

-- -----------------------------------------------------
-- Schema: General Geography Lookup Domain
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS countries (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) UNIQUE NOT NULL,
    iso_code VARCHAR(3) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS states (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    country_id UUID NOT NULL REFERENCES countries(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    state_code VARCHAR(10) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_state_code UNIQUE (country_id, state_code)
);

CREATE TABLE IF NOT EXISTS cities (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    state_id UUID NOT NULL REFERENCES states(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS districts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    city_id UUID NOT NULL REFERENCES cities(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    boundary GEOMETRY(Polygon, 4326) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- -----------------------------------------------------
-- Schema: Access Control and Department Domains
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS roles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(50) UNIQUE NOT NULL,
    description TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS permissions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(50) UNIQUE NOT NULL,
    description TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS role_permissions (
    role_id UUID NOT NULL REFERENCES roles(id) ON DELETE CASCADE,
    permission_id UUID NOT NULL REFERENCES permissions(id) ON DELETE CASCADE,
    PRIMARY KEY (role_id, permission_id)
);

CREATE TABLE IF NOT EXISTS departments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) UNIQUE NOT NULL,
    code VARCHAR(10) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    role_id UUID NOT NULL REFERENCES roles(id),
    district_id UUID REFERENCES districts(id) ON DELETE SET NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- -----------------------------------------------------
-- Schema: Project Tracking, Budgets & Governance
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS projects (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    district_id UUID NOT NULL REFERENCES districts(id),
    department_id UUID NOT NULL REFERENCES departments(id),
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(50) NOT NULL DEFAULT 'Planned',
    geom GEOMETRY(Point, 4326) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_project_status CHECK (status IN ('Planned', 'InProgress', 'Completed', 'Suspended'))
);

CREATE TABLE IF NOT EXISTS budgets (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    project_id UUID UNIQUE NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    allocated_amount NUMERIC(15, 2) NOT NULL,
    spent_amount NUMERIC(15, 2) NOT NULL DEFAULT 0.00,
    currency VARCHAR(3) DEFAULT 'INR',
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_budget_positive CHECK (allocated_amount >= 0 AND spent_amount >= 0)
);

CREATE TABLE IF NOT EXISTS promises (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    project_id UUID REFERENCES projects(id) ON DELETE SET NULL,
    politician_name VARCHAR(100) NOT NULL,
    statement TEXT NOT NULL,
    target_date DATE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS announcements (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    source_url VARCHAR(255),
    title VARCHAR(200) NOT NULL,
    summary TEXT,
    published_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- -----------------------------------------------------
-- Schema: Feedback & Complaints Domain
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS complaints (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id),
    district_id UUID NOT NULL REFERENCES districts(id),
    title VARCHAR(150) NOT NULL,
    description TEXT,
    status VARCHAR(50) NOT NULL DEFAULT 'Pending',
    geom GEOMETRY(Point, 4326) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_complaint_status CHECK (status IN ('Pending', 'Assigned', 'Resolved', 'Closed'))
);

-- -----------------------------------------------------
-- Schema: Smart Infrastructure & Digital Twin Elements
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS infrastructure (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    district_id UUID NOT NULL REFERENCES districts(id),
    type VARCHAR(50) NOT NULL,
    name VARCHAR(150) NOT NULL,
    geom GEOMETRY(Geometry, 4326) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS iot_devices (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    district_id UUID NOT NULL REFERENCES districts(id),
    mac_address VARCHAR(17) UNIQUE NOT NULL,
    device_name VARCHAR(100) NOT NULL,
    status VARCHAR(30) DEFAULT 'Online',
    geom GEOMETRY(Point, 4326) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sensors (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    device_id UUID NOT NULL REFERENCES iot_devices(id) ON DELETE CASCADE,
    sensor_type VARCHAR(50) NOT NULL,
    unit VARCHAR(10) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- -----------------------------------------------------
-- Schema: Notifications & Documents
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS notifications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(150) NOT NULL,
    message TEXT NOT NULL,
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS documents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    project_id UUID REFERENCES projects(id) ON DELETE SET NULL,
    title VARCHAR(200) NOT NULL,
    s3_url VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- -----------------------------------------------------
-- Spatially-Aware GIS & GIST Indexing Strategy
-- -----------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_districts_geom ON districts USING GIST(boundary);
CREATE INDEX IF NOT EXISTS idx_projects_geom ON projects USING GIST(geom);
CREATE INDEX IF NOT EXISTS idx_complaints_geom ON complaints USING GIST(geom);
CREATE INDEX IF NOT EXISTS idx_infrastructure_geom ON infrastructure USING GIST(geom);
CREATE INDEX IF NOT EXISTS idx_iot_devices_geom ON iot_devices USING GIST(geom);
```

---

## 5. Audit Logging Architecture

To comply with strict security audits, database modifications are automatically logged via system triggers:

```sql
CREATE SCHEMA IF NOT EXISTS audit;

CREATE TABLE audit.database_mutation_logs (
    id BIGSERIAL PRIMARY KEY,
    table_name VARCHAR(100) NOT NULL,
    action_type VARCHAR(10) NOT NULL,
    row_id UUID NOT NULL,
    old_data JSONB,
    new_data JSONB,
    performed_by VARCHAR(100) DEFAULT CURRENT_USER,
    changed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Audit Trigger Function
CREATE OR REPLACE FUNCTION audit.log_db_mutation()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO audit.database_mutation_logs (table_name, action_type, row_id, old_data, new_data)
    VALUES (
        TG_TABLE_NAME,
        TG_OP,
        COALESCE(NEW.id, OLD.id),
        CASE WHEN TG_OP IN ('UPDATE', 'DELETE') THEN to_jsonb(OLD) ELSE NULL END,
        CASE WHEN TG_OP IN ('INSERT', 'UPDATE') THEN to_jsonb(NEW) ELSE NULL END
    );
    RETURN COALESCE(NEW, OLD);
END;
$$ LANGUAGE plpgsql;

-- Bind Trigger Example (Projects)
CREATE OR REPLACE TRIGGER trg_audit_projects
AFTER INSERT OR UPDATE OR DELETE ON projects
FOR EACH ROW EXECUTE FUNCTION audit.log_db_mutation();
```

---

## 6. Query Optimization Strategy

1. **GIST Spatial Indexes**: Enforces multi-dimensional bounding volume searches on boundaries and points, optimizing coordinate scans.
2. **Partial Indexes**: Focuses index sizes only on active data layers:
   ```sql
   CREATE INDEX IF NOT EXISTS idx_active_users ON users(email) WHERE is_active = TRUE;
   ```
3. **Hypertable Partitioning**: Speeds up IoT telemetry lookup paths by skipping scans on historic time partitions.

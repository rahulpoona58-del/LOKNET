-- ========================================================
-- LOKNET INITIAL POSTGRESQL SCHEMA WITH POSTGIS & TIMESCALEDB
-- ========================================================

-- Enable Geospatial Extentions
CREATE EXTENSION IF NOT EXISTS postgis;

-- Create Custom ENUM Types
CREATE TYPE user_role AS ENUM (
  'CITIZEN',
  'GOVERNMENT_DEPARTMENT',
  'NGO',
  'RESEARCHER',
  'ADMINISTRATOR',
  'DEVELOPER',
  'MODERATOR'
);

CREATE TYPE project_status AS ENUM (
  'PROPOSED',
  'TENDERED',
  'ACTIVE',
  'COMPLETED',
  'DELAYED'
);

CREATE TYPE complaint_category AS ENUM (
  'WATER',
  'ELECTRICITY',
  'TRAFFIC',
  'WASTE',
  'ROADS',
  'DISASTER'
);

CREATE TYPE complaint_status AS ENUM (
  'SUBMITTED',
  'ASSIGNED',
  'IN_RESOLVING',
  'RESOLVED',
  'REJECTED'
);

CREATE TYPE media_type AS ENUM (
  'IMAGE',
  'VIDEO',
  'DOCUMENT'
);

-- 1. Users Table (With Soft Delete support)
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  full_name VARCHAR(255) NOT NULL,
  role user_role NOT NULL DEFAULT 'CITIZEN',
  is_verified BOOLEAN DEFAULT FALSE,
  two_factor_enabled BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  deleted_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_users_email_active ON users (email) WHERE deleted_at IS NULL;

-- 2. Sessions Table (Redis handles active; Postgres stores logs)
CREATE TABLE sessions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  device_info VARCHAR(510),
  ip_address VARCHAR(45),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  expires_at TIMESTAMP WITH TIME ZONE NOT NULL
);

-- 3. Government Announcements
CREATE TABLE announcements (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR(510) NOT NULL,
  ministry VARCHAR(255) NOT NULL,
  announced_date DATE NOT NULL,
  source_url VARCHAR(1024),
  details TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Projects Table (PostGIS Enabled)
CREATE TABLE projects (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR(255) NOT NULL,
  description TEXT,
  announcement_id UUID REFERENCES announcements(id) ON DELETE SET NULL,
  department_id UUID,
  current_progress_percent INT DEFAULT 0 CHECK (current_progress_percent BETWEEN 0 AND 100),
  status project_status NOT NULL DEFAULT 'PROPOSED',
  geom GEOMETRY(Geometry, 4326), -- Supports Points/Polygons in WGS84
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  deleted_at TIMESTAMP WITH TIME ZONE
);

-- Spatial GIST Index for geographic project lookups
CREATE INDEX idx_projects_geom ON projects USING GIST (geom);

-- 5. Budgets Table (Normalization: Mapped to Projects)
CREATE TABLE budgets (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
  allocated_amount DECIMAL(15, 2) NOT NULL,
  spent_amount DECIMAL(15, 2) NOT NULL DEFAULT 0.00,
  currency VARCHAR(10) DEFAULT 'INR',
  financial_year VARCHAR(10) NOT NULL,
  auditor_remarks TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 6. Project Milestones
CREATE TABLE project_milestones (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
  title VARCHAR(255) NOT NULL,
  target_date DATE NOT NULL,
  completed_date DATE,
  status VARCHAR(50) DEFAULT 'PENDING'
);

-- 7. Complaints (Citizen feedback)
CREATE TABLE complaints (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  citizen_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  title VARCHAR(255) NOT NULL,
  description TEXT NOT NULL,
  category complaint_category NOT NULL,
  status complaint_status NOT NULL DEFAULT 'SUBMITTED',
  geom GEOMETRY(Point, 4326), -- Point coordinates of issue
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  deleted_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_complaints_geom ON complaints USING GIST (geom);

-- 8. Evidence Tables (Both Citizen and Official)
CREATE TABLE citizen_evidence (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  complaint_id UUID NOT NULL REFERENCES complaints(id) ON DELETE CASCADE,
  submitted_by UUID NOT NULL REFERENCES users(id),
  media_url VARCHAR(1024) NOT NULL,
  file_type media_type NOT NULL,
  geom GEOMETRY(Point, 4326), -- Photo GPS coords
  hash VARCHAR(64) NOT NULL, -- SHA-256 integrity hash
  timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE official_evidence (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
  submitted_by UUID NOT NULL REFERENCES users(id),
  media_url VARCHAR(1024) NOT NULL,
  file_type media_type NOT NULL,
  hash VARCHAR(64) NOT NULL,
  timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 9. AI Summaries Table (Aggregates the comparisons)
CREATE TABLE ai_summaries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  target_id UUID NOT NULL, -- References project or complaint
  target_type VARCHAR(50) NOT NULL, -- 'PROJECT' or 'COMPLAINT'
  summary_text TEXT NOT NULL,
  confidence_score DECIMAL(5, 2) CHECK (confidence_score BETWEEN 0.00 AND 100.00),
  anomalies_detected JSONB,
  last_updated TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 10. Geofences (For emergency/hazard alerts)
CREATE TABLE geofences (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR(255) NOT NULL,
  geom GEOMETRY(Polygon, 4326),
  category VARCHAR(50) NOT NULL, -- 'HAZARD', 'MUNICIPAL'
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_geofences_geom ON geofences USING GIST (geom);

-- 11. IoT Sensors metadata
CREATE TABLE iot_sensors (
  id VARCHAR(255) PRIMARY KEY,
  type VARCHAR(50) NOT NULL, -- 'AIR_QUALITY', 'WATER_LEVEL'
  name VARCHAR(255) NOT NULL,
  status VARCHAR(50) DEFAULT 'ACTIVE',
  geom GEOMETRY(Point, 4326)
);

CREATE INDEX idx_iot_sensors_geom ON iot_sensors USING GIST (geom);

-- 12. IoT Telemetry (Time-series data for TimescaleDB)
CREATE TABLE iot_telemetry (
  sensor_id VARCHAR(255) NOT NULL,
  value DOUBLE PRECISION NOT NULL,
  unit VARCHAR(50) NOT NULL,
  timestamp TIMESTAMP WITH TIME ZONE NOT NULL
);

-- Convert to Hypertable (TimescaleDB engine)
SELECT create_hypertable('iot_telemetry', 'timestamp');

-- 13. Audit Trail Table
CREATE TABLE audit_trail (
  id BIGSERIAL PRIMARY KEY,
  table_name VARCHAR(255) NOT NULL,
  operation VARCHAR(50) NOT NULL,
  old_data JSONB,
  new_data JSONB,
  performed_by VARCHAR(255),
  timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Generic Audit Trigger Function
CREATE OR REPLACE FUNCTION log_audit_trail()
RETURNS TRIGGER AS $$
BEGIN
  INSERT INTO audit_trail (table_name, operation, old_data, new_data, performed_by)
  VALUES (
    TG_TABLE_NAME,
    TG_OP,
    CASE WHEN TG_OP IN ('UPDATE', 'DELETE') THEN to_jsonb(OLD) ELSE NULL END,
    CASE WHEN TG_OP IN ('INSERT', 'UPDATE') THEN to_jsonb(NEW) ELSE NULL END,
    current_setting('loknet.current_user_id', true)
  );
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Bind Audit Triggers to critical tables
CREATE TRIGGER audit_users
  AFTER INSERT OR UPDATE OR DELETE ON users
  FOR EACH ROW EXECUTE FUNCTION log_audit_trail();

CREATE TRIGGER audit_projects
  AFTER INSERT OR UPDATE OR DELETE ON projects
  FOR EACH ROW EXECUTE FUNCTION log_audit_trail();

CREATE TRIGGER audit_complaints
  AFTER INSERT OR UPDATE OR DELETE ON complaints
  FOR EACH ROW EXECUTE FUNCTION log_audit_trail();

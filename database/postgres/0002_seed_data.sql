-- ========================================================
-- LOKNET SEED DATA SCRIPT
-- ========================================================

-- Seed Core Users (Password is 'loknet_mock_password' hashed)
INSERT INTO users (id, email, password_hash, full_name, role, is_verified) VALUES
('a0000000-0000-0000-0000-000000000001', 'admin@loknet.gov', '$2b$12$KkQ12PzR0V1vE8m1E8m1EuU1vE8m1E8m1EuU1vE8m1E8m1EuU1vE8', 'LOKNET Administrator', 'ADMINISTRATOR', TRUE),
('c0000000-0000-0000-0000-000000000001', 'citizen.rahul@loknet.net', '$2b$12$KkQ12PzR0V1vE8m1E8m1EuU1vE8m1E8m1EuU1vE8m1E8m1EuU1vE8', 'Rahul Kumar', 'CITIZEN', TRUE),
('d0000000-0000-0000-0000-000000000001', 'bbmp.officer@bengaluru.gov', '$2b$12$KkQ12PzR0V1vE8m1E8m1EuU1vE8m1E8m1EuU1vE8m1E8m1EuU1vE8', 'BBMP Executive Engineer', 'GOVERNMENT_DEPARTMENT', TRUE),
('n0000000-0000-0000-0000-000000000001', 'ngo.active@loknet.org', '$2b$12$KkQ12PzR0V1vE8m1E8m1EuU1vE8m1E8m1EuU1vE8m1E8m1EuU1vE8', 'Save Bengaluru NGO', 'NGO', TRUE),
('r0000000-0000-0000-0000-000000000001', 'iisc.research@edu.in', '$2b$12$KkQ12PzR0V1vE8m1E8m1EuU1vE8m1E8m1EuU1vE8m1E8m1EuU1vE8', 'IISc Environment Team', 'RESEARCHER', TRUE);

-- Seed Announcements
INSERT INTO announcements (id, title, ministry, announced_date, source_url, details) VALUES
('b0000000-0000-0000-0000-000000000001', 'Silk Board Flyover Phase 2 Grid Upgrade', 'Urban Development Department, Karnataka', '2026-01-15', 'https://karnataka.gov.in/news/silkboard-flyover', 'Announcement of infrastructural widening and high-capacity electrical layout installations surrounding the Silk Board junction.'),
('b0000000-0000-0000-0000-000000000002', 'Cauvery Water Supply Phase V Expansion', 'Ministry of Water Resources, Karnataka', '2026-02-10', 'https://karnataka.gov.in/news/cauvery-phase5', 'Announcing pipeline connections to outer ring road villages to provide clean drinking water to over 1.2 million citizens.');

-- Seed Projects (PostGIS point/polygon geometries located in Bengaluru, India)
INSERT INTO projects (id, title, description, announcement_id, department_id, current_progress_percent, status, geom) VALUES
('p0000000-0000-0000-0000-000000000001', 'Silk Board Flyover Connection Grid', 'Widening and grid laying work to integrate traffic loops.', 'b0000000-0000-0000-0000-000000000001', 'd0000000-0000-0000-0000-000000000001', 45, 'ACTIVE', ST_GeomFromText('POINT(77.6244 12.9176)', 4326)),
('p0000000-0000-0000-0000-000000000002', 'Cauvery Water Pipeline - ORR Section', 'Underground laying of 1000mm pipeline along Outer Ring Road.', 'b0000000-0000-0000-0000-000000000002', 'd0000000-0000-0000-0000-000000000001', 20, 'ACTIVE', ST_GeomFromText('LINESTRING(77.6346 12.9244, 77.6546 12.9344)', 4326));

-- Seed Budgets (Normalized & Mapped to Projects)
INSERT INTO budgets (id, project_id, allocated_amount, spent_amount, financial_year, auditor_remarks) VALUES
('d1000000-0000-0000-0000-000000000001', 'p0000000-0000-0000-0000-000000000001', 85000000.00, 32000000.00, '2026-2027', 'Audited expense receipts verify raw material and concrete billing.'),
('d1000000-0000-0000-0000-000000000002', 'p0000000-0000-0000-0000-000000000002', 150000000.00, 30000000.00, '2026-2027', 'Fund deployment corresponds to excavation contractor timelines.');

-- Seed Milestones
INSERT INTO project_milestones (project_id, title, target_date, completed_date, status) VALUES
('p0000000-0000-0000-0000-000000000001', 'Excavation & Pillar Foundation', '2026-04-30', '2026-05-10', 'COMPLETED'),
('p0000000-0000-0000-0000-000000000001', 'Segment Casting & Decking', '2026-09-30', NULL, 'IN_PROGRESS'),
('p0000000-0000-0000-0000-000000000002', 'Soil Testing & Trench Excavation', '2026-05-15', '2026-05-20', 'COMPLETED'),
('p0000000-0000-0000-0000-000000000002', 'Welding and Pipe Placement', '2026-12-01', NULL, 'PENDING');

-- Seed Complaints
INSERT INTO complaints (id, citizen_id, title, description, category, status, geom) VALUES
('e0000000-0000-0000-0000-000000000001', 'c0000000-0000-0000-0000-000000000001', 'Water Leakage Near Silk Board Metro Pillar 14', 'Massive clean drinking water pipe rupture spreading onto public road.', 'WATER', 'SUBMITTED', ST_GeomFromText('POINT(77.6234 12.9186)', 4326));

-- Seed Evidence
INSERT INTO citizen_evidence (complaint_id, submitted_by, media_url, file_type, geom, hash) VALUES
('e0000000-0000-0000-0000-000000000001', 'c0000000-0000-0000-0000-000000000001', 'https://loknet-assets.s3.ap-south-1.amazonaws.com/evidence/leakage_silkboard.jpg', 'IMAGE', ST_GeomFromText('POINT(77.6235 12.9185)', 4326), 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855');

-- Seed AI Summaries
INSERT INTO ai_summaries (target_id, target_type, summary_text, confidence_score, anomalies_detected) VALUES
('p0000000-0000-0000-0000-000000000001', 'PROJECT', 'Silk Board upgrade shows milestone alignment. Excavation completed with 10 days delay. Financial spent is within 38% vs 45% progress.', 92.50, '{"delay_days": 10, "budget_deviation": -7.00}'),
('e0000000-0000-0000-0000-000000000001', 'COMPLAINT', 'Citizen evidence confirms clean water leakage. Proximity to Metro construction site indicates potential pipeline intersection anomaly.', 88.00, '{"infrastructure_intersection": true}');

-- Seed Geofences (Bengaluru hazard zones)
INSERT INTO geofences (name, geom, category) VALUES
('Outer Ring Road Construction Geofence', ST_GeomFromText('POLYGON((77.6100 12.9000, 77.6600 12.9000, 77.6600 12.9500, 77.6100 12.9500, 77.6100 12.9000))', 4326), 'CONSTRUCTION');

-- Seed IoT Sensors Metadata
INSERT INTO iot_sensors (id, type, name, status, geom) VALUES
('sensor-aqi-silkboard', 'AIR_QUALITY', 'Silk Board Crossing AQI Monitor', 'ACTIVE', ST_GeomFromText('POINT(77.6244 12.9176)', 4326)),
('sensor-water-orr', 'WATER_LEVEL', 'ORR Mainline Flow Telemetry', 'ACTIVE', ST_GeomFromText('POINT(77.6346 12.9244)', 4326));

-- Seed IoT Telemetry (Time-series data)
INSERT INTO iot_telemetry (sensor_id, value, unit, timestamp) VALUES
('sensor-aqi-silkboard', 142.0, 'AQI', NOW() - INTERVAL '1 hour'),
('sensor-aqi-silkboard', 155.0, 'AQI', NOW()),
('sensor-water-orr', 450.0, 'L/S', NOW() - INTERVAL '1 hour'),
('sensor-water-orr', 435.0, 'L/S', NOW());

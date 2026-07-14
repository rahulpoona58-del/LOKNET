import datetime
from sqlalchemy import Column, String, Float, DateTime, Integer, Boolean, ForeignKey, JSON
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class DbTrafficSensor(Base):
    __tablename__ = "traffic_sensors"
    id = Column(String, primary_key=True, index=True)
    road_segment = Column(String, nullable=False, index=True)
    flow_rate = Column(Integer, default=0) # Vehicles per min
    average_speed = Column(Float, default=40.0) # kph
    last_updated = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class DbTrafficEvent(Base):
    __tablename__ = "traffic_events"
    id = Column(String, primary_key=True, index=True)
    description = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    severity = Column(String, default="MEDIUM") # LOW, MEDIUM, HIGH, CRITICAL
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbTransitLine(Base):
    __tablename__ = "transit_lines"
    id = Column(String, primary_key=True, index=True)
    line_name = Column(String, unique=True, nullable=False) # e.g. "Green Line Metro"
    vehicle_type = Column(String, nullable=False) # BUS, METRO, TRAIN
    status = Column(String, default="NORMAL") # NORMAL, DELAYED, SUSPENDED

class DbTrafficSignal(Base):
    __tablename__ = "traffic_signals"
    id = Column(String, primary_key=True, index=True)
    intersection_name = Column(String, nullable=False)
    current_state = Column(String, default="GREEN") # RED, YELLOW, GREEN
    green_duration_seconds = Column(Integer, default=30)

# ==========================================
# WATER INTELLIGENCE MODULE SCHEMAS
# ==========================================
class DbWaterReservoir(Base):
    __tablename__ = "water_reservoirs"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    water_level_meters = Column(Float, default=0.0)
    capacity_liters = Column(Float, nullable=False)
    last_updated = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class DbWaterSensor(Base):
    __tablename__ = "water_sensors"
    id = Column(String, primary_key=True, index=True)
    sensor_type = Column(String, nullable=False, index=True) # PRESSURE, PH_QUALITY, FLOW_RATE, TURBIDITY
    value = Column(Float, nullable=False)
    unit = Column(String, nullable=False)
    status = Column(String, default="NORMAL") # NORMAL, LEAKAGE_ALERT, CRITICAL
    last_updated = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class DbWaterPipeline(Base):
    __tablename__ = "water_pipelines"
    id = Column(String, primary_key=True, index=True)
    segment_name = Column(String, nullable=False)
    start_latitude = Column(Float, nullable=False)
    start_longitude = Column(Float, nullable=False)
    end_latitude = Column(Float, nullable=False)
    end_longitude = Column(Float, nullable=False)

# ==========================================
# SMART ELECTRICITY MODULE SCHEMAS
# ==========================================
class DbPowerSubstation(Base):
    __tablename__ = "power_substations"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    load_mw = Column(Float, default=0.0)
    capacity_mw = Column(Float, nullable=False)
    last_updated = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class DbGridTransformer(Base):
    __tablename__ = "grid_transformers"
    id = Column(String, primary_key=True, index=True)
    substation_id = Column(String, ForeignKey("power_substations.id", ondelete="CASCADE"), nullable=False)
    temperature_celsius = Column(Float, default=40.0)
    load_kva = Column(Float, default=0.0)
    status = Column(String, default="NORMAL") # NORMAL, OVERLOADED, OUTAGE
    last_updated = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class DbSmartMeter(Base):
    __tablename__ = "smart_meters"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    current_reading_kwh = Column(Float, default=0.0)
    last_updated = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

# ==========================================
# HEALTHCARE INTELLIGENCE MODULE SCHEMAS
# ==========================================
class DbHospital(Base):
    __tablename__ = "hospitals"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    total_beds = Column(Integer, default=0)
    available_beds = Column(Integer, default=0)
    available_icu = Column(Integer, default=0)

class DbAmbulance(Base):
    __tablename__ = "ambulances"
    id = Column(String, primary_key=True, index=True)
    plate_number = Column(String, unique=True, nullable=False)
    current_latitude = Column(Float, nullable=False)
    current_longitude = Column(Float, nullable=False)
    status = Column(String, default="AVAILABLE") # AVAILABLE, BUSY

class DbDiseaseRecord(Base):
    __tablename__ = "disease_records"
    id = Column(String, primary_key=True, index=True)
    disease_name = Column(String, nullable=False, index=True)
    cases_count = Column(Integer, default=1)
    postal_code = Column(String, nullable=False, index=True)
    reported_date = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# EDUCATION INTELLIGENCE MODULE SCHEMAS
# ==========================================
class DbSchool(Base):
    __tablename__ = "schools"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    level = Column(String, default="PRIMARY") # PRIMARY, SECONDARY, HIGHER
    student_count = Column(Integer, default=0)
    teacher_count = Column(Integer, default=0)

class DbSchoolMetrics(Base):
    __tablename__ = "school_metrics"
    school_id = Column(String, ForeignKey("schools.id", ondelete="CASCADE"), primary_key=True)
    academic_year = Column(String, primary_key=True)
    attendance_rate = Column(Float, default=90.0)
    pass_rate = Column(Float, default=85.0)

# ==========================================
# SUSTAINABILITY INTELLIGENCE MODULE SCHEMAS
# ==========================================
class DbAQISensor(Base):
    __tablename__ = "aqi_sensors"
    id = Column(String, primary_key=True, index=True)
    location_name = Column(String, nullable=False)
    aqi_value = Column(Integer, default=50) # 0 to 500
    co2_ppm = Column(Float, default=400.0)
    pm25 = Column(Float, default=12.0)
    last_updated = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class DbGreenCover(Base):
    __tablename__ = "green_covers"
    id = Column(String, primary_key=True, index=True)
    ward_id = Column(String, nullable=False, index=True)
    tree_count = Column(Integer, default=100)
    canopy_percentage = Column(Float, default=15.0)
    last_updated = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class DbSDGTarget(Base):
    __tablename__ = "sdg_targets"
    id = Column(String, primary_key=True, index=True)
    goal_number = Column(Integer, nullable=False, index=True)
    target_description = Column(String, nullable=False)
    current_value = Column(Float, default=0.0)
    target_value = Column(Float, nullable=False)

# ==========================================
# DISASTER MANAGEMENT MODULE SCHEMAS
# ==========================================
class DbDisasterIncident(Base):
    __tablename__ = "disaster_incidents"
    id = Column(String, primary_key=True, index=True)
    incident_type = Column(String, nullable=False, index=True) # FLOOD, FIRE, EARTHQUAKE, CYCLONE
    description = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    severity = Column(String, default="MEDIUM") # LOW, MEDIUM, HIGH, CRITICAL
    status = Column(String, default="ACTIVE") # ACTIVE, CONTAINED, RESOLVED
    reported_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbEmergencyShelter(Base):
    __tablename__ = "emergency_shelters"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    total_capacity = Column(Integer, default=0)
    occupied_count = Column(Integer, default=0)

class DbRescueTeam(Base):
    __tablename__ = "rescue_teams"
    id = Column(String, primary_key=True, index=True)
    team_name = Column(String, unique=True, nullable=False)
    current_latitude = Column(Float, nullable=False)
    current_longitude = Column(Float, nullable=False)
    status = Column(String, default="STANDBY") # STANDBY, DEPLOYED

# ==========================================
# IOT PLATFORM MODULE SCHEMAS
# ==========================================
class DbIoTDevice(Base):
    __tablename__ = "iot_devices"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    device_type = Column(String, nullable=False, index=True) # e.g. "AQI_SENSOR", "WATER_SENSOR", "SMART_METER"
    status = Column(String, default="ACTIVE") # ACTIVE, OFFLINE, MAINTENANCE
    firmware_version = Column(String, default="v1.0.0")
    last_ping = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class DbIoTAlert(Base):
    __tablename__ = "iot_alerts"
    id = Column(String, primary_key=True, index=True)
    device_id = Column(String, ForeignKey("iot_devices.id", ondelete="CASCADE"), nullable=False)
    trigger_value = Column(Float, nullable=False)
    status = Column(String, default="UNRESOLVED") # UNRESOLVED, RESOLVED
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# SMART WASTE MANAGEMENT MODULE SCHEMAS
# ==========================================
class DbSmartBin(Base):
    __tablename__ = "smart_bins"
    id = Column(String, primary_key=True, index=True)
    ward_id = Column(String, nullable=False, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    fill_level_percent = Column(Float, default=0.0)
    last_emptied = Column(DateTime, default=datetime.datetime.utcnow)

class DbWasteVehicle(Base):
    __tablename__ = "waste_vehicles"
    id = Column(String, primary_key=True, index=True)
    license_plate = Column(String, unique=True, nullable=False)
    current_latitude = Column(Float, nullable=False)
    current_longitude = Column(Float, nullable=False)
    status = Column(String, default="COLLECTING") # COLLECTING, INACTIVE

class DbRecyclingCenter(Base):
    __tablename__ = "recycling_centers"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    processed_tons = Column(Float, default=0.0)
    waste_type = Column(String, nullable=False)

# ==========================================
# SMART PARKING MODULE SCHEMAS
# ==========================================
class DbParkingZone(Base):
    __tablename__ = "parking_zones"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    hourly_rate = Column(Float, default=2.0)
    is_ev_enabled = Column(Boolean, default=False)
    is_disabled_only = Column(Boolean, default=False)

class DbParkingSpot(Base):
    __tablename__ = "parking_spots"
    id = Column(String, primary_key=True, index=True)
    zone_id = Column(String, ForeignKey("parking_zones.id", ondelete="CASCADE"), nullable=False)
    spot_number = Column(String, nullable=False)
    is_occupied = Column(Boolean, default=False)
    current_vehicle_plate = Column(String, nullable=True)

class DbParkingReservation(Base):
    __tablename__ = "parking_reservations"
    id = Column(String, primary_key=True, index=True)
    spot_id = Column(String, ForeignKey("parking_spots.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(String, nullable=False, index=True)
    start_time = Column(DateTime, default=datetime.datetime.utcnow)
    end_time = Column(DateTime, nullable=False)
    status = Column(String, default="ACTIVE") # ACTIVE, COMPLETED, CANCELLED

# ==========================================
# PUBLIC TRANSPORT PLATFORM MODULE SCHEMAS
# ==========================================
class DbTransitStation(Base):
    __tablename__ = "transit_stations"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    accessibility_ramp = Column(Boolean, default=True)

class DbTransitVehicle(Base):
    __tablename__ = "transit_vehicles"
    id = Column(String, primary_key=True, index=True)
    line_id = Column(String, ForeignKey("transit_lines.id", ondelete="CASCADE"), nullable=False)
    current_latitude = Column(Float, nullable=False)
    current_longitude = Column(Float, nullable=False)
    status = Column(String, default="ON_TIME") # ON_TIME, DELAYED
    passengers_count = Column(Integer, default=0)

# ==========================================
# EMERGENCY RESPONSE MODULE SCHEMAS
# ==========================================
class DbEmergencySOS(Base):
    __tablename__ = "emergency_sos"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    reported_at = Column(DateTime, default=datetime.datetime.utcnow)
    status = Column(String, default="ACTIVE") # ACTIVE, RESOLVED

class DbDispatchUnit(Base):
    __tablename__ = "dispatch_units"
    id = Column(String, primary_key=True, index=True)
    unit_type = Column(String, nullable=False, index=True) # POLICE, FIRE, AMBULANCE
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    status = Column(String, default="STANDBY") # STANDBY, DEPLOYED

# ==========================================
# REPORTS & BUSINESS INTELLIGENCE SCHEMAS
# ==========================================
class DbScheduledReport(Base):
    __tablename__ = "scheduled_reports"
    id = Column(String, primary_key=True, index=True)
    report_type = Column(String, nullable=False, index=True) # FINANCIAL, INFRASTRUCTURE, ENVIRONMENT
    cron_expression = Column(String, nullable=False)
    recipient_email = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# MEDIA & EVIDENCE SCHEMAS
# ==========================================
class DbMediaEvidence(Base):
    __tablename__ = "media_evidences"
    id = Column(String, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    file_type = Column(String, nullable=False, index=True) # IMAGE, VIDEO, AUDIO
    file_path = Column(String, nullable=False)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    metadata_exif_json = Column(JSON, nullable=True)
    linked_entity_id = Column(String, nullable=True, index=True) # e.g. complaint_id or incident_id
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# INFRASTRUCTURE ASSET SCHEMAS
# ==========================================
class DbInfrastructureAsset(Base):
    __tablename__ = "infrastructure_assets"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False, index=True) # e.g. ROAD, BRIDGE, WATER_PIPE, TRANSFORMER
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    health_score = Column(Float, default=100.0) # 0 to 100
    status = Column(String, default="ACTIVE", index=True) # ACTIVE, MAINTENANCE, RETIRED
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DbAssetMaintenanceLog(Base):
    __tablename__ = "asset_maintenance_logs"
    id = Column(String, primary_key=True, index=True)
    asset_id = Column(String, ForeignKey("infrastructure_assets.id", ondelete="CASCADE"), nullable=False)
    maintenance_description = Column(String, nullable=False)
    cost = Column(Float, default=0.0)
    scheduled_date = Column(DateTime, nullable=False)
    completed_date = Column(DateTime, nullable=True)

# ==========================================
# ROAD INTELLIGENCE SCHEMAS
# ==========================================
class DbRoadTriageLog(Base):
    __tablename__ = "road_triage_logs"
    id = Column(String, primary_key=True, index=True)
    asset_id = Column(String, ForeignKey("infrastructure_assets.id", ondelete="CASCADE"), nullable=False)
    pothole_count = Column(Integer, default=0)
    damage_rating = Column(Float, default=0.0) # Scale 0 to 5
    repair_priority = Column(String, default="LOW", index=True) # LOW, MEDIUM, HIGH, CRITICAL
    logged_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# PROPERTY & LAND INTELLIGENCE SCHEMAS
# ==========================================
class DbLandParcel(Base):
    __tablename__ = "land_parcels"
    id = Column(String, primary_key=True, index=True)
    parcel_number = Column(String, unique=True, nullable=False, index=True)
    owner_name = Column(String, nullable=False)
    land_use_type = Column(String, default="RESIDENTIAL", index=True) # RESIDENTIAL, COMMERCIAL, INDUSTRIAL, AGRICULTURAL
    zoning_class = Column(String, default="R-1", index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    area_sqft = Column(Float, default=1200.0)
    tax_assessment_value = Column(Float, default=0.0)

# ==========================================
# URBAN PLANNING & ZONING SCHEMAS
# ==========================================
class DbZoningRegulation(Base):
    __tablename__ = "zoning_regulations"
    id = Column(String, primary_key=True, index=True)
    zoning_class = Column(String, unique=True, nullable=False, index=True) # e.g. R-1, C-2, I-1
    max_far = Column(Float, default=2.5) # Floor Area Ratio
    height_limit_meters = Column(Float, default=15.0)
    description = Column(String, nullable=True)

class DbBuildingPermission(Base):
    __tablename__ = "building_permissions"
    id = Column(String, primary_key=True, index=True)
    applicant_name = Column(String, nullable=False)
    parcel_number = Column(String, ForeignKey("land_parcels.parcel_number", ondelete="CASCADE"), nullable=False)
    proposed_built_up_area_sqft = Column(Float, nullable=False)
    far_computed = Column(Float, nullable=False)
    status = Column(String, default="PENDING", index=True) # PENDING, APPROVED, REJECTED
    applied_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# PUBLIC SAFETY SCHEMAS
# ==========================================
class DbSafetyIncident(Base):
    __tablename__ = "safety_incidents"
    id = Column(String, primary_key=True, index=True)
    category = Column(String, nullable=False, index=True) # e.g. HARASSMENT, MISSING_PERSON, RISK_ZONE
    description = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    status = Column(String, default="OPEN", index=True) # OPEN, INVESTIGATING, RESOLVED
    reported_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# TOURISM & HERITAGE SCHEMAS
# ==========================================
class DbTouristAttraction(Base):
    __tablename__ = "tourist_attractions"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    attraction_type = Column(String, nullable=False, index=True) # e.g. HERITAGE_SITE, MUSEUM, PARK, HOTEL, RESTAURANT
    description = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    entry_fee = Column(Float, default=0.0)
    visitor_count = Column(Integer, default=0)

# ==========================================
# AGRICULTURE & RURAL INTELLIGENCE SCHEMAS
# ==========================================
class DbFarmRegistry(Base):
    __tablename__ = "farm_registries"
    id = Column(String, primary_key=True, index=True)
    farmer_name = Column(String, nullable=False)
    crop_type = Column(String, nullable=False, index=True) # e.g. WHEAT, RICE, MAIZE
    area_acres = Column(Float, default=1.0)
    soil_health_score = Column(Float, default=80.0) # 0 to 100
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    registered_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# RENEWABLE ENERGY SCHEMAS
# ==========================================
class DbRenewablePlant(Base):
    __tablename__ = "renewable_plants"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    plant_type = Column(String, nullable=False, index=True) # SOLAR, WIND, ROOFTOP_SOLAR, BATTERY_STORAGE
    capacity_mw = Column(Float, nullable=False)
    generation_mw = Column(Float, default=0.0)
    battery_level_percent = Column(Float, default=100.0)
    status = Column(String, default="ACTIVE", index=True) # ACTIVE, MAINTENANCE, OFFLINE

class DbEVChargingStation(Base):
    __tablename__ = "ev_charging_stations"
    id = Column(String, primary_key=True, index=True)
    station_name = Column(String, nullable=False)
    total_chargers = Column(Integer, default=4)
    occupied_chargers = Column(Integer, default=0)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

# ==========================================
# CLIMATE INTELLIGENCE SCHEMAS
# ==========================================
class DbClimateRecord(Base):
    __tablename__ = "climate_records"
    id = Column(String, primary_key=True, index=True)
    temperature_celsius = Column(Float, nullable=False)
    rainfall_mm = Column(Float, default=0.0)
    co2_ppm = Column(Float, default=415.0)
    humidity_percent = Column(Float, default=60.0)
    logged_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# DRONE OPERATIONS SCHEMAS
# ==========================================
class DbDroneFleet(Base):
    __tablename__ = "drone_fleets"
    id = Column(String, primary_key=True, index=True)
    drone_name = Column(String, nullable=False)
    battery_level_percent = Column(Float, default=100.0)
    status = Column(String, default="STANDBY", index=True) # STANDBY, FLYING, MAINTENANCE
    current_latitude = Column(Float, nullable=False)
    current_longitude = Column(Float, nullable=False)

class DbDroneFlightLog(Base):
    __tablename__ = "drone_flight_logs"
    id = Column(String, primary_key=True, index=True)
    drone_id = Column(String, ForeignKey("drone_fleets.id", ondelete="CASCADE"), nullable=False)
    mission_type = Column(String, nullable=False, index=True) # e.g. DISASTER_ASSESSMENT, INFRASTRUCTURE_INSPECTION
    status = Column(String, default="PLANNED", index=True) # PLANNED, ACTIVE, COMPLETED
    waypoints_json = Column(JSON, nullable=True) # GeoJSON points
    logged_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# SATELLITE INTELLIGENCE SCHEMAS
# ==========================================
class DbSatelliteCatalog(Base):
    __tablename__ = "satellite_catalogs"
    id = Column(String, primary_key=True, index=True)
    tile_name = Column(String, nullable=False, index=True) # e.g. "T43PGR"
    cloud_cover_percentage = Column(Float, default=0.0)
    ndvi_vegetation_index = Column(Float, default=0.45) # Normalized Difference Vegetation Index
    image_url = Column(String, nullable=False)
    captured_at = Column(DateTime, default=datetime.datetime.utcnow)

# ==========================================
# PREDICTIVE MAINTENANCE SCHEMAS
# ==========================================

class DbMaintenanceAsset(Base):
    __tablename__ = "maintenance_assets"
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False, index=True) # e.g. VALVE, TRANSFORMER, PUMP
    installed_date = Column(DateTime, default=datetime.datetime.utcnow)
    health_rating_percent = Column(Float, default=100.0)
    last_inspected = Column(DateTime, default=datetime.datetime.utcnow)

class DbWorkOrder(Base):
    __tablename__ = "work_orders"
    id = Column(String, primary_key=True, index=True)
    asset_id = Column(String, ForeignKey("maintenance_assets.id", ondelete="CASCADE"), nullable=False)
    task_title = Column(String, nullable=False)
    assigned_technician = Column(String, nullable=False)
    scheduled_date = Column(DateTime, nullable=False)
    status = Column(String, default="PLANNED") # PLANNED, IN_PROGRESS, COMPLETED


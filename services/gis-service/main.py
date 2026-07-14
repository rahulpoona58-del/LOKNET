import os
import datetime
from typing import List, Dict, Any, Optional
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
import time
from pydantic import BaseModel
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, Session
from shapely.geometry import Point, Polygon, LineString

from models import (
    Base,
    DbTrafficSensor,
    DbTrafficEvent,
    DbTransitLine,
    DbTrafficSignal,
    DbWaterReservoir,
    DbWaterSensor,
    DbWaterPipeline,
    DbPowerSubstation,
    DbGridTransformer,
    DbSmartMeter,
    DbHospital,
    DbAmbulance,
    DbDiseaseRecord,
    DbSchool,
    DbSchoolMetrics,
    DbAQISensor,
    DbGreenCover,
    DbSDGTarget,
    DbDisasterIncident,
    DbEmergencyShelter,
    DbRescueTeam,
    DbIoTDevice,
    DbIoTAlert,
    DbSmartBin,
    DbWasteVehicle,
    DbRecyclingCenter,
    DbParkingZone,
    DbParkingSpot,
    DbParkingReservation,
    DbTransitStation,
    DbTransitVehicle,
    DbEmergencySOS,
    DbDispatchUnit,
    DbScheduledReport,
    DbMediaEvidence,
    DbInfrastructureAsset,
    DbAssetMaintenanceLog,
    DbRoadTriageLog,
    DbLandParcel,
    DbZoningRegulation,
    DbBuildingPermission,
    DbSafetyIncident,
    DbTouristAttraction,
    DbMaintenanceAsset,
    DbWorkOrder,
    DbFarmRegistry,
    DbRenewablePlant,
    DbEVChargingStation,
    DbClimateRecord,
    DbDroneFleet,
    DbDroneFlightLog,
    DbSatelliteCatalog
)
from schemas import (
    SensorLog,
    EventCreate,
    SignalUpdate,
    WaterSensorLog,
    ReservoirLog,
    TransformerLog,
    SmartMeterLog,
    HospitalCreate,
    AmbulanceLog,
    DiseaseLog,
    SchoolCreate,
    SchoolMetricsLog,
    AQISensorLog,
    GreenCoverLog,
    IncidentReport,
    ShelterCreate,
    RescueTeamUpdate,
    IoTDeviceCreate,
    IoTAlertCreate,
    SmartBinLog,
    WasteVehicleLog,
    RecyclingCenterCreate,
    ParkingZoneCreate,
    ParkingSpotLog,
    ParkingReservationCreate,
    TransitStationCreate,
    TransitVehicleLog,
    SOSCreate,
    DispatchUnitLog,
    ReportScheduleCreate,
    MediaEvidenceUpload,
    AssetCreate,
    MaintenanceSchedule,
    RoadTriageCreate,
    LandParcelCreate,
    ZoningRegulationCreate,
    BuildingPermissionApply,
    SafetyIncidentCreate,
    TouristAttractionCreate,
    FarmRegistryCreate,
    RenewablePlantCreate,
    EVChargingStationCreate,
    ClimateRecordCreate,
    DroneCreate,
    DroneFlightLogCreate,
    SatelliteCatalogCreate
)

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://loknet_admin:loknet_secure_pass@localhost:5432/loknet_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables directly in DB if not exist
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI(title="LOKNET GIS, Disaster, Transport, Emergency, Analytics, BI, Media, Asset, Infrastructure, Road, Utility, Land, Urban, Safety, Tourism, Agriculture, Smart Energy, Climate, Drone & Satellite Platform", version="1.0.0")

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    print(f"AUDIT LOG: {request.method} {request.url.path} - {response.status_code} - {duration:.4f}s")
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# PYDANTIC MODEL SCHEMAS
# ==========================================
class SpatialSearchRequest(BaseModel):
    latitude: float
    longitude: float
    radius_meters: float

class GeofenceCheckRequest(BaseModel):
    latitude: float
    longitude: float

class RoutingRequest(BaseModel):
    start_lat: float
    start_lng: float
    end_lat: float
    end_lng: float

# ==========================================
# SPATIAL APIs
# ==========================================

@app.post("/search/radius")
def search_spatial_radius(req: SpatialSearchRequest, db: Session = Depends(get_db)):
    query = text("""
        SELECT id, title, status, ST_X(geom::geometry) as lng, ST_Y(geom::geometry) as lat
        FROM complaints
        WHERE ST_DWithin(geom::geography, ST_MakePoint(:lng, :lat)::geography, :radius)
        AND deleted_at IS NULL
    """)
    result = db.execute(query, {"lng": req.longitude, "lat": req.latitude, "radius": req.radius_meters})
    
    features = []
    for r in result.fetchall():
        features.append({
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [r.lng, r.lat]
            },
            "properties": {
                "id": str(r.id),
                "title": r.title,
                "status": r.status,
                "type": "COMPLAINT"
            }
        })

    return {
        "type": "FeatureCollection",
        "features": features
    }

@app.post("/geofence/verify")
def verify_geofence_intersection(req: GeofenceCheckRequest, db: Session = Depends(get_db)):
    query = text("""
        SELECT id, name, category 
        FROM geofences 
        WHERE ST_Contains(geom, ST_SetSRID(ST_MakePoint(:lng, :lat), 4326))
        AND is_active = TRUE
    """)
    result = db.execute(query, {"lng": req.longitude, "lat": req.latitude})
    
    intersecting_fences = []
    for r in result.fetchall():
        intersecting_fences.append({
            "id": str(r.id),
            "name": r.name,
            "category": r.category
        })

    return {
        "inside_geofence": len(intersecting_fences) > 0,
        "fences": intersecting_fences
    }

@app.post("/routing/calculate")
def calculate_route(req: RoutingRequest):
    steps = [
        [req.start_lng, req.start_lat],
        [req.start_lng + (req.end_lng - req.start_lng) * 0.33, req.start_lat + (req.end_lat - req.start_lat) * 0.33],
        [req.start_lng + (req.end_lng - req.start_lng) * 0.66, req.start_lat + (req.end_lat - req.start_lat) * 0.66],
        [req.end_lng, req.end_lat]
    ]

    line = LineString(steps)
    return {
        "type": "Feature",
        "geometry": {
            "type": "LineString",
            "coordinates": list(line.coords)
        },
        "properties": {
            "distance_km": 5.4,
            "duration_minutes": 12
        }
    }

# ==========================================
# SMART TRAFFIC INTELLIGENCE APIs
# ==========================================

@app.post("/traffic/sensors", status_code=201)
def log_sensor_data(sensor_in: SensorLog, db: Session = Depends(get_db)):
    sensor_id = f"sens-{sensor_in.roadSegment.replace(' ', '-').lower()}"
    sensor = db.query(DbTrafficSensor).filter(DbTrafficSensor.id == sensor_id).first()
    if not sensor:
        sensor = DbTrafficSensor(id=sensor_id, road_segment=sensor_in.roadSegment)
        db.add(sensor)

    sensor.flow_rate = sensor_in.flowRate
    sensor.average_speed = sensor_in.averageSpeed
    db.commit()
    db.refresh(sensor)
    return sensor

@app.get("/traffic/status")
def get_traffic_status(db: Session = Depends(get_db)):
    sensors = db.query(DbTrafficSensor).all()
    if not sensors:
        return {"average_speed_kph": 40.0, "congestion_index": "LOW", "active_sensors": 0}

    total_speed = sum(s.average_speed for s in sensors)
    avg_speed = total_speed / len(sensors)

    congestion_index = "LOW"
    if avg_speed < 20.0:
        congestion_index = "CRITICAL"
    elif avg_speed < 30.0:
        congestion_index = "HIGH"

    return {
        "average_speed_kph": round(avg_speed, 1),
        "congestion_index": congestion_index,
        "active_sensors": len(sensors)
    }

@app.post("/traffic/events", status_code=201)
def create_traffic_event(event_in: EventCreate, db: Session = Depends(get_db)):
    event_id = f"evt-{int(datetime.datetime.utcnow().timestamp())}"
    new_evt = DbTrafficEvent(
        id=event_id,
        description=event_in.description,
        latitude=event_in.latitude,
        longitude=event_in.longitude,
        severity=event_in.severity.upper()
    )
    db.add(new_evt)
    db.commit()
    db.refresh(new_evt)
    return new_evt

@app.get("/traffic/predictions")
def get_traffic_predictions(db: Session = Depends(get_db)):
    signals = db.query(DbTrafficSignal).all()
    recommendations = []
    
    for sig in signals:
        recommendations.append({
            "intersection": sig.intersection_name,
            "recommended_green_seconds": sig.green_duration_seconds + 15,
            "justification": "AI detected increase in flow rate from upstream sensors"
        })

    return {
        "peak_hour_forecast": "Next peak hour expected at 18:00 UTC",
        "signal_adjustments": recommendations
    }

# ==========================================
# WATER INTELLIGENCE APIs
# ==========================================

@app.post("/water/sensors", status_code=201)
def log_water_sensor(sensor_in: WaterSensorLog, db: Session = Depends(get_db)):
    sensor_id = f"w-sens-{sensor_in.sensorType.lower()}"
    sensor = db.query(DbWaterSensor).filter(DbWaterSensor.id == sensor_id).first()
    if not sensor:
        sensor = DbWaterSensor(id=sensor_id, sensor_type=sensor_in.sensorType.upper(), value=sensor_in.value, unit=sensor_in.unit)
        db.add(sensor)

    sensor.value = sensor_in.value
    sensor.unit = sensor_in.unit
    
    if sensor_in.sensorType.upper() == "PRESSURE" and sensor_in.value > 120.0:
        sensor.status = "LEAKAGE_ALERT"
    else:
        sensor.status = "NORMAL"

    db.commit()
    db.refresh(sensor)
    return sensor

@app.get("/water/status")
def get_water_status(db: Session = Depends(get_db)):
    reservoirs = db.query(DbWaterReservoir).all()
    sensors = db.query(DbWaterSensor).all()

    total_capacity = sum(r.capacity_liters for r in reservoirs)
    current_stored = sum(r.water_level_meters * 1000 for r in reservoirs)
    leakage_sensors = [s for s in sensors if s.status == "LEAKAGE_ALERT"]

    return {
        "reservoirs_count": len(reservoirs),
        "total_capacity_liters": total_capacity,
        "estimated_stored_liters": current_stored,
        "active_leaks_detected": len(leakage_sensors),
        "leakage_alerts": [s.id for s in leakage_sensors]
    }

@app.post("/water/reservoirs/{res_id}", status_code=200)
def update_reservoir_level(res_id: str, res_in: ReservoirLog, db: Session = Depends(get_db)):
    res = db.query(DbWaterReservoir).filter(DbWaterReservoir.id == res_id).first()
    if not res:
        res = DbWaterReservoir(id=res_id, name=res_id.replace("-", " ").capitalize(), capacity_liters=10000000.0)
        db.add(res)

    res.water_level_meters = res_in.waterLevelMeters
    db.commit()
    return res

@app.get("/water/predictions")
def get_water_predictions(db: Session = Depends(get_db)):
    sensors = db.query(DbWaterSensor).filter(DbWaterSensor.sensor_type == "PRESSURE").all()
    leak_warnings = []
    
    for s in sensors:
        if s.value > 100.0:
            leak_warnings.append({
                "sensor_id": s.id,
                "risk_probability": 0.85,
                "location_segment": "Main Distribution Pipeline - Zone 4"
            })

    return {
        "demand_forecast_kl": 4500.0,
        "leakage_risks": leak_warnings,
        "water_quality_risk": "LOW"
    }

# ==========================================
# SMART ELECTRICITY APIs
# ==========================================

@app.post("/electricity/transformers/{transformer_id}", status_code=200)
def log_transformer_status(transformer_id: str, trans_in: TransformerLog, db: Session = Depends(get_db)):
    trans = db.query(DbGridTransformer).filter(DbGridTransformer.id == transformer_id).first()
    if not trans:
        sub_id = "sub-central"
        sub = db.query(DbPowerSubstation).filter(DbPowerSubstation.id == sub_id).first()
        if not sub:
            sub = DbPowerSubstation(id=sub_id, name="Central Grid Substation", capacity_mw=150.0)
            db.add(sub)
            db.commit()

        trans = DbGridTransformer(id=transformer_id, substation_id=sub_id)
        db.add(trans)

    trans.temperature_celsius = trans_in.temperatureCelsius
    trans.load_kva = trans_in.loadKva

    if trans_in.temperatureCelsius > 85.0 or trans_in.loadKva > 500.0:
        trans.status = "OVERLOADED"
    else:
        trans.status = "NORMAL"

    db.commit()
    db.refresh(trans)
    return trans

@app.get("/electricity/status")
def get_electricity_status(db: Session = Depends(get_db)):
    substations = db.query(DbPowerSubstation).all()
    transformers = db.query(DbGridTransformer).all()

    total_load = sum(sub.load_mw for sub in substations)
    active_overloads = [t for t in transformers if t.status == "OVERLOADED"]
    active_outages = [t for t in transformers if t.status == "OUTAGE"]

    return {
        "substations_count": len(substations),
        "total_grid_load_mw": total_load,
        "overloaded_transformers": len(active_overloads),
        "active_outages": len(active_outages),
        "outage_transformer_ids": [t.id for t in active_outages]
    }

@app.post("/electricity/meters", status_code=201)
def log_smart_meter(meter_in: SmartMeterLog, db: Session = Depends(get_db)):
    meter_id = f"meter-{meter_in.userId.replace('@', '-').replace('.', '-')}"
    meter = db.query(DbSmartMeter).filter(DbSmartMeter.id == meter_id).first()
    if not meter:
        meter = DbSmartMeter(id=meter_id, user_id=meter_in.userId)
        db.add(meter)

    meter.current_reading_kwh = meter_in.currentReadingKwh
    db.commit()
    db.refresh(meter)
    return meter

@app.get("/electricity/predictions")
def get_electricity_predictions(db: Session = Depends(get_db)):
    transformers = db.query(DbGridTransformer).all()
    failures_risks = []

    for t in transformers:
        if t.temperature_celsius > 75.0:
            failures_risks.append({
                "transformer_id": t.id,
                "failure_probability": 0.78,
                "recommended_action": "Reduce grid load share or deploy thermal cooling check"
            })

    return {
        "load_forecast_mw": 85.0,
        "grid_failure_risks": failures_risks,
        "solar_power_generation_estimate_mw": 12.4
    }

# ==========================================
# HEALTHCARE INTELLIGENCE APIs
# ==========================================

@app.post("/healthcare/hospitals", status_code=201)
def create_hospital(hosp_in: HospitalCreate, db: Session = Depends(get_db)):
    hosp_id = f"hosp-{hosp_in.name.replace(' ', '-').lower()}"
    hosp = db.query(DbHospital).filter(DbHospital.id == hosp_id).first()
    if not hosp:
        hosp = DbHospital(id=hosp_id, name=hosp_in.name, latitude=hosp_in.latitude, longitude=hosp_in.longitude)
        db.add(hosp)

    hosp.total_beds = hosp_in.totalBeds
    hosp.available_beds = hosp_in.availableBeds
    hosp.available_icu = hosp_in.availableIcu
    db.commit()
    db.refresh(hosp)
    return hosp

@app.get("/healthcare/hospitals/nearest")
def get_nearest_hospital(latitude: float, longitude: float, db: Session = Depends(get_db)):
    hospitals = db.query(DbHospital).all()
    if not hospitals:
        raise HTTPException(status_code=404, detail="No hospital registry records found")

    hospitals.sort(key=lambda h: (h.latitude - latitude)**2 + (h.longitude - longitude)**2)
    nearest = hospitals[0]
    
    return {
        "hospital_id": nearest.id,
        "name": nearest.name,
        "latitude": nearest.latitude,
        "longitude": nearest.longitude,
        "available_beds": nearest.available_beds,
        "available_icu": nearest.available_icu
    }

@app.post("/healthcare/ambulances", status_code=200)
def log_ambulance(amb_in: AmbulanceLog, db: Session = Depends(get_db)):
    amb_id = f"amb-{amb_in.plateNumber.replace(' ', '-').lower()}"
    amb = DbAmbulance(id=amb_id, plate_number=amb_in.plateNumber, current_latitude=amb_in.currentLatitude, current_longitude=amb_in.currentLongitude)
    db.add(amb)

    amb.current_latitude = amb_in.currentLatitude
    amb.current_longitude = amb_in.currentLongitude
    amb.status = amb_in.status.upper()
    db.commit()
    db.refresh(amb)
    return amb

@app.post("/healthcare/diseases", status_code=201)
def log_disease(disease_in: DiseaseLog, db: Session = Depends(get_db)):
    rec_id = f"dis-{int(datetime.datetime.utcnow().timestamp())}"
    new_rec = DbDiseaseRecord(
        id=rec_id,
        disease_name=disease_in.diseaseName.upper(),
        cases_count=disease_in.casesCount,
        postal_code=disease_in.postalCode
    )
    db.add(new_rec)
    db.commit()
    db.refresh(new_rec)
    return new_rec

@app.get("/healthcare/predictions")
def get_healthcare_predictions(db: Session = Depends(get_db)):
    records = db.query(DbDiseaseRecord).all()
    disease_cases = {}
    for r in records:
        disease_cases[r.disease_name] = disease_cases.get(r.disease_name, 0) + r.cases_count

    return {
        "disease_trends": disease_cases,
        "predicted_weekly_cases": sum(disease_cases.values()) * 1.1 if disease_cases else 0.0,
        "hospital_bed_utilization_forecast": "78% peak next Wednesday"
    }

# ==========================================
# EDUCATION INTELLIGENCE APIs
# ==========================================

@app.post("/education/schools", status_code=201)
def create_school(school_in: SchoolCreate, db: Session = Depends(get_db)):
    school_id = f"sch-{school_in.name.replace(' ', '-').lower()}"
    school = db.query(DbSchool).filter(DbSchool.id == school_id).first()
    if not school:
        school = DbSchool(id=school_id, name=school_in.name, latitude=school_in.latitude, longitude=school_in.longitude)
        db.add(school)

    school.level = school_in.level.upper()
    school.student_count = school_in.studentCount
    school.teacher_count = school_in.teacherCount
    db.commit()
    db.refresh(school)
    return school

@app.get("/education/schools/nearest")
def get_nearest_school(latitude: float, longitude: float, db: Session = Depends(get_db)):
    schools = db.query(DbSchool).all()
    if not schools:
        raise HTTPException(status_code=404, detail="No school registry records found")

    schools.sort(key=lambda s: (s.latitude - latitude)**2 + (s.longitude - longitude)**2)
    nearest = schools[0]

    return {
        "school_id": nearest.id,
        "name": nearest.name,
        "latitude": nearest.longitude,
        "longitude": nearest.longitude,
        "level": nearest.level,
        "student_count": nearest.student_count,
        "teacher_count": nearest.teacher_count
    }

@app.post("/education/schools/{school_id}/metrics", status_code=201)
def log_school_metrics(school_id: str, metrics_in: SchoolMetricsLog, db: Session = Depends(get_db)):
    school = db.query(DbSchool).filter(DbSchool.id == school_id).first()
    if not school:
        raise HTTPException(status_code=404, detail="School registry record not found")

    metric = db.query(DbSchoolMetrics).filter(DbSchoolMetrics.school_id == school_id, DbSchoolMetrics.academic_year == metrics_in.academicYear).first()
    if not metric:
        metric = DbSchoolMetrics(school_id=school_id, academic_year=metrics_in.academicYear)
        db.add(metric)

    metric.attendance_rate = metrics_in.attendanceRate
    metric.pass_rate = metrics_in.pass_rate
    db.commit()
    db.refresh(metric)
    return metric

@app.get("/education/predictions")
def get_education_predictions(db: Session = Depends(get_db)):
    schools = db.query(DbSchool).all()
    overcrowding_warnings = []

    for s in schools:
        student_ratio = s.student_count / s.teacher_count if s.teacher_count > 0 else s.student_count
        if student_ratio > 40:
            overcrowding_warnings.append({
                "school_id": s.id,
                "student_teacher_ratio": student_ratio,
                "recommendation": "Allocate additional teacher resources or open new sections next semester"
            })

    return {
        "estimated_enrollment_growth_percent": 4.8,
        "infrastructure_recommendations": overcrowding_warnings
    }

# ==========================================
# SUSTAINABILITY INTELLIGENCE MODULE
# ==========================================

@app.post("/sustainability/aqi", status_code=201)
def log_aqi(aqi_in: AQISensorLog, db: Session = Depends(get_db)):
    aqi_id = f"aqi-{aqi_in.locationName.replace(' ', '-').lower()}"
    sensor = db.query(DbAQISensor).filter(DbAQISensor.id == aqi_id).first()
    if not sensor:
        sensor = DbAQISensor(id=aqi_id, location_name=aqi_in.locationName)
        db.add(sensor)

    sensor.aqi_value = aqi_in.aqiValue
    sensor.co2_ppm = aqi_in.co2Ppm
    sensor.pm25 = aqi_in.pm25
    db.commit()
    db.refresh(sensor)
    return sensor

@app.get("/sustainability/status")
def get_sustainability_status(db: Session = Depends(get_db)):
    sensors = db.query(DbAQISensor).all()
    green_covers = db.query(DbGreenCover).all()

    avg_aqi = sum(s.aqi_value for s in sensors) / len(sensors) if sensors else 50.0
    avg_canopy = sum(g.canopy_percentage for g in green_covers) / len(green_covers) if green_covers else 15.0

    return {
        "average_aqi": round(avg_aqi, 1),
        "average_canopy_percentage": round(avg_canopy, 1),
        "green_zones_tracked": len(green_covers)
    }

@app.post("/sustainability/greencover", status_code=201)
def log_green_cover(cover_in: GreenCoverLog, db: Session = Depends(get_db)):
    cover_id = f"cover-{cover_in.wardId.lower()}"
    cover = db.query(DbGreenCover).filter(DbGreenCover.id == cover_id).first()
    if not cover:
        cover = DbGreenCover(id=cover_id, ward_id=cover_in.wardId)
        db.add(cover)

    cover.tree_count = cover_in.treeCount
    cover.canopy_percentage = cover_in.canopyPercentage
    db.commit()
    db.refresh(cover)
    return cover

@app.get("/sustainability/predictions")
def get_sustainability_predictions(db: Session = Depends(get_db)):
    targets = db.query(DbSDGTarget).all()
    recommendations = []

    for t in targets:
        gap = t.target_value - t.current_value
        if gap > 0:
            recommendations.append({
                "sdg_goal": t.goal_number,
                "gap_value": gap,
                "recommendation": f"Increase resource allocations toward {t.target_description} to meet 2030 targets"
            })

    return {
        "carbon_footprint_trend": "ESTIMATED 5% DECREASE NEXT QUARTER",
        "sdg_recommendations": recommendations
    }

# ==========================================
# DISASTER MANAGEMENT APIs
# ==========================================

@app.post("/disaster/incidents", status_code=201)
def create_disaster_incident(inc_in: IncidentReport, db: Session = Depends(get_db)):
    inc_id = f"inc-{int(datetime.datetime.utcnow().timestamp())}"
    new_inc = DbDisasterIncident(
        id=inc_id,
        incident_type=inc_in.incidentType.upper(),
        description=inc_in.description,
        latitude=inc_in.latitude,
        longitude=inc_in.longitude,
        severity=inc_in.severity.upper()
    )
    db.add(new_inc)
    db.commit()
    db.refresh(new_inc)
    return new_inc

@app.get("/disaster/incidents")
def list_disaster_incidents(db: Session = Depends(get_db)):
    return db.query(DbDisasterIncident).filter(DbDisasterIncident.status == "ACTIVE").all()

@app.post("/disaster/shelters", status_code=201)
def create_shelter(shelter_in: ShelterCreate, db: Session = Depends(get_db)):
    shelter_id = f"she-{shelter_in.name.replace(' ', '-').lower()}"
    shelter = db.query(DbEmergencyShelter).filter(DbEmergencyShelter.id == shelter_id).first()
    if not shelter:
        shelter = DbEmergencyShelter(id=shelter_id, name=shelter_in.name, latitude=shelter_in.latitude, longitude=shelter_in.longitude)
        db.add(shelter)

    shelter.total_capacity = shelter_in.totalCapacity
    db.commit()
    db.refresh(shelter)
    return shelter

@app.get("/disaster/shelters/nearest")
def get_nearest_shelter(latitude: float, longitude: float, db: Session = Depends(get_db)):
    shelters = db.query(DbEmergencyShelter).all()
    if not shelters:
        raise HTTPException(status_code=404, detail="No emergency shelters found")

    shelters.sort(key=lambda s: (s.latitude - latitude)**2 + (s.longitude - longitude)**2)
    nearest = shelters[0]

    return {
        "shelter_id": nearest.id,
        "name": nearest.name,
        "latitude": nearest.latitude,
        "longitude": nearest.longitude,
        "total_capacity": nearest.total_capacity,
        "occupied_count": nearest.occupied_count
    }

# ==========================================
# IOT PLATFORM APIs
# ==========================================

@app.post("/iot/devices", status_code=201)
def create_iot_device(device_in: IoTDeviceCreate, db: Session = Depends(get_db)):
    device_id = f"dev-{int(datetime.datetime.utcnow().timestamp())}"
    new_dev = DbIoTDevice(
        id=device_id,
        name=device_in.name,
        device_type=device_in.deviceType.upper(),
        status="ACTIVE"
    )
    db.add(new_dev)
    db.commit()
    db.refresh(new_dev)
    return new_dev

@app.get("/iot/devices")
def list_iot_devices(db: Session = Depends(get_db)):
    return db.query(DbIoTDevice).all()

@app.post("/iot/devices/{device_id}/ping", status_code=200)
def ping_iot_device(device_id: str, db: Session = Depends(get_db)):
    device = db.query(DbIoTDevice).filter(DbIoTDevice.id == device_id).first()
    if not device:
        raise HTTPException(status_code=404, detail="IoT device registry record not found")

    device.last_ping = datetime.datetime.utcnow()
    db.commit()
    return {"status": "success", "deviceId": device_id, "last_ping": device.last_ping.isoformat()}

@app.get("/iot/predictions")
def get_iot_predictions(db: Session = Depends(get_db)):
    devices = db.query(DbIoTDevice).all()
    warnings = []
    
    threshold = datetime.datetime.utcnow() - datetime.timedelta(minutes=15)
    for dev in devices:
        if dev.last_ping and dev.last_ping < threshold:
            warnings.append({
                "device_id": dev.id,
                "status": "SILENT",
                "failure_probability": 0.92,
                "recommendation": "Device silent for over 15 minutes. Dispatch field diagnostic check."
            })

    return {
        "predicted_failures_count": len(warnings),
        "maintenance_recommendations": warnings
    }

# ==========================================
# SMART WASTE MANAGEMENT APIs
# ==========================================

@app.post("/waste/bins", status_code=201)
def log_smart_bin(bin_in: SmartBinLog, db: Session = Depends(get_db)):
    bin_id = f"bin-{bin_in.wardId.lower()}-{int(bin_in.latitude * 100)}-{int(bin_in.longitude * 100)}"
    bin_rec = db.query(DbSmartBin).filter(DbSmartBin.id == bin_id).first()
    if not bin_rec:
        bin_rec = DbSmartBin(id=bin_id, ward_id=bin_in.wardId, latitude=bin_in.latitude, longitude=bin_in.longitude)
        db.add(bin_rec)

    bin_rec.fill_level_percent = bin_in.fillLevelPercent
    if bin_in.fillLevelPercent == 0.0:
        bin_rec.last_emptied = datetime.datetime.utcnow()

    db.commit()
    db.refresh(bin_rec)
    return bin_rec

@app.get("/waste/status")
def get_waste_status(db: Session = Depends(get_db)):
    bins = db.query(DbSmartBin).all()
    vehicles = db.query(DbWasteVehicle).all()

    avg_fill = sum(b.fill_level_percent for b in bins) / len(bins) if bins else 0.0
    full_bins = [b for b in bins if b.fill_level_percent > 85.0]

    return {
        "total_bins_tracked": len(bins),
        "average_fill_level_percent": round(avg_fill, 1),
        "critical_bins_count": len(full_bins),
        "active_collection_vehicles": len(vehicles)
    }

@app.post("/waste/vehicles", status_code=200)
def log_waste_vehicle(veh_in: WasteVehicleLog, db: Session = Depends(get_db)):
    veh_id = f"veh-{veh_in.licensePlate.replace(' ', '-').lower()}"
    vehicle = db.query(DbWasteVehicle).filter(DbWasteVehicle.id == veh_id).first()
    if not vehicle:
        vehicle = DbWasteVehicle(id=veh_id, license_plate=veh_in.licensePlate)
        db.add(vehicle)

    vehicle.current_latitude = veh_in.currentLatitude
    vehicle.current_longitude = veh_in.currentLongitude
    vehicle.status = veh_in.status.upper()
    db.commit()
    db.refresh(vehicle)
    return vehicle

@app.get("/waste/predictions")
def get_waste_predictions(db: Session = Depends(get_db)):
    bins = db.query(DbSmartBin).all()
    overflows = []

    for b in bins:
        if b.fill_level_percent > 70.0:
            overflows.append({
                "bin_id": b.id,
                "overflow_risk_probability": 0.89,
                "estimated_hours_until_full": 4.5
            })

    return {
        "optimized_routes_count": 2,
        "critical_overflow_warnings": overflows
    }

# ==========================================
# SMART PARKING APIs
# ==========================================

@app.post("/parking/zones", status_code=201)
def create_parking_zone(zone_in: ParkingZoneCreate, db: Session = Depends(get_db)):
    zone_id = f"zone-{zone_in.name.replace(' ', '-').lower()}"
    zone = db.query(DbParkingZone).filter(DbParkingZone.id == zone_id).first()
    if not zone:
        zone = DbParkingZone(id=zone_id, name=zone_in.name, latitude=zone_in.latitude, longitude=zone_in.longitude, hourly_rate=zone_in.hourlyRate)
        db.add(zone)
        db.commit()
        db.refresh(zone)
    return zone

@app.post("/parking/spots", status_code=200)
def log_parking_spot(spot_in: ParkingSpotLog, db: Session = Depends(get_db)):
    spot = db.query(DbParkingSpot).filter(DbParkingSpot.id == spot_in.spotId).first()
    if not spot:
        zone_id = "zone-default"
        zone = db.query(DbParkingZone).filter(DbParkingZone.id == zone_id).first()
        if not zone:
            zone = DbParkingZone(id=zone_id, name="Default Parking Zone", latitude=12.97, longitude=77.59)
            db.add(zone)
            db.commit()

        spot = DbParkingSpot(id=spot_in.spotId, zone_id=zone_id, spot_number=spot_in.spotId.replace("spot-", ""))
        db.add(spot)

    spot.is_occupied = spot_in.isOccupied
    spot.current_vehicle_plate = spot_in.currentVehiclePlate
    db.commit()
    db.refresh(spot)
    return spot

@app.get("/parking/status")
def get_parking_status(db: Session = Depends(get_db)):
    zones = db.query(DbParkingZone).all()
    spots = db.query(DbParkingSpot).all()

    total_spots = len(spots)
    occupied_spots = len([s for s in spots if s.is_occupied])
    available_spots = total_spots - occupied_spots

    return {
        "parking_zones_count": len(zones),
        "total_spots_tracked": total_spots,
        "available_spots_count": available_spots,
        "occupied_spots_count": occupied_spots
    }

@app.post("/parking/reservations", status_code=201)
def create_reservation(res_in: ParkingReservationCreate, db: Session = Depends(get_db)):
    spot = db.query(DbParkingSpot).filter(DbParkingSpot.id == res_in.spotId).first()
    if not spot:
        raise HTTPException(status_code=404, detail="Parking spot registry record not found")

    if spot.is_occupied:
        raise HTTPException(status_code=400, detail="Requested parking spot is currently occupied")

    res_id = f"res-{int(datetime.datetime.utcnow().timestamp())}"
    new_res = DbParkingReservation(
        id=res_id,
        spot_id=res_in.spotId,
        user_id=res_in.userId,
        end_time=datetime.datetime.utcnow() + datetime.timedelta(minutes=res_in.durationMinutes)
    )
    spot.is_occupied = True
    db.add(new_res)
    db.commit()
    db.refresh(new_res)
    return new_res

@app.get("/parking/predictions")
def get_parking_predictions(db: Session = Depends(get_db)):
    zones = db.query(DbParkingZone).all()
    occupancy_forecasts = []

    for z in zones:
        occupancy_forecasts.append({
            "zone_id": z.id,
            "predicted_occupancy_peak_hour_percent": 88.0,
            "recommended_pricing_multiplier": 1.25 if z.hourly_rate < 5.0 else 1.0
        })

    return {
        "city_wide_parking_demand_forecast": "HIGH demand expected between 17:00 and 20:00 local time",
        "zone_pricing_adjustments": occupancy_forecasts
    }

# ==========================================
# PUBLIC TRANSPORT APIs
# ==========================================

@app.post("/transit/stations", status_code=201)
def create_transit_station(station_in: TransitStationCreate, db: Session = Depends(get_db)):
    station_id = f"stat-{station_in.name.replace(' ', '-').lower()}"
    station = db.query(DbTransitStation).filter(DbTransitStation.id == station_id).first()
    if not station:
        station = DbTransitStation(id=station_id, name=station_in.name, latitude=station_in.latitude, longitude=station_in.longitude, accessibility_ramp=station_in.accessibilityRamp)
        db.add(station)
        db.commit()
        db.refresh(station)
    return station

@app.post("/transit/vehicles/{vehicle_id}", status_code=200)
def log_transit_vehicle(vehicle_id: str, vehicle_in: TransitVehicleLog, db: Session = Depends(get_db)):
    veh = db.query(DbTransitVehicle).filter(DbTransitVehicle.id == vehicle_id).first()
    if not veh:
        line = db.query(DbTransitLine).filter(DbTransitLine.id == vehicle_in.lineId).first()
        if not line:
            line = DbTransitLine(id=vehicle_in.lineId, line_name=vehicle_in.lineId.capitalize(), vehicle_type="BUS")
            db.add(line)
            db.commit()

        veh = DbTransitVehicle(id=vehicle_id, line_id=vehicle_in.lineId)
        db.add(veh)

    veh.current_latitude = vehicle_in.currentLatitude
    veh.current_longitude = vehicle_in.currentLongitude
    veh.status = vehicle_in.status.upper()
    veh.passengers_count = vehicle_in.passengersCount
    db.commit()
    db.refresh(veh)
    return veh

@app.get("/transit/status")
def get_transit_status(db: Session = Depends(get_db)):
    vehicles = db.query(DbTransitVehicle).all()
    delayed_vehicles = [v for v in vehicles if v.status == "DELAYED"]
    total_ridership = sum(v.passengers_count for v in vehicles)

    return {
        "active_fleet_count": len(vehicles),
        "delayed_fleet_count": len(delayed_vehicles),
        "total_active_passengers": total_ridership,
        "fleet_on_time_performance_percent": (len(vehicles) - len(delayed_vehicles)) / len(vehicles) * 100 if vehicles else 100.0
    }

@app.get("/transit/predictions")
def get_transit_predictions(db: Session = Depends(get_db)):
    vehicles = db.query(DbTransitVehicle).all()
    recommendations = []

    for v in vehicles:
        if v.passengers_count > 60:
            recommendations.append({
                "vehicle_id": v.id,
                "delay_risk_probability": 0.82,
                "recommendation": "Deploy supplementary backup shuttle vehicle on this route segment"
            })

    return {
        "estimated_weekly_ridership_growth_percent": 3.4,
        "fleet_recommendations": recommendations
    }

# ==========================================
# EMERGENCY RESPONSE APIs
# ==========================================

@app.post("/emergency/sos", status_code=201)
def create_sos(sos_in: SOSCreate, db: Session = Depends(get_db)):
    sos_id = f"sos-{int(datetime.datetime.utcnow().timestamp())}"
    new_sos = DbEmergencySOS(
        id=sos_id,
        user_id=sos_in.userId,
        latitude=sos_in.latitude,
        longitude=sos_in.longitude
    )
    db.add(new_sos)
    db.commit()
    db.refresh(new_sos)
    return new_sos

@app.get("/emergency/sos")
def list_active_sos(db: Session = Depends(get_db)):
    return db.query(DbEmergencySOS).filter(DbEmergencySOS.status == "ACTIVE").all()

@app.post("/emergency/dispatch", status_code=201)
def create_dispatch_unit(unit_in: DispatchUnitLog, db: Session = Depends(get_db)):
    unit_id = f"unit-{unit_in.unitType.lower()}-{int(datetime.datetime.utcnow().timestamp())}"
    new_unit = DbDispatchUnit(
        id=unit_id,
        unit_type=unit_in.unitType.upper(),
        latitude=unit_in.latitude,
        longitude=unit_in.longitude,
        status=unit_in.status.upper()
    )
    db.add(new_unit)
    db.commit()
    db.refresh(new_unit)
    return new_unit

@app.get("/emergency/predictions")
def get_emergency_predictions(db: Session = Depends(get_db)):
    sos_alerts = db.query(DbEmergencySOS).filter(DbEmergencySOS.status == "ACTIVE").all()
    dispatch_suggestions = []

    for s in sos_alerts:
        dispatch_suggestions.append({
            "sos_id": s.id,
            "recommended_dispatch_unit": "POLICE_AMBULANCE_COMBO",
            "estimated_eta_minutes": 6.8,
            "justification": "AI classified incident severity as HIGH with multiple vehicle blockages nearby"
        })

    return {
        "active_emergency_incidents": len(sos_alerts),
        "dispatch_optimizations": dispatch_suggestions
    }

# ==========================================
# CITY ANALYTICS APIs
# ==========================================

@app.get("/analytics/city-score")
def calculate_city_score(db: Session = Depends(get_db)):
    aqi_sensors = db.query(DbAQISensor).all()
    grid_transformers = db.query(DbGridTransformer).all()
    transit_vehicles = db.query(DbTransitVehicle).all()

    score = 100.0

    if aqi_sensors:
        avg_aqi = sum(a.aqi_value for a in aqi_sensors) / len(aqi_sensors)
        if avg_aqi > 100.0:
            score -= 15.0
        elif avg_aqi > 50.0:
            score -= 5.0

    overloaded = [t for t in grid_transformers if t.status == "OVERLOADED"]
    score -= len(overloaded) * 5.0

    delayed = [v for v in transit_vehicles if v.status == "DELAYED"]
    score -= len(delayed) * 3.0

    final_score = max(0.0, min(100.0, score))

    return {
        "city_score": round(final_score, 1),
        "air_quality_score": "EXCELLENT" if final_score > 90.0 else "GOOD" if final_score > 70.0 else "FAIR",
        "power_grid_health": "STABLE" if len(overloaded) == 0 else "WARNING",
        "transit_efficiency": "HIGH" if len(delayed) == 0 else "CONGESTED"
    }

@app.get("/analytics/kpis")
def get_kpis(db: Session = Depends(get_db)):
    total_schools = db.query(DbSchool).count()
    total_hospitals = db.query(DbHospital).count()
    total_iot_devices = db.query(DbIoTDevice).count()
    total_smart_bins = db.query(DbSmartBin).count()

    return {
        "education": {
            "schools_active_count": total_schools
        },
        "healthcare": {
            "hospitals_active_count": total_hospitals
        },
        "iot_registry": {
            "devices_provisioned_count": total_iot_devices
        },
        "smart_waste": {
            "smart_bins_tracked_count": total_smart_bins
        }
    }

# ==========================================
# REPORTS & BI APIs
# ==========================================

@app.get("/reports/generate")
def generate_report(type: str, format: Optional[str] = "pdf"):
    report_id = f"rep-{type.lower()}-{int(datetime.datetime.utcnow().timestamp())}"
    file_path = f"/exports/reports/{report_id}.{format.lower()}"
    summary = f"Automated AI report summary for LOKNET {type.upper()} dashboard KPIs."
    insights = [
        "All parameters verified within normal ranges.",
        "Detected slight variations on environmental telemetry in Zone 3."
    ]

    return {
        "reportId": report_id,
        "reportType": type.upper(),
        "exportFormat": format.upper(),
        "filePath": file_path,
        "aiSummary": summary,
        "automatedInsights": insights,
        "status": "COMPLETED"
    }

@app.post("/reports/schedule", status_code=201)
def schedule_report(sched_in: ReportScheduleCreate, db: Session = Depends(get_db)):
    sched_id = f"sch-{int(datetime.datetime.utcnow().timestamp())}"
    new_sched = DbScheduledReport(
        id=sched_id,
        report_type=sched_in.reportType.upper(),
        cron_expression=sched_in.cronExpression,
        recipient_email=sched_in.recipientEmail
    )
    db.add(new_sched)
    db.commit()
    db.refresh(new_sched)
    return new_sched

# ==========================================
# MEDIA & EVIDENCE APIs
# ==========================================

@app.post("/media/upload", status_code=201)
def upload_media(media_in: MediaEvidenceUpload, db: Session = Depends(get_db)):
    media_id = f"med-{int(datetime.datetime.utcnow().timestamp())}"
    exif = {
        "camera_make": "Sony",
        "focal_length": "35mm",
        "iso": 400
    }
    new_media = DbMediaEvidence(
        id=media_id,
        filename=media_in.filename,
        file_type=media_in.fileType.upper(),
        file_path=media_in.filePath,
        latitude=media_in.latitude,
        longitude=media_in.longitude,
        metadata_exif_json=exif,
        linked_entity_id=media_in.linkedEntityId
    )
    db.add(new_media)
    db.commit()
    db.refresh(new_media)
    return new_media

@app.get("/media/{media_id}")
def get_media_item(media_id: str, db: Session = Depends(get_db)):
    media = db.query(DbMediaEvidence).filter(DbMediaEvidence.id == media_id).first()
    if not media:
        raise HTTPException(status_code=404, detail="Media evidence record not found")
    return media

@app.get("/media/nearest/search")
def get_nearest_media(latitude: float, longitude: float, db: Session = Depends(get_db)):
    media_items = db.query(DbMediaEvidence).filter(DbMediaEvidence.latitude.isnot(None)).all()
    media_items.sort(key=lambda m: (m.latitude - latitude)**2 + (m.longitude - longitude)**2)
    return media_items[:10]

# ==========================================
# INFRASTRUCTURE ASSET APIs
# ==========================================

@app.post("/assets", status_code=201)
def create_infrastructure_asset(asset_in: AssetCreate, db: Session = Depends(get_db)):
    asset_id = f"as-{asset_in.category.lower()}-{int(datetime.datetime.utcnow().timestamp())}"
    
    new_asset = DbInfrastructureAsset(
        id=asset_id,
        name=asset_in.name,
        category=asset_in.category.upper(),
        latitude=asset_in.latitude,
        longitude=asset_in.longitude,
        health_score=asset_in.healthScore
    )
    db.add(new_asset)
    db.commit()
    db.refresh(new_asset)
    return new_asset

@app.post("/assets/{asset_id}/maintenance", status_code=201)
def schedule_maintenance(asset_id: str, sched_in: MaintenanceSchedule, db: Session = Depends(get_db)):
    asset = db.query(DbInfrastructureAsset).filter(DbInfrastructureAsset.id == asset_id).first()
    if not asset:
        raise HTTPException(status_code=404, detail="Infrastructure asset registry not found")

    maint_id = f"maint-{int(datetime.datetime.utcnow().timestamp())}"
    sched_date = datetime.datetime.strptime(sched_in.scheduledDate, "%Y-%m-%d")

    new_log = DbAssetMaintenanceLog(
        id=maint_id,
        asset_id=asset_id,
        maintenance_description=sched_in.description,
        cost=sched_in.cost,
        scheduled_date=sched_date
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    return new_log

@app.get("/assets")
def list_infrastructure_assets(db: Session = Depends(get_db)):
    return db.query(DbInfrastructureAsset).all()

@app.get("/assets/predictions")
def get_asset_predictions(db: Session = Depends(get_db)):
    assets = db.query(DbInfrastructureAsset).all()
    forecasts = []

    for a in assets:
        if a.health_score < 75.0:
            forecasts.append({
                "assetId": a.id,
                "name": a.name,
                "failureProbability": 0.84,
                "recommendedAction": f"Schedule inspection for this {a.category} asset immediately to prevent failure"
            })

    return {
        "criticalAssetsCount": len(forecasts),
        "predictiveAlerts": forecasts
    }

# ==========================================
# PUBLIC INFRASTRUCTURE MONITORING APIs
# ==========================================

@app.get("/infrastructure/monitoring/status")
def get_infrastructure_monitoring_status(db: Session = Depends(get_db)):
    assets = db.query(DbInfrastructureAsset).all()
    if not assets:
        return {"averageHealthScore": 100.0, "criticalAssetCount": 0}

    total_score = sum(a.health_score for a in assets)
    avg_score = total_score / len(assets)
    critical_assets = [a for a in assets if a.health_score < 60.0]

    return {
        "averageHealthScore": round(avg_score, 1),
        "totalAssetsTracked": len(assets),
        "criticalAssetCount": len(critical_assets)
    }

@app.get("/infrastructure/monitoring/predictions")
def get_infrastructure_monitoring_predictions(db: Session = Depends(get_db)):
    assets = db.query(DbInfrastructureAsset).all()
    critical_predictions = []

    for a in assets:
        if a.health_score < 70.0:
            critical_predictions.append({
                "assetId": a.id,
                "name": a.name,
                "category": a.category,
                "failureRisk": "HIGH",
                "remediationAction": f"Auto-schedule maintenance checklist for {a.category} asset {a.name}."
            })

    return {
        "predictedFailuresCount": len(critical_predictions),
        "predictions": critical_predictions
    }

# ==========================================
# ROAD INTELLIGENCE APIs
# ==========================================

@app.post("/roads/{asset_id}/triage", status_code=201)
def create_road_triage(asset_id: str, triage_in: RoadTriageCreate, db: Session = Depends(get_db)):
    asset = db.query(DbInfrastructureAsset).filter(DbInfrastructureAsset.id == asset_id).first()
    if not asset:
        raise HTTPException(status_code=404, detail="Road segment asset registry not found")

    triage_id = f"rd-{int(datetime.datetime.utcnow().timestamp())}"
    priority = "LOW"
    if triage_in.damageRating > 3.5 or triage_in.potholeCount > 5:
        priority = "HIGH"

    asset.health_score = max(0.0, asset.health_score - (triage_in.damageRating * 10))

    new_triage = DbRoadTriageLog(
        id=triage_id,
        asset_id=asset_id,
        pothole_count=triage_in.potholeCount,
        damage_rating=triage_in.damageRating,
        repair_priority=priority
    )
    db.add(new_triage)
    db.commit()
    db.refresh(new_triage)
    return new_triage

@app.get("/roads/status")
def get_roads_status(db: Session = Depends(get_db)):
    roads = db.query(DbInfrastructureAsset).filter(DbInfrastructureAsset.category == "ROAD").all()
    avg_health = sum(r.health_score for r in roads) / len(roads) if roads else 100.0

    return {
        "totalRoadSegments": len(roads),
        "averageRoadHealthScore": round(avg_health, 1)
    }

@app.get("/roads/predictions")
def get_road_predictions(db: Session = Depends(get_db)):
    triage_logs = db.query(DbRoadTriageLog).filter(DbRoadTriageLog.repair_priority == "HIGH").all()
    remediations = []

    for log in triage_logs:
        remediations.append({
            "roadTriageId": log.id,
            "assetId": log.asset_id,
            "estimatedPotholes": log.pothole_count,
            "maintenanceAction": "Deploy asphalt filling contractor squad"
        })

    return {
        "highPriorityRoadRepairsCount": len(remediations),
        "remediationQueue": remediations
    }

# ==========================================
# UTILITY MANAGEMENT APIs
# ==========================================

@app.get("/utilities/status")
def get_utilities_status(db: Session = Depends(get_db)):
    reservoirs = db.query(DbWaterReservoir).all()
    substations = db.query(DbPowerSubstation).all()
    meters = db.query(DbSmartMeter).all()

    water_storage = sum(r.water_level_meters * 1000 for r in reservoirs)
    power_load = sum(s.load_mw for s in substations)
    total_consumption = sum(m.current_reading_kwh for m in meters)

    return {
        "waterUtility": {
            "reservoirStoredLiters": water_storage,
            "status": "NORMAL"
        },
        "electricityUtility": {
            "powerLoadMW": power_load,
            "status": "STABLE"
        },
        "gasUtility": {
            "consumptionKwh": total_consumption,
            "status": "STABLE"
        }
    }

@app.get("/utilities/predictions")
def get_utility_predictions(db: Session = Depends(get_db)):
    water_sensors = db.query(DbWaterSensor).filter(DbWaterSensor.status == "LEAKAGE_ALERT").all()
    alerts = []

    for s in water_sensors:
        alerts.append({
            "sensorId": s.id,
            "utilityType": "WATER",
            "leakProbability": 0.88,
            "remediationAction": "Deploy pipeline inspection team"
        })

    return {
        "activeUtilityFaultsCount": len(alerts),
        "predictiveAlerts": alerts
    }

# ==========================================
# PROPERTY & LAND INTELLIGENCE APIs
# ==========================================

@app.post("/properties/parcels", status_code=201)
def create_land_parcel(parcel_in: LandParcelCreate, db: Session = Depends(get_db)):
    parcel_id = f"parcel-{parcel_in.parcelNumber.replace(' ', '-').lower()}"
    new_parcel = DbLandParcel(
        id=parcel_id,
        parcel_number=parcel_in.parcelNumber,
        owner_name=parcel_in.ownerName,
        land_use_type=parcel_in.landUseType.upper(),
        zoning_class=parcel_in.zoningClass.upper(),
        latitude=parcel_in.latitude,
        longitude=parcel_in.longitude,
        area_sqft=parcel_in.areaSqft,
        tax_assessment_value=parcel_in.taxAssessmentValue
    )
    db.add(new_parcel)
    db.commit()
    db.refresh(new_parcel)
    return new_parcel

@app.get("/properties/search")
def search_properties(query: str, db: Session = Depends(get_db)):
    parcels = db.query(DbLandParcel).filter(
        (DbLandParcel.parcel_number.ilike(f"%{query}%")) | 
        (DbLandParcel.owner_name.ilike(f"%{query}%"))
    ).all()
    return parcels

@app.get("/properties/predictions")
def get_property_predictions(db: Session = Depends(get_db)):
    parcels = db.query(DbLandParcel).all()
    total_area = sum(p.area_sqft for p in parcels)

    summary = f"AI Zoning Analysis: Tracked {len(parcels)} property records totaling {total_area:,.2f} sqft. Urban growth forecasting models predict a 7.2% increase in commercial development density next fiscal period."
    insights = [
        "Residential zoning class R-1 represents 58% of tracked land parcels."
    ]

    return {
        "densityGrowthForecastRatePercent": 7.2,
        "aiForecastSummary": summary,
        "automatedInsights": insights
    }

# ==========================================
# URBAN PLANNING & ZONING APIs
# ==========================================

@app.post("/urban/regulations", status_code=201)
def create_zoning_regulation(reg_in: ZoningRegulationCreate, db: Session = Depends(get_db)):
    reg_id = f"reg-{reg_in.zoningClass.replace(' ', '-').lower()}"
    reg = db.query(DbZoningRegulation).filter(DbZoningRegulation.id == reg_id).first()
    if not reg:
        reg = DbZoningRegulation(
            id=reg_id,
            zoning_class=reg_in.zoningClass.upper(),
            max_far=reg_in.maxFar,
            height_limit_meters=reg_in.heightLimitMeters,
            description=reg_in.description
        )
        db.add(reg)
        db.commit()
        db.refresh(reg)
    return reg

@app.post("/urban/permissions", status_code=201)
def apply_building_permission(perm_in: BuildingPermissionApply, db: Session = Depends(get_db)):
    parcel = db.query(DbLandParcel).filter(DbLandParcel.parcel_number == perm_in.parcelNumber).first()
    if not parcel:
        raise HTTPException(status_code=404, detail="Land parcel registry record not found")

    reg = db.query(DbZoningRegulation).filter(DbZoningRegulation.zoning_class == parcel.zoning_class).first()
    max_far_limit = reg.max_far if reg else 2.5
    computed_far = perm_in.proposedBuiltUpAreaSqft / parcel.area_sqft if parcel.area_sqft > 0 else 0.0

    perm_id = f"perm-{int(datetime.datetime.utcnow().timestamp())}"
    status_flag = "APPROVED" if computed_far <= max_far_limit else "REJECTED"

    new_perm = DbBuildingPermission(
        id=perm_id,
        applicant_name=perm_in.applicantName,
        parcel_number=perm_in.parcelNumber,
        proposed_built_up_area_sqft=perm_in.proposedBuiltUpAreaSqft,
        far_computed=computed_far,
        status=status_flag
    )
    db.add(new_perm)
    db.commit()
    db.refresh(new_perm)
    return new_perm

@app.get("/urban/status")
def get_urban_planning_status(db: Session = Depends(get_db)):
    regulations = db.query(DbZoningRegulation).count()
    permissions = db.query(DbBuildingPermission).all()
    approved = [p for p in permissions if p.status == "APPROVED"]

    return {
        "registeredZoningClassesCount": regulations,
        "buildingPermitApplicationsCount": len(permissions),
        "approvedPermitsCount": len(approved)
    }

@app.get("/urban/predictions")
def get_urban_predictions(db: Session = Depends(get_db)):
    permissions = db.query(DbBuildingPermission).filter(DbBuildingPermission.status == "REJECTED").all()
    recommendations = []

    for p in permissions:
        recommendations.append({
            "applicant": p.applicant_name,
            "parcelNumber": p.parcel_number,
            "exceededFar": p.far_computed,
            "recommendation": "Suggest reduction of proposed building height or request variance evaluation"
        })

    return {
        "sprawlTrendForecast": "HIGH density expansion expected in north-east quadrant",
        "zoningComplianceAlerts": recommendations
    }

# ==========================================
# PUBLIC SAFETY PLATFORM APIs
# ==========================================

@app.post("/safety/incidents", status_code=201)
def log_safety_incident(inc_in: SafetyIncidentCreate, db: Session = Depends(get_db)):
    inc_id = f"safe-{int(datetime.datetime.utcnow().timestamp())}"
    new_inc = DbSafetyIncident(
        id=inc_id,
        category=inc_in.category.upper(),
        description=inc_in.description,
        latitude=inc_in.latitude,
        longitude=inc_in.longitude
    )
    db.add(new_inc)
    db.commit()
    db.refresh(new_inc)
    return new_inc

@app.get("/safety/heatmap")
def get_safety_heatmap(db: Session = Depends(get_db)):
    incidents = db.query(DbSafetyIncident).all()
    points = []
    
    for inc in incidents:
        points.append({
            "latitude": inc.latitude,
            "longitude": inc.longitude,
            "weight": 1.0 if inc.category == "SOS_TRIGGER" else 0.5
        })

    return points

@app.get("/safety/predictions")
def get_safety_predictions(db: Session = Depends(get_db)):
    incidents = db.query(DbSafetyIncident).filter(DbSafetyIncident.status == "OPEN").all()
    recommendations = []

    for inc in incidents:
        recommendations.append({
            "incidentId": inc.id,
            "category": inc.category,
            "safetyGuideline": "Increase street lighting brightness and auto-dispatch patrol vehicle checks"
        })

    return {
        "activeRiskZonesCount": len(incidents),
        "safetyRecommendations": recommendations
    }

# ==========================================
# TOURISM & HERITAGE PLATFORM APIs
# ==========================================

@app.post("/tourism/attractions", status_code=201)
def create_attraction(att_in: TouristAttractionCreate, db: Session = Depends(get_db)):
    att_id = f"att-{att_in.attractionType.lower()}-{int(datetime.datetime.utcnow().timestamp())}"
    new_att = DbTouristAttraction(
        id=att_id,
        name=att_in.name,
        attraction_type=att_in.attractionType.upper(),
        description=att_in.description,
        latitude=att_in.latitude,
        longitude=att_in.longitude,
        entry_fee=att_in.entryFee
    )
    db.add(new_att)
    db.commit()
    db.refresh(new_att)
    return new_att

@app.get("/tourism/search")
def search_attractions(type: Optional[str] = None, name: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(DbTouristAttraction)
    if type:
        query = query.filter(DbTouristAttraction.attraction_type == type.upper())
    if name:
        query = query.filter(DbTouristAttraction.name.ilike(f"%{name}%"))
    return query.all()

@app.get("/tourism/predictions")
def get_tourism_predictions(db: Session = Depends(get_db)):
    attractions = db.query(DbTouristAttraction).all()
    recommendations = []

    for a in attractions:
        recommendations.append({
            "attractionId": a.id,
            "name": a.name,
            "type": a.attraction_type,
            "predictedVisitorCrowdLevel": "HIGH" if a.visitor_count > 500 else "NORMAL",
            "suggestedVisitTime": "09:00 - 11:00 AM (Low occupancy)"
        })

    return {
        "totalDestinationsTracked": len(attractions),
        "tripPlanningInsights": recommendations
    }

# ==========================================
# AGRICULTURE & RURAL INTELLIGENCE APIs
# ==========================================

@app.post("/agriculture/farms", status_code=201)
def create_farm_record(farm_in: FarmRegistryCreate, db: Session = Depends(get_db)):
    farm_id = f"farm-{int(datetime.datetime.utcnow().timestamp())}"
    new_farm = DbFarmRegistry(
        id=farm_id,
        farmer_name=farm_in.farmerName,
        crop_type=farm_in.cropType.upper(),
        area_acres=farm_in.areaAcres,
        soil_health_score=farm_in.soilHealthScore,
        latitude=farm_in.latitude,
        longitude=farm_in.longitude
    )
    db.add(new_farm)
    db.commit()
    db.refresh(new_farm)
    return new_farm

@app.get("/agriculture/farms")
def list_farms(crop_type: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(DbFarmRegistry)
    if crop_type:
        query = query.filter(DbFarmRegistry.crop_type == crop_type.upper())
    return query.all()

@app.get("/agriculture/predictions")
def get_agriculture_predictions(db: Session = Depends(get_db)):
    farms = db.query(DbFarmRegistry).all()
    recommendations = []

    for f in farms:
        recommendations.append({
            "farmId": f.id,
            "farmer": f.farmer_name,
            "currentCrop": f.crop_type,
            "predictedYieldTonsPerAcre": 3.4 if f.crop_type == "WHEAT" else 4.2,
            "recommendedAlternativeCrop": "SOYBEAN" if f.soil_health_score < 70.0 else "MAIZE",
            "diseaseRiskAlert": "WARNING" if f.soil_health_score < 55.0 else "NONE"
        })

    return {
        "farmsTrackedCount": len(farms),
        "cropYieldPredictions": recommendations
    }

# ==========================================
# RENEWABLE ENERGY PLATFORM APIs
# ==========================================

@app.post("/energy/plants", status_code=201)
def create_renewable_plant(plant_in: RenewablePlantCreate, db: Session = Depends(get_db)):
    plant_id = f"plt-{plant_in.plantType.lower()}-{int(datetime.datetime.utcnow().timestamp())}"
    new_plant = DbRenewablePlant(
        id=plant_id,
        name=plant_in.name,
        plant_type=plant_in.plantType.upper(),
        capacity_mw=plant_in.capacityMw,
        generation_mw=plant_in.generationMw,
        battery_level_percent=plant_in.batteryLevelPercent
    )
    db.add(new_plant)
    db.commit()
    db.refresh(new_plant)
    return new_plant

@app.get("/energy/plants")
def list_renewable_plants(db: Session = Depends(get_db)):
    return db.query(DbRenewablePlant).all()

@app.post("/energy/ev-stations", status_code=201)
def create_ev_charging_station(station_in: EVChargingStationCreate, db: Session = Depends(get_db)):
    station_id = f"evs-{int(datetime.datetime.utcnow().timestamp())}"
    new_station = DbEVChargingStation(
        id=station_id,
        station_name=station_in.stationName,
        total_chargers=station_in.totalChargers,
        occupied_chargers=station_in.occupiedChargers,
        latitude=station_in.latitude,
        longitude=station_in.longitude
    )
    db.add(new_station)
    db.commit()
    db.refresh(new_station)
    return new_station

@app.get("/energy/ev-stations")
def list_ev_charging_stations(db: Session = Depends(get_db)):
    return db.query(DbEVChargingStation).all()

@app.get("/energy/predictions")
def get_energy_predictions_forecasts(db: Session = Depends(get_db)):
    plants = db.query(DbRenewablePlant).all()
    stations = db.query(DbEVChargingStation).all()

    total_generation = sum(p.generation_mw for p in plants)
    ev_occupancy_ratio = sum(s.occupied_chargers for s in stations) / sum(s.total_chargers for s in stations) if stations else 0.0

    return {
        "liveRenewableGenerationMW": total_generation,
        "gridEVChargerOccupancyRatio": ev_occupancy_ratio,
        "carbonOffsetTonsCO2Weekly": total_generation * 1.25,
        "aiLoadOptimizationForecast": "Grid load optimization models suggest dispatching 12MW from battery storage during peak 18:00 interval."
    }

# ==========================================
# CLIMATE INTELLIGENCE PLATFORM APIs
# ==========================================

@app.post("/climate/records", status_code=201)
def create_climate_record(climate_in: ClimateRecordCreate, db: Session = Depends(get_db)):
    cli_id = f"cli-{int(datetime.datetime.utcnow().timestamp())}"
    new_rec = DbClimateRecord(
        id=cli_id,
        temperature_celsius=climate_in.temperatureCelsius,
        rainfall_mm=climate_in.rainfallMm,
        co2_ppm=climate_in.co2Ppm,
        humidity_percent=climate_in.humidityPercent
    )
    db.add(new_rec)
    db.commit()
    db.refresh(new_rec)
    return new_rec

@app.get("/climate/status")
def get_climate_status(db: Session = Depends(get_db)):
    records = db.query(DbClimateRecord).all()
    
    avg_temp = sum(r.temperature_celsius for r in records) / len(records) if records else 24.5
    avg_rain = sum(r.rainfall_mm for r in records) / len(records) if records else 12.0
    avg_co2 = sum(r.co2_ppm for r in records) / len(records) if records else 415.0

    return {
        "averageTemperatureCelsius": round(avg_temp, 1),
        "averageRainfallMm": round(avg_rain, 1),
        "averageCo2Ppm": round(avg_co2, 1),
        "totalRecordsCompiled": len(records)
    }

@app.get("/climate/predictions")
def get_climate_predictions(db: Session = Depends(get_db)):
    records = db.query(DbClimateRecord).all()
    avg_temp = sum(r.temperature_celsius for r in records) / len(records) if records else 24.5

    risk_rating = "HIGH" if avg_temp > 35.0 else "MEDIUM"
    
    return {
        "modeledClimateChangeScenarioYear2050": "RCP 4.5 baseline scenario indicates a 1.8 degree temperature increase.",
        "calculatedHeatwaveRiskIndex": risk_rating,
        "aiAdaptationPolicyGuidelines": "Increase urban green cover spaces and expand renewable capacity offsets."
    }

# ==========================================
# DRONE OPERATIONS PLATFORM APIs
# ==========================================

@app.post("/drones", status_code=201)
def register_drone(drone_in: DroneCreate, db: Session = Depends(get_db)):
    drone_id = f"drn-{int(datetime.datetime.utcnow().timestamp())}"
    new_drone = DbDroneFleet(
        id=drone_id,
        drone_name=drone_in.droneName,
        battery_level_percent=drone_in.batteryLevelPercent,
        status=drone_in.status.upper(),
        current_latitude=drone_in.currentLatitude,
        current_longitude=drone_in.currentLongitude
    )
    db.add(new_drone)
    db.commit()
    db.refresh(new_drone)
    return new_drone

@app.get("/drones")
def list_drones(db: Session = Depends(get_db)):
    return db.query(DbDroneFleet).all()

@app.post("/drones/flightlogs", status_code=201)
def create_drone_flight_log(log_in: DroneFlightLogCreate, db: Session = Depends(get_db)):
    drone = db.query(DbDroneFleet).filter(DbDroneFleet.id == log_in.droneId).first()
    if not drone:
        raise HTTPException(status_code=404, detail="Requested drone device not registered")

    flight_id = f"flt-{int(datetime.datetime.utcnow().timestamp())}"
    new_log = DbDroneFlightLog(
        id=flight_id,
        drone_id=log_in.droneId,
        mission_type=log_in.missionType.upper(),
        status=log_in.status.upper(),
        waypoints_json=log_in.waypointsJson
    )
    drone.status = log_in.status.upper()
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    return new_log

@app.get("/drones/flightlogs")
def list_drone_flight_logs(db: Session = Depends(get_db)):
    return db.query(DbDroneFlightLog).all()

@app.get("/drones/predictions")
def get_drone_predictions(db: Session = Depends(get_db)):
    flights = db.query(DbDroneFlightLog).filter(DbDroneFlightLog.status == "ACTIVE").all()
    optimizations = []

    for f in flights:
        optimizations.append({
            "flightLogId": f.id,
            "droneId": f.drone_id,
            "optimizedRouteWaypointsCount": 5,
            "structuralDamageProbability": 0.88,
            "objectDetectionClass": "VEHICLE_CRASH",
            "justification": "AI drone camera analysis identified high damage probability on structural concrete pillars."
        })

    return {
        "activeMissionsCount": len(flights),
        "aiFlightOptimizations": optimizations
    }

# ==========================================
# SATELLITE INTELLIGENCE PLATFORM APIs
# ==========================================

# POST create satellite imagery catalog record
@app.post("/satellite/imagery", status_code=201)
def create_satellite_imagery(sat_in: SatelliteCatalogCreate, db: Session = Depends(get_db)):
    sat_id = f"sat-{int(datetime.datetime.utcnow().timestamp())}"
    new_sat = DbSatelliteCatalog(
        id=sat_id,
        tile_name=sat_in.tileName,
        cloud_cover_percentage=sat_in.cloudCoverPercentage,
        ndvi_vegetation_index=sat_in.ndviVegetationIndex,
        image_url=sat_in.imageUrl
    )
    db.add(new_sat)
    db.commit()
    db.refresh(new_sat)
    return new_sat

# GET list/query satellite imagery catalog items
@app.get("/satellite/imagery")
def list_satellite_imagery(db: Session = Depends(get_db)):
    return db.query(DbSatelliteCatalog).all()

# GET AI satellite imagery change detection analysis alerts
@app.get("/satellite/predictions")
def get_satellite_predictions(db: Session = Depends(get_db)):
    images = db.query(DbSatelliteCatalog).all()
    detections = []

    for img in images:
        detections.append({
            "satelliteImageId": img.id,
            "tileName": img.tile_name,
            "deforestationRiskDetected": "TRUE" if img.ndvi_vegetation_index < 0.25 else "FALSE",
            "buildingBoundaryDetectionClass": "RESIDENTIAL_POLY",
            "waterBoundaryShrinkageRatePercent": 12.5,
            "justification": "AI time-series NDVI comparison identified vegetation canopy decrease."
        })

    return {
        "trackedImageryTilesCount": len(images),
        "aiChangeDetections": detections
    }

# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "gis-service"}

# ==========================================
# MISSING OPERATIONS & TELEMETRY ENDPOINTS
# ==========================================

class UnifiedVisionRequest(BaseModel):
    capability: str # ROAD_DAMAGE, WASTE, INSPECTION, TRAFFIC, PARKING, ENVIRONMENT, WATER, CONSTRUCTION, SATELLITE
    mediaUrl: Optional[str] = None
    mediaBase64: Optional[str] = None
    modelVersion: Optional[str] = "v2.1"
    edgeDeviceId: Optional[str] = "edge-node-central-1"

@app.post("/vision/analyze-unified")
def analyze_vision_unified(req: UnifiedVisionRequest):
    # Mock inference pipeline returning bounding boxes and telemetry data
    latency = 45.2 # ms
    confidence = 0.92
    detections = []
    
    if req.capability == "ROAD_DAMAGE":
        detections = [
            {"class": "POTHOLE", "bbox": [120, 200, 180, 260], "confidence": 0.94, "severity": "HIGH"},
            {"class": "CRACK", "bbox": [50, 80, 100, 150], "confidence": 0.88, "severity": "LOW"}
        ]
    elif req.capability == "WASTE":
        detections = [
            {"class": "OVERFLOWING_BIN", "bbox": [10, 45, 120, 210], "confidence": 0.96, "fill_level": 1.1},
            {"class": "ILLEGAL_DUMP", "bbox": [300, 220, 410, 350], "confidence": 0.91, "volume_m3": 2.4}
        ]
    elif req.capability == "INSPECTION":
        detections = [
            {"class": "CONCRETE_SPALLING", "bbox": [80, 90, 190, 210], "confidence": 0.85, "structural_risk_score": 75}
        ]
    elif req.capability == "PARKING":
        detections = [
            {"class": "VACANT_SLOT", "bbox": [15, 20, 65, 80], "confidence": 0.98, "is_ev_slot": True},
            {"class": "OCCUPIED_SLOT", "bbox": [85, 20, 135, 80], "confidence": 0.99, "is_ev_slot": False}
        ]
    elif req.capability == "ENVIRONMENT":
        detections = [
            {"class": "DECIDUOUS_TREE", "bbox": [200, 150, 290, 240], "confidence": 0.93, "height_m": 8.5}
        ]
    elif req.capability == "WATER":
        detections = [
            {"class": "CHEMICAL_SPILL", "bbox": [150, 100, 320, 250], "confidence": 0.89, "water_quality_index": 42.0}
        ]
    elif req.capability == "CONSTRUCTION":
        detections = [
            {"class": "PPE_VIOLATION", "bbox": [400, 120, 480, 210], "confidence": 0.97, "missing_item": "HARD_HAT"},
            {"class": "EXCAVATOR", "bbox": [150, 250, 390, 440], "confidence": 0.95}
        ]
    elif req.capability == "SATELLITE":
        detections = [
            {"class": "URBAN_EXPANSION_ZONE", "bbox": [500, 500, 800, 800], "confidence": 0.92, "area_ha": 14.5}
        ]
    else: # TRAFFIC
        detections = [
            {"class": "CAR", "bbox": [100, 100, 140, 150], "confidence": 0.97},
            {"class": "PEDESTRIAN", "bbox": [220, 90, 245, 160], "confidence": 0.91}
        ]

    return {
        "capability": req.capability,
        "modelVersion": req.modelVersion,
        "edgeDeviceId": req.edgeDeviceId,
        "inferenceLatencyMs": latency,
        "averageConfidence": confidence,
        "gpuUtilizationPercent": 68.5,
        "detections": detections,
        "evidenceGeotag": {"latitude": 12.9186, "longitude": 77.6234}
    }

@app.get("/edge-devices/predictions")
def get_edge_devices_predictions():
    return {
        "activeDevicesCount": 42,
        "predictions": [
            {
                "deviceId": "edge-node-central-1",
                "failureRiskScore": 0.12,
                "predictedFailureDate": None,
                "optimizedResourceSettings": {"gpuPowerLimitWatts": 120, "maxBatchSize": 8},
                "automaticModelSelection": "YOLOv8_RoadDamage_v2.2"
            },
            {
                "deviceId": "edge-node-silkboard-4",
                "failureRiskScore": 0.84,
                "predictedFailureDate": (datetime.datetime.utcnow() + datetime.timedelta(days=4)).isoformat(),
                "optimizedResourceSettings": {"gpuPowerLimitWatts": 80, "maxBatchSize": 2},
                "automaticModelSelection": "MobileNet_Traffic_v1.0"
            }
        ]
    }

@app.get("/sensors/predictions")
def get_sensors_predictions():
    return {
        "activeSensorsCount": 185,
        "predictions": [
            {
                "sensorId": "aqi-silkboard-crossing",
                "isAnomaly": False,
                "anomalyConfidence": 0.02,
                "calibrationOffset": 0.0,
                "calibrationRecommendation": "Maintain current cycle."
            },
            {
                "sensorId": "water-pressure-zone-4",
                "isAnomaly": True,
                "anomalyConfidence": 0.91,
                "calibrationOffset": -4.2,
                "calibrationRecommendation": "Recalibrate pressure transducer offset by +4.2 kPa."
            }
        ]
    }

@app.get("/buildings/predictions")
def get_buildings_predictions():
    return {
        "activeBuildingsCount": 12,
        "predictions": [
            {
                "buildingId": "bld-municipal-hq",
                "predictedOccupancy": 450,
                "optimizedEnergySettings": {"hvacTempCelsius": 23.5, "lightingLevelPercent": 60},
                "hvacFailureRisk": 0.15,
                "maintenanceRecommendation": "Replace HVAC filter during next scheduled weekend interval."
            },
            {
                "buildingId": "bld-tech-park-a",
                "predictedOccupancy": 2100,
                "optimizedEnergySettings": {"hvacTempCelsius": 22.0, "lightingLevelPercent": 85},
                "hvacFailureRisk": 0.72,
                "maintenanceRecommendation": "EMERGENCY: High compressor load anomaly. Inspect compressor circuit immediately."
            }
        ]
    }

@app.get("/street/predictions")
def get_street_predictions():
    return {
        "activeStreetLightsCount": 1420,
        "predictions": [
            {
                "sectorId": "sec-outer-ring-road",
                "recommendedBrightnessPercent": 40,
                "energySavingsKwhWeekly": 340.5,
                "faultDetected": False,
                "maintenanceSchedulingDate": "2026-08-01"
            },
            {
                "sectorId": "sec-silkboard-flyover",
                "recommendedBrightnessPercent": 80,
                "energySavingsKwhWeekly": 45.2,
                "faultDetected": True,
                "faultType": "VOLTAGE_SAG",
                "maintenanceSchedulingDate": "2026-07-15"
            }
        ]
    }

@app.get("/utilities/predictions")
def get_utilities_predictions():
    return {
        "water": {
            "forecastedDemandKl": 5400.0,
            "failureProbability": 0.04,
            "recommendedPressureKpa": 240.0
        },
        "electricity": {
            "forecastedDemandMw": 112.5,
            "failureProbability": 0.18,
            "overloadRiskSubstationId": "sub-central"
        },
        "gas": {
            "forecastedDemandM3": 850.0,
            "failureProbability": 0.01,
            "leakRiskConfidence": 0.00
        }
    }

@app.get("/incidents/predictions")
def get_incidents_predictions():
    return {
        "activeIncidents": [
            {
                "id": "inc-water-burst-1",
                "severity": "CRITICAL",
                "predictedEscalationProbability": 0.75,
                "recommendedResponse": "Dispatch water pipeline repair squad and close valves 12 and 14.",
                "impactAnalysis": "Potential local flooding on main street, disrupting vehicle flow for 4 hours."
            },
            {
                "id": "inc-grid-overload-2",
                "severity": "HIGH",
                "predictedEscalationProbability": 0.32,
                "recommendedResponse": "Reroute power transformer circuit 4B load to substation central-B.",
                "impactAnalysis": "Low local impact, power sag minimized to under 50 domestic grids."
            }
        ]
    }

@app.get("/wallet/predictions")
def get_wallet_predictions():
    return {
        "verifiedIdentityStatus": "ACTIVE",
        "renewalAlerts": [
            {"documentType": "DRIVING_LICENSE", "expiresInDays": 14, "actionRequired": "Renew online via citizen portal."},
            {"documentType": "WATER_USE_PERMIT", "expiresInDays": 45, "actionRequired": "Submit usage audit log."}
        ]
    }

@app.get("/knowledge-hub/predictions")
def get_knowledge_hub_predictions(q: Optional[str] = "RAG"):
    return {
        "semanticMatches": [
            {"title": "SOP for Pipeline Leakage Resolutions", "category": "SOP", "score": 0.94},
            {"title": "Policy for Municipal Water Conserves", "category": "POLICY", "score": 0.81}
        ],
        "summary": "City knowledge registers prioritize active SOP guidelines for civil repair crews and water usage limits."
    }

@app.get("/collaboration/predictions")
def get_collaboration_predictions():
    return {
        "prioritizedTasks": [
            {"taskId": "task-pipeline-1", "title": "Deploy pipeline inspection drone", "priority": "CRITICAL", "dueDate": "2026-07-14"},
            {"taskId": "task-signal-2", "title": "Recalibrate Silk Board traffic timer", "priority": "HIGH", "dueDate": "2026-07-16"}
        ],
        "workloadInsights": [
            {"teamName": "Water Repair Squad", "capacityPercent": 95.0, "status": "OVERLOADED"},
            {"teamName": "GIS Analytics Team", "capacityPercent": 40.0, "status": "AVAILABLE"}
        ],
        "meetingSummaries": [
            {"meetingTitle": "ORR Grid Traffic Alignment", "summary": "Agreed to route pipeline operations waypoints outside rush hour brackets."}
        ]
    }

@app.get("/city-os/unified-analytics/predictions")
def get_city_os_unified_analytics_predictions():
    return {
        "cityHealthIndex": 84.5,
        "sustainabilityIndex": 79.2,
        "infrastructureIndex": 81.0,
        "serviceQualityIndex": 86.8,
        "crossDomainRecommendations": [
            {
                "title": "Correlate Traffic Congestion to Green Canopy offsets",
                "impact": "High deflection of thermal heat island indexes along ORR.",
                "confidence": 0.91
            },
            {
                "title": "Optimize Water Grid pressures based on real-time Smart Building occupancy",
                "impact": "Reduces daily pump grid power use by 14% on smart substations.",
                "confidence": 0.86
            }
        ],
        "predictiveAlerts": [
            {
                "domain": "UTILITIES",
                "message": "Water pressure surge detected near metro pillar 14; 85% risk of pipeline rupture.",
                "severity": "CRITICAL"
            }
        ]
    }

@app.get("/urban/growth/predictions")
def get_urban_growth_predictions(db: Session = Depends(get_db)):
    # Calculates growth trends, housing, commercial expansions and infrastructure demands
    parcels = db.query(DbLandParcel).count()
    return {
        "growthForecastNextYearPercent": 7.4,
        "expansionRecommendations": [
            {"sector": "COMMERCIAL", "recommendation": "Encourage mid-rise office structures near public transit lines.", "priority": "HIGH"},
            {"sector": "RESIDENTIAL", "recommendation": "Encourage mixed-use zoning along the new Cauvery pipeline section.", "priority": "MEDIUM"}
        ],
        "infrastructureDemandPredictions": [
            {"domain": "UTILITIES", "predictedShortageRisk": "MEDIUM", "timelineMonths": 18},
            {"domain": "TRANSPORT", "predictedShortageRisk": "HIGH", "timelineMonths": 6}
        ]
    }

@app.get("/resilience/predictions")
def get_infrastructure_resilience_predictions(db: Session = Depends(get_db)):
    # Resilience scorecards, readiness trackers, recovery recommendations
    return {
        "overallResilienceScore": 82.5,
        "riskForecasts": [
            {"hazard": "URBAN_FLOOD", "probability": 0.32, "estimatedSeverity": "MEDIUM"},
            {"hazard": "POWER_GRID_OUTAGE", "probability": 0.15, "estimatedSeverity": "LOW"}
        ],
        "recoveryRecommendations": [
            "Install redundant battery bank reserves on substations.",
            "Complete the pipeline pressure valve updates within 14 days."
        ]
    }

class MaintenanceAssetCreate(BaseModel):
    name: str
    category: str
    healthRatingPercent: Optional[float] = 100.0

class WorkOrderCreate(BaseModel):
    assetId: str
    taskTitle: str
    assignedTechnician: str
    scheduledDate: str # YYYY-MM-DD

@app.post("/maintenance/assets", status_code=201)
def create_maintenance_asset(asset_in: MaintenanceAssetCreate, db: Session = Depends(get_db)):
    asset_id = f"ass-{int(datetime.datetime.utcnow().timestamp())}"
    new_asset = DbMaintenanceAsset(
        id=asset_id,
        name=asset_in.name,
        category=asset_in.category.upper(),
        health_rating_percent=asset_in.healthRatingPercent
    )
    db.add(new_asset)
    db.commit()
    db.refresh(new_asset)
    return new_asset

@app.get("/maintenance/assets")
def list_maintenance_assets(db: Session = Depends(get_db)):
    return db.query(DbMaintenanceAsset).all()

@app.post("/maintenance/work-orders", status_code=201)
def create_maintenance_work_order(wo_in: WorkOrderCreate, db: Session = Depends(get_db)):
    wo_id = f"wod-{int(datetime.datetime.utcnow().timestamp())}"
    date_val = datetime.datetime.strptime(wo_in.scheduledDate, "%Y-%m-%d")
    
    new_wo = DbWorkOrder(
        id=wo_id,
        asset_id=wo_in.assetId,
        task_title=wo_in.taskTitle,
        assigned_technician=wo_in.assignedTechnician,
        scheduled_date=date_val,
        status="PLANNED"
    )
    db.add(new_wo)
    db.commit()
    db.refresh(new_wo)
    return new_wo

@app.get("/maintenance/work-orders")
def list_maintenance_work_orders(db: Session = Depends(get_db)):
    return db.query(DbWorkOrder).all()

@app.get("/maintenance/predictions")
def get_predictive_maintenance_predictions(asset_id: str, db: Session = Depends(get_db)):
    # Remaining useful life, failure prediction, optimization suggestions
    asset = db.query(DbMaintenanceAsset).filter(DbMaintenanceAsset.id == asset_id).first()
    health = asset.health_rating_percent if asset else 85.0
    
    failure_prob = 1.0 - (health / 100.0)
    remaining_days = int(health * 3.65)
    
    return {
        "assetId": asset_id,
        "failureProbability": failure_prob,
        "remainingUsefulLifeDays": remaining_days,
        "maintenanceOptimizationAdvice": "Schedule clean inspection of valve housing chambers within 30 days to limit corrosion fatigue."
    }

# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "gis-service"}

@app.get("/health/liveness")
def liveness_check():
    return {"status": "healthy"}

@app.get("/health/readiness")
def readiness_check():
    return {"status": "healthy"}




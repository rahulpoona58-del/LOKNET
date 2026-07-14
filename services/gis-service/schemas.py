from typing import Optional, List, Dict, Any
from pydantic import BaseModel

class SensorLog(BaseModel):
    roadSegment: str
    flowRate: int
    averageSpeed: float

class EventCreate(BaseModel):
    description: str
    latitude: float
    longitude: float
    severity: Optional[str] = "MEDIUM"

class SignalUpdate(BaseModel):
    intersectionName: str
    currentState: str
    greenDurationSeconds: int

class WaterSensorLog(BaseModel):
    sensorType: str
    value: float
    unit: str

class ReservoirLog(BaseModel):
    waterLevelMeters: float

class TransformerLog(BaseModel):
    temperatureCelsius: float
    loadKva: float

class SmartMeterLog(BaseModel):
    userId: str
    currentReadingKwh: float

class HospitalCreate(BaseModel):
    name: str
    latitude: float
    longitude: float
    totalBeds: int
    availableBeds: int
    availableIcu: int

class AmbulanceLog(BaseModel):
    plateNumber: str
    currentLatitude: float
    currentLongitude: float
    status: str

class DiseaseLog(BaseModel):
    diseaseName: str
    casesCount: int
    postalCode: str

class SchoolCreate(BaseModel):
    name: str
    latitude: float
    longitude: float
    level: str
    studentCount: int
    teacherCount: int

class SchoolMetricsLog(BaseModel):
    academicYear: str
    attendanceRate: float
    pass_rate: float # compatible field mapping

class AQISensorLog(BaseModel):
    locationName: str
    aqiValue: int
    co2Ppm: float
    pm25: float

class GreenCoverLog(BaseModel):
    wardId: str
    treeCount: int
    canopyPercentage: float

class IncidentReport(BaseModel):
    incidentType: str
    description: str
    latitude: float
    longitude: float
    severity: Optional[str] = "MEDIUM"

class ShelterCreate(BaseModel):
    name: str
    latitude: float
    longitude: float
    totalCapacity: int

class RescueTeamUpdate(BaseModel):
    currentLatitude: float
    currentLongitude: float
    status: str

class IoTDeviceCreate(BaseModel):
    name: str
    deviceType: str

class IoTAlertCreate(BaseModel):
    deviceId: str
    triggerValue: float

class SmartBinLog(BaseModel):
    wardId: str
    latitude: float
    longitude: float
    fillLevelPercent: float

class WasteVehicleLog(BaseModel):
    licensePlate: str
    currentLatitude: float
    currentLongitude: float
    status: str

class RecyclingCenterCreate(BaseModel):
    name: str
    latitude: float
    longitude: float
    wasteType: str

class ParkingZoneCreate(BaseModel):
    name: str
    latitude: float
    longitude: float
    hourlyRate: float

class ParkingSpotLog(BaseModel):
    spotId: str
    isOccupied: bool
    currentVehiclePlate: Optional[str] = None

class ParkingReservationCreate(BaseModel):
    spotId: str
    userId: str
    durationMinutes: int

class TransitStationCreate(BaseModel):
    name: str
    latitude: float
    longitude: float
    accessibilityRamp: bool

class TransitVehicleLog(BaseModel):
    lineId: str
    currentLatitude: float
    currentLongitude: float
    status: str
    passengersCount: int

class SOSCreate(BaseModel):
    userId: str
    latitude: float
    longitude: float

class DispatchUnitLog(BaseModel):
    unitType: str
    latitude: float
    longitude: float
    status: str

class ReportScheduleCreate(BaseModel):
    reportType: str
    cronExpression: str
    recipientEmail: str

class MediaEvidenceUpload(BaseModel):
    filename: str
    fileType: str
    filePath: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    linkedEntityId: Optional[str] = None

class AssetCreate(BaseModel):
    name: str
    category: str
    latitude: float
    longitude: float
    healthScore: Optional[float] = 100.0

class MaintenanceSchedule(BaseModel):
    description: str
    cost: float
    scheduledDate: str

class RoadTriageCreate(BaseModel):
    potholeCount: int
    damageRating: float

class LandParcelCreate(BaseModel):
    parcelNumber: str
    ownerName: str
    landUseType: Optional[str] = "RESIDENTIAL"
    zoningClass: Optional[str] = "R-1"
    latitude: float
    longitude: float
    areaSqft: float
    taxAssessmentValue: float

class ZoningRegulationCreate(BaseModel):
    zoningClass: str
    maxFar: float
    heightLimitMeters: float
    description: Optional[str] = None

class BuildingPermissionApply(BaseModel):
    applicantName: str
    parcelNumber: str
    proposedBuiltUpAreaSqft: float

class SafetyIncidentCreate(BaseModel):
    category: str
    description: str
    latitude: float
    longitude: float

class TouristAttractionCreate(BaseModel):
    name: str
    attractionType: str
    description: str
    latitude: float
    longitude: float
    entryFee: float

class FarmRegistryCreate(BaseModel):
    farmerName: str
    cropType: str
    areaAcres: float
    soilHealthScore: float
    latitude: float
    longitude: float

class RenewablePlantCreate(BaseModel):
    name: str
    plantType: str
    capacityMw: float
    generationMw: float
    batteryLevelPercent: Optional[float] = 100.0

class EVChargingStationCreate(BaseModel):
    stationName: str
    totalChargers: int
    occupiedChargers: int
    latitude: float
    longitude: float

class ClimateRecordCreate(BaseModel):
    temperatureCelsius: float
    rainfallMm: float
    co2Ppm: float
    humidityPercent: Optional[float] = 60.0

class DroneCreate(BaseModel):
    droneName: str
    status: Optional[str] = "STANDBY"
    batteryLevelPercent: Optional[float] = 100.0
    currentLatitude: float
    currentLongitude: float

class DroneFlightLogCreate(BaseModel):
    droneId: str
    missionType: str
    status: Optional[str] = "PLANNED"
    waypointsJson: Optional[List[Dict[str, Any]]] = None

# ==========================================
# SATELLITE INTELLIGENCE SCHEMAS
# ==========================================
class SatelliteCatalogCreate(BaseModel):
    tileName: str
    cloudCoverPercentage: float
    ndviVegetationIndex: float
    imageUrl: str

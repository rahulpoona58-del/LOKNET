# Event Storming Specification - LOKNET

## Enterprise Event-Driven Architecture & Domain Messaging Grid

---

## 1. Executive Summary

LOKNET operates on an asynchronous, event-driven backbone utilizing Apache Kafka and MQTT. This document compiles the Event Storming session outcomes, defining the command-event-policy streams, aggregates, read models, sagas, CQRS boundaries, and error recovery policies.

---

## 2. Actor and Role Directory

- **Citizen**: Issues commands to file complaints and uploads verified media.
- **Government Inspector**: Submits official progress evidence and updates milestones.
- **Municipal Administrator**: Assigns security credentials, configures rate limits, reviews audit trails.
- **Sensor Broker**: Automated IoT telemetry ingestion thread publishing environmental logs.
- **AI Copilot Coordinator**: Background job verifying photo metadata and generating budget summaries.

---

## 3. Command and Event Log (By Bounded Context)

```mermaid
sequenceDiagram
  autonumber
  actor Citizen
  participant AG as API Gateway
  participant AS as Auth Service
  participant CS as Complaint Service
  participant GS as GIS Service
  participant TS as Digital Twin WS
  participant NS as Notification Service

  Citizen->>AG: 1. SubmitComplaint(Command)
  AG->>CS: Route verified command
  Note over CS: Verify exif GPS tags
  CS-->>CS: 2. ComplaintSubmitted(Event)
  CS-->>GS: 3. VerifyGeofenceIntersection(Command)
  GS-->>CS: Intersection result
  Note over CS: Auto-assign BBMP Zonal department
  CS-->>CS: 4. ComplaintAssigned(Event)
  CS-->>NS: Dispatch WebSocket alert
  NS-->>Citizen: Push notification banner
  CS-->>TS: Update 3D canvas coordinates
  TS-->>Citizen: Render blinking red node
```

### A. Identity Context

- **Commands**:
  - `RegisterUser` (payload: email, fullName, role)
  - `LoginUser` (payload: username, password)
  - `ToggleTwoFactor` (payload: enableFlag)
- **Events**:
  - `UserRegistered` (payload: userId, email, role)
  - `UserLoggedIn` (payload: userId, sessionToken)
  - `TwoFactorEnabled` (payload: userId, timestamp)

### B. Civic Accountability Context

- **Commands**:
  - `ImportAnnouncement` (payload: title, details, sourceUrl)
  - `AllocateProjectBudget` (payload: projectId, amount, fiscalYear)
  - `CreateProjectTimeline` (payload: projectId, milestonesList)
  - `SubmitOfficialProgressEvidence` (payload: projectId, mediaUrl, fileHash)
- **Events**:
  - `AnnouncementAdded` (payload: announcementId, ministry)
  - `BudgetAllocated` (payload: projectId, budgetId, amount)
  - `TimelineCreated` (payload: projectId, milestoneIds)
  - `OfficialEvidenceUploaded` (payload: projectId, evidenceId, hash)
  - `MilestoneCompleted` (payload: projectId, milestoneId, completionDate)
  - `AnomalyDetected` (payload: projectId, anomalyType, deviationRatio)

### C. Incident Reporting Context

- **Commands**:
  - `SubmitComplaint` (payload: citizenId, category, title, coordinates)
  - `UploadCitizenEvidence` (payload: complaintId, fileUrl, gpsCoordinates)
  - `AssignComplaintToDepartment` (payload: complaintId, departmentId)
  - `MarkComplaintResolved` (payload: complaintId, evidenceId)
- **Events**:
  - `ComplaintSubmitted` (payload: complaintId, citizenId, category)
  - `EvidenceUploaded` (payload: complaintId, evidenceId, locationPin)
  - `ComplaintAssigned` (payload: complaintId, departmentId)
  - `ComplaintResolved` (payload: complaintId, resolutionTimestamp)

### D. GIS & Twin Context

- **Commands**:
  - `UpdateGeofenceBoundary` (payload: geofenceId, polygonBoundary)
  - `VerifyCoordinateIntersection` (payload: coordinates)
  - `PublishSensorTelemetry` (payload: sensorId, value, timestamp)
- **Events**:
  - `GeofenceCreated` (payload: geofenceId, boundary)
  - `GeofenceBreached` (payload: geofenceId, intersectingTicketId)
  - `SensorTriggered` (payload: sensorId, type, value)
  - `FloodAlertIssued` (payload: geofenceId, waterLevel)

---

## 4. Policy Grid (Command triggers)

- **AnomalyDetectionPolicy**: When `MilestoneCompleted` or `BudgetAllocated` events are received, evaluate budget spent vs milestone progress. If deviation exceeds 15%, trigger `DetectAnomalyCommand`.
- **GeofencingAlertPolicy**: When `ComplaintSubmitted` falls within `GeofenceCreated` coordinates (evaluated by GIS Engine), trigger `PublishEmergencyAlertCommand`.
- **TicketResolutionSlaPolicy**: If `ComplaintSubmitted` has no `ComplaintAssigned` event within 12 hours, trigger `EscalateTicketCommand` to municipal head.

---

## 5. Read Models (CQRS Queries)

LOKNET segregates write updates from reader views (CQRS):

- **TransparencyPipelineReadModel**: Aggregates budget spending charts, project timelines, and verified photos into a single, cached dashboard entity.
- **CitizenDashboardReadModel**: A lightweight list of active local issues and environmental sensors by district.
- **EnvironmentAlertsReadModel**: A fast TimescaleDB query view tracking air quality trends for notifications.

---

## 6. Process Managers & Sagas

### Incident Resolution Saga

Manages the lifecycle of citizen complaints. It coordinates state transitions across the Incident, GIS, and Notification contexts:

```
[ComplaintSubmitted] ──> trigger (GeofencingAlertPolicy)
         │
         ▼
[ComplaintAssigned] ──> timer (SlaPolicy, 48 hours max resolution)
         │
         ▼
[EvidenceUploaded] ──> trigger (AI Photo Verify check)
         │
         ▼
[ComplaintResolved] ──> trigger (Dispatch Notification to Citizen)
```

---

## 7. Event Bus & Kafka Topic Design

LOKNET utilizes Apache Kafka for routing asynchronous event streams. Each Bounded Context corresponds to dedicated topics:

- **`identity.auth`**: 3 partitions, key: `userId`. Tracks authorization events.
- **`accountability.audit`**: 6 partitions, key: `projectId`. Carries budget audit summaries.
- **`incident.complaints`**: 6 partitions, key: `complaintId`. Tracks incident lifecycle events.
- **`telemetry.sensors`**: 12 partitions, key: `sensorId`. Channels time-series IoT readings.

---

## 8. Retry Strategy & Dead Letter Queue (DLQ) Design

To ensure event processing reliability, the Kafka consumer microservices implement a **Three-Tier Retry and DLQ topology**:

1. **Active Consumer Execution**: The service attempts to process the message. If an external DB timeout occurs, it retries up to 3 times using an exponential backoff wrapper (e.g. 1s, 2s, 4s).
2. **Retry Topic (`topic.retry`)**: If the initial retries fail, the message is published to a retry topic with a 5-minute Delay Timer. A dedicated consumer checks the message again.
3. **Dead Letter Queue (`topic.dlq`)**: If the retry consumer still fails after 3 cycles (representing system anomalies or payload errors), the message is routed to the DLQ topic.
4. **Alerting**: The system logs DLQ events to MongoDB and sends alert notifications to administrators via the monitoring panel.

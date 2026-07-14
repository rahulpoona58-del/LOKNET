# User Personas Document - LOKNET

## Enterprise UX & Citizen Experience Specification

---

## 1. Introduction

This document defines the 19 primary user personas for LOKNET. It serves as the baseline for the visual density models, portal navigation routes, and product design rules of LOKNET's frontend interfaces.

---

## 2. Personas Catalog

### 1. Citizen (Rahul Kumar, 32)

- **Background**: Software engineer in Bengaluru, commutes daily through traffic congestion.
- **Goals**: Report local potholes and water leaks; track when repairs are scheduled.
- **Needs**: Simple one-tap issue reporting via mobile with automated GPS tagging.
- **Pain Points**: Government ticket systems close issues without executing physical repairs.
- **Daily Workflow**: Commutes → Observes civic failures → Submits report via LOKNET.
- **Digital Skills**: High. Comfortable with mobile apps, maps, and cloud services.
- **Accessibility Needs**: Low visual contrast adjustability for night reporting.
- **Motivations**: Clean, safe streets and transparent utilization of municipal taxes.
- **Frustrations**: Corruption, lack of government response, and black-box budgets.
- **Success Metrics**: Time to ticket resolution, clarity of milestones.
- **Typical Tasks**: Report water leaks, verify flyover project timeline status.
- **AI Usage**: Uses AI assistant to draft detailed reports from uploaded photos.
- **Security Concerns**: Identity leaks, government retaliation for flagging issues.
- **Preferred Devices**: Smartphone (Android), Web browser.
- **Preferred Features**: Photo upload pipeline, Mapbox issue pins.

### 2. Student (Aarav, 21)

- **Background**: Environmental engineering student at IISc.
- **Goals**: Extract regional air quality and water telemetry feeds for analysis.
- **Needs**: Raw database exports in standard JSON/GeoJSON formats.
- **Pain Points**: Government open data sites are outdated, PDF-only, or require manual RTI applications.
- **Daily Workflow**: Attends classes → Downloads datasets from LOKNET Developer Portal → Runs models.
- **Digital Skills**: High. Python, GIS tools, Excel.
- **Accessibility Needs**: Screen reader tags for navigation.
- **Motivations**: Academic success, contributing to civic open-source systems.
- **Frustrations**: Fragmented portals, paywalled datasets.
- **Success Metrics**: Speed of dataset download, API request completion rate.
- **Typical Tasks**: Download 12-month AQI history, analyze water grid pipe points.
- **AI Usage**: Uses RAG assistant to locate specific budget parameters.
- **Security Concerns**: Tracking of search queries by government departments.
- **Preferred Devices**: Laptop (MacBook), Developer portal API hooks.
- **Preferred Features**: Open Data download buttons, swagger documentation.

### 3. Tourist (Sarah Jenkins, 28)

- **Background**: Solo traveler visiting cultural heritage sites in India.
- **Goals**: Obtain local transit updates, walking routes, and disaster alerts.
- **Needs**: Multilingual maps, clear geofence boundaries for safety.
- **Pain Points**: Lack of real-time warning alerts for heavy rainfall or structural blocks.
- **Daily Workflow**: Visualizes 2.5D map → Navigates streets → Receives geofence alerts.
- **Digital Skills**: Medium. Relies heavily on travel apps.
- **Accessibility Needs**: Easy visual layout overlays.
- **Motivations**: Safe, seamless exploration.
- **Frustrations**: Getting stuck in flooded zones without alternate routing.
- **Success Metrics**: Accuracy of geofence alert times.
- **Typical Tasks**: Query historical flooding points, verify route maps.
- **AI Usage**: Prompts LOKNET AI chat for local translation of signs.
- **Security Concerns**: Location tracking privacy.
- **Preferred Devices**: Smartphone (iOS).
- **Preferred Features**: Real-time notifications banner, Dijkstra routing paths.

### 4. NGO Worker (Meera Nair, 42)

- **Background**: Director of "Green City Bengaluru" advocacy group.
- **Goals**: Track environmental policy metrics and budget allocation transparency.
- **Needs**: Unalterable evidence comparison, budget tracking tools.
- **Pain Points**: Inability to verify if tree planting funds correspond to physical trees.
- **Daily Workflow**: Meets volunteers → Reviews project budgets → Audits tree-planting sites.
- **Digital Skills**: Medium. Familiar with spreadsheets and email tools.
- **Accessibility Needs**: High-contrast mode for outdoor reading.
- **Motivations**: Urban sustainability, combating government greenwashing.
- **Frustrations**: Unresolved budget discrepancies, ignored citizen evidence.
- **Success Metrics**: Ratio of budget verification matching actual evidence.
- **Typical Tasks**: Review project timelines, view active budgets.
- **AI Usage**: AI highlights budget anomalies in public infrastructure.
- **Security Concerns**: Identity safety while reporting environmental violations.
- **Preferred Devices**: Tablet, Laptop.
- **Preferred Features**: Accountability comparison pipeline, budget pie charts.

### 5. Journalist (Vikram Sen, 39)

- **Background**: Investigative reporter for a national news outlet.
- **Goals**: Investigate anomalies in public infrastructure spending and timeline delays.
- **Needs**: Immutable audit trails, objective comparison matrices.
- **Pain Points**: Cover-ups, hidden documents, and changing project deadlines.
- **Daily Workflow**: Gathers leaks → Queries budget discrepancies on LOKNET → Files articles.
- **Digital Skills**: High. Open-source intelligence search engines, spreadsheets.
- **Accessibility Needs**: None.
- **Motivations**: Exposing public waste, defending facts.
- **Frustrations**: Defamation lawsuits. (Needs LOKNET's evidence-only design).
- **Success Metrics**: Verified evidence validation speed.
- **Typical Tasks**: Export timeline modifications, verify official document hashes.
- **AI Usage**: Automatic comparison summaries of budget deviations.
- **Security Concerns**: Targeted phishing, surveillance of dashboard queries.
- **Preferred Devices**: Laptop (Linux/Mac).
- **Preferred Features**: Audit trail logs view, comparison timeline.

### 6. Researcher (Dr. K. Sastri, 52)

- **Background**: Urban planning professor at IIT.
- **Goals**: Analyze city-wide telemetry feeds to design smart intersections.
- **Needs**: Long-term time-series databases (TimescaleDB exports).
- **Pain Points**: Missing sensor metadata, low-resolution datasets.
- **Daily Workflow**: Conducts lab work → Queries LOKNET IoT telemetry API → Publishes papers.
- **Digital Skills**: Very High. MATLAB, R, GIS systems, databases.
- **Accessibility Needs**: Zoom controls on map canvas.
- **Motivations**: Scientific progress, optimizing public utilities.
- **Frustrations**: Data formatting errors, interrupted stream feeds.
- **Success Metrics**: Sensor status reliability, dataset completeness.
- **Typical Tasks**: Query AQI trends, download geofence boundary coordinates.
- **AI Usage**: Forecast models predicting flooding risks based on data.
- **Security Concerns**: Intellectual property security.
- **Preferred Devices**: Workstation PC.
- **Preferred Features**: Developer portal, raw PostGIS tables.

### 7. Mayor (Ananth Gowda, 55)

- **Background**: Municipal mayor, wants to showcase city upgrades and responsiveness.
- **Goals**: Monitor city health at a glance, verify department completion rates.
- **Needs**: High-level system overview cards, resolved/pending ticket counts.
- **Pain Points**: Slow repair updates, department managers hiding project delays.
- **Daily Workflow**: Reviews LOKNET admin dashboard → Holds cabinet meetings → Interacts with press.
- **Digital Skills**: Medium-Low. Prefers clean UI summaries.
- **Accessibility Needs**: Large text option, visual charts support.
- **Motivations**: Political reelection, positive municipal PR.
- **Frustrations**: Negative press, public anger over utility outages.
- **Success Metrics**: MTTR (Mean Time to Resolution) reductions.
- **Typical Tasks**: Review budget expenditures, view resolved complaints trends.
- **AI Usage**: AI drafts executive city performance reports.
- **Security Concerns**: Unauthorized modifications of city dashboards.
- **Preferred Devices**: iPad, Desktop.
- **Preferred Features**: Admin Dashboard, department metrics tables.

### 8. Municipal Officer (S. Patil, 47)

- **Background**: Zonal coordinator for BBMP.
- **Goals**: Assign tickets to field engineers and track project completions.
- **Needs**: Ticket queue dashboards, department portal interfaces.
- **Pain Points**: Paper-based filing, field engineers falsifying reports.
- **Daily Workflow**: Reviews incoming LOKNET complaints → Assigns to contractors → Reviews evidence.
- **Digital Skills**: Medium. Accustomed to administrative panels.
- **Accessibility Needs**: None.
- **Motivations**: Meeting performance SLAs, avoiding administrative warnings.
- **Frustrations**: Overwhelming queues, incorrect geolocations.
- **Success Metrics**: Percentage of tickets resolved within 48 hours.
- **Typical Tasks**: Assign water leak tickets, upload completed photos.
- **AI Usage**: Automatic category matching of citizen tickets.
- **Security Concerns**: System downtime blocking daily scheduling.
- **Preferred Devices**: Desktop PC, Office tablet.
- **Preferred Features**: Department portal, table filters.

### 9. Road Engineer (Karan, 34)

- **Background**: Paving contractor mapping highway maintenance.
- **Goals**: Receive precise coordinates of road damage and upload completion logs.
- **Needs**: Exact GPS mapping, photo upload portal.
- **Pain Points**: Lost coordinates, work rejected due to poor description.
- **Daily Workflow**: Receives work order → Visits site → Paves road → Snaps verification photo.
- **Digital Skills**: Medium-Low. Uses mobile apps for work.
- **Accessibility Needs**: Sunlight-readable display themes.
- **Motivations**: Completing jobs, getting paid on schedule.
- **Frustrations**: Traffic blocks hindering repair work.
- **Success Metrics**: Job approval speed, coordination metrics.
- **Typical Tasks**: Map repairs coordinates, upload official photos.
- **AI Usage**: None.
- **Security Concerns**: Forged coordinates rejecting billing claims.
- **Preferred Devices**: Smartphone (Android).
- **Preferred Features**: Geolocation tracking, official evidence pipeline.

### 10. Traffic Engineer (Amit, 31)

- **Background**: Transport planner managing outer ring road routing.
- **Goals**: Optimize flow rates and route buses based on live speeds.
- **Needs**: Spatial routing metrics, real-time traffic heatmaps.
- **Pain Points**: Outdated signal grids causing bottlenecks.
- **Daily Workflow**: Reviews road speed charts → Adjusts signals coordinates → Monitors flow.
- **Digital Skills**: High. Traffic simulators, GIS systems.
- **Accessibility Needs**: Color-blind friendly map layers (Deuteranopia support).
- **Motivations**: Reducing city commute times, clean air.
- **Frustrations**: Constant road excavation causing gridlock.
- **Success Metrics**: Average speed increases, reduced congestion hours.
- **Typical Tasks**: Run Dijkstra routing calculation, track road grid speeds.
- **AI Usage**: Generates signal plan recommendations.
- **Security Concerns**: Malicious manipulation of signal controls.
- **Preferred Devices**: Triple-monitor workstation.
- **Preferred Features**: Mapbox traffic heatmaps, routing APIs.

### 11. Environmental Scientist (Dr. Kapoor, 44)

- **Background**: Scientist tracking AQI and groundwater depletion.
- **Goals**: Monitor sensor networks and issue pollution warnings.
- **Needs**: TimescaleDB hypertables, custom sensor alerts.
- **Pain Points**: Missing telemetry segments, delayed notifications during pollution spikes.
- **Daily Workflow**: Reviews AQI feeds → Runs data quality scripts → Drafts policy warnings.
- **Digital Skills**: High. Data modeling, environment metrics databases.
- **Accessibility Needs**: High-contrast graphs.
- **Motivations**: Combatting global warming, preserving clean reserves.
- **Frustrations**: Government ignorance of critical ecological metrics.
- **Success Metrics**: Sensor data consistency, alert dissemination speeds.
- **Typical Tasks**: Verify AQI sensor status, review TimescaleDB alerts.
- **AI Usage**: Forecast model analyzing pollution spread.
- **Security Concerns**: Data tampering by local chemical plants.
- **Preferred Devices**: Laptop, Desktop.
- **Preferred Features**: TimescaleDB feeds, ChartSkeletons.

### 12. Hospital Administrator (Dr. Roy, 49)

- **Background**: Manager at a city general hospital.
- **Goals**: Monitor localized pollution alerts and forecast patient spikes.
- **Needs**: Environment indicators integration, healthcare markers list.
- **Pain Points**: Overcrowding during respiratory outbreak spikes without warning.
- **Daily Workflow**: Allocates staffing → Audits bed capacity → Reviews regional AQI.
- **Digital Skills**: Medium. Clinical administration software.
- **Accessibility Needs**: Audio alert notifications.
- **Motivations**: Efficient care, minimizing hospital mortality rates.
- **Frustrations**: Lack of correlation data between pollution and admissions.
- **Success Metrics**: Emergency department response speeds.
- **Typical Tasks**: Update bed capacity, view regional AQI warnings.
- **AI Usage**: Predicts admission volumes based on AQI metrics.
- **Security Concerns**: Patient HIPAA data leaks.
- **Preferred Devices**: Hospital workstation, Tablet.
- **Preferred Features**: Live health dashboard, notification feeds.

### 13. School Administrator (Preeti, 41)

- **Background**: Principal of a municipal public school.
- **Goals**: Ensure safety of students by monitoring local air quality and flood alerts.
- **Needs**: Localized AQI feeds, geofence alarm notifications.
- **Pain Points**: Delay in receiving emergency warning warnings during monsoon rains.
- **Daily Workflow**: Runs morning assembly → Audits playground safety → Checks AQI.
- **Digital Skills**: Medium-Low. Uses messaging groups and school software.
- **Accessibility Needs**: Large buttons, simple settings options.
- **Motivations**: Student wellness, community trust.
- **Frustrations**: Sudden flooding blocking student buses.
- **Success Metrics**: Zero student injuries during heavy weather events.
- **Typical Tasks**: View local AQI, verify school bus geofence status.
- **AI Usage**: None.
- **Security Concerns**: Protecting school bus routes from public tracking.
- **Preferred Devices**: Smartphone, Desktop PC.
- **Preferred Features**: Geofence warning alerts, Topbar alerts.

### 14. Disaster Response Officer (General Singh, 50)

- **Background**: Chief of regional disaster management.
- **Goals**: Deploy rescue teams during floods and issue city-wide evacuation alerts.
- **Needs**: High-precision geofences, real-time WebSocket messaging.
- **Pain Points**: Delayed citizen updates, fragmented communication channels.
- **Daily Workflow**: Audits weather feeds → Reviews 3D Cesium twin maps → Broadcasts alerts.
- **Digital Skills**: High. GIS, tracking coordinates, command center radios.
- **Accessibility Needs**: High-contrast UI, screen flash alarms.
- **Motivations**: Saving lives, minimizing infrastructure damage.
- **Frustrations**: Network outages, panic caused by false alarms.
- **Success Metrics**: Response latency (from event to notification).
- **Typical Tasks**: Define geofence flood zones, push emergency WebSocket alerts.
- **AI Usage**: Forecast models mapping projected flood levels on 3D terrain.
- **Security Concerns**: Encrypted emergency lines to prevent spoofing.
- **Preferred Devices**: Rugged tablet, Command center console.
- **Preferred Features**: 3D CesiumTwin maps, emergency banner controls.

### 15. Government Department (Engineer Roy, 43)

- **Background**: Project manager for the State Highway Division.
- **Goals**: Document milestone progress and resolve public audit flags.
- **Needs**: Official evidence pipelines, budget reconciliation tables.
- **Pain Points**: Unverified citizen complaints claiming project delays.
- **Daily Workflow**: Reviews contractor logs → Uploads concrete curing photos → Updates milestones.
- **Digital Skills**: Medium. Uses internal database systems.
- **Accessibility Needs**: Standard font resizing options.
- **Motivations**: Protecting department funding, meeting project deadlines.
- **Frustrations**: Contractor delays, public audits.
- **Success Metrics**: Percentage of project milestones verified by AI checks.
- **Typical Tasks**: Upload project completion logs, respond to budget audits.
- **AI Usage**: Verifies contractor photos against milestones.
- **Security Concerns**: Confidential documents exposed in data dumps.
- **Preferred Devices**: Desktop PC, Field tablet.
- **Preferred Features**: Official evidence templates, timeline grids.

### 16. Startup Founder (Vikash, 27)

- **Background**: Founder of a green-mobility logistics startup.
- **Goals**: Consume open datasets to design low-emission delivery routes.
- **Needs**: Open API data feeds, developer support portals.
- **Pain Points**: Rate limits blocking operational route requests.
- **Daily Workflow**: Scans API logs → Meets investors → Optimizes dispatch scripts.
- **Digital Skills**: Very High. Node.js, AI, API gateway wrappers.
- **Accessibility Needs**: None.
- **Motivations**: Maximizing company valuation, reducing carbon output.
- **Frustrations**: Unannounced API version breaks.
- **Success Metrics**: API uptime, latency averages.
- **Typical Tasks**: Register API tokens, verify GeoJSON routing features.
- **AI Usage**: AI-driven route optimization.
- **Security Concerns**: Competitors snooping on custom map coordinate pools.
- **Preferred Devices**: Laptop (MacBook Pro), Mobile phone.
- **Preferred Features**: Developer portal, Open API keys manager.

### 17. Developer (Siddharth, 25)

- **Background**: Full-stack engineer developing municipal extensions.
- **Goals**: Build integrations with the LOKNET GraphQL API gateway.
- **Needs**: Sandbox testing testing environments, clean schema types.
- **Pain Points**: Undocumented GraphQL types, poor SDK support.
- **Daily Workflow**: Writes React apps → Queries LOKNET GraphQL endpoint → Validates schemas.
- **Digital Skills**: Very High. React, Next.js, GraphQL, TypeScript.
- **Accessibility Needs**: Text-to-speech tools.
- **Motivations**: Building clean code, learning new tech stacks.
- **Frustrations**: Laggy gateways, missing environment variables examples.
- **Success Metrics**: API compilation verification.
- **Typical Tasks**: Write GraphQL queries, configure JWT header wrappers.
- **AI Usage**: Copilot code writing assistants.
- **Security Concerns**: API token leakage in public git repos.
- **Preferred Devices**: Laptop (Ubuntu/VSCode).
- **Preferred Features**: Swagger documentation, Typescript typings.

### 18. Data Scientist (Nisha, 29)

- **Background**: Analyst at an urban policy think tank.
- **Goals**: Build machine learning models to forecast AQI trends and municipal spending.
- **Needs**: Historical time-series telemetry dumps, CSV files.
- **Pain Points**: Messy database structures, missing data coordinates.
- **Daily Workflow**: Runs Jupyter Notebooks → Trains XGBoost models → Generates reports.
- **Digital Skills**: Very High. Python, Pandas, Scikit-Learn, PyTorch.
- **Accessibility Needs**: Keyboard-only navigation support.
- **Motivations**: Data-driven city policies, scientific research.
- **Frustrations**: Incomplete datasets, hidden budget rows.
- **Success Metrics**: Forecast model accuracy (R-squared, MAE).
- **Typical Tasks**: Query TimescaleDB data, clean telemetry anomalies.
- **AI Usage**: Machine learning model training.
- **Security Concerns**: Anonymization integrity checking.
- **Preferred Devices**: Cloud GPU instances, High-spec laptop.
- **Preferred Features**: Open Data Portal, Timescale datasets.

### 19. Super Administrator (System Root)

- **Background**: Chief DevOps Architect for LOKNET national infrastructure.
- **Goals**: Maintain system security, deploy cluster nodes, and audit root logins.
- **Needs**: Global monitoring metrics, firewall controls, audit logs.
- **Pain Points**: Unauthorized root access attempts, server load surges.
- **Daily Workflow**: Audits Docker container builds → Reviews Kubernetes node statuses → Reviews audit ledgers.
- **Digital Skills**: Exceptional. Kubernetes, Linux kernel, SSL, network topology.
- **Accessibility Needs**: Console accessibility features.
- **Motivations**: Complete platform stability, data sovereignty.
- **Frustrations**: Uncoordinated package upgrades breaking docker containers.
- **Success Metrics**: System latency average, cluster recovery speeds.
- **Typical Tasks**: Modify rate limits config, audit security hashes, rotate JWT secret keys.
- **AI Usage**: AI anomaly detection on server logs.
- **Security Concerns**: State-sponsored cyberattacks targeting public databases.
- **Preferred Devices**: Triple-factor authenticated terminal.
- **Preferred Features**: Live system monitoring panel, immutable audit logs.

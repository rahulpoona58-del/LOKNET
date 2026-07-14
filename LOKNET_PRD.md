# Product Requirements Document (PRD) - LOKNET

## Citizen Intelligence & Smart City Operating System

---

## 1. Executive Summary

LOKNET is a next-generation Citizen Intelligence and Smart City Operating System designed to address trust deficits, operational fragmentation, and information opacity in urban governance. Unlike traditional systems that serve as administrative dashboards for government departments, LOKNET is built **citizen-first**. It acts as an objective, evidence-based data fusion engine that correlates official promises, budgets, timelines, and department actions against real-world citizen feedback, IoT telemetry, and satellite analysis.

## 2. Vision Statement

To establish a transparent, objective, and decentralized digital twin of civic governance, empowering every citizen in India and globally to hold public processes accountable through verifiable, evidence-based comparison.

## 3. Mission Statement

Build the world's most resilient and inclusive smart city system that bridges the gap between public announcements and real-world outcomes, scaling seamlessly from small municipal corporations to national-level governance.

## 4. Product Goals

- **Empower Citizens**: Provide a user-friendly hub to view project statuses, report complaints, and monitor local budgets.
- **Enforce Accountability**: Standardize public project tracking via a strict comparative logic stream.
- **Ensure Objectivity**: Eliminate legal liabilities by keeping all reports completely fact-driven.
- **Maximize Sustainability**: Track real-time environmental metrics (AQI, groundwater reserves, carbon metrics).

## 5. Success Metrics

- **Civic Resolution Rate**: Reach >90% ticket resolution in active districts within 12 months.
- **Data Query Latency**: Ensure GraphQL/PostGIS spatial search queries resolve in <100ms.
- **Scale Capability**: Orchestrate infrastructure capable of handling 500 million active users nationwide.
- **Citizen Engagement**: Achieve >40% active monthly citizen participation in deployment zones.

## 6. Business Objectives

- Establish LOKNET as the standard open-source platform for municipal corporations under the India Smart Cities Mission.
- Drive cost savings for local governments by identifying project budget deviations early.
- Build a vibrant third-party developer API ecosystem leveraging LOKNET Open Data.

## 7. Functional Requirements (Core Modules)

- **Accountability comparison pipeline**: Core engine that automatically aligns:
  `Official Announcement → Budget Allocation → Project Timeline → Current Progress → Citizen Evidence → Official Evidence → AI Summary`.
- **Geospatial Incident Reporting**: Mapbox interface for reporting issues with verified GPS-tagged photo evidence.
- **3D Digital Twin Viewport**: CesiumJS 3D rendering of city infrastructure, showing real-time utility loads and pipeline status.
- **AI Chat Assistant**: Multimodal chat assistant answering municipal budget queries and drafting citizen complaints.

## 8. Non-Functional Requirements

- **High Uptime Availability**: Uptime of 99.99% for critical API and WebSocket gateways.
- **Strict Privacy**: ISO 27001 compliant, safeguarding all citizen metadata.
- **Mobile First**: Optimized web portals for low-bandwidth mobile connections (4G/3G networks).

## 9. User Personas (16 Key Types)

1. **Citizen (Rahul Kumar, 32)**: Seeks an easy way to file issues and track road repairs near his commute.
2. **Student (Aarav, 20)**: Uses the Open Data portal to obtain historical AQI datasets for academic research.
3. **Researcher (Dr. Priya, 45)**: Queries the PostGIS database to analyze groundwater depletion patterns.
4. **Journalist (Vikram, 38)**: Uses the project comparison matrix to audit discrepancies between announced budgets and actual progress.
5. **NGO Rep (Meera, 41)**: Tracks environmental violations and coordinates cleanup drives.
6. **Startup Founder (Amit, 28)**: Consumes LOKNET open APIs to build routing software for electric vehicles.
7. **Business Owner (Sanjay, 50)**: Monitors grid utility stability metrics near his manufacturing plant.
8. **Gov Department Officer (BBMP Engineer)**: Accesses official evidence logs to upload concrete paving updates.
9. **Municipal Corp Head**: Reviews city-wide performance metrics (MTTR, budget balances).
10. **Disaster Responder**: Monitors live geofence hazard zones during flooding.
11. **Healthcare Worker**: Reviews regional pollution data to correlate respiratory case counts.
12. **Environmental Scientist**: Configures IoT sensor alerts for illegal toxic waste dumping.
13. **Transport Planner**: Audits Dijkstra route latency logs to redesign intersections.
14. **Urban Planner**: Evaluates 3D LOD3 building twin layouts to project solar grid capacity.
15. **System Administrator**: Manages microservice clusters, rate limits, and circuit breakers.
16. **Super Administrator**: Approves government credentials and audits administrative activity logs.

## 10. User Journeys

- **Citizen Journey**: Citizen experiences a water leak → Opens LOKNET → Snaps photo (extracts GPS coordinates) → Submits complaint → Track progress on Mapbox → Receives notification when resolved.
- **Admin Journey**: Admin logs in → Navigates to user configurations → Selects account → Modifies security group role policy (e.g. Moderator) → Enters verification hash → Saves updates.

## 11. User Stories

- _As a Citizen_, I want to upload geotagged images of a construction delay so that my community can verify the progress objectively.
- _As a Government Engineer_, I want to publish official completion logs to the portal to clear status flags and keep public dashboards updated.

## 12. Use Cases

- **Use Case: Reporting Grid Outage**
  - _Actors_: Citizen, API Gateway, Postgres, Kafka.
  - _Flow_: Citizen submits a complaint with coordinates → Gateway validates JWT → Write to Postgres → Emit event via Kafka to alert local department.

## 13. Acceptance Criteria

- File uploads MUST contain verified exif GPS data matching the location of submission within a 50-meter threshold.
- The comparison pipeline MUST remain purely factual (e.g. comparing numbers and dates) without using subjective adjectives.

## 14. Scope

- In-Scope: Microservice APIs, Next.js web applications, PostGIS queries, CesiumJS twin synchronization, OAuth auth, and Open telemetry.

## 15. Out of Scope

- Financial transaction systems (e.g. paying tax dues).
- Direct chat communications between citizens and government officials.

## 16. Risks

- Legal risks: Avoid accusations of corruption. Mitigation: Use strictly evidence-based, side-by-side data visualization.
- Adoption risks: Lack of participation. Mitigation: Open data APIs and community rewards systems.

## 17. Assumptions

- Citizens have access to GPS-enabled mobile devices.
- Local departments will provide basic API access to budget systems.

## 18. Constraints

- Must comply with national data localization rules (data stored within India).
- Frontend components must operate on low-power mobile devices.

## 19. Dependencies

- Mapbox access tokens and Cesium Ion assets.
- External OAuth identity providers (Google, GitHub).

## 20. MVP Definition

- A running monorepo with citizen dashboard, auth service, database migrations, Mapbox coordinates, and PRD/SRS documentation.

## 21. Version 2 Roadmap

- Expand mapping capabilities (CesiumJS 3D building twins).
- Implement local Indian language translations (Hindi, Kannada, Tamil, etc.).

## 22. Version 3 Roadmap

- Integrate Kafka event streams for live IoT telemetry.
- Deploy LangGraph-based RAG chat assistants.

## 23. Version 5 Vision

- Deploy satellite analytics pipeline (automatically auditing road layout progress via image recognition).
- Fully scale LOKNET to state and national aggregation dashboards.

## 24. AI Capabilities

- YOLO model to analyze citizen photos (auto-verify category: pothole vs pipe leak).
- RAG chat assistant querying municipal announcements and budgets.

## 25. Sustainability Goals

- Real-time carbon output metrics tracking public bus fleets.
- Air quality heatmaps to optimize urban green zones.

## 26. Accessibility Standards

- Fully compliant with WCAG 2.2 AAA standards (keyboard navigation, high contrast options, screen reader tags).

## 27. Security Requirements

- All API communication must enforce TLS 1.3.
- Access tokens must have a short lifespan (15 minutes) with encrypted refresh tokens stored in HTTP-Only cookies.

## 28. Privacy Requirements

- Enforce GDPR and India's DPDP Act. Citizen identifiers must be anonymized before exporting open datasets.

## 29. Performance Requirements

- REST responses under 100ms.
- 3D twin rendering frames per second must exceed 45 FPS on standard mobile screens.

## 30. Scalability Requirements

- Stateless services in Kubernetes, utilizing Redis clustering to manage global session volumes.

## 31. Disaster Recovery Strategy

- Multi-region replication in active-active topologies. Database backups taken every 1 hour, stored in secure S3 buckets with 99.999999999% durability.

## 32. Compliance Considerations

- Align with national digital transformation frameworks (India Stack, Open API protocols).

## 33. Open Data Strategy

- Publish anonymous, weekly database snapshots as GeoJSON/JSON files.

## 34. API Strategy

- Enforce OpenAPI 3.0 specs (Swagger UI) for REST and federated GraphQL endpoints.

## 35. Citizen Engagement Strategy

- Public dashboards showing leaderboard metrics of resolved local tickets.

## 36. Public Accountability Strategy

- Unalterable audit trail logs recording user activity and government data modifications.

## 37. GIS Strategy

- PostGIS spatial indexing for high-speed radius queries and polygon overlaps.

## 38. Digital Twin Strategy

- cesiumJS engine mapping 3D buildings, utility pipe structures, and real-time alerts.

## 39. IoT Strategy

- mqtt ingestion brokers passing sensor feeds (water flow, air quality) to TimescaleDB.

## 40. Future Expansion Strategy

- Standard template configurations to quickly deploy LOKNET for a new state or country.

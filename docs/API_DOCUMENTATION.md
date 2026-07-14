# LOKNET API Routing Directory

This document lists the primary endpoints exposed by the API Gateway (port 8000) and routed internally.

## Auth and User Verification

- `POST /register`: Register a new citizen account profile.
- `POST /login`: Ingest credentials and issue JWT access token.
- `POST /logout`: Terminate user session.
- `POST /identity/verify`: Register digital certificates and consent records.

## Project & Procurement Management

- `GET /projects`: List all public city projects.
- `POST /projects`: Register a new project (Admin only).
- `GET /projects/{id}/predictions`: AI forecast on project overrun risk.
- `GET /budgets/predictions`: AI budget utilization metrics.

## Spatial & GIS Services

- `GET /gis/parcels`: Retrieve geolocated land parcels.
- `POST /gis/search`: Spatial radius query for utilities and hospitals.
- `POST /vision/analyze`: AI model pipeline detecting potholes/garbage on uploaded media.

## AI & NLP Assistant

- `POST /api/v1/voice/speech-to-text`: Transcribe speech clip.
- `POST /api/v1/translate`: Translate text inputs.
- `GET /api/v1/knowledge-graph`: Build node relationship maps.

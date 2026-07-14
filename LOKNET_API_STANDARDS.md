# Enterprise API Standards Handbook - LOKNET

## Global Protocols, Governance & API Design Specification

---

## 1. Executive Summary

LOKNET operates a multi-protocol gateway (REST, GraphQL, WebSockets, gRPC) routing millions of requests. This handbook serves as the official design standard for all internal microservices and public integrations.

---

## 2. API Protocol Selection Guidelines

LOKNET utilizes protocols tailored to specific operational requirements:

| Protocol      | Primary Use Case                           | Target Audience                          | Data Format |
| :------------ | :----------------------------------------- | :--------------------------------------- | :---------- |
| **REST**      | Public Open Data, Resource CRUD            | External Developers, Legacy Integrations | JSON        |
| **GraphQL**   | Aggregated Frontend Views (Citizen Portal) | Next.js Clients, Web Frontends           | JSON        |
| **WebSocket** | Real-time Telemetry, Digital Twin Sync     | 3D twin canvas, maps synchronization     | Text / JSON |
| **gRPC**      | Internal Inter-service communication       | Core Backend Microservices               | Protobuf    |

---

## 3. REST API Design Standards

### A. Versioning Strategy

- **Path-based Versioning**: All REST endpoints must include the major version prefix in the URL path.
  - Correct: `https://api.loknet.gov.in/v1/gis/search`
  - Incorrect: `https://api.loknet.gov.in/gis/search?version=1`

### B. Casing and Naming Conventions

- **Path resources**: lowercase plural nouns.
  - `/v1/projects`
  - `/v1/projects/{project_uuid}/milestones`
- **Query parameters**: snake_case.
  - `/v1/projects?page_size=10&sort_by=created_at`
- **JSON Fields**: camelCase for request and response payloads.
  - `{"projectId": "uuid", "allocatedBudget": 450000}`

### C. Standard Query Parameters (Pagination, Filtering, Sorting)

- **Pagination**: Offset-based for pages; Cursor-based for streams.
  - Offset params: `page` (default: 1), `limit` (default: 20, max: 100).
  - Cursor params: `cursor`, `limit`.
- **Filtering**: Query keys mapping table columns.
  - `filter[status]=active`
- **Sorting**: Multi-column sorting using a comma-separated key list.
  - `sort=-created_at,allocated_budget` (prefix `-` indicating descending).

---

## 4. GraphQL Federated Standards

- **Naming Casing**: fields and arguments are `camelCase`; Types are `PascalCase`.
- **Query Complexity limit**: Gateway enforces query depth analysis. Maximum depth allowed is **5 levels**.
- **Mutations**: Must return a payload object containing the modified entity and a boolean status indicator.
  - `type FileComplaintPayload { success: Boolean!, complaint: Complaint }`

---

## 5. gRPC Inter-service IPC Standards

- **Proto definitions**: Files are organized under `protobuf/` folders named by service.
- **Naming**: Services end with `Service`; Methods use `PascalCase`.
  - `service ProjectService { rpc GetProjectDetails(ProjectRequest) returns (ProjectResponse); }`
- **Streaming**: Server-side streaming used for long-running batch telemetry queries.

---

## 6. WebSocket Protocol & Mapping Rules

- **Frames**: Handled using a structured message frame layout:
  ```json
  {
    "event": "gis.coordinate.sync",
    "topic": "simulation:blr_zone_1",
    "payload": {
      "lat": 12.9716,
      "lng": 77.5946,
      "zoom": 15
    }
  }
  ```
- **Heartbeats**: Client sends ping frame every 30 seconds; server responds with pong frame. Connection drops if no frames occur for 65 seconds.

---

## 7. Caching and CDN Policies

- **HTTP Header rules**:
  - Open datasets must return `Cache-Control: public, max-age=3600, s-maxage=86400`.
  - Sensitive user data must return `Cache-Control: no-store, private`.
- **Redis Cache naming**: Key formats follow Bounded Context templates:
  - `loknet:cache:gis:geofence:{geofence_id}` (expiry: 1 day).

---

## 8. Authentication & Authorization Grid

LOKNET enforces strict role-based scopes within JWT claims:

- **JWT Claims layout**:
  ```json
  {
    "sub": "usr_909f22",
    "role": "MUNICIPAL_OFFICER",
    "scopes": ["complaints:read", "complaints:assign"],
    "exp": 1783065600
  }
  ```
- **Identity Provider**: Google/GitHub OAuth adapters map verified profile claims into internal RBAC scopes.

---

## 9. Rate Limiting Guidelines

- **Tiers (Token Bucket algorithm)**:
  - **Citizen Tier**: 60 requests/minute per IP address.
  - **Developer Tier**: 300 requests/minute per API key.
  - **State Department Tier**: Unlimited internal gateway paths.
- **Headers returned**:
  - `X-RateLimit-Limit`: Maximum requests.
  - `X-RateLimit-Remaining`: Remaining request bucket.
  - `X-RateLimit-Reset`: Unix timestamp when bucket resets.

---

## 10. Error Handling & Validation Rules

LOKNET standardizes REST errors on the **RFC 7807 (Problem Details for HTTP APIs)** schema:

```json
{
  "type": "https://api.loknet.gov.in/errors/validation-failed",
  "title": "Unprocessable Entity",
  "status": 422,
  "detail": "The submitted coordinate intersects a closed geofence.",
  "instance": "/v1/incidents/report",
  "errors": [
    {
      "field": "coordinates",
      "reason": "ST_Contains check indicates coordinate is inside restricted zone 'blr_military_lake'"
    }
  ]
}
```

- **HTTP Status Code Mapping**:
  - `200 OK` / `201 Created`: Successful requests.
  - `400 Bad Request`: Validation failure.
  - `401 Unauthorized`: Missing or invalid JWT.
  - `403 Forbidden`: Insufficient RBAC scopes.
  - `404 Not Found`: Resource UUID does not exist.
  - `429 Too Many Requests`: Rate limit exhausted.
  - `500 Internal Server Error`: Circuit breaker trip or service failure.

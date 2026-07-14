# Security Architecture Specification - LOKNET
## Global Identity, Cryptography & Threat Mitigation Blueprint

---

## 1. Executive Summary
LOKNET operates as a mission-critical smart city operating system handling confidential citizen identities and telemetry grids. This document establishes LOKNET's defense-in-depth security model, combining Zero Trust network rules, cryptographically signed access tokens, dual-factor authentication, granular RBAC/ABAC authorization tables, and OWASP mitigation policies.

---

## 2. Zero Trust Identity Architecture
LOKNET enforces a strict **Zero Trust** security posture:
- **Never Trust, Always Verify**: Every API request passing through the API Gateway must carry a valid, cryptographically checked token.
- **Least Privilege Access**: Users, background daemons, and microservices are granted only the minimum scopes necessary to execute their respective tasks.
- **Network Microsegmentation**: Services are isolated within containerized virtual networks. Communication between microservices is blocked by default and permitted only via explicitly authorized gRPC channels.

---

## 3. Authentication & Sessions Lifecycle

### A. JWT Token Profile
- **Signature Algorithm**: RS256 (RSA Signature with SHA-256). The API Gateway verifies tokens using the public key; the Auth Service signs tokens using the private key.
- **Token Structure**:
  - `Access Token`: Short-lived token (15-minute expiration) carried in the `Authorization: Bearer <token>` header. Contains user ID, role, and functional scopes.
  - `Refresh Token`: Long-lived token (7-day expiration) stored in an HTTP-only, Secure, SameSite=Strict cookie. Used only to request new access tokens.

### B. OAuth 2.0 Integration
- **Flow**: Authorization Code Flow with PKCE (Proof Key for Code Exchange).
- **Adapters**: Integrated with Google and GitHub Identity Providers. Upon successful redirect validation, Google/GitHub sub claims are matched against the local `users.oauth_profiles` table.

### C. Multi-Factor Authentication (2FA)
- **Algorithm**: TOTP (Time-Based One-Time Password, RFC 6238).
- **Recovery**: Generates 8 backup alphanumeric recovery codes upon activation.
- **Gate Elevation**: Requiring a 2FA prompt validation when changing email, passwords, or executing administrative role modifications.

---

## 4. Hybrid Authorization Model (RBAC + ABAC)

LOKNET combines Role-Based Access Control (RBAC) with Attribute-Based Access Control (ABAC) to enforce contextual data security:

```mermaid
flowchart TD
  Req[Request: Modify Project Milestone] --> Auth[1. JWT Signature Check]
  Auth --> RoleCheck{2. Role = MUNICIPAL_OFFICER?}
  RoleCheck -- No --> Deny[403 Forbidden]
  RoleCheck -- Yes --> ABAC{3. Attribute Validation}
  ABAC -->|Check: Zonal ID matches Project Zone| Grant[200 OK - Authorized]
  ABAC -->|Check: Zone mismatch| Deny
```

### A. Role-Based Access Control (RBAC)
Roles are statically defined within the platform:
- `CITIZEN`: Read-only public dashboards, file complaints, upload verification media.
- `MUNICIPAL_OFFICER`: View zonal queues, assign contractor tickets, submit completion proofs.
- `RESEARCHER`: Access raw environment and GIS API feeds in read-only mode.
- `SUPER_ADMIN`: Full configuration modifications, rate limit tweaks, credential rotations.

### B. Attribute-Based Access Control (ABAC)
Contextual logic checked dynamically at execution:
- **Spatial Constraint**: A `MUNICIPAL_OFFICER` can only modify projects or assign tickets located within their designated Zonal Code (e.g. `district_id` matches project boundary).
- **Evidence Verification**: Citizen evidence uploads are rejected if the EXIF GPS timestamp differs from the system upload time by more than 15 minutes.

---

## 5. Security Architecture Layers

### A. API Security
- **TLS Protocol**: Enforces minimum TLS 1.3 in transit.
- **Security Headers**:
  - `Strict-Transport-Security: max-age=63072000; includeSubDomains; preload`
  - `Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline'; object-src 'none';`
  - `X-Frame-Options: DENY`
  - `X-Content-Type-Options: nosniff`

### B. Network & Infrastructure Security
- **VPC isolation**: All service containers reside inside private subnets.
- **Ingress Controller**: The API Gateway is the only public ingress target, operating behind an Application Load Balancer (ALB) with Web Application Firewall (WAF) triggers.
- **Database isolation**: PostgreSQL, Redis, and Kafka nodes do not bind to public interfaces and are queryable only from the private application subnet.

### C. Encryption & Cryptography
- **Encryption in Transit**: TLS 1.3 across all client-to-gateway and service-to-service links.
- **Encryption at Rest**:
  - Relational Database: AES-256 transparent data encryption (TDE).
  - Passwords: Bcrypt (work factor: 12).
  - Media Uploads (S3): Managed AWS-S3 server-side encryption (SSE-S3).

---

## 6. Secrets Management
- **Rule**: No plaintext credentials in files or repository folders.
- **Secrets Store**: Dynamic injection of secrets at runtime using HashiCorp Vault or AWS Secrets Manager.
- **Local Dev**: Configured using local, git-ignored `.env` files validated against Zod types in `@loknet/config`.

---

## 7. Immutable Audit Logging
- **Ledger Integrity**: Every read, write, and authentication failure is recorded to an immutable audit logging table.
- **Triggers**: Managed Postgres triggers automatically copy project edits and status modifications to the `audit_logs` table.
- **Hashing**: Each audit row contains a SHA-256 hash checksum of the preceding log row, forming a block-ledger sequence to detect database tampering.

---

## 8. OWASP Top 10 Mitigation Strategies

1. **Broken Object Level Authorization (BOLA)**: Validates that the active session's `user_id` matches the resource ownership key prior to serving detail records.
2. **Cryptographic Failures**: Enforces TLS 1.3, deprecates MD5/SHA-1 for signature checks, uses bcrypt for passwords.
3. **Injection (SQL, NoSQL, OS)**: Enforces SQLAlchemy parameterized queries and Prisma ORM typed parameters, preventing SQL injections.
4. **Insecure Design**: Documents architecture with strategic DDD boundaries and threat models.
5. **Security Misconfiguration**: Automates configurations via CI/CD Terraform modules, eliminating human errors.
6. **Vulnerable Components**: Automatically scans npm, python, and go dependencies for vulnerabilities using `snyk` and `npm audit` inside CI gates.
7. **Identification Failures**: Integrates multi-factor authentication (2FA) and sets maximum login retry locks (5 failed attempts locks user account for 30 minutes).
8. **Software Integrity Failures**: Enforces pre-commit lint validation and cryptographically checks npm build artifacts.
9. **Security Logging Failures**: Routes gateway metrics to central Grafana dashboard alarms.
10. **Server-Side Request Forgery (SSRF)**: Isolates microservice HTTP clients, preventing arbitrary outward lookups.

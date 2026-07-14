# Enterprise Coding Standards - LOKNET

## Monorepo Code Standards, Pipelines & Code Review Specification

---

## 1. Executive Summary

LOKNET operates as a polyglot monorepo containing frontends, backends, databases, and configuration templates. This handbook enforces strict, uniform guidelines on code quality, testing requirements, pull requests, commit patterns, and deployment pathways.

---

## 2. Language-Specific Coding Standards

### A. Python (Services)

- **Style Guide**: Strictly follow **PEP 8**. Use `black` for formatting and `ruff` for linting.
- **Naming**: Casing conventions:
  - Modules/Packages: `snake_case` (e.g. `gis_service`)
  - Classes: `PascalCase` (e.g. `GeofenceRouter`)
  - Functions/Variables: `snake_case` (e.g. `calculate_intersection`)
- **Types**: Enforce type hinting on all function signatures. Use `mypy` for static analysis.

### B. Java (Services)

- **Style Guide**: Follow **Google Java Style Guide**. Use `spotless` for linting.
- **Naming**: Casing conventions:
  - Packages: lowercase dot-separated (e.g. `org.loknet.project`)
  - Classes: `PascalCase` (e.g. `BudgetReconciler`)
  - Methods/Variables: `camelCase` (e.g. `verifyMilestone`)
- **Structure**: Core domain logic must be pure Java, decoupled from Spring framework annotations where possible.

### C. TypeScript & JavaScript (Frontends / Node Services)

- **Style Guide**: Enforce strict TypeScript compiler options (`noImplicitAny: true`, `strictNullChecks: true`).
- **Naming**: Casing conventions:
  - Files: kebab-case (e.g. `mapbox-map.tsx`)
  - Components/Types: `PascalCase` (e.g. `ButtonProps`)
  - Functions/Variables: `camelCase` (e.g. `useTranslation`)
- **Rules**: Never use `any` type overrides. Always declare strict interfaces or types.

### D. SQL (Database migrations)

- **Keywords**: All SQL commands and keywords must be UPPERCASE.
  - Correct: `SELECT * FROM users WHERE status = 'active';`
  - Incorrect: `select * from users where status = 'active';`
- **Identifiers**: Tables, columns, and indexes must be `snake_case` and pluralized for table names.
  - Example: `project_milestones` (table), `allocated_budget` (column).
- **PostGIS**: Spatial operations must use standard functions (`ST_Contains`, `ST_DWithin`) bound to GIST indexes.

### E. Docker (Infrastructure)

- **Base Images**: Use minimal alpine or slim distros (`python:3.11-slim`, `node:20-alpine`).
- **Security**: Never run containers as `root`. Always declare a non-privileged system user (`USER node` or `USER appuser`).
- **Caching**: Order instructions to leverage caching layers: copy dependency manifests first, install, then copy source folders.

### F. Terraform (Infrastructure)

- **Format**: Run `terraform fmt` before committing.
- **Variables**: Every variable declaration must include `type` and `description` tags.
- **State**: Backend states must be locked remotely in S3 or Cloud Storage with DynamoDB concurrency locks.

### G. Shell Scripts

- **Linting**: All shell scripts must compile cleanly with `shellcheck`.
- **Environment**: Always start with `#!/bin/sh` or `#!/bin/bash` and specify strict exit behaviors: `set -euo pipefail`.

### H. JSON, YAML & Markdown

- **JSON/YAML**: Casing must use `camelCase` for JSON fields and `kebab-case` for YAML keys (Kubernetes manifests).
- **Markdown**: Follow GitHub Flavored Markdown (GFM). Use capital headers, short bullet lists, and code fences.

---

## 3. General Development Rules

### A. Testing Standards

- **Coverage**: All microservices and shared packages must maintain a minimum of **80% Unit Test coverage**.
- **Execution**: Run tests locally prior to committing:
  - Python: `pytest`
  - Node/React: `vitest` or `jest`
  - Java: `mvn test`

### B. Logging & Error Handling

- **Exceptions**: Never swallow exceptions. Always wrap them in structured log formats.
- **Logging Casing**: Output logs in JSON structures containing `timestamp`, `level` (INFO, WARN, ERROR), `service`, `trace_id`, and `message`.
- **Tracing**: Gateway injects `X-Correlation-ID` header, which must propagate across all backend systems.

### C. Security Safeguards

- **Credentials**: Never commit keys, tokens, or passwords to source repositories. Use Git pre-commit hooks (`gitleaks` or `trufflehog`) to scan files.
- **Data Protection**: Sensitive attributes (passwords, JWT hashes) must be encrypted in transit and hashed using bcrypt/Argon2 at rest.

---

## 4. Git Workflows & Deployment

### A. Conventional Commit Format

All commits must follow Conventional Commits 1.0.0 specification:
`<type>(<scope>): <description>`

Common types:

- `feat`: A new feature implementation.
- `fix`: A bug fix.
- `docs`: Documentation modifications.
- `style`: Formatting or styling revisions.
- `refactor`: Structural code edits without logic alterations.
- `chore`: Version releases or package updates.

Example: `feat(citizen-web): add geofenced flood warnings alerts`

### B. Branch & Release Strategies

- **Branching**: We use **Trunk-Based Development**. Developers create short-lived feature branches (`feat/feature-name`) and merge back to `main` via PRs.
- **Releasing**: Follow **Semantic Versioning 2.0.0** (`MAJOR.MINOR.PATCH`).
  - Releases are tagged on the main branch: `v1.2.0`.
  - Deployment pipelines (CI/CD) trigger automatically on tag creation.

---

## 5. Pull Request (PR) Template

```markdown
## Description

Provide a concise summary of the changes introduced.

## Issue Reference

Fixes # [Issue Number]

## Checklist

- [ ] Code builds locally with `pnpm run build`
- [ ] Unit tests pass with `pnpm test`
- [ ] No hardcoded secrets or environment credentials
- [ ] Documentation updated (e.g., README.md, API specs)
- [ ] Conventional Commit standard applied to titles
```

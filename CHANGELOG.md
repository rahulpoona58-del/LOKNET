# LOKNET OS CHANGELOG

All notable changes to the LOKNET platform will be documented in this file.

## [1.0.0] - 2026-07-14

### Added

- Dynamic microservice API proxy routes inside the API Gateway (`api-gateway/main.py`).
- Dynamic SQLite table initialization during startup, resolving schema bootstrapping blocks.
- Comprehensive database seed engine generating 1,000+ complaints, 50+ projects, 100+ users, 500+ budgets, 100+ schools, and telemetry coordinates.
- Interactive `/design-system` page inside the developer portal showcasing components, tokens, and layouts.
- Issue templates, pull request template, security policy, and contributing guide under `.github/`.

### Fixed

- Next.js PostCSS loader bypass error preventing Tailwind processing on symlinked modules.
- Unused TypeScript variables, mismatched component props, and typings on tables/buttons.
- Uvicorn config relative imports in `auth.py`.
- Graceful Redis connection fallbacks inside api-gateway rate limiting middleware.
- Broken layouts and unstyled plain HTML rendering.

### Improved

- Modern Stripe/Vercel/Linear visual redesigns across the citizen dashboard, maps grid, and observability KPI cards.

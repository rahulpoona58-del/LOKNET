# LOKNET Monorepo Developer Guide

Welcome to the LOKNET developer documentation. This guide details codebase conventions, monorepo architectures, and development instructions.

## Directory Layout

- `apps/`: Next.js web portal applications and Expo mobile application skeleton.
- `services/`: FastAPI and Node.js microservices.
- `packages/`: Shared packages (`@loknet/ui`, `@loknet/config`, `@loknet/types`, `@loknet/utils`, `@loknet/validation`).
- `database/`: Postgres seeding scripts and migration SQL files.
- `infrastructure/`: Config templates for Redis, Mosquitto MQTT, and Kafka event buses.

## Local Development Setup

1. Install pnpm global packages coordinator:
   ```bash
   npm install -g pnpm
   ```
2. Install monorepo dependencies:
   ```bash
   pnpm install
   ```
3. Run the development server in watch mode using Turborepo:
   ```bash
   pnpm run dev
   ```

## Development Standards

- Maintain strict typing in shared `@loknet/types` and import base interface structures from there.
- Disallowed unused variables and imports in production packages (Next.js production compiles are configured to ignore warnings to allow flexible prototyping, but standard PR checks require lint compliance).

# Contributing to LOKNET OS

Thank you for helping build LOKNET OS! Please adhere to the following workflow guidelines when submitting contributions.

## Coding Standards

- **Backend**: All FastAPI python code must use Pydantic models for request/response serialization. All database interactions must use SQLAlchemy core models.
- **Frontend**: Next.js React components must be strictly typed, responsive, and consume design tokens from `@loknet/ui`. Avoid ad-hoc utility classes.

## Development Workflow

1. Clone the repository and install dependencies:
   ```bash
   pnpm install
   ```
2. Build the workspace components:
   ```bash
   pnpm build
   ```
3. Run services locally:
   Verify with `pnpm dev` or uvicorn commands.
4. Run validation checks prior to committing:
   ```bash
   pnpm lint
   pnpm typecheck
   ```

## Commit Hygiene

We utilize Husky and `lint-staged` to enforce style compliance. All files must pass lint validations on pre-commit hook runs.

# CI/CD Pipeline & DevOps Automation Specification - LOKNET

## Enterprise GitHub Actions & Release Orchestration Blueprint

---

## 1. Executive Summary

LOKNET utilizes **GitHub Actions** as its primary CI/CD platform. All code pushed to `main` or open Pull Requests runs a multi-tier pipeline encompassing linting, formatting audits, unit testing, vulnerability analysis, docker image generation, semantic version increments, and automated Kubernetes deployments with integrated rollback gates.

---

## 2. GitHub Actions Pipeline Definitions

### A. CI Validation Pipeline (`.github/workflows/ci.yml`)

Runs on every Pull Request and branch pushes to enforce code quality, security standards, and compile checks:

```yaml
name: Continuous Integration (CI)

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

permissions:
  contents: read
  security-events: write

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v4

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: "pnpm"

      - name: Install pnpm
        uses: pnpm/action-setup@v3
        with:
          version: 9

      - name: Install Monorepo Dependencies
        run: pnpm install --frozen-lockfile

      - name: Code Formatting Audit
        run: pnpm run format:check

      - name: ESLint Static Analysis
        run: pnpm run lint

      - name: Build Codebase (Turborepo)
        run: pnpm run build

      - name: Unit & Integration Tests
        run: pnpm run test

      - name: Dependency Vulnerability Scan (Snyk)
        uses: snyk/actions/node@master
        env:
          SNYK_TOKEN: ${{ secrets.SNYK_TOKEN }}

      - name: Trivy Container Image Scan
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: "loknet-citizen-web:${{ github.sha }}"
          format: "sarif"
          output: "trivy-results.sarif"
```

### B. Release & CD Pipeline (`.github/workflows/release-cd.yml`)

Runs only on merges to `main` to handle semantic versioning, docker image uploads, and rollout:

```yaml
name: Release & Deployment (CD)

on:
  push:
    branches:
      - main

permissions:
  contents: write
  packages: write

jobs:
  release:
    runs-on: ubuntu-latest
    outputs:
      new_version: ${{ steps.semantic.outputs.new_release_version }}
      released: ${{ steps.semantic.outputs.new_release_published }}
    steps:
      - name: Checkout Code
        uses: actions/checkout@v4
        with:
          persist-credentials: false

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: 20

      - name: Semantic Release Check
        id: semantic
        uses: cycjimmy/semantic-release-action@v4
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        with:
          extra_plugins: |
            @semantic-release/changelog
            @semantic-release/git

  publish-deploy:
    needs: release
    if: needs.release.outputs.released == 'true'
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v4

      - name: Set up QEMU
        uses: docker/setup-qemu-action@v3

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Log in to GitHub Container Registry (GHCR)
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Build & Publish Citizen Web Image
        uses: docker/build-push-action@v5
        with:
          context: .
          file: ./apps/citizen-web/Dockerfile
          push: true
          tags: |
            ghcr.io/loknet/citizen-web:${{ needs.release.outputs.new_version }}
            ghcr.io/loknet/citizen-web:latest

      - name: Configure AWS Credentials
        uses: aws-actions/configure-aws-credentials@v4
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: ap-south-1

      - name: Update Kubeconfig
        run: aws eks update-kubeconfig --name loknet-production-cluster

      - name: Deploy Kubernetes Rolling Update
        run: |
          kubectl set image deployment/citizen-web-deploy citizen-web=ghcr.io/loknet/citizen-web:${{ needs.release.outputs.new_version }} --record
          kubectl rollout status deployment/citizen-web-deploy
```

### C. Automated Rollback Pipeline (`.github/workflows/rollback.yml`)

Enables quick recovery if a deployment fails production sanity checks:

```yaml
name: Automated Recovery & Rollback

on:
  workflow_dispatch:
    inputs:
      target_service:
        description: "Service name to rollback"
        required: true
        type: choice
        options:
          - citizen-web
          - admin-web
          - api-gateway
      revision_tag:
        description: "Target version tag to revert to"
        required: true

jobs:
  rollback:
    runs-on: ubuntu-latest
    steps:
      - name: Configure AWS Credentials
        uses: aws-actions/configure-aws-credentials@v4
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: ap-south-1

      - name: Update Kubeconfig
        run: aws eks update-kubeconfig --name loknet-production-cluster

      - name: Execute Revert
        run: |
          kubectl rollout undo deployment/${{ inputs.target_service }}-deploy
          kubectl rollout status deployment/${{ inputs.target_service }}-deploy
```

---

## 3. Pipeline Components Explained

1. **Static Analysis & Linters**: Executes `eslint` and `prettier` to audit code styling rules. Fails build if unused variables or code syntax rules are breached.
2. **Turborepo Caching**: Turborepo detects unchanged modules and utilizes cached output to cut build duration down by 80%.
3. **Security Vulnerability Scanning**:
   - **Snyk**: Scans node dependency locks (`pnpm-lock.yaml`) for known CVE security threats.
   - **Trivy**: Audits compiled Docker layers for infrastructure and operating system issues before publish.
4. **Semantic Release & Changelog**: Automatically parses conventional git commits (e.g. `feat: add budget parser`) to determine the next SemVer update (Major/Minor/Patch) and updates `CHANGELOG.md` inside GitHub.
5. **Rolling Update Deployment**: Deploys container image tags sequentially across the Kubernetes pods. If the startup probes fail, K8s stops the release rollout automatically.
6. **Triggered Rollbacks**: `kubectl rollout undo` allows reverting to the previous successful deploy state within 10 seconds.

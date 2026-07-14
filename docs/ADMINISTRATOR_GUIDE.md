# LOKNET Administrator & Content Management Guide

This guide describes LOKNET's role-based access controls, administrative consoles, and content publishing workflows.

## Public Access Authorization Matrix

| User Role                   | Accessible Views                                            | Permissions & Operations                                                                                                       |
| --------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| **Anonymous (Visitor)**     | `/` (Landing), `/projects`, `/finance`, `/gis`              | Read-only. Search public project directories, examine maps and budget outlines.                                                |
| **Authenticated (Citizen)** | All Public pages + Complaints Portal, Subscriptions, Alerts | Write permissions. Submit complaints, follow projects, save workspace preferences, and trigger webhooks.                       |
| **Administrator**           | `/admin-web` control room                                   | Full read/write. Manage tenders, register budgets, review complaints, update zoning classes, and audit identity verifications. |

## Content Management Workflows

1. **Publishing Announcements**: Add a new official notification or alert using the Project Service registry.
2. **Reviewing Complaints**: Navigate to the Complaints tab inside `/admin-web` to assign tickets to city service maintenance squads.
3. **Seeding City Registries**: Use the PostGIS spatial catalog to register newly enrolled cities and infrastructure assets.

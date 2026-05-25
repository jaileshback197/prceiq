# PriceIQ Architecture

Last updated: 2026-03-21

## 1. System Context

PriceIQ is a full-stack TypeScript platform for live pricing visibility, alerting, and optimization workflows.

| Actor / System | Role |
|---|---|
| End User | Uses dashboard, search, compare, wishlist, tracker, and auth flows |
| Frontend SPA | Presents UI and consumes backend APIs |
| Backend API | Handles auth, business logic, and integrations |
| PostgreSQL | Persistent storage for users, orgs, products, rules, alerts, analytics |
| Redis | Queue/caching support for async and high-throughput operations |
| Anthropic API | AI assistant responses and pricing guidance |

## 2. High-Level Topology

```text
Browser
  |
  v
Frontend (React + Vite)
  |
  | HTTPS JSON requests (/api/v1/*)
  v
Backend (Express + TypeScript)
  |\
  | \--> Redis (queue/cache)
  |
  \----> PostgreSQL (Prisma ORM)
```

## 3. Repository Layout

| Path | Ownership |
|---|---|
| `frontend/src` | UI pages, layout, hooks, store, API clients |
| `backend/src` | API routes, controllers, services, middleware, config |
| `backend/prisma` | Data model and migrations |
| `shared/` | Shared package placeholder for cross-workspace assets |
| `run.md` | Deployment and execution runbook |

## 4. Frontend Architecture

### 4.1 Runtime Layers

| Layer | Key Files | Responsibility |
|---|---|---|
| App bootstrap | `frontend/src/main.tsx` | App mount, React Query provider, toast provider |
| Routing | `frontend/src/App.tsx` | Route mapping and lazy loading |
| Layout shell | `frontend/src/components/layout/AppLayout.tsx` | Sidebar, topbar, global chat widget |
| Pages | `frontend/src/pages/*` | Feature-level views (dashboard, analytics, catalog, etc.) |
| State | `frontend/src/store/*` | Auth/session and UI-local state |
| API access | `frontend/src/api/*` + `frontend/src/lib/apiBaseUrl.ts` | HTTP client and endpoint wrappers |

### 4.2 Frontend Request Pattern

1. User action triggers a page-level event.
2. Hook/API layer issues request to backend (`/api/v1/*`).
3. Response updates local component state or global store.
4. UI reflects loading, success, and error states.

## 5. Backend Architecture

### 5.1 Backend Layers

| Layer | Key Files | Responsibility |
|---|---|---|
| Entry | `backend/src/index.ts` | Environment bootstrap and server start |
| App wiring | `backend/src/app.ts` | Middleware setup, CORS, route registration |
| Routing | `backend/src/modules/*/*.routes.ts` | Endpoint definitions |
| Controllers | `backend/src/modules/*/*.controller.ts` | Request parsing + response shaping |
| Services | `backend/src/modules/*/*.service.ts` | Business logic and persistence calls |
| Persistence | `backend/src/config/database.ts`, Prisma client | PostgreSQL access |
| Cross-cutting middleware | `backend/src/middleware/*` | Error handling, rate limiting, auth/tenant context |

### 5.2 Exposed API Surface

| Domain | Base Route |
|---|---|
| Auth | `/api/v1/auth` |
| Users | `/api/v1/users` |
| Products | `/api/v1/products` |
| Rules | `/api/v1/rules` |
| Analytics | `/api/v1/analytics` |
| Competitors | `/api/v1/competitors` |
| Alerts | `/api/v1/alerts` |
| Optimization | `/api/v1/optimization` |
| AI | `/api/v1/ai` |

## 6. Data Model Summary

Primary entities are defined in `backend/prisma/schema.prisma`.

| Entity | Purpose |
|---|---|
| `Organization` | Tenant boundary and parent of user/product/rule data |
| `User` | Authenticated actors with role-based access |
| `Product` | Price-managed catalog item per organization |
| `PriceHistory` | Historical price snapshots for trend analysis |
| `PricingRule` | Configurable optimization conditions and actions |
| `CompetitorProduct` | Competitor listing references and scraped price values |
| `Alert` | Triggered pricing or system notifications |
| `OptimizationRun` | Historical optimization execution metadata |
| `AnalyticsSnapshot` | Periodic metrics snapshots for reporting |

## 7. Authentication Flow

| Step | Action |
|---|---|
| 1 | Frontend posts to `/api/v1/auth/register` or `/api/v1/auth/login` |
| 2 | Backend validates input and checks credentials |
| 3 | Backend issues `accessToken` + `refreshToken` |
| 4 | Frontend stores auth session (localStorage + Zustand) |
| 5 | Protected calls include `Authorization: Bearer <accessToken>` |

## 8. Deployment Architecture

| Component | Hosting |
|---|---|
| Frontend SPA | Vercel project (`frontend` root) |
| Backend API | Vercel project (`backend` root) |
| Database | Neon PostgreSQL |
| Redis | Upstash Redis |

### Production Critical Config

| Variable | Why It Matters |
|---|---|
| `VITE_API_URL` | Determines frontend target backend URL |
| `FRONTEND_URL` | Controls backend CORS allowlist |
| `DATABASE_URL` | Connects backend to PostgreSQL |
| `JWT_SECRET`, `JWT_REFRESH_SECRET` | Required for token signing and auth flow |

## 9. Operational Risks and Guardrails

| Risk | Impact | Guardrail |
|---|---|---|
| Wrong `VITE_API_URL` | Login/signup/API failures | Keep backend base URL only, no `/api/v1` suffix |
| Missing `FRONTEND_URL` update | CORS rejection in browser | Add current frontend domain(s) to backend env |
| Schema drift | Runtime DB errors | Run `prisma migrate` before deploy |
| Token secret mismatch | Auth invalidation | Keep secrets stable per environment |

## 10. Next Architecture Improvements

1. Move static catalog data fully into backend APIs as single source of truth.
2. Add API version contract docs (OpenAPI/Swagger) for client integration safety.
3. Add centralized observability (structured logs + tracing + error aggregation).
4. Introduce CI checks for docs, linting, tests, and migration validation.

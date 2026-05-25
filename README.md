# PriceIQ

PriceIQ is a full-stack price intelligence platform for tracking device prices, comparing listings, and generating pricing insights across marketplaces.

## Live Links

| Surface | URL |
|---|---|
| Frontend (Production) | https://priceiq-saxo.vercel.app/ |
| Backend API (Production) | https://priceiq-backend.vercel.app |
| Backend Health | https://priceiq-backend.vercel.app/health |

## Product Overview

PriceIQ helps ecommerce teams monitor prices, detect opportunities, and make better pricing decisions with a unified dashboard.

### Core Capabilities

| Capability | Description |
|---|---|
| Authentication | Email/password signup and login with JWT access/refresh flow |
| Dashboard | Live summary cards, trends, and quick catalog search |
| Catalog Explorer | Browse products and search by keyword or product link |
| Price Tracking | Track products and monitor trend behavior over time |
| Compare | Compare similar products and pricing data |
| Rules & Alerts | Rule-based optimization and actionable alerts |
| AI Assistant | Guided pricing insights through chat-style assistant |

## Architecture At a Glance

```text
[React + Vite Frontend]
        |
        | HTTPS (REST /api/v1)
        v
[Express API Backend]
        |
        | Prisma ORM
        v
[PostgreSQL]

[Express API Backend] -> [Redis] (queues, cache, rate-oriented workloads)
```

Detailed design is available in [architecture.md](/Users/trylub/Desktop/priceiq-main/architecture.md).

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React 18, TypeScript, Vite, React Router, React Query, Zustand |
| Backend | Node.js, Express 5, TypeScript |
| Database | PostgreSQL + Prisma |
| Cache/Queue | Redis + BullMQ |
| AI Integration | Anthropic SDK |
| Hosting | Vercel (frontend + backend), Neon (Postgres), Upstash (Redis) |

## Repository Structure

| Path | Purpose |
|---|---|
| `frontend/` | UI application (routes, components, API clients, state) |
| `backend/` | REST API, auth, modules, middleware, Prisma integration |
| `shared/` | Shared workspace package placeholder |
| `architecture.md` | Architecture documentation |
| `run.md` | Extended runbook and deployment notes |

## API Modules

| Module | Base Path |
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

## Environment Variables

### Frontend (`frontend/.env`)

| Variable | Required | Example | Notes |
|---|---|---|---|
| `VITE_API_URL` | Yes | `https://priceiq-backend.vercel.app` | Backend base URL only. Do not append `/api/v1`. |

### Backend (`backend/.env`)

| Variable | Required | Example |
|---|---|---|
| `DATABASE_URL` | Yes | `postgresql://...` |
| `JWT_SECRET` | Yes | `change-me` |
| `JWT_REFRESH_SECRET` | Yes | `change-me-too` |
| `PORT` | Yes | `3001` |
| `NODE_ENV` | Yes | `development` or `production` |
| `FRONTEND_URL` | Yes | `https://priceiq-saxo.vercel.app` |
| `REDIS_URL` | Yes | `redis://localhost:6379` or `rediss://...` |
| `ANTHROPIC_API_KEY` | Optional | `sk-ant-...` |
| `RATE_LIMIT_WINDOW_MS` | Optional | `60000` |
| `RATE_LIMIT_MAX` | Optional | `100` |

## Local Development

### 1) Install dependencies

```bash
npm install
```

### 2) Start infrastructure (optional via Docker)

```bash
docker compose up -d postgres redis
```

### 3) Configure env files

```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

### 4) Run database migrations and seed

```bash
npm run db:migrate
npm run db:seed
```

### 5) Start apps

Terminal A:

```bash
npm run dev:be
```

Terminal B:

```bash
npm run dev:fe
```

| Service | Local URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend | http://localhost:3001 |

## Deployment Guide (Vercel)

### Backend Project

| Setting | Value |
|---|---|
| Root Directory | `backend` |
| Framework Preset | `Other` |
| Build Output | Handled by `backend/vercel.json` |
| Entrypoint | `backend/api/index.ts` |

### Frontend Project

| Setting | Value |
|---|---|
| Root Directory | `frontend` |
| Build Command | `npm run build` |
| Output Directory | `dist` |
| Required Env | `VITE_API_URL=https://priceiq-backend.vercel.app` |

## Git Workflow (Recommended)

```bash
# 1. Sync main
git checkout main
git pull origin main

# 2. Create feature branch
git checkout -b codex/docs-readme-architecture

# 3. Stage and commit
git add README.md architecture.md
git commit -m "docs: professionalize readme and architecture"

# 4. Push and open PR
git push -u origin codex/docs-readme-architecture
```

## Documentation

- Runbook: [run.md](/Users/trylub/Desktop/priceiq-main/run.md)
- Architecture: [architecture.md](/Users/trylub/Desktop/priceiq-main/architecture.md)

## License

For private/internal use unless explicitly published with an OSS license.

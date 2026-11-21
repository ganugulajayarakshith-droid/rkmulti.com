# commerce_platform

AI Personal Commerce Platform — a modular monolith built with **FastAPI**,
**SQLAlchemy 2.x**, and **Supabase PostgreSQL**.

One platform, seven businesses: **Veg · Fruits · Kirana · RO Water ·
Alkaline Water · Laundry · Dehydration**.

## Overview

The platform is organised into 64 modules (M01–M64) across three phases:

| Phase | Modules | Scope |
|-------|---------|-------|
| 1 | M01–M60 | Domain business logic (catalog, cart, order, billing, delivery, accounting, franchise, inter-branch, …) |
| 2 | Supabase | SQLAlchemy ORM models + repositories + startup seeding |
| 3 | M61–M64 | Enterprise layer: franchise finance, territory/geospatial, consolidated analytics, governance & compliance |

The architecture is **hybrid**: business rules live in pure, framework-free
domain modules under `modules/`; persistence lives in `core/models.py` and
`core/repositories.py`; the Phase 3 modules add a thin persistence-aware
service layer under `core/services/`, exposed through versioned routers in
`api/v1/`.

## Directory structure

```
commerce_platform/
├── main.py                 # FastAPI entrypoint (M01–M13 + router registration)
├── api/v1/                 # M61–M64 routers
│   ├── franchise_finance.py
│   ├── territories.py
│   ├── analytics.py
│   └── governance.py
├── core/
│   ├── database.py         # engine / session / schema bootstrap
│   ├── models.py           # SQLAlchemy ORM models (23 tables)
│   ├── repositories.py     # data-access layer
│   ├── schemas/            # Pydantic schemas (M61–M64)
│   └── services/           # persistence-aware services (M61–M64)
├── modules/
│   ├── m02_business/ … m60_inter_branch/   # domain modules
│   ├── m61_franchise_finance/
│   ├── m62_territory/
│   ├── m63_multi_branch_analytics/
│   └── m64_franchise_governance/
├── scripts/
│   └── verify_database.py  # schema sync / connection check
└── tests/
    ├── core/               # DB, model, repository, service tests
    ├── api/                # endpoint handler tests
    └── modules/            # one test package per module
```

## Requirements

- Python 3.12+
- PostgreSQL / Supabase (SQLite works for offline dev and tests)

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Configure `.env` (see below).

### `.env`

Copy the template to `commerce_platform/.env` and fill in real values:

```powershell
Copy-Item .env.example .env
```

| Variable | Required | Description |
|----------|----------|-------------|
| `DATABASE_URL` | yes | SQLAlchemy connection URL (Supabase PostgreSQL) |
| `JWT_SECRET_KEY` | yes | Secret used to sign HS256 access tokens |
| `JWT_ALGORITHM` | yes | JWT signing algorithm (default `HS256`) |
| `JWT_ACCESS_TOKEN_EXPIRE_MINUTES` | yes | Access-token lifetime in minutes |
| `API_V1_PREFIX` | yes | Versioned API prefix (default `/api/v1`) |
| `APP_ENV` | no | `development` / `production` |
| `APP_HOST` / `APP_PORT` | no | Bind address for `uvicorn` |
| `CORS_ORIGINS` | no | Comma-separated allowed origins (`*` in dev) |

For offline development/tests you can use SQLite, e.g.
`DATABASE_URL=sqlite:///./dev.db`.

## Run the server

```powershell
cd commerce_platform
uvicorn main:app --reload
```

- Swagger UI: http://127.0.0.1:8000/docs
- OpenAPI JSON: http://127.0.0.1:8000/openapi.json

## Run the tests

```powershell
cd commerce_platform
python -m pytest tests/
```

## Verify the database schema

```powershell
python scripts/verify_database.py           # live Supabase check + create tables
python scripts/verify_database.py --sqlite  # offline DDL check (no credentials)
```

## API reference

All versioned endpoints are mounted under `/api/v1` (configurable via
`API_V1_PREFIX`). `/health`, `/docs`, and `/openapi.json` stay unversioned.

### Core (M01–M13)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check (unversioned) |
| POST | `/api/v1/auth/register` | Register a user |
| POST | `/api/v1/auth/login` | Login (returns a JWT access token) |
| POST | `/api/v1/auth/logout` | Logout |
| GET | `/api/v1/auth/me` | Current user |
| GET | `/api/v1/products` | List / filter products |
| POST | `/api/v1/products` | Create a product |
| GET | `/api/v1/products/{id}` | Get a product |
| PATCH | `/api/v1/products/{id}` | Update a product |
| DELETE | `/api/v1/products/{id}` | Delete a product |
| POST | `/api/v1/cart` | Create a cart |
| GET | `/api/v1/cart/{id}` | Get a cart |
| POST | `/api/v1/cart/{id}/items` | Add a cart item |
| POST | `/api/v1/orders` | Place an order |
| GET | `/api/v1/orders` | List orders |
| GET | `/api/v1/orders/{id}` | Get an order |
| PATCH | `/api/v1/orders/{id}/status` | Update order status |
| POST | `/api/v1/weighings` | Record a weighing |
| GET | `/api/v1/weighings/{item_ref}` | List weighings |
| POST | `/api/v1/bills` | Create a bill / invoice |
| GET | `/api/v1/bills/{id}` | Get a bill |

### M61 — Franchise Finance & Settlement (`/api/v1/franchises`, `/api/v1/settlements`)

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/v1/franchises` | Register a franchisee |
| GET | `/api/v1/franchises` | List franchises |
| GET | `/api/v1/franchises/{franchise_id}` | Ledger summary (income / expense / net profit) |
| POST | `/api/v1/franchises/{franchise_id}/income` | Record income |
| POST | `/api/v1/franchises/{franchise_id}/expenses` | Record expense |
| POST | `/api/v1/franchises/{franchise_id}/settlements` | Generate a settlement |
| GET | `/api/v1/settlements` | List settlements |
| GET | `/api/v1/settlements/{settlement_id}` | Get a settlement |
| POST | `/api/v1/settlements/{settlement_id}/approve` | Approve a settlement |
| POST | `/api/v1/settlements/{settlement_id}/pay` | Mark a settlement paid |
| POST | `/api/v1/settlements/reconcile` | Reconcile expected vs actual payables |

### M62 — Territory & Geospatial Management (`/api/v1/territories`)

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/v1/territories/service-areas` | Create a service area |
| GET | `/api/v1/territories/service-areas` | List service areas |
| GET | `/api/v1/territories/service-areas/{area_id}` | Get a service area |
| POST | `/api/v1/territories/delivery-zones` | Create a delivery zone |
| GET | `/api/v1/territories/delivery-zones` | List delivery zones |
| GET | `/api/v1/territories/delivery-zones/{zone_id}` | Get a delivery zone |
| POST | `/api/v1/territories/serviceability` | Check serviceability by pincode / city |
| GET | `/api/v1/territories/coverage` | Active zones + coverage summary |

### M63 — Consolidated Analytics & Reporting (`/api/v1/analytics`)

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/v1/analytics/branches/{branch_code}/metrics` | Set a branch metric |
| POST | `/api/v1/analytics/branches/{branch_code}/metrics/bulk` | Set many branch metrics |
| GET | `/api/v1/analytics/branches` | List branches + totals |
| GET | `/api/v1/analytics/metrics/{name}` | Metric overview |
| GET | `/api/v1/analytics/metrics/{name}/compare` | Compare branches on a metric |
| POST | `/api/v1/analytics/scorecards/{branch_code}` | Score a branch (weighted) |
| POST | `/api/v1/analytics/reports/income` | Record consolidated income |
| POST | `/api/v1/analytics/reports/expenses` | Record consolidated expense |
| GET | `/api/v1/analytics/reports` | Consolidated Head Office report |

### M64 — Franchise Governance & Compliance (`/api/v1/governance`)

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/v1/governance/policies` | Publish a policy |
| GET | `/api/v1/governance/policies` | List policies |
| GET | `/api/v1/governance/policies/{policy_id}` | Get a policy |
| POST | `/api/v1/governance/policies/{policy_id}/retire` | Retire a policy |
| POST | `/api/v1/governance/controls` | Add a compliance control |
| GET | `/api/v1/governance/controls` | List controls |
| POST | `/api/v1/governance/compliance` | Run a compliance check (scorecard) |
| GET | `/api/v1/governance/compliance/{franchise_id}` | Compliance summary |
| POST | `/api/v1/governance/rules/evaluate` | Evaluate governance rules |
| GET | `/api/v1/governance/audit` | Governance audit trail |

## Conventions

- Money and weight always use `Decimal` (never `float`).
- Every business action is tagged with `business_line`.
- Domain modules are pure (no framework imports); persistence stays in `core/`.
- Important actions record an event, an audit log, and an error code.
- Each domain file has a dedicated test file.


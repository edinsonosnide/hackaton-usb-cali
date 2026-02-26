# Backend

FastAPI backend scaffold for Day 3-4 tasks.

## Run (Local)
1. Create env and install dependencies (with uv or pip).
2. Start server:
   uvicorn app.main:app --reload --app-dir backend

## Docker Run (API + PostgreSQL)
From repository root:

```powershell
docker compose up --build
```

Useful commands:

```powershell
docker compose down
docker compose down -v
```

Health check:

```powershell
Invoke-RestMethod http://localhost:8000/health
```

## Production-Like Compose (API + Worker + PostgreSQL)
From repository root:

```powershell
$env:POSTGRES_PASSWORD="change-me"
docker compose -f docker-compose.prod.yml up --build -d
```

Stop:

```powershell
docker compose -f docker-compose.prod.yml down
```

## Export Runtime Files
- Export packages are written to `<CONTENTFORGE_EXPORT_ROOT_DIR>/exports/...`.
- In local/default mode this maps to `./runtime/exports/...` relative to the process working directory.

## Feedback Optimization Loop
- Store item feedback with:
- `POST /api/v1/workspaces/{workspace_id}/content-items/{item_id}/feedback`
- Build weekly optimization recommendations with:
- `POST /api/v1/workspaces/{workspace_id}/feedback/weekly-optimization`
- The weekly optimization result is also persisted as a workspace knowledge note (`source=feedback_loop_v1`).

## Demo Utilities
- Seed deterministic demo data:
```powershell
docker compose exec api python /app/backend/scripts/seed_demo_data.py
```
- Run full scripted API demo:
```powershell
powershell -ExecutionPolicy Bypass -File .\demo\run_demo_flow.ps1
```

## Notes
- Default DB URL uses local SQLite for quick startup.
- Docker Compose sets `CONTENTFORGE_DATABASE_URL` to PostgreSQL.
- Production target remains PostgreSQL per architecture lock.

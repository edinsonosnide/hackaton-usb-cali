# Demo Runbook

## 1) Purpose
Run a reliable 7-minute demo from a clean environment, with fallback artifacts ready.

## 2) Option A: Local Compose (Fastest)
From repo root:

```powershell
docker compose up --build -d
Invoke-RestMethod http://localhost:8000/health
```

Seed deterministic demo data:

```powershell
docker compose exec api python /app/backend/scripts/seed_demo_data.py
```

Run full API demo flow:

```powershell
powershell -ExecutionPolicy Bypass -File .\demo\run_demo_flow.ps1
```

## 3) Option B: Production-Like Compose
From repo root:

```powershell
$env:POSTGRES_PASSWORD="change-me"
docker compose -f docker-compose.prod.yml up --build -d
Invoke-RestMethod http://localhost:8000/health
```

Then run the same seed and demo scripts:

```powershell
docker compose -f docker-compose.prod.yml exec api python /app/backend/scripts/seed_demo_data.py
powershell -ExecutionPolicy Bypass -File .\demo\run_demo_flow.ps1
```

## 4) Fallback Artifacts
If live API flow fails, present these files:

- `demo/fallback/ig_reel_package.json`
- `demo/fallback/ig_post_package.json`
- `demo/fallback/fb_post_package.json`

## 5) Expected End State
- One demo workspace exists with brand profile and knowledge.
- One campaign brief and one weekly content plan exist.
- Three content items are exported (`ig_reel`, `ig_post`, `fb_post`).
- Feedback entries exist and weekly optimization note is generated.

## 6) Cleanup
Local:

```powershell
docker compose down
```

Production-like:

```powershell
docker compose -f docker-compose.prod.yml down
```

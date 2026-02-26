# Frontend

This frontend is a **ReactJS** application built with **Next.js (App Router)**.

## Stack
- Framework: ReactJS (`react`, `react-dom`)
- Runtime Framework: Next.js
- Language: TypeScript
- Styling: Tailwind CSS

## Run
```powershell
npm.cmd run dev
```

## Build
```powershell
npm.cmd run build
```

## Docker
Build image from repo root:
```powershell
docker compose build frontend
```

Run frontend + backend + db:
```powershell
docker compose up -d frontend api db
```

## Notes
- This replaced the previous Vite scaffold.
- Main UI entry is `frontend/app/page.tsx`.

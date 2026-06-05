# Frontend Metrics Dashboard Setup

The frontend `Grafana` tab now renders charts directly from backend request logs.
It does not embed the Grafana login page or require an iframe.

## Files

- `frontend/src/pages/Grafana.tsx`: renders the metrics charts in React.
- `frontend/src/api/api.ts`: fetches recent request logs from `/dashboard/requests`.
- `frontend/.env`: points the frontend to the backend with `VITE_API_URL`.
- `prometheus.yml`, `docker-compose.monitoring.yml`, and `grafana/`: optional Prometheus/Grafana setup if you still want external monitoring later.

## Run Order

1. Start the backend on port `8000` from the project root:

```powershell
.\start_backend.ps1
```

2. Start the frontend:

```bash
cd frontend
npm.cmd run dev -- --host 127.0.0.1
```

3. Open the frontend and click `Grafana`:

```text
http://127.0.0.1:5173/
```

## Dashboard Panels

- Total Requests
- Total Tokens
- Total Cost
- Error Rate
- Provider Usage
- Provider Health
- Latency
- Cost Per Tenant

Generate a few chat requests first. The charts show data from recent backend request logs.

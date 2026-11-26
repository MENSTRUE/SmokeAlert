# SmokeAlert React frontend

React 19 + TypeScript + Vite. Uses the real FastAPI backend. Local-only image upload, scaled bounding-box overlay, ranked results, model readiness, metrics read from API and safety disclaimers. No fabricated output, no live camera, no alerts.

From root: `powershell -ExecutionPolicy Bypass -File scripts/START_FRONTEND.ps1` and browse `http://127.0.0.1:5173`. For deployment set `VITE_API_BASE_URL`; allow origin in backend `CORS_ORIGINS`. Run `npm.cmd run build` in this directory for a compile check. Requires Node.js and npm. Clear preview to avoid retaining a photo after use. No server-side image storage is deliberately implemented.

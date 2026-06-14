# TeleDrive MVP - Working Plan Tracker

## Step 1 — Backend foundation + core dependencies
- [ ] Add core config, security (JWT), auth dependencies
- [ ] Add SQLAlchemy engine/session + models
- [ ] Add Alembic baseline
- [ ] Add Redis usage for OTP/rate limits (with DB fallback if needed)

## Step 2 — MVP auth endpoints
- [ ] Implement /send-otp
- [ ] Implement /verify-otp (issue access+refresh)
- [ ] Implement /refresh-token (rotation)
- [ ] Implement /logout and /logout-all
- [ ] Secure /api/auth/profile

## Step 3 — MVP file metadata APIs (Telegram stubbed)
- [ ] Add POST /api/files (create metadata)
- [ ] Add GET /api/files (list by user)

## Step 4 — Frontend scaffold
- [ ] Add Vite React+TS+Tailwind project files
- [ ] Implement login (phone + OTP)
- [ ] Implement dashboard (fetch /api/files)
- [ ] Add React Query + API client

## Step 5 — Infra fixes
- [ ] Add missing infra/frontend.Dockerfile
- [ ] Ensure nginx serves built frontend + proxies /api/

## Step 6 — Verification
- [ ] docker compose up --build -d
- [ ] Apply migrations
- [ ] Verify swagger + auth flow + files API


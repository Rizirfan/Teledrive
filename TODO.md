# TeleDrive - Implementation TODO

## Phase 0: Project scaffold
- [x] Create repository root structure (backend, frontend, infra)
- [ ] Add top-level README.md skeleton (if missing)

## Phase 1: Backend foundation
- [ ] Add configuration management (env + pydantic settings)
- [ ] Add logging + structured error handling
- [ ] Add JWT auth + refresh tokens (rotation)
- [ ] Add mobile OTP flow (rate limiting + OTP expiration)
- [ ] Add RBAC (Admin/User) and secure middleware
- [ ] Add database integration (SQLAlchemy models)
- [ ] Add Alembic migrations baseline
- [ ] Add Redis integration (rate limiting + OTP storage)

## Phase 2: Core API endpoints (MVP)
- [ ] Implement auth endpoints: send-otp, verify-otp, refresh-token, logout, logout-all
- [ ] Implement profile endpoint requiring JWT
- [ ] Add minimal file metadata model + APIs:
  - [ ] POST /api/files (create metadata entry; Telegram upload stubbed)
  - [ ] GET /api/files (list user files)
- [ ] Add authorization dependencies used by routers

## Phase 3: Frontend (MVP)
- [ ] Scaffold React+TS+Tailwind app (Vite)
- [ ] Auth pages (mobile + OTP verify)
- [ ] Dashboard skeleton + file list (calls /api/files)
- [ ] React Query + API client + auth token storage

## Phase 4: Deployment
- [ ] Fix infra docker-compose/build for frontend (ensure frontend build actually exists)
- [ ] Add env templates for backend + frontend
- [ ] Ensure Nginx /api proxy works end-to-end

## Phase 5: Quality
- [ ] Add API docs improvements (OpenAPI)
- [ ] Add minimal tests (auth + profile)


# TeleDrive Deployment (Docker + Nginx)

## Prerequisites
- Docker Desktop / Docker Engine
- Valid Telegram bot/client configuration (API ID/hash, bot token or session)

## Steps
1. Create `.env` files from templates under `infra/`.
2. Build and run:
   - `docker compose up --build -d`
3. Run migrations (inside backend container):
   - `alembic upgrade head`
4. Verify:
   - Swagger: `/api/docs`
   - Frontend: `/`

## Nginx
- Serves React build as static content
- Proxies `/api/*` to backend


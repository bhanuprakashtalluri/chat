# AI Assistant Demo

A portfolio project for streaming chat, cited web search, document Q&A, and user-approved email drafts. The starter currently serves a preview page and a FastAPI health endpoint. No service accounts or API keys are needed to run it.

```mermaid
flowchart LR
  Browser["React + Tailwind"] -->|"/api"| API["FastAPI"]
```

## Run locally

Requires Node.js 22.22.2+ in the Node 22 line (or 24.15+ in Node 24, or Node 26+), Python 3.12, and uv.

Start the API:

```sh
cd backend
uv sync --locked
uv run --locked uvicorn app.main:app --reload
```

In another terminal:

```sh
cd frontend
npm ci
npm run dev
```

Open [the app](http://localhost:5173) or check [the API through the Vite proxy](http://localhost:5173/api/health).

If port 8000 is in use, start Uvicorn with `--port 8001` and run `API_PROXY_TARGET=http://127.0.0.1:8001 npm run dev` in the frontend.

## Verify

- Frontend (`frontend`): `npm run lint`, `npm run typecheck`, `npm test`, `npm run build`.
- Backend (`backend`): `uv run --locked ruff check .`, `uv run --locked mypy app tests`, `uv run --locked pytest`, `uv build`.

## Preview deployment

Import the repository root into a personal [Vercel Hobby](https://vercel.com/docs/plans/hobby) project. Set `APP_ENV=production` for hosted previews as well as production. Vercel Services routes `/api/*` to FastAPI and the other paths to Vite. Verify `/` and `/api/health` on the preview URL. No preview URL is configured here yet.

| Environment variable | Purpose |
|---|---|
| `APP_ENV` | `development` (default), `test`, or `production`. Production disables the API docs and OpenAPI schema. |
| `API_PROXY_TARGET` | Local Vite `/api` proxy target. Defaults to `http://127.0.0.1:8000`; not used in hosted deployments. |

This demo is intended to stay within free tiers. Do not enable paid plans or overages; when provider quotas are reached, the corresponding feature should pause instead.
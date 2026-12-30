# Digital Human Assistant — starter

A modular local-first starter for a personal AI assistant. Includes text chat, browser WebRTC speech-to-speech, transcript display, project selector, local conversation history, explicit memory controls, and a pluggable tool registry. The avatar is a stylized animated placeholder; replace `Avatar.tsx` with a Ready Player Me / Three.js / other renderer without changing the backend.

## Requirements
- Python 3.11+
- Node.js 20+
- An OpenAI API key with access to the configured text and realtime models

## Run

### 1. Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Windows: copy .env.example .env
# Set OPENAI_API_KEY in backend/.env
uvicorn app.main:app --reload --port 8000
```

### 2. Frontend
In another terminal:
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```
Open the Vite URL shown (usually http://localhost:5173). Microphone access works on localhost or HTTPS.

## What's included
- `POST /api/chat`: Responses API text chat; the frontend sends recent messages for short-term context.
- `POST /api/realtime/session`: server creates a short-lived Realtime client secret. The permanent API key never goes to the browser.
- `backend/app/tools/registry.py`: metadata/permission/handler interface for future tools. No dangerous tools are enabled by default.
- Memory is explicit and browser-local in this starter. It is not silently uploaded or persisted on the server.
- Project switching is currently UI/local state; per-project persistence and project-specific tools are planned extension points.

## Important limitations
This is a runnable foundation, not a finished production product. It has no user authentication, server-side database, cloud sync, avatar model, or enabled file/shell/email tools. Do not expose it publicly until authentication, authorization, persistent storage policy, CSRF/CORS restrictions, rate limits, and deployment hardening are added. Browser Realtime audio is speech-to-speech; interruption and turn-taking are handled by the Realtime session. Exact event payloads can evolve, so verify against the current OpenAI docs if updating the API/model.

## Configuration
- `OPENAI_API_KEY`: backend only
- `OPENAI_TEXT_MODEL`: default `gpt-5.5`
- `OPENAI_REALTIME_MODEL`: default `gpt-realtime-2.1`
- `VITE_API_BASE`: default `http://localhost:8000`

## Roadmap
1. Add a database (SQLite for local use, Postgres for deployment) and authenticated users.
2. Persist conversations and project data with explicit retention controls.
3. Add vetted tools one at a time with schemas, permission checks, confirmation gates, audit logs, and timeouts.
4. Add a 3D avatar renderer and drive mouth movement from audio amplitude / model events; true phoneme-level lip sync needs avatar/provider support.
5. Add tests, structured logs with redaction, and rate limits before deployment.

============================================================

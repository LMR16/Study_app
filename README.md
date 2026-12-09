# Study App

A **local-first, ADHD-friendly study application** built for Control & Automation Engineering — combining an Obsidian-compatible Markdown vault, OneNote-style folder & tab navigation, an Excalidraw infinite canvas, structured Math & Physics concept sheets, spaced repetition, and Gemini AI active-recall ("Grill Me") sessions.

## Workspace Structure

- [`backend/`](./backend/) — Python 3.12 + FastAPI + `google-genai` API managed with `uv`.
- [`frontend/`](./frontend/) — Planned local web UI (React + TypeScript + Vite + Tailwind + shadcn/ui + Excalidraw + KaTeX).
- [`vault/`](./vault/) — Local Obsidian-compatible knowledge base (`.md` notes, `.excalidraw` canvases, and Math/Physics concept templates).
- [`docs/`](./docs/) — Tech stack ([`docs/TOOLS.md`](./docs/TOOLS.md)) and architecture ([`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md)).
- [`.agents/skills/`](./.agents/skills/) — Curated AI coding agent skills from [`mattpocock/skills`](https://github.com/mattpocock/skills).

## Getting Started (Backend)

```bash
cd backend
cp .env.example .env
uv sync
uv run study-app-backend
```

Verify health endpoint at `http://127.0.0.1:8000/health`, or run checks:

```bash
cd backend
uv run pytest
uv run ruff check .
uv run pyright
```

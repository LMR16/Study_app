# AGENTS.md — Study App Workspace Rules

## Project Overview

**Study App** is a local-first study application built for a Control & Automation Engineering student with ADHD. It combines:
- An **Obsidian-compatible local vault** (`vault/`) using plain Markdown (`.md` + YAML frontmatter) and Excalidraw (`.excalidraw`) files as the source of truth.
- **OneNote-style navigation** (folders/subfolders on the left, open tabs on the right) and an **embedded infinite canvas** (`@excalidraw/excalidraw`).
- **Math & Physics Concept Sheets** with core equations (LaTeX/KaTeX), 3-level solved examples (Easy, Medium, Hard/job-interview level), historical discovery context, and real-world engineering applications.
- **Gemini AI integration** (`google-genai`) for revision, concept explanation, and interactive "Grill Me" active recall.
- **Local SQLite index** (gitignored) for full-text search, spaced-repetition schedules, and AI session history.

## Repository Layout

- `backend/` — Python 3.12 FastAPI service managed exclusively with **`uv`**.
- `frontend/` — React + TypeScript + Vite + Tailwind CSS + shadcn/ui + Excalidraw + KaTeX (`npm`).
- `vault/` — Plain `.md` and `.excalidraw` study files (**tracked in Git**; never commit `.sqlite`/`.db` files).
- `docs/` — Architecture, tooling (`docs/TOOLS.md`), and feature specs.
- `.agents/skills/` — Installed AI agent skills (including Matt Pocock's engineering workflow skills).

## Mandatory Engineering Conventions

### Backend (`backend/`)
- Always use **`uv`** (`uv sync`, `uv run ...`, `uv add ...`) from `backend/`. Do not use raw `pip` or global Python.
- Keep `vault/` as the canonical source of truth. SQLite is a rebuildable index + state store and must remain gitignored.
- Never hardcode secrets or commit `.env` files. Load `GEMINI_API_KEY` and config via `pydantic-settings` (`backend/.env`).
- Before finishing any backend change, run:
  ```bash
  cd backend
  uv run pytest
  uv run ruff check .
  uv run pyright
  ```

### Frontend (`frontend/`)
- Use TypeScript with strict typing (`npm` as package manager).
- Keep the UI uncluttered and ADHD-friendly: clear hierarchy, minimal visual noise, keyboard-friendly navigation.
- Render math with KaTeX (`$...$` / `$$...$$`) and infinite canvas drawings with `@excalidraw/excalidraw`.

### AI Workflow Skills
Use the skills in `.agents/skills/` (from `mattpocock/skills`) to keep engineering disciplined:
- Interview & clarify requirements before coding (`grill-me`, `grill-with-docs`).
- Write clear specs and tickets before big features (`to-spec`, `to-tickets`).
- Build cleanly with test-driven development (`implement`, `tdd`, `codebase-design`, `improve-codebase-architecture`).
- Debug, review, teach, and preserve context across sessions (`diagnosing-bugs`, `code-review`, `teach`, `handoff`).

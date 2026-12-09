# Tools & Tech Stack

This document lists the tools, libraries, and architectural choices powering **Study App** — a local-first, ADHD-friendly study environment for Control & Automation Engineering (combining an Obsidian-compatible vault, OneNote-style folder/tab navigation, an infinite canvas, Math/Physics concept sheets, spaced repetition, and Gemini AI study & grill-me workflows).

---

## 1. Backend (`backend/` — Python 3.12 + `uv`)

| Tool / Library | Purpose | Status |
| :--- | :--- | :--- |
| **[uv](https://docs.astral.sh/uv/)** | Fast Python package, virtualenv, and script runner (`uv sync`, `uv run`) | Installed (`backend/pyproject.toml`) |
| **Python 3.12** | Core backend runtime | Installed (`backend/.python-version`) |
| **FastAPI** | Local REST/SSE API connecting the web UI, vault filesystem, SQLite index, and Gemini | Installed |
| **Uvicorn (`standard`)** | ASGI server for running FastAPI locally | Installed |
| **Pydantic v2 + `pydantic-settings`** | Strict request/response schemas and typed `.env` configuration | Installed |
| **`google-genai`** | Official Google Gemini SDK for AI tutoring, concept generation (3-level examples, history, applications), and interactive "Grill Me" sessions | Installed |
| **SQLite (`sqlite3` / `aiosqlite`)** | Local, gitignored database for full-text search (FTS5), spaced-repetition (SRS) schedules, and Gemini quiz/grill history | Planned (stdlib `sqlite3` available now) |
| **`python-frontmatter` + `watchdog`** | Parsing YAML frontmatter from Markdown notes and watching `vault/` for external edits (e.g., from Obsidian) | Planned |

### Backend Quality & Testing Tools

| Tool | Purpose | Status |
| :--- | :--- | :--- |
| **Pytest + `httpx`** | Automated unit and API testing (TDD workflow) | Installed (`dev` group) |
| **Ruff** | Ultra-fast Python linter and formatter | Installed (`dev` group) |
| **Pyright** | Static type checking for Python | Installed (`dev` group) |

---

## 2. Frontend (`frontend/` — Local Web App)

Runs locally in the browser and communicates with FastAPI on `127.0.0.1:8000` (can optionally be wrapped into a native desktop app with **Tauri** later without rewriting the UI).

| Tool / Library | Purpose | Status |
| :--- | :--- | :--- |
| **Node.js (v20+) & `npm`** | JavaScript runtime and frontend package manager | Installed locally (`node v20.20.2`, `npm 10.8.2`) |
| **React + TypeScript + Vite** | Fast local SPA framework with strict static typing and instant HMR | Planned (to be scaffolded in `frontend/`) |
| **Tailwind CSS + shadcn/ui + Lucide Icons** | Clean, low-clutter, ADHD-friendly UI with OneNote-style folder/sub-folder sidebar + right-hand tab workspace | Planned |
| **Excalidraw (`@excalidraw/excalidraw`)** | Embedded open-source infinite canvas saving native `.excalidraw` JSON files locally inside `vault/` | Planned |
| **CodeMirror 6 (or TipTap) + `react-markdown` + `remark-math` / `rehype-katex` + KaTeX** | Rich Markdown editing and fast LaTeX math/physics equation rendering | Planned |
| **TanStack Query + Zustand** | Server state synchronization with FastAPI and lightweight client UI/tab state | Planned |
| **Vitest + Testing Library** | Frontend unit and component tests | Planned |

---

## 3. Data & Storage Model (Local-First Hybrid)

| Layer | Format / Location | Git Tracked? | Role |
| :--- | :--- | :--- | :--- |
| **Notes & Concept Sheets** | Plain Markdown (`.md`) + YAML frontmatter in `vault/` | **Yes** | Human-readable, Obsidian-compatible source of truth |
| **Infinite Canvases** | Native `.excalidraw` JSON files in `vault/` | **Yes** | Editable locally in Study App or standalone Excalidraw |
| **Search Index, SRS & AI State** | Local SQLite DB (e.g., `.study-app/index.sqlite`) | **No** (`.gitignore`) | Rebuildable index for FTS5 search, spaced repetition intervals, and Gemini grill-me transcripts |

---

## 4. AI Engineering Workflow & Skills (`.agents/`)

| Tool / Custom Skill | Purpose | Location |
| :--- | :--- | :--- |
| **Matt Pocock Skills (`mattpocock/skills`)** | Curated software engineering & productivity skills (`grill-me`, `grill-with-docs`, `to-spec`, `to-tickets`, `implement`, `tdd`, `codebase-design`, `improve-codebase-architecture`, `diagnosing-bugs`, `code-review`, `handoff`, `teach`) | `.agents/skills/` |
| **Project Rules (`AGENTS.md`)** | Persistent workspace conventions, `uv` commands, and architectural guardrails loaded by AI coding agents | `AGENTS.md` |

---

## 5. Version Control & Editor Tooling

| Tool | Purpose |
| :--- | :--- |
| **Git + GitHub** | Source control and vault backup (`https://github.com/LMR16/Study_app.git`) |
| **VS Code (`.vscode/settings.json`)** | Workspace interpreter and pytest configuration pointing to `backend/.venv` |

# Architecture Overview

## Core Principles

1. **Local-First & Plain-File Source of Truth**: Every study note (`.md` with YAML frontmatter) and infinite canvas (`.excalidraw`) lives as a regular file inside `vault/`. You always own your data and can open `vault/` directly in Obsidian at any time.
2. **ADHD-Friendly Navigation & Focus**:
   - **OneNote-inspired layout**: Hierarchical folders (`math/`, `physics/`, `control-and-automation/`) on the left, with sub-pages and notes opening cleanly in tabs on the right.
   - **Structured Concept Sheets**: Standardized Math & Physics sheets (`vault/_templates/concept-sheet.md`) with a quick intuition hook, core equation, 3-level worked examples (Easy / Medium / Hard), historical discovery context, and real-world engineering applications.
   - **Active Recall & Gemini "Grill Me"**: Interactive Socratic questioning and spaced repetition backed by `google-genai` and local SQLite state.
3. **Clean Separation of Concerns**:
   - `backend/` — FastAPI + `uv` service that owns filesystem reads/writes to `vault/`, SQLite indexing/SRS state, and Gemini API calls.
   - `frontend/` — Local React + TypeScript + Vite SPA that renders the OneNote-style workspace, Markdown/KaTeX equations, Excalidraw infinite canvas, and Gemini study panels.
   - `vault/` — Tracked knowledge base (Markdown notes, templates, `.excalidraw` canvases).

## Directory Layout

```text
Study_app/
├── .agents/skills/     # AI coding agent skills (Matt Pocock curated engineering set)
├── .vscode/            # VS Code workspace settings
├── AGENTS.md           # Project rules and conventions for AI assistants
├── backend/            # Python 3.12 + uv + FastAPI + google-genai
│   ├── pyproject.toml
│   ├── src/study_app/
│   └── tests/
├── docs/               # Technical documentation (TOOLS.md, ARCHITECTURE.md, specs)
├── frontend/           # React + TypeScript + Vite + Excalidraw + KaTeX (planned)
└── vault/              # Local Obsidian-compatible knowledge base (tracked in Git)
    ├── _templates/
    ├── canvases/
    ├── control-and-automation/
    ├── math/
    └── physics/
```

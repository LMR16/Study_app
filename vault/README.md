# Study Vault

This directory is the **local-first, Obsidian-compatible knowledge base** for Study App.
Plain Markdown (`.md` with YAML frontmatter) and Excalidraw (`.excalidraw`) files live here as the source of truth, and are version-controlled in Git.

## Folder Structure

- `_templates/` — Reusable Markdown templates (such as `concept-sheet.md` for Math & Physics fundamentals).
- `math/` — Core mathematics topics (`calculus/`, `linear-algebra/`, `differential-equations/`, ...).
- `physics/` — Core physics topics (`kinematics/`, `energy-and-power/`, `waves/`, `electromagnetism/`, ...).
- `control-and-automation/` — Engineering-specific subjects (`control-systems/`, `signals-and-systems/`, ...).
- `canvases/` — Standalone `.excalidraw` infinite canvases (or co-locate canvases next to notes).

## Conventions

- Use **kebab-case** for filenames (e.g. `kinetic-energy.md`, `laplace-transform.md`).
- Include YAML frontmatter (`title`, `subject`, `topic`, `tags`, `status`) so the backend SQLite index and spaced-repetition engine can organize and surface cards automatically.
- Write equations in standard LaTeX (`$...$` inline, `$$...$$` display) so both KaTeX in Study App and Obsidian render them seamlessly.

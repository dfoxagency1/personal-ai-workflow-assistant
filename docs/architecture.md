# Architecture

## One-line summary

Request → plan → run (logged steps) → structured result → Markdown / PDF
from the same data. Memory is separate and opt-in.

## Components

- **Assistant (`assistant.py`)** — understands a plain-language request,
  picks a workflow, runs its browser steps, returns a structured result.
- **ConsentMemory (`memory.py`)** — local JSON store. Nothing is stored
  without explicit consent. No network. `clear()` wipes it.
- **BrowserTasks (`browser_tasks.py`)** — a task is a named step with an
  instruction and an `expected_check`. Status is `done` only when the
  check passes. The starter `run()` plans and logs; a real browser
  driver plugs in here (see below).
- **Workflows (`workflows.py`)** — named, repeatable shapes of work.
  Dfox Agency workflows first: content-draft, seo-brief, client-report,
  outreach-follow-up.
- **Documents / PDF (`documents.py`, `pdf_report.py`)** — a `Report`
  is data. Markdown and PDF render from it, so outputs cannot drift.
- **CLI (`cli.py`)** — `chat`, `report`, `workflows`, `memory`.

## Browser driver (planned)

The driver will be a separate adapter with one job: take a `BrowserTask`,
open the URL, follow the instruction, run `expected_check`, and return
evidence (page title / quoted line / screenshot path). The adapter must
never mark a task done on a failed check, and must log every navigation.

## Design decisions

1. **Data first, rendering second** — reports are built as data, then rendered.
2. **No invented results** — unverified steps are reported as unverified.
3. **Memory is optional** — the assistant works with an empty store.
4. **Stdlib-first starter** — the core runs with no required dependencies,
   so it is easy to review and run. PDF is the only optional dependency.
5. **Small and reviewable** — one clear module per concern, smoke tests
   for the happy paths.

## What is not in scope yet

Live browser driving, any hosted AI model call, accounts / sync, and
scheduled jobs. Each of those is a separate, reviewed addition — see
`roadmap.md`.

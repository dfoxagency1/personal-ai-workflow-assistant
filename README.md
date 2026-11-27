# personal-ai-workflow-assistant

An AI-powered personal assistant and workflow automation tool, in early development.

The goal is practical, not a demo: a single workflow that talks to you naturally,
remembers relevant preferences **with your consent**, runs browser-based tasks,
prepares documents, builds structured reports, and generates PDFs — so individuals
and small businesses spend less time on repetitive work.

> **Status:** early development (`v0.1.0-alpha`). Planning and documentation phase
> plus a working starter implementation. Not publicly released yet — no download
> statistics, active users, or production usage to report at this stage.

## The gap it fills

Conversational assistants answer questions. Workflow tools automate steps.
Few tools do both end-to-end in one place: understand the request, keep the
context that matters, do the browser and document work, and hand back a
finished, checkable result (a draft, a report, a PDF).

This project is built to close that gap.

## What it does (planned + starter)

- **Natural, emotionally aware conversation** — plain-language requests,
  clarification only when a choice really changes the outcome.
- **Consent-first memory** — preferences and context are stored locally,
  only when you opt in, and you can inspect or delete them at any time.
  See [`docs/privacy-consent.md`](docs/privacy-consent.md).
- **Browser-based task execution** — queued, logged tasks (research, checking
  a page, collecting structured data) with a clear record of what was done.
- **Document preparation** — drafts, briefs, and client-facing documents
  from structured input, not free-form pasting.
- **Structured reporting + PDF generation** — a report is built as data
  first (title, sections, tables, findings), then rendered to Markdown
  and PDF from the same source.

## Built for real work: Dfox Agency

The first real workflow target is [Dfox Agency](https://dfoxagency.com) —
website design, content writing, SEO-related work, PDF reports, visual
design, and client outreach. Example workflows in
[`src/personal_ai_workflow_assistant/workflows.py`](src/personal_ai_workflow_assistant/workflows.py):

- `content-draft` — outline + draft for a client page or article
- `seo-brief` — keyword / structure brief for a page
- `client-report` — structured report + PDF for a client
- `outreach-follow-up` — follow-up draft from a short note

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .

# See what the assistant can do
python -m personal_ai_workflow_assistant --help

# A short, local demo (no network, no account needed)
python -m personal_ai_workflow_assistant chat --message "Help me plan a client report for Dfox Agency"

# Build a sample structured report + PDF
python -m personal_ai_workflow_assistant report --title "Sample Client Report" --output out/sample-report
```

Python 3.10+ is required. PDF output needs `reportlab`
(`pip install reportlab`); without it, Markdown output still works and
the CLI tells you what is missing.

## Project layout

```
src/personal_ai_workflow_assistant/
  assistant.py      Core assistant: understand request -> plan -> run -> report
  memory.py         Consent-first local preferences / context store
  browser_tasks.py  Queued browser-task abstraction (plan, log, verify)
  workflows.py      Ready-made workflows (Dfox Agency first)
  documents.py      Structured document / report builder (Markdown)
  pdf_report.py     PDF rendering from the same structured report
  cli.py            Command-line interface
docs/
  architecture.md   System architecture and design decisions
  feature-spec.md   Feature specifications
  roadmap.md        Roadmap from alpha to a usable release
  privacy-consent.md  How memory and consent work
tests/
  test_smoke.py     Smoke tests for the starter
```

## Architecture in one paragraph

A request goes through `Assistant`: it is understood, turned into a small
plan (which workflow, which steps), executed step by step with a log, and
returned as a structured result. Memory is a separate, opt-in store — the
assistant can work with no memory at all. Documents and PDFs are rendered
from the same structured report object, so the Markdown and the PDF never
drift apart. See [`docs/architecture.md`](docs/architecture.md).

## Contributing

Small, honest contributions are welcome: bug fixes, clearer docs, a new
workflow, a test. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) first — in
particular, do not submit fake usage numbers, fake contributors, or
automated bulk PRs.

## License

MIT — see [`LICENSE`](LICENSE).

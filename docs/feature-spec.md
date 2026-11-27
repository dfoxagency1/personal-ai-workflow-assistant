# Feature specification (v0.1.0-alpha)

## 1. Conversational assistance

- Input: one plain-language request (CLI `--message` for now).
- Behaviour: match the request to a workflow; if none matches clearly,
  ask one clarifying question instead of guessing.
- Tone: natural, direct, to the point. No filler, no invented detail.

## 2. Consent-first memory

- `memory consent` records opt-in locally (`data/memory.json`).
- `memory show` prints exactly what is stored. `memory clear` wipes it.
- `set()` without consent stores nothing and returns `False`.
- No memory is ever sent to a server by this code.

## 3. Browser-based task execution

- Tasks are queued per workflow (`browser_tasks.queue_for_workflow`).
- Each task has: name, URL, instruction, expected check, status, result, log.
- Starter status is honest: tasks are *planned*, and the log says the
  browser driver is not connected yet. Live driving is a roadmap item.

## 4. Document preparation

- `report` builds a `Report` from workflow + title + topic.
- Output: Markdown file, always. PDF as well when `reportlab` is installed.
- A report never contains a number or claim that was not supplied or verified.

## 5. Structured reporting + PDF

- Same `Report` object → Markdown and PDF. Tables render in both.
- PDF: A4, title, sections, bullets, tables (reportlab).

## Acceptance criteria for v0.1

- `python -m personal_ai_workflow_assistant workflows` lists 5 workflows.
- `chat` returns a plan and lists its browser steps.
- `report` writes a Markdown file and (with reportlab) a PDF.
- `pytest` smoke tests pass.

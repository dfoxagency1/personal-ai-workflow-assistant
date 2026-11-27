# Roadmap

## v0.1.0-alpha — now

- [x] Project structure, README, architecture, feature spec
- [x] Consent-first local memory
- [x] Workflow routing + browser-task model (planned steps, logged)
- [x] Structured report → Markdown + PDF
- [x] CLI (`chat`, `report`, `workflows`, `memory`) + smoke tests

## v0.2 — next

- [ ] Real browser driver adapter (one adapter, evidence per task)
- [ ] Config file for agency defaults (Dfox Agency: tone, report format)
- [ ] More workflows from real client work, each with its checks
- [ ] `pytest` coverage for report rendering and memory

## v0.3 — later

- [ ] Optional hosted model integration (explicitly configured, never default)
- [ ] Scheduled / recurring workflows with a run log
- [ ] Release packaging (PyPI) only once the tool is genuinely usable
      and documented — no release is claimed before it exists.

## Non-goals

- Inflating usage, downloads, stars, or contributor counts.
- Claiming a release, users, or ecosystem impact that does not exist yet.
- Storing user data without consent, or sending it anywhere silently.

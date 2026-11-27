# Contributing

## Welcome

Small, honest contributions are welcome: a bug fix, a clearer doc,
a new workflow, a test.

## How to contribute

1. Fork the repo, create a branch, make one focused change.
2. Run the smoke tests: `pytest` (after `pip install -e .[dev]`).
3. Open a pull request that says what changed and how you checked it.

## Ground rules

- Do not submit fake usage numbers, fake contributors, automated
  bulk PRs, or anything designed to inflate metrics. Such PRs will
  be closed, and the activity will be discounted — it also puts
  any open-source program application at risk.
- Do not commit real user data, credentials, or anything from
  `data/`. That folder is git-ignored for a reason.
- Keep changes small and reviewable. One workflow or one fix per PR.
- Docs changes must match the code. If behaviour changes, update
  `docs/feature-spec.md` in the same PR.

# Privacy and consent

## Principle

This assistant remembers nothing unless you say so, and everything it
does remember lives on your own machine, in a file you can read.

## How it works

- Memory is off by default. `ConsentMemory` starts with
  `consent_given = False`.
- Run `memory consent` to opt in. Only then does `set()` store anything.
- Storage is `data/memory.json` (local JSON: consent flag + preferences).
  `data/` is git-ignored — real user preferences are never committed.
- `memory show` prints the whole store. `memory clear` deletes the
  preferences (consent stays recorded as revoked/empty until re-given).
- This code makes no network calls from the memory module.

## What is stored

Only what you explicitly ask to remember — for example a preferred
language, a default client, or a report format. No passwords, no
credentials, no browsing history, no message contents.

## Deletion

Delete `data/memory.json`, or run `memory clear`. Either removes the
stored preferences.

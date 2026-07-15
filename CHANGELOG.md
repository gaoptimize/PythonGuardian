# Changelog

All notable changes to Python Guardian are recorded here.

## 0.1.0 - 2026-07-15

- Added Windows Explorer commands for running `.py` and `.pyw` files with an
  argument form or under Codex supervision.
- Added the `PyGuard script.py [arguments]` command-line interface and the
  equivalent `pyguardian` alias.
- Added a single resident Guardian broker with a durable SQLite job queue, so
  supervised runs reuse one Codex service rather than opening one per script.
- Added read-only preflight analysis, crash evidence capture, Markdown
  postmortems, duplicate-failure recognition, and project-scoped Codex threads.
- Added observation of unhandled main-thread, worker-thread, asyncio, and
  unraisable exceptions.
- Added opt-in bounded repair with checkpoints, compile checks, retry, and undo.
- Added a current-user installer, clean uninstall, portable source ZIP,
  self-contained setup EXE, and SHA-256 checksums.


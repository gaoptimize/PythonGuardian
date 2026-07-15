# Changelog

All notable changes to Python Guardian are recorded here.

## 0.3.0 - 2026-07-15

- **Experimental / untested pre-release (branch #3).** Not yet exercised end to
  end against a live `claude` CLI; flag and JSON field names are transcribed from
  the documented headless interface and may need correction. The tested path
  remains the OpenAI Codex build on `main`.
- Supervision powered by **Claude Code** (Anthropic).
- Preflight, postmortem, and bounded repair call the local `claude` CLI in
  headless mode (`-p --output-format json` on stdin, tool allowlists, session resume).
- Interactive crash handoff opens Claude Code.
- Runtime installer verifies Claude Code is installed; the Guardian venv does not
  pip-install a third-party agent SDK.
- IPC pipe/mutex identities use `PythonGuardianClaude` (reinstall required when
  switching from another supervision branch on the same machine).
- Added `guardian_claude.py` adapter (`PYTHON_GUARDIAN_CLAUDE` / `CLAUDE_CLI_PATH`
  overrides supported).

## 0.1.0 - 2026-07-15

- Added Windows Explorer commands for running `.py` and `.pyw` files with an
  argument form or under agent supervision.
- Added the `PyGuard script.py [arguments]` command-line interface and the
  equivalent `pyguardian` alias.
- Added a single resident Guardian broker with a durable SQLite job queue, so
  supervised runs reuse one resident service rather than opening one per script.
- Added read-only preflight analysis, crash evidence capture, Markdown
  postmortems, duplicate-failure recognition, and project-scoped agent sessions.
- Added observation of unhandled main-thread, worker-thread, asyncio, and
  unraisable exceptions.
- Added opt-in bounded repair with checkpoints, compile checks, retry, and undo.
- Added a current-user installer, clean uninstall, portable source ZIP,
  self-contained setup EXE, and SHA-256 checksums.

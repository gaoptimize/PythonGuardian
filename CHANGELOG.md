# Changelog

All notable changes to Python Guardian are recorded here.

## 0.2.0 - 2026-07-15

- Supervision powered by **Grok Build** (xAI).
- Preflight, postmortem, and bounded repair call the local `grok` CLI in
  headless mode (`--prompt-file`, tool allowlists, session resume).
- Interactive crash handoff opens Grok Build.
- Runtime installer verifies Grok Build is installed; the Guardian venv does not
  pip-install a third-party agent SDK.
- IPC pipe/mutex identities use `PythonGuardianGrok` (reinstall required when
  switching from another supervision branch on the same machine).
- Added `guardian_grok.py` adapter (`PYTHON_GUARDIAN_GROK` / `GROK_CLI_PATH`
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

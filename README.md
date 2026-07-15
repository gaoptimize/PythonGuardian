# Python Guardian for Windows 11 (Claude Code branch)

> **⚠️ Experimental / untested pre-release.** This is branch **#3**, the Claude
> Code variant. It has **not** been run end to end against a live `claude` CLI.
> Flag names, JSON field names, the CLI install path, and auth behavior are
> transcribed from the documented Claude Code headless interface and are expected
> to need correction once a real supervised run is observed. The **stable, tested**
> supervision path is the OpenAI Codex build on **`main`**; this branch does not
> modify or replace it. See [readme.txt](readme.txt) for the testing checklist.

This is the **`claude-build` branch**: Python Guardian with **Claude Code**
(Anthropic) supervision, mirroring the Grok Build variant on `grok-build`.

| Branch | Supervising agent | Status |
|--------|-------------------|--------|
| `main` | OpenAI Codex | Released / tested |
| `grok-build` | Grok Build (xAI) | Community branch |
| `claude-build` (this) | Claude Code (Anthropic) | **Untested pre-release** |

Project home: <https://github.com/gaoptimize/PythonGuardian>

## Requirements

- Windows 11, Python 3.10+
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) CLI installed
  (`claude` on `PATH`, or set `PYTHON_GUARDIAN_CLAUDE` to the `claude`
  executable):

  ```powershell
  npm install -g @anthropic-ai/claude-code   # or the native installer
  ```
- Authentication: `ANTHROPIC_API_KEY` set, **or** a prior interactive `claude`
  sign-in. Headless supervision cannot complete a browser login mid-run.

## Install

```powershell
git clone -b claude-build https://github.com/gaoptimize/PythonGuardian.git
cd PythonGuardian
.\Install-PythonGuardian.ps1
```

That installs for the current Windows user (default location
`%LOCALAPPDATA%\Programs\PythonGuardian`). The installer creates a private
Python environment for the Guardian broker and verifies that Claude Code is
available on the machine. No AI-agent packages are pip-installed into the
Guardian venv — Claude Code is used as an external CLI.

**Recommended while this branch is untested:** install and exercise it inside a
disposable **Windows Sandbox** so the registry verbs and venv never touch your
real machine or your working Codex install.

## Use

Right-click a Python file → **Show more options** →
**Run under Claude Code supervision…**.

Or from PowerShell after install:

```powershell
PyGuard .\program.py
PyGuard --yes .\program.py --input data.csv
```

Crash response options:

- **Try a bounded repair** — Claude plans, edits only isolated copies (≤12 files);
  Guardian compile-checks, checkpoints, and can undo.
- **Work with Claude Code…** — opens an interactive Claude session on the project
  with the crash report path.

Jobs and evidence live under `%LOCALAPPDATA%\PythonGuardian`.

## How this branch works

| Concern | Behavior on `claude-build` |
|---------|--------------------------|
| Agent | Local Claude Code CLI (`claude`) |
| Runtime install | Private broker venv + Claude Code path check |
| Preflight / postmortem | Headless `claude -p --output-format json` (prompt on stdin), read-only tool allowlists + `--permission-mode plan` |
| Repair | Headless Claude in an isolated workspace with a network-denied tool set, then Guardian validation |
| Interactive handoff | Claude Code TUI |
| IPC names | `PythonGuardianClaude*` |

Do not install both `main` and `claude-build` on the same machine at once
without uninstalling one first: the pipe/mutex names differ (so the brokers
won't collide), but the default install directory and the
`%LOCALAPPDATA%\PythonGuardian` evidence directory are shared and unverified for
co-installation.

## Limits

- **This branch is unverified end to end.** The read-only and repair boundaries
  below are *intended* behavior that depends on Claude Code honoring the
  permission and tool flags this build passes — not yet confirmed on a live run.
- Diagnosis is intended to be read-only. Repair requires explicit confirmation
  and stays project-scoped with undo. Claude tool allowlists are meant to enforce
  the repair boundary; Guardian still owns checkpoints, compile checks, and
  apply/undo.

## Author and license

Copyright (c) 2026 Thomas M. Schaefer
([Tom@6NowPossibleThings.ai](mailto:Tom@6NowPossibleThings.ai)).

Supervised analysis powered by Claude Code (Anthropic).

Released under the [MIT License](LICENSE). Claude Code and other dependencies
remain subject to their own terms.

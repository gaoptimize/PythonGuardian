# Python Guardian for Windows 11 (Grok Build branch)

This is the **`grok-build` branch**: Python Guardian with **Grok Build** (xAI)
supervision instead of OpenAI Codex.

- **`main`** — original Codex-based product  
- **`grok-build`** (this branch) — same Guardian workflow, powered by Grok Build  

Project home: <https://github.com/gaoptimize/PythonGuardian>

## Requirements

- Windows 11, Python 3.10+
- [Grok Build](https://x.ai/) CLI installed (`grok` on `PATH`, or set
  `PYTHON_GUARDIAN_GROK` to `grok.exe`)
- Signed-in Grok account (`grok login`) or `XAI_API_KEY`

## Install

```powershell
git clone -b grok-build https://github.com/gaoptimize/PythonGuardian.git
cd PythonGuardian
.\Install-PythonGuardian.ps1
```

That installs for the current Windows user (default location
`%LOCALAPPDATA%\Programs\PythonGuardian`) using the Grok Build runtime check.
It does **not** pip-install OpenAI Codex packages.

## Use

Right-click a Python file → **Show more options** →
**Run under Grok Build supervision…**.

Or from PowerShell after install:

```powershell
PyGuard .\program.py
PyGuard --yes .\program.py --input data.csv
```

Crash response options:

- **Try a bounded repair** — Grok plans, edits only isolated copies (≤12 files);
  Guardian compile-checks, checkpoints, and can undo.
- **Work with Grok Build…** — opens an interactive Grok session on the project
  with the crash report path.

Jobs and evidence still live under `%LOCALAPPDATA%\PythonGuardian`.

## How this differs from the root (Codex) tree

| Concern | Root (Codex) | This folder (Grok Build) |
|---------|--------------|---------------------------|
| Agent | `openai-codex` SDK + CLI | Local `grok` headless / TUI |
| Runtime install | pip-installs Codex packages | Verifies Grok Build is present |
| Preflight / postmortem | Codex threads | `grok --prompt-file` + tool allowlists |
| Repair | Codex workspace-write thread | Grok headless in isolated workspace |
| Interactive handoff | `codex.exe` | `grok` TUI |
| IPC names | `PythonGuardianCodex*` | `PythonGuardianGrok*` |

Do not mix root and `grok-build` installs on the same machine without
uninstalling one first (pipe/mutex names differ, but the install directory is
the same by default).

## Limits

Same Guardian safety model as the main product: diagnosis is read-only; repair
requires explicit confirmation and stays project-scoped with undo. Grok tool
allowlists approximate Codex sandbox modes; they are not a bit-for-bit protocol
port.

## Author and license

Copyright (c) 2026 Thomas M. Schaefer
([Tom@6NowPossibleThings.ai](mailto:Tom@6NowPossibleThings.ai)).

Supervised analysis powered by Grok Build (xAI).

Released under the [MIT License](LICENSE). Grok Build and other dependencies
remain subject to their own terms.

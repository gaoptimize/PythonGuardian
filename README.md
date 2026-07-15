# Python Guardian for Windows 11 (Grok Build branch)

This is the **`grok-build` branch**: Python Guardian with **Grok Build** (xAI)
supervision.

- **`main`** — original product line  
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
`%LOCALAPPDATA%\Programs\PythonGuardian`). The installer creates a private
Python environment for the Guardian broker and verifies that Grok Build is
available on the machine. No separate AI agent packages are pip-installed into
the Guardian venv.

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

## How this branch works

| Concern | Behavior on `grok-build` |
|---------|--------------------------|
| Agent | Local Grok Build CLI (`grok`) |
| Runtime install | Private broker venv + Grok Build path check |
| Preflight / postmortem | Headless `grok --prompt-file` with read-only tool allowlists |
| Repair | Headless Grok in an isolated workspace, then Guardian validation |
| Interactive handoff | Grok Build TUI |
| IPC names | `PythonGuardianGrok*` |

Do not install both `main` and `grok-build` on the same machine at once without
uninstalling one first (pipe/mutex names differ, but the default install
directory is the same).

## Limits

Diagnosis is read-only. Repair requires explicit confirmation and stays
project-scoped with undo. Grok tool allowlists enforce the repair boundary;
Guardian still owns checkpoints, compile checks, and apply/undo.

## Author and license

Copyright (c) 2026 Thomas M. Schaefer
([Tom@6NowPossibleThings.ai](mailto:Tom@6NowPossibleThings.ai)).

Supervised analysis powered by Grok Build (xAI).

Released under the [MIT License](LICENSE). Grok Build and other dependencies
remain subject to their own terms.

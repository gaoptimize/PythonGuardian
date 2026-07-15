PYTHON GUARDIAN 0.3.0 - MINI USER'S MANUAL (CLAUDE CODE BRANCH)
==============================================================

  *** EXPERIMENTAL / UNTESTED PRE-RELEASE ***

  This is branch #3, the Claude Code variant of Python Guardian. It has NOT
  been run end to end against a live Claude Code CLI. It is published as a
  starting point for people who use Claude Code (Anthropic) instead of OpenAI
  Codex (branch: main) or Grok Build (branch: grok-build).

  Treat every claim in this file as PROVISIONAL. Command-line flags, JSON
  output field names, the CLI install path, and authentication behavior are
  transcribed from the documented Claude Code headless interface and are
  expected to need correction once a real supervised run is observed. Do not
  rely on this branch for anything that matters until it has been tested on a
  throwaway machine (see TESTING, below).

  The stable, tested supervision path is the OpenAI Codex build on `main`.
  This branch does not modify or replace it.

Copyright (c) 2026 Thomas M. Schaefer (Tom@6NowPossibleThings.ai)
Supervised analysis powered by Claude Code (Anthropic). Released under the MIT
License.
Project home: https://github.com/gaoptimize/PythonGuardian

WHAT IT DOES
------------
Python Guardian adds two commands to every .py and .pyw file in Windows 11:

  Run Python with arguments...
  Run under Claude Code supervision...

The first command presents a form for common Python arguments and runs the
program normally. The supervised command asks Claude Code for a read-only
preflight, runs the program, preserves crash evidence, and explains unexpected
failures.

If a failure occurs, Guardian offers:

  Try a bounded repair - Claude Code edits isolated copies, Guardian validates
  and checkpoints the changes, and you decide whether to retry or undo.

  Work with Claude Code - opens an interactive Claude Code window with the crash
  report and project already identified.

REQUIREMENTS
------------
  * Windows 11 (64-bit)
  * Python 3.10 or newer from python.org
  * Claude Code CLI installed (`claude` on PATH, or PYTHON_GUARDIAN_CLAUDE):
      npm install -g @anthropic-ai/claude-code   (or the native installer)
  * Authentication: ANTHROPIC_API_KEY set, or a prior interactive `claude`
    sign-in. Headless supervision cannot complete a browser login mid-run.

WHAT IS NOT YET VERIFIED (branch #3)
------------------------------------
  * That `claude -p --output-format json` returns the fields this build reads
    (result, session_id, is_error, subtype).
  * That --permission-mode plan + the allow/deny tool lists fully prevent any
    write during a read-only preflight or postmortem.
  * That --dangerously-skip-permissions + a WebFetch/WebSearch deny list keeps
    a bounded repair offline and inside its isolated workspace.
  * That session resume (--resume <session_id>) restores per-project context.
  * That a Windows `claude.cmd` npm shim launches correctly through the broker.
  Each of these is plausible from the docs and unproven in this build.

INSTALLING FROM THE ZIP
-----------------------
1. Extract the entire ZIP to a temporary folder.
2. Right-click Install-PythonGuardian.ps1 and choose Run with PowerShell, or run:

     powershell -ExecutionPolicy Bypass -File .\Install-PythonGuardian.ps1

3. The default installation is:

     %LOCALAPPDATA%\Programs\PythonGuardian

   Recommended for this branch: install and test inside a disposable Windows
   Sandbox instead, so the registry verbs and venv never touch your real
   machine or your working Codex install. See TESTING.

USING GUARDIAN
--------------
1. Right-click a Python file.
2. Choose Show more options.
3. Select Run under Claude Code supervision...
4. Review Claude Code's preflight and enter any required arguments.
5. Choose Run under supervision.

Guardian keeps one background broker for all runs. It reuses Claude Code
headless sessions per project rather than opening a fresh agent for every
diagnosis. Reports are stored in:

  %LOCALAPPDATA%\PythonGuardian\jobs

POWERSHELL / COMMAND-LINE USE
-----------------------------
The installer adds the PyGuard command for developers, scripts, and other AI
agents:

  PyGuard .\program.py
  PyGuard --yes .\program.py --input data.csv
  PyGuard --no-preflight --detach .\long_job.py

The default command displays a Claude Code preflight and asks before running.
--yes approves non-interactively. --no-preflight starts immediately. --detach
returns after queueing instead of waiting for the outcome. Arguments after the
Python filename are passed unchanged to the program. Run PyGuard --help for all
flags.

The lowercase command pyguardian is an equivalent alias.

TESTING (please do this before trusting the branch)
---------------------------------------------------
Because this branch is unverified, test it in throwaway isolation first:

  A. Headless adapter smoke test (no installer, no registry changes):
     Set ANTHROPIC_API_KEY, then from a scratch project folder run:

       .\guardian_venv\Scripts\python.exe -c "import guardian_claude, pathlib; \
         print(guardian_claude.diagnose_turn(pathlib.Path('.'), \
         'List the Python files here and say READY.').text)"

     A short reply that names the files, with no edits made, means the
     read-only path works. An error naming a bad flag or a missing JSON field
     tells you exactly what to adjust in guardian_claude.py.

  B. Full install / right-click verb test (isolated):
     Run the whole thing inside a disposable Windows Sandbox (Windows 11 Pro,
     Containers-DisposableClientVM feature). Map this folder in read-only,
     install Node + the claude CLI, set ANTHROPIC_API_KEY, then run
     Install-PythonGuardian.ps1 and exercise the right-click commands. Close
     the sandbox to discard everything.

PRIVACY AND SAFETY
------------------
Crash reports can contain traceback text, filenames, console output, and a
redacted sample of local variables. Guardian removes locals whose names look
like credentials, but no automatic filter is perfect. Review evidence before
sharing it with another person.

Preflight and diagnosis are intended to be read-only. Repair requires an
explicit click. A repair is intended not to use the network, install
dependencies, edit databases, publish, or access files outside its isolated
workspace. These guarantees depend on Claude Code honoring the permission and
tool flags this build passes, which is NOT yet verified on this branch.
Applied repairs retain an undo checkpoint.

UNINSTALLING
------------
Open Windows Settings > Apps > Installed apps, find Python Guardian, and choose
Uninstall. Job reports are retained in %LOCALAPPDATA%\PythonGuardian so an
uninstall does not silently destroy evidence. That folder may be deleted later
if you no longer need it.

TROUBLESHOOTING
---------------
No right-click command:
  Restart File Explorer, then look under Show more options.

Claude Code cannot start:
  Confirm `claude --version` works and that ANTHROPIC_API_KEY is set (or you
  have signed in), then run:
  .\guardian_venv\Scripts\python.exe .\guardian_ctl.py status
  Optionally set PYTHON_GUARDIAN_CLAUDE to the full path of the claude
  executable.

Python not found during installation:
  Install 64-bit Python 3.10+ from python.org and enable the Python launcher.

Repair was refused:
  This is intentional when Guardian cannot prove a narrow, safe correction.
  Choose Work with Claude Code to investigate interactively.

NO WARRANTY
-----------
This is free software provided "AS IS", without warranty, and this branch is
additionally UNTESTED pre-release software. See LICENSE for the complete MIT
License.

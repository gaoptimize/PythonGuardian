PYTHON GUARDIAN 0.2.0 - MINI USER'S MANUAL
==========================================

Copyright (c) 2026 Thomas M. Schaefer (Tom@6NowPossibleThings.ai)
Supervised analysis powered by Grok Build (xAI). Released under the MIT License.
Project home: https://github.com/gaoptimize/PythonGuardian

WHAT IT DOES
------------
Python Guardian adds two commands to every .py and .pyw file in Windows 11:

  Run Python with arguments...
  Run under Grok Build supervision...

The first command presents a form for common Python arguments and runs the
program normally. The supervised command asks Grok Build for a read-only
preflight, runs the program, preserves crash evidence, and explains unexpected
failures.

If a failure occurs, Guardian offers:

  Try a bounded repair - Grok Build edits isolated copies, Guardian validates and
  checkpoints the changes, and you decide whether to retry or undo.

  Work with Grok Build - opens an interactive Grok window with the crash report
  and project already identified.

REQUIREMENTS
------------
  * Windows 11 (64-bit)
  * Python 3.10 or newer from python.org
  * Grok Build CLI installed (`grok` on PATH, or PYTHON_GUARDIAN_GROK)
  * A signed-in Grok account (`grok login`) or XAI_API_KEY

INSTALLING THE EXE
------------------
1. Double-click PythonGuardian-0.2.0-Setup.exe.
2. Windows may warn that the unsigned freeware publisher is unknown. Verify the
   SHA-256 checksum supplied with the download before continuing.
3. The installer creates a private Python environment for the Guardian broker.
   It does not change your global Python packages. Grok Build must already be
   installed on the machine.
4. Sign in to Grok if prompted when you first use supervision (`grok login`).

INSTALLING FROM THE ZIP
-----------------------
1. Extract the entire ZIP to a temporary folder.
2. Right-click Install-PythonGuardian.ps1 and choose Run with PowerShell, or run:

     powershell -ExecutionPolicy Bypass -File .\Install-PythonGuardian.ps1

3. The default installation is:

     %LOCALAPPDATA%\Programs\PythonGuardian

USING GUARDIAN
--------------
1. Right-click a Python file.
2. Choose Show more options.
3. Select Run under Grok Build supervision...
4. Review Grok Build's preflight and enter any required arguments.
5. Choose Run under supervision.

Guardian keeps one background broker for all runs. It reuses Grok Build headless
sessions per project rather than opening a fresh agent for every diagnosis.
Reports are stored in:

  %LOCALAPPDATA%\PythonGuardian\jobs

POWERSHELL / COMMAND-LINE USE
-----------------------------
The installer adds the PyGuard command for developers, scripts, and other AI
agents:

  PyGuard .\program.py
  PyGuard --yes .\program.py --input data.csv
  PyGuard --no-preflight --detach .\long_job.py

The default command displays a Grok Build preflight and asks before running.
--yes approves non-interactively. --no-preflight starts immediately. --detach
returns after queueing instead of waiting for the outcome. Arguments after the
Python filename are passed unchanged to the program. Run PyGuard --help for all
flags.

The lowercase command pyguardian is an equivalent alias.

PRIVACY AND SAFETY
------------------
Crash reports can contain traceback text, filenames, console output, and a
redacted sample of local variables. Guardian removes locals whose names look
like credentials, but no automatic filter is perfect. Review evidence before
sharing it with another person.

Preflight and diagnosis are read-only. Repair requires an explicit click. A
repair cannot use the network, install dependencies, edit databases, publish,
or access files outside its isolated workspace. Applied repairs retain an undo
checkpoint.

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

Grok Build cannot start:
  Confirm `grok --version` works, then run:
  .\guardian_venv\Scripts\python.exe .\guardian_ctl.py status
  Optionally set PYTHON_GUARDIAN_GROK to the full path of grok.exe.

Python not found during installation:
  Install 64-bit Python 3.10+ from python.org and enable the Python launcher.

Repair was refused:
  This is intentional when Guardian cannot prove a narrow, safe correction.
  Choose Work with Grok Build to investigate interactively.

NO WARRANTY
-----------
This is free software provided "AS IS", without warranty. See LICENSE for the
complete MIT License.

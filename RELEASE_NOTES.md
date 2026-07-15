# Python Guardian 0.2.0

Grok Build supervision for Python Guardian on Windows 11.

## Highlights

- Read-only preflight and crash postmortems run through Grok Build headless mode
- Bounded repair still uses isolated copies, compile checks, checkpoints, and undo
- **Work with Grok Build…** opens an interactive Grok session on the project
- Installer verifies a local Grok Build CLI; the Guardian venv stays free of
  third-party agent SDKs

## Requirements

- Windows 11, Python 3.10+
- Grok Build CLI (`grok` on PATH, or `PYTHON_GUARDIAN_GROK`)
- Signed-in Grok account or `XAI_API_KEY`

## Downloads

- `PythonGuardian-0.2.0-Setup.exe` — current-user graphical installer
- `PythonGuardian-0.2.0.zip` — source package for inspection and manual install
- `SHA256SUMS.txt` — SHA-256 checksums for both downloads

The setup EXE is not code-signed in this release, so Windows SmartScreen may
show an unrecognized-publisher warning. Review the source and checksum before
proceeding if desired.

After installation, right-click a Python file and use **Show more options**, or
run `PyGuard .\program.py [arguments]` from PowerShell.

See `readme.txt` for the mini user manual and `README.md` for technical details.

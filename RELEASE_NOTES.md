# Python Guardian 0.3.0

Claude Code supervision for Python Guardian on Windows 11.

> **⚠️ Experimental / untested pre-release (branch #3).** This build has not been
> run end to end against a live `claude` CLI. Treat every behavior below as
> provisional and test on a throwaway machine (see `readme.txt`) before relying on
> it. The stable, tested supervision path is the OpenAI Codex build on `main`.

## Highlights

- Read-only preflight and crash postmortems run through Claude Code headless mode
- Bounded repair still uses isolated copies, compile checks, checkpoints, and undo
- **Work with Claude Code…** opens an interactive Claude session on the project
- Installer verifies a local Claude Code CLI; the Guardian venv stays free of
  third-party agent SDKs

## Requirements

- Windows 11, Python 3.10+
- Claude Code CLI (`claude` on PATH, or `PYTHON_GUARDIAN_CLAUDE`)
- Signed-in Claude account or `ANTHROPIC_API_KEY`

## Downloads

- `PythonGuardian-0.3.0-Setup.exe` — current-user graphical installer
- `PythonGuardian-0.3.0.zip` — source package for inspection and manual install
- `SHA256SUMS.txt` — SHA-256 checksums for both downloads

The setup EXE is not code-signed in this release, so Windows SmartScreen may
show an unrecognized-publisher warning. Review the source and checksum before
proceeding if desired.

After installation, right-click a Python file and use **Show more options**, or
run `PyGuard .\program.py [arguments]` from PowerShell.

See `readme.txt` for the mini user manual and `README.md` for technical details.

# Contributing

Bug reports, documentation improvements, tests, and focused pull requests are
welcome.

## Development setup

1. Use Windows 11 with Python 3.10 or newer, PowerShell, and Claude Code CLI.
2. Clone the repository and run `python -m unittest` from its root.
3. For a local current-user installation, run
   `.\Install-PythonGuardian.ps1` from PowerShell (requires `claude` on PATH).
4. Build release artifacts with `.\Build-Release.ps1`. The build dependency is
   installed into an isolated environment under `build_tools`.

Please keep Guardian's safety boundary intact: diagnosis is read-only, source
changes require explicit approval, bounded repair must remain project-scoped
and reversible, and secrets must not be included in reports or tests. Claude
Build is the only supported supervision agent in this tree.

By submitting a contribution, you agree that it may be distributed under the
project's MIT License.


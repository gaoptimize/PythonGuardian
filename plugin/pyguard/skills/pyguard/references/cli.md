# PyGuard CLI reference

## Commands

```powershell
PyGuard program.py [arguments]
PyGuard --yes program.py [arguments]
PyGuard --no-preflight --detach program.py [arguments]
```

## Controls

- `--yes`: approve a completed preflight non-interactively.
- `--no-preflight`: queue without Codex preflight; use only on explicit request.
- `--detach`: return after queueing instead of waiting for completion.
- `--keep always|error|never`: control whether the target console remains open.
- `--python PATH`: select a target interpreter.
- `--timeout SECONDS`: cap how long the CLI waits; zero waits indefinitely.

Arguments after the Python filename pass unchanged to the target program.
Nearby `.venv`, `venv`, and `<project>_venv` interpreters are preferred when no
interpreter is specified.

## Job states

- `queued`: accepted by the resident Guardian broker.
- `running`: child Python process is active.
- `success`: target completed without an observed unhandled exception.
- `crash` or `failed`: inspect the reported `POSTMORTEM.md`.

An unhandled worker-thread, asyncio-loop, or unraisable exception may produce a
failure report even when the child process later exits with code zero.


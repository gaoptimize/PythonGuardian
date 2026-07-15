"""Automatically installed in supervised child interpreters via PYTHONPATH."""
from __future__ import annotations

import os
import sys
import threading
from pathlib import Path


def _install() -> None:
    panic_dir = os.environ.get("PYTHON_GUARDIAN_PANIC_DIR")
    crash_dir = os.environ.get("PYTHON_GUARDIAN_CRASH_DIR")
    if not panic_dir or not crash_dir:
        return
    if panic_dir not in sys.path:
        sys.path.insert(0, panic_dir)
    try:
        import guardian_panic as panic

        panic.CRASH_DIR = Path(crash_dir)
        panic.install()

        original_thread_hook = threading.excepthook
        def guardian_thread_hook(args):
            try:
                panic.capture_state(args.exc_type, args.exc_value, args.exc_traceback,
                                    agent_name=f"thread:{getattr(args.thread, 'name', 'unknown')}")
            finally:
                original_thread_hook(args)
        threading.excepthook = guardian_thread_hook

        original_unraisable = sys.unraisablehook
        def guardian_unraisable(args):
            try:
                panic.capture_state(type(args.exc_value), args.exc_value, args.exc_traceback,
                                    reason=f"unraisable: {args.err_msg or args.object!r}",
                                    agent_name="sys.unraisablehook")
            finally:
                original_unraisable(args)
        sys.unraisablehook = guardian_unraisable

        import asyncio
        original_async_handler = asyncio.BaseEventLoop.call_exception_handler
        def guardian_async_handler(loop, context):
            exception = context.get("exception")
            if exception is not None:
                try:
                    panic.capture_state(type(exception), exception, exception.__traceback__,
                                        reason=context.get("message", "asyncio exception"),
                                        agent_name="asyncio")
                except Exception:
                    pass
            return original_async_handler(loop, context)
        asyncio.BaseEventLoop.call_exception_handler = guardian_async_handler
    except Exception as exc:  # The observer must never prevent target startup.
        print(f"[PYTHON GUARDIAN] PANIC injection failed: {exc}", file=sys.stderr)


_install()

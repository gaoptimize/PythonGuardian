"""Crash-response window: evidence, bounded repair, or interactive Claude handoff."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

from guardian_client import repair_status, retry_job, start_repair, undo_repair
from guardian_claude import ClaudeUnavailable, interactive_command, resolve_claude_cli


class CrashWindow:
    def __init__(self, report_path: Path, job_id: str) -> None:
        self.path = report_path
        self.job_id = job_id
        self.artifact_dir = report_path.parent
        self.job = json.loads((self.artifact_dir / "job.json").read_text(encoding="utf-8"))
        self.root = tk.Tk()
        self.root.title(f"Python Guardian — {report_path.parent.name}")
        self.root.geometry("1040x800")
        self._build(report_path.read_text(encoding="utf-8"))

    def _build(self, content: str) -> None:
        heading = ttk.Frame(self.root, padding=(14, 12, 14, 6))
        heading.pack(fill="x")
        ttk.Label(heading, text="Well, that could have gone better.",
                  font=("Segoe UI", 16, "bold")).pack(anchor="w")
        ttk.Label(heading, text=(
            "Guardian preserved the evidence and asked Claude Code what happened. "
            "Nothing will be changed unless you choose a repair."
        ), foreground="#555555", wraplength=980).pack(anchor="w", pady=(3, 0))

        frame = ttk.Frame(self.root, padding=(10, 4, 10, 4))
        frame.pack(fill="both", expand=True)
        self.text = tk.Text(frame, wrap="word", font=("Consolas", 10), undo=False)
        scroll = ttk.Scrollbar(frame, command=self.text.yview)
        self.text.configure(yscrollcommand=scroll.set)
        self.text.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.text.insert("1.0", content)

        self.status = tk.StringVar(value="Choose a response below, or leave everything unchanged.")
        ttk.Label(self.root, textvariable=self.status, padding=(12, 4),
                  foreground="#444444").pack(fill="x")
        buttons = ttk.Frame(self.root, padding=(10, 4, 10, 12))
        buttons.pack(fill="x")
        ttk.Button(buttons, text="Copy report", command=self.copy_all).pack(side="left")
        ttk.Button(buttons, text="Open evidence folder",
                   command=lambda: os.startfile(self.artifact_dir)).pack(side="left", padx=8)
        self.repair_button = ttk.Button(buttons, text="Try a bounded repair…",
                                        command=self.start_bounded_repair)
        self.repair_button.pack(side="right")
        ttk.Button(buttons, text="Work with Claude Code…", command=self.open_claude).pack(
            side="right", padx=8)
        ttk.Button(buttons, text="Leave unchanged", command=self.root.destroy).pack(side="right")

    def copy_all(self) -> None:
        self.root.clipboard_clear()
        self.root.clipboard_append(self.text.get("1.0", "end-1c"))
        self.root.update()

    def start_bounded_repair(self) -> None:
        approved = messagebox.askyesno(
            "Python Guardian — bounded repair",
            "Guardian will let Claude Code plan a minimal repair, edit only isolated copies of "
            "the approved project files, compile-check them, then apply them with an undo "
            "checkpoint.\n\nNo network, dependency installation, database access, publishing, "
            "or automatic rerun is allowed. Continue?",
            parent=self.root,
        )
        if not approved:
            return
        self.repair_button.configure(state="disabled")
        self.status.set("Claude Code is planning a bounded repair…")
        try:
            response = start_repair(self.job_id)
            if not response.get("ok"):
                raise RuntimeError(response.get("error", "repair was rejected"))
        except Exception as exc:  # noqa: BLE001
            self.repair_button.configure(state="normal")
            self.status.set("Repair could not start.")
            messagebox.showerror("Python Guardian", str(exc), parent=self.root)
            return
        self.root.after(1000, self.poll_repair)

    def poll_repair(self) -> None:
        try:
            state = repair_status(self.job_id)
        except Exception as exc:  # noqa: BLE001
            self.status.set(f"Waiting for Guardian: {exc}")
            self.root.after(2000, self.poll_repair)
            return
        phase = state.get("status")
        messages = {
            "planning": "Claude Code is identifying the smallest safe repair…",
            "repairing": "Claude Code is editing isolated copies; your project is still untouched…",
            "applying": "Validation passed; Guardian is applying checkpointed changes…",
        }
        if phase in messages:
            self.status.set(messages[phase])
            self.root.after(1000, self.poll_repair)
            return
        if phase == "repaired":
            files = "\n".join(f"  • {name}" for name in state.get("files", []))
            retry = messagebox.askyesno(
                "Python Guardian",
                "I think I fixed it. The repair was compile-checked and can be undone.\n\n"
                f"Changed:\n{files}\n\nDo you want to try the same run again?",
                parent=self.root,
            )
            if retry:
                result = retry_job(self.job_id)
                if result.get("ok"):
                    messagebox.showinfo("Python Guardian",
                        f"Retry queued as job {result['job_id']}.", parent=self.root)
                    self.root.destroy()
                    return
                messagebox.showerror("Python Guardian", result.get("error", "retry failed"),
                                     parent=self.root)
            undo = messagebox.askyesno("Python Guardian",
                "Keep the repair? Choose No to undo it now.", parent=self.root)
            if not undo:
                result = undo_repair(self.job_id)
                messagebox.showinfo("Python Guardian",
                    "Repair undone." if result.get("ok") else result.get("error", "undo failed"),
                    parent=self.root)
            self.status.set("Repair workflow complete. Evidence remains in the artifact folder.")
            return
        self.repair_button.configure(state="normal")
        error = state.get("error", "The repair could not be safely completed.")
        self.status.set("Guardian left the project unchanged.")
        messagebox.showerror("Python Guardian — repair stopped", error, parent=self.root)

    def open_claude(self) -> None:
        try:
            resolve_claude_cli()
        except ClaudeUnavailable as exc:
            messagebox.showerror("Python Guardian", str(exc), parent=self.root)
            return
        prompt = (
            f"A Python Guardian run failed. Read the report at {self.path}. "
            "Start by summarizing the evidence and proposed plan. Do not edit anything until "
            "we discuss and I approve the plan."
        )
        try:
            command = interactive_command(self.job["project"], prompt)
            subprocess.Popen(command, cwd=self.job["project"],
                             creationflags=subprocess.CREATE_NEW_CONSOLE)
        except (OSError, ClaudeUnavailable) as exc:
            messagebox.showerror("Python Guardian", f"Could not open Claude Code:\n{exc}",
                                 parent=self.root)
            return
        self.status.set("Opened a Claude Code session with the crash report and project context.")

    def run(self) -> None:
        self.root.mainloop()


def main() -> int:
    if len(sys.argv) != 3:
        return 2
    try:
        CrashWindow(Path(sys.argv[1]), sys.argv[2]).run()
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Python Guardian", str(exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

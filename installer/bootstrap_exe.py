"""Small graphical bootstrap embedded in PythonGuardian-Setup.exe."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from tkinter import Tk, messagebox


def resource(name: str) -> Path:
    return Path(getattr(sys, "_MEIPASS", Path(__file__).parent)) / name


def safe_extract(archive: Path, destination: Path) -> None:
    root = destination.resolve()
    with zipfile.ZipFile(archive) as bundle:
        for member in bundle.infolist():
            target = (destination / member.filename).resolve()
            if target != root and root not in target.parents:
                raise RuntimeError(f"Unsafe package path: {member.filename}")
        bundle.extractall(destination)


def main() -> int:
    if "--verify" in sys.argv:
        archive = resource("PythonGuardian-0.1.0.zip")
        license_path = resource("LICENSE")
        if not archive.is_file() or not license_path.is_file():
            print("Installer verification failed: embedded resources are missing.")
            return 1
        with tempfile.TemporaryDirectory(prefix="PythonGuardianVerify-") as temporary:
            stage = Path(temporary)
            safe_extract(archive, stage)
            if len(list(stage.rglob("Install-PythonGuardian.ps1"))) != 1:
                print("Installer verification failed: payload is incomplete.")
                return 1
        print("Python Guardian installer verification: OK")
        return 0
    os.system("title Python Guardian 0.1.0 Setup")
    root = Tk()
    root.withdraw()
    license_text = resource("LICENSE").read_text(encoding="utf-8")
    accepted = messagebox.askyesno(
        "Python Guardian 0.1.0",
        "Install Python Guardian for the current Windows user?\n\n"
        "Copyright (c) 2026 Thomas M. Schaefer\n"
        "Built with OpenAI Codex.\n\n"
        "This freeware is provided under the MIT License and WITHOUT WARRANTY. "
        "The complete license is included in the installation.\n\nContinue?",
        parent=root,
    )
    if not accepted:
        return 2
    archive = resource("PythonGuardian-0.1.0.zip")
    powershell = Path(os.environ["SystemRoot"]) / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe"
    try:
        with tempfile.TemporaryDirectory(prefix="PythonGuardianInstall-") as temporary:
            stage = Path(temporary)
            safe_extract(archive, stage)
            installers = list(stage.rglob("Install-PythonGuardian.ps1"))
            if len(installers) != 1:
                raise RuntimeError("The installer payload is incomplete or ambiguous.")
            print("Python Guardian 0.1.0 Setup")
            print("The dedicated Codex runtime will now be installed.\n")
            result = subprocess.run([
                str(powershell), "-NoProfile", "-ExecutionPolicy", "Bypass",
                "-File", str(installers[0]),
            ])
            if result.returncode:
                raise RuntimeError(f"Installation ended with code {result.returncode}.")
    except Exception as exc:
        messagebox.showerror("Python Guardian setup", f"Installation failed:\n\n{exc}", parent=root)
        return 1
    messagebox.showinfo(
        "Python Guardian",
        "Installation complete.\n\nRight-click a Python file, choose Show more options, "
        "then Run under Codex supervision…",
        parent=root,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

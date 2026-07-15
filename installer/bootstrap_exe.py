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


def package_archive() -> Path:
    meipass = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
    matches = sorted(meipass.glob("PythonGuardian-*.zip"))
    if not matches:
        # Development / fallback layout.
        fallback = resource("PythonGuardian-0.3.0.zip")
        if fallback.is_file():
            return fallback
        raise FileNotFoundError("Embedded PythonGuardian package ZIP was not found")
    return matches[0]


def package_version(archive: Path) -> str:
    name = archive.stem  # PythonGuardian-0.3.0
    if name.startswith("PythonGuardian-"):
        return name[len("PythonGuardian-"):]
    return "0.3.0"


def safe_extract(archive: Path, destination: Path) -> None:
    root = destination.resolve()
    with zipfile.ZipFile(archive) as bundle:
        for member in bundle.infolist():
            target = (destination / member.filename).resolve()
            if target != root and root not in target.parents:
                raise RuntimeError(f"Unsafe package path: {member.filename}")
        bundle.extractall(destination)


def main() -> int:
    try:
        archive = package_archive()
    except FileNotFoundError:
        archive = None
    version = package_version(archive) if archive else "0.3.0"

    if "--verify" in sys.argv:
        license_path = resource("LICENSE")
        if archive is None or not archive.is_file() or not license_path.is_file():
            print("Installer verification failed: embedded resources are missing.")
            return 1
        with tempfile.TemporaryDirectory(prefix="PythonGuardianVerify-") as temporary:
            stage = Path(temporary)
            safe_extract(archive, stage)
            if len(list(stage.rglob("Install-PythonGuardian.ps1"))) != 1:
                print("Installer verification failed: payload is incomplete.")
                return 1
            if len(list(stage.rglob("guardian_claude.py"))) != 1:
                print("Installer verification failed: Claude adapter is missing.")
                return 1
        print("Python Guardian installer verification: OK")
        return 0

    if archive is None or not archive.is_file():
        print("Installer package is missing.")
        return 1

    os.system(f"title Python Guardian {version} Setup")
    root = Tk()
    root.withdraw()
    accepted = messagebox.askyesno(
        f"Python Guardian {version}",
        "Install Python Guardian for the current Windows user?\n\n"
        "Copyright (c) 2026 Thomas M. Schaefer\n"
        "Supervised analysis powered by Claude Code (Anthropic).\n\n"
        "This freeware is provided under the MIT License and WITHOUT WARRANTY. "
        "The complete license is included in the installation.\n\n"
        "Claude Code must already be installed on this machine.\n\nContinue?",
        parent=root,
    )
    if not accepted:
        return 2
    powershell = Path(os.environ["SystemRoot"]) / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe"
    try:
        with tempfile.TemporaryDirectory(prefix="PythonGuardianInstall-") as temporary:
            stage = Path(temporary)
            safe_extract(archive, stage)
            installers = list(stage.rglob("Install-PythonGuardian.ps1"))
            if len(installers) != 1:
                raise RuntimeError("The installer payload is incomplete or ambiguous.")
            print(f"Python Guardian {version} Setup")
            print("The Guardian runtime will now be installed (Claude Code required).\n")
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
        "then Run under Claude Code supervision…",
        parent=root,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

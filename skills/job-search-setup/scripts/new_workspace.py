#!/usr/bin/env python3
"""Create the job search workspace, on any system. Never overwrites a file that exists.

Usage: python3 new_workspace.py [FOLDER]     (default: wazifa in the home folder)
Prints the folder it used. If FOLDER already is a workspace, it only adds the files that are missing.
Standard library only. MIT licence.
"""
import shutil
import sys
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"
GEMINI = '{\n  "context": {"fileName": ["AGENTS.md", "GEMINI.md"]}\n}\n'


def main():
    if len(sys.argv) > 2 or "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        return
    if hasattr(sys.stdout, "reconfigure"):  # Windows consoles cannot always print Arabic folder names
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    folder = Path(sys.argv[1] if len(sys.argv) == 2 else Path.home() / "wazifa").expanduser().resolve()
    if folder.is_file():
        sys.exit(f"{folder} is a file, not a folder")
    added = 0
    for f in sorted(p for p in TEMPLATES.rglob("*") if p.is_file()):
        dst = folder / f.relative_to(TEMPLATES)
        if not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, dst)
            added += 1
    settings = folder / ".gemini" / "settings.json"  # Gemini CLI reads AGENTS.md only when told to
    if not settings.exists():
        settings.parent.mkdir(parents=True, exist_ok=True)
        settings.write_text(GEMINI, encoding="utf-8")
        added += 1
    print(f"{folder}  ({added} files added)")


if __name__ == "__main__":
    main()

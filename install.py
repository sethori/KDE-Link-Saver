#!/usr/bin/env python3
"""Install the local script and render its KDE desktop entry."""
import argparse
import shutil
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--update", action="store_true", help="replace existing installed files")
args = parser.parse_args()
src = Path(__file__).resolve().parent
name = "second-brain-ingest-link"
base = Path.home() / ".local"
binary = base / "bin" / name
entry = base / "share/applications" / (name + ".desktop")
for target in (binary, entry):
    if target.is_symlink() or (target.exists() and not target.is_file()):
        parser.error(f"Unsafe installation target: {target}")
    if target.exists() and not args.update:
        parser.error(f"{target} exists. Back up local edits before using --update.")
if any(c in str(binary) for c in '\n\r\t'):
    parser.error("Unsupported control character in home path")
quoted = ''.join('\\' + c if c in '\\"$`' else c for c in str(binary))
command = '"' + quoted.replace('\\', '\\\\').replace('%', '%%') + '"'
desktop = (src / (entry.name + ".in")).read_text(encoding="utf-8")
binary.parent.mkdir(parents=True, exist_ok=True)
entry.parent.mkdir(parents=True, exist_ok=True)
shutil.copy(src / name, binary)
entry.write_text(desktop.replace("@EXEC@", command), encoding="utf-8")
print(binary, entry, sep="\n")

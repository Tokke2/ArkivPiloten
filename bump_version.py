import re
from pathlib import Path

files_to_update = [
    "pdfsorter.py",
    "pdfsorter_data.py",
    "pdfsorter_read.py",
    "pdfsorter_system.py",
    "pdfsorter_theme.py",
    "pdfsorter_diag.py",
    "README.md"
]

current_version = "1.4.23"
new_version = "1.4.24"

for filename in files_to_update:
    path = Path(filename)
    if not path.exists():
        continue
    content = path.read_text(encoding="utf-8")
    content = content.replace(current_version, new_version)
    path.write_text(content, encoding="utf-8")

print(f"Bumped version to {new_version}")

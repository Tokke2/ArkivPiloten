import re

with open("pdfsorter_system.py", "r", encoding="utf-8") as f:
    code = f.read()

# Make sure rglob('*') correctly matches files on different filesystems without bugs
code = code.replace(
    'pdfs = sorted(p for p in Path(output_root).rglob("*")\n                  if p.is_file() and p.suffix.lower() == ".pdf")',
    'pdfs = sorted(p for p in Path(output_root).rglob("*.pdf")\n                  if p.is_file())'
)

with open("pdfsorter_system.py", "w", encoding="utf-8") as f:
    f.write(code)

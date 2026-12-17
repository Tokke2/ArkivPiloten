import re

with open("pdfsorter_system.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's ensure Path(output_root).rglob("*.[pP][dD][fF]") is captured
# or casefold the extension just to be safe.
code = code.replace(
    'pdfs = sorted(p for p in Path(output_root).rglob("*.pdf")\n                  if p.is_file())',
    'pdfs = sorted(p for p in Path(output_root).rglob("*")\n                  if p.is_file() and p.suffix.lower() == ".pdf")'
)

with open("pdfsorter_system.py", "w", encoding="utf-8") as f:
    f.write(code)

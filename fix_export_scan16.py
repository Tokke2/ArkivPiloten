import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Wait. There is a "Städa tomma mappar..." feature. Does it touch the export folder?
# Let's check where `export_year_archive` is called.
matches = re.findall(r'def _export_archive_gui(.*?)name="arkiv-export"', code, re.DOTALL)
if matches:
    print(matches[0][:2000])


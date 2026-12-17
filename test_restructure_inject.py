import re
with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

print("Städa tomma mappar... button exists:", "btn_archive_clean = ttk.Button(" in code)

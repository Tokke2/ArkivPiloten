import re

with open("pdfsorter_system.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's inspect export_year_archive carefully
matches = re.findall(r'def export_year_archive(.*?)def ', code, re.DOTALL)
if matches:
    print(matches[0])

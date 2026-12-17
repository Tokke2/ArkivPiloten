import re
with open("pdfsorter.py", "r") as f:
    text = f.read()
print(re.findall(r'def _export_archive_gui\((.*?)work\(\)', text, re.DOTALL)[0])

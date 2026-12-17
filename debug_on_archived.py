import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

matches = re.findall(r'def _on_archived_file(.*?)def _on_watched_file', code, re.DOTALL)
if matches:
    print(matches[0])

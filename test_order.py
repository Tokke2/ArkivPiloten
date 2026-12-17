import re
with open("pdfsorter.py", "r") as f:
    text = f.read()
matches = re.findall(r'def _on_archived_file(.*?)def _on_watched_file', text, re.DOTALL)
print(matches[0][1000:])

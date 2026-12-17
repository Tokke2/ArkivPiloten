import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Are we talking about the watcher scanning the export folder instead of ignoring it?
matches = re.findall(r'def _restart_watch\((.*?)\n\s+def', code, re.DOTALL)
if matches:
    print("watcher logic:", matches[0][:2000])

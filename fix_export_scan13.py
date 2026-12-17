import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's check `MultiFolderWatcher`
matches = re.findall(r'class MultiFolderWatcher(.*?)class ', code, re.DOTALL)
if matches:
    print(matches[0][:1500])

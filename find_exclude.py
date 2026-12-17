import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# I want to add ArkivPiloten-Export to the ignored list in list_pdfs and MultiFolderWatcher
# Let's check _keep_name in pdfsorter.py
matches = re.findall(r'def _keep_name(.*?)def ', code, re.DOTALL)
print(matches[0])

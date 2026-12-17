import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()
    
# Are export folders ignored anywhere?
matches = re.findall(r'def _keep_name(.*?)def ', code, re.DOTALL)
if matches:
    print("keep_name:", matches[0])
else:
    print("keep_name not found")

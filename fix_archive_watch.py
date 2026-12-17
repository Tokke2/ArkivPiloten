import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# I want to see the block around `if not category_changed and not (has_mapping and mapped_sub`
matches = re.findall(r'if not category_changed and not \(has_mapping.*?(?=if decision\.status == "auto")', code, re.DOTALL)
if matches:
    print(matches[0])
else:
    print("Not found")


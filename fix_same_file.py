import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's see if we can just patch `expected.resolve() == src_path.resolve()` with `os.path.normcase(os.path.abspath(str(expected))) == os.path.normcase(os.path.abspath(str(src_path)))`
code = code.replace(
    'if expected.resolve() == src_path.resolve():',
    'if os.path.normcase(os.path.abspath(str(expected))) == os.path.normcase(os.path.abspath(str(src_path))):'
)

# Also check for other instances
print("Occurrences fixed:", code.count("os.path.normcase(os.path.abspath(str(expected)))"))

with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)

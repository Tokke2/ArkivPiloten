import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's look for how `export_year_archive` behaves when it's fed an empty output folder. Wait, the user said "scannar ej igenom exportmappen?". Ah, the CLI command:
# `python pdfsorter.py --export-archive MAPP`
# Wait, "scannar ej igenom exportmappen?" might mean "it doesn't scan the export folder (during export)?", because `export_year_archive` uses `Path(output_root).rglob("*")`. If the user has subfolders inside `output_root` that are categorised, it should pick up the files.

matches = re.findall(r'def export_year_archive(.*?)def ', code, re.DOTALL)
if not matches:
    with open("pdfsorter_system.py", "r", encoding="utf-8") as f:
        code = f.read()
    matches = re.findall(r'def export_year_archive(.*?)def ', code, re.DOTALL)
print(matches[0])

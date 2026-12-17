import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Wait. They are saying "it does not scan through the export folder?"
# Could it be they think the EXPORT function itself doesn't scan? 
# In `pdfsorter_system.py`:
# pdfs = sorted(p for p in Path(output_root).rglob("*")
#               if p.is_file() and p.suffix.lower() == ".pdf")
# 
# What if the user is talking about a GUI setting?
# "Kryssa i 'Läs även undermappar' i Inställningar" is for `input_dirs`.

# Let's think. The user just said "scannar ej igenom exportmappen?"
# If they used `export_year_archive`, it DOES scan through the output folder using `rglob`.
# Wait, did I mess up `rglob` in some Python version? `rglob("*")` works perfectly in Python 3.
# But wait, what if `output_root` is actually the `dest_dir` and the `dest_dir` is NOT empty, and they expected it to scan the `dest_dir` instead of the `output_dir`?
# In `pdfsorter.py`:
# res = export_year_archive(Path(out), Path(dest))
# `out` is the settings' "output_dir". `dest` is the chosen directory to export TO.
# The user's output directory (the archive) is what's being scanned.
# If they say "scannar ej igenom exportmappen?" they might mean "doesn't it scan the export directory [to sort the files inside it]?"
# Why would someone want to scan the export directory? Oh! Are they talking about the "rules export" folder?
# "Öppna exportmappen" opens `config_dir() / "exports"`.
# Did they put PDFs in the rule-export folder, expecting them to be sorted?


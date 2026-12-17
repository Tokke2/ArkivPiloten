import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Are there any settings for `recursive` that the user might have unchecked, but they think it applies to export?
# The export ALWAYS uses `rglob("*")` which is fully recursive.
# Wait. `rglob("*")` is fully recursive.
# Let's read the exact wording of the user: "scannar ej igenom exportmappen?"
# If they used `export_year_archive`, they get a folder `ArkivPiloten-Export-20261217-080000`.
# And they are asking if/why the program doesn't scan through it?
# Because it's an export. The program monitors IN-folders.
# Wait! Is it possible they selected an IN-folder as the export destination?
# Then the IN-folder (if recursive) WOULD scan `ArkivPiloten-Export-...`!
# Unless `ArkivPiloten-Export` is excluded? It is not excluded.
# Let's check `MultiFolderWatcher` ignores.

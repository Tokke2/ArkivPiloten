# What if the user meant: "Does the antivirus scan the export folder?" No.
# "Does the OCR scanner scan the export folder?" No.
# What if the user is looking at a specific bug in `export_year_archive`?
# Did I break `export_year_archive`?
# In my previous action I literally wrote:
# pdfs = sorted(p for p in Path(output_root).rglob("*")
#                  if p.is_file() and p.suffix.lower() == ".pdf")
# That was in pdfsorter_system.py line 5406.
# It uses `output_root` which is `out = self.settings.get("output_dir", "")`
# Wait! In the main `pdfsorter.py`, if the user has a custom output directory, let's say `D:\Arkiv`.
# The exporter scans `D:\Arkiv`. If the user's files are there, it works.

# Is it possible the user's PDFs are NOT ending in .pdf?
# "scannar ej igenom exportmappen"
# What if they say "The export function does not scan through the export folder (archive folder)?"
# If `output_dir` is NOT set, `out = ""` and it fails gracefully with a warning.
# What if the user means: "When I use the command line --export-archive MAPP, it does not scan through the MAPP?"
# The CLI takes MAPP as `args.export_archive`. The `output_root` is taken from `settings["output_dir"]`.
# The `args.export_archive` is the `dest_dir`.

# Look closely at this sentence: "scannar ej igenom exportmappen?"
# Translated: "doesn't scan through the export folder?"
# Meaning: "Does the program intentionally avoid scanning the export folder?"
# Or: "The program is failing to scan the export folder?"
# Could it be they want the WATCHER to NOT scan the export folder, but it currently DOES?
# "scannar ej igenom exportmappen?"
# "Does it not scan through the export folder?"
# If they exported inside the IN-folder, maybe they were surprised that it didn't get scanned (if it didn't)?
# Why WOULDN'T it get scanned?
# Ah! `_keep_name` excludes `IGNORE_PREFIX` and `IGNORE_SUFFIX`.
# `ArkivPiloten-Export-2026...` does not start with `.` or `~$`. So it WOULD be scanned if it's inside an IN-folder.

# Let's ask the user to clarify, but first check if `export_year_archive` has a bug where it skips something.

# The user clearly states: "scannar ej igenom exportmappen?"
# "Does it not scan through the export folder?"
# If they created an Export, the export folder is created as `MAPP/ArkivPiloten-Export-20261217-...`
# If they think the EXPORT FUNCTION does not scan through it? No, the export function CREATES it.
# Wait! Does the export function fail to copy files from nested directories?
# In `pdfsorter_system.py`, `export_year_archive`:
# pdfs = sorted(p for p in Path(output_root).rglob("*") if p.is_file() and p.suffix.lower() == ".pdf")
# It scans the output_root, gets ALL PDFs (including from subdirectories).
# Then `rel = src.relative_to(Path(output_root))`
# Then `delar = rel.parts`
# `år = (delar[1] if ... else (delar[0] if ... else ...))`
# `mål = rot / Path(år) / rel`
# That logic looks perfectly fine.

# What if the user is referring to the ARCHIVE_WATCHER?
# "scannar ej igenom exportmappen?" = "Doesn't it scan the export folder (archive)?"
# "Bevaka Arkiv efter PDF-filer i fel mapp" (REQ-I2).
# It creates an `archive_watcher` that watches the `output_dir`.
# The UI sets `root = Path(self.settings.get("output_dir", "")).resolve()`
# But look at `_on_archived_file` in `pdfsorter.py`:

# In `_on_archived_file`:
# if len(relative.parts) < 2: return
# If the user exports a year archive, it goes to `ArkivPiloten-Export-20261217-080000 / 2026 / ...`
# The archive watcher watches `output_dir`. 
# Wait, the user said "scannar ej igenom exportmappen?"
# If they used `export_year_archive`, the output is placed in `dest_dir`.
# If they exported it to the INMAP or OUTMAP, maybe they are wondering why it is not scanned?
# If `export_year_archive` had `pdfs = sorted(p for p in Path(output_root).rglob("*.pdf") if p.is_file())` in `pdfsorter_system.py`, it would scan subfolders.
# BUT wait! `Path(output_root).rglob("*.pdf")` - is that case sensitive?
# On Linux it is case sensitive! `*.pdf` will NOT match `*.PDF`!
# BUT I just fixed that an hour ago by changing it to `rglob("*")` + `suffix.lower() == ".pdf"`.
# SO the current code (since 3 minutes ago) DOES scan case-insensitively.
#
# BUT! Did the user try it ALREADY on the current branch?
# The user's input: "scannar ej igenom exportmappen?"
# Could they mean "The Export feature does not scan through the export folder [that I specified to export FROM]"?
# Or maybe they tested it on the CURRENT code?
# "scannar ej igenom exportmappen?" = "Doesn't it scan through the export folder?"
# Wait! In `export_year_archive` (pdfsorter_system.py):
# `rot = Path(dest_dir) / f"ArkivPiloten-Export-{stamp}"`
# `rot.mkdir(parents=True, exist_ok=True)`
# Then: `pdfs = sorted(p for p in Path(output_root).rglob("*") ...)`
# Wait! If the user uses the GUI button "Exportera årsarkiv...":
# In `_export_archive_gui()`:
# `out = self.settings.get("output_dir", "")`
# `res = export_year_archive(Path(out), Path(dest))`
# 
# Wait! What if the user meant:
# "When I do an export, it doesn't scan the files into folders, it just puts them in the export folder?"
# No, "scannar ej igenom".


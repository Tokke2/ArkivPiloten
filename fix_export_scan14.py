# The user: "scannar ej igenom exportmappen?"
# Translated: "doesn't scan through the export folder?"
# What exactly happens when they hit the "Exportera årsarkiv..." button?
# We call `export_year_archive(Path(out), Path(dest))`
# It does `Path(output_root).rglob("*")`
# It outputs exactly how many files it exported: `res['filer']`.
# If `res['filer'] == 0`, the user gets a message "0 filer exporterade till...".
# Why would it be 0? Because the PDFs inside the output_dir don't end with .pdf or aren't recognized?
# Or because the user hasn't set up the output_dir properly? Wait, it checks `if not out or not Path(out).is_dir():` and warns them.
# The user has successfully sorted files, right? The system says "Sorterad/Flyttad" in the history.
# Wait, "scannar ej igenom exportmappen?" could mean "It doesn't scan the folder named Export?"
# No, they literally meant: "When I click export, why doesn't it scan through the export folder?" Wait... Is it possible they selected their Archive as the `dest_dir` and expected it to scan it? 
# "Välj mapp att exportera arkivet till".
# If they selected the Archive itself as `dest_dir`, it creates `ArkivPiloten-Export-...` inside the Archive. But wait, `output_root` is the archive. It scans `output_root` perfectly.

# Let's think outside the box. Is the user asking why the normal WATCHER does not scan their folder named "Export"?
# "scannar ej igenom exportmappen?" -> "Does the app not scan through the export folder?"
# What if the user uses a system where they receive files in `C:\MyFiles\Export` and set that as `input_dir`?
# In `list_pdfs`:
#     def _keep_name(name: str) -> bool:
#         low = name.lower()
#         return (low.endswith(".pdf")
#                 and not name.startswith(IGNORE_PREFIX)
#                 and not low.endswith(IGNORE_SUFFIX))
# `IGNORE_PREFIX` and `IGNORE_SUFFIX` are what?

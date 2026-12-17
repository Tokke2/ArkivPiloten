import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's check `_sync_archive_watch`.
# If `archive_watch_enabled` is true in their saved settings, it WILL scan `output_dir`.
# BUT I told them: "klickar ur 'Bevaka Arkiv efter PDF-filer i fel mapp' under fliken Inställningar kommer appen omedelbart att sluta bråka".
# BUT if they DID click it off, and it STILL scans the exportmapp (output_dir) ...
# That means the main `MultiFolderWatcher` is picking it up!
# Why would `MultiFolderWatcher` pick up the output_dir?
# Because the user set `input_dirs` to `D:\PDF`, and `output_dir` to `D:\PDF`.
# If `input_dirs == output_dir`, then `MultiFolderWatcher` scans `D:\PDF` (recursively!).
# It will find `LimoEurope Köpavtal CRF928.pdf` inside `D:\PDF\LimoEurope\2013\Köpavtal`.
# Wait! In the user's screenshot, the file is at:
# `D:\PDF\Limoeurope\2013\Köpavtal\LimoEurope Köpavtal CRF928.pdf`
# The file is in the Granskningskö because it was found by the MAIN watcher.
# Look at the screenshot! The reason says: "Dokumenttypen matchar inte entydigt".
# If it was the ARCHIVE watcher, the reason would say: "Arkivkontrollen hittade en möjlig felplacering...".
# BUT the screenshot says: "Dokumenttypen matchar inte entydigt."
# This is a NORMAL queue reason!
# THIS MEANS THE MAIN WATCHER SCANNED THE FILE!

# Why did the main watcher scan the file?
# Because `D:\PDF` is in `input_dirs`, and it is scanning recursively!
# We MUST exclude `output_dir` from `list_pdfs` and `MultiFolderWatcher`!
# The app has `self.settings.get("exclude_dirs", [])`. The `output_dir` should automatically be excluded!

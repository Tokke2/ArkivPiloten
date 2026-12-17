import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's check `_start_watch` and `_sort_now`.
# If `output_dir` is NOT inside `input_dirs`, it won't be scanned.
# Does the user want `ArkivPiloten` to also monitor the output directory for misplaced files?
# Actually, there is a feature for that! "Bevaka Arkiv efter PDF-filer i fel mapp" (REQ-I2).
# Let's see if that setting is available and if it scans the output_dir.

matches = re.findall(r'def _start_archive_watch(.*?)def ', code, re.DOTALL)
if matches:
    print(matches[0][:1500])

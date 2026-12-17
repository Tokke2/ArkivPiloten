import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Wait. When the user exports the archive, does it recursively check inside `output_dir`?
# Yes.
# Could the user mean: "I put files in the export folder and the app doesn't scan them?"
# Why would they put files there? If they have a system that outputs files to a folder called "Export", and they want to sort them, they should add it as an "Inmapp" (input folder).
# Let's ask the user a clarifying question.

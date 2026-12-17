import re

# Update pdfsorter_data.py
with open("pdfsorter_data.py", "r", encoding="utf-8") as f:
    code = f.read()

code = code.replace(
    '"archive_watch_enabled": True,  # hitta självmant PDF:er i fel arkivmapp',
    '"archive_watch_enabled": False, # hitta självmant PDF:er i fel arkivmapp'
)

with open("pdfsorter_data.py", "w", encoding="utf-8") as f:
    f.write(code)


# Update pdfsorter.py fallbacks
with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

code = code.replace(
    'self.settings.get("archive_watch_enabled", True)',
    'self.settings.get("archive_watch_enabled", False)'
)
code = code.replace(
    'getattr(self, "settings", {}).get("archive_watch_enabled", True)',
    'getattr(self, "settings", {}).get("archive_watch_enabled", False)'
)

with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Defaults updated.")

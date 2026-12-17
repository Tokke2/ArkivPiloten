import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Buggfix: Automatiska uppdateringsskriptet hämtas nu korrekt

Ett fel i GitHub Actions-flödet gjorde att filen `install_latest.py` (som används av `.bat`-filen för att sköta själva nedladdningen av uppdateringar) inte bifogades till den senaste releasen. Detta resulterade i att scriptet misslyckades med att ladda ner nästa uppdatering och istället returnerade felet: *"Kunde inte hämta skriptet. Kontrollera internetanslutningen och att github.com går att nå"*.

Filen är nu explicit tillagd i uppladdningssteget i `.github/workflows/release.yml`.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)

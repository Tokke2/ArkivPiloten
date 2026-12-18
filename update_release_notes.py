import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""ArkivPiloten v1.4.35

- Fix: Rättade till felet att appen klagade på saknad kontrollsumma eller felaktiga versioner vid uppdatering. Uppdateringsmekanismen är nu stabil igen!
- Full integration med Lokal AI (Ollama) för att automatiskt föreslå språk och undermappar för inkommande filer.
- Rullbara fliksidor för mycket bättre hantering på små skärmar.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w", encoding="utf-8") as f:
    f.write(notes)

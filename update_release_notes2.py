import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""ArkivPiloten v1.4.33

- Full integration med Lokal AI (Ollama) för att automatiskt föreslå språk och undermappar för inkommande filer (om AI är aktiverat under Avancerat-fliken). Det minskar behovet av att skriva manuella regler (keywords/templates).
- Mappförslagen fylls nu i automatiskt i granskningsrutan om AI hittar en matchning eller hittar på en lämplig mapp, och AI-identifierat språk visas tydligt i granskningsrutans rubrik.
- Säkerställde att lokala anrop till Ollama (localhost:11434) sker korrekt från PDF-läsmodulen (`pdfsorter_read.py`).

(Fortsatt från v1.4.32 där flikarna gjordes skrollbara vertikalt, och v1.4.31 som togs bort).

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)

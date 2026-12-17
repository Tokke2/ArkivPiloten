import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Fullständig integration av lokal AI (Ollama). ArkivPiloten kan nu på begäran klassificera okända dokument och föreslå nyckelord i granskningskön, helt lokalt utan molntjänster för maximerad integritet.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)

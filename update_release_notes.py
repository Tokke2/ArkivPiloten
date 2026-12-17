import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""UI-städning: Den inbyggda sökfliken i gränssnittet har tagits bort till förmån för den nya och mycket snabbare `index.html`-djupsökningen som automatiskt genereras när du exporterar ditt arkiv.

Detta gör appen snabbare och renare, samtidigt som sökningen blir kraftfullare och helt frikopplad från själva ArkivPiloten-programmet.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)

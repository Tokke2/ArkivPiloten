import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Ny funktion: Skrolla bland flikarna! 🐭

Du kan nu enkelt och blixtsnabbt byta mellan de olika flikarna i ArkivPiloten (Start, Granska, Kategorier, Inställningar etc.) genom att bara hålla muspekaren över flikraden i toppen och **snurra på mushjulet**!

Detta gör det ännu smidigare att snabbt kika in i Historiken eller inställningarna utan att ens behöva klicka.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)

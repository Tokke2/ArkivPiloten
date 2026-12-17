import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Buggfix: Appen kraschar inte längre vid uppstart på grund av syntaxfel

När logiken för att förhindra skanning av arkivmappen skrevs om i version 1.4.28 smög det sig tyvärr in ett s.k. Escape-tecken (`\\`) i källkoden som fick Python att inte kunna läsa koden och avbryta uppstarten med en `SyntaxError: unexpected character after line continuation character`.

Felet är nu tillrättat och appen fungerar som förväntat igen. Nu är utmappen helt immun mot att skannas även när man skannar inmappen manuellt eller automatiskt.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)

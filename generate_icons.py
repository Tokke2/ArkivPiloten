import pymupdf
from PIL import Image

# SVG to PNG
def render_svg(src, dest):
    doc = pymupdf.open(src)
    doc[0].get_pixmap(alpha=True, matrix=pymupdf.Matrix(1, 1)).save(dest)

render_svg("brand/arkivpiloten-icon.svg", "ArkivPiloten.png")
render_svg("brand/arkivpiloten-tray.svg", "ArkivPiloten-tray.png")

master = Image.open("ArkivPiloten.png")
tray = Image.open("ArkivPiloten-tray.png")

sizes_ico = []
for s in [16, 24, 32, 48, 64, 128, 256]:
    if s <= 32:
        sizes_ico.append(tray.resize((s, s), Image.LANCZOS))
    else:
        sizes_ico.append(master.resize((s, s), Image.LANCZOS))

sizes_ico[0].save("ArkivPiloten.ico", format="ICO", sizes=[(i.width, i.height) for i in sizes_ico], append_images=sizes_ico[1:])
print("Saved .ico")

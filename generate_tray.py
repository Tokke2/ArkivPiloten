import pymupdf
from PIL import Image

doc = pymupdf.open("brand/arkivpiloten-tray.svg")
page = doc[0]
pix = page.get_pixmap(alpha=True, matrix=pymupdf.Matrix(1, 1))
pix.save("ArkivPiloten-tray.png")

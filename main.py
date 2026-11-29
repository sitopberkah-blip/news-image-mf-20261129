"""Copy the front-page image to the grader output directory.

Reads the binary asset front.png beside this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output), checking the PNG
signature first. Standard library only, no network, deterministic.
The image itself was drawn in this session by /tmp/draw_news29.py.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "front.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT, "entry.png")

with open(SRC, "rb") as f:
    data = f.read()
assert data[:8] == b"\x89PNG\r\n\x1a\n", "front.png is not a PNG"
assert len(data) <= 1048576, "front.png exceeds the 1 MiB limit"
# Parse the IHDR chunk and require the expected 1024x1024 canvas:
# the front page was drawn at exactly 1024x1024, so a wrong size means
# the asset was replaced or corrupted.
assert data[12:16] == b"IHDR", "front.png has no IHDR chunk"
width = int.from_bytes(data[16:20], "big")
height = int.from_bytes(data[20:24], "big")
assert (width, height) == (1024, 1024), (
    "front.png must be 1024x1024, got %dx%d" % (width, height)
)
os.makedirs(OUT, exist_ok=True)
with open(DST, "wb") as f:
    f.write(data)

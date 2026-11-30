"""Create the small calculator icon using only the standard library."""

import struct
from pathlib import Path

size = 32
pixels = bytearray()
for y in range(size - 1, -1, -1):
    for x in range(size):
        color = (0, 0, 0, 0)
        if 3 <= x <= 28 and 1 <= y <= 30:
            color = (35, 105, 165, 255)
        if 6 <= x <= 25 and 5 <= y <= 12:
            color = (210, 245, 220, 255)
        if 7 <= x <= 24 and 17 <= y <= 26 and (x - 7) % 7 < 4 and (y - 17) % 6 < 4:
            color = (240, 245, 255, 255)
        r, g, b, a = color
        pixels.extend((b, g, r, a))
mask = bytes(4 * size)
dib = (
    struct.pack("<IiiHHIIiiII", 40, size, size * 2, 1, 32, 0, len(pixels), 0, 0, 0, 0)
    + pixels
    + mask
)
header = struct.pack("<HHH", 0, 1, 1)
entry = struct.pack("<BBBBHHII", size, size, 0, 0, 1, 32, len(dib), 22)
Path(__file__).resolve().parents[1].joinpath("assets/pycalc.ico").write_bytes(
    header + entry + dib
)

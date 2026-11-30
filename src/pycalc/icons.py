"""Small geometric icons, rasterized at 6x for crisp Windows DPI scaling."""

import math

from PIL import Image, ImageDraw

SCALE = 6


def chevron(expanded, color):
    image = Image.new("RGBA", (16 * SCALE, 16 * SCALE))
    draw = ImageDraw.Draw(image)
    points = [(4, 6), (8, 10), (12, 6)] if expanded else [(6, 4), (10, 8), (6, 12)]
    draw.line(
        [(x * SCALE, y * SCALE) for x, y in points],
        fill=color,
        width=2 * SCALE,
        joint="curve",
    )
    return image


def theme_track(dark):
    """Draw both symbols inside a 72x34 track; the active one has a thumb."""
    image = Image.new("RGBA", (72 * SCALE, 34 * SCALE))
    draw = ImageDraw.Draw(image)
    track = "#303744" if dark else "#dde3ec"
    thumb = "#4c6386" if dark else "#ffffff"

    def ellipse(box, fill):
        draw.ellipse(tuple(round(v * SCALE) for v in box), fill=fill)

    draw.rounded_rectangle(
        (0, 0, 72 * SCALE - 1, 34 * SCALE - 1), 17 * SCALE, fill=track
    )
    x = 55 if dark else 17
    ellipse((x - 14, 3, x + 14, 31), thumb)
    sun = "#c4cede" if dark else "#805000"
    ellipse((13, 13, 21, 21), sun)
    for angle in range(0, 360, 45):
        radians = math.radians(angle)
        points = [
            ((17 + r * math.cos(radians)) * SCALE, (17 + r * math.sin(radians)) * SCALE)
            for r in (6.5, 9)
        ]
        draw.line(points, fill=sun, width=round(1.5 * SCALE))
    moon = "#ffffff" if dark else "#526079"
    ellipse((47, 9, 63, 25), moon)
    ellipse((52, 6, 66, 20), thumb if dark else track)
    return image

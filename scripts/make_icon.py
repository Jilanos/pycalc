"""Render the three SVG icon concepts.

Run with: uv run --with cairosvg python scripts/make_icon.py.

CairoSVG is an authoring tool only. The packaged application loads the selected ICO.
"""

import io
from pathlib import Path

import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SIZES = [(n, n) for n in (16, 24, 32, 48, 64, 128, 256)]


def source(variant):
    palettes = {
        "a": ("#15263f", "#619fff", "#ffe178", "#eaf2ff"),
        "b": ("#123d48", "#73ddd0", "#ffe178", "#edfdf9"),
        "c": ("#254a88", "#f4f8ff", "#ffe178", "#254a88"),
    }
    bg, body, accent, keys = palettes[variant]
    # Shared framing and large strokes keep the silhouettes legible at 16px.
    screen = '<rect x="42" y="53" width="66" height="32" rx="5" fill="' + bg + '"/>'
    buttons = "".join(
        f'<rect x="{x}" y="{y}" width="16" height="16" rx="4" fill="{keys}"/>'
        for y in (105, 135, 165)
        for x in (42, 67, 92)
    )
    if variant == "b":
        screen += f'<path d="M53 69h20m10 0h13" stroke="{accent}" stroke-width="6"/>'
    if variant == "c":
        buttons = buttons.replace(f'fill="{keys}"', f'fill="{bg}"')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
<rect x="8" y="8" width="240" height="240" rx="50" fill="{bg}"/>
<rect x="27" y="33" width="96" height="174" rx="17" fill="{body}"/>
{screen}{buttons}
<path d="M137 107l16 21-16 21m30-42l16 21-16 21m30-42l16 21-16 21"
 fill="none" stroke="{accent}" stroke-width="10"
 stroke-linecap="round" stroke-linejoin="round"/>
</svg>
'''


def main():
    alternatives = ROOT / "docs/logo-alternatives"
    alternatives.mkdir(parents=True, exist_ok=True)
    for variant in "abc":
        svg = source(variant)
        stem = alternatives / f"logo-{variant}"
        stem.with_suffix(".svg").write_text(svg, encoding="utf-8")
        png = cairosvg.svg2png(
            bytestring=svg.encode(), output_width=1024, output_height=1024
        )
        image = Image.open(io.BytesIO(png))
        image.resize((512, 512), Image.Resampling.LANCZOS).save(
            stem.with_suffix(".png")
        )
        image.save(stem.with_suffix(".ico"), sizes=SIZES)
        if variant == "a":
            (ROOT / "assets/pycalc.svg").write_text(svg, encoding="utf-8")
            image.save(ROOT / "assets/pycalc.ico", sizes=SIZES)
            image.save(ROOT / "src/pycalc/app.ico", sizes=SIZES)


if __name__ == "__main__":
    main()

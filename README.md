# HollowKnightWiki.Mp4ToWebP
A compression and conversion algorithm to turn `.mp4` recordings into `.webp` animations with standardized quality for the [Hollow Knight Wiki](https://hollowknight.wiki/).

Requirements:
- OpenCV
- Pillow
- Numpy

Usage:
- Place script into the same folder as `<clip_name>.mp4`.
- Run `python convert.py <clip_name>`.
- The resulting `.webp` files will be `<clip_name>/<clip_name>_<quality>.webp` with a quality of "HIGH", "MID" and "LOW".

#!/usr/bin/env python3
"""Render an emoji onto a coloured square: PWA icons for one page folder.

Usage: python3 tools/make_icons.py EMOJI BG_HEX OUT_DIR
Writes icon-192.png, icon-512.png, apple-touch-icon.png (180). Needs macOS
Apple Color Emoji and Pillow. Emoji fills ~60% so the maskable safe zone holds it.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

EMOJI_FONT = "/System/Library/Fonts/Apple Color Emoji.ttc"
EMOJI_PX = 160  # the only large bitmap strike in Apple Color Emoji

emoji, bg, out = sys.argv[1], sys.argv[2], sys.argv[3]
font = ImageFont.truetype(EMOJI_FONT, EMOJI_PX)
glyph = Image.new("RGBA", (EMOJI_PX * 2, EMOJI_PX * 2))
ImageDraw.Draw(glyph).text((EMOJI_PX, EMOJI_PX), emoji, font=font, embedded_color=True, anchor="mm")
glyph = glyph.crop(glyph.getbbox())

for name, size in (("icon-192.png", 192), ("icon-512.png", 512), ("apple-touch-icon.png", 180)):
    canvas = Image.new("RGBA", (size, size), bg)
    scale = size * 0.6 / max(glyph.size)
    g = glyph.resize((round(glyph.width * scale), round(glyph.height * scale)), Image.LANCZOS)
    canvas.alpha_composite(g, ((size - g.width) // 2, (size - g.height) // 2))
    canvas.convert("RGB").save(os.path.join(out, name), optimize=True)
print(f"icons written to {out}")

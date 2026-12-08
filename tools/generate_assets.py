#!/usr/bin/env python3
"""Generate deterministic pixel-art item icons for the Something prototype."""
from pathlib import Path
import struct
import zlib

ROOT = Path(__file__).resolve().parents[1] / "mod" / "assets" / "something" / "textures" / "item"


def png_chunk(kind: bytes, data: bytes) -> bytes:
    body = kind + data
    return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)


def write_png(path: Path, width: int, height: int, pixels: list[list[tuple[int, int, int, int]]]) -> None:
    raw = b"".join(b"\x00" + bytes(channel for pixel in row for channel in pixel) for row in pixels)
    header = struct.pack(">2I5B", width, height, 8, 6, 0, 0, 0)
    payload = b"\x89PNG\r\n\x1a\n"
    payload += png_chunk(b"IHDR", header)
    payload += png_chunk(b"IDAT", zlib.compress(raw, 9))
    payload += png_chunk(b"IEND", b"")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)


def canvas(size: int = 32):
    clear = (0, 0, 0, 0)
    return [[clear for _ in range(size)] for _ in range(size)]


def rect(px, x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(len(px), y1)):
        for x in range(max(0, x0), min(len(px[0]), x1)):
            px[y][x] = color


def line(px, x0, y0, x1, y1, color, thickness=2):
    dx, dy = abs(x1-x0), abs(y1-y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx-dy
    while True:
        rect(px, x0-thickness//2, y0-thickness//2,
             x0+(thickness+1)//2, y0+(thickness+1)//2, color)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2*err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy


def make_whistle():
    px = canvas()
    outline = (42, 30, 27, 255)
    gold = (210, 164, 72, 255)
    light = (246, 211, 126, 255)
    shade = (130, 84, 39, 255)
    dark = (48, 39, 35, 255)
    thread = (119, 49, 52, 255)
    rect(px, 10, 9, 23, 23, outline)
    rect(px, 11, 10, 22, 22, gold)
    rect(px, 12, 11, 20, 15, light)
    rect(px, 14, 16, 21, 20, shade)
    rect(px, 5, 11, 12, 17, outline)
    rect(px, 6, 12, 11, 16, gold)
    rect(px, 7, 13, 10, 14, dark)
    rect(px, 20, 6, 25, 11, outline)
    rect(px, 21, 7, 24, 10, light)
    rect(px, 16, 12, 20, 15, dark)
    rect(px, 17, 12, 19, 13, (12, 12, 14, 255))
    rect(px, 22, 19, 26, 25, outline)
    rect(px, 23, 20, 25, 24, thread)
    rect(px, 24, 23, 28, 28, thread)
    rect(px, 25, 26, 28, 29, outline)
    rect(px, 14, 21, 18, 24, outline)
    rect(px, 15, 21, 17, 23, dark)
    for y in (20, 22, 24):
        rect(px, 12, y, 15, y + 1, outline)
        rect(px, 18, y, 21, y + 1, outline)
    rect(px, 15, 20, 17, 21, light)
    write_png(ROOT / "tarantula_whistle.png", 32, 32, px)


def make_spider_item():
    px = canvas()
    outline = (25, 19, 18, 255)
    dark = (54, 37, 32, 255)
    brown = (105, 67, 48, 255)
    mid = (151, 102, 68, 255)
    gold = (218, 174, 91, 255)
    shine = (255, 221, 151, 255)

    # Eight thick, bent legs, each with a visible knee and tapered-looking foot.
    legs = [
        ((13, 13), (8, 8), (3, 7)), ((12, 16), (6, 15), (2, 18)),
        ((13, 19), (8, 23), (4, 28)), ((15, 21), (13, 27), (10, 30)),
        ((19, 13), (24, 8), (29, 7)), ((20, 16), (26, 15), (30, 18)),
        ((19, 19), (24, 23), (28, 28)), ((17, 21), (19, 27), (22, 30)),
    ]
    for a, b, c in legs:
        line(px, *a, *b, outline, 4)
        line(px, *b, *c, outline, 3)
        line(px, *a, *b, brown, 2)
        line(px, *b, *c, mid, 1)
        rect(px, b[0]-1, b[1]-1, b[0]+2, b[1]+2, gold)

    # Fuzzy abdomen and carapace.
    rect(px, 12, 14, 21, 22, outline)
    rect(px, 13, 15, 20, 21, brown)
    rect(px, 14, 16, 19, 20, mid)
    rect(px, 15, 16, 18, 18, gold)
    rect(px, 14, 18, 19, 20, dark)
    rect(px, 13, 10, 20, 17, outline)
    rect(px, 14, 11, 19, 16, dark)
    rect(px, 15, 11, 18, 14, mid)
    rect(px, 15, 12, 17, 13, shine)
    # Pedipalps and tiny fangs.
    rect(px, 12, 17, 14, 20, gold)
    rect(px, 19, 17, 21, 20, gold)
    rect(px, 14, 20, 16, 23, outline)
    rect(px, 17, 20, 19, 23, outline)
    rect(px, 15, 20, 16, 22, shine)
    rect(px, 17, 20, 18, 22, shine)
    # Fine highlights on abdomen.
    rect(px, 15, 17, 17, 18, (190, 135, 87, 255))
    rect(px, 16, 19, 18, 20, (190, 135, 87, 255))
    write_png(ROOT / "tarantula_item.png", 32, 32, px)


def make_spawn_egg():
    px = canvas()
    outline = (38, 28, 24, 255)
    gold_dark = (119, 73, 35, 255)
    gold = (207, 151, 67, 255)
    light = (246, 204, 117, 255)
    cream = (255, 232, 175, 255)
    brown = (81, 49, 37, 255)
    dark = (35, 26, 25, 255)

    # Egg silhouette with a shaded rim.
    rect(px, 12, 3, 20, 5, outline)
    rect(px, 9, 5, 23, 8, outline)
    rect(px, 7, 8, 25, 13, outline)
    rect(px, 6, 13, 26, 21, outline)
    rect(px, 7, 21, 25, 26, outline)
    rect(px, 9, 26, 23, 29, outline)
    rect(px, 12, 29, 20, 30, outline)
    rect(px, 12, 4, 20, 6, gold_dark)
    rect(px, 10, 6, 22, 9, gold)
    rect(px, 8, 9, 24, 14, gold)
    rect(px, 7, 14, 25, 21, light)
    rect(px, 8, 21, 24, 25, gold)
    rect(px, 10, 25, 22, 28, gold_dark)
    rect(px, 13, 6, 16, 8, cream)
    rect(px, 9, 10, 11, 17, cream)
    rect(px, 8, 18, 10, 21, gold)

    # Small spider emblem embedded into the shell.
    for a, b, c in [
        ((13, 15), (10, 12), (9, 11)), ((13, 17), (10, 17), (8, 19)),
        ((14, 19), (12, 22), (10, 23)), ((15, 20), (14, 24), (13, 25)),
        ((19, 15), (22, 12), (23, 11)), ((19, 17), (22, 17), (24, 19)),
        ((18, 19), (20, 22), (22, 23)), ((17, 20), (18, 24), (19, 25)),
    ]:
        line(px, *a, *b, dark, 2)
        line(px, *b, *c, dark, 1)
    rect(px, 13, 14, 19, 21, outline)
    rect(px, 14, 15, 18, 20, brown)
    rect(px, 15, 15, 17, 17, gold)
    rect(px, 15, 16, 16, 17, cream)
    rect(px, 14, 18, 18, 19, dark)
    rect(px, 13, 20, 15, 22, dark)
    rect(px, 17, 20, 19, 22, dark)
    write_png(ROOT / "tarantula_spawn_egg.png", 32, 32, px)


if __name__ == "__main__":
    make_whistle()
    make_spider_item()
    make_spawn_egg()

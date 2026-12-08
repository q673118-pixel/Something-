#!/usr/bin/env python3
"""Generate deterministic, dependency-free PNG textures for the Something prototype."""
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


def make_whistle() -> None:
    width = height = 32
    transparent = (0, 0, 0, 0)
    pixels = [[transparent for _ in range(width)] for _ in range(height)]

    def rect(x0: int, y0: int, x1: int, y1: int, color: tuple[int, int, int, int]) -> None:
        for y in range(max(0, y0), min(height, y1)):
            for x in range(max(0, x0), min(width, x1)):
                pixels[y][x] = color

    outline = (42, 30, 27, 255)
    gold = (210, 164, 72, 255)
    light = (246, 211, 126, 255)
    shade = (130, 84, 39, 255)
    dark = (48, 39, 35, 255)
    thread = (119, 49, 52, 255)

    rect(10, 9, 23, 23, outline)
    rect(11, 10, 22, 22, gold)
    rect(12, 11, 20, 15, light)
    rect(14, 16, 21, 20, shade)
    rect(5, 11, 12, 17, outline)
    rect(6, 12, 11, 16, gold)
    rect(7, 13, 10, 14, dark)
    rect(20, 6, 25, 11, outline)
    rect(21, 7, 24, 10, light)
    rect(16, 12, 20, 15, dark)
    rect(17, 12, 19, 13, (12, 12, 14, 255))
    rect(22, 19, 26, 25, outline)
    rect(23, 20, 25, 24, thread)
    rect(24, 23, 28, 28, thread)
    rect(25, 26, 28, 29, outline)
    rect(14, 21, 18, 24, outline)
    rect(15, 21, 17, 23, dark)
    for y in (20, 22, 24):
        rect(12, y, 15, y + 1, outline)
        rect(18, y, 21, y + 1, outline)
    rect(15, 20, 17, 21, light)

    write_png(ROOT / "tarantula_whistle.png", width, height, pixels)


if __name__ == "__main__":
    make_whistle()

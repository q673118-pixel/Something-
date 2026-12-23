#!/usr/bin/env python3
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "target" / "stevecrawler.hmod"
INCLUDE_ROOTS = ("assets", "data", "src")
INCLUDE_FILES = ("horizon-mod.toml", "Cargo.toml")

def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    files = []
    for name in INCLUDE_FILES:
        path = ROOT / name
        if not path.is_file():
            raise SystemExit(f"missing required file: {name}")
        files.append(path)
    for folder in INCLUDE_ROOTS:
        base = ROOT / folder
        if base.exists():
            files.extend(p for p in base.rglob("*") if p.is_file() and not p.is_symlink())
    with ZipFile(OUT, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(files):
            archive.write(path, path.relative_to(ROOT).as_posix())
    print(f"source package: {OUT}")
    print(f"files: {len(files)}")

if __name__ == "__main__":
    main()

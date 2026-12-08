#!/usr/bin/env python3
"""Validate and package the native source project as a flat Starling .hmod ZIP."""
from pathlib import Path
import json
import tomllib
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MOD = ROOT / "mod"
DIST = MOD / "dist"
OUTPUT = DIST / "something-0.1.0.hmod"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"PACKAGE ERROR: {message}")


def main() -> None:
    manifest_path = MOD / "horizon-mod.toml"
    cargo_path = MOD / "Cargo.toml"
    source_path = MOD / "src" / "lib.rs"
    require(manifest_path.is_file(), "missing horizon-mod.toml")
    require(cargo_path.is_file(), "missing Cargo.toml")
    require(source_path.is_file(), "missing src/lib.rs")
    manifest = tomllib.loads(manifest_path.read_text(encoding="utf-8"))
    cargo = tomllib.loads(cargo_path.read_text(encoding="utf-8"))

    require(manifest.get("id") == "something", "manifest id must be 'something'")
    require(manifest.get("api") == "0.2", "expected content API 0.2")
    require(manifest.get("capabilities") == ["registries"], "expected registries capability")
    native = manifest.get("native", {})
    require(native.get("game") == "26.3", "native game pin must be 26.3")
    require(native.get("horizon") == "ff303502a4f7982551a0e0d3622d9268efe9e829",
            "Horizon pin does not match the Starling 0.9.0 release commit")
    require(native.get("mixins") == "5a64af938ec86b00d53d16a408aabc0038fb3e57",
            "mixins pin does not match Starling 0.9.0")
    require(cargo.get("package", {}).get("edition") == "2024", "Rust edition must be 2024")
    require("horizon-mod-api" in cargo.get("dependencies", {}), "missing horizon-mod-api dependency")

    source = source_path.read_text(encoding="utf-8")
    for marker in ("#[mod_api::horizon_mod]", "impl ItemPart", "impl EntityPart",
                   "impl EntityRenderer", "impl Goal"):
        require(marker in source, f"Rust source is missing expected implementation: {marker}")

    json_files = sorted((MOD / "data").rglob("*.json")) + sorted((MOD / "assets").rglob("*.json"))
    for path in json_files:
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            raise SystemExit(f"PACKAGE ERROR: invalid JSON in {path.relative_to(MOD)}: {exc}") from exc

    files = []
    for folder in ("src", "assets", "data"):
        files.extend(p for p in (MOD / folder).rglob("*") if p.is_file())
    files.extend([manifest_path, cargo_path, MOD / "README.md"])
    require(any(p.name == "tarantula_whistle.png" for p in files),
            "generated whistle texture is missing")

    DIST.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(set(files)):
            archive.write(path, path.relative_to(MOD).as_posix())

    with zipfile.ZipFile(OUTPUT, "r") as archive:
        bad = archive.testzip()
        require(bad is None, f"ZIP CRC test failed at {bad}")
        names = set(archive.namelist())
        require("horizon-mod.toml" in names, "manifest is not at archive root")
        require("Cargo.toml" in names, "Cargo.toml is not at archive root")
        require("src/lib.rs" in names, "source crate is missing from archive")

    print(f"Created {OUTPUT.relative_to(ROOT)} ({OUTPUT.stat().st_size} bytes)")
    print(f"Included {len(files)} source/resource files; ZIP integrity: OK")
    print("Note: this validates package structure, not native Rust compilation.")


if __name__ == "__main__":
    main()

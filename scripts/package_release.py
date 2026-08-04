#!/usr/bin/env python3
"""Create a reproducible Resume Forge release archive."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "resume-forge"
DIST_DIR = ROOT / "dist"
ARCHIVE = DIST_DIR / "resume-forge.zip"
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def add_file(archive: ZipFile, source: Path, target: Path) -> None:
    info = ZipInfo(target.as_posix(), FIXED_TIME)
    info.compress_type = ZIP_DEFLATED
    info.external_attr = (0o644 & 0xFFFF) << 16
    archive.writestr(info, source.read_bytes())


def main() -> None:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    files = [ROOT / "LICENSE", ROOT / "README.md"]
    files.extend(
        path
        for path in sorted(SKILL_DIR.rglob("*"))
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    )

    with ZipFile(ARCHIVE, "w") as archive:
        for source in files:
            target = source.relative_to(ROOT)
            add_file(archive, source, target)

    print(ARCHIVE)


if __name__ == "__main__":
    main()

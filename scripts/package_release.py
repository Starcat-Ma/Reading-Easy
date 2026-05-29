from __future__ import annotations

import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PLUGIN_ROOT = ROOT / "reading-easy"
DIST = ROOT / "dist"


def write_zip(zip_path: Path, files: list[tuple[Path, Path]]) -> None:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, arcname in files:
            zf.write(src, arcname.as_posix())


def iter_files(base: Path):
    for path in sorted(base.rglob("*")):
        if path.is_file():
            yield path


def codex_files() -> list[tuple[Path, Path]]:
    files: list[tuple[Path, Path]] = []
    for path in iter_files(PLUGIN_ROOT):
        rel = path.relative_to(PLUGIN_ROOT)
        if rel.parts[0] == "scripts":
            continue
        files.append((path, rel))
    return files


def claude_files() -> list[tuple[Path, Path]]:
    skill_dir = PLUGIN_ROOT / "skills" / "reading-easy"
    files: list[tuple[Path, Path]] = []
    for path in iter_files(skill_dir):
        rel = Path("reading-easy") / path.relative_to(skill_dir)
        files.append((path, rel))
    return files


def main() -> None:
    write_zip(DIST / "reading-easy-codex-plugin.zip", codex_files())
    write_zip(DIST / "reading-easy-claude-skill.zip", claude_files())
    print(DIST / "reading-easy-codex-plugin.zip")
    print(DIST / "reading-easy-claude-skill.zip")


if __name__ == "__main__":
    main()

"""Восстановить обложки и цветные вклейки ch00 из местных японских EPUB."""

import re
from zipfile import ZipFile

from paths import CHAPTERS_DIR, SOURCE_IMAGES_ROOT, SOURCE_TEXT_ROOT


def extract(volume: int, names: set[str]) -> None:
    source = SOURCE_TEXT_ROOT / f"{volume}-ja.epub"
    if not source.exists():
        source = SOURCE_TEXT_ROOT / f"{volume:02}-ja.epub"
    folder = SOURCE_IMAGES_ROOT / f"v{volume}"
    with ZipFile(source) as book:
        for name in sorted(names):
            target = folder / name
            data = book.read(f"item/image/{name}")
            if target.exists():
                if target.read_bytes() != data:
                    print(f"Сохранён локальный вариант {target}")
                continue
            folder.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as out:
                out.write(data)
            print(target)


if __name__ == "__main__":
    for chapter in sorted(CHAPTERS_DIR.glob("v*-ch00.md")):
        volume = int(chapter.stem[1:].split("-")[0])
        names = set(re.findall(
            rf"source/images/v{volume}/((?:cover|kuchie-[0-9]+)\.jpg)\)",
            chapter.read_text(encoding="utf-8"),
        ))
        if names:
            extract(volume, names)

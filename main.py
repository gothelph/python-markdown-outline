"""Вывести заголовки документа Markdown с отступами."""

import argparse
import re
from pathlib import Path

FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.*)$")
CLOSING_HASHES = re.compile(r"[ \t]+#+[ \t]*$")


def outline(lines: list[str], depth: int) -> list[str]:
    rows = []
    open_fence = ""
    for line in lines:
        fence = FENCE.match(line)
        if fence:
            marker, tail = fence.groups()
            if not open_fence:
                open_fence = marker
            elif marker[0] == open_fence[0] and len(marker) >= len(open_fence) and not tail.strip():
                open_fence = ""
            continue
        if open_fence:
            continue
        heading = HEADING.match(line)
        if heading:
            hashes, body = heading.groups()
            title = CLOSING_HASHES.sub("", body).strip()
            if title and len(hashes) <= depth:
                rows.append(f"{'  ' * (len(hashes) - 1)}- {title}")
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Оглавление Markdown")
    parser.add_argument("file", type=Path, metavar="ФАЙЛ")
    parser.add_argument("--depth", type=int, choices=range(1, 7), default=6)
    args = parser.parse_args()
    try:
        lines = args.file.read_text(encoding="utf-8-sig").splitlines()
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f"Не удалось прочитать документ: {exc}\n")

    rows = outline(lines, args.depth)
    print("\n".join(rows) if rows else "Заголовки не найдены.")


if __name__ == "__main__":
    main()

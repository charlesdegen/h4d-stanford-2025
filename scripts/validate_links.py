"""Extract links from repo Markdown and JSON files.

This intentionally avoids network calls so it can run quickly and offline.
"""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
URL_RE = re.compile(r"https?://[^\s)\]\"']+")


def iter_text_files() -> list[Path]:
    return sorted(
        [
            *ROOT.glob("*.md"),
            *ROOT.glob("docs/*.md"),
            *ROOT.glob("templates/*.md"),
            *ROOT.glob("data/*.json"),
        ]
    )


def extract_urls(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".json":
        json.loads(text)
    return URL_RE.findall(text)


def main() -> int:
    urls_by_file: dict[str, list[str]] = {}
    for path in iter_text_files():
        urls = extract_urls(path)
        if urls:
            urls_by_file[str(path.relative_to(ROOT))] = urls

    total = sum(len(urls) for urls in urls_by_file.values())
    print(f"Found {total} URL references across {len(urls_by_file)} files.")
    for file_name, urls in urls_by_file.items():
        print(f"\n{file_name}")
        for url in urls:
            print(f"  - {url}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

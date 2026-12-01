"""Verify the portfolio's UTF-8 encoding and detect corruption in visible copy."""

import json
import os
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTENSIONS = {".html", ".css", ".js", ".mjs", ".json", ".md", ".svg"}
MOJIBAKE = re.compile(r"[\ufffd\u0080-\u009f]|\u00c3[\u0080-\u00bf]|\u00c2[\u0080-\u00bf]|\u00e2[\u20ac\u0080]")
LOST_LETTER = re.compile(r"[^\W\d_]\?[^\W\d_]")


class HtmlCopy(HTMLParser):
    def __init__(self):
        super().__init__()
        self.strings = []
        self.in_code = False

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.in_code = True
        self.strings.extend(
            value for name, value in attrs
            if value and name in {"alt", "aria-label", "title", "placeholder", "content"}
        )

    def handle_endtag(self, tag):
        if tag in {"script", "style"}:
            self.in_code = False

    def handle_data(self, data):
        if not self.in_code:
            self.strings.append(data)


def check(path):
    text = path.read_bytes().decode("utf-8")
    if text.startswith("\ufeff"):
        yield "save as UTF-8 without BOM"
    if MOJIBAKE.search(text):
        yield "possible mojibake or replacement characters"
    if path.suffix == ".html":
        if not re.search(r'<meta\s+charset=["\x27]utf-8["\x27]\s*/?>', text[:1024], re.I):
            yield "missing an early UTF-8 declaration"
        parser = HtmlCopy()
        parser.feed(text)
        strings = parser.strings
    elif path.suffix == ".json":
        strings = [entry["titulo"] for entry in json.loads(text)] if path.name == "formacion.json" else []
    else:
        strings = []
    for value in strings:
        match = LOST_LETTER.search(value)
        if match:
            yield f"possible lost character within a word near {match.group()!a}"


def main():
    count = errors = 0
    for directory, folders, files in os.walk(ROOT):
        folders[:] = [name for name in folders if not name.startswith(".") and name != "node_modules"]
        for name in files:
            path = Path(directory) / name
            if path.suffix not in EXTENSIONS:
                continue
            count += 1
            try:
                issues = list(check(path))
            except (UnicodeError, ValueError, KeyError) as error:
                issues = [str(error)]
            for issue in issues:
                errors += 1
                print(f"{path.relative_to(ROOT)}: {issue}")
    print(f"{count} files checked; {errors} encoding issues.")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())

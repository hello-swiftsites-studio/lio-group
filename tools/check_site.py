#!/usr/bin/env python3
"""Dependency-free structural checks for the Lio Group static website."""
from __future__ import annotations
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

ROOT = Path(__file__).resolve().parents[1]
SKIP_SCHEMES = {"http", "https", "mailto", "tel", "sms", "javascript", "data"}

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicates = set()
        self.refs = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        element_id = attrs.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.add(element_id)
            self.ids.add(element_id)
        for key in ("href", "src", "poster"):
            value = attrs.get(key)
            if value:
                self.refs.append((tag, key, value))
        if tag == "img" and "alt" not in attrs:
            self.errors.append("img element is missing an alt attribute")

def resolve_local(page: Path, raw: str):
    parsed = urlsplit(raw)
    if parsed.scheme.lower() in SKIP_SCHEMES or raw.startswith("//"):
        return None, None
    path = unquote(parsed.path)
    if not path:
        return page, parsed.fragment
    if path.startswith("/"):
        target = ROOT / path.lstrip("/")
    else:
        target = page.parent / path
    target = target.resolve()
    try:
        target.relative_to(ROOT.resolve())
    except ValueError:
        return None, None
    if target.is_dir():
        target = target / "index.html"
    return target, parsed.fragment

def main():
    pages = sorted(p for p in ROOT.rglob("*.html") if ".git" not in p.parts)
    if not pages:
        print("FAIL: no HTML pages found")
        return 1
    failures = []
    checked_refs = 0
    for page in pages:
        parser = PageParser()
        try:
            parser.feed(page.read_text(encoding="utf-8"))
            parser.close()
        except Exception as exc:
            failures.append(f"{page.relative_to(ROOT)}: HTML parse failed: {exc}")
            continue
        for duplicate in sorted(parser.duplicates):
            failures.append(f"{page.relative_to(ROOT)}: duplicate id '{duplicate}'")
        for message in parser.errors:
            failures.append(f"{page.relative_to(ROOT)}: {message}")
        for tag, attr, raw in parser.refs:
            target, fragment = resolve_local(page, raw)
            if target is None:
                continue
            checked_refs += 1
            if not target.exists() or not target.is_file():
                failures.append(f"{page.relative_to(ROOT)}: broken {attr} on <{tag}>: {raw}")
            elif fragment and target.suffix.lower() in {".html", ".htm"}:
                linked = PageParser()
                try:
                    linked.feed(target.read_text(encoding="utf-8"))
                except Exception:
                    continue
                if fragment not in linked.ids:
                    failures.append(f"{page.relative_to(ROOT)}: missing fragment #{fragment} in {raw}")
    print(f"Checked {len(pages)} HTML pages and {checked_refs} local references.")
    if failures:
        print(f"Found {len(failures)} issue(s):")
        for failure in failures:
            print(f" - {failure}")
        return 1
    print("PASS: no broken local references, duplicate IDs or missing image alt attributes found.")
    return 0

if __name__ == "__main__":
    sys.exit(main())

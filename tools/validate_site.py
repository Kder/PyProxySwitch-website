"""Validate local links and basic metadata in the static website."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
EXTERNAL_SCHEMES = {"http", "https", "mailto", "tel", "data"}
OBSOLETE_SNIPPETS = {
    "pyproxyswitch-cli": "removed command entry point",
    "python PyProxySwitch.py": "unsupported direct source launch",
}


class ReferenceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.references: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag not in {"a", "img", "link", "script"}:
            return
        values = dict(attrs)
        reference = values.get("href") or values.get("src")
        if reference:
            self.references.append(reference)


def validate_page(page: Path) -> list[str]:
    errors: list[str] = []
    content = page.read_text(encoding="utf-8")
    parser = ReferenceParser()
    parser.feed(content)

    for reference in parser.references:
        parsed = urlsplit(reference)
        if parsed.scheme in EXTERNAL_SCHEMES or parsed.netloc or not parsed.path:
            continue
        destination = (page.parent / unquote(parsed.path)).resolve()
        try:
            destination.relative_to(ROOT)
        except ValueError:
            errors.append(f"{page.relative_to(ROOT)}: link escapes site: {reference}")
            continue
        if not destination.exists():
            errors.append(f"{page.relative_to(ROOT)}: missing target: {reference}")

    if "<meta charset=\"utf-8\"" not in content:
        errors.append(f"{page.relative_to(ROOT)}: missing UTF-8 metadata")
    for snippet, reason in OBSOLETE_SNIPPETS.items():
        if snippet in content:
            errors.append(
                f"{page.relative_to(ROOT)}: obsolete text {snippet!r} ({reason})"
            )
    return errors


def main() -> int:
    pages = sorted(ROOT.rglob("*.html"))
    errors = [error for page in pages for error in validate_page(page)]
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Validated {len(pages)} HTML pages; all local targets exist.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

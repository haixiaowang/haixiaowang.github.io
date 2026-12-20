"""Check links against the built Pages tree and print external URLs for Lychee."""

import os
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

root = Path("_site").resolve()
site = os.environ["SITE_URL"]
host = urlsplit(site).netloc.lower()


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id" or (tag == "a" and key == "name"):
                self.ids.add(value)
            if key in ("href", "src", "poster", "action", "xlink:href"):
                self.links.append((value or "").strip())


pages = {path: Page(path) for path in root.rglob("*.html")}
if root / "index.html" not in pages:
    sys.exit("Missing rendered _site/index.html")

external = set()
errors = []
checked = 0
for path, page in pages.items():
    source = path.relative_to(root)
    for link in page.links:
        decoded = unquote(link)
        if "{{" in decoded or "{%" in decoded:
            errors.append(f"{source}: unrendered Liquid in {link}")
            continue
        raw = urlsplit(link)
        if raw.scheme in ("mailto", "tel", "data"):
            continue
        # urljoin would silently turn a bare "https://" into the current page.
        absolute = raw.scheme or link.startswith("//")
        if not link or (absolute and not raw.hostname):
            errors.append(f"{source}: invalid URL {link}")
            continue
        url = urlsplit(urljoin(f"{site}/{source}", link))
        if url.scheme not in ("http", "https"):
            errors.append(f"{source}: unsupported URL {link}")
            continue
        if url.netloc.lower() != host:
            external.add(url.geturl())
            continue

        checked += 1
        target = (root / unquote(url.path).lstrip("/")).resolve()
        if url.path.endswith("/") or target.is_dir():
            target = (target / "index.html").resolve()
        if root not in target.parents or not target.is_file():
            errors.append(f"{source}: missing target {link}")
        elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            errors.append(f"{source}: missing fragment {link}")

print(f"{len(pages)} pages, {checked} local links, {len(external)} external URLs", file=sys.stderr)
if errors:
    sys.exit("\n".join(errors))
for url in sorted(external):
    print(url)

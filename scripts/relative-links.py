#!/usr/bin/env python3
"""Make the built site's own links root-relative.

Zola writes every internal link, image and stylesheet as an absolute https URL
from base_url. Root-relative links keep the site whole however it is reached
(http or https, apex or www), for instance while GitHub Pages is still waiting
for its certificate. The canonical link, the links to other languages and the
Open Graph tags stay absolute.

Usage: relative-links.py [public-dir]   (the domain is read from public/CNAME)
"""
import pathlib
import re
import sys

public = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
domain = (public / "CNAME").read_text().strip()
origin = re.escape(f"https://{domain}/")
attr = re.compile(rf'\b(href|src|srcset)="{origin}')
home = re.compile(rf'\bhref="https://{re.escape(domain)}"')
absolute = re.compile(r'(<link rel="(?:canonical|alternate)"[^>]*>)')  # these must keep the full address

changed = 0
for page in public.rglob("*.html"):
    text = page.read_text()
    parts = absolute.split(text)
    parts[::2] = [home.sub('href="/"', attr.sub(r'\1="/', part)) for part in parts[::2]]
    new = "".join(parts)
    if new != text:
        page.write_text(new)
        changed += 1
print(f"relative-links: {changed} pages rewritten for {domain}")

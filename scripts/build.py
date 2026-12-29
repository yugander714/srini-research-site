#!/usr/bin/env python3
"""Render the static site from templates, publications, and site config."""

from __future__ import annotations

import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "src" / "index.template.html"
DATA = ROOT / "data" / "publications.json"
SITE = ROOT / "data" / "site.json"
OUTPUT = ROOT / "index.html"
PUBLIC = ROOT / "public"

# Files and folders the host should serve after a production build.
PUBLIC_ENTRIES = (
    "index.html",
    "og.jpg",
    "favicon.ico",
    "robots.txt",
    "sitemap.xml",
    "site.webmanifest",
    ".nojekyll",
    "assets",
    "css",
    "js",
)

BADGE_LABELS = {
    "best-paper": "Best Paper",
    "first-author": "First author",
}


def is_self(name: str) -> bool:
    lowered = name.lower().replace(".", "")
    return "songa" in lowered


def render_authors(authors: list[str]) -> str:
    parts = []
    for author in authors:
        escaped = html.escape(author)
        if is_self(author):
            parts.append(f"<strong>{escaped}</strong>")
        else:
            parts.append(escaped)
    if len(parts) == 1:
        return parts[0]
    if len(parts) == 2:
        return f"{parts[0]} and {parts[1]}"
    return ", ".join(parts[:-1]) + f", and {parts[-1]}"


def render_publication(item: dict) -> str:
    title = html.escape(item["title"])
    url = item.get("url")
    title_html = (
        f'<a href="{html.escape(url, quote=True)}" rel="noopener noreferrer">{title}</a>' if url else title
    )

    badges = []
    for badge in item.get("badges") or []:
        label = BADGE_LABELS.get(badge, badge)
        badges.append(
            f'<span class="badge badge-{html.escape(badge)}">{html.escape(label)}</span>'
        )
    badge_html = f'<span class="badges">{"".join(badges)}</span>' if badges else ""

    meta_bits = [html.escape(item.get("venue", "")), str(item.get("year", ""))]
    if item.get("note"):
        meta_bits.append(html.escape(item["note"]))
    meta = " · ".join(bit for bit in meta_bits if bit)

    links = []
    if url:
        label = html.escape(item.get("urlLabel") or "Paper")
        links.append(
            f'<a href="{html.escape(url, quote=True)}" rel="noopener noreferrer">{label}</a>'
        )
    if item.get("doi"):
        doi = html.escape(item["doi"])
        links.append(f'<span class="doi">DOI {doi}</span>')
    link_html = f'<p class="pub-links">{" · ".join(links)}</p>' if links else ""

    return f"""        <li class="pub">
          <p class="pub-title">{title_html} {badge_html}</p>
          <p class="pub-authors">{render_authors(item.get("authors") or [])}</p>
          <p class="pub-meta">{meta}</p>
          {link_html}
        </li>"""


def normalize_base_url(value: str) -> str:
    base = value.strip()
    if not base:
        raise SystemExit("data/site.json is missing baseUrl")
    if not base.endswith("/"):
        base += "/"
    return base


def write_seo_files(base_url: str) -> None:
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nSitemap: " + base_url + "sitemap.xml\n",
        encoding="utf-8",
    )
    (ROOT / "sitemap.xml").write_text(
        """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{base}</loc>
  </url>
</urlset>
""".format(base=html.escape(base_url)),
        encoding="utf-8",
    )
    manifest = {
        "name": "Srinivasateja Songa",
        "short_name": "Srini Songa",
        "start_url": "./",
        "display": "browser",
        "background_color": "#f4efe6",
        "theme_color": "#f4efe6",
        "icons": [
            {
                "src": "assets/icon-192.png",
                "sizes": "192x192",
                "type": "image/png",
            },
            {
                "src": "assets/icon-512.png",
                "sizes": "512x512",
                "type": "image/png",
            },
        ],
    }
    (ROOT / "site.webmanifest").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    nojekyll = ROOT / ".nojekyll"
    if not nojekyll.exists():
        nojekyll.write_text("", encoding="utf-8")


def write_public() -> None:
    if PUBLIC.exists():
        shutil.rmtree(PUBLIC)
    PUBLIC.mkdir()
    for name in PUBLIC_ENTRIES:
        source = ROOT / name
        destination = PUBLIC / name
        if not source.exists():
            raise SystemExit(f"Missing site file: {source}")
        if source.is_dir():
            shutil.copytree(source, destination)
        else:
            shutil.copy2(source, destination)


def main() -> None:
    site = json.loads(SITE.read_text(encoding="utf-8"))
    base_url = normalize_base_url(site.get("baseUrl", ""))
    verification = html.escape(site.get("googleSiteVerification") or "", quote=True)

    payload = json.loads(DATA.read_text(encoding="utf-8"))
    items = payload["publications"]
    rendered = "\n".join(render_publication(item) for item in items)
    template = TEMPLATE.read_text(encoding="utf-8")
    for placeholder in ("{{PUBLICATIONS}}", "{{BASE_URL}}", "{{GOOGLE_SITE_VERIFICATION}}"):
        if placeholder not in template:
            raise SystemExit(f"Template is missing {placeholder} placeholder")

    page = (
        template.replace("{{PUBLICATIONS}}", rendered)
        .replace("{{BASE_URL}}", html.escape(base_url, quote=True))
        .replace("{{GOOGLE_SITE_VERIFICATION}}", verification)
    )
    OUTPUT.write_text(page, encoding="utf-8")
    write_seo_files(base_url)
    write_public()
    print(f"Wrote {OUTPUT} and {PUBLIC} with {len(items)} publications")
    print(f"Base URL: {base_url}")


if __name__ == "__main__":
    main()

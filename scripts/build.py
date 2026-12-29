#!/usr/bin/env python3
"""Render index.html from the HTML template and publications.json."""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "src" / "index.template.html"
DATA = ROOT / "data" / "publications.json"
OUTPUT = ROOT / "index.html"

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


def main() -> None:
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    items = payload["publications"]
    rendered = "\n".join(render_publication(item) for item in items)
    template = TEMPLATE.read_text(encoding="utf-8")
    if "{{PUBLICATIONS}}" not in template:
        raise SystemExit("Template is missing {{PUBLICATIONS}} placeholder")
    OUTPUT.write_text(template.replace("{{PUBLICATIONS}}", rendered), encoding="utf-8")
    print(f"Wrote {OUTPUT} with {len(items)} publications")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Rebuild sitemap.xml / sitemap-pages.xml / sitemaps/*.xml from on-disk HTML."""
from __future__ import annotations

from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://kakobuylinkfind.com"
TODAY = date.today().isoformat()
CHUNK = 200


def abs_url(path: str) -> str:
    if not path.startswith("/"):
        path = "/" + path
    return ORIGIN + path


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def urlset(entries: list[tuple[str, str, str, str]]) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, lastmod, freq, pri in entries:
        lines.append(
            f"  <url><loc>{escape(loc)}</loc><lastmod>{lastmod}</lastmod>"
            f"<changefreq>{freq}</changefreq><priority>{pri}</priority></url>"
        )
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def main() -> None:
    page_specs: list[tuple[str, str, str]] = [
        ("/", "daily", "1.0"),
        ("/finds/", "daily", "0.9"),
        # shop.html is a noindex redirect — omit from sitemap
        ("/brands/", "weekly", "0.8"),
        ("/guides.html", "weekly", "0.7"),
        ("/guide.html", "monthly", "0.5"),
        ("/about.html", "monthly", "0.5"),
        ("/author.html", "monthly", "0.4"),
        ("/privacy.html", "monthly", "0.3"),
        ("/terms.html", "monthly", "0.3"),
    ]
    cats = [
        "shoes", "t-shirts", "hoodies", "jackets", "pants", "sets", "jersey",
        "underwear", "headwear", "glasses", "watches", "perfume", "accessories",
        "bricks", "other",
    ]
    for c in cats:
        if (ROOT / c / "index.html").exists():
            page_specs.append((f"/{c}/", "daily", "0.8"))

    for b in sorted(
        p.name
        for p in (ROOT / "brands").iterdir()
        if p.is_dir() and (p / "index.html").exists()
    ):
        page_specs.append((f"/brands/{b}/", "weekly", "0.6"))

    seen: set[str] = set()
    pages: list[tuple[str, str, str, str]] = []
    for path, freq, pri in page_specs:
        if path in seen:
            continue
        seen.add(path)
        pages.append((abs_url(path), TODAY, freq, pri))
    write(ROOT / "sitemap-pages.xml", urlset(pages))

    items = sorted(
        p.name
        for p in (ROOT / "item").iterdir()
        if p.is_dir() and (p / "index.html").exists()
    )
    products = [
        (abs_url(f"/item/{slug}/"), TODAY, "weekly", "0.6") for slug in items
    ]

    sm_dir = ROOT / "sitemaps"
    for old in sm_dir.glob("*.xml"):
        old.unlink()

    product_sitemaps: list[str] = []
    for i in range(0, len(products), CHUNK):
        n = i // CHUNK + 1
        name = f"{n:02d}.xml"
        write(sm_dir / name, urlset(products[i : i + CHUNK]))
        product_sitemaps.append(f"sitemaps/{name}")

    index_parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for name in ["sitemap-pages.xml", *product_sitemaps]:
        index_parts.append(
            f"  <sitemap><loc>{escape(abs_url('/' + name))}</loc>"
            f"<lastmod>{TODAY}</lastmod></sitemap>"
        )
    index_parts.append("</sitemapindex>")
    index_xml = "\n".join(index_parts) + "\n"
    write(ROOT / "sitemap-index.xml", index_xml)
    write(ROOT / "sitemap.xml", index_xml)
    print(
        f"OK {TODAY}: {len(pages)} pages, {len(items)} products, "
        f"{len(product_sitemaps)} product sitemaps"
    )


if __name__ == "__main__":
    main()

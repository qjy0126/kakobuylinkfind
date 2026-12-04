# Kakobuy Spreadsheet (kakobuylinkfind.com) Design

Date: 2026-12-04  
Status: Approved for planning

## Goal

Ship a full Kakobuy Spreadsheet catalog site at `kakobuylinkfind.com`, branded **Kakobuy Spreadsheet**, based on `kakobuyqclink` functionality with a homepage/visual language closer to `https://www.kakobuywithqc.com/home/`.

## Brand & Domain

- Display name: Kakobuy Spreadsheet
- Domain: `kakobuylinkfind.com` (+ `www`)
- Affiliate code: `9v88f`
- Coupon code: `KAKOCARE`
- Checkout links: `https://item2.kakobuy.com/item/details?url=...&affcode=9v88f`
- Independent site disclaimer: not affiliated with official Kakobuy

## Approach

Clone the entire `kakobuyqclink` static site into this repo, then:

1. Globally rebrand domain/paths/copy to kakobuylinkfind / Kakobuy Spreadsheet
2. Restyle the homepage and shared chrome to match kakobuywithqc (yellow bookmark bar, red accent, category image grid, SEO body, converter, FAQ)
3. Keep catalog engines, category pages, item pages, brands, sitemaps, and CDN product images from the qclink pattern

Do **not** rebuild from scratch or invent a new product database.

## Information Architecture

| Area | Routes |
|---|---|
| Home | `/` |
| Full catalog | `/finds/`, `/shop.html` |
| Categories | `/shoes/`, `/t-shirts/`, `/hoodies/`, `/jackets/`, `/pants/`, `/sets/`, `/jersey/`, `/underwear/`, `/headwear/`, `/glasses/`, `/watches/`, `/perfume/`, `/accessories/`, `/bricks/`, `/other/` |
| Items | `/item/<slug>/`, `/item.html` |
| Brands | `/brands/`, `/brands/<slug>/` |
| Content | `/about.html`, `/guide.html`, `/guides.html`, `/author.html` |
| Legal | `/privacy.html`, `/terms.html`, `/404.html` |
| SEO/ops | `sitemap*.xml`, `robots.txt`, `llms.txt`, `CNAME`, `wrangler.toml`, `_headers` |

## Homepage Modules (kakobuywithqc-inspired)

1. Yellow top promo: bookmark reminder
2. Header: red K mark, brand name, domain subtitle, nav (Home / Shop All / Apparel / Lifestyle / Guides)
3. Hero: 15,000+ finds + QC headline, red CTA to `/finds/`, optional Google Sheet link, speed tip
4. Category grid with visual tiles + ALL PRODUCT
5. SEO sections: what/why/categories table + `KAKOCARE` benefits
6. Link converter (Taobao / Weidian / 1688 → Kakobuy)
7. FAQ localized to this domain
8. Footer with categories, browse links, help, disclaimer

Inner pages keep qclink catalog UX; unify accent color and header/footer with the home chrome.

## Data & Assets

- Product/catalog JS and generated SEO item pages sourced from qclink (same ~7k items)
- Product images via existing remote CDN pattern (`KF.productImgCdn`), not local bulk copy of `img/products`
- Local `img/` only for logo, favicon, category/hero chrome assets needed for the new look

## Error Handling

- Failed external Kakobuy/marketplace opens must not break browsing
- Broken product images fall back to a placeholder
- Empty search/filter states show a clear “no results” message
- Legal copy states this is discovery-only; checkout/shipping stays on Kakobuy

## Deployment

- Static assets hosted on Cloudflare (Workers/Assets via `wrangler.toml`)
- GitHub repo for source; deploy after user approval to push
- `CNAME` = `kakobuylinkfind.com`
- Wrangler name/routes for apex + www

## Out of Scope

- WooCommerce / WordPress backend
- Building a new product scrape pipeline in this project
- Changing affiliate code away from `9v88f`
- Managing unrelated sister sites

## Success Criteria

- Site loads at `kakobuylinkfind.com` with working categories, item pages, and Kakobuy checkout links using `9v88f`
- Homepage reads as Kakobuy Spreadsheet and visually echoes kakobuywithqc modules
- Product images resolve via CDN; no mass broken thumbs on catalog pages
- robots/sitemaps/canonicals point at the new domain

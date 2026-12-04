# Kakobuy Spreadsheet (kakobuylinkfind.com) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship a full Kakobuy Spreadsheet catalog at `kakobuylinkfind.com` by cloning `kakobuyqclink` and restyling the homepage toward `kakobuywithqc.com`.

**Architecture:** Static HTML/CSS/JS site. Copy from `/Users/cusky/Desktop/kakobuy网站/kakobuyqclink` (keep `item/` SEO pages; do not bulk-copy product image binaries if CDN covers them). Rebrand domain/brand strings, keep affiliate `9v88f` and `KF.productImgCdn`, then rewrite homepage + shared chrome CSS/JS to match the reference layout.

**Tech Stack:** Static HTML, vanilla JS (`KF.*`), CSS, Cloudflare Workers Static Assets (`wrangler.toml`), GitHub

## Global Constraints

- Display name: Kakobuy Spreadsheet
- Domain: kakobuylinkfind.com (+ www)
- Affiliate: 9v88f (item2.kakobuy.com checkout URLs)
- Coupon: KAKOCARE
- Source clone: `/Users/cusky/Desktop/kakobuy网站/kakobuyqclink`
- Product images: keep `KF.productImgCdn = "https://cdn.jsdelivr.net/gh/qjy0126/kakobuyqcsheets@main/"`
- Do not invent a new product DB; keep ~7k item pages
- Preserve design docs under `docs/superpowers/`

---

## File Structure

| Path | Responsibility |
|---|---|
| `js/data.js` | Site name/domain/origin, invite codes, agent URLs, guides/FAQ data |
| `js/ui.js` | Shared header/footer chrome |
| `js/i18n.js` | EN/PL strings including footer blurb |
| `js/pages.js` | Home category grid + converter wiring |
| `css/style.css` | Theme tokens + home/layout styles |
| `index.html` | Homepage modules (bookmark bar, hero, cats, SEO, converter, FAQ) |
| `CNAME`, `wrangler.toml`, `robots.txt`, `llms.txt`, sitemaps | Domain/deploy/SEO |
| `about.html`, `terms.html`, `privacy.html`, guides | Rebranded content pages |
| `item/**`, category/brand HTML | Bulk domain string replace from qclink |

---

### Task 1: Clone qclink into kakobuylinkfind (preserve docs)

**Files:**
- Create: entire site tree under `/Users/cusky/Desktop/kakobuy网站/kakobuylinkfind/` (except overwrite `docs/`)
- Exclude: `kakobuyqclink/.git`, `kakobuyqclink/.wrangler`, `kakobuyqclink/kakobuyhunt`, `kakobuyqclink/未命名文件夹`, `kakobuyqclink/img/products` (CDN), nested junk

**Interfaces:**
- Produces: working local copy of qclink files beside existing `docs/superpowers/`

- [ ] **Step 1: Rsync clone excluding junk and docs overwrite**

```bash
SRC="/Users/cusky/Desktop/kakobuy网站/kakobuyqclink"
DST="/Users/cusky/Desktop/kakobuy网站/kakobuylinkfind"
rsync -a \
  --exclude '.git' \
  --exclude '.wrangler' \
  --exclude 'kakobuyhunt' \
  --exclude '未命名文件夹' \
  --exclude 'img/products' \
  --exclude 'docs' \
  "$SRC/" "$DST/"
test -f "$DST/index.html" && test -f "$DST/js/data.js" && test -d "$DST/item" && test -f "$DST/docs/superpowers/specs/2026-12-04-kakobuylinkfind-design.md"
```

Expected: exit 0; `index.html`, `js/data.js`, `item/`, and design spec all present.

- [ ] **Step 2: Commit clone baseline**

```bash
cd "/Users/cusky/Desktop/kakobuy网站/kakobuylinkfind"
git add -A
git commit -m "$(cat <<'EOF'
Clone kakobuyqclink baseline into kakobuylinkfind.

EOF
)"
```

---

### Task 2: Global rebrand domain + base path + deploy config

**Files:**
- Modify: all text files containing `kakobuyqclink` / `Kakobuy QC Link` / path base `/kakobuyqclink`
- Modify: `CNAME`, `wrangler.toml`, `js/data.js`, `robots.txt`, `llms.txt`, sitemaps, HTML shells

**Interfaces:**
- Consumes: cloned tree from Task 1
- Produces: `KF.site.domain === "kakobuylinkfind.com"`; no remaining `kakobuyqclink.com` in site files (except historical docs if any)

- [ ] **Step 1: Bulk replace domain, brand, and GitHub-pages base path**

```bash
cd "/Users/cusky/Desktop/kakobuy网站/kakobuylinkfind"
# Base path used for GH Pages preview → new folder name
find . -type f \( -name '*.html' -o -name '*.js' -o -name '*.xml' -o -name '*.txt' -o -name '*.toml' -o -name '*.md' -o -name 'CNAME' -o -name '_headers' \) \
  ! -path './.git/*' ! -path './docs/*' -print0 | \
  xargs -0 perl -pi -e '
    s#kakobuyqclink\.com#kakobuylinkfind.com#g;
    s#/kakobuyqclink#/kakobuylinkfind#g;
    s#Kakobuy QC Link 2026#Kakobuy Spreadsheet 2026#g;
    s#Kakobuy QC Link#Kakobuy Spreadsheet#g;
    s#kakobuyqclink#kakobuylinkfind#g;
  '
```

- [ ] **Step 2: Set CNAME + wrangler routes explicitly**

Write `CNAME`:

```
kakobuylinkfind.com
```

Write `wrangler.toml`:

```toml
name = "kakobuylinkfind"
compatibility_date = "2026-09-16"
workers_dev = true

routes = [
  { pattern = "kakobuylinkfind.com", custom_domain = true },
  { pattern = "www.kakobuylinkfind.com", custom_domain = true }
]

[assets]
directory = "."
not_found_handling = "none"
html_handling = "auto-trailing-slash"
```

- [ ] **Step 3: Lock site config in `js/data.js`**

Ensure these exact values exist:

```js
KF.site = {
  name: "Kakobuy Spreadsheet 2026",
  domain: "kakobuylinkfind.com",
  origin: "https://kakobuylinkfind.com",
  updated: "Dec 4, 2026",
  sheetUrl: "https://docs.google.com/spreadsheets/d/1ouCVXknU6RYgA1bhcB0g3cPV3yr0a210C4q7IWd1DOc/edit?gid=1593055287#gid=1593055287",
};

KF.productImgCdn = "https://cdn.jsdelivr.net/gh/qjy0126/kakobuyqcsheets@main/";

KF.invite = {
  kakobuy: "9v88f",
  // keep other invite codes unchanged from clone
};
```

Also update base-path matcher to `/kakobuylinkfind`:

```js
const m = path.match(/^(\/kakobuylinkfind)(?=\/|$)/i);
```

- [ ] **Step 4: Verify rebrand**

```bash
cd "/Users/cusky/Desktop/kakobuy网站/kakobuylinkfind"
# Fail if old apex domain remains outside docs
! rg -n "kakobuyqclink\.com" --glob '!docs/**' --glob '!.git/**' .
# Affcode still present
rg -n "9v88f" js/data.js
# New domain present
rg -n "kakobuylinkfind\.com" CNAME wrangler.toml js/data.js index.html | head
```

Expected: first command finds nothing (exit 1 from rg is success for the `!` check); `9v88f` still in `js/data.js`; new domain in key files.

- [ ] **Step 5: Commit**

```bash
git add -A
git commit -m "$(cat <<'EOF'
Rebrand clone to kakobuylinkfind.com / Kakobuy Spreadsheet.

EOF
)"
```

---

### Task 3: Shared chrome — header/footer + i18n for Spreadsheet

**Files:**
- Modify: `js/ui.js` (header/footer markup)
- Modify: `js/i18n.js` (EN strings; PL keep parallel meaning)
- Modify: `css/style.css` (promo bar + header brand subtitle styles)

**Interfaces:**
- Consumes: `KF.site`, `KF.asset`, `KF.href` from `js/data.js`
- Produces: every page gets yellow bookmark promo + brand “Kakobuy Spreadsheet” + domain subtitle

- [ ] **Step 1: Update `header()` in `js/ui.js` to include promo + domain subtitle**

Replace the generated header block so it prepends:

```html
<div class="promo-bar">⚠️ Google rankings fluctuate daily! Bookmark this page (Ctrl+D) or Save it to your mobile Home Screen to keep the 2026 links ready. 🔥</div>
```

Brand copy must render:

```html
<a class="brand" href="${KF.asset("")}">
  <span class="brand-mark"><img src="${KF.asset("img/logo.png")}" alt="" /></span>
  <span class="brand-copy">
    <strong class="brand-name">Kakobuy Spreadsheet</strong>
    <span class="brand-domain">www.kakobuylinkfind.com</span>
  </span>
</a>
```

Nav links: Home → `/`, Shop All → `finds/`, categories via existing menus if present, Guides → `guides.html`.

Footer brand text: `Kakobuy Spreadsheet` (not QC Link).

- [ ] **Step 2: Update EN footer blurb in `js/i18n.js`**

```js
footer_blurb: "Independent Kakobuy Spreadsheet catalog with QC photos and listing links. We do not process orders or payments. Not officially affiliated with Kakobuy.",
```

Mirror the meaning in the PL `footer_blurb` string.

- [ ] **Step 3: Add promo/header CSS tokens in `css/style.css`**

```css
.promo-bar {
  background: #ffe566;
  color: #1a1214;
  text-align: center;
  font-size: 13px;
  font-weight: 600;
  padding: 8px 12px;
}
.brand-domain {
  display: block;
  color: var(--accent);
  font-size: 12px;
  font-weight: 700;
  margin-top: 2px;
}
```

Keep `--accent: #fb2840`.

- [ ] **Step 4: Smoke-check header string**

```bash
rg -n "promo-bar|Kakobuy Spreadsheet|www\.kakobuylinkfind\.com" js/ui.js css/style.css js/i18n.js
```

Expected: matches in all three files.

- [ ] **Step 5: Commit**

```bash
git add js/ui.js js/i18n.js css/style.css
git commit -m "$(cat <<'EOF'
Unify header/footer chrome for Kakobuy Spreadsheet branding.

EOF
)"
```

---

### Task 4: Homepage rewrite (kakobuywithqc modules)

**Files:**
- Modify: `index.html` (full home structure)
- Modify: `js/pages.js` (`renderHome` if needed for cat grid / sheet link / FAQ)
- Modify: `css/style.css` (hero CTA, category tiles, SEO/FAQ blocks)
- Modify: `js/data.js` FAQ entries to Spreadsheet wording + mention `KAKOCARE`

**Interfaces:**
- Consumes: `#cat-grid`, `#link-converter`, `#convert-input` hooks already used by `pages.js`
- Produces: home modules listed in the design spec

- [ ] **Step 1: Rewrite `index.html` main content**

Required sections in order inside `<main>`:

1. Hero: H1 `Kakobuy Spreadsheet 2026：15,000+ Best Finds with QC Photos`, speed lede, red CTA `EXPLORE 10,000+ ITEMS(NO LAG)` → `finds/`, sheet link via `#home-sheet-link` / `KF.site.sheetUrl`, pro tip
2. Explore categories: `#cat-grid` (keep id so `renderHome` fills it)
3. SEO trust block: what/why + category status table + `KAKOCARE` list (20% / ¥50 / ¥30 shipping vouchers)
4. `#converter` form (keep ids `link-converter`, `convert-input`, `convert-note`)
5. FAQ list (static HTML or filled from `KF.faq`)
6. Keep schema.org JSON-LD updated to kakobuylinkfind.com / Kakobuy Spreadsheet

Do not remove `<body data-page="home">` or script includes for `js/data.js` / `js/catalog.js` / `js/ui.js` / `js/pages.js` if present at end of file — preserve the same boot order as the clone.

- [ ] **Step 2: Ensure `renderHome` still wires converter + cats**

In `js/pages.js`, keep:

```js
if (page === "home") renderHome();
```

`renderHome` must still populate `#cat-grid` and bind `#link-converter` submit → `KF.kakobuyUrl(...)` open. If sheet link id exists, set `href` from `KF.site.sheetUrl`.

- [ ] **Step 3: Style hero CTA like reference**

```css
.hero-cta-main {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: var(--accent);
  color: #fff;
  font-weight: 800;
  letter-spacing: 0.02em;
  padding: 14px 22px;
  border-radius: 10px;
}
```

- [ ] **Step 4: Local preview check**

```bash
cd "/Users/cusky/Desktop/kakobuy网站/kakobuylinkfind"
python3 -m http.server 8765 >/tmp/kakobuylinkfind-http.log 2>&1 &
sleep 1
curl -s http://127.0.0.1:8765/ | rg -n "Kakobuy Spreadsheet 2026|EXPLORE 10,000|KAKOCARE|link-converter|cat-grid"
kill %1 2>/dev/null || true
```

Expected: curl HTML contains those markers.

- [ ] **Step 5: Commit**

```bash
git add index.html js/pages.js js/data.js css/style.css
git commit -m "$(cat <<'EOF'
Rewrite homepage to kakobuywithqc-inspired Spreadsheet layout.

EOF
)"
```

---

### Task 5: Content pages + SEO leftovers

**Files:**
- Modify: `about.html`, `privacy.html`, `terms.html`, `guide.html`, `guides.html`, `author.html`, `shop.html`, `llms.txt`, `README.md` if still mentioning QC Link
- Verify: `sitemap*.xml` already domain-replaced in Task 2

**Interfaces:**
- Produces: legal/about copy consistent with independent Spreadsheet directory on kakobuylinkfind.com

- [ ] **Step 1: Sweep remaining QC Link wording outside docs**

```bash
cd "/Users/cusky/Desktop/kakobuy网站/kakobuylinkfind"
rg -n "QC Link|kakobuyqclink" --glob '!docs/**' --glob '!.git/**' -g '!*.webp' || true
```

Fix any remaining hits in HTML/JS/TXT/MD to Spreadsheet / kakobuylinkfind.

- [ ] **Step 2: Confirm coupon + disclaimer appear**

```bash
rg -n "KAKOCARE|not affiliated|kakobuylinkfind\.com" index.html about.html terms.html js/i18n.js
```

Expected: coupon on home; affiliation disclaimer on home/footer/legal.

- [ ] **Step 3: Commit**

```bash
git add -A
git commit -m "$(cat <<'EOF'
Finish content/SEO copy pass for kakobuylinkfind.

EOF
)"
```

---

### Task 6: Final verification (no deploy until asked)

**Files:**
- Test only; optional fix commits if verification fails

- [ ] **Step 1: Domain / affcode / CDN invariants**

```bash
cd "/Users/cusky/Desktop/kakobuy网站/kakobuylinkfind"
test "$(cat CNAME)" = "kakobuylinkfind.com"
rg -n "kakobuy: \"9v88f\"" js/data.js
rg -n "productImgCdn = \"https://cdn.jsdelivr.net/gh/qjy0126/kakobuyqcsheets@main/\"" js/data.js
! rg -n "kakobuyqclink\.com" --glob '!docs/**' --glob '!.git/**' .
rg -n "item2\.kakobuy\.com/item/details" js/data.js
```

Expected: all pass.

- [ ] **Step 2: Spot-check one item page + finds shell**

```bash
rg -n "kakobuylinkfind\.com" finds/index.html shoes/index.html
ITEM=$(find item -name index.html | head -1)
rg -n "kakobuylinkfind\.com|affcode=9v88f" "$ITEM"
```

Expected: new domain in shells; item page has domain + affcode.

- [ ] **Step 3: Stop — do not `wrangler deploy` / `git push` unless user explicitly asks**

Report local path + commit hash and ask before GitHub/Cloudflare publish.

---

## Spec coverage checklist

- Brand/domain/aff/coupon → Tasks 2–4
- Full IA (finds/categories/items/brands/legal) → Task 1 clone + Task 2 replace
- Homepage modules → Task 4
- CDN images / no bulk product binaries → Task 1 exclude `img/products`
- Error handling (placeholder/no-results) → inherited from qclink UI; keep existing handlers
- Deploy config ready, push deferred → Tasks 2 + 6

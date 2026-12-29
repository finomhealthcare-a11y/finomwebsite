# Performance optimization report

**Tool:** Lighthouse 12.6.1 (Chrome `/usr/local/bin/chrome`, headless, `--no-sandbox`)  
**Origin under test:** `http://127.0.0.1:8765/` (local static server of this repo)  
**Not measured:** production `https://finomhealthcare.com`, CrUX, Search Console field CWV.

Scores below are **copied from Lighthouse JSON**. They were not invented. Lab numbers vary between runs; treat them as a snapshot, not a SLA.

No pre-change Lighthouse run was stored for commit `6deaab5`. This report does **not** fabricate a baseline.

## Measured scores (after this change)

| Page | Form factor | Fetch time (UTC) | Perf | A11y | BP | SEO | FCP | LCP | TBT | CLS | SI |
|------|-------------|------------------|------|------|----|-----|-----|-----|-----|-----|-----|
| `/` | mobile (412×823, 1.75x) | 2026-12-28T05:27:08.574Z | **87** | **100** | **100** | **100** | 2.9 s | 3.3 s | 0 ms | 0.018 | 2.9 s |
| `/` | desktop | 2026-12-29T07:50:24.528Z | **99** | **100** | **100** | **100** | 0.8 s | 0.8 s | 0 ms | 0.005 | 0.8 s |
| `/products/hyknerv/` | mobile | 2026-12-29T07:49:59.441Z | **93** | **100** | **100** | **100** | 2.6 s | 2.7 s | 0 ms | 0.007 | 2.6 s |

JSON artifacts used: `/tmp/lh/home-mobile2`, `/tmp/lh/home-desktop-final`, `/tmp/lh/product-mobile-after`.

### How to read this against CWV

“Good” lab/field LCP is typically **≤ 2.5 s**, CLS **≤ 0.1**. In **this lab run**:

- Desktop homepage LCP 0.8 s and all measured CLS values are inside those bands.
- **Mobile homepage LCP 3.3 s and mobile HYKNERV LCP 2.7 s are not “good” LCP.** This pass does **not** claim Core Web Vitals are met on mobile or in the field.

Largest remaining lab hint (homepage): render-blocking Google Fonts CSS (~1.8 s estimated on mobile). `font-display=swap` is already on the fonts URL (`Lighthouse font-display` audit score **1**).

## What changed in code

| Lever | Implementation |
|-------|----------------|
| Hero LCP | Unchanged: `hero-image.webp` + `rel=preload` + `fetchpriority="high"` (SEO commit). CSS background kept (no visual redesign). |
| Product images | JPEG originals kept. WebP at 480 / 800 / 1200 via `scripts/optimize_images.py` (quality 82). `<picture>` + `srcset`/`sizes`. |
| Lab photo | `assets/finom-quality-lab.png` (~2013 KB) kept; WebP ~55 KB at 1000×667 used as `source`. |
| Dimensions | Intrinsic `width`/`height` retained; photo wells `aspect-ratio: 4 / 3` to cut CLS. Measured CLS 0.018 (home mobile) / 0.005 (desktop). |
| Lazy | Below-fold catalogue, related, about, lab: `loading="lazy"` + `decoding="async"`. Product hero: `fetchpriority="high"`. |
| Fonts | `display=swap` already on the Google Fonts CSS URL. |
| JS | `defer` on filter, prefill, analytics, Supabase, enquiry submit. |
| Unused heavy assets | `healthcare-trust.png` and `product-catalogue.jpg` are not referenced in HTML; left in the repo, not converted. `opifin-100.jpg` not published. |

### Example weight (HYKNERV)

| File | Size |
|------|------|
| `hyknerv.jpg` (original, fallback) | 291 KB |
| `hyknerv-480.webp` | 13 KB |
| `hyknerv-800.webp` | 26 KB |
| `hyknerv-1200.webp` | 44 KB |

Pack text on the 800px WebP was checked visually against the JPEG before shipping.

## What we are not claiming

- Field CWV (LCP/INP/CLS in CrUX) — not measured.
- A mobile LCP win to ≤ 2.5 s — lab homepage LCP was 3.3 s.
- Self-hosted fonts or removing Google Fonts — would change loading behaviour; not done in this pass.

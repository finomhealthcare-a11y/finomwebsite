# SEO audit notes — Finom Healthcare (pre-implementation)

Canonical domain required: `https://finomhealthcare.com`. Identity used below is taken from homepage About and Contact copy only.

**Legal name:** Finom Healthcare Private Limited  
**Activity:** Indian pharmaceutical and healthcare company engaged in the **wholesale trading** of pharmaceutical and medical products (not described as a manufacturer).  
**Incorporated:** 17 October 2023 · **CIN:** U46497MH2023PTC412394 · **Status:** Active  
**Office:** Office No. 106, Mangeshi Elite II, Rambaug No. 04, Chikanghar, Kalyan, Thane, Maharashtra – 421301, India  
**Email:** finomhealthcare@gmail.com · **Phone:** 9321297111  
**Catalogue:** 16 published SKUs (keep ROSPIHEX PLUS 2/3). Do not publish RESPINOM or OPIFIN 100.

## Gaps found

| Area | Issue |
|------|--------|
| Canonical / OG / sitemap / JSON-LD | All pointed at `https://finomwebsite.vercel.app` instead of `finomhealthcare.com`. |
| Titles & metas | Homepage and product titles were generic or truncated; product metas were auto-cut with ellipsis and not unique 140–160 characters. |
| robots | `Allow: /` only; sitemap used vercel.app; no Googlebot/Bingbot or AI-crawler documentation. |
| JSON-LD | Product pages used `Product` only and labelled Finom as **manufacturer** (unverified; About is wholesale trading). No homepage Organization/WebSite/WebPage. No BreadcrumbList. |
| Social | Incomplete Open Graph; no Twitter tags; no `robots` index,follow. |
| On-page | H1 was a brand slogan, not B2B India wholesale intent. No FAQ for AI/search answers. |
| Internal links | All 16 `product-card-link` overlays sat in `<head>` (not inside cards), so catalogue cards were not reliably crawlable as product links. |
| Images | Product and lab images lacked `width`/`height`; alts were thin (“medicine pack”). Hero is a CSS background (no `fetchpriority`). |
| Performance | `preconnect` for fonts already present. Enquiry/Supabase scripts were not `defer`. |
| E-E-A-T | CIN and address exist in About/Contact. Footer Privacy/Terms are `#` placeholders. Product medical copy remains **pending approval**. |
| Off-page | Google verification meta exists; Bing/GSC property + sitemap submit still owner actions. |

## Constraints honoured in the fix

- No new frameworks; HTML/CSS/JS only.
- No invented manufacturer, certificates, ratings, or prices (no `Offer` / `AggregateRating`).
- Medical wording stays conservative; pending-review flags kept.
- Enquiry form, Supabase submit, nav, and product filters must keep working.

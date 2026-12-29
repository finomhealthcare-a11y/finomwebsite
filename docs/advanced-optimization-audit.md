# Advanced optimization audit — Finom Healthcare

**Scope:** static marketing site at `/workspace` after SEO commit `6deaab5`.  
**Canonical host:** https://finomhealthcare.com  
**Identity:** Finom Healthcare Private Limited — wholesale trading of pharmaceutical and medical products. Registered office in Kalyan, Thane, Maharashtra. Not described as a manufacturer.

This audit was the starting point for performance, mobile, conversion, catalogue, NAP, a11y, analytics and security work. Implementation notes live in the sibling reports.

## Catalogue (do not regress)

| Rule | Status |
|------|--------|
| 16 published products | Confirmed |
| ROSPIHEX PLUS 2 and PLUS 3 kept | Confirmed |
| RESPINOM not published | Confirmed |
| OPIFIN 100 not published (`assets/medicines/opifin-100.jpg` exists as an unused asset) | Confirmed |
| OPIFIN 50 published | Confirmed |

## What was already in good shape (SEO commit)

- Unique titles and metas for homepage + 16 products; `finomhealthcare.com` canonicals; JSON-LD without Offer/AggregateRating/manufacturer.
- Hero `rel=preload` + `fetchpriority="high"` on `hero-image.webp`.
- Below-fold `loading="lazy"` and explicit `width`/`height` on catalogue images.
- Google Fonts URL already includes `display=swap`.
- Filter, prefill, Supabase and enquiry scripts already `defer`.
- Short B2B FAQ (who / products / contact / location) already on the homepage.
- Enquiry success/error live region and product-query prefill already present.

## Gaps this pass addressed

1. **Performance** — catalogue JPEGs were 198–517 KB at 2048px; `finom-quality-lab.png` was ~2 MB. No WebP/`srcset` on product images. CLS risk from flex photo wells without aspect-ratio. See `docs/performance-optimization-report.md`.
2. **Mobile** — filter chips and hamburger were under a 44px target; no skip link; horizontal overflow not clipped.
3. **Conversion** — product CTA copy was generic (“Enquire About This Product”); submit had no in-flight `submitting` flag (only `disabled` after the handler started); footer omitted phone.
4. **Catalogue UX** — search/filter worked in JS but had no result count, empty state or clear control.
5. **A11y** — no skip link; `:focus-visible` only on product card links; filter radios were `display: none`; muted subtitle on `#F2F8FF` failed 4.5:1. See `docs/accessibility-audit.md`.
6. **Analytics** — `gtag` stub with **no GA4 measurement ID**. No `dataLayer` events. See `docs/analytics-setup-guide.md`.
7. **Security** — no `vercel.json` headers; no `target="_blank"` links on the site (so no missing `noopener` today).
8. **NAP** — address/email/CIN consistent; phone was in JSON-LD, FAQ and contact but **missing from homepage and product footers**.

## Intentionally not done

- No visual redesign; brand blues/greens and product-title packaging colours unchanged except a small subtitle contrast tweak (`#64748B` → `#4B5563` on section subtitles).
- No Supabase schema, RLS, email function or env changes. Enquiry fields remain `name*`, `company`, `email*`, `phone`, `enquiryType*`, `message*` (backend still requires name, email, enquiry_type, message).
- SEO titles, canonicals and JSON-LD not rewritten (they were not broken).
- No mass-published articles. FAQ left as-is.
- Privacy Policy and Terms footer links remain `#` (owner content required).
- Product-page therapeutic copy remains **draft pending medical/regulatory review** (`docs/product-medical-content-sources.md`).

## Content drafts to flag (do not publish as approved)

| Draft | Where | Owner action |
|-------|--------|----------------|
| Product therapeutic/clinical notes | All 16 `products/*/index.html` | Medical/regulatory sign-off |
| Privacy Policy / Terms | Footer `#` links | Real pages before relying on E-E-A-T |
| GA4 measurement ID | `gtag` stub | Add ID per `docs/analytics-setup-guide.md` |

## Remaining owner actions (code cannot finish)

See also `docs/seo-owner-todos.md`.

- Add a real GA4 ID (and optionally Bing UET).
- 301 `*.vercel.app` → `https://finomhealthcare.com`; confirm HTTPS on apex + www.
- Submit sitemap in Google Search Console and Bing Webmaster Tools.
- Publish Privacy and Terms.
- Medical sign-off of product copy.
- Google Business Profile NAP must match Kalyan registered office if used.
- Confirm `vercel.json` security headers are live after deploy.

## Lab vs field

Lighthouse lab scores are recorded in `docs/performance-optimization-report.md`. They are **not** CrUX / Search Console field CWV. Do not treat lab LCP/CLS as “CWV passed”.

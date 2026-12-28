# Owner TODOs — E-E-A-T and search properties

On-page legal name, CIN, address, email and phone are now in HTML and JSON-LD from **existing site copy**. The items below cannot be completed in code without owner action or verified documents.

## Must do (search visibility)

- [ ] Confirm production host serves `https://finomhealthcare.com` (HTTPS, apex + `www` redirect to the canonical host).
- [ ] 301 redirect `finomwebsite.vercel.app` (and any other preview hosts) to `https://finomhealthcare.com` so the old canonical does not compete.
- [ ] Google Search Console: property for `https://finomhealthcare.com`, sitemap `https://finomhealthcare.com/sitemap.xml`, inspect homepage + one product URL.
- [ ] Bing Webmaster Tools: same domain and sitemap.
- [ ] Keep or replace the existing Google site-verification meta if the GSC property changes.

## E-E-A-T / trust

- [ ] Publish real Privacy Policy and Terms pages (footer links are still `#`).
- [ ] Medical / regulatory sign-off of product page copy (see `docs/product-medical-content-sources.md` — still **pending approval**).
- [ ] Named responsible person or medical reviewer **only if** a real name/credential is supplied (do not invent).
- [ ] GSTIN, drug licence numbers, or manufacturing/marketing authorisation **only if** verified documents exist — do not add until then.
- [ ] Google Business Profile (Kalyan NAP matching the registered office) if the company wants local pack.
- [ ] Official LinkedIn or other `sameAs` profiles when URLs are confirmed.

## Optional GEO/AEO

- [ ] `llms.txt` or a public “About this site” note restating wholesale-trading identity for AI crawlers.
- [ ] Analytics (GA4 / Bing UET) — the homepage has an empty `gtag` stub with no measurement ID.
- [ ] Dedicated OG share image (1200×630) if the hero WebP is too small in some scrapers.
- [ ] Monitor GSC for `vercel.app` leftover URLs and request removal after redirects.

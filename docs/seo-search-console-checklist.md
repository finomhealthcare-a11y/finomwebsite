# Google Search Console and Bing Webmaster checklist

Canonical: **https://finomhealthcare.com**  
Sitemap: **https://finomhealthcare.com/sitemap.xml**

## Google Search Console

1. Add a URL-prefix property `https://finomhealthcare.com` (or a Domain property `finomhealthcare.com` with DNS TXT).
2. Verify. A Google site-verification meta is already in `index.html` (`xHT6tfhZAWbNxMvoe8QvH7uk_bbc2-a6UoQmeNXfNG4`). Re-verify if you switch property type.
3. Sitemaps → submit `https://finomhealthcare.com/sitemap.xml`.
4. URL Inspection → homepage `/` → Request indexing.
5. Inspect one product URL, e.g. `https://finomhealthcare.com/products/hyknerv/` → Request indexing.
6. Settings → users: add the business owner.
7. Removals: after the Vercel host 301s, request removal of `finomwebsite.vercel.app` URLs if they still appear.
8. Experience / Core Web Vitals and HTTPS reports: confirm the live domain, not the preview host.
9. Enhancements: Product rich results may **not** appear because pages have no `Offer` or `AggregateRating` (intentional — no prices or ratings). Organization and Breadcrumb are the expected types.
10. Performance: filter queries for brand “Finom Healthcare” and product names after crawl.

## Bing Webmaster Tools

1. Import from GSC or verify `https://finomhealthcare.com`.
2. Submit `https://finomhealthcare.com/sitemap.xml`.
3. Use URL Inspection / Submit URL for `/` and one product page.
4. Confirm robots.txt is fetched (`https://finomhealthcare.com/robots.txt`) and that Googlebot/Bingbot are allowed.

## After go-live (owner)

- Confirm `curl -I https://finomhealthcare.com/` returns 200 and a canonical link to itself.
- Confirm `www` (if used) 301s to the apex canonical.
- Re-run sitemap submit if product URLs change.
- Do not submit RESPINOM or OPIFIN 100 URLs.

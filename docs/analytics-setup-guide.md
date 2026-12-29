# Analytics setup guide

## Current state

The homepage and product pages define:

```html
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  /* GA4 measurement ID is not configured. See docs/analytics-setup-guide.md */
</script>
```

There is **no** `gtag('config', 'G-XXXXXXXX')` and **no** `gtag/js?id=` loader. Events still land on `window.dataLayer` via `assets/js/analytics.js` (`window.finomTrack`).

Until a measurement ID is added, GA4 reports will be empty. Do not invent an ID.

## Owner step: add GA4

1. Create a GA4 property for `https://finomhealthcare.com`.
2. Replace the stub with the official snippet, using the real ID:

```html
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXX');
</script>
```

3. Keep `assets/js/analytics.js` (defer). It already calls `gtag('event', …)` when `gtag` exists.
4. Optional: Google Tag Manager container instead of hardcoded gtag — then map the `dataLayer` event names below.

## Events (no PII)

| `event` | When | Params (never PII) |
|---------|------|--------------------|
| `product_view` | Product page `body[data-product]` | `product_slug` |
| `enquiry_click` | Click on product wholesale CTA or `#contact` / `enquiry=product` links | `product_slug` when known |
| `form_submit` | Enquiry **insert succeeded** | `enquiry_type` only (`product` / `distribution` / `collaboration` / `general`) |
| `tel` | Click `tel:` | none |
| `mailto` | Click `mailto:` | none |
| `search` | Catalogue search, debounced 400 ms | `search_term_length` (not the query string) |
| `filter` | Category radio change | `filter_category` (`all` / `tablets` / `capsules` / `syrup`) |

**Never send** name, email, phone, company or message.

## Security notes (headers and links)

`vercel.json` now sends on all routes:

- `X-Content-Type-Options: nosniff`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `X-Frame-Options: SAMEORIGIN`
- `Permissions-Policy: camera=(), microphone=(), geolocation=()`

A strict Content-Security-Policy was **not** added: Google Fonts, `cdn.jsdelivr.net` (Supabase JS) and a future GA4 host would all need an explicit allowlist. Add CSP only after listing those origins.

`target="_blank"` is not used on the site today. Any future external tab **must** include `rel="noopener noreferrer"`.

No new secrets were added. The enquiry script still uses the existing **publishable** Supabase anon key (browser-safe by design; not a service-role key). Do not put service-role keys or `.env` values in the static site.

Owner should confirm the Vercel project actually applies `vercel.json` on `finomhealthcare.com` after deploy.

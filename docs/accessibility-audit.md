# Accessibility audit

Lighthouse 12.6.1 **accessibility** category after the a11y fixes (same local origin as the performance report):

| Page | Form factor | A11y score |
|------|-------------|------------|
| `/` | mobile | **100** (fetch 2026-12-28T05:27:08.574Z) |
| `/` | desktop | **100** (fetch 2026-12-29T07:50:24.528Z) |
| `/products/hyknerv/` | mobile | **100** (fetch 2026-12-29T07:49:59.441Z) |

Those are lab a11y scores, not a WCAG certification.

## Implemented

| Item | Notes |
|------|--------|
| Skip link | `Skip to main content` → `#main` on homepage and product pages. |
| `:focus-visible` | Global 2px outline on interactive controls (primary blue). |
| Form labels | Every enquiry control still has a visible `<label for>`. Search has `aria-label` + `aria-describedby` result count. |
| Nav | CSS checkbox menu kept. Checkbox is visually hidden (not `display: none` on mobile) and named by the hamburger `<label>` (“Toggle menu”). On `min-width: 992px` both checkbox and hamburger are `display: none` so desktop Lighthouse does not treat a hidden label as a missing one. `<nav id="primary-nav" aria-label="Primary">`. |
| Filter radios | Visually hidden instead of `display: none`; labels remain the tap targets (`min-height: 44px`). `:focus-visible` drawn on the adjacent chip. |
| Contrast | Mission subtitle `#64748B` on `#F2F8FF` was **4.45:1** (Lighthouse). Section subtitles are now `#4B5563`. Brand blues/greens and packaging title colours were not redesigned. |
| Tap targets | Buttons, nav CTA, search, filters, hamburger ≥ 44–48px. Lighthouse `target-size` passed on the mobile homepage run. |
| Images | Product photos keep descriptive `alt`. Logo beside visible “FINOM Healthcare” text uses empty `alt` (decorative) so the link name matches visible text. |
| Reduced motion | Existing `prefers-reduced-motion` rules kept. |

## Known limits (not a redesign)

- Product brand colours on cards (e.g. GINKOFIN pink) are packaging-match titles, not body copy; they were not restyled.
- Privacy/Terms remain `href="#"` placeholders.
- CSS-only mobile nav does not expose `aria-expanded` (that attribute is not valid on a `<label>`). Checked state of the checkbox is the open/closed state.
- Manual screen-reader pass was not recorded in this environment.

## Failures found then fixed (do not reintroduce)

1. `aria-expanded` / `aria-label` on the hamburger `<label>` → `aria-allowed-attr` / `aria-prohibited-attr`.
2. `aria-label="Finom Healthcare Home"` on the logo link that also contains “FINOMHealthcare” → `label-content-name-mismatch`.
3. Subtitle contrast 4.45:1 on the mission band.
4. Desktop: checkbox still in the tree while its label was `display: none`.

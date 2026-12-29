#!/usr/bin/env python3
"""Generate static product pages for Finom Healthcare catalogue."""
from __future__ import annotations

import html
import json
import os
from datetime import date
from urllib.parse import quote

BASE = "https://finomhealthcare.com"
TODAY = date.today().isoformat()
IMG_W = 2048
IMG_H = 1462

PRODUCTS = [
    {
        "slug": "hyknerv",
        "name": "HYKNERV",
        "enquiry_name": "HYKNERV",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Benfotiamine, Methylcobalamin, Alpha Lipoic Acid, L-methylfolate, Chromium Picolinate, Myo-Inositol & Pyridoxine tablets.",
        "title_html": "HYKNERV",
        "summary": "A multicomponent B-vitamin and antioxidant tablet formulation supplied for healthcare professional reference and wholesale enquiry.",
        "therapeutic": "Nutritional / neuropathy support adjunct",
        "usage_note": "Composition as listed on approved packaging. Prescribing and use are at the discretion of a registered medical practitioner.",
        "related": ["ginkofin", "fimckd3", "vitamee-syrup"],
        "seo_title": "HYKNERV Tablets | Finom Healthcare Wholesale India",
        "seo_description": "HYKNERV tablets from Finom Healthcare list benfotiamine, methylcobalamin, ALA, L-methylfolate and related nutrients. B2B wholesale enquiries, India.",
    },
    {
        "slug": "vitamee-syrup",
        "name": "VITAMEE SYRUP",
        "enquiry_name": "VITAMEE SYRUP",
        "category": "Syrup",
        "category_key": "syrup",
        "composition": "Lycopene, multivitamins, multiminerals & antioxidants syrup. Sugar-free formulation.",
        "title_html": "VITAMEE SYRUP",
        "summary": "Sugar-free multivitamin and mineral syrup with lycopene and antioxidants for general wellness support, listed for portfolio and supply enquiries.",
        "therapeutic": "General wellness / nutritional supplement",
        "usage_note": "Suitable for patients requiring a sugar-free liquid supplement where clinically appropriate.",
        "related": ["ginkofin", "hyknerv", "fimckd3"],
        "seo_title": "VITAMEE SYRUP | Finom Healthcare | Wholesale India",
        "seo_description": "VITAMEE is a sugar-free syrup listed by Finom Healthcare with lycopene, multivitamins, multiminerals and antioxidants. Wholesale enquiries from Kalyan, India.",
    },
    {
        "slug": "ginkofin",
        "name": "GINKOFIN",
        "enquiry_name": "GINKOFIN",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Omega-3 fatty acid, Green Tea, Ginseng, Garlic, Ginkgo Biloba, Lycopene, vitamins & minerals.",
        "title_html": "GINKOFIN",
        "summary": "A combination tablet with omega-3 fatty acids, herbal extracts, lycopene, vitamins and minerals for wellness-oriented prescribing contexts.",
        "therapeutic": "General wellness / cardiovascular & cognitive nutrition support",
        "usage_note": "Verify allergens and contraindications against the patient profile and product literature.",
        "related": ["vitamee-syrup", "hyknerv", "fimckd3"],
        "seo_title": "GINKOFIN Tablets | Finom Healthcare Wholesale India",
        "seo_description": "GINKOFIN tablets from Finom Healthcare list omega-3, green tea, ginseng, garlic, ginkgo biloba, lycopene, vitamins and minerals. B2B wholesale enquiries, India.",
    },
    {
        "slug": "aceget-sp",
        "name": "ACEGET-SP",
        "enquiry_name": "ACEGET-SP",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Aceclofenac, Paracetamol & Serratiopeptidase tablets.",
        "title_html": '<span class="pt-part pt-part--main">ACEGET</span><span class="pt-part pt-part--accent">-SP</span>',
        "summary": "Fixed-dose combination of aceclofenac, paracetamol and serratiopeptidase for pain and inflammatory conditions where such therapy is indicated.",
        "therapeutic": "Analgesic / anti-inflammatory",
        "usage_note": "Use with caution in patients with renal, hepatic or gastrointestinal risk factors per standard prescribing guidance.",
        "related": ["panom-d", "montizin", "gabanice-nt"],
        "seo_title": "ACEGET-SP Tablets | Finom Healthcare Wholesale India",
        "seo_description": "ACEGET-SP tablets from Finom Healthcare list aceclofenac, paracetamol and serratiopeptidase. Pack composition only. Wholesale B2B enquiries from India.",
    },
    {
        "slug": "panom-d",
        "name": "PANOM-D",
        "enquiry_name": "PANOM-D",
        "category": "Capsules",
        "category_key": "capsules",
        "composition": "Pantoprazole Sodium (GR) & Domperidone (PR) capsules.",
        "title_html": "PANOM-D",
        "summary": "Gastro-resistant pantoprazole with sustained domperidone release in a single capsule for acid-related disorders with associated dysmotility symptoms where prescribed.",
        "therapeutic": "Gastrointestinal — acid suppression & prokinetic",
        "usage_note": "Domperidone use should follow current regulatory and clinical guidance regarding cardiac risk.",
        "related": ["aceget-sp", "montizin", "fitalo-ls-5"],
        "seo_title": "PANOM-D Capsules | Finom Healthcare Wholesale India",
        "seo_description": "PANOM-D capsules from Finom Healthcare list pantoprazole sodium (GR) and domperidone (PR). Wholesale B2B enquiries from Kalyan, India. HCP reference.",
    },
    {
        "slug": "olanzon-md-2-5",
        "name": "OLANZON MD 2.5",
        "enquiry_name": "OLANZON MD 2.5",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Olanzapine 2.5 mg mouth-dissolving tablets.",
        "title_html": "OLANZON MD 2.5",
        "summary": "Olanzapine 2.5 mg mouth-dissolving tablets for psychiatric prescribing where olanzapine is clinically indicated.",
        "therapeutic": "CNS — antipsychotic",
        "usage_note": "Requires specialist psychiatric supervision. Monitor metabolic and neurological parameters per guidelines.",
        "related": ["olanzon-md-5", "rospihex-plus-2", "opifin-50"],
        "seo_title": "OLANZON MD 2.5 Tablets | Finom Healthcare Wholesale",
        "seo_description": "OLANZON MD 2.5 is olanzapine 2.5 mg mouth-dissolving tablets listed by Finom Healthcare for wholesale enquiry. Healthcare professional reference, India.",
    },
    {
        "slug": "olanzon-md-5",
        "name": "OLANZON MD 5",
        "enquiry_name": "OLANZON MD 5",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Olanzapine 5 mg mouth-dissolving tablets.",
        "title_html": "OLANZON MD 5",
        "summary": "Olanzapine 5 mg mouth-dissolving tablets for psychiatric prescribing where olanzapine is clinically indicated.",
        "therapeutic": "CNS — antipsychotic",
        "usage_note": "Requires specialist psychiatric supervision. Monitor metabolic and neurological parameters per guidelines.",
        "related": ["olanzon-md-2-5", "rospihex-plus-3", "opifin-50"],
        "seo_title": "OLANZON MD 5 Tablets | Finom Healthcare | Wholesale",
        "seo_description": "OLANZON MD 5 is olanzapine 5 mg mouth-dissolving tablets listed by Finom Healthcare for wholesale enquiry. Healthcare professional reference, India.",
    },
    {
        "slug": "fitalo-ls-5",
        "name": "FITALO LS 5",
        "enquiry_name": "FITALO LS 5",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Escitalopram & Clonazepam tablets.",
        "title_html": "FITALO LS 5",
        "summary": "Combination of escitalopram and clonazepam for affective and anxiety disorders where such co-prescribing is clinically justified.",
        "therapeutic": "CNS — antidepressant / anxiolytic",
        "usage_note": "Clonazepam carries dependence risk; limit duration and taper under medical supervision.",
        "related": ["fitalo-plus-5", "fitalo-plus-10", "opifin-50"],
        "seo_title": "FITALO LS 5 | Escitalopram Tablets | Finom | India",
        "seo_description": "FITALO LS 5 tablets from Finom Healthcare list escitalopram and clonazepam. Strength as labelled. Wholesale B2B enquiries for healthcare partners in India.",
    },
    {
        "slug": "gabanice-nt",
        "name": "GABANICE NT",
        "enquiry_name": "GABANICE NT",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Gabapentin & Nortriptyline Hydrochloride tablets.",
        "title_html": '<span class="pt-part pt-part--main">GABANICE</span> <span class="pt-part pt-part--accent">NT</span>',
        "summary": "Gabapentin with nortriptyline for neuropathic pain and related conditions where combination therapy is prescribed.",
        "therapeutic": "CNS — neuropathic pain",
        "usage_note": "Titrate gradually; assess sedation, mood and cardiac risk factors for tricyclic components.",
        "related": ["aceget-sp", "montizin", "fitalo-ls-5"],
        "seo_title": "GABANICE NT Tablets | Finom Healthcare | Wholesale",
        "seo_description": "GABANICE NT tablets from Finom Healthcare list gabapentin and nortriptyline hydrochloride. Wholesale B2B enquiries. Healthcare professional reference, India.",
    },
    {
        "slug": "montizin",
        "name": "MONTIZIN",
        "enquiry_name": "MONTIZIN",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Levocetirizine Hydrochloride & Montelukast Sodium tablets.",
        "title_html": "MONTIZIN",
        "summary": "Levocetirizine and montelukast fixed-dose tablets for allergic rhinitis and related allergic conditions where indicated.",
        "therapeutic": "Respiratory / allergy",
        "usage_note": "Review montelukast neuropsychiatric safety information when initiating or continuing therapy.",
        "related": ["panom-d", "aceget-sp", "gabanice-nt"],
        "seo_title": "MONTIZIN Tablets | Finom Healthcare Wholesale India",
        "seo_description": "MONTIZIN tablets from Finom Healthcare list levocetirizine hydrochloride and montelukast sodium. Wholesale B2B enquiries for healthcare partners in India.",
    },
    {
        "slug": "fitalo-plus-5",
        "name": "FITALO PLUS 5",
        "enquiry_name": "FITALO PLUS 5",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Escitalopram & Clonazepam tablets.",
        "title_html": "FITALO PLUS 5",
        "summary": "Escitalopram and clonazepam combination at the PLUS 5 strength for psychiatric prescribing per approved labeling.",
        "therapeutic": "CNS — antidepressant / anxiolytic",
        "usage_note": "Strength and duration should follow specialist psychiatric guidance.",
        "related": ["fitalo-plus-10", "fitalo-ls-5", "opifin-50"],
        "seo_title": "FITALO PLUS 5 Tablets | Finom Healthcare Wholesale",
        "seo_description": "FITALO PLUS 5 tablets from Finom Healthcare list escitalopram and clonazepam at the PLUS 5 labelled strength. Wholesale B2B enquiries, India. HCP reference.",
    },
    {
        "slug": "fitalo-plus-10",
        "name": "FITALO PLUS 10",
        "enquiry_name": "FITALO PLUS 10",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Escitalopram & Clonazepam tablets.",
        "title_html": "FITALO PLUS 10",
        "summary": "Escitalopram and clonazepam combination at the PLUS 10 strength for psychiatric prescribing per approved labeling.",
        "therapeutic": "CNS — antidepressant / anxiolytic",
        "usage_note": "Strength and duration should follow specialist psychiatric guidance.",
        "related": ["fitalo-plus-5", "fitalo-ls-5", "opifin-50"],
        "seo_title": "FITALO PLUS 10 Tablets | Finom Healthcare Wholesale",
        "seo_description": "FITALO PLUS 10 tablets from Finom Healthcare list escitalopram and clonazepam at the PLUS 10 labelled strength. Wholesale B2B enquiries, India. HCP reference.",
    },
    {
        "slug": "opifin-50",
        "name": "OPIFIN 50",
        "enquiry_name": "OPIFIN 50",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Opipramol Dihydrochloride tablets 50 mg.",
        "title_html": '<span class="pt-part pt-part--main">OPIFIN</span> <span class="pt-part pt-part--accent">50</span>',
        "summary": "Opipramol dihydrochloride 50 mg tablets for anxiety and related psychiatric conditions where opipramol is prescribed.",
        "therapeutic": "CNS — anxiolytic / antidepressant",
        "usage_note": "Prescribe and monitor under appropriate psychiatric or medical supervision.",
        "related": ["fitalo-plus-5", "olanzon-md-5", "fitalo-ls-5"],
        "seo_title": "OPIFIN 50 Tablets | Finom Healthcare Wholesale India",
        "seo_description": "OPIFIN 50 tablets from Finom Healthcare list opipramol dihydrochloride 50 mg. Wholesale B2B enquiries. For healthcare professional reference in India.",
    },
    {
        "slug": "fimckd3",
        "name": "FiMckD₃",
        "enquiry_name": "FiMckD₃",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Calcium Citrate Malate, Methylcobalamin, Zinc Oxide, Magnesium L-Threonate, Vitamin K2-7 & Vitamin D₃ tablets.",
        "title_html": '<span class="pt-f">F</span><span class="pt-i">i</span><span class="pt-m">M</span><span class="pt-c">c</span><span class="pt-k">k</span><span class="pt-d">D</span><span class="pt-sub">₃</span>',
        "summary": "Bone-health oriented tablet with calcium citrate malate, vitamin D₃, vitamin K2-7, methylcobalamin, zinc and magnesium for nutritional support where indicated.",
        "therapeutic": "Bone health / mineral & vitamin supplement",
        "usage_note": "Assess calcium and vitamin D status and renal function before long-term use.",
        "related": ["hyknerv", "vitamee-syrup", "ginkofin"],
        "seo_title": "FiMckD₃ Tablets | Finom Healthcare Wholesale India",
        "seo_description": "FiMckD3 tablets from Finom Healthcare list calcium citrate malate, methylcobalamin, zinc, magnesium, vitamin K2-7 and vitamin D3. B2B wholesale, India.",
    },
    {
        "slug": "rospihex-plus-2",
        "name": "ROSPIHEX PLUS 2",
        "enquiry_name": "ROSPIHEX PLUS 2",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Risperidone & Trihexyphenidyl HCl mouth dissolving tablets.",
        "title_html": "ROSPIHEX PLUS 2",
        "summary": "Risperidone with trihexyphenidyl in a mouth-dissolving tablet (PLUS 2) for psychiatric conditions where this combination is prescribed.",
        "therapeutic": "CNS — antipsychotic with anticholinergic adjunct",
        "usage_note": "Specialist psychiatric prescribing required; monitor for extrapyramidal and anticholinergic effects.",
        "related": ["rospihex-plus-3", "olanzon-md-2-5", "olanzon-md-5"],
        "seo_title": "ROSPIHEX PLUS 2 | Finom Healthcare Wholesale India",
        "seo_description": "ROSPIHEX PLUS 2 tablets from Finom Healthcare list risperidone and trihexyphenidyl HCl at the PLUS 2 strength. Wholesale B2B, India. HCP reference.",
    },
    {
        "slug": "rospihex-plus-3",
        "name": "ROSPIHEX PLUS 3",
        "enquiry_name": "ROSPIHEX PLUS 3",
        "category": "Tablets",
        "category_key": "tablets",
        "composition": "Risperidone & Trihexyphenidyl HCl mouth dissolving tablets.",
        "title_html": "ROSPIHEX PLUS 3",
        "summary": "Risperidone with trihexyphenidyl in a mouth-dissolving tablet (PLUS 3) for psychiatric conditions where this combination is prescribed.",
        "therapeutic": "CNS — antipsychotic with anticholinergic adjunct",
        "usage_note": "Specialist psychiatric prescribing required; monitor for extrapyramidal and anticholinergic effects.",
        "related": ["rospihex-plus-2", "olanzon-md-5", "olanzon-md-2-5"],
        "seo_title": "ROSPIHEX PLUS 3 | Finom Healthcare Wholesale India",
        "seo_description": "ROSPIHEX PLUS 3 tablets from Finom Healthcare list risperidone and trihexyphenidyl HCl at the PLUS 3 strength. Wholesale B2B, India. HCP reference.",
    },
]

by_slug = {p["slug"]: p for p in PRODUCTS}

TEMPLATE = """<!DOCTYPE html>
<html lang="en-IN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="robots" content="index, follow">
    <title>{meta_title}</title>
    <meta name="description" content="{meta_description}">
    <link rel="canonical" href="{canonical}">
    <meta property="og:title" content="{og_title}">
    <meta property="og:description" content="{meta_description}">
    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{og_image}">
    <meta property="og:image:alt" content="{og_image_alt}">
    <meta property="og:site_name" content="Finom Healthcare">
    <meta property="og:locale" content="en_IN">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{og_title}">
    <meta name="twitter:description" content="{meta_description}">
    <meta name="twitter:image" content="{og_image}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet">
    <link rel="icon" type="image/jpeg" href="../../logo.jpg">
    <link rel="stylesheet" href="../../assets/css/product-page.css">
    <script type="application/ld+json">
{json_ld}
    </script>
    <script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
</head>
<body data-product="{slug}">
    <a class="skip-link" href="#main">Skip to main content</a>
    <header id="header" class="site-header">
        <div class="container header-container">
            <a href="../../index.html#home" class="brand-logo">
                <img src="../../logo.jpg" alt="" class="company-logo" width="65" height="65">
                <span class="brand-text">FINOM<span class="light-text">Healthcare</span></span>
            </a>
            <input type="checkbox" id="nav-toggle" class="nav-toggle">
            <label for="nav-toggle" class="mobile-toggle">
                <span class="hamburger" aria-hidden="true"></span>
                <span class="visually-hidden">Toggle menu</span>
            </label>
            <nav id="primary-nav" class="main-nav" aria-label="Primary">
                <ul class="nav-list">
                    <li><a href="../../index.html#home" class="nav-link">Home</a></li>
                    <li><a href="../../index.html#about" class="nav-link">About Us</a></li>
                    <li><a href="../../index.html#products" class="nav-link">Our Products</a></li>
                    <li><a href="../../index.html#expertise" class="nav-link">Our Expertise</a></li>
                    <li><a href="../../index.html#mission" class="nav-link">Vision, Mission &amp; Values</a></li>
                    <li><a href="../../index.html#contact" class="nav-link btn-primary nav-cta">Contact Us</a></li>
                </ul>
            </nav>
        </div>
    </header>

    <main id="main" class="product-main">
        <div class="container">
            <nav class="breadcrumb" aria-label="Breadcrumb">
                <a href="../../index.html#home">Home</a>
                <span class="breadcrumb-sep" aria-hidden="true">/</span>
                <a href="../../index.html#products">Our Products</a>
                <span class="breadcrumb-sep" aria-hidden="true">/</span>
                <span aria-current="page">{name}</span>
            </nav>

            <div class="product-hero">
                <div class="product-image-panel">
                    <picture>
                        <source type="image/webp" srcset="../../assets/medicines/{slug}-480.webp 480w, ../../assets/medicines/{slug}-800.webp 800w, ../../assets/medicines/{slug}-1200.webp 1200w" sizes="(min-width: 768px) 40vw, 90vw">
                        <img src="../../assets/medicines/{slug}.jpg" alt="{image_alt}" width="{img_w}" height="{img_h}" sizes="(min-width: 768px) 40vw, 90vw" fetchpriority="high" decoding="async">
                    </picture>
                </div>
                <div class="product-info-panel">
                    <span class="product-category-badge">{category}</span>
                    <h1 class="product-page-title">{title_html}</h1>
                    <p class="product-composition-lead">{composition_esc}</p>
                    <p class="product-summary">{summary_esc}</p>
                    <dl class="product-meta-list">
                        <dt>Therapeutic category</dt>
                        <dd>{therapeutic_esc}</dd>
                        <dt>Clinical note</dt>
                        <dd>{usage_esc}</dd>
                        <dt>Composition</dt>
                        <dd>{composition_esc}</dd>
                    </dl>
                    <div class="product-actions">
                        <a class="btn btn-primary product-enquiry-cta" href="{enquiry_href}" data-track-enquiry="true" data-product-slug="{slug}">Request B2B Wholesale Enquiry</a>
                        <a class="btn btn-outline" href="../../index.html#products">Back to Catalogue</a>
                    </div>
                    <p class="product-cta-note">For authorised distributors, chemists and healthcare professionals in India.</p>
                </div>
            </div>

            <p class="product-disclaimer">
                <em>Product information is provided for general reference and is intended for healthcare professionals and authorized business stakeholders. Product compositions and regulatory information should be verified against approved product documentation. Medicines should be used only under appropriate medical guidance. This content is pending formal medical and regulatory review.</em>
            </p>

            <section class="related-section" aria-labelledby="related-heading">
                <h2 id="related-heading">Related Products</h2>
                <div class="related-grid">
{related_html}
                </div>
            </section>
        </div>
    </main>

    <footer class="site-footer">
        <div class="container footer-grid">
            <div class="footer-brand">
                <a href="../../index.html#home" class="brand-logo footer-logo">
                    <img src="../../logo.jpg" alt="" class="company-logo" width="65" height="65">
                    <span class="light-text" style="color:#cbd5e1;">Finom Healthcare</span>
                </a>
                <p class="footer-desc">Dedicated to strengthening healthcare accessibility through pharmaceutical solutions, responsible business practices and trusted partnerships.</p>
            </div>
            <div class="footer-links">
                <h4>Quick Links</h4>
                <ul>
                    <li><a href="../../index.html#home">Home</a></li>
                    <li><a href="../../index.html#about">About Us</a></li>
                    <li><a href="../../index.html#products">Our Products</a></li>
                    <li><a href="../../index.html#expertise">Our Expertise</a></li>
                    <li><a href="../../index.html#mission">Vision, Mission & Values</a></li>
                    <li><a href="../../index.html#contact">Contact Us</a></li>
                </ul>
            </div>
            <div class="footer-contact">
                <h4>Contact</h4>
                <p>Office No. 106, Mangeshi Elite II,<br> Rambaug No. 04, Chikanghar,<br> Kalyan, Thane, Maharashtra – 421301, India.</p>
                <p style="margin-top: 1rem;"><strong>CIN:</strong> U46497MH2023PTC412394</p>
                <p style="margin-top: 0.5rem;"><strong>Email:</strong> <a href="mailto:finomhealthcare@gmail.com">finomhealthcare@gmail.com</a></p>
                <p style="margin-top: 0.5rem;"><strong>Phone:</strong> <a href="tel:+919321297111">9321297111</a></p>
            </div>
        </div>
        <div class="container footer-bottom">
            <p>&copy; 2023 Finom Healthcare Private Limited. All rights reserved.</p>
            <div class="footer-legal">
                <a href="#">Privacy Policy</a>
                <a href="#">Terms &amp; Conditions</a>
            </div>
        </div>
        <div class="container footer-disclaimer">
            <p>Product information is provided for general reference and is intended for healthcare professionals and authorized business stakeholders. Product compositions and regulatory information should be verified against approved product documentation. Medicines should be used only under appropriate medical guidance.</p>
        </div>
    </footer>
<script src="../../assets/js/analytics.js" defer></script>
</body>
</html>
"""


def related_block(slug: str) -> str:
    p = by_slug[slug]
    comp_short = p["composition"]
    if len(comp_short) > 72:
        comp_short = comp_short[:69] + "…"
    alt = html.escape(f"{p['name']} pack from Finom Healthcare")
    return f"""                    <article class="related-card">
                        <a class="related-card-link" href="../{slug}/" aria-label="View {html.escape(p['name'])}"></a>
                        <div class="related-thumb">
                            <picture>
                                <source type="image/webp" srcset="../../assets/medicines/{slug}-480.webp 480w, ../../assets/medicines/{slug}-800.webp 800w" sizes="(min-width: 600px) 30vw, 80vw">
                                <img src="../../assets/medicines/{slug}.jpg" alt="{alt}" loading="lazy" decoding="async" width="{IMG_W}" height="{IMG_H}" sizes="(min-width: 600px) 30vw, 80vw">
                            </picture>
                        </div>
                        <h3>{html.escape(p['name'])}</h3>
                        <p>{html.escape(comp_short)}</p>
                    </article>"""


def assert_seo_length(label: str, value: str, low: int, high: int) -> None:
    n = len(value)
    if not low <= n <= high:
        raise SystemExit(f"{label}: {n} chars (need {low}-{high}): {value!r}")


def write_sitemap(root: str) -> None:
    urls = [
        (f"{BASE}/", "1.0"),
        *[(f"{BASE}/products/{p['slug']}/", "0.8") for p in PRODUCTS],
    ]
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, priority in urls:
        lines.append("  <url>")
        lines.append(f"    <loc>{loc}</loc>")
        lines.append(f"    <lastmod>{TODAY}</lastmod>")
        lines.append("    <changefreq>monthly</changefreq>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    lines.append("")
    path = os.path.join(root, "sitemap.xml")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("Wrote sitemap.xml")


def main() -> None:
    if "vercel.app" in BASE:
        raise SystemExit("BASE must be https://finomhealthcare.com")

    titles = [p["seo_title"] for p in PRODUCTS]
    descs = [p["seo_description"] for p in PRODUCTS]
    if len(set(titles)) != len(titles):
        raise SystemExit("Duplicate seo_title values")
    if len(set(descs)) != len(descs):
        raise SystemExit("Duplicate seo_description values")

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for p in PRODUCTS:
        slug = p["slug"]
        canonical = f"{BASE}/products/{slug}/"
        og_image = f"{BASE}/assets/medicines/{slug}.jpg"
        meta_title = p["seo_title"]
        meta_desc = p["seo_description"]
        assert_seo_length(f"{slug} title", meta_title, 50, 60)
        assert_seo_length(f"{slug} description", meta_desc, 140, 160)

        enquiry_href = (
            f"../../index.html?enquiry=product&product={quote(p['enquiry_name'])}#contact"
        )

        webpage_id = f"{canonical}#webpage"
        product_id = f"{canonical}#product"
        breadcrumb_id = f"{canonical}#breadcrumb"

        json_ld = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebPage",
                    "@id": webpage_id,
                    "url": canonical,
                    "name": meta_title,
                    "description": meta_desc,
                    "inLanguage": "en-IN",
                    "isPartOf": {"@id": f"{BASE}/#website"},
                    "about": {"@id": product_id},
                    "breadcrumb": {"@id": breadcrumb_id},
                },
                {
                    "@type": "Product",
                    "@id": product_id,
                    "name": p["name"],
                    "description": p["summary"],
                    "image": og_image,
                    "url": canonical,
                    "category": p["category"],
                    "brand": {"@type": "Brand", "name": "Finom Healthcare"},
                    "additionalProperty": {
                        "@type": "PropertyValue",
                        "name": "Composition",
                        "value": p["composition"],
                    },
                },
                {
                    "@type": "BreadcrumbList",
                    "@id": breadcrumb_id,
                    "itemListElement": [
                        {
                            "@type": "ListItem",
                            "position": 1,
                            "name": "Home",
                            "item": f"{BASE}/",
                        },
                        {
                            "@type": "ListItem",
                            "position": 2,
                            "name": "Our Products",
                            "item": f"{BASE}/#products",
                        },
                        {
                            "@type": "ListItem",
                            "position": 3,
                            "name": p["name"],
                            "item": canonical,
                        },
                    ],
                },
            ],
        }

        related_html = "\n".join(related_block(rs) for rs in p["related"])
        image_alt = f"{p['name']} {p['category'].lower()} pack from Finom Healthcare"

        out_dir = os.path.join(root, "products", slug)
        os.makedirs(out_dir, exist_ok=True)
        page = TEMPLATE.format(
            slug=slug,
            name=html.escape(p["name"]),
            meta_title=html.escape(meta_title),
            meta_description=html.escape(meta_desc),
            canonical=canonical,
            og_title=html.escape(meta_title),
            og_image=og_image,
            og_image_alt=html.escape(image_alt),
            title_html=p["title_html"],
            category=html.escape(p["category"]),
            composition_esc=html.escape(p["composition"]),
            summary_esc=html.escape(p["summary"]),
            therapeutic_esc=html.escape(p["therapeutic"]),
            usage_esc=html.escape(p["usage_note"]),
            enquiry_href=enquiry_href,
            related_html=related_html,
            json_ld=json.dumps(json_ld, indent=4, ensure_ascii=False),
            image_alt=html.escape(image_alt),
            img_w=IMG_W,
            img_h=IMG_H,
        )
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(page)
        print("Wrote", slug, f"title={len(meta_title)}", f"desc={len(meta_desc)}")

    write_sitemap(root)


if __name__ == "__main__":
    main()

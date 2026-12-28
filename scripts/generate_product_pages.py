#!/usr/bin/env python3
"""Generate static product pages for Finom Healthcare catalogue."""
from __future__ import annotations

import html
import json
import os
from urllib.parse import quote

BASE = "https://finomwebsite.vercel.app"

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
    },
]

by_slug = {p["slug"]: p for p in PRODUCTS}

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{meta_title}</title>
    <meta name="description" content="{meta_description}">
    <link rel="canonical" href="{canonical}">
    <meta property="og:title" content="{og_title}">
    <meta property="og:description" content="{meta_description}">
    <meta property="og:type" content="product">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{og_image}">
    <meta property="og:site_name" content="Finom Healthcare">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet">
    <link rel="icon" type="image/jpeg" href="../../logo.jpg">
    <link rel="stylesheet" href="../../assets/css/product-page.css">
    <script type="application/ld+json">
{json_ld}
    </script>
</head>
<body data-product="{slug}">
    <header id="header" class="site-header">
        <div class="container header-container">
            <a href="../../index.html#home" class="brand-logo" aria-label="Finom Healthcare Home">
                <img src="../../logo.jpg" alt="Finom Healthcare Logo" class="company-logo" width="65" height="65">
                <span class="brand-text">FINOM<span class="light-text">Healthcare</span></span>
            </a>
            <input type="checkbox" id="nav-toggle" class="nav-toggle" aria-hidden="true">
            <label for="nav-toggle" class="mobile-toggle" aria-label="Toggle Menu">
                <span class="hamburger"></span>
            </label>
            <nav class="main-nav" aria-label="Main Navigation">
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

    <main class="product-main">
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
                    <img src="../../assets/medicines/{slug}.jpg" alt="{name} medicine pack" width="480" height="480">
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
                        <a class="btn btn-primary" href="{enquiry_href}">Enquire About This Product</a>
                        <a class="btn btn-outline" href="../../index.html#products">Back to Catalogue</a>
                    </div>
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
                    <img src="../../logo.jpg" alt="Finom Healthcare Logo" class="company-logo" width="65" height="65">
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
                <p style="margin-top: 1rem;"><strong>Email:</strong> finomhealthcare@gmail.com</p>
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
</body>
</html>
"""


def related_block(slug: str) -> str:
    p = by_slug[slug]
    comp_short = p["composition"]
    if len(comp_short) > 72:
        comp_short = comp_short[:69] + "…"
    return f"""                    <article class="related-card">
                        <a class="related-card-link" href="../{slug}/" aria-label="View {html.escape(p['name'])}"></a>
                        <div class="related-thumb"><img src="../../assets/medicines/{slug}.jpg" alt="" loading="lazy"></div>
                        <h3>{html.escape(p['name'])}</h3>
                        <p>{html.escape(comp_short)}</p>
                    </article>"""


def main() -> None:
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for p in PRODUCTS:
        slug = p["slug"]
        canonical = f"{BASE}/products/{slug}/"
        og_image = f"{BASE}/assets/medicines/{slug}.jpg"
        meta_title = f"{p['name']} | Finom Healthcare Pvt Ltd"
        meta_desc = f"{p['composition']} — {p['summary'][:120].rstrip()}…"
        if len(meta_desc) > 158:
            meta_desc = meta_desc[:155] + "…"

        enquiry_href = (
            f"../../index.html?enquiry=product&product={quote(p['enquiry_name'])}#contact"
        )

        json_ld = {
            "@context": "https://schema.org",
            "@type": "Product",
            "name": p["name"],
            "description": p["summary"],
            "image": og_image,
            "url": canonical,
            "category": p["category"],
            "brand": {"@type": "Brand", "name": "Finom Healthcare"},
            "manufacturer": {
                "@type": "Organization",
                "name": "Finom Healthcare Private Limited",
                "url": BASE + "/",
            },
        }

        related_html = "\n".join(related_block(rs) for rs in p["related"])

        out_dir = os.path.join(root, "products", slug)
        os.makedirs(out_dir, exist_ok=True)
        page = TEMPLATE.format(
            slug=slug,
            name=html.escape(p["name"]),
            meta_title=html.escape(meta_title),
            meta_description=html.escape(meta_desc),
            canonical=canonical,
            og_title=html.escape(f"{p['name']} | Finom Healthcare"),
            og_image=og_image,
            meta_description_attr=html.escape(meta_desc),
            title_html=p["title_html"],
            category=html.escape(p["category"]),
            composition_esc=html.escape(p["composition"]),
            summary_esc=html.escape(p["summary"]),
            therapeutic_esc=html.escape(p["therapeutic"]),
            usage_esc=html.escape(p["usage_note"]),
            enquiry_href=enquiry_href,
            related_html=related_html,
            json_ld=json.dumps(json_ld, indent=4),
        )
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(page)
        print("Wrote", slug)


if __name__ == "__main__":
    main()
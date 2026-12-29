# Conversion optimization report

B2B wholesale enquiry is the primary conversion. Retail checkout was not added.

## Product-page CTA

| Before | After |
|--------|--------|
| “Enquire About This Product” | **“Request B2B Wholesale Enquiry”** |
| Same visual weight as outline “Back to Catalogue” | Primary button larger (`min-height` 48px+, shadow), full width on small screens |
| No audience line | “For authorised distributors, chemists and healthcare professionals in India.” |

Prefill is unchanged: CTA still goes to  
`index.html?enquiry=product&product={NAME}#contact`  
and `assets/js/enquiry-prefill.js` still sets enquiry type `product` and message `I would like to enquire about {NAME}.`

Homepage submit label is now **“Send Wholesale Enquiry”**. Required fields were not removed.

## Form fields (backend contract)

`website_enquiries` still needs `name`, `email`, `enquiry_type`, `message` (phone and company optional). The form still requires:

- Full Name *
- Email Address *
- Enquiry Type *
- Message *

Company and mobile remain optional. Autocomplete attributes (`name`, `organization`, `email`, `tel`) were added; `maxlength` matches the insert policy (name 120, email 254, message 5000).

## Duplicate-submit guard

`assets/js/enquiry-submit.js`:

- `submitting` boolean returns immediately on a second submit.
- Submit button `disabled` + `aria-busy` while the request is in flight.
- Success and error copy unchanged (live region `role="status"`).
- If the Supabase client is missing, the form no longer posts to `#`; it shows the existing error string.

`form_submit` is pushed to `dataLayer` **only after a successful insert**, with `enquiry_type` only (no name, email, phone or message).

## NAP on the conversion path

Phone `9321297111` / `tel:+919321297111` is now in homepage footer and product footers as well as contact, FAQ and JSON-LD, so a partner who skips the form still sees one Kalyan identity.

## Not in scope

- Reducing required fields
- Adding prices, stock or a cart
- Changing the Supabase table, email function or secrets

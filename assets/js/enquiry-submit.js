(function () {
  const form = document.getElementById('enquiryForm');
  if (!form) return;

  const submitButton = form.querySelector('button[type="submit"]');
  const status = document.createElement('p');
  status.id = 'enquiryStatus';
  status.setAttribute('role', 'status');
  status.setAttribute('aria-live', 'polite');
  status.className = 'enquiry-status';
  form.appendChild(status);

  if (!window.supabase) {
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      status.textContent = 'We could not submit your enquiry right now. Please try again or contact us directly.';
      status.style.color = '#b42318';
    });
    return;
  }

  const SUPABASE_URL = 'https://rtcdmctwoiajkzyrdcit.supabase.co';
  const SUPABASE_ANON_KEY = 'sb_publishable_nduSiGMeUnmvmZkeH8gqsQ_jfwh_NHF';
  const client = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);
  let submitting = false;

  form.addEventListener('submit', async function (event) {
    event.preventDefault();
    if (submitting) return;
    if (!form.reportValidity()) return;

    const values = new FormData(form);
    const payload = {
      name: String(values.get('name') || '').trim(),
      company: String(values.get('company') || '').trim() || null,
      email: String(values.get('email') || '').trim(),
      phone: String(values.get('phone') || '').trim() || null,
      enquiry_type: String(values.get('enquiryType') || '').trim(),
      message: String(values.get('message') || '').trim()
    };

    submitting = true;
    if (submitButton) {
      submitButton.disabled = true;
      submitButton.setAttribute('aria-busy', 'true');
    }
    const originalLabel = submitButton ? submitButton.textContent : '';
    if (submitButton) submitButton.textContent = 'Submitting...';
    status.textContent = '';
    status.style.color = '#123B70';

    try {
      const { error } = await client.from('website_enquiries').insert([payload]);
      if (error) throw error;
      status.textContent = 'Thank you. Your enquiry has been submitted successfully.';
      status.style.color = '#16803c';
      form.reset();
      if (typeof window.finomTrack === 'function') {
        window.finomTrack('form_submit', { enquiry_type: payload.enquiry_type });
      }
    } catch (error) {
      console.error('Finom enquiry submission failed:', error);
      status.textContent = 'We could not submit your enquiry right now. Please try again or contact us directly.';
      status.style.color = '#b42318';
    } finally {
      submitting = false;
      if (submitButton) {
        submitButton.disabled = false;
        submitButton.removeAttribute('aria-busy');
        submitButton.textContent = originalLabel;
      }
    }
  });
})();

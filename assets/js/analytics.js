(function () {
  window.dataLayer = window.dataLayer || [];

  function track(eventName, params) {
    if (!eventName) return;
    var payload = { event: eventName };
    if (params && typeof params === 'object') {
      Object.keys(params).forEach(function (key) {
        var value = params[key];
        if (value === undefined || value === null || value === '') return;
        payload[key] = value;
      });
    }
    window.dataLayer.push(payload);
    if (typeof window.gtag === 'function') {
      window.gtag('event', eventName, params || {});
    }
  }

  window.finomTrack = track;

  var productSlug = document.body && document.body.getAttribute('data-product');
  if (productSlug) {
    track('product_view', { product_slug: productSlug });
  }

  document.addEventListener('click', function (event) {
    var el = event.target && event.target.closest ? event.target.closest('a, button') : null;
    if (!el) return;

    if (el.matches('a[href*="#contact"], a[href*="enquiry=product"]') || el.hasAttribute('data-track-enquiry')) {
      var slug = el.getAttribute('data-product-slug') || productSlug || '';
      track('enquiry_click', slug ? { product_slug: slug } : {});
    }

    var href = el.getAttribute('href') || '';
    if (href.indexOf('tel:') === 0) {
      track('tel');
    } else if (href.indexOf('mailto:') === 0) {
      track('mailto');
    }
  });

  var search = document.getElementById('productSearch');
  var searchTimer;
  if (search) {
    search.addEventListener('input', function () {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(function () {
        var term = (search.value || '').trim();
        if (!term) return;
        track('search', { search_term_length: term.length });
      }, 400);
    });
  }

  var filters = document.querySelectorAll('input[name="productFilter"]');
  filters.forEach(function (filter) {
    filter.addEventListener('change', function () {
      var id = filter.id || '';
      var category = id === 'filter-all' ? 'all' : id.replace('filter-', '');
      track('filter', { filter_category: category });
    });
  });
})();

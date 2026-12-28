(function () {
  var params = new URLSearchParams(window.location.search);
  var enquiry = params.get('enquiry');
  var product = params.get('product');

  if (enquiry === 'product') {
    var typeSelect = document.getElementById('enquiryType');
    if (typeSelect) {
      typeSelect.value = 'product';
    }
  }

  if (product) {
    var decoded = decodeURIComponent(product.replace(/\+/g, ' ')).trim();
    var message = document.getElementById('message');
    if (message && decoded && !message.value.trim()) {
      message.value = 'I would like to enquire about ' + decoded + '.';
    }
  }

  if (window.location.hash === '#contact' && (enquiry || product)) {
    var contact = document.getElementById('contact');
    if (contact) {
      requestAnimationFrame(function () {
        contact.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    }
  }
})();
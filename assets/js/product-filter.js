(function () {
  const search = document.getElementById('productSearch');
  const cards = Array.from(document.querySelectorAll('#productGrid .product-card'));
  const filters = Array.from(document.querySelectorAll('input[name="productFilter"]'));
  function applyFilters() {
    const term = (search?.value || '').trim().toLowerCase();
    const selected = filters.find(f => f.checked)?.id || 'filter-all';
    const category = selected === 'filter-all' ? '' : selected.replace('filter-', '');
    cards.forEach(card => {
      const matchesText = !term || (card.dataset.name || '').toLowerCase().includes(term);
      const matchesCategory = !category || card.dataset.category === category;
      card.style.display = matchesText && matchesCategory ? 'flex' : 'none';
    });
  }
  search?.addEventListener('input', applyFilters);
  filters.forEach(filter => filter.addEventListener('change', applyFilters));
  applyFilters();
})();

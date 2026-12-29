(function () {
  const search = document.getElementById('productSearch');
  const cards = Array.from(document.querySelectorAll('#productGrid .product-card'));
  const filters = Array.from(document.querySelectorAll('input[name="productFilter"]'));
  const empty = document.getElementById('productEmpty');
  const count = document.getElementById('productResultCount');
  const clearBtn = document.getElementById('productSearchClear');

  function applyFilters() {
    const term = (search?.value || '').trim().toLowerCase();
    const selected = filters.find(f => f.checked)?.id || 'filter-all';
    const category = selected === 'filter-all' ? '' : selected.replace('filter-', '');
    let visible = 0;
    cards.forEach(card => {
      const matchesText = !term || (card.dataset.name || '').toLowerCase().includes(term);
      const matchesCategory = !category || card.dataset.category === category;
      const show = matchesText && matchesCategory;
      card.style.display = show ? 'flex' : 'none';
      if (show) visible += 1;
    });
    if (empty) {
      empty.hidden = visible !== 0;
    }
    if (count) {
      const total = cards.length;
      if (!term && !category) {
        count.textContent = total + ' products';
      } else {
        count.textContent = visible === 1 ? '1 product' : visible + ' products';
      }
    }
    if (clearBtn) {
      clearBtn.hidden = !term;
    }
  }

  search?.addEventListener('input', applyFilters);
  filters.forEach(filter => filter.addEventListener('change', applyFilters));
  clearBtn?.addEventListener('click', function () {
    if (!search) return;
    search.value = '';
    search.focus();
    applyFilters();
  });
  applyFilters();
})();

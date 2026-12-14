window.addEventListener('DOMContentLoaded', function () {
  var el = document.getElementById('pagefind-search');
  if (!el || typeof window.PagefindUI !== 'function') return;
  new window.PagefindUI({
    element: '#pagefind-search',
    showSubResults: true,
    showImages: false,
    excerptLength: 28,
    resetStyles: false,
  });
});

// Mobile menu
document.addEventListener('click', function (e) {
  var t = e.target.closest('.menu-toggle');
  if (t) {
    var h = t.closest('.site-header');
    var open = h.classList.toggle('open');
    t.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
});

// Quote form: builds a WhatsApp message, no server needed
var form = document.getElementById('quote-form');
if (form) {
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(form);
    var lines = [
      'Dry ice quote request',
      'Name: ' + (d.get('name') || ''),
      'Company: ' + (d.get('company') || ''),
      'Industry: ' + (d.get('industry') || ''),
      'Quantity (kg): ' + (d.get('qty') || ''),
      'Needed by: ' + (d.get('date') || ''),
      'Delivery area: ' + (d.get('area') || '')
    ];
    window.open('https://wa.me/6737226858?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
  });
}

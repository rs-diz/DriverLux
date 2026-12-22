const disclosures = Array.from(document.querySelectorAll('.language, .mobile-nav'));

document.addEventListener('click', (event) => {
  for (const disclosure of disclosures) {
    if (!disclosure.contains(event.target)) disclosure.open = false;
  }
});

document.addEventListener('keydown', (event) => {
  if (event.key !== 'Escape') return;
  const openMenu = disclosures.find((disclosure) => disclosure.open);
  if (!openMenu) return;
  openMenu.open = false;
  openMenu.querySelector('summary').focus();
});

for (const link of document.querySelectorAll('[data-language]')) {
  link.addEventListener('click', () => {
    link.hash = window.location.hash;
  });
}

const form = document.querySelector('.booking-form');
form.hidden = false;
form.addEventListener('submit', (event) => {
  event.preventDefault();
  const fields = new FormData(form);
  const name = fields.get('customer-name').trim();
  const phone = fields.get('customer-phone').trim();
  const receipt = document.querySelector('.receipt');
  receipt.querySelector('.receipt-data').textContent = [name, phone].filter(Boolean).join(' · ');
  receipt.hidden = false;
});

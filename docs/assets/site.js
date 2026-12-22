const disclosures = Array.from(document.querySelectorAll('.language, .mobile-nav'));

const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
const motionVideos = document.querySelectorAll('[data-motion]');
const motionObserver = new IntersectionObserver((entries) => {
  for (const { target, intersectionRatio } of entries) {
    if (intersectionRatio < 0.4 || motionPreference.matches) {
      target.pause();
      continue;
    }
    if (target.ended) target.currentTime = 0;
    if (!target.hasAttribute('src')) target.src = target.dataset.motion;
    target.play().catch(() => {});
  }
}, { threshold: 0.4 });

function updateMotion() {
  motionObserver.disconnect();
  for (const video of motionVideos) {
    if (motionPreference.matches) video.pause();
    else motionObserver.observe(video);
  }
}

motionPreference.addEventListener('change', updateMotion);
updateMotion();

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

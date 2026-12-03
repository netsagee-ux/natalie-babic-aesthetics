'use strict';

const one = (selector, root = document) => root.querySelector(selector);
const all = (selector, root = document) => [...root.querySelectorAll(selector)];
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
const header = one('.header');
function syncHeader() {
  header.classList.toggle('scrolled', window.scrollY > 30);
}
syncHeader();
window.addEventListener('scroll', syncHeader, { passive: true });

const menu = one('#site-menu');
const menuButton = one('.menu-button');
menuButton.addEventListener('click', () => {
  menu.showModal();
  menuButton.setAttribute('aria-expanded', 'true');
  one('[data-close]', menu).focus();
});
menu.addEventListener('close', () => menuButton.setAttribute('aria-expanded', 'false'));
for (const dialog of all('dialog')) {
  one('[data-close]', dialog).addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const bounds = dialog.getBoundingClientRect();
    if (event.clientX < bounds.left || event.clientX > bounds.right ||
        event.clientY < bounds.top || event.clientY > bounds.bottom) dialog.close();
  });
}

const hero = one('.hero');
if (hero) {
  const slides = all('.hero-frame', hero);
  let selected = 0;
  let visible = true;
  let timer;
  function startSlides() {
    clearInterval(timer);
    if (!visible || reducedMotion.matches || document.hidden) return;
    timer = setInterval(() => {
      slides[selected].classList.remove('active');
      selected = (selected + 1) % slides.length;
      const current = slides[selected];
      current.classList.add('active');
      one('#slide-name').textContent = current.dataset.title;
      one('#slide-category').textContent = current.dataset.type;
    }, 8000);
  }
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    startSlides();
  }).observe(hero);
  reducedMotion.addEventListener('change', startSlides);
  document.addEventListener('visibilitychange', startSlides);
  startSlides();
}

const rail = one('.rail');
if (rail) {
  const original = one('.rail-set', rail);
  const duplicate = original.cloneNode(true);
  duplicate.setAttribute('aria-hidden', 'true');
  all('a', duplicate).forEach(link => link.tabIndex = -1);
  original.after(duplicate);
  let cycleWidth = 0;
  let firstCardStart = 0;
  let position = 0;
  let inView = false;
  let touching = false;
  let holdUntil = 0;
  let lastFrame = 0;
  let animation = 0;
  function measure() {
    cycleWidth = duplicate.offsetLeft - original.offsetLeft;
    firstCardStart = original.getBoundingClientRect().left - rail.getBoundingClientRect().left + rail.scrollLeft;
    position = rail.scrollLeft;
  }
  function tick(now) {
    animation = 0;
    if (!inView || reducedMotion.matches || document.hidden || document.querySelector('dialog[open]')) return;
    const focused = rail.contains(document.activeElement) && document.activeElement.matches(':focus-visible');
    if (!touching && !focused && now > holdUntil && cycleWidth > 0) {
      const delta = lastFrame ? Math.min(now - lastFrame, 1000) : 0;
      position += delta * .032;
      if (position >= firstCardStart + cycleWidth) position -= cycleWidth;
      rail.scrollLeft = position;
    } else {
      position = rail.scrollLeft;
    }
    lastFrame = now;
    animation = requestAnimationFrame(tick);
  }
  function restart() {
    cancelAnimationFrame(animation);
    lastFrame = 0;
    position = rail.scrollLeft;
    animation = requestAnimationFrame(tick);
  }
  function hold() { holdUntil = performance.now() + 1500; }
  rail.addEventListener('pointerdown', () => { touching = true; });
  function release() {
    if (touching) { touching = false; hold(); }
  }
  window.addEventListener('pointerup', release);
  window.addEventListener('pointercancel', release);
  rail.addEventListener('wheel', hold, { passive: true });
  rail.addEventListener('keydown', hold);
  new ResizeObserver(measure).observe(original);
  new IntersectionObserver(([entry]) => { inView = entry.isIntersecting; restart(); }).observe(rail);
  for (const dialog of all('dialog')) {
    dialog.addEventListener('close', restart);
  }
  document.addEventListener('visibilitychange', restart);
  reducedMotion.addEventListener('change', restart);
  measure();
}

const filters = one('.filters');
if (filters) {
  const items = all('.portfolio-grid .look-card');
  filters.addEventListener('click', event => {
    const button = event.target.closest('[data-filter]');
    if (!button) return;
    const category = button.dataset.filter;
    for (const choice of all('button', filters)) choice.setAttribute('aria-pressed', String(choice === button));
    let count = 0;
    for (const item of items) {
      item.hidden = category !== 'All looks' && item.dataset.category !== category;
      if (!item.hidden) count++;
    }
    one('#gallery-count').textContent = count + (count === 1 ? ' look shown' : ' looks shown');
  });
}

const detail = one('#look-detail');
if (detail) {
  document.addEventListener('click', event => {
    const anchor = event.target.closest('.card-link');
    if (!anchor || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    const card = anchor.closest('.look-card');
    const source = one('img', card);
    const photo = one('#detail-photo');
    photo.src = source.src;
    photo.alt = source.alt;
    one('#detail-title').textContent = one('h3', card).textContent;
    one('#detail-description').textContent = card.dataset.description;
    one('#detail-category').textContent = card.dataset.category;
    one('#detail-enquiry').href = anchor.href;
    one('#detail-post').href = card.dataset.post;
    detail.showModal();
    one('[data-close]', detail).focus({preventScroll:true});
  });
}

const treatment = one('#topic');
if (treatment) {
  const clinicMenu = {
    classic: ['Classic lashes', '£25 · 1 hr 15 mins', 'Choose Classic lashes in the Faces menu, then select an available appointment.'],
    hybrid: ['Hybrid lashes', '£35 · 1 hr', 'Choose Hybrid lashes in the Faces menu, then select an available appointment.'],
    lift: ['LVL lash lift', '£30', 'Message Natalie for a lash lift appointment, or check her current menu on Faces.'],
    brows: ['Eyebrow wax & tint', '£10 · 30 mins', 'Choose Eyebrow wax and tint in the Faces menu, then select an available appointment.'],
    other: ['Another treatment', 'Full clinic menu', 'Open the diary to browse treatments, or ask Natalie which appointment to choose.']
  };
  function showTreatment() {
    const [title, price, instructions] = clinicMenu[treatment.value];
    one('#service-title').textContent = title;
    one('#service-summary').textContent = price;
    one('#booking-help').textContent = instructions;
    const message = treatment.value === 'other'
      ? 'Hi Natalie, I found your website. Could I ask about booking a treatment?'
      : 'Hi Natalie, I found your website. Could I ask about ' + title.toLowerCase() + ' and your next appointments?';
    one('#wa-enquiry').href = 'https://wa.me/447716689104?text=' + encodeURIComponent(message);
  }
  const preselection = new URLSearchParams(location.search).get('service');
  if (Object.hasOwn(clinicMenu, preselection)) treatment.value = preselection;
  treatment.addEventListener('change', showTreatment);
  showTreatment();
}

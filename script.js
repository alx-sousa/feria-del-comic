'use strict';

const nav = document.querySelector('.nav');
const navToggle = nav.querySelector('.nav-toggle');
const navLinks = nav.querySelector('.nav-links');
const compactNav = window.matchMedia('(max-width: 54rem)');

function setMenuOpen(open) {
  navToggle.setAttribute('aria-expanded', String(open));
  navLinks.hidden = compactNav.matches && !open;
}

function syncNavigation() {
  const focusOnToggle = document.activeElement === navToggle;
  const focusInLinks = navLinks.contains(document.activeElement);
  navToggle.hidden = !compactNav.matches;
  setMenuOpen(false);

  if (compactNav.matches && focusInLinks) navToggle.focus();
  if (!compactNav.matches && focusOnToggle) navLinks.querySelector('a').focus();
}

syncNavigation();
compactNav.addEventListener('change', syncNavigation);
navToggle.addEventListener('click', () => setMenuOpen(navLinks.hidden));

nav.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && navToggle.getAttribute('aria-expanded') === 'true') {
    setMenuOpen(false);
    navToggle.focus();
  }
});

navLinks.addEventListener('click', (event) => {
  const link = event.target.closest('a');
  if (!link || !compactNav.matches || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;

  const section = document.getElementById(link.hash.slice(1));
  if (section) {
    section.setAttribute('tabindex', '-1');
    section.focus({ preventScroll: true });
  }
  setMenuOpen(false);
});

const tools = document.querySelector('.gallery-tools');
const filters = [...tools.querySelectorAll('[data-filter]')];
const count = tools.querySelector('.gallery-count');
const cards = [...document.querySelectorAll('.gallery-card')];

function setGroup(group) {
  for (const filter of filters) {
    filter.setAttribute('aria-pressed', String(filter.dataset.filter === group));
  }
  for (const card of cards) {
    card.hidden = group !== 'all' && card.dataset.group !== group;
  }
  const visible = cards.filter((card) => !card.hidden).length;
  count.textContent = visible === 1 ? '1 lámina' : visible + ' láminas';
}

for (const filter of filters) {
  filter.addEventListener('click', () => setGroup(filter.dataset.filter));
}
setGroup('all');
tools.hidden = false;

const lightbox = document.querySelector('.lightbox');

if (typeof lightbox.showModal === 'function') {
  const title = lightbox.querySelector('h2');
  const artwork = lightbox.querySelector('.lightbox-art');
  const original = lightbox.querySelector('.lightbox-original');
  const arrows = [...lightbox.querySelectorAll('[data-browse]')];
  let openingLink;
  let album = [];
  let current = 0;

  function showCard(index) {
    current = index;
    const card = album[current];
    const picture = card.querySelector('picture').cloneNode(true);
    const image = picture.querySelector('img');
    picture.querySelector('source').sizes = '(max-width: 54rem) calc(100vw - 2rem), 52rem';
    image.removeAttribute('loading');
    title.textContent = image.alt;
    original.href = card.querySelector('.gallery-link').href;
    artwork.replaceChildren(picture);

    for (const arrow of arrows) {
      arrow.hidden = album.length < 2;
    }
  }

  function moveBy(step) {
    if (album.length > 1) showCard((current + step + album.length) % album.length);
  }

  for (const card of cards) {
    const link = card.querySelector('.gallery-link');
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;

      event.preventDefault();
      openingLink = link;
      album = cards.filter((item) => !item.hidden);
      showCard(album.indexOf(card));
      lightbox.showModal();
    });
  }

  for (const arrow of arrows) {
    arrow.addEventListener('click', () => moveBy(Number(arrow.dataset.browse)));
  }

  lightbox.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      moveBy(event.key === 'ArrowLeft' ? -1 : 1);
    }
  });

  lightbox.addEventListener('click', (event) => {
    if (event.target !== lightbox) return;
    const bounds = lightbox.getBoundingClientRect();
    if (event.clientX < bounds.left || event.clientX > bounds.right
      || event.clientY < bounds.top || event.clientY > bounds.bottom) lightbox.close();
  });

  lightbox.addEventListener('close', () => {
    artwork.replaceChildren();
    openingLink?.focus();
  });
}

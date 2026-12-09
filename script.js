// Moxi Studios homepage behaviour: menu, floating Book button, first-visit sign-up.

// Menu
const toggle = document.querySelector('.menu-toggle');
const menu = document.getElementById('site-menu');

function setMenu(open) {
  toggle.setAttribute('aria-expanded', String(open));
  toggle.firstChild.textContent = open ? 'Close ' : 'Menu ';
  menu.hidden = !open;
  document.body.classList.toggle('menu-open', open);
  if (open) menu.querySelector('a').focus();
}
toggle.addEventListener('click', () => setMenu(menu.hidden));
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && !menu.hidden) { setMenu(false); toggle.focus(); }
});

// Floating Book button: shows once the header's Book button scrolls away
const floatBook = document.querySelector('.float-book');
const headerBook = document.querySelector('.site-header .pill');
new IntersectionObserver(([entry]) => {
  const show = !entry.isIntersecting;
  floatBook.classList.toggle('is-visible', show);
  floatBook.setAttribute('aria-hidden', String(!show));
  floatBook.tabIndex = show ? 0 : -1;
}).observe(headerBook);

// First-visit sign-up: opens once, a few seconds after the first visit
const signup = document.getElementById('signup');
const SEEN = 'moxi-signup-seen';
if (signup && !localStorage.getItem(SEEN)) {
  setTimeout(() => {
    if (!menu.hidden) return;
    signup.showModal();
    localStorage.setItem(SEEN, '1');
  }, 5000);
}
signup?.querySelector('form').addEventListener('submit', (e) => {
  if (e.submitter?.value !== 'join') return; // the close button just closes
  e.preventDefault();
  // TODO before launch: send the form to your email and text provider here.
  signup.querySelector('.signup__status').textContent =
    'Sign-up isn’t connected yet. It will be before we launch.';
});

// Service type tabs: on narrow screens, scroll the current page's tab into view.
(() => {
  const nav = document.querySelector('.type-nav');
  const current = nav && nav.querySelector('[aria-current="page"]');
  if (current) nav.scrollLeft = current.offsetLeft - nav.offsetLeft - 16;
})();

// FAQ: a link to #question-id opens that answer
(() => {
  const openFromHash = () => {
    const el = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (el && el.tagName === 'DETAILS') { el.open = true; el.scrollIntoView(); }
  };
  if (document.querySelector('.faq__item')) { openFromHash(); addEventListener('hashchange', openFromHash); }
})();

// FAQ: on devices with a mouse, hovering a question drops its answer open.
// Clicking pins it open (click again to close). Touch and keyboard work as normal toggles.
(() => {
  const items = document.querySelectorAll('.faq__item');
  if (!items.length || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  items.forEach((d) => {
    const summary = d.querySelector('summary');
    let timer;
    d.addEventListener('mouseenter', () => {
      clearTimeout(timer);
      timer = setTimeout(() => { d.open = true; }, 140); // short delay so passing over doesn't flicker
    });
    d.addEventListener('mouseleave', () => {
      clearTimeout(timer);
      if (!d.dataset.pinned) d.open = false;
    });
    summary.addEventListener('click', (e) => {
      if (e.detail === 0) return; // keyboard: let the native toggle happen
      e.preventDefault();
      clearTimeout(timer);
      if (d.dataset.pinned) { delete d.dataset.pinned; d.open = false; }
      else { d.dataset.pinned = 'true'; d.open = true; }
    });
  });
})();

// Team: "About" button opens each person's about-me card (hover also opens it with a mouse)
document.querySelectorAll('.person__toggle').forEach((btn) => {
  const card = btn.closest('.person__card');
  btn.addEventListener('click', () => {
    const open = btn.getAttribute('aria-expanded') !== 'true';
    btn.setAttribute('aria-expanded', String(open));
    card.classList.toggle('is-open', open);
  });
  card.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && card.classList.contains('is-open')) { btn.click(); btn.focus(); }
  });
});

// Careers: check required fields before sending; say clearly if the form isn't connected yet
(() => {
  const form = document.querySelector('.apply__form');
  if (!form) return;
  const status = form.querySelector('.apply__status');
  if (new URLSearchParams(location.search).has('sent')) {
    status.textContent = 'Thank you! Your application is in. We’ll be in touch if it’s a fit.';
  }
  const fieldFor = (el) => el.closest('.choices') || el.closest('label');
  const clear = (el) => {
    el.removeAttribute('aria-invalid');
    const box = fieldFor(el);
    box?.classList.remove('is-invalid');
    box?.querySelector('.field-error')?.remove();
  };
  form.addEventListener('input', (e) => clear(e.target));
  form.addEventListener('change', (e) => form.querySelectorAll(`[name="${e.target.name}"]`).forEach(clear));
  form.addEventListener('submit', (e) => {
    form.querySelectorAll('.field-error').forEach((n) => n.remove());
    const bad = [];
    const seen = new Set();
    form.querySelectorAll('[required]').forEach((el) => {
      if (seen.has(el.name)) return;
      seen.add(el.name);
      if (el.checkValidity()) return;
      bad.push(el);
      el.setAttribute('aria-invalid', 'true');
      const box = fieldFor(el);
      box.classList.add('is-invalid');
      const msg = document.createElement('span');
      msg.className = 'field-error';
      msg.textContent = el.type === 'radio' ? 'Choose one.'
        : el.type === 'checkbox' ? 'Please check this box to send your application.'
        : el.type === 'email' && el.value ? 'Enter an email address like name@example.com.'
        : el.type === 'file' ? 'Attach your resume.'
        : 'Fill this in.';
      box.append(msg);
    });
    const total = [...form.querySelectorAll('input[type="file"]')].flatMap((i) => [...i.files]).reduce((n, f) => n + f.size, 0);
    if (!bad.length && total > 10 * 1024 * 1024) {
      e.preventDefault();
      status.textContent = `Your files add up to ${(total / 1048576).toFixed(1)} MB. Please keep them under 10 MB total, or email anything extra after you apply.`;
      return;
    }
    if (bad.length) {
      e.preventDefault();
      status.textContent = `${bad.length} ${bad.length === 1 ? 'field needs' : 'fields need'} attention.`;
      bad[0].focus();
      return;
    }
    if (form.dataset.todo === 'careers-form') {
      // TODO before launch: set FORM_ACTION in _build/build_careers.py so applications are delivered.
      e.preventDefault();
      status.textContent = 'Applications open soon. This form isn’t connected yet.';
    }
  });
})();

// "Get my $10 off" buttons open the text-alert sign-up
document.querySelectorAll('[data-open-signup]').forEach((btn) => {
  btn.addEventListener('click', () => {
    const dlg = document.getElementById('signup');
    if (dlg && !dlg.open) { dlg.showModal(); localStorage.setItem('moxi-signup-seen', '1'); }
  });
});

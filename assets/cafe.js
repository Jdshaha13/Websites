(() => {
  const $ = (selector) => document.querySelector(selector);
  const all = (selector) => [...document.querySelectorAll(selector)];
  const email = 'hello@democafe.example';
  const currency = (cents) => '$' + (cents / 100).toFixed(2);
  const storageKey = 'demo-cafe-order';
  let cart = {};
  try { cart = JSON.parse(localStorage.getItem(storageKey) || '{}') || {}; } catch (_) {}
  const save = () => { try { localStorage.setItem(storageKey, JSON.stringify(cart)); } catch (_) {} };
  const overlay = $('#cart-overlay');
  let previousFocus;
  function renderCart() {
    const entries = Object.entries(cart).filter(([, item]) => item && Number.isInteger(item.qty) && item.qty > 0 && Number.isFinite(item.cents));
    const count = entries.reduce((sum, [, item]) => sum + item.qty, 0);
    const total = entries.reduce((sum, [, item]) => sum + item.qty * item.cents, 0);
    all('[data-count]').forEach(el => { el.textContent = count; });
    $('#cart-total').textContent = currency(total);
    $('#checkout').disabled = !count;
    const list = $('#cart-items');
    list.replaceChildren();
    if (!count) {
      const empty = document.createElement('p');
      empty.className = 'muted';
      empty.textContent = 'Your order bag is empty. Explore the menu to add something.';
      list.append(empty);
    }
    entries.forEach(([name, item]) => {
      const row = document.createElement('div');
      row.className = 'cart-row';
      const title = document.createElement('span');
      title.textContent = name + ' · ' + currency(item.cents * item.qty);
      const controls = document.createElement('div');
      controls.className = 'qty';
      [-1, 1].forEach(delta => {
        const button = document.createElement('button');
        button.type = 'button';
        button.textContent = delta < 0 ? '−' : '+';
        button.setAttribute('aria-label', (delta < 0 ? 'Remove one ' : 'Add one ') + name);
        button.addEventListener('click', () => {
          item.qty += delta;
          if (item.qty <= 0) delete cart[name];
          save(); renderCart();
        });
        if (delta > 0) {
          const number = document.createElement('span');
          number.textContent = item.qty;
          controls.append(number);
        }
        controls.append(button);
      });
      row.append(title, controls);
      list.append(row);
    });
  }
  function openCart() {
    previousFocus = document.activeElement;
    overlay.hidden = false;
    document.body.classList.add('locked');
    $('[data-close-cart]').focus();
  }
  function closeCart() {
    overlay.hidden = true;
    document.body.classList.remove('locked');
    if (previousFocus) previousFocus.focus();
  }
  all('[data-open-cart]').forEach(el => el.addEventListener('click', openCart));
  $('[data-close-cart]').addEventListener('click', closeCart);
  overlay.addEventListener('click', e => { if (e.target === overlay) closeCart(); });
  document.addEventListener('keydown', e => {
    if (overlay.hidden) return;
    if (e.key === 'Escape') closeCart();
    if (e.key === 'Tab') {
      const focusable = [...overlay.querySelectorAll('button:not(:disabled), a[href]')];
      const first = focusable[0], last = focusable[focusable.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
  all('[data-add]').forEach(button => button.addEventListener('click', () => {
    const name = button.dataset.add;
    if (!cart[name]) cart[name] = { cents: Math.round(Number(button.dataset.price) * 100), qty: 0 };
    cart[name].qty++;
    save(); renderCart(); openCart();
  }));
  $('#checkout').addEventListener('click', () => {
    const entries = Object.entries(cart).filter(([, item]) => item && item.qty > 0);
    if (!entries.length) return;
    const lines = entries.map(([name, item]) => item.qty + ' × ' + name + ' — ' + currency(item.qty * item.cents));
    const total = entries.reduce((sum, [, item]) => sum + item.qty * item.cents, 0);
    const body = 'Hello Demo Cafe,\n\nI would like to request the following order.\n\n' + lines.join('\n') + '\n\nTotal: ' + currency(total) + '\n\nPlease confirm availability and pickup details.\nThank you!';
    location.href = 'mailto:' + email + '?subject=' + encodeURIComponent('Café order request') + '&body=' + encodeURIComponent(body);
  });
  const toggle = $('.menu-toggle');
  const nav = $('#main-nav');
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
  });
  all('#main-nav a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('open'); toggle.setAttribute('aria-expanded', 'false');
  }));
  all('[data-filter]').forEach(button => button.addEventListener('click', () => {
    const category = button.dataset.filter;
    all('[data-filter]').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    all('[data-category]').forEach(section => { section.hidden = category !== 'all' && section.dataset.category !== category; });
  }));
  const form = $('#contact-form');
  if (form) form.addEventListener('submit', e => {
    e.preventDefault();
    const data = new FormData(form);
    const body = 'Name: ' + data.get('name') + '\nEmail: ' + data.get('email') + '\n\n' + data.get('message');
    location.href = 'mailto:' + email + '?subject=' + encodeURIComponent('Café enquiry') + '&body=' + encodeURIComponent(body);
  });
  renderCart();
})();

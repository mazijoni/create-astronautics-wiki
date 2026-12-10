// Create Astronautics Wiki - search, menu, table-of-contents highlighting, theme. No dependencies.
(function () {
  const body = document.body;

  // Main menu (hamburger)
  const toggle = document.getElementById('menu-toggle');
  toggle.addEventListener('click', (e) => {
    e.stopPropagation();
    const open = body.classList.toggle('menu-open');
    toggle.setAttribute('aria-expanded', open);
  });
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.main-menu')) body.classList.remove('menu-open');
  });

  // Dark mode
  document.getElementById('theme-toggle').addEventListener('click', () => {
    const root = document.documentElement;
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = next;
    try { localStorage.setItem('wiki-theme', next); } catch (e) {}
  });

  // Hide the table of contents
  const tocHide = document.getElementById('toc-hide');
  if (tocHide) tocHide.addEventListener('click', () => body.classList.add('toc-hidden'));

  // Highlight the section being read in the table of contents
  const tocLinks = [...document.querySelectorAll('.vector-toc a[href^="#"]')];
  const headings = tocLinks.map((a) => document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)))).filter(Boolean);
  if (headings.length && 'IntersectionObserver' in window) {
    const visible = new Set();
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((en) => en.isIntersecting ? visible.add(en.target.id) : visible.delete(en.target.id));
      let current = null;
      for (const h of headings) { if (h.getBoundingClientRect().top < 120) current = h.id; }
      tocLinks.forEach((a) => a.classList.toggle('active', a.getAttribute('href') === '#' + current));
    }, { rootMargin: '0px 0px -70% 0px' });
    headings.forEach((h) => obs.observe(h));
  }

  // Search
  let index = null;
  const input = document.getElementById('search-input');
  const results = document.getElementById('search-results');
  const form = document.getElementById('search-form');
  let selected = -1;

  function load() {
    if (index) return Promise.resolve(index);
    return fetch('search-index.json').then((r) => r.json()).then((d) => (index = d));
  }

  function score(page, terms) {
    let s = 0;
    const title = page.title.toLowerCase(), summary = page.summary.toLowerCase(), text = page.text.toLowerCase();
    for (const t of terms) {
      if (title === t) s += 100;
      if (title.startsWith(t)) s += 30;
      if (title.includes(t)) s += 20;
      if (summary.includes(t)) s += 6;
      const hits = text.split(t).length - 1;
      if (!hits && !title.includes(t) && !summary.includes(t)) return 0;
      s += Math.min(hits, 10);
    }
    return s;
  }

  function search(q) {
    const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    if (!terms.length) return [];
    return index.map((p) => [score(p, terms), p]).filter(([s]) => s > 0).sort((a, b) => b[0] - a[0]).slice(0, 8).map(([, p]) => p);
  }

  function render(list) {
    selected = -1;
    if (!list.length) { results.innerHTML = '<li><a><span class="sr-desc">No matching articles</span></a></li>'; results.hidden = false; return; }
    results.innerHTML = list.map((p) =>
      `<li><a href="${p.slug}.html"><span class="sr-title">${p.title}</span><span class="sr-desc">${p.summary}</span></a></li>`).join('');
    results.hidden = false;
  }

  input.addEventListener('input', () => {
    const q = input.value.trim();
    if (!q) { results.hidden = true; return; }
    load().then(() => render(search(q)));
  });
  input.addEventListener('keydown', (e) => {
    const items = [...results.querySelectorAll('a[href]')];
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      selected = (selected + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
      items.forEach((a, i) => a.classList.toggle('active', i === selected));
    } else if (e.key === 'Escape') { results.hidden = true; }
  });
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    load().then(() => {
      const items = [...results.querySelectorAll('a[href]')];
      const pick = items[Math.max(selected, 0)];
      const hits = search(input.value.trim());
      if (pick) location.href = pick.getAttribute('href');
      else if (hits.length) location.href = hits[0].slug + '.html';
    });
  });
  document.addEventListener('click', (e) => { if (!e.target.closest('.search-box')) results.hidden = true; });
  document.addEventListener('keydown', (e) => {
    if (e.key === '/' && document.activeElement !== input && !/input|textarea/i.test(document.activeElement.tagName)) { e.preventDefault(); input.focus(); }
  });

  // Random article
  const random = document.getElementById('random-page');
  random.addEventListener('click', (e) => {
    e.preventDefault();
    load().then((d) => { const p = d[Math.floor(Math.random() * d.length)]; location.href = p.slug + '.html'; });
  });
})();

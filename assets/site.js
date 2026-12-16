{
const FX = window.FX || {t: {}};
const $ = s => document.querySelector(s);

// overlay menu
const menu = $('#menu'), mbtn = $('#mbtn');
if (menu && mbtn) {
  const img = $('#mimg'), cap = $('#mcap'), sub = menu.querySelector('[data-sub]');
  const fine = matchMedia('(hover:hover) and (min-width:901px)');
  let last = img && img.getAttribute('src'), tm;
  const show = el => {
    if (!img || !el.dataset.img || el.dataset.img === last) return;
    last = el.dataset.img; clearTimeout(tm); img.style.opacity = 0;
    tm = setTimeout(() => { img.src = last; cap.textContent = el.dataset.cap; img.style.opacity = 1; }, 180);
  };
  const setSub = on => { menu.classList.toggle('sub', on); sub && sub.setAttribute('aria-expanded', on); };
  const open = () => {
    menu.inert = false; menu.classList.add('open'); document.documentElement.classList.add('mopen');
    mbtn.setAttribute('aria-expanded', 'true');
    setTimeout(() => menu.querySelector('.mclose').focus({preventScroll: true}), 60);
  };
  const close = () => {
    menu.classList.remove('open'); setSub(false); menu.inert = true;
    document.documentElement.classList.remove('mopen'); mbtn.setAttribute('aria-expanded', 'false'); mbtn.focus({preventScroll: true});
  };
  mbtn.addEventListener('click', open);
  menu.querySelectorAll('[data-close]').forEach(b => b.addEventListener('click', close));
  menu.querySelector('[data-back]').addEventListener('click', () => { setSub(false); sub.focus(); });
  if (sub) sub.addEventListener('click', () => {
    const on = !menu.classList.contains('sub'); setSub(on);
    if (on && !fine.matches) setTimeout(() => menu.querySelector('.mall').focus({preventScroll: true}), 350);
  });
  menu.querySelectorAll('[data-img]').forEach(el => {
    el.addEventListener('mouseenter', () => {
      show(el);
      if (fine.matches && el.classList.contains('mi')) setSub(el === sub);
    });
    el.addEventListener('focus', () => show(el));
  });
  addEventListener('keydown', ev => {
    if (ev.key !== 'Escape' || !menu.classList.contains('open')) return;
    if (menu.classList.contains('sub') && !fine.matches) setSub(false); else close();
  });
}

// remember the chosen language
document.querySelectorAll('.lang a').forEach(a => a.addEventListener('click', () => {
  try { localStorage.setItem('fx-lang', a.dataset.lang); } catch (e) {}
}));

// catalog search
const q = $('#q'), cards = [...document.querySelectorAll('#cards .card')], qn = $('#qn'), empty = $('#empty');
if (q && cards.length) {
  const run = () => {
    const words = q.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let n = 0;
    for (const c of cards) {
      const ok = words.every(w => c.dataset.q.includes(w));
      c.hidden = !ok; if (ok) n++;
    }
    qn.textContent = n; empty.hidden = n > 0;
  };
  q.addEventListener('input', run);
  const p = new URLSearchParams(location.search).get('q');
  if (p) { q.value = p; run(); }
}

// lead form
const f = $('#lead');
if (f) f.addEventListener('submit', async ev => {
  ev.preventDefault();
  const st = $('#f-status'), data = Object.fromEntries(new FormData(f));
  st.classList.remove('err');
  if (!String(data.name || '').trim() || !String(data.phone || '').trim()) {
    st.textContent = FX.t.form_err; st.classList.add('err'); return;
  }
  data.page = location.href;
  if (FX.lead) {
    try {
      const r = await fetch(FX.lead, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data)});
      if (!r.ok) throw new Error(r.status);
      st.textContent = FX.t.form_ok; f.reset(); return;
    } catch (e) { /* fall back to e-mail */ }
  }
  const body = Object.entries(data).filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`).join('\n');
  const subj = 'Flexible — ' + (data.product || data.topic || 'request');
  location.href = `mailto:${FX.email}?subject=${encodeURIComponent(subj)}&body=${encodeURIComponent(body)}`;
  st.textContent = FX.t.form_mail;
});
}

// motion: count-up figures and pointer parallax in the hero
{
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const hero = document.querySelector('.hero');
if (hero && !reduce) {
  for (const b of hero.querySelectorAll('.figs b')) {
    const end = parseInt(b.textContent, 10);
    if (!end) continue;
    const t0 = performance.now(), dur = 1400;
    const step = t => {
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      b.textContent = Math.round(end * e);
      if (k < 1) requestAnimationFrame(step);
    };
    b.textContent = '0';
    requestAnimationFrame(step);
  }
  if (matchMedia('(pointer: fine)').matches) {
    let raf = 0;
    hero.addEventListener('pointermove', ev => {
      if (raf) return;
      raf = requestAnimationFrame(() => {
        raf = 0;
        const r = hero.getBoundingClientRect();
        const x = (ev.clientX - r.left) / r.width, y = (ev.clientY - r.top) / r.height;
        hero.style.setProperty('--mx', (x - .5).toFixed(3));
        hero.style.setProperty('--my', (y - .5).toFixed(3));
        hero.style.setProperty('--px', (x * 100).toFixed(1));
        hero.style.setProperty('--py', (y * 100).toFixed(1));
      });
    });
  }
}
}

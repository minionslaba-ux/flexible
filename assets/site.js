{
const FX = window.FX || {t: {}};
const $ = s => document.querySelector(s);

// mobile menu
const burger = $('#burger'), nav = $('#nav');
if (burger && nav) burger.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  burger.setAttribute('aria-expanded', open);
});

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

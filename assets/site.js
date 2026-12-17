{
const FX = window.FX || {t: {}};
const $ = s => document.querySelector(s);

// overlay menu
const menu = $('#menu'), mbtn = $('#mbtn');
if (menu && mbtn) {
  const img = $('#mimg'), cap = $('#mcap'), sub = menu.querySelector('[data-sub]');
  const fine = matchMedia('(hover:hover) and (min-width:901px)');
  let last = img && img.getAttribute('src'), tm, hideT;
  const show = el => {
    if (!img || !el.dataset.img || el.dataset.img === last) return;
    last = el.dataset.img; clearTimeout(tm); img.style.opacity = 0;
    tm = setTimeout(() => { img.src = last; cap.textContent = el.dataset.cap; img.style.opacity = 1; }, 180);
  };
  const setSub = on => { menu.classList.toggle('sub', on); sub && sub.setAttribute('aria-expanded', on); };
  const open = () => {
    clearTimeout(hideT); menu.hidden = false; menu.inert = false; void menu.offsetWidth;
    menu.classList.add('open'); document.documentElement.classList.add('mopen');
    mbtn.setAttribute('aria-expanded', 'true');
    setTimeout(() => menu.querySelector('.mclose').focus({preventScroll: true}), 60);
  };
  const close = () => {
    menu.classList.remove('open'); setSub(false); menu.inert = true;
    hideT = setTimeout(() => { menu.hidden = true; }, 750);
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
  st.classList.remove('err', 'ok', 'wait');
  if (String(data._honey || '')) return;
  if (!String(data.name || '').trim() || !String(data.phone || '').trim()) {
    st.textContent = FX.t.form_err; st.classList.add('err'); return;
  }
  data.page = location.href;
  const subj = 'Flexible — ' + (data.product || data.topic || 'request');
  const btn = f.querySelector('button[type=submit]');
  if (FX.lead || FX.w3) {
    btn.disabled = true; f.classList.add('busy'); st.textContent = FX.t.form_wait; st.classList.add('wait');
    try {
      const w3 = !!FX.w3, {_honey, ...rest} = data;
      const payload = w3 ? {access_key: FX.w3, subject: subj, from_name: 'flexiblellc.com', botcheck: _honey || '', ...rest}
                         : {...data, _subject: subj, _template: 'table', _captcha: 'false'};
      const r = await fetch(w3 ? 'https://api.web3forms.com/submit' : FX.lead, {method: 'POST', signal: AbortSignal.timeout ? AbortSignal.timeout(w3 ? 30000 : 150000) : undefined, headers: {'Content-Type': 'application/json', 'Accept': 'application/json'},
        body: JSON.stringify(payload)});
      const j = await r.json().catch(() => ({}));
      if (!r.ok || String(j.success) !== 'true') throw new Error(j.message || r.status);
      st.textContent = FX.t.form_ok; st.classList.add('ok'); f.reset(); return;
    } catch (e) { /* fall back to e-mail */ }
    finally { btn.disabled = false; f.classList.remove('busy'); st.classList.remove('wait'); }
  }
  delete data._honey;
  const body = Object.entries(data).filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`).join('\n');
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

// cookie consent
{
  const box = document.getElementById('ck');
  if (box) {
    const KEY = 'fx_consent', V = 1, form = document.getElementById('ckset');
    const read = () => { try { const m = document.cookie.match(/(?:^|; )fx_consent=([^;]*)/); const c = m && JSON.parse(decodeURIComponent(m[1])); return c && c.v === V ? c : null; } catch (e) { return null; } };
    const loadGA = id => {
      if (!id || window.gtag) return;
      const s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + id; document.head.appendChild(s);
      window.dataLayer = window.dataLayer || []; window.gtag = function () { dataLayer.push(arguments); };
      gtag('js', new Date()); gtag('config', id, {anonymize_ip: true});
    };
    const apply = c => { (window.FX = window.FX || {}).consent = c; if (c.analytics) loadGA(window.FX.ga); dispatchEvent(new CustomEvent('fx:consent', {detail: c})); };
    const save = (analytics, marketing) => {
      const c = {v: V, necessary: true, analytics, marketing, ts: new Date().toISOString()};
      document.cookie = KEY + '=' + encodeURIComponent(JSON.stringify(c)) + ';max-age=31536000;path=/;SameSite=Lax' + (location.protocol === 'https:' ? ';Secure' : '');
      box.hidden = true; apply(c);
    };
    const btn = k => box.querySelector('[data-ck=' + k + ']');
    const settings = on => { form.hidden = !on; btn('set').hidden = on; btn('save').hidden = !on; btn('set').setAttribute('aria-expanded', on); };
    const open = withSettings => {
      const c = read();
      form.analytics.checked = !!(c && c.analytics); form.marketing.checked = !!(c && c.marketing);
      settings(!!withSettings); box.hidden = false; btn(withSettings ? 'save' : 'all').focus({preventScroll: true});
    };
    btn('all').addEventListener('click', () => save(true, true));
    btn('nec').addEventListener('click', () => save(false, false));
    btn('set').addEventListener('click', () => settings(true));
    btn('save').addEventListener('click', () => save(form.analytics.checked, form.marketing.checked));
    document.querySelectorAll('.ckopen').forEach(b => b.addEventListener('click', () => open(true)));
    const c = read();
    if (c) apply(c); else setTimeout(() => { box.hidden = false; }, 900);
  }
}

// scroll up / down capsule
{
  const box = document.getElementById('scr');
  if (box) {
    const up = box.querySelector('[data-scr=up]'), down = box.querySelector('[data-scr=down]');
    const calm = matchMedia('(prefers-reduced-motion: reduce)');
    const head = () => (document.querySelector('.top') || {offsetHeight: 0}).offsetHeight;
    let ticking = false;
    const update = () => {
      ticking = false;
      const y = scrollY, max = document.documentElement.scrollHeight - innerHeight;
      const p = max > 0 ? Math.min(1, y / max) : 0;
      box.style.setProperty('--p', p.toFixed(4));
      box.classList.toggle('on', max > innerHeight * .5 && y > innerHeight * .45);
      up.disabled = y < 8; down.disabled = y > max - 8;
    };
    addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, {passive: true});
    addEventListener('resize', update);
    up.addEventListener('click', () => scrollTo({top: 0, behavior: calm.matches ? 'auto' : 'smooth'}));
    down.addEventListener('click', () => {
      const h = head() + 8;
      const blocks = [...document.querySelectorAll('main > section, main > div > section, footer')];
      const next = blocks.find(el => el.getBoundingClientRect().top > h + 4);
      const top = next ? next.getBoundingClientRect().top + scrollY - h + 8 : document.documentElement.scrollHeight;
      scrollTo({top, behavior: calm.matches ? 'auto' : 'smooth'});
    });
    update();
  }
}
